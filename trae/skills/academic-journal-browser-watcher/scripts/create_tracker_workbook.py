#!/usr/bin/env python3
"""Create a journal tracker workbook on the user's Desktop by default."""

from __future__ import annotations

import argparse
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo


DEFAULT_FILENAME = "academic-journal-subscription-tracker.xlsx"
HEADER_FILL = PatternFill(fill_type="solid", fgColor="0F5B78")
HEADER_FONT = Font(color="FFFFFF", bold=True)
TITLE_FONT = Font(size=16, bold=True, color="1F2A44")

JOURNAL_ROWS = [
    ["Yes", "A", "Marketing", "Journal of Marketing", "SAGE / AMA", "https://journals.sagepub.com/home/jmx", "https://journals.sagepub.com/home/jmx", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Home page exposes Current issue, OnlineFirst, and Accepted manuscripts."],
    ["Yes", "A", "Marketing", "Journal of Marketing Research", "SAGE / AMA", "https://journals.sagepub.com/home/mrj", "https://journals.sagepub.com/home/mrj", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Home page exposes Current issue, OnlineFirst, and Accepted manuscripts."],
    ["Yes", "A", "Consumer Research", "Journal of Consumer Research", "Oxford Academic", "https://academic.oup.com/jcr", "https://academic.oup.com/jcr", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Home page exposes latest articles, advance articles, and alerts."],
    ["Yes", "A", "Marketing", "Journal of the Academy of Marketing Science", "Springer Nature", "https://link.springer.com/journal/11747", "https://link.springer.com/journal/11747", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Monitor new articles and issue updates from the journal landing page."],
    ["Yes", "A", "Marketing", "Journal of Business Research", "Elsevier / ScienceDirect", "https://www.sciencedirect.com/journal/journal-of-business-research", "https://www.sciencedirect.com/journal/journal-of-business-research", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Landing page exposes latest published articles and journal issues."],
    ["Yes", "A", "Marketing", "Psychology & Marketing", "Wiley", "https://onlinelibrary.wiley.com/journal/15206793", "https://onlinelibrary.wiley.com/journal/15206793", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Use the Wiley journal home first; move to a logged-in browser only if access flow blocks automation."],
    ["Yes", "A", "Marketing", "International Journal of Research in Marketing", "Elsevier / ScienceDirect", "https://www.sciencedirect.com/journal/international-journal-of-research-in-marketing", "https://www.sciencedirect.com/journal/international-journal-of-research-in-marketing", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Landing page exposes latest published articles and articles in press."],
    ["Yes", "B", "Information Systems", "Decision Support Systems", "Elsevier / ScienceDirect", "https://www.sciencedirect.com/journal/decision-support-systems", "https://www.sciencedirect.com/journal/decision-support-systems", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Landing page exposes latest published articles and articles in press."],
    ["Yes", "B", "Information Systems", "Information & Management", "Elsevier / ScienceDirect", "https://www.sciencedirect.com/journal/information-and-management", "https://www.sciencedirect.com/journal/information-and-management", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Landing page exposes latest published articles and articles in press."],
    ["Yes", "B", "E-commerce / Information Systems", "Electronic Commerce Research and Applications", "Elsevier / ScienceDirect", "https://www.sciencedirect.com/journal/electronic-commerce-research-and-applications", "https://www.sciencedirect.com/journal/electronic-commerce-research-and-applications", "Journal page + Crossref + OpenAlex", "Use logged-in browser only if login state or alert interaction is required", "Daily", "", "", 0, "Ready", "Landing page exposes latest published articles and articles in press."],
]

TRACKER_HEADERS = [
    "Active", "Priority", "Cluster", "Journal", "Publisher", "Official Journal URL",
    "Monitoring Entry URL", "Public Metadata Route", "Chrome/Login Rule", "Frequency",
    "Last Checked", "Last New Paper Date", "New Papers Since Last Check", "Current Status", "Notes",
]

PAPER_HEADERS = [
    "First Seen", "Title", "Abstract", "Title Translation", "Abstract Translation",
    "Journal", "Authors", "Article Type", "Publication Stage", "Publication Date",
    "DOI", "URL", "Relevance Score", "Relevance Tier", "Matched Topics",
    "Source Used", "Verified", "Notes",
]

KEYWORD_ROWS = [
    ["AI", "Core AI", 5, "Yes", ""],
    ["generative AI", "Core AI", 5, "Yes", ""],
    ["AIGC", "Core AI", 5, "Yes", ""],
    ["machine learning", "Methods", 4, "Yes", ""],
    ["NLP", "Methods", 4, "Yes", ""],
    ["online reviews", "Digital Commerce", 4, "Yes", ""],
    ["e-commerce", "Digital Commerce", 4, "Yes", ""],
    ["platform research", "Digital Commerce", 4, "Yes", ""],
    ["information systems", "Information Systems", 4, "Yes", ""],
    ["consumer engagement", "Marketing", 3, "Yes", ""],
    ["social media", "Marketing", 3, "Yes", ""],
    ["branding", "Marketing", 3, "Yes", ""],
    ["podcast", "Audio", 2, "Yes", ""],
    ["audio marketing", "Audio", 2, "Yes", ""],
]


def desktop_default() -> Path:
    return Path.home() / "Desktop" / DEFAULT_FILENAME


def style_header(ws, row: int, width_map: dict[int, int] | None = None) -> None:
    for cell in ws[row]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
    if width_map:
        for idx, width in width_map.items():
            ws.column_dimensions[chr(64 + idx)].width = width


def add_table(ws, name: str, ref: str) -> None:
    table = Table(displayName=name, ref=ref)
    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(table)


def build_workbook() -> Workbook:
    wb = Workbook()
    tracker = wb.active
    tracker.title = "Journal Tracker"
    tracker["A1"] = "Academic Journal Subscription Tracker"
    tracker["A1"].font = TITLE_FONT
    tracker["A2"] = "Track subscribed journals here. Prefer public metadata; use a logged-in browser only when needed."
    tracker.append([])
    tracker.append(TRACKER_HEADERS)
    for row in JOURNAL_ROWS:
        tracker.append(row)
    style_header(tracker, 4)
    add_table(tracker, "JournalTracker", f"A4:O{4 + len(JOURNAL_ROWS)}")

    recent = wb.create_sheet("Recent Papers")
    recent["A1"] = "Recent Papers Log"
    recent["A1"].font = TITLE_FONT
    recent["A2"] = "Log only verified papers here. Capture metadata after source verification."
    recent.append([])
    recent.append(PAPER_HEADERS)
    recent.append([""] * len(PAPER_HEADERS))
    style_header(recent, 4)
    add_table(recent, "RecentPapers", "A4:R5")

    keywords = wb.create_sheet("Ranking Keywords")
    keywords["A1"] = "Ranking Keywords"
    keywords["A1"].font = TITLE_FONT
    keywords["A2"] = "Adjust terms and weights to refine prioritization."
    keywords.append([])
    keywords.append(["Keyword", "Theme", "Weight", "Include", "Notes"])
    for row in KEYWORD_ROWS:
        keywords.append(row)
    style_header(keywords, 4)
    add_table(keywords, "RankingKeywords", f"A4:E{4 + len(KEYWORD_ROWS)}")

    return wb


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=str(desktop_default()))
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output = Path(args.output).expanduser()
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists() and not args.overwrite:
        raise SystemExit(f"Refusing to overwrite existing file: {output}")
    wb = build_workbook()
    wb.save(output)
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
