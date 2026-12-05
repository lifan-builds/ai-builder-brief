"""Executable repository invariants replacing prose rules in AGENTS.md and SKILL.md."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
RAW_OPENAI_KEY_RE = re.compile(r"\bsk-(?:proj-|live-|ant-)?[A-Za-z0-9_-]{20,}\b")


def test_no_raw_api_keys_or_launchd_daemons_tracked() -> None:
    tracked = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "ls-files"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()

    for rel in tracked:
        assert not rel.endswith(".plist"), f"Retired launchd plist must not be tracked: {rel}"
        if rel.startswith("history/") or not rel.endswith((".py", ".yml", ".yaml", ".json", ".sh", ".md")):
            continue
        text = (REPO_ROOT / rel).read_text(encoding="utf-8")
        assert not RAW_OPENAI_KEY_RE.search(text), f"Hardcoded sk-* key found in {rel}"


def test_publish_skill_frontmatter_and_size_budget() -> None:
    skill = (
        REPO_ROOT / ".agents" / "skills" / "ai-builder-brief-publish" / "SKILL.md"
    ).read_text(encoding="utf-8")
    assert skill.startswith("---\n")
    assert "name: ai-builder-brief-publish" in skill
    assert "description:" in skill
    assert len(skill.encode("utf-8")) <= 1500, "Keep publish SKILL.md slim (<=1.5 KB)"
    assert (REPO_ROOT / "SOURCE_POLICY.md").is_file()
