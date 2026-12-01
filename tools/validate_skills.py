#!/usr/bin/env python3
"""Check skills against the Filippov Group house style (STYLE.md).

Usage:
  python3 tools/validate_skills.py              # every skill in skills/
  python3 tools/validate_skills.py <name> ...   # only these skills

Exits 0 when every checked skill passes, 1 otherwise. Warnings never fail the run.
Standard library only, so it runs the same on a laptop and in CI.
"""
import json
import py_compile
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"

AUTHOR = "Filippov Group LLC"
MAX_LINES = 500
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
DASHES = re.compile("[–—]")
HYPE = re.compile(r"\b(powerful|seamless(ly)?|leverag(e|es|ing)|robust|cutting-edge|unlock(s|ing)?)\b", re.I)
PATH_REF = re.compile(r"\b(?:references|scripts|assets)/[\w./-]+")
COMPANY = re.compile(r"filippov", re.I)
FORBIDDEN_FILES = ("README.md", "CHANGELOG.md", "INSTALL.md", "INSTALLATION_GUIDE.md")


def parse_frontmatter(text):
    """Parse the YAML subset our frontmatter uses: `key: value` lines plus one level of nesting."""
    if not text.startswith("---\n"):
        raise ValueError("must start with a '---' frontmatter block")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter block is never closed with '---'")
    data, parent = {}, None
    for raw in text[4:end].splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        key, sep, value = raw.strip().partition(":")
        if not sep:
            raise ValueError(f"cannot read frontmatter line {raw!r}; use single-line `key: value` entries")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if raw[0] in " \t":
            if parent is None:
                raise ValueError(f"indented line {raw!r} has no parent key")
            data[parent][key] = value
        elif value == "":
            data[key], parent = {}, key
        else:
            data[key], parent = value, None
    return data


def load_marketplace(errors):
    try:
        market = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as ex:
        errors.append(f"{MARKETPLACE.relative_to(ROOT)}: cannot read ({ex})")
        return {}
    entries = {}
    for p in market.get("plugins", []):
        name = p.get("name", "")
        if name in entries:
            errors.append(f"marketplace.json: plugin {name!r} is listed twice")
        entries[name] = p
        for s in p.get("skills", []):
            if not (ROOT / s).joinpath("SKILL.md").is_file():
                errors.append(f"marketplace.json: plugin {name!r} points to {s}, which has no SKILL.md")
    return entries


def check_skill(d, market):
    errors, warnings = [], []
    rel = d.relative_to(ROOT).as_posix()
    skill_md = d / "SKILL.md"
    if not skill_md.is_file():
        return [f"{rel}: SKILL.md is missing"], warnings
    text = skill_md.read_text(encoding="utf-8")
    try:
        fm = parse_frontmatter(text)
    except ValueError as ex:
        return [f"{rel}/SKILL.md: {ex}"], warnings

    name = fm.get("name", "")
    if name != d.name:
        errors.append(f"{rel}: frontmatter name {name!r} must match the folder name {d.name!r}")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{rel}: name must be kebab-case and at most 64 characters")

    desc = fm.get("description", "")
    if not desc:
        errors.append(f"{rel}: description is missing")
    else:
        if len(desc) > 1024:
            errors.append(f"{rel}: description is {len(desc)} characters, the limit is 1024")
        if "use this skill" not in desc.lower():
            errors.append(f"{rel}: description must say when to use it (\"Use this skill whenever ...\")")
        if "<" in desc or ">" in desc:
            errors.append(f"{rel}: description must not contain angle brackets")

    if not fm.get("license", "").startswith("MIT"):
        errors.append(f"{rel}: license must be MIT (\"license: MIT. Complete terms in LICENSE.txt\")")
    comp = fm.get("compatibility")
    if isinstance(comp, str) and len(comp) > 500:
        errors.append(f"{rel}: compatibility is {len(comp)} characters, the limit is 500")

    meta = fm.get("metadata")
    version = ""
    if not isinstance(meta, dict):
        errors.append(f"{rel}: metadata block with author and version is missing")
    else:
        if meta.get("author") != AUTHOR:
            errors.append(f"{rel}: metadata.author must be {AUTHOR!r}")
        version = meta.get("version", "")
        if not SEMVER_RE.match(version):
            errors.append(f"{rel}: metadata.version {version!r} is not a semantic version like \"1.0.0\"")

    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"{rel}/SKILL.md: {lines} lines, the limit is {MAX_LINES}; move detail into references/")

    lic = d / "LICENSE.txt"
    if not lic.is_file() or AUTHOR not in lic.read_text(encoding="utf-8"):
        errors.append(f"{rel}: LICENSE.txt with the {AUTHOR} copyright is missing")
    for f in FORBIDDEN_FILES:
        if (d / f).exists():
            errors.append(f"{rel}: remove {f}; docs for people belong at the repository root")

    ref_dir = d / "references"
    if ref_dir.is_dir():
        for ref in sorted(p for p in ref_dir.rglob("*") if p.is_file()):
            r = ref.relative_to(d).as_posix()
            if r not in text:
                errors.append(f"{rel}: {r} is never named in SKILL.md, so Claude will never read it")
    for m in PATH_REF.finditer(text):
        p = m.group(0).rstrip(".,;:)`'\"")
        if not (d / p).exists():
            errors.append(f"{rel}/SKILL.md points to {p}, which does not exist")

    for md in sorted(d.rglob("*.md")):
        for n, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            where = f"{md.relative_to(ROOT).as_posix()}:{n}"
            if DASHES.search(line):
                errors.append(f"{where}: em or en dash; use a comma, colon or full stop")
            h = HYPE.search(line)
            if h:
                warnings.append(f"{where}: hype word {h.group(0)!r}")

    # Skills are universal (STYLE.md section 1): the company belongs in metadata, LICENSE.txt and CREDITS.md only.
    instructions = {f"{rel}/SKILL.md": text[text.find("\n---", 4) + 4:]}
    for md in sorted(d.rglob("*.md")):
        if md.name not in ("SKILL.md", "CREDITS.md"):
            instructions[md.relative_to(ROOT).as_posix()] = md.read_text(encoding="utf-8")
    for where, body in instructions.items():
        if COMPANY.search(body):
            errors.append(f"{where}: names the company; skills are universal, so keep it to metadata, LICENSE.txt and CREDITS.md")

    with tempfile.TemporaryDirectory() as tmp:
        for py in sorted(d.rglob("*.py")):
            try:
                py_compile.compile(str(py), cfile=str(Path(tmp) / "x.pyc"), doraise=True)
            except py_compile.PyCompileError as ex:
                errors.append(f"{py.relative_to(ROOT).as_posix()}: does not compile ({ex.msg.strip()})")

    entry = market.get(name)
    if entry is None:
        errors.append(f"{rel}: no plugin entry named {name!r} in .claude-plugin/marketplace.json")
    else:
        if entry.get("version") != version:
            errors.append(f"{rel}: marketplace.json version {entry.get('version')!r} differs from metadata.version {version!r}")
        if f"./skills/{d.name}" not in entry.get("skills", []):
            errors.append(f"{rel}: marketplace.json entry must list ./skills/{d.name}")
    return errors, warnings


def main(argv):
    errors_global = []
    market = load_marketplace(errors_global)
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    if argv:
        dirs = [d for d in dirs if d.name in argv]
        missing = set(argv) - {d.name for d in dirs}
        errors_global += [f"no skill folder named {m!r}" for m in sorted(missing)]
    if not dirs and not argv:
        errors_global.append("no skills found in skills/")
    for name in sorted(set(market) - {d.name for d in dirs}):
        if not argv:
            errors_global.append(f"marketplace.json lists {name!r} but skills/{name} does not exist")

    failed = bool(errors_global)
    for e in errors_global:
        print(f"ERROR {e}")
    for d in dirs:
        errors, warnings = check_skill(d, market)
        print(f"{'FAIL' if errors else 'PASS'} {d.name}")
        for e in errors:
            print(f"  ERROR {e}")
        for w in warnings:
            print(f"  warn  {w}")
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
