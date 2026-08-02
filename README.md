# SOLID Principles — Agent Skills for Principled Architecture

<!-- Placeholder for logo/banner image -->

Agent skills for enforcing SOLID design principles (Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion) in your code development and review workflow.

These skills are designed to be **small, composable, and model-agnostic**. They work with any agent that supports the skills format. Unlike heavy-handed architectural frameworks, these skills give you a structured process without taking away your control.

Derived from [Robert C. Martin's SOLID principles](https://en.wikipedia.org/wiki/SOLID) — decades of engineering experience packed into agent-readable rules.

## Features

- **Development-phase guidance** — real-time SOLID compliance checks as you write code
- **Review-phase assessment** — structured review templates with scoring (5 principles × 20 pts = 100)
- **Automated validation** — static analysis via CLI tool (12 rules, Python, zero dependencies)
- **CI/CD integration** — GitHub Actions, GitLab CI, pre-commit hooks, VS Code tasks
- **Comprehensive checklist** — 50 checkpoints across design, implementation, and review phases

## Installation (30-second setup)

### 1. Install the skills

```bash
# Clone the repository
git clone https://github.com/mayelili/solid-principles-skills.git
cd solid-principles-skills

# Copy the skill to your project's .agents directory
cp -r .agents/skills/solid-principles /path/to/your/project/.agents/skills/
```

Or use the skill directly from any project:

```bash
# Symlink for easy access
ln -s /path/to/solid-principles-skills/.agents/skills/solid-principles \
  /path/to/your/project/.agents/skills/solid-principles
```

### 2. Verify the skill is loaded

In your agent session, type:

```
/solid-review
```

Or ask: *"Check SOLID compliance on this file"*

### 3. Run the validator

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

## What's inside

```
.agents/skills/solid-principles/
├── SKILL.md              # Main skill — principles, rules, review templates, CI integration
├── solid_checklist.md    # 50 checkpoints across design/implementation/review phases
└── solid_validator.py    # Automated CLI validator (12 rules, Python stdlib only)
```

### The five principles at a glance

| Principle | What it catches | Severity |
|:----------|:----------------|:---------:|
| **Single Responsibility** | God classes, mixed UI/business logic, fuzzy class names | WARN/ERROR |
| **Open/Closed** | Type branching (`if type ==`), `isinstance` checks | ERROR/WARN |
| **Liskov Substitution** | Broken inheritance, widened exceptions, violated contracts | CRITICAL |
| **Interface Segregation** | Fat interfaces, `NotImplementedError`, unused methods | WARN/ERROR |
| **Dependency Inversion** | Concrete dependencies, `new` in business logic, missing abstractions | ERROR/WARN |

### Scoring system

Each principle is scored out of 20 (total 100):
- **≥ 80**: Pass — architecture is solid
- **60–79**: Needs improvement — address warnings
- **< 60**: Rejected — must fix before merge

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

### During code review

Use the checklist in `solid_checklist.md` to systematically evaluate PRs. The 50 checkpoints are split into three phases:

| Phase | Checkpoints | When to use |
|:------|:-----------:|:------------|
| Design | 15 | Architecture review |
| Implementation | 20 | Pre-commit self-check |
| Review | 15 | PR/MR code review |

### In CI/CD

Add to your GitHub Actions workflow (`.github/workflows/solid-check.yml`):

```yaml
name: SOLID Principles Check
on: [pull_request]
jobs:
  solid-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run SOLID Validator
        run: |
          python3 .agents/skills/solid-principles/solid_validator.py ci . \
            --exclude "tests/*,node_modules/*"
      - name: Generate SOLID Report
        run: |
          python3 .agents/skills/solid-principles/solid_validator.py report . \
            --output solid-report.md
      - name: Comment PR
        uses: actions/github-script@v7
        with:
          script: |
            const fs = require('fs');
            const report = fs.readFileSync('solid-report.md', 'utf8');
            github.rest.issues.createComment({
              issue_number: context.issue.number,
              owner: context.repo.owner,
              repo: context.repo.repo,
              body: report
            });
```

## Validator rules

| Rule ID | Principle | Detection | Severity |
|:--------|:----------|:----------|:---------|
| SRP-01 | SRP | Class method count > 10 | WARN |
| SRP-02 | SRP | Fuzzy class name (Manager/Utils/Helper) | WARN |
| SRP-03 | SRP | Mixed responsibility layers | ERROR |
| OCP-01 | OCP | Type branching (`if type ==, switch`) | ERROR |
| OCP-02 | OCP | `isinstance` / `type()` usage | WARN |
| LSP-01 | LSP | Unexpected exceptions in subclass | ERROR |
| LSP-02 | LSP | Behavioral contract violation | ERROR |
| ISP-01 | ISP | Interface method count > 5 | WARN |
| ISP-02 | ISP | `NotImplementedError` in implementation | ERROR |
| DIP-01 | DIP | Direct concrete dependency | ERROR |
| DIP-02 | DIP | `new` in business logic | WARN |
| DIP-03 | DIP | Missing abstract type annotation | WARN |

## Advanced configuration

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

## License

MIT — free to use, modify, and distribute.

## Related

- [SOLID (object-oriented design) on Wikipedia](https://en.wikipedia.org/wiki/SOLID)
- [Design Principles and Design Patterns — Robert C. Martin](http://www.objectmentor.com/resources/articles/Principles_and_Patterns.pdf)
- [GRASP design principles](https://en.wikipedia.org/wiki/GRASP_(object-oriented_design))