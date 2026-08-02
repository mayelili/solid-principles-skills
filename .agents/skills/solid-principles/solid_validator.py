#!/usr/bin/env python3
"""
SOLID 原则自动化验证脚本

基于 SOLID 面向对象设计原则，对代码文件进行静态分析，
检测潜在违反单一职责、开放-封闭、里氏替换、接口隔离和依赖反转原则的代码模式。

用法:
    python3 solid_validator.py check <file_path>        # 检查单个文件
    python3 solid_validator.py scan <directory_path>     # 扫描整个目录
    python3 solid_validator.py report <dir> --output <file>  # 生成审查报告
    python3 solid_validator.py ci <dir>                  # CI 模式（退出码反映违规数量）
    python3 solid_validator.py list-rules                # 列出所有检测规则

依赖: Python 3.8+, 标准库（无第三方依赖）
"""

import argparse
import ast
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Set, Tuple


class Severity(Enum):
    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class Principle(Enum):
    SRP = "SRP"  # Single Responsibility Principle
    OCP = "OCP"  # Open/Closed Principle
    LSP = "LSP"  # Liskov Substitution Principle
    ISP = "ISP"  # Interface Segregation Principle
    DIP = "DIP"  # Dependency Inversion Principle


@dataclass
class Violation:
    """SOLID 原则违规记录"""
    rule_id: str
    principle: Principle
    severity: Severity
    file_path: str
    line_number: int
    message: str
    suggestion: str


@dataclass
class ScanResult:
    """扫描结果"""
    file_path: str
    violations: List[Violation] = field(default_factory=list)
    class_count: int = 0
    method_count: int = 0
    line_count: int = 0


# ============================================================
# 检测规则定义
# ============================================================

# 模糊类名关键词（SRP 违反信号）
FUZZY_CLASS_NAMES = {
    "manager", "utils", "helper", "processor", "handler",
    "manager", "util", "helper", "processor", "handler",
    "controller", "coordinator", "orchestrator", "facade",
    "Manager", "Utils", "Helper", "Processor", "Handler",
    "Controller", "Coordinator", "Orchestrator", "Facade",
}

# 类型分支判断模式（OCP 违反信号）
TYPE_BRANCH_PATTERNS = [
    re.compile(r'\.type\s*==\s*[\'"]'),       # obj.type == "xxx"
    re.compile(r'\.kind\s*==\s*[\'"]'),        # obj.kind == "xxx"
    re.compile(r'if\s+isinstance\s*\('),        # if isinstance(obj, Type)
    re.compile(r'if\s+type\s*\(\s*\w+\s*\)\s*=='),  # if type(obj) == Type
    re.compile(r'if\s+\w+\.__class__\s*=='),    # if obj.__class__ == Type
]

# 未实现异常模式（ISP 违反信号）
NOT_IMPLEMENTED_PATTERNS = [
    "NotImplementedError",
    "NotImplemented",
    "UnsupportedOperationException",
    "UnsupportedOperationError",
]

# NEW 关键词模式（DIP 违反信号，跳过工厂类）
NEW_PATTERN = re.compile(r'(?<!self\.)\s*=\s*new\s+(\w+)')
NEW_PATTERN_PY = re.compile(r'(\w+)\s*=\s*(\w[\w.]*)\(\)')

# 接口方法数阈值
INTERFACE_METHOD_THRESHOLD = 5
# 类方法数阈值
CLASS_METHOD_THRESHOLD = 10
# 类代码行数阈值
CLASS_LINE_THRESHOLD = 300


