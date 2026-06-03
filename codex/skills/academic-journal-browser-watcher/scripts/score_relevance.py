#!/usr/bin/env python3
"""Score journal-paper relevance against configurable keyword rules.

Usage:
  echo '{"title":"...", "abstract":"...", "rules":[...]}' | score_relevance.py

If no rules are provided, built-in defaults are used as a fallback.
"""

from __future__ import annotations

import json
import re
import sys
from collections import OrderedDict


DEFAULT_RULES = [
    {"keyword": "ai", "theme": "Core AI", "weight": 5},
    {"keyword": "generative ai", "theme": "Core AI", "weight": 5},
    {"keyword": "aigc", "theme": "Core AI", "weight": 5},
    {"keyword": "machine learning", "theme": "Methods", "weight": 4},
    {"keyword": "nlp", "theme": "Methods", "weight": 4},
    {"keyword": "online reviews", "theme": "Digital Commerce", "weight": 4},
    {"keyword": "e-commerce", "theme": "Digital Commerce", "weight": 4},
    {"keyword": "platform research", "theme": "Digital Commerce", "weight": 4},
    {"keyword": "information systems", "theme": "Information Systems", "weight": 4},
    {"keyword": "consumer engagement", "theme": "Marketing", "weight": 3},
    {"keyword": "social media", "theme": "Marketing", "weight": 3},
    {"keyword": "branding", "theme": "Marketing", "weight": 3},
    {"keyword": "podcast", "theme": "Audio", "weight": 2},
    {"keyword": "audio marketing", "theme": "Audio", "weight": 2},
]


def tier_for(score: int) -> str:
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    if score >= 1:
        return "Low"
    return "Ignore"


def main() -> int:
    payload = json.load(sys.stdin)
    title = payload.get("title", "") or ""
    abstract = payload.get("abstract", "") or ""
    rules = payload.get("rules") or DEFAULT_RULES

    haystack = f"{title}\n{abstract}".lower()
    score = 0
    matched_keywords = []
    matched_themes = OrderedDict()

    for rule in rules:
        keyword = str(rule.get("keyword", "")).strip().lower()
        if not keyword:
            continue
        pattern = re.compile(rf"(?<![a-z0-9]){re.escape(keyword)}(?![a-z0-9])")
        if pattern.search(haystack):
            weight = int(rule.get("weight", 0) or 0)
            score += weight
            matched_keywords.append(keyword)
            theme = str(rule.get("theme", "")).strip()
            if theme:
                matched_themes[theme] = True

    result = {
        "score": score,
        "tier": tier_for(score),
        "matched_keywords": matched_keywords,
        "matched_themes": list(matched_themes.keys()),
    }
    json.dump(result, sys.stdout, ensure_ascii=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
