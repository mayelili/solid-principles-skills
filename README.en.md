[![English](https://img.shields.io/badge/lang-en-blue.svg)](/mayelili/solid-principles-skills/blob/main/README.md)
[![中文](https://img.shields.io/badge/lang-zh--CN-red.svg)](/mayelili/solid-principles-skills/blob/main/README.zh-CN.md)

> **English version** | [View Chinese version →](README.zh-CN.md)

---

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
│   └── skills/
│       └── solid-principles/        # Skill definition & tools
│           ├── SKILL.md             # Main skill — principles, rules, review templates
│           ├── solid_checklist.md   # 50 checkpoints across design/implementation/review
│           └── solid_validator.py   # Automated CLI validator (12 rules, Python stdlib)
├── .github/
│   └── workflows/
│       └── solid-check.yml          # GitHub Actions CI workflow
├── AGENTS.md                        # Agent metadata configuration
├── CHANGELOG.md                     # Version release history
├── LICENSE                          # MIT license
├── README.md                        # Multi-language entry page
├── README.en.md                     # English version
├── README.zh-CN.md                  # Chinese version
└── package.json                     # Project metadata & npm scripts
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