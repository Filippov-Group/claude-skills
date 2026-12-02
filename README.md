# Filippov Group Claude Skills

Claude skills for business systems, CRM and workflow automation, built and maintained by Filippov Group LLC. Every skill works for any company, market and language, and asks for what it needs to know.

Each skill does one business job end to end, checks its own output, and stays inside clear boundaries: it researches and drafts, and nothing goes out without your approval.

## Skills

| Skill | What it does | Version |
|---|---|---|
| [erp-crm-lead-finder](skills/erp-crm-lead-finder/SKILL.md) | Finds companies with a current, public need for ERP, CRM or workflow automation work, in any market and language. It asks what you sell and where, checks every lead against the page it came from, scores it, and drafts outreach in the prospect's language. | 1.1.0 |

## Install

Pick a skill from the table above. The examples install `erp-crm-lead-finder`; use any skill's name instead.

**Claude Code**

```
/plugin marketplace add Filippov-Group/claude-skills
/plugin install erp-crm-lead-finder@filippov-group
```

**Skills CLI** (the installer behind [skills.sh](https://skills.sh); works with Claude Code and other coding agents, needs Node.js 22.20 or later)

```
npx skills add Filippov-Group/claude-skills --skill erp-crm-lead-finder
```

`npx skills add Filippov-Group/claude-skills --list` shows every skill in this library.

**Claude apps (web and desktop)**

Download `erp-crm-lead-finder.skill` from the [latest release](../../releases/latest) and upload it in Claude's skills settings.

**Manual**

Copy `skills/erp-crm-lead-finder` into `~/.claude/skills/`.

## How every skill is tested

- **Benchmarked before it ships.** Every new skill and every change runs on private test cases, in several markets and languages, against a baseline: plain Claude for a new skill, the published version for a change. A blind grader scores each reply against a checklist without knowing which version wrote it.
- **Published only if it wins.** It must beat the baseline by at least 0.10 on a 0 to 1 scale, not do clearly worse on any case, be picked by Claude for the right requests, and score well in at least two markets or languages. A version that fails is revised and tested again on new cases.
- **Results are public.** Scores for every published version are in [BENCHMARKS.md](BENCHMARKS.md). The test cases stay private, so they keep testing later versions fairly.
- **Checked on every pull request.** `tools/validate_skills.py` checks structure, metadata, licensing and writing rules, a security scan checks every file, and script tests run in CI.
- **Credited.** When a skill builds on someone else's work, its `CREDITS.md` names that work and includes the original license.

New skills and improvements are drafted with Claude from the best-rated open-source skills, in their own words, following the [house style](STYLE.md): one job, verified output, plain writing, explicit boundaries. Changes that pass every check are merged automatically; anything a check flags waits for a person.

## Build locally

```bash
python3 tools/validate_skills.py
python3 tools/package_skills.py
```

Packaged `.skill` files land in `dist/`.

## License

MIT, see [LICENSE](LICENSE). Some skills build on other MIT-licensed work; each skill's `CREDITS.md` lists it.
