#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""validate_repo.py — Validate bananapai-skills marketplace, showcase JSONs, and all modular skills."""

from __future__ import annotations

import json
import pathlib
import re


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    mp = json.loads((root / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    idx = json.loads((root / "skills" / "INDEX.json").read_text(encoding="utf-8"))
    json.loads((root / "showcase" / "potato-one-topic-three-formats" / "01-radar-card.json").read_text(encoding="utf-8"))
    json.loads((root / "showcase" / "potato-one-topic-three-formats" / "03-xhs-cards.json").read_text(encoding="utf-8"))

    skill_dirs = sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    assert len(skill_dirs) == idx["count"] == 20, f"Expected 20 skills, got {len(skill_dirs)}"

    bad_paths = re.compile(r"C:\\Users\\a9518|C:/Users/a9518|C:\\aiopc|C:\\全局agent", re.I)
    bad_sec = re.compile(r"open\.feishu\.cn/open-apis/bot/v2/hook/|cli_a[0-9a-z]{10,}|sk-[A-Za-z0-9]{20,}", re.I)

    for d in skill_dirs:
        assert d.name.endswith("-skill"), f"Missing -skill suffix: {d.name}"
        sm = d / "SKILL.md"
        assert sm.is_file(), f"Missing SKILL.md in {d.name}"
        txt = sm.read_text(encoding="utf-8")
        assert txt.startswith("---") and "\n---" in txt[3:], f"Bad frontmatter in {d.name}"
        fm = txt.split("---", 2)[1]
        m = re.search(r"^name:\s*(.+)$", fm, re.M)
        assert m and m.group(1).strip() == d.name, f"Frontmatter name mismatch in {d.name}"
        for f in d.rglob("*"):
            if f.is_file() and f.suffix.lower() in {".md", ".py", ".js", ".json", ".yaml", ".yml", ".txt"}:
                content = f.read_text(encoding="utf-8", errors="replace")
                assert not bad_paths.search(content), f"Local path leak in {f}"
                assert not bad_sec.search(content), f"Secret leak in {f}"

    print(f"OK: {len(skill_dirs)} skills + {len(mp['plugins'])} marketplace entries verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