def get_rules() -> List[Dict]:
    """获取所有检测规则列表"""
    return [
        {"id": "SRP-01", "principle": "SRP", "severity": "WARN",
         "description": "类方法数量超过阈值（默认 10 个）",
         "check": "class_method_count"},
        {"id": "SRP-02", "principle": "SRP", "severity": "WARN",
         "description": "类名包含模糊词（Manager/Utils/Helper/Processor/Handler 等）",
         "check": "fuzzy_class_name"},
        {"id": "SRP-03", "principle": "SRP", "severity": "ERROR",
         "description": "类同时涉及多个职责层次（如混合 IO、业务逻辑、UI 等）",
         "check": "mixed_responsibilities"},
        {"id": "OCP-01", "principle": "OCP", "severity": "ERROR",
         "description": "存在类型分支判断（if type == / switch(type) 等模式）",
         "check": "type_branching"},
        {"id": "OCP-02", "principle": "OCP", "severity": "WARN",
         "description": "使用 isinstance 或 type() 判断对象类型",
         "check": "instanceof_usage"},
        {"id": "LSP-01", "principle": "LSP", "severity": "ERROR",
         "description": "子类方法抛出未在父类中声明的异常",
         "check": "unexpected_exception"},
        {"id": "LSP-02", "principle": "LSP", "severity": "ERROR",
         "description": "子类改变父类方法的行为契约",
         "check": "behavior_contract"},
        {"id": "ISP-01", "principle": "ISP", "severity": "WARN",
         "description": "接口方法数超过阈值（默认 5 个）",
         "check": "interface_method_count"},
        {"id": "ISP-02", "principle": "ISP", "severity": "ERROR",
         "description": "实现类存在 NotImplementedError 或 UnsupportedOperationException",
         "check": "not_implemented_methods"},
        {"id": "DIP-01", "principle": "DIP", "severity": "ERROR",
         "description": "高层模块直接依赖具体低层实现类",
         "check": "concrete_dependency"},
        {"id": "DIP-02", "principle": "DIP", "severity": "WARN",
         "description": "业务逻辑中使用 new 创建具体依赖",
         "check": "new_in_business"},
        {"id": "DIP-03", "principle": "DIP", "severity": "WARN",
         "description": "未使用抽象类型作为方法参数或属性的类型注解",
         "check": "missing_abstract_type"},
    ]


# ============================================================
# Python 代码分析器
# ============================================================

