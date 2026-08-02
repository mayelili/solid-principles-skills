# AGENTS.md — SOLID Principles Skills

This file describes how agent systems interact with this skills repository.

## Skill Metadata

| Field | Value |
|:------|:------|
| Skill name | `solid-principles` |
| Path | `.agents/skills/solid-principles/` |
| Entry point | `SKILL.md` |
| Supported agents | Claude Code, Codex, Cursor, Windsurf, any agent supporting skills format |

## Installation for agents

### Claude Code

```bash
claude plugins install mayelili-solid-principles-skills
```

### Codex / Cursor / Windsurf

```bash
npx skills@latest add mayelili/solid-principles-skills
```

## Trigger commands

| Command | Action |
|:--------|:-------|
| `/solid-review` | Run a full SOLID review on current code |
| `/solid-check` | Run automated validator on current file |
| `/solid-report` | Generate a SOLID compliance report |

## Automatic triggers

The skill activates automatically when:

- A new architecture design or module design begins
- Code implementing classes, interfaces, or abstract layers is written
- A PR/MR is submitted for code review
- Refactoring or code smell elimination is detected
- API interfaces, service boundaries, or module dependencies are being designed

## Dependencies

- Python 3.8+ (for `solid_validator.py`)
- No third-party Python dependencies