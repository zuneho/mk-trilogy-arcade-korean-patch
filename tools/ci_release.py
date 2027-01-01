#!/usr/bin/env python3
"""GitHub Actions 에서 태그를 받아 릴리즈 초안을 만든다. 원본 ROM 은 쓰지 않는다.

    python tools/ci_release.py v1.0

patch/ 의 차분으로 첨부를 다시 만들고, PC 에서 검증해 manifest 에 적은 해시와 같을 때만 올린다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
import build as B  # noqa: E402


def main(tag: str) -> int:
    manifest = B.load_manifest()
    out = ROOT / "work" / "ci"
    assets = B.package(tag, out, manifest, ROOT / "patch")
    if assets != manifest["assets"]:
        print(f"중단: 첨부 해시가 manifest 와 다르다\n만든 것 {assets}\nmanifest {manifest['assets']}", file=sys.stderr)
        return 1
    title, _, notes = (ROOT / "patch" / "release_notes.md").read_text(encoding="utf-8").partition("\n\n")
    (out / "notes.md").write_text(notes, encoding="utf-8")
    flags = ["--prerelease"] if tag.startswith("v0.") else []
    return subprocess.run(["gh", "release", "create", tag, "--draft", "--verify-tag", "--title", title,
                           "--notes-file", str(out / "notes.md"), *flags, *[str(out / n) for n in assets]], cwd=ROOT).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