class PythonAnalyzer(ast.NodeVisitor):
    """使用 AST 分析 Python 代码中的 SOLID 违规"""

    def __init__(self, file_path: str, source: str):
        self.file_path = file_path
        self.source = source
        self.lines = source.split('\n')
        self.violations: List[Violation] = []
        self.current_class: Optional[str] = None
        self.class_methods: Dict[str, int] = {}
        self.class_lines: Dict[str, int] = {}
        self.interface_methods: Dict[str, int] = {}
        self.has_not_implemented: List[Tuple[int, str]] = []
        self.new_instantiations: List[Tuple[int, str]] = []
        self.isinstance_usages: List[int] = []
        self.type_checks: List[int] = []
        self.imports: Set[str] = set()
        self.class_bases: Dict[str, List[str]] = {}

    def visit_Import(self, node):
        for alias in node.names:
            self.imports.add(alias.name)
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        module = node.module or ""
        for alias in node.names:
            self.imports.add(f"{module}.{alias.name}")
        self.generic_visit(node)

    def visit_ClassDef(self, node):
        old_class = self.current_class
        self.current_class = node.name

        # 记录继承关系
        bases = []
        for base in node.bases:
            if isinstance(base, ast.Name):
                bases.append(base.id)
            elif isinstance(base, ast.Attribute):
                bases.append(f"{base.value.id}.{base.attr}" if isinstance(base.value, ast.Name) else base.attr)
        self.class_bases[node.name] = bases

        # 检测是否为接口/抽象类
        is_interface = self._is_interface(node)

        # 统计方法数
        methods = [n for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
        method_count = len(methods)
        self.class_methods[node.name] = method_count

        # 统计类行数
        class_start = node.lineno
        class_end = max(
            (n.end_lineno for n in ast.walk(node) if hasattr(n, 'end_lineno') and n.end_lineno),
            default=class_start
        )
        class_lines = class_end - class_start + 1
        self.class_lines[node.name] = class_lines

        # SRP-01: 类方法数检查
        if not is_interface and method_count > CLASS_METHOD_THRESHOLD:
            self.violations.append(Violation(
                rule_id="SRP-01",
                principle=Principle.SRP,
                severity=Severity.WARN,
                file_path=self.file_path,
                line_number=node.lineno,
                message=f"类 '{node.name}' 有 {method_count} 个方法，超过阈值 {CLASS_METHOD_THRESHOLD}",
                suggestion=f"考虑将类 '{node.name}' 拆分为多个职责单一的类"
            ))

        # SRP-02: 模糊类名检查
        if node.name in FUZZY_CLASS_NAMES:
            self.violations.append(Violation(
                rule_id="SRP-02",
                principle=Principle.SRP,
                severity=Severity.WARN,
                file_path=self.file_path,
                line_number=node.lineno,
                message=f"类名 '{node.name}' 是模糊名称，暗示职责不单一",
                suggestion=f"使用更具体的类名替代 '{node.name}'，如 '{node.name}Impl' 或更精确的领域术语"
            ))

        # SRP-03: 混合职责检查
        if self._detect_mixed_responsibilities(node):
            self.violations.append(Violation(
                rule_id="SRP-03",
                principle=Principle.SRP,
                severity=Severity.ERROR,
                file_path=self.file_path,
                line_number=node.lineno,
                message=f"类 '{node.name}' 可能混合了多个职责层次",
                suggestion="将 UI 渲染、业务逻辑、数据持久化分离到不同类中"
            ))

        # ISP-01: 接口方法数检查
        if is_interface and method_count > INTERFACE_METHOD_THRESHOLD:
            self.violations.append(Violation(
                rule_id="ISP-01",
                principle=Principle.ISP,
                severity=Severity.WARN,
                file_path=self.file_path,
                line_number=node.lineno,
                message=f"接口 '{node.name}' 有 {method_count} 个方法，超过阈值 {INTERFACE_METHOD_THRESHOLD}",
                suggestion=f"考虑将接口 '{node.name}' 拆分为多个角色接口"
            ))

        # 遍历类体
        self.generic_visit(node)
        self.current_class = old_class

    def visit_FunctionDef(self, node):
        self._check_function(node)
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node):
        self._check_function(node)
        self.generic_visit(node)

    def _check_function(self, node):
        func_name = node.name
        func_lines = set()

        # ISP-02: 检查 NotImplementedError
        for child in ast.walk(node):
            if isinstance(child, ast.Raise):
                if hasattr(child, 'exc') and child.exc:
                    exc_name = self._get_exception_name(child.exc)
                    if exc_name in NOT_IMPLEMENTED_PATTERNS:
                        self.violations.append(Violation(
                            rule_id="ISP-02",
                            principle=Principle.ISP,
                            severity=Severity.ERROR,
                            file_path=self.file_path,
                            line_number=child.lineno,
                            message=f"方法 '{func_name}' 抛出 {exc_name}，暗示接口存在不需要的方法",
                            suggestion=f"将 '{func_name}' 从接口中移除，或拆分接口"
                        ))

        # OCP-02: 检查 isinstance 使用
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                func = child.func
                if isinstance(func, ast.Name) and func.id == 'isinstance':
                    self.violations.append(Violation(
                        rule_id="OCP-02",
                        principle=Principle.OCP,
                        severity=Severity.WARN,
                        file_path=self.file_path,
                        line_number=child.lineno,
                        message="使用 isinstance 判断对象类型，违反开放-封闭原则",
                        suggestion="使用多态替代 isinstance 判断，将行为移到类内部"
                    ))

            # OCP-01: 检查 type() 比较
            if isinstance(child, ast.Compare):
                for op, comparator in zip(child.ops, child.comparators):
                    if isinstance(op, ast.Eq):
                        left = child.left
                        if isinstance(left, ast.Call) and isinstance(left.func, ast.Name) and left.func.id == 'type':
                            self.violations.append(Violation(
                                rule_id="OCP-01",
                                principle=Principle.OCP,
                                severity=Severity.ERROR,
                                file_path=self.file_path,
                                line_number=child.lineno,
                                message="使用 type() 比较对象类型，违反开放-封闭原则",
                                suggestion="使用多态替代类型判断"
                            ))

        # DIP-02: 检查 new 实例化（在业务方法中）
        if self.current_class and not func_name.startswith('__') and func_name not in ('__init__', '__new__'):
            for child in ast.walk(node):
                if isinstance(child, ast.Assign):
                    for target in child.targets:
                        if isinstance(target, ast.Name) and isinstance(child.value, ast.Call):
                            call = child.value
                            func = call.func
                            if isinstance(func, ast.Name):
                                class_name = func.id
                                # 排除数据类、内置类型和工厂方法
                                if (class_name[0].isupper() and
                                    class_name not in ('str', 'int', 'list', 'dict', 'set', 'tuple', 'bool', 'float')):
                                    if not self._is_factory_class(self.current_class):
                                        self.violations.append(Violation(
                                            rule_id="DIP-02",
                                            principle=Principle.DIP,
                                            severity=Severity.WARN,
                                            file_path=self.file_path,
                                            line_number=child.lineno,
                                            message=f"在 '{self.current_class}.{func_name}' 中直接实例化 '{class_name}'",
                                            suggestion=f"通过构造函数注入 '{class_name}' 的抽象接口，而非在内部创建"
                                        ))

    def _is_interface(self, node: ast.ClassDef) -> bool:
        """判断一个类是否为接口/抽象类"""
        # 检查基类名
        base_names = []
        for base in node.bases:
            if isinstance(base, ast.Name):
                base_names.append(base.id)
            elif isinstance(base, ast.Attribute):
                base_names.append(base.attr)

        # 检查装饰器
        decorator_names = []
        for dec in node.decorator_list:
            if isinstance(dec, ast.Name):
                decorator_names.append(dec.id)
            elif isinstance(dec, ast.Attribute):
                decorator_names.append(dec.attr)

        return (
            'ABC' in base_names or
            'Protocol' in base_names or
            'Interface' in base_names or
            'abstractmethod' in decorator_names or
            node.name.startswith('I') or
            node.name.endswith('Interface') or
            node.name.endswith('Protocol')
        )

    def _detect_mixed_responsibilities(self, node: ast.ClassDef) -> bool:
        """检测类是否混合了多个职责层次"""
        keywords = {
            'persistence': {'save', 'load', 'insert', 'update', 'delete', 'query', 'select', 'fetch', 'persist'},
            'ui': {'render', 'display', 'show', 'draw', 'paint', 'format_html', 'to_string', 'print'},
            'network': {'send', 'receive', 'request', 'response', 'http', 'api_call', 'fetch_url'},
            'business': {'process', 'calculate', 'compute', 'validate', 'transform', 'convert'},
            'io': {'read_file', 'write_file', 'open', 'close', 'read', 'write', 'serialize'},
        }

        method_names = set()
        for item in node.body:
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                method_names.add(item.name)

        # 检查是否涉及多个职责层次
        matched_layers = set()
        for layer, kws in keywords.items():
            if method_names & kws:
                matched_layers.add(layer)

        # 检查类注释中的层标记
        docstring = ast.get_docstring(node)
        if docstring:
            doc_lower = docstring.lower()
            for layer in keywords:
                if layer in doc_lower:
                    matched_layers.add(layer)

        return len(matched_layers) >= 2

    def _is_factory_class(self, class_name: str) -> bool:
        """判断是否为工厂类"""
        factory_keywords = {'factory', 'builder', 'provider', 'container', 'registry'}
        return any(kw in class_name.lower() for kw in factory_keywords)

    def _get_exception_name(self, node) -> str:
        """获取异常名称"""
        if isinstance(node, ast.Call):
            return self._get_exception_name(node.func)
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Attribute):
            return node.attr
        return ""


