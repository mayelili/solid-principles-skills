<div align="center">

# SOLID Principles — Agent Skills

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](/LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/mayelili/solid-principles-skills?style=social)](https://github.com/mayelili/solid-principles-skills/stargazers)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](/pulls)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](/.agents/skills/solid-principles/solid_validator.py)

</div>

---

## About / 简介

| **EN** | **ZH** |
|--------|--------|
| Agent skills for enforcing SOLID design principles (Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion) in your code development and review workflow. | 在代码开发和审查流程中强制执行 SOLID 设计原则（单一职责、开放-封闭、里氏替换、接口隔离、依赖反转）的 Agent 技能。 |
| These skills are designed to be **small, composable, and model-agnostic**. They work with any agent that supports the skills format. Unlike heavy-handed architectural frameworks, these skills give you a structured process without taking away your control. | 这些技能设计为**小而精、可组合、模型无关**。它们兼容任何支持技能格式的 Agent。与那些重型的架构框架不同，这些技能为你提供结构化的流程，同时不剥夺你的控制权。 |
| Derived from [Robert C. Martin's SOLID principles](https://en.wikipedia.org/wiki/SOLID) — decades of engineering experience packed into agent-readable rules. | 源自 [罗伯特·C·马丁的 SOLID 原则](https://zh.wikipedia.org/zh-cn/SOLID_(%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E8%AE%BE%E8%AE%A1)) — 将数十年的工程经验凝练为 Agent 可读的规则。 |

---

## Quick Start / 快速开始

| **EN** | **ZH** |
|--------|--------|
| Install with skills.sh (recommended): | 使用 skills.sh 安装（推荐）： |
| Or clone the repo: | 或克隆仓库： |
| Then in your agent session, type: | 然后在你的 Agent 会话中输入： |
| Or ask: *"Check SOLID compliance on this file"* | 或询问：*"检查这个文件的 SOLID 合规性"* |

```bash
# Install with skills.sh (recommended)
npx skills@latest add mayelili/solid-principles-skills

# Or clone the repo
git clone https://github.com/mayelili/solid-principles-skills.git
cd solid-principles-skills
```

```
/solid-review
```

---

## Features / 功能特性

| **EN** | **ZH** |
|--------|--------|
| **Development-phase guidance** — real-time SOLID compliance checks as you write code | **开发阶段指导** — 编写代码时实时检查 SOLID 合规性 |
| **Review-phase assessment** — structured review templates with scoring (5 principles × 20 pts = 100) | **审查阶段评估** — 结构化的审查模板与评分（5 个原则 × 20 分 = 100 分） |
| **Automated validation** — static analysis via CLI tool (12 rules, Python, zero dependencies) | **自动化验证** — 通过 CLI 工具进行静态分析（12 条规则，纯 Python，零依赖） |
| **CI/CD integration** — GitHub Actions, GitLab CI, pre-commit hooks, VS Code tasks | **CI/CD 集成** — GitHub Actions、GitLab CI、预提交钩子、VS Code 任务 |
| **Comprehensive checklist** — 50 checkpoints across design, implementation, and review phases | **全面检查清单** — 覆盖设计、实现和审查阶段的 50 个检查点 |

---

## Project Structure / 项目结构

```
solid-principles-skills/
├── .agents/
│   └── skills/solid-principles/
│       ├── SKILL.md              # Main skill — principles, rules, review templates
│       │                         # 主技能 — 原则、规则、审查模板
│       ├── solid_checklist.md    # 50 checkpoints across design/implementation/review
│       │                         # 50 项检查清单（设计/实现/审查）
│       └── solid_validator.py    # Automated CLI validator (12 rules, Python stdlib)
│                                 # 自动化 CLI 验证器（12 条规则，Python 标准库）
├── .github/workflows/
│   └── solid-check.yml           # GitHub Actions CI workflow
│                                 # GitHub Actions CI 工作流
├── AGENTS.md                     # Agent metadata configuration
│                                 # Agent 元数据配置
├── CHANGELOG.md                  # Version release history
│                                 # 版本发布历史
├── LICENSE                       # MIT license / MIT 许可证
├── README.md                     # Bilingual documentation (English + Chinese)
│                                 # 双语文档（英文 + 中文）
└── package.json                  # Project metadata & npm scripts
                                 # 项目元数据与 npm 脚本
```

---

## Installation / 安装指南

### For Claude Code / 适用于 Claude Code

| **EN** | **ZH** |
|--------|--------|
| Run the following command: | 运行以下命令： |
| Or from inside a session: | 或在会话中： |

```bash
claude plugins install mayelili-solid-principles-skills
```

```
/plugin install mayelili-solid-principles-skills
```

### For Codex and Other Agents / 适用于 Codex 及其他 Agent

| **EN** | **ZH** |
|--------|--------|
| Install via skills.sh: | 通过 skills.sh 安装： |
| Pick the skills you want and which coding agents to install them on. | 选择你需要的技能以及要安装的 Agent。 |

```bash
npx skills@latest add mayelili/solid-principles-skills
```

### Manual Installation / 手动安装

| **EN** | **ZH** |
|--------|--------|
| Clone the repo and copy the skill into your project: | 克隆仓库并将技能复制到你的项目中： |

```bash
git clone https://github.com/mayelili/solid-principles-skills.git
cp -r solid-principles-skills/.agents/skills/solid-principles \
  /path/to/your/project/.agents/skills/
```

### Verify the Skill / 验证技能已加载

| **EN** | **ZH** |
|--------|--------|
| Type the following in your agent session: | 在你的 Agent 会话中输入： |
| Or ask: *"Run a SOLID check on this code"* | 或询问：*"对这个代码运行 SOLID 检查"* |

```
/solid-review
```

---

## The Five Principles at a Glance / 五大原则速览

### Principles Table / 原则对照表

| **EN — Principle** | **EN — What it catches** | **ZH — 原则** | **ZH — 检测内容** | **Severity / 严重级别** |
|:-------------------|:-------------------------|:---------------|:-------------------|:-----------------------:|
| **Single Responsibility** | God classes, mixed UI/business logic, fuzzy class names | **单一职责** | 上帝类、混合 UI/业务逻辑、模糊类名 | WARN/ERROR |
| **Open/Closed** | Type branching (`if type ==`), `isinstance` checks | **开放-封闭** | 类型分支（`if type ==`）、`isinstance` 检查 | ERROR/WARN |
| **Liskov Substitution** | Broken inheritance, widened exceptions, violated contracts | **里氏替换** | 继承关系破坏、异常范围扩大、契约违反 | CRITICAL |
| **Interface Segregation** | Fat interfaces, `NotImplementedError`, unused methods | **接口隔离** | 胖接口、`NotImplementedError`、未使用的方法 | WARN/ERROR |
| **Dependency Inversion** | Concrete dependencies, `new` in business logic, missing abstractions | **依赖反转** | 具体依赖、业务逻辑中的 `new`、缺少抽象 | ERROR/WARN |

### Scoring System / 评分体系

| **EN — Score** | **EN — Verdict** | **EN — Action** | **ZH — 得分** | **ZH — 判定** | **ZH — 操作** |
|:--------------:|:-----------------|:-----------------|:--------------:|:---------------|:--------------|
| **≥ 80** | ✅ Pass | Architecture is solid | **≥ 80** | ✅ 通过 | 架构合规 |
| **60–79** | ⚠️ Needs improvement | Address warnings | **60–79** | ⚠️ 需改进 | 处理警告项 |
| **< 60** | ❌ Rejected | Must fix before merge | **< 60** | ❌ 拒绝 | 必须修复后再合并 |

---

## Usage / 使用方法

### During Development / 开发阶段

| **EN** | **ZH** |
|--------|--------|
| Invoke the skill when you're designing or writing code: | 在设计或编写代码时调用技能： |

```
/solid-review
```

| **EN** | **ZH** |
|--------|--------|
| The skill will guide you through: | 技能将引导你完成： |
| 1. Checking each principle's rules against your current code | 1. 对照每条原则检查当前代码 |
| 2. Suggesting refactoring strategies (Strategy pattern, Dependency Injection, etc.) | 2. 建议重构策略（策略模式、依赖注入等） |
| 3. Providing inline examples for the specific violation | 3. 针对特定违规提供内联示例 |

### With the CLI Validator / 使用 CLI 验证器

| **EN** | **ZH** |
|--------|--------|
| Check a single file: | 检查单个文件： |
| Scan a whole directory: | 扫描整个目录： |
| Generate a report: | 生成报告： |
| CI mode (exit code reflects violations): | CI 模式（退出码反映违规数量）： |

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

### Via npm Scripts / 通过 npm 脚本

| **EN** | **ZH** |
|--------|--------|
| The project includes npm scripts for convenience: | 项目内置了便捷的 npm 脚本： |

```bash
npm run solid-check   -- src/main.py
npm run solid-scan    -- src/
npm run solid-report  -- . --output report.md
npm run solid-ci      -- src/
```

### During Code Review / 代码审查阶段

| **EN** | **ZH** |
|--------|--------|
| Use the checklist in `solid_checklist.md` to systematically evaluate PRs: | 使用 `solid_checklist.md` 中的检查清单系统评估 PR： |

| **Phase / 阶段** | **Checkpoints / 检查项** | **EN — When to use** | **ZH — 使用时机** |
|:-----------------|:------------------------:|:---------------------|:------------------|
| Design / 设计 | 15 | Architecture review | 架构评审 |
| Implementation / 实现 | 20 | Pre-commit self-check | 提交前自检 |
| Review / 审查 | 15 | PR/MR code review | PR/MR 代码审查 |

### In CI/CD / CI/CD 集成

| **EN** | **ZH** |
|--------|--------|
| The `.github/workflows/solid-check.yml` workflow runs automatically on every pull request — it scans changed files, generates a report, and posts it as a PR comment. | `.github/workflows/solid-check.yml` 工作流会在每次 Pull Request 时自动运行 — 扫描变更文件、生成报告，并在 PR 评论中发布结果。 |

---

## Validator Rules / 验证规则

| **Rule ID / 规则 ID** | **Principle / 原则** | **EN — Detection** | **ZH — 检测内容** | **Severity / 严重级别** |
|:----------------------|:---------------------|:--------------------|:-------------------|:-----------------------:|
| SRP-01 | SRP | Class method count > 10 | 类方法数超过 10 个 | WARN |
| SRP-02 | SRP | Fuzzy class name (Manager/Utils/Helper) | 模糊类名（Manager/Utils/Helper） | WARN |
| SRP-03 | SRP | Mixed responsibility layers | 混合职责层次 | ERROR |
| OCP-01 | OCP | Type branching (`if type ==`, `switch`) | 类型分支（`if type ==` / `switch`） | ERROR |
| OCP-02 | OCP | `isinstance` / `type()` usage | `isinstance` / `type()` 使用 | WARN |
| LSP-01 | LSP | Unexpected exceptions in subclass | 子类抛出未预期的异常 | ERROR |
| LSP-02 | LSP | Behavioral contract violation | 行为契约违反 | ERROR |
| ISP-01 | ISP | Interface method count > 5 | 接口方法数超过 5 个 | WARN |
| ISP-02 | ISP | `NotImplementedError` in implementation | 实现类中存在 `NotImplementedError` | ERROR |
| DIP-01 | DIP | Direct concrete dependency | 直接依赖具体类 | ERROR |
| DIP-02 | DIP | `new` in business logic | 业务逻辑中使用 `new` | WARN |
| DIP-03 | DIP | Missing abstract type annotation | 缺少抽象类型注解 | WARN |

---

## Advanced Configuration / 高级配置

### Custom Thresholds / 自定义阈值

| **EN** | **ZH** |
|--------|--------|
| Edit the constants in `solid_validator.py`: | 编辑 `solid_validator.py` 中的常量： |

```python
CLASS_METHOD_THRESHOLD = 10    # Default: 10 / 默认值：10
INTERFACE_METHOD_THRESHOLD = 5 # Default: 5 / 默认值：5
CLASS_LINE_THRESHOLD = 300     # Default: 300 / 默认值：300
```

### Excluding Files / 排除文件

| **EN** | **ZH** |
|--------|--------|
| Skip test files and vendor directories: | 跳过测试文件和第三方目录： |

```bash
python3 solid_validator.py scan src/ --exclude="tests,venv,node_modules"
```

---

## Contributing / 贡献指南

| **EN** | **ZH** |
|--------|--------|
| These skills are designed to be **hacked on**. If a rule doesn't fit your team's conventions, change it. If a detection is missing, add it. | 这些技能设计为**可随意修改**。如果某条规则不符合你的团队规范，修改它。如果缺少某个检测，添加它。 |

| **EN — Steps** | **ZH — 步骤** |
|:----------------|:---------------|
| 1. Fork the repo | 1. Fork 本仓库 |
| 2. Create a feature branch (`git checkout -b feature/my-rule`) | 2. 创建特性分支（`git checkout -b feature/my-rule`） |
| 3. Add your rule to `solid_validator.py` | 3. 在 `solid_validator.py` 中添加你的规则 |
| 4. Test it: `python3 solid_validator.py check test/my_test_file.py` | 4. 测试：`python3 solid_validator.py check test/my_test_file.py` |
| 5. Submit a PR | 5. 提交 PR |

### Adding a New Rule / 添加新规则

| **EN** | **ZH** |
|--------|--------|
| In `solid_validator.py`'s `get_rules()` function: | 在 `solid_validator.py` 的 `get_rules()` 函数中： |

```python
{"id": "SRP-04", "principle": "SRP", "severity": "WARN",
 "description": "Class has too many fields (> 5)",     # EN
 "description": "类字段过多（超过 5 个）",               # ZH
 "check": "too_many_fields"},
```

| **EN** | **ZH** |
|--------|--------|
| Then implement the check in the `PythonAnalyzer` class. | 然后在 `PythonAnalyzer` 类中实现检查逻辑。 |

---

## License / 许可证

| **EN** | **ZH** |
|--------|--------|
| MIT — free to use, modify, and distribute. See [LICENSE](LICENSE) for details. | MIT — 可自由使用、修改和分发。详见 [LICENSE](LICENSE)。 |

---

## Related Resources / 相关资源

| **EN** | **ZH** |
|--------|--------|
| [SOLID (object-oriented design) on Wikipedia](https://en.wikipedia.org/wiki/SOLID) | [SOLID（面向对象设计）维基百科](https://zh.wikipedia.org/zh-cn/SOLID_(%E9%9D%A2%E5%90%91%E5%AF%B9%E8%B1%A1%E8%AE%BE%E8%AE%A1)) |
| [Design Principles and Design Patterns — Robert C. Martin](http://www.objectmentor.com/resources/articles/Principles_and_Patterns.pdf) | [设计原则与设计模式 — 罗伯特·C·马丁](http://www.objectmentor.com/resources/articles/Principles_and_Patterns.pdf) |
| [GRASP design principles](https://en.wikipedia.org/wiki/GRASP_(object-oriented_design)) | [GRASP 设计原则](https://en.wikipedia.org/wiki/GRASP_(object-oriented_design)) |

---

<br>

<div align="center">

<sub>MIT © [mayelili](https://github.com/mayelili)</sub>

</div>