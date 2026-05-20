#!/usr/bin/env python3
"""Validate the Hub Planner Hermes skill package."""

from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "productivity" / "hub-planner" / "SKILL.md"
REQUIRED_SECTIONS = [
    "# Hub Planner",
    "## Overview",
    "## When to Use",
    "## Research Workflow",
    "## Hub Blueprint Format",
    "## Common Pitfalls",
    "## Verification Checklist",
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def main() -> None:
    if not SKILL.exists():
        fail(f"missing {SKILL.relative_to(ROOT)}")
    content = SKILL.read_text(encoding="utf-8")
    if not content.startswith("---"):
        fail("frontmatter must start at byte 0 with ---")
    parts = content.split("\n---\n", 1)
    if len(parts) != 2:
        fail("frontmatter closing delimiter not found")
    frontmatter_text = parts[0][3:]
    body = parts[1]
    if not body.strip():
        fail("body is empty")
    if yaml is not None:
        data = yaml.safe_load(frontmatter_text)
        if not isinstance(data, dict):
            fail("frontmatter must be a YAML mapping")
        for key in ["name", "description", "version", "author", "license"]:
            if not data.get(key):
                fail(f"missing frontmatter field: {key}")
        if data["name"] != "hub-planner":
            fail("name must be hub-planner")
        if len(data["description"]) > 1024:
            fail("description is longer than 1024 characters")
    else:
        for key in ["name:", "description:"]:
            if key not in frontmatter_text:
                fail(f"missing frontmatter marker: {key}")
    for section in REQUIRED_SECTIONS:
        if section not in content:
            fail(f"missing required section: {section}")
    print("OK: Hub Planner skill package is valid")


if __name__ == "__main__":
    main()