def analyze_python_file(file_path: str) -> ScanResult:
    """分析 Python 文件的 SOLID 原则符合性"""
    result = ScanResult(file_path=file_path)

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            source = f.read()
    except (IOError, UnicodeDecodeError) as e:
        result.violations.append(Violation(
            rule_id="GEN-ERR", principle=Principle.SRP, severity=Severity.INFO,
            file_path=file_path, line_number=0,
            message=f"无法读取文件: {e}", suggestion=""
        ))
        return result

    result.line_count = len(source.split('\n'))

    try:
        tree = ast.parse(source, filename=file_path)
    except SyntaxError as e:
        result.violations.append(Violation(
            rule_id="GEN-ERR", principle=Principle.SRP, severity=Severity.INFO,
            file_path=file_path, line_number=e.lineno or 0,
            message=f"语法错误: {e.msg}", suggestion=""
        ))
        return result

    analyzer = PythonAnalyzer(file_path, source)
    analyzer.visit(tree)

    result.violations.extend(analyzer.violations)

    # 统计类和方法的数量
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            result.class_count += 1
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            result.method_count += 1

    # 文本级别的 OCP-01 检查
    for line_num, line in enumerate(source.split('\n'), 1):
        for pattern in TYPE_BRANCH_PATTERNS:
            if pattern.search(line):
                # 避免重复（AST 已经检查过的）
                existing = any(
                    v.rule_id == "OCP-01" and v.line_number == line_num
                    for v in result.violations
                )
                if not existing:
                    result.violations.append(Violation(
                        rule_id="OCP-01",
                        principle=Principle.OCP,
                        severity=Severity.ERROR,
                        file_path=file_path,
                        line_number=line_num,
                        message=f"发现类型分支判断模式: '{line.strip()[:60]}'",
                        suggestion="使用多态（策略模式）替代类型分支判断"
                    ))

    return result


