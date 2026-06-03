---
name: gs-researcher
description: Google Scholar research assistant for literature search, advanced filtering, citation tracking, full-text lookup, pagination, and Zotero export. Use when Codex needs a single entrypoint to work through Google Scholar research tasks end to end.
---

# Google Scholar Research Assistant

Use this skill as the coordinator for the Google Scholar skill set:
- `gs-search`
- `gs-advanced-search`
- `gs-cited-by`
- `gs-fulltext`
- `gs-navigate-pages`
- `gs-export`

## Prerequisites

- Ensure Chrome is available through a Chrome DevTools MCP server before starting.
- Ensure the browser can open `https://scholar.google.com/`.
- If the Chrome DevTools tools are unavailable in the current environment, stop and tell the user that this skill requires them.

## Workflow

1. Identify the user's goal: keyword search, filtered search, citation tracing, full-text access, pagination, export, or a multi-step combination.
2. If needed, open or select a Google Scholar page in Chrome.
3. Delegate the concrete step to the matching `gs-*` skill.
4. Preserve important context between steps, especially:
   - `currentUrl`
   - result numbering
   - `dataCid`
   - `fullTextUrl`
   - titles and citation counts
5. For multi-step requests, chain the skills in a deliberate order and summarize the outcome after each major step.

## Recommended Routing

- Use `gs-search` for normal keyword searches.
- Use `gs-advanced-search` when the user specifies filters like author, journal, year range, exact phrase, or title-only scope.
- Use `gs-cited-by` when the user wants downstream citations for a paper.
- Use `gs-fulltext` when the user wants PDF, DOI, publisher, or alternate access links.
- Use `gs-navigate-pages` after a search or cited-by result when the user asks for more pages.
- Use `gs-export` when the user wants Zotero export for one or more papers.

## Behavioral Rules

- Treat `dataCid` as the primary identifier across skills.
- Always surface citation counts in search-style results.
- Prefer direct full-text links when they are available.
- Match the user's language in the final response.
- Pace requests conservatively to reduce CAPTCHA risk.

## CAPTCHA Handling

If Google Scholar shows a CAPTCHA or unusual-traffic page:
1. Stop immediately.
2. Tell the user to complete the CAPTCHA in the browser.
3. Wait for confirmation before retrying.
4. Do not retry automatically.
