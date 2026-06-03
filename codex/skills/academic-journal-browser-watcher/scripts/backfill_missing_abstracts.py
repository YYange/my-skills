#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from urllib import parse, request

from openpyxl import load_workbook

from fetch_abstract import resolve_abstract


DEFAULT_WORKBOOK = Path.home() / "Desktop" / "academic-journal-subscription-tracker.xlsx"


def translate_to_chinese(text: str) -> str:
    text = (text or "").strip()
    if not text:
        return ""
    body = parse.urlencode(
        {
            "client": "gtx",
            "sl": "en",
            "tl": "zh-CN",
            "dt": "t",
            "q": text,
        }
    ).encode("utf-8")
    req = request.Request(
        "https://translate.googleapis.com/translate_a/single",
        data=body,
        headers={
            "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
            "User-Agent": "academic-journal-browser-watcher/1.0",
        },
    )
    with request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return "".join(part[0] for part in payload[0] if part and part[0]).strip()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workbook", default=str(DEFAULT_WORKBOOK))
    args = parser.parse_args()

    workbook_path = Path(args.workbook).expanduser()
    wb = load_workbook(workbook_path)
    ws = wb["Recent Papers"]

    updated = 0
    for row_idx in range(5, ws.max_row + 1):
        title = str(ws.cell(row_idx, 2).value or "").strip()
        abstract = str(ws.cell(row_idx, 3).value or "").strip()
        doi = str(ws.cell(row_idx, 11).value or "").strip()
        url = str(ws.cell(row_idx, 12).value or "").strip()
        if not title or abstract:
            continue

        result = resolve_abstract(doi, url)
        fetched = (result.get("abstract") or "").strip()
        if not fetched:
            continue

        ws.cell(row_idx, 3).value = fetched
        if not ws.cell(row_idx, 5).value:
            ws.cell(row_idx, 5).value = translate_to_chinese(fetched)

        source_used = str(ws.cell(row_idx, 16).value or "").strip()
        source_tag = result.get("source") or "Publisher fallback"
        if source_tag not in source_used:
            ws.cell(row_idx, 16).value = f"{source_used} + {source_tag}".strip(" +")
        updated += 1

    wb.save(workbook_path)
    print(json.dumps({"workbook": str(workbook_path), "updated": updated}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
