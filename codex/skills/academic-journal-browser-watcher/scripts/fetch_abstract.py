#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import json
import re
from typing import Any

import requests


UA = "academic-journal-browser-watcher/1.0"


def clean(text: str) -> str:
    value = re.sub(r"<[^>]+>", " ", text or "")
    value = html.unescape(value)
    value = re.sub(r"\s+", " ", value).strip()
    return value


def fetch_crossref(doi: str) -> dict[str, Any] | None:
    if not doi:
        return None
    try:
        res = requests.get(
            f"https://api.crossref.org/works/{requests.utils.quote(doi, safe='')}",
            headers={"User-Agent": UA, "Accept": "application/json"},
            timeout=30,
        )
        res.raise_for_status()
        return res.json().get("message") or None
    except Exception:
        return None


def extract_jsonld_abstract(html_text: str) -> str:
    for match in re.finditer(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        html_text,
        re.I | re.S,
    ):
        raw = match.group(1).strip()
        try:
            data = json.loads(raw)
        except Exception:
            continue
        stack = data if isinstance(data, list) else [data]
        while stack:
            item = stack.pop(0)
            if isinstance(item, dict):
                for key in ("abstract", "description"):
                    val = item.get(key)
                    if isinstance(val, str):
                        cleaned = clean(val)
                        if cleaned:
                            return cleaned
                for val in item.values():
                    if isinstance(val, dict):
                        stack.append(val)
                    elif isinstance(val, list):
                        stack.extend(v for v in val if isinstance(v, (dict, list)))
        continue
    return ""


def extract_meta_abstract(html_text: str) -> str:
    patterns = [
        r'<meta[^>]+name=["\']citation_abstract["\'][^>]+content=["\'](.*?)["\']',
        r'<meta[^>]+name=["\']dc\.description["\'][^>]+content=["\'](.*?)["\']',
        r'<meta[^>]+property=["\']og:description["\'][^>]+content=["\'](.*?)["\']',
        r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']',
        r'<meta[^>]+name=["\']twitter:description["\'][^>]+content=["\'](.*?)["\']',
    ]
    for pattern in patterns:
        match = re.search(pattern, html_text, re.I | re.S)
        if match:
            cleaned = clean(match.group(1))
            if cleaned:
                return cleaned
    return ""


def fetch_html(url: str) -> tuple[str, str]:
    res = requests.get(
        url,
        headers={
            "User-Agent": UA,
            "Accept": "text/html,application/xhtml+xml",
        },
        allow_redirects=True,
        timeout=30,
    )
    res.raise_for_status()
    return res.text, res.url


def resolve_abstract(doi: str, url: str) -> dict[str, str]:
    crossref = fetch_crossref(doi)
    if crossref:
      abstract = clean(crossref.get("abstract", "") or "")
      if abstract:
          return {"abstract": abstract, "source": "Crossref", "resolved_url": url or f"https://doi.org/{doi}"}

    candidates = []
    if url:
        candidates.append(url)
    if doi:
        candidates.append(f"https://doi.org/{doi}")

    seen = set()
    for candidate in candidates:
        if not candidate or candidate in seen:
            continue
        seen.add(candidate)
        try:
            html_text, resolved_url = fetch_html(candidate)
        except Exception:
            continue

        meta_abstract = extract_meta_abstract(html_text)
        if meta_abstract:
            return {"abstract": meta_abstract, "source": "Publisher HTML meta", "resolved_url": resolved_url}

        jsonld_abstract = extract_jsonld_abstract(html_text)
        if jsonld_abstract:
            return {"abstract": jsonld_abstract, "source": "Publisher JSON-LD", "resolved_url": resolved_url}

    return {"abstract": "", "source": "", "resolved_url": url or f"https://doi.org/{doi}"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--doi", default="")
    parser.add_argument("--url", default="")
    args = parser.parse_args()

    result = resolve_abstract(args.doi.strip(), args.url.strip())
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
