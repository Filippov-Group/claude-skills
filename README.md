# Filippov Group Claude Skills

Claude skills for business systems, CRM and workflow automation, built and maintained by Filippov Group LLC. Every skill works for any company, market and language, and asks for what it needs to know.

Each skill does one business job end to end, checks its own output, and stays inside clear boundaries: it researches and drafts, and nothing goes out without your approval.

## Skills

| Skill | What it does | Version |
|---|---|---|
| [erp-crm-lead-finder](skills/erp-crm-lead-finder/SKILL.md) | Finds companies with a current, public need for ERP, CRM or workflow automation work, in any market and language. It asks what you sell and where, checks every lead against the page it came from, scores it, and drafts outreach in the prospect's language. | 1.1.0 |

## Install

**Claude Code**

```
/plugin marketplace add Filippov-Group/claude-skills
/plugin install erp-crm-lead-finder@filippov-group
```

**Claude apps (web and desktop)**

Download `erp-crm-lead-finder.skill` from the [latest release](../../releases/latest) and upload it in Claude's skills settings.

**Manual**

Copy `skills/erp-crm-lead-finder` into `~/.claude/skills/`.

## How we build skills

- Every skill follows the [house style](STYLE.md): one job, verified output, plain writing, explicit boundaries.
- `tools/validate_skills.py` checks structure, metadata, licensing and writing rules on every pull request.
- Benchmarks that compare each change with the version it replaces are in development. Until they run, changes ship after these checks and a manual review.
- When a skill builds on someone else's work, its `CREDITS.md` names that work and includes the original license.

## Build locally

```bash
python3 tools/validate_skills.py
python3 tools/package_skills.py
```

Packaged `.skill` files land in `dist/`.

## License

MIT, see [LICENSE](LICENSE). Some skills build on other MIT-licensed work; each skill's `CREDITS.md` lists it.
