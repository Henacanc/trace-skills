#!/usr/bin/env python3
"""Builds index.json from skills/<name>/: every .md and .txt file, pinned by sha256 and size.

    python3 tools/build_index.py           write index.json
    python3 tools/build_index.py --check   fail if index.json is out of date (CI)

Each skill folder holds meta.json ({"version", "description"}), CLAUDE.md, and up to 15
more .md/.txt files. The rules match what `trace skill install` accepts, so a skill that
builds here installs.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,38}[a-z0-9])?$")
PART = re.compile(r"^[A-Za-z0-9_-][A-Za-z0-9._-]{0,63}$")
MAX_FILE, MAX_TOTAL, MAX_FILES = 128 * 1024, 512 * 1024, 16


def fail(msg):
    sys.exit(f"build_index: {msg}")


def skill(folder: Path):
    name = folder.name
    if not NAME.match(name):
        fail(f"{name!r} isn't a skill name: lowercase letters, digits and dashes")
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    if not re.match(r"^\d+\.\d+\.\d+$", meta.get("version", "")):
        fail(f"{name}: meta.json needs a version like 1.0.0")
    if not meta.get("description", "").strip():
        fail(f"{name}: meta.json needs a description")
    files, total = [], 0
    for p in sorted(folder.rglob("*")):
        rel = p.relative_to(folder).as_posix()
        if p.is_dir() or rel == "meta.json":
            continue
        parts = rel.split("/")
        if p.is_symlink() or not (1 <= len(parts) <= 3) or not all(PART.match(x) for x in parts) \
                or not rel.endswith((".md", ".txt")):
            fail(f"{name}/{rel}: only .md and .txt files, at most 3 folders deep, no hidden names or links")
        body = p.read_bytes()
        body.decode("utf-8")  # text only
        if len(body) > MAX_FILE:
            fail(f"{name}/{rel} is {len(body)} bytes; the limit is {MAX_FILE}")
        total += len(body)
        files.append({"path": rel, "sha256": hashlib.sha256(body).hexdigest(), "size": len(body)})
    if not any(f["path"] == "CLAUDE.md" for f in files):
        fail(f"{name} has no CLAUDE.md")
    if len(files) > MAX_FILES or total > MAX_TOTAL:
        fail(f"{name} has {len(files)} files, {total} bytes; limits are {MAX_FILES} files, {MAX_TOTAL} bytes")
    return {"name": name, "version": meta["version"], "description": meta["description"].strip(), "files": files}


def main():
    skills = [skill(d) for d in sorted((ROOT / "skills").iterdir()) if d.is_dir()]
    out = json.dumps({"version": 1, "skills": skills}, indent=2) + "\n"
    target = ROOT / "index.json"
    if "--check" in sys.argv:
        if not target.exists() or target.read_text(encoding="utf-8") != out:
            fail("index.json is out of date: run python3 tools/build_index.py and commit it")
        print(f"index.json is current ({len(skills)} skills)")
    else:
        target.write_text(out, encoding="utf-8")
        print(f"wrote index.json ({len(skills)} skills)")


if __name__ == "__main__":
    main()