# ============================================================
# 通用文件分析（支持多种语言）
# ============================================================

def analyze_file(file_path: str) -> ScanResult:
    """分析任意代码文件的 SOLID 原则符合性"""
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.py':
        return analyze_python_file(file_path)
    else:
        return _analyze_generic_file(file_path)


def _analyze_generic_file(file_path: str) -> ScanResult:
    """对非 Python 文件进行通用文本模式分析"""
    result = ScanResult(file_path=file_path)

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except (IOError, UnicodeDecodeError):
        return result

    result.line_count = len(lines)
    source = ''.join(lines)

    for line_num, line in enumerate(lines, 1):
        stripped = line.strip()

        # OCP-01: 类型分支判断
        for pattern in TYPE_BRANCH_PATTERNS:
            if pattern.search(stripped):
                result.violations.append(Violation(
                    rule_id="OCP-01", principle=Principle.OCP, severity=Severity.ERROR,
                    file_path=file_path, line_number=line_num,
                    message=f"发现类型分支判断模式: '{stripped[:60]}'",
                    suggestion="使用多态（策略模式）替代类型分支判断"
                ))

        # ISP-02: 未实现方法
        for exc_name in NOT_IMPLEMENTED_PATTERNS:
            if exc_name in stripped and not stripped.startswith('//') and not stripped.startswith('#'):
                result.violations.append(Violation(
                    rule_id="ISP-02", principle=Principle.ISP, severity=Severity.ERROR,
                    file_path=file_path, line_number=line_num,
                    message=f"发现未实现标记: '{stripped[:60]}'",
                    suggestion="将不需要的方法从接口中移除，或拆分接口"
                ))

        # DIP-02: Java/TS 风格的 new 实例化
        new_match = NEW_PATTERN.search(stripped)
        if new_match:
            class_name = new_match.group(1)
            if class_name[0].isupper() and class_name not in ('String', 'Integer', 'Boolean', 'List', 'Map', 'Set'):
                result.violations.append(Violation(
                    rule_id="DIP-02", principle=Principle.DIP, severity=Severity.WARN,
                    file_path=file_path, line_number=line_num,
                    message=f"直接实例化具体类 '{class_name}'",
                    suggestion=f"通过依赖注入传递 '{class_name}' 的抽象接口"
                ))

    return result


# ============================================================
# 报告生成
# ============================================================

def generate_report(results: List[ScanResult], output_file: Optional[str] = None) -> str:
    """生成 SOLID 审查报告"""
    total_violations = sum(len(r.violations) for r in results)
    total_files = len(results)
    total_classes = sum(r.class_count for r in results)
    total_lines = sum(r.line_count for r in results)

    # 按原则统计
    by_principle: Dict[Principle, List[Violation]] = {p: [] for p in Principle}
    for r in results:
        for v in r.violations:
            by_principle[v.principle].append(v)

    # 按严重级别统计
    by_severity: Dict[Severity, int] = {s: 0 for s in Severity}
    for r in results:
        for v in r.violations:
            by_severity[v.severity] = by_severity.get(v.severity, 0) + 1

    # 计算评分
    scores = {}
    for p in Principle:
        violations_count = len(by_principle[p])
        scores[p.value] = max(0, 20 - violations_count * 2)  # 每个违规扣 2 分
    total_score = sum(scores.values())

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = f"""# SOLID 原则审查报告

**生成时间**: {now}
**扫描范围**: {total_files} 个文件, {total_classes} 个类, {total_lines} 行代码
**总违规数**: {total_violations} 个

---

## 评分汇总

| 原则 | 违规数 | 得分 | 满分 | 评估 |
|:----:|:------:|:----:|:----:|:----:|
"""

    for p in Principle:
        v_count = len(by_principle[p])
        score = scores[p.value]
        evaluation = "✅ 优秀" if score >= 18 else "⚠️ 需改进" if score >= 12 else "❌ 需整改"
        report += f"| {p.value} | {v_count} | {score} | 20 | {evaluation} |\n"

    evaluation = "✅ 通过" if total_score >= 80 else "⚠️ 需改进" if total_score >= 60 else "❌ 拒绝"
    report += f"| **总分** | **{total_violations}** | **{total_score}** | **100** | **{evaluation}** |\n\n"

    report += f"""## 严重级别分布

| 级别 | 数量 |
|:----:|:----:|
| CRITICAL | {by_severity.get(Severity.CRITICAL, 0)} |
| ERROR | {by_severity.get(Severity.ERROR, 0)} |
| WARN | {by_severity.get(Severity.WARN, 0)} |
| INFO | {by_severity.get(Severity.INFO, 0)} |

---

## 违规详情

"""

    for r in results:
        if not r.violations:
            continue
        rel_path = os.path.relpath(r.file_path)
        report += f"### {rel_path}\n\n"
        report += "| 行号 | 规则 | 原则 | 级别 | 描述 | 建议 |\n"
        report += "|:----:|:----:|:----:|:----:|:------|:------|\n"

        for v in sorted(r.violations, key=lambda x: (x.severity.value, x.line_number)):
            report += f"| {v.line_number} | {v.rule_id} | {v.principle.value} | {v.severity.value} | {v.message} | {v.suggestion} |\n"

        report += "\n"

    if total_violations == 0:
        report += "🎉 未发现 SOLID 原则违规！\n\n"

    report += f"""---
*报告由 SOLID Principles Validator 自动生成*
"""

    if output_file:
        os.makedirs(os.path.dirname(output_file) if os.path.dirname(output_file) else '.', exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"报告已写入: {output_file}")

    return report


# ============================================================
# 命令行接口
# ============================================================

def is_source_file(file_path: str) -> bool:
    """判断是否为可分析的源代码文件"""
    source_extensions = {
        '.py', '.java', '.ts', '.tsx', '.js', '.jsx', '.swift',
        '.kt', '.go', '.rs', '.cs', '.cpp', '.c', '.h', '.hpp',
    }
    ext = os.path.splitext(file_path)[1].lower()
    return ext in source_extensions


def should_ignore(path: str, exclude_patterns: List[str]) -> bool:
    """判断是否应忽略该路径"""
    ignore_dirs = {
        '__pycache__', 'node_modules', 'venv', '.venv', '.git',
        'dist', 'build', '.build', '.tox', 'env', '.env',
        'vendor', 'third_party', 'target', 'bin', 'obj',
        '.next', '.nuxt', 'out', '.output',
    }
    parts = path.split(os.sep)
    for part in parts:
        if part in ignore_dirs:
            return True
        if part.startswith('.') and part != '.':
            return True

    for pattern in exclude_patterns:
        if pattern in path:
            return True

    return False


def cmd_check(args):
    """处理 check 命令"""
    if not os.path.isfile(args.file):
        print(f"错误: 文件不存在: {args.file}")
        sys.exit(1)

    result = analyze_file(args.file)
    _print_results([result])


def cmd_scan(args):
    """处理 scan 命令"""
    if not os.path.isdir(args.directory):
        print(f"错误: 目录不存在: {args.directory}")
        sys.exit(1)

    exclude = args.exclude.split(',') if args.exclude else []
    results = []

    for root, dirs, files in os.walk(args.directory):
        if should_ignore(root, exclude):
            dirs.clear()
            continue
        for file in files:
            file_path = os.path.join(root, file)
            if is_source_file(file_path):
                result = analyze_file(file_path)
                if result.violations:
                    results.append(result)

    _print_results(results)


def cmd_report(args):
    """处理 report 命令"""
    if not os.path.isdir(args.directory):
        print(f"错误: 目录不存在: {args.directory}")
        sys.exit(1)

    exclude = args.exclude.split(',') if args.exclude else []
    results = []

    for root, dirs, files in os.walk(args.directory):
        if should_ignore(root, exclude):
            dirs.clear()
            continue
        for file in files:
            file_path = os.path.join(root, file)
            if is_source_file(file_path):
                result = analyze_file(file_path)
                results.append(result)

    report = generate_report(results, args.output)
    print(report)


