<div align="center">

# SOLID Principles — Agent Skills

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](/LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/mayelili/solid-principles-skills?style=social)](https://github.com/mayelili/solid-principles-skills/stargazers)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](/pulls)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](/.agents/skills/solid-principles/solid_validator.py)

<br>

**Choose your language / 选择语言**

[![English](https://img.shields.io/badge/English-📖-white?style=for-the-badge&labelColor=4285F4)](#english)
[![中文](https://img.shields.io/badge/中文-📖-white?style=for-the-badge&labelColor=EA4335)](#chinese)

</div>

---

<a name="english"></a>

<div align="center">

[![English](https://img.shields.io/badge/📖_English-4285F4?style=for-the-badge)](#english)
[![Switch to 中文 →](https://img.shields.io/badge/Switch_to_中文-EA4335?style=for-the-badge)](#chinese)

</div>

# SOLID Principles — Agent Skills for Principled Architecture

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![GitHub Stars](https://img.shields.io/github/stars/mayelili/solid-principles-skills?style=social)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)
![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)

Agent skills for enforcing SOLID design principles (Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion) in your code development and review workflow.

These skills are designed to be **small, composable, and model-agnostic**. They work with any agent that supports the skills format. Unlike heavy-handed architectural frameworks, these skills give you a structured process without taking away your control.

Derived from [Robert C. Martin's SOLID principles](https://en.wikipedia.org/wiki/SOLID) — decades of engineering experience packed into agent-readable rules.

---

## Quick Start

```bash
# Install with skills.sh (recommended)
npx skills@latest add mayelili/solid-principles-skills

# Or clone the repo
git clone https://github.com/mayelili/solid-principles-skills.git
cd solid-principles-skills
```

Then in your agent session, type:

```
/solid-review
```

Or ask: *"Check SOLID compliance on this file"*

---

## Features

- **Development-phase guidance** — real-time SOLID compliance checks as you write code
- **Review-phase assessment** — structured review templates with scoring (5 principles × 20 pts = 100)
- **Automated validation** — static analysis via CLI tool (12 rules, Python, zero dependencies)
- **CI/CD integration** — GitHub Actions, GitLab CI, pre-commit hooks, VS Code tasks
- **Comprehensive checklist** — 50 checkpoints across design, implementation, and review phases

---

## Project Structure

```
solid-principles-skills/
├── .agents/
│   └── skills/solid-principles/
│       ├── SKILL.md              # Main skill — principles, rules, review templates
│       ├── solid_checklist.md    # 50 checkpoints across design/implementation/review
│       └── solid_validator.py    # Automated CLI validator (12 rules, Python stdlib)
├── .github/workflows/
│   └── solid-check.yml           # GitHub Actions CI workflow
├── AGENTS.md                     # Agent metadata configuration
├── CHANGELOG.md                  # Version release history
├── LICENSE                       # MIT license
├── README.md                     # Bilingual documentation (English + Chinese)
└── package.json                  # Project metadata & npm scripts
```

---

## Installation

### For Claude Code

```bash
claude plugins install mayelili-solid-principles-skills
```

Or from inside a session:

```
/plugin install mayelili-solid-principles-skills
```

### For Codex and other agents

```bash
npx skills@latest add mayelili/solid-principles-skills
```

Pick the skills you want and which coding agents to install them on.

### For tinkerers

Clone the repo and copy the skill into your project:

```bash
git clone https://github.com/mayelili/solid-principles-skills.git
cp -r solid-principles-skills/.agents/skills/solid-principles \
  /path/to/your/project/.agents/skills/
```

### Verify the skill is loaded

```
/solid-review
```

Or ask: *"Run a SOLID check on this code"*

---

## The Five Principles at a Glance

| Principle | What it catches | Severity |
|:----------|:----------------|:---------:|
| **Single Responsibility** | God classes, mixed UI/business logic, fuzzy class names | WARN/ERROR |
| **Open/Closed** | Type branching (`if type ==`), `isinstance` checks | ERROR/WARN |
| **Liskov Substitution** | Broken inheritance, widened exceptions, violated contracts | CRITICAL |
| **Interface Segregation** | Fat interfaces, `NotImplementedError`, unused methods | WARN/ERROR |
| **Dependency Inversion** | Concrete dependencies, `new` in business logic, missing abstractions | ERROR/WARN |

### Scoring System

Each principle is scored out of 20 (total 100):

| Score | Verdict | Action |
|:-----:|:--------|:-------|
| **≥ 80** | ✅ Pass | Architecture is solid |
| **60–79** | ⚠️ Needs improvement | Address warnings |
| **< 60** | ❌ Rejected | Must fix before merge |

---

## Usage

### During development

Invoke the skill when you're designing or writing code:

```
/solid-review
```

The skill will guide you through:
1. Checking each principle's rules against your current code
2. Suggesting refactoring strategies (Strategy pattern, Dependency Injection, etc.)
3. Providing inline examples for the specific violation

### With the CLI validator

```bash
# Check a single file
python3 .agents/skills/solid-principles/solid_validator.py check src/main.py

# Scan a whole directory
python3 .agents/skills/solid-principles/solid_validator.py scan src/

# Generate a report
python3 .agents/skills/solid-principles/solid_validator.py report . --output solid-report.md

# CI mode (exit code reflects violations)
python3 .agents/skills/solid-principles/solid_validator.py ci src/
```

### Via npm scripts

```bash
npm run solid-check   -- src/main.py
npm run solid-scan    -- src/
npm run solid-report  -- . --output report.md
npm run solid-ci      -- src/
```

### During code review

Use the checklist in `solid_checklist.md` to systematically evaluate PRs:

| Phase | Checkpoints | When to use |
|:------|:-----------:|:------------|
| Design | 15 | Architecture review |
| Implementation | 20 | Pre-commit self-check |
| Review | 15 | PR/MR code review |

### In CI/CD

The `.github/workflows/solid-check.yml` workflow runs automatically on every pull request — it scans changed files, generates a report, and posts it as a PR comment.

---

## Validator Rules

| Rule ID | Principle | Detection | Severity |
|:--------|:----------|:----------|:---------|
| SRP-01 | SRP | Class method count > 10 | WARN |
| SRP-02 | SRP | Fuzzy class name (Manager/Utils/Helper) | WARN |
| SRP-03 | SRP | Mixed responsibility layers | ERROR |
| OCP-01 | OCP | Type branching (`if type ==`, `switch`) | ERROR |
| OCP-02 | OCP | `isinstance` / `type()` usage | WARN |
| LSP-01 | LSP | Unexpected exceptions in subclass | ERROR |
| LSP-02 | LSP | Behavioral contract violation | ERROR |
| ISP-01 | ISP | Interface method count > 5 | WARN |
| ISP-02 | ISP | `NotImplementedError` in implementation | ERROR |
| DIP-01 | DIP | Direct concrete dependency | ERROR |
| DIP-02 | DIP | `new` in business logic | WARN |
| DIP-03 | DIP | Missing abstract type annotation | WARN |

---

## Advanced Configuration

### Custom thresholds

Edit the constants in `solid_validator.py`:

```python
CLASS_METHOD_THRESHOLD = 10    # Default: 10
INTERFACE_METHOD_THRESHOLD = 5 # Default: 5
CLASS_LINE_THRESHOLD = 300     # Default: 300
```

### Excluding files

```bash
# Skip test files and vendor directories
python3 solid_validator.py scan src/ --exclude="tests,venv,node_modules"
```

---

## Contributing

These skills are designed to be **hacked on**. If a rule doesn't fit your team's conventions, change it. If a detection is missing, add it.

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/my-rule`)
3. Add your rule to `solid_validator.py`
4. Test it: `python3 solid_validator.py check test/my_test_file.py`
5. Submit a PR

### Adding a new rule

```python
# In solid_validator.py's get_rules() function:
{"id": "SRP-04", "principle": "SRP", "severity": "WARN",
 "description": "Class has too many fields (> 5)",
 "check": "too_many_fields"},
```

Then implement the check in the `PythonAnalyzer` class.

---

## License

MIT — free to use, modify, and distribute. See [LICENSE](LICENSE) for details.

---

## Related

- [SOLID (object-oriented design) on Wikipedia](https://en.wikipedia.org/wiki/SOLID)
- [Design Principles and Design Patterns — Robert C. Martin](http://www.objectmentor.com/resources/articles/Principles_and_Patterns.pdf)
- [GRASP design principles](https://en.wikipedia.org/wiki/GRASP_(object-oriented_design))

---

<br>

<a name="chinese"></a>

<div align="center">

[![Switch to English →](https://img.shields.io/badge/Switch_to_English-4285F4?style=for-the-badge)](#english)
[![中文](https://img.shields.io/badge/📖_中文-EA4335?style=for-the-badge)](#chinese)

</div>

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
│   └── skills/solid-principles/
│       ├── SKILL.md              # 主技能 — 原则、规则、审查模板
│       ├── solid_checklist.md    # 50 项检查清单（设计/实现/审查）
│       └── solid_validator.py    # 自动化 CLI 验证器（12 条规则，Python 标准库）
├── .github/workflows/
│   └── solid-check.yml           # GitHub Actions CI 工作流
├── AGENTS.md                     # Agent 元数据配置
├── CHANGELOG.md                  # 版本发布历史
├── LICENSE                       # MIT 许可证
├── README.md                     # 双语文档（英文 + 中文）
└── package.json                  # 项目元数据与 npm 脚本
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

---

<br>

<div align="center">

**Switch language / 切换语言**

[![English](https://img.shields.io/badge/📖_English-4285F4?style=flat-square)](#english)
[![中文](https://img.shields.io/badge/📖_中文-EA4335?style=flat-square)](#chinese)

<br>
<br>

<sub>MIT © [mayelili](https://github.com/mayelili)</sub>

</div>