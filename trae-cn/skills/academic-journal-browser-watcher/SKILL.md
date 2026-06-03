---
name: academic-journal-browser-watcher
description: Monitor subscribed academic journals and publisher pages for new papers, especially when an agent needs to create or update a journal tracker workbook, append verified latest or online-first articles, rank relevance for AI/marketing/e-commerce topics, or use a logged-in browser session only when login state or page interaction is required.
---

# Academic Journal Browser Watcher

## Overview

Monitor subscribed journals from a workbook, collect only verified paper metadata, and write updates back into the workbook. Prefer public metadata sources such as the official journal page, Crossref, and OpenAlex before using browser automation.

## Default Workbook

Use this workbook unless the user provides another path:

`~/Desktop/academic-journal-subscription-tracker.xlsx`

Expand `~` to the current user's home directory at runtime instead of hardcoding a machine-specific path.

Expect three sheets:

- `Journal Tracker`: source of truth for subscribed journals
- `Recent Papers`: append-only log of verified new papers
- `Ranking Keywords`: configurable relevance terms and weights

Read [references/journal-sources.md](references/journal-sources.md) when the workbook contains the default journal set or when a URL in the workbook is missing.

## First-Run Behavior

If the workbook does not exist, create it first instead of asking the user to prepare one.

Preferred default:

- create `academic-journal-subscription-tracker.xlsx` on the user's Desktop
- prefill `Journal Tracker` with the default journals from `references/journal-sources.md`
- create empty `Recent Papers` and `Ranking Keywords` sheets

If Python is available, run `scripts/create_tracker_workbook.py` with either the user-provided path or the Desktop default. If the environment cannot create `.xlsx`, create the best available tabular fallback and clearly tell the user what was created.

## Workflow

1. Ensure the workbook exists; create it on first use if needed.
2. Open the workbook and read `Journal Tracker`.
3. Process only rows where `Active` is `Yes`.
4. Start from `Monitoring Entry URL` and `Public Metadata Route`.
5. Prefer public sources in this order:
   `Official journal page -> Crossref -> OpenAlex`
6. Use a logged-in browser session only if:
   the journal page requires login state, article alerts require interaction, or the page cannot be inspected reliably through public HTML alone.
7. In Codex, prefer the Codex Chrome extension when a logged-in browser is needed. In other environments, use the available browser automation or clearly report the limitation.
8. If no suitable browser session is available in the current run, do not guess. Update `Current Status` or `Notes` to reflect the blocker.
9. Before appending anything, deduplicate against `Recent Papers` by DOI first, then URL, then normalized title.
10. Treat abstract retrieval as a required ingestion step, not an optional enhancement. If Crossref or OpenAlex does not provide an abstract, continue to the DOI landing page and publisher article page to extract it from public metadata.
11. Translate each appended paper's title and abstract into Chinese and write them into the translation columns.
12. Append only verified papers to `Recent Papers`.
13. Update the matching row in `Journal Tracker` with:
   `Last Checked`, `Last New Paper Date`, `New Papers Since Last Check`, and `Current Status`.

## Required Metadata

For each new paper, extract only what is actually present in the source or corroborated by public metadata:

- `Title`
- `Title Translation`
- `Abstract`
- `Abstract Translation`
- `Authors`
- `Journal`
- `Publication Date`
- `DOI`
- `URL`
- `Article Type`
- `Publication Stage`

Do not fabricate missing fields.

`Abstract` and `Abstract Translation` require extra care:

- Try `Crossref` first.
- If `Crossref` lacks an abstract, try `OpenAlex`.
- If both are empty, fetch the DOI landing page or publisher article page and extract the abstract from public HTML metadata or structured data.
- Do not append a new paper as completed if the abstract is still missing after these public-source checks. Mark the journal row as blocked or partially complete and record which papers were skipped for missing abstracts.

When `Title` or `Abstract` is present, populate the Chinese translation columns during ingestion.

## Relevance Ranking

Use `Ranking Keywords` as the primary scoring source. Rank papers against themes such as AI, generative AI, AIGC, online reviews, e-commerce, consumer engagement, social media, branding, podcast, audio marketing, platform research, machine learning, NLP, and information systems.

For each appended paper, populate:

- `Relevance Score`
- `Relevance Tier`
- `Matched Topics`

If batch scoring is useful, run `scripts/score_relevance.py` with text from the title and abstract. Prefer workbook keywords when available; the script's built-in defaults are only a fallback.

## Output Rules

Write updates back into the workbook first. If the user or automation also asks for exports, create:

- `weekly_digest.md`
- `latest_papers.csv`
- optional `latest_papers.bib`

Generate these artifacts from verified workbook data, not from unverified page snippets.

## Source Discipline

- Prefer the official journal page for article stage and publisher-specific labels such as `OnlineFirst`, `Advance articles`, `Articles in press`, or `Accepted manuscripts`.
- Prefer Crossref or OpenAlex to confirm DOI, title, author list, publication date, and abstract when the journal page is incomplete.
- If the public metadata APIs omit the abstract, use the resolved DOI landing page or publisher article page as the next fallback before concluding the abstract is unavailable.
- Treat alert or login-only areas as optional enrichment, not as the sole source of truth.
- Record blockers explicitly instead of silently skipping them.

## Completion Check

Finish only when all active journals have been checked or explicitly marked blocked for this run, the workbook has been updated, every new paper row is deduplicated and source-verified, and every appended paper includes an abstract unless the row is explicitly marked blocked for missing abstract retrieval.