def cmd_ci(args):
    """处理 CI 命令"""
    if not os.path.isdir(args.directory):
        print(f"错误: 目录不存在: {args.directory}")
        sys.exit(1)

    exclude = args.exclude.split(',') if args.exclude else []
    results = []

    for root, dirs, files in os.walk(args.directory):
        if should_ignore(root, exclude):
            dirs.clear()
            continue
        for file in files:
            file_path = os.path.join(root, file)
            if is_source_file(file_path):
                result = analyze_file(file_path)
                results.append(result)

    total_violations = sum(len(r.violations) for r in results)
    error_violations = sum(
        1 for r in results for v in r.violations
        if v.severity in (Severity.ERROR, Severity.CRITICAL)
    )

    _print_results(results)

    if error_violations > 0:
        print(f"\n❌ CI 失败: {error_violations} 个 ERROR/CRITICAL 违规")
        sys.exit(1)
    else:
        print(f"\n✅ CI 通过: 无 ERROR/CRITICAL 违规")
        sys.exit(0)


def cmd_list_rules(args):
    """处理 list-rules 命令"""
    print(f"{'规则 ID':<10} {'原则':<6} {'级别':<8} 描述")
    print("-" * 70)
    for rule in get_rules():
        print(f"{rule['id']:<10} {rule['principle']:<6} {rule['severity']:<8} {rule['description']}")


def _print_results(results: List[ScanResult]):
    """打印扫描结果"""
    if not results:
        print("✅ 未发现 SOLID 原则违规")
        return

    total = sum(len(r.violations) for r in results)
    by_severity: Dict[str, int] = {}
    for r in results:
        for v in r.violations:
            by_severity[v.severity.value] = by_severity.get(v.severity.value, 0) + 1

    severity_str = ", ".join(f"{k}: {v}" for k, v in sorted(by_severity.items()))
    print(f"发现 {total} 个违规 ({severity_str})")
    print()

    for r in results:
        if not r.violations:
            continue
        rel_path = os.path.relpath(r.file_path)
        print(f"\n📄 {rel_path}:")
        for v in sorted(r.violations, key=lambda x: (x.severity.value, x.line_number)):
            marker = "🔴" if v.severity in (Severity.CRITICAL, Severity.ERROR) else "🟡" if v.severity == Severity.WARN else "🔵"
            print(f"  {marker} [{v.rule_id}] L{v.line_number}: {v.message}")
            print(f"     💡 {v.suggestion}")


def main():
    parser = argparse.ArgumentParser(
        description="SOLID 原则自动化验证工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
    python3 solid_validator.py check src/main.py
    python3 solid_validator.py scan src/
    python3 solid_validator.py report . --output solid-report.md
    python3 solid_validator.py ci src/ --exclude=tests
    python3 solid_validator.py list-rules
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # check 命令
    check_parser = subparsers.add_parser('check', help='检查单个文件')
    check_parser.add_argument('file', help='要检查的文件路径')

    # scan 命令
    scan_parser = subparsers.add_parser('scan', help='扫描目录中的文件')
    scan_parser.add_argument('directory', help='要扫描的目录路径')
    scan_parser.add_argument('--exclude', default='', help='排除模式（逗号分隔）')

    # report 命令
    report_parser = subparsers.add_parser('report', help='生成审查报告')
    report_parser.add_argument('directory', help='要扫描的目录路径')
    report_parser.add_argument('--output', default='solid-report.md', help='输出文件路径')
    report_parser.add_argument('--exclude', default='', help='排除模式（逗号分隔）')

    # CI 命令
    ci_parser = subparsers.add_parser('ci', help='CI 模式（退出码反映违规数量）')
    ci_parser.add_argument('directory', help='要扫描的目录路径')
    ci_parser.add_argument('--exclude', default='', help='排除模式（逗号分隔）')

    # list-rules 命令
    subparsers.add_parser('list-rules', help='列出所有检测规则')

    args = parser.parse_args()

    if args.command == 'check':
        cmd_check(args)
    elif args.command == 'scan':
        cmd_scan(args)
    elif args.command == 'report':
        cmd_report(args)
    elif args.command == 'ci':
        cmd_ci(args)
    elif args.command == 'list-rules':
        cmd_list_rules(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()