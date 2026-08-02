[![English](https://img.shields.io/badge/lang-en-blue.svg)](README.en.md)
[![中文](https://img.shields.io/badge/lang-zh--CN-red.svg)](/mayelili/solid-principles-skills/blob/main/README.zh-CN.md)

> **中文版** | [查看英文版 →](README.en.md)

---

# SOLID 原则 — 面向规范架构的 Agent 技能

![许可证: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![GitHub Stars](https://img.shields.io/github/stars/mayelili/solid-principles-skills?style=social)
![欢迎 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)
![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)

在代码开发和审查流程中强制执行 SOLID 设计原则（单一职责、开放-封闭、里氏替换、接口隔离、依赖反转）的 Agent 技能。

这些技能设计为**小而精、可组合、模型无关**。它们兼容任何支持技能格式的 Agent。与那些重型的架构框架不同，这些技能为你提供结构化的流程，同时不剥夺你的控制权。

源自 [罗伯特·C·马丁的 SOLID 原则](https://zh.wikipedia.org/zh-cn/SOLID_(%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E8%AE%BE%E8%AE%A1)) — 将数十年的工程经验凝练为 Agent 可读的规则。

---

## 快速开始

```bash
# 使用 skills.sh 安装（推荐）
npx skills@latest add mayelili/solid-principles-skills

# 或克隆仓库
git clone https://github.com/mayelili/solid-principles-skills.git
cd solid-principles-skills
```

然后在你的 Agent 会话中输入：

```
/solid-review
```

或询问：*"检查这个文件的 SOLID 合规性"*

---

## 功能特性

- **开发阶段指导** — 编写代码时实时检查 SOLID 合规性
- **审查阶段评估** — 结构化的审查模板与评分（5 个原则 × 20 分 = 100 分）
- **自动化验证** — 通过 CLI 工具进行静态分析（12 条规则，纯 Python，零依赖）
- **CI/CD 集成** — GitHub Actions、GitLab CI、预提交钩子、VS Code 任务
- **全面检查清单** — 覆盖设计、实现和审查阶段的 50 个检查点

---

## 项目结构

```
solid-principles-skills/
├── .agents/
│   └── skills/
│       └── solid-principles/        # 技能定义与工具
│           ├── SKILL.md             # 主技能 — 原则、规则、审查模板
│           ├── solid_checklist.md   # 50 项检查清单（设计/实现/审查）
│           └── solid_validator.py   # 自动化 CLI 验证器（12 条规则，Python 标准库）
├── .github/
│   └── workflows/
│       └── solid-check.yml          # GitHub Actions CI 工作流
├── AGENTS.md                        # Agent 元数据配置
├── CHANGELOG.md                     # 版本发布历史
├── LICENSE                          # MIT 许可证
├── README.md                        # 多语言入口页
├── README.en.md                     # 英文版
├── README.zh-CN.md                  # 中文版
└── package.json                     # 项目元数据与 npm 脚本
```

---

## 安装指南

### 适用于 Claude Code

```bash
claude plugins install mayelili-solid-principles-skills
```

或在会话中：

```
/plugin install mayelili-solid-principles-skills
```

### 适用于 Codex 及其他 Agent

```bash
npx skills@latest add mayelili/solid-principles-skills
```

选择你需要的技能以及要安装的 Agent。

### 手动安装

克隆仓库并将技能复制到你的项目中：

```bash
git clone https://github.com/mayelili/solid-principles-skills.git
cp -r solid-principles-skills/.agents/skills/solid-principles \
  /path/to/your/project/.agents/skills/
```

### 验证技能已加载

```
/solid-review
```

或询问：*"对这个代码运行 SOLID 检查"*

---

## 五大原则速览

| 原则 | 检测内容 | 严重级别 |
|:-----|:---------|:---------:|
| **单一职责** | 上帝类、混合 UI/业务逻辑、模糊类名 | WARN/ERROR |
| **开放-封闭** | 类型分支（`if type ==`）、`isinstance` 检查 | ERROR/WARN |
| **里氏替换** | 继承关系破坏、异常范围扩大、契约违反 | CRITICAL |
| **接口隔离** | 胖接口、`NotImplementedError`、未使用的方法 | WARN/ERROR |
| **依赖反转** | 具体依赖、业务逻辑中的 `new`、缺少抽象 | ERROR/WARN |

### 评分体系

每个原则满分 20 分（总计 100 分）：

| 得分 | 判定 | 操作 |
|:----:|:----|:----|
| **≥ 80** | ✅ 通过 | 架构合规 |
| **60–79** | ⚠️ 需改进 | 处理警告项 |
| **< 60** | ❌ 拒绝 | 必须修复后再合并 |

---

## 使用方法

### 开发阶段

在设计或编写代码时调用技能：

```
/solid-review
```

技能将引导你完成：
1. 对照每条原则检查当前代码
2. 建议重构策略（策略模式、依赖注入等）
3. 针对特定违规提供内联示例

### 使用 CLI 验证器

```bash
# 检查单个文件
python3 .agents/skills/solid-principles/solid_validator.py check src/main.py

# 扫描整个目录
python3 .agents/skills/solid-principles/solid_validator.py scan src/

# 生成报告
python3 .agents/skills/solid-principles/solid_validator.py report . --output solid-report.md

# CI 模式（退出码反映违规数量）
python3 .agents/skills/solid-principles/solid_validator.py ci src/
```

### 通过 npm 脚本

```bash
npm run solid-check   -- src/main.py
npm run solid-scan    -- src/
npm run solid-report  -- . --output report.md
npm run solid-ci      -- src/
```

### 代码审查阶段

使用 `solid_checklist.md` 中的检查清单系统评估 PR：

| 阶段 | 检查项 | 使用时机 |
|:-----|:------:|:---------|
| 设计 | 15 | 架构评审 |
| 实现 | 20 | 提交前自检 |
| 审查 | 15 | PR/MR 代码审查 |

### CI/CD 集成

`.github/workflows/solid-check.yml` 工作流会在每次 Pull Request 时自动运行 — 扫描变更文件、生成报告，并在 PR 评论中发布结果。

---

## 验证规则

| 规则 ID | 原则 | 检测内容 | 严重级别 |
|:--------|:----|:---------|:---------:|
| SRP-01 | SRP | 类方法数超过 10 个 | WARN |
| SRP-02 | SRP | 模糊类名（Manager/Utils/Helper） | WARN |
| SRP-03 | SRP | 混合职责层次 | ERROR |
| OCP-01 | OCP | 类型分支（`if type ==` / `switch`） | ERROR |
| OCP-02 | OCP | `isinstance` / `type()` 使用 | WARN |
| LSP-01 | LSP | 子类抛出未预期的异常 | ERROR |
| LSP-02 | LSP | 行为契约违反 | ERROR |
| ISP-01 | ISP | 接口方法数超过 5 个 | WARN |
| ISP-02 | ISP | 实现类中存在 `NotImplementedError` | ERROR |
| DIP-01 | DIP | 直接依赖具体类 | ERROR |
| DIP-02 | DIP | 业务逻辑中使用 `new` | WARN |
| DIP-03 | DIP | 缺少抽象类型注解 | WARN |

---

## 高级配置

### 自定义阈值

编辑 `solid_validator.py` 中的常量：

```python
CLASS_METHOD_THRESHOLD = 10    # 默认值：10
INTERFACE_METHOD_THRESHOLD = 5 # 默认值：5
CLASS_LINE_THRESHOLD = 300     # 默认值：300
```

### 排除文件

```bash
# 跳过测试文件和第三方目录
python3 solid_validator.py scan src/ --exclude="tests,venv,node_modules"
```

---

## 贡献指南

这些技能设计为**可随意修改**。如果某条规则不符合你的团队规范，修改它。如果缺少某个检测，添加它。

1. Fork 本仓库
2. 创建特性分支（`git checkout -b feature/my-rule`）
3. 在 `solid_validator.py` 中添加你的规则
4. 测试：`python3 solid_validator.py check test/my_test_file.py`
5. 提交 PR

### 添加新规则

```python
# 在 solid_validator.py 的 get_rules() 函数中：
{"id": "SRP-04", "principle": "SRP", "severity": "WARN",
 "description": "类字段过多（超过 5 个）",
 "check": "too_many_fields"},
```

然后在 `PythonAnalyzer` 类中实现检查逻辑。

---

## 许可证

MIT — 可自由使用、修改和分发。详见 [LICENSE](LICENSE)。

---

## 相关资源

- [SOLID（面向对象设计）维基百科](https://zh.wikipedia.org/zh-cn/SOLID_(%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E8%AE%BE%E8%AE%A1))
- [设计原则与设计模式 — 罗伯特·C·马丁](http://www.objectmentor.com/resources/articles/Principles_and_Patterns.pdf)
- [GRASP 设计原则](https://en.wikipedia.org/wiki/GRASP_(object-oriented_design))