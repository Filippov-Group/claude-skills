#!/usr/bin/env python3
"""Zip each skill into dist/<name>.skill, the file the Claude apps accept as an upload.

Usage:
  python3 tools/package_skills.py              # every skill in skills/
  python3 tools/package_skills.py <name> ...   # only these skills

Run tools/validate_skills.py first: this script packages, it does not check.
The zips are reproducible (fixed timestamps, sorted entries), so an unchanged skill
produces a byte-identical file.
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"
SKIP_PARTS = {"__pycache__", ".git"}
SKIP_NAMES = {".DS_Store"}
FIXED_TIME = (1980, 1, 1, 0, 0, 0)


def package(d):
    out = DIST / f"{d.name}.skill"
    files = sorted(
        p for p in d.rglob("*")
        if p.is_file()
        and not SKIP_PARTS & set(p.relative_to(d).parts)
        and p.name not in SKIP_NAMES
        and p.suffix != ".pyc"
    )
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            info = zipfile.ZipInfo((Path(d.name) / p.relative_to(d)).as_posix(), date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (p.stat().st_mode & 0o777) << 16
            z.writestr(info, p.read_bytes())
    return out, len(files)


def main(argv):
    dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if argv:
        dirs = [d for d in dirs if d.name in argv]
    if not dirs:
        print("no skills to package", file=sys.stderr)
        return 1
    DIST.mkdir(exist_ok=True)
    for d in dirs:
        out, n = package(d)
        print(f"{out.relative_to(ROOT)}  ({n} files, {out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
