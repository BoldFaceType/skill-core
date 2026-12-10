#!/usr/bin/env python3
"""
lock_own.py -- Hash manifest for first-party (own) skills under toolkit/skills/.

Own skills are authored in this repo, so they have no upstream commit or
vendoring step. The manifest records a sha256 per file so verify_core.py can
detect accidental drift. Adding a skill file requires re-running this script.

Usage:
    python scripts/lock_own.py            # rewrite skill-core/own.json
    python scripts/lock_own.py --check    # exit 1 if manifest is stale
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path("toolkit/skills")
MANIFEST = Path("skill-core/own.json")


def build() -> dict:
    files = {}
    for p in sorted(ROOT.rglob("*")):
        if p.is_file():
            files[p.as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return {"schema_version": 1, "source": "own", "license": "repo-owned",
            "files": files}


def main() -> int:
    current = build()
    if "--check" in sys.argv:
        try:
            stored = json.loads(MANIFEST.read_text(encoding="utf-8"))
        except OSError:
            print(f"FAIL missing {MANIFEST}", file=sys.stderr)
            return 1
        if stored != current:
            print(f"FAIL {MANIFEST} is stale; run scripts/lock_own.py",
                  file=sys.stderr)
            return 1
        print(f"own skills OK ({len(current['files'])} files)")
        return 0
    MANIFEST.write_text(json.dumps(current, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {MANIFEST} ({len(current['files'])} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
