<div align="center">

# SOLID Principles — Agent Skills

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](/LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/mayelili/solid-principles-skills?style=social)](https://github.com/mayelili/solid-principles-skills/stargazers)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](/pulls)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](/.agents/skills/solid-principles/solid_validator.py)

<br>

| 🌐 **Choose your language / 选择语言** | |
|:---------------------------------------|:-:|
| [![English](https://img.shields.io/badge/📖_English-4285F4?style=for-the-badge&logo=github&logoColor=white)](README.en.md) | Read the full documentation in English |
| [![中文](https://img.shields.io/badge/📖_中文-EA4335?style=for-the-badge&logo=github&logoColor=white)](README.zh-CN.md) | 查看完整中文文档 |

</div>

---

## About This Project

**SOLID Principles - Agent Skills** provides agent-readable skills for enforcing SOLID design principles (Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion) in your code development and review workflow.

These skills are **small, composable, and model-agnostic** — compatible with Claude Code, Codex, Cursor, Windsurf, and any agent supporting the skills format.

## 关于本项目

**SOLID 原则 - Agent 技能** 提供 Agent 可读的技能文件，用于在代码开发和审查流程中强制执行 SOLID 设计原则（单一职责、开放-封闭、里氏替换、接口隔离、依赖反转）。

这些技能**小而精、可组合、模型无关** — 兼容 Claude Code、Codex、Cursor、Windsurf 以及任何支持技能格式的 Agent。

---

## Quick Links / 快速链接

| English | 中文 |
|:--------|:-----|
| [Full Documentation →](README.en.md) | [完整文档 →](README.zh-CN.md) |
| [Installation Guide](README.en.md#installation) | [安装指南](README.zh-CN.md#安装指南) |
| [Usage Examples](README.en.md#usage) | [使用方法](README.zh-CN.md#使用方法) |
| [Validator Rules](README.en.md#validator-rules) | [验证规则](README.zh-CN.md#验证规则) |
| [Contributing Guide](README.en.md#contributing) | [贡献指南](README.zh-CN.md#贡献指南) |

---

## Project Structure / 项目结构

```
solid-principles-skills/
├── .agents/
│   └── skills/solid-principles/
│       ├── SKILL.md              # Main skill definition / 主技能定义
│       ├── solid_checklist.md    # 50 checkpoints / 50 项检查清单
│       └── solid_validator.py    # CLI validator / CLI 验证器
├── .github/workflows/
│   └── solid-check.yml           # CI workflow / CI 工作流
├── README.md                     # 🌐 This page / 当前页（多语言入口）
├── README.en.md                  # 📖 English version / 英文版
├── README.zh-CN.md               # 📖 Chinese version / 中文版
├── AGENTS.md                     # Agent metadata / Agent 元数据
├── CHANGELOG.md                  # Release history / 发布历史
├── LICENSE                       # MIT license / MIT 许可证
└── package.json                  # Project metadata / 项目元数据
```

---

## Stats / 项目概览

| Metric | Value |
|:-------|:------|
| Detection rules / 检测规则 | 12 |
| Checklist items / 检查项 | 50 |
| Principles covered / 覆盖原则 | 5 (SRP, OCP, LSP, ISP, DIP) |
| Dependencies / 依赖 | Zero (Python stdlib only) |
| Python version | 3.8+ |

---

<div align="center">

**Choose your language / 选择语言**

[![English](https://img.shields.io/badge/English-📖-4285F4?style=flat-square)](README.en.md)
[![中文](https://img.shields.io/badge/中文-📖-EA4335?style=flat-square)](README.zh-CN.md)

<br>

<sub>MIT © [mayelili](https://github.com/mayelili)</sub>

</div>