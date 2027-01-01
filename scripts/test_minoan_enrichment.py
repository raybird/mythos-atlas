#!/usr/bin/env python3
"""Tests for the Minoan enrichment round: Aphaia / KN Fp 1 / the sacred cauldron.

Same contract as test_polynesian_enrichment.py: every enrichment page must
exist, keep heading hierarchy, stay >= 300 body chars, carry a non-empty citation
section, include a cross-cultural section, be indexed in its own directory
README, and never be parked in scripts/citation_baseline.txt.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import page_meta

ROOT = Path(__file__).resolve().parent.parent
CULTURE = "minoan"

NEW_PAGES = {
    "gods": ["Aphaia.md"],
    "stories": ["the-priestess-of-the-winds.md"],
    "comparisons": ["sacred-cauldron-and-ding-cross-cultural-comparative.md"],
}

# Facts the new pages must not get wrong (see references/citation-standard.md).
REQUIRED_FACTS = {
    "gods/Aphaia.md": ["Pausanias", "2.30.3", "Britomartis", "Diktynna"],
    "stories/the-priestess-of-the-winds.md": [
        "KN Fp(1) 1",
        "a-ne-mo i-je-re-ja",
        "pa-si-te-o-i",
        "po-ti-ni-ja",
    ],
    "comparisons/sacred-cauldron-and-ding-cross-cultural-comparative.md": [
        "PY Ta 641",
        "PY Ta 709",
        "左傳",
        "9.81",
    ],
}

# Claims that are unproven or demonstrably wrong; must never appear.
FORBIDDEN_FACTS = {
    "gods/Aphaia.md": ["a-pa-ta-wa"],
    "stories/the-priestess-of-the-winds.md": [],
    "comparisons/sacred-cauldron-and-ding-cross-cultural-comparative.md": [],
}

REF_PATTERN = page_meta.REF_HEADING

CROSS_CULTURAL_PATTERN = re.compile(r"^#{2,4}\s*跨文化", re.MULTILINE)

ENGLISH_TITLE_PATTERN = re.compile(r"[(（]([^)）]+)[)）]\s*$")

CITATION_BASELINE = ROOT / "scripts" / "citation_baseline.txt"


def count_body_chars(text: str) -> int:
    lines = page_meta.plain_body(text).split("\n")
    body_lines = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("#"):
            continue
        if stripped.startswith("- **") and "：" in stripped:
            continue
        if stripped == "---":
            continue
        body_lines.append(stripped)
    return len("".join(body_lines))


def test_file_exists(path: Path) -> bool:
    return path.exists()


def test_heading_hierarchy(text: str) -> bool:
    headings = [
        (i, l.strip())
        for i, l in enumerate(text.split("\n"), 1)
        if l.strip().startswith("#")
    ]
    if not headings:
        return False
    first_level = len(headings[0][1]) - len(headings[0][1].lstrip("#"))
    if first_level != 1:
        return False
    prev = 1
    for ln, h in headings[1:]:
        level = len(h) - len(h.lstrip("#"))
        if level > prev + 1:
            return False
        prev = level
    return True


def test_min_length(text: str, min_chars: int = 300) -> bool:
    return count_body_chars(text) >= min_chars


def test_has_citation(text: str) -> bool:
    matches = list(REF_PATTERN.finditer(text))
    if not matches:
        return False
    remaining = text[matches[-1].end():].strip()
    ref_lines = sum(
        1
        for l in remaining.split("\n")
        if l.strip() and not l.strip().startswith("#") and not l.strip().startswith(">")
    )
    return ref_lines > 0


def test_has_cross_cultural(text: str) -> bool:
    return bool(CROSS_CULTURAL_PATTERN.search(text))


def test_indexed_in_readme(category: str, filename: str) -> bool:
    index = ROOT / "cultures" / CULTURE / category / "README.md"
    if not index.exists():
        return False
    return filename in unquote(index.read_text(encoding="utf-8"))


def test_not_baselined(path: Path) -> bool:
    if not CITATION_BASELINE.exists():
        return True
    baselined = {
        line.strip()
        for line in CITATION_BASELINE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    }
    return str(path.relative_to(ROOT)) not in baselined


def test_required_facts(text: str, rel: str) -> list:
    return [f for f in REQUIRED_FACTS.get(rel, []) if f not in text]


def test_forbidden_facts(text: str, rel: str) -> list:
    return [f for f in FORBIDDEN_FACTS.get(rel, []) if f in text]


def find_duplicate_english_titles(category: str):
    seen: dict = {}
    for path in sorted((ROOT / "cultures" / CULTURE / category).glob("*.md")):
        if path.name == "README.md":
            continue
        h1 = page_meta.h1(path.read_text(encoding="utf-8"))
        match = ENGLISH_TITLE_PATTERN.search(h1)
        if not match:
            continue
        key = match.group(1).strip().lower()
        seen.setdefault(key, []).append(path.name)
    return {k: v for k, v in seen.items() if len(v) > 1}


def main():
    errors = []

    for category, files in NEW_PAGES.items():
        for filename in files:
            path = ROOT / "cultures" / CULTURE / category / filename
            label = f"{category}/{filename}"
            rel = f"{category}/{filename}"

            if not test_file_exists(path):
                errors.append(f"[FAIL] {label}: file does not exist")
                continue

            text = path.read_text(encoding="utf-8")
            char_count = count_body_chars(text)
            missing = test_required_facts(text, rel)
            forbidden = test_forbidden_facts(text, rel)
            checks = [
                (test_heading_hierarchy(text), "heading hierarchy broken"),
                (test_min_length(text), f"body too short ({char_count} chars, need >= 300)"),
                (category == "comparisons" or test_has_citation(text), "missing or empty citation section"),
                (test_has_cross_cultural(text), "no cross-cultural section"),
                (test_indexed_in_readme(category, filename), "not listed in directory README.md"),
                (test_not_baselined(path), "new page is parked in citation_baseline.txt"),
                (not missing, f"missing required evidence: {', '.join(missing)}"),
                (not forbidden, f"unsupported claim present: {', '.join(forbidden)}"),
            ]
            failed = False
            for ok, message in checks:
                if not ok:
                    errors.append(f"[FAIL] {label}: {message}")
                    failed = True
            print(
                f"  {label}: {char_count} chars — "
                f"{'FAIL' if failed else 'PASS'}"
            )

    for category in ("gods", "stories", "comparisons"):
        for title, files in find_duplicate_english_titles(category).items():
            errors.append(
                f"[FAIL] {CULTURE}/{category}: {len(files)} pages claim the same English title "
                f"“{title}” — {', '.join(files)}"
            )

    if errors:
        print(f"\n{len(errors)} test(s) FAILED:")
        for e in errors:
            print(f"  {e}")
        sys.exit(1)
    else:
        print("\nAll tests PASSED.")
        sys.exit(0)


if __name__ == "__main__":
    main()
