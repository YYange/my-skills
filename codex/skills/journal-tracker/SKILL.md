---
name: journal-tracker
description: >
  Track new academic papers from subscribed journals. Fetches papers from OpenAlex API based on
  journal configuration in the "Journal Tracker" table (Lark Base), scores relevance by keywords,
  writes ALL new papers to the "Recent Papers" table. ⚠️ The agent MUST translate every paper's title
  and abstract to Chinese and fill in the "Title Translation" and "Abstract Translation" fields in
  the Lark Base table. This is mandatory — do not skip translation for any paper. Use when:
  (1) checking for new journal papers, (2) running scheduled journal tracking, (3) managing journal
  subscriptions and keywords, (4) searching papers from specific tracked journals.
---

# Journal Tracker

Automated academic journal paper tracking via OpenAlex API + Lark Base.

## Architecture

- **Journal Tracker table** (Lark Base `<LARK_BASE_TOKEN>`, table: `Journal Tracker`): 
  Configuration of tracked journals with keywords, ignored keywords, min relevance score, check frequency, active status.
- **Recent Papers table** (same Base, table: `Recent Papers`): 
  Stores discovered papers with title (🔍 prefix for keyword matches), abstract, DOI, relevance score/tier, matched topics, etc.
- **OpenAlex API**: Primary data source for paper metadata.
- **Script**: `scripts/fetch_papers.py` handles fetching, scoring, deduplication, and writing.

## Workflow

### 1. Manage Journals

```bash
# List all tracked journals
python3 scripts/fetch_papers.py list

# Add a new journal (auto-discovers URL from OpenAlex)
python3 scripts/fetch_papers.py add "Strategic Management Journal"

# Add with keywords
python3 scripts/fetch_papers.py add "MIS Quarterly" --keywords "AI,LLM,consumer"

# Add with all options
python3 scripts/fetch_papers.py add "Journal Name" \
  --keywords "keyword1,keyword2" \
  --ignored "ignore1" \
  --min-score 5

# Manually update Last Checked for a journal
python3 scripts/fetch_papers.py update-checked "Journal of Marketing"
```

### 2. Check for New Papers

Run the fetch script:

```bash
# Check all active journals (default: papers from last 7 days)
python3 scripts/fetch_papers.py --all

# Check since a specific date
python3 scripts/fetch_papers.py --all --since 2026-05-01

# Check a specific journal only
python3 scripts/fetch_papers.py --journal "Journal of Marketing"

# Dry run (show results without writing to base)
python3 scripts/fetch_papers.py --all --dry-run
```

### 3. Relevance Scoring

Each keyword match in title/abstract adds 3 points. Tiers:

- **High** (≥6): Strongly relevant, recommend reading
- **Medium** (5): Moderately relevant
- **Low** (3-4): Slightly relevant
- **No Match** (0): No keyword match

**All papers** (except duplicates and those containing ignored keywords) are written to the Recent Papers table — regardless of whether they match any keywords. Papers with keyword matches are visually highlighted with:

- 🔍 prefix in the Title field
- ✅ **Keyword Matched** checkbox field set to True
- Relevance Tier shows High/Medium/Low instead of "No Match"

### 4. Deduplication

Papers with DOIs already in the Recent Papers table are skipped.

### 5. Translation — ⚠️ MANDATORY, DO NOT SKIP

> **⚠️ WARNING: This step is MANDATORY. Every single paper's title and abstract MUST be translated to Chinese and filled into the "Title Translation" and "Abstract Translation" fields in the Lark Base table. NEVER leave these fields empty. This applies to ALL papers — not just keyword-matched ones.**

**Step-by-step:**

1. Run `python3 scripts/fetch_papers.py --all`
2. The script writes papers to the table with **empty** Title Translation / Abstract Translation fields
3. After the script finishes, look for `🌐 TRANSLATIONS_NEEDED` in the output → JSON array of papers
4. For **each and every paper** in that array:
   - ✍️ Translate the **title** → Chinese → write to `Title Translation` field
   - ✍️ Translate the **abstract** (up to 500 chars) → Chinese → write to `Abstract Translation` field
   - ⚠️ **Do not rely on DOI-only upsert as proof of success.** First locate the actual row in `Recent Papers`, get its `record_id`, then update that exact record.
   - ⚠️ After writing, read the table again and verify that the translated fields landed on the original paper row rather than creating a duplicate empty row.
   - ⚠️ Before matching records, normalize DOI values (`https://doi.org/...` and bare DOI must be treated as the same paper).
   - ⚠️ Prefer the **original paper row** as canonical: the row with real paper metadata populated (`Title`, `Journal`, `First Seen`, etc.). Never treat a newly appended row as canonical just because it has the latest translation write.
5. Preferred update pattern:
   
   ```bash
   lark-cli base +record-upsert --base-token <LARK_BASE_TOKEN> \
     --table-id "Recent Papers" \
     --record-id <record_id> \
     --json '{"Title Translation":"中文标题","Abstract Translation":"中文摘要（最多500字）"}' \
     --as user
   ```

6. Final completion check — **mandatory before claiming the run is done**:
   - Build the DOI list for all newly added papers from `🌐 TRANSLATIONS_NEEDED`
   - Re-read `Recent Papers`
   - For each DOI, confirm the intended row now has `Title Translation`
   - For each DOI with a non-empty source abstract, confirm the intended row now has `Abstract Translation`
   - Confirm there is no newly created duplicate row for the same DOI
   - If any translation is missing, if a duplicate shell row was created, or if the translation landed on the wrong row, the run is **not complete**

### 5A. Failure Modes And Non-Negotiable Rules

These rules are derived from prior failures and are **mandatory**:

1. **Never use DOI-only `+record-upsert` to write translations.**
   - Using `{"DOI": "...", "Title Translation": "...", ...}` can append a new row instead of updating the existing one.
   - The only safe translation write path is: find canonical row → get `record_id` → update by `record_id`.

2. **Never treat “translation exists somewhere in the table” as success.**
   - The translation must exist on the canonical paper row, not on a later duplicate row.
   - “A translated row was created” is not a valid completion condition.

3. **If duplicate DOI rows exist, do not continue blindly.**
   - First determine the canonical row.
   - Canonical row selection rule: prefer the row with original metadata populated (`Title`, `Journal`, `First Seen`, `Authors`, etc.).
   - Newly appended rows with missing metadata are non-canonical, even if they contain translations.

4. **If a duplicate row contains unique useful data, copy it back before deletion.**
   - Example: if the duplicate row has an abstract or translation not present on the canonical row, first update the canonical row by `record_id`.
   - Only after the canonical row is complete may the duplicate row be deleted.

5. **Do not delete duplicate rows before verifying data preservation.**
   - Deletion order must be: identify duplicate → compare fields → merge missing data back to canonical row → verify canonical row → delete duplicate.

6. **DOI comparison must be normalized.**
   - Treat bare DOI and DOI URL as identical.
   - Do not miss duplicates just because one row stores `10.xxxx/...` and another stores `https://doi.org/10.xxxx/...`.

7. **The presence of later rows is itself a warning sign.**
   - If multiple rows share the same DOI and some have later `First Seen` timestamps, suspect an erroneous append.
   - If rows have empty `Title` / `Journal` / `First Seen`, they are almost certainly bad append artifacts and must be investigated.

8. **Do not declare the task complete while duplicate DOI rows remain.**
   - Completion requires both translation correctness and row alignment correctness.
   - A table with correct translations but wrong duplicated rows is still a failed run.

9. **If the fetched paper set is written multiple times by mistake, cleanup is part of the same task.**
   - Do not stop after “translations are present.”
   - Continue until extra duplicate rows are removed and only the canonical row remains.

**All papers need translation, without exception.** The whole point of tracking journals is to browse papers quickly — title/abstract in Chinese makes this possible. If OpenAlex returns an empty abstract, still write the Title Translation; leave Abstract Translation empty but note it. A run is only complete after the post-write verification passes for every new paper.

### 6. Publication Stage

Mapped from OpenAlex type:

- `preprint` → EXPRESS
- `article` / `article-economic` → Published  
- Others → Online

### 7. Last Checked Auto-Update

The corresponding journal's **Last Checked** field is automatically updated to the current timestamp **after every check** (not just when new papers are written), to avoid re-checking the same papers.

### 8. Field Mapping (19 fields)

| Field                | Source                                                                |
| -------------------- | --------------------------------------------------------------------- |
| Title                | OpenAlex (🔍 prefix + Keyword Matched checkbox when keywords matched) |
| Title Translation    | LLM translation (all papers — see §5)                                 |
| DOI                  | OpenAlex                                                              |
| Journal              | OpenAlex source.display_name                                          |
| Publication Date     | OpenAlex                                                              |
| Authors              | OpenAlex (top 5 + et al.)                                             |
| Abstract             | OpenAlex inverted_index                                               |
| Abstract Translation | LLM translation (all papers — see §5)                                 |
| Article Type         | OpenAlex type                                                         |
| Relevance Score      | Keyword matching (each match +3)                                      |
| Relevance Tier       | High(≥6)/Medium(5)/Low(3-4)/No Match(0)                               |
| Matched Topics       | Matched keyword list                                                  |
| Keyword Matched      | Boolean: True when keywords matched                                   |
| Source Used          | "OpenAlex"                                                            |
| URL                  | OpenAlex work.id                                                      |
| Publication Stage    | Derived from type                                                     |
| First Seen           | Fetch timestamp                                                       |
| Verified             | Default false                                                         |
| Notes                | Empty (user fills later)                                              |

### 4. Managing Journals

Use `lark-cli base` commands to manage the Journal Tracker table:

```bash
# List current journals
lark-cli base +record-list --base-token <LARK_BASE_TOKEN> --table-id "Journal Tracker" --as user

# Add a new journal
lark-cli base +record-upsert --base-token <LARK_BASE_TOKEN> --table-id "Journal Tracker" \
  --json '{"Journal Name":"MIS Quarterly","Journal Website":"https://misq.org","Keywords":"AI\nLLM\nconsumer","Min Relevance Score":3,"Check Frequency":"Weekly","Active":true}' \
  --as user

# Update keywords for a journal (use --record-id)
lark-cli base +record-upsert --base-token <LARK_BASE_TOKEN> --table-id "Journal Tracker" \
  --record-id <record_id> --json '{"Keywords":"consumer\nmarketing\nAI\nLLM"}' --as user

# Deactivate a journal
lark-cli base +record-upsert --base-token <LARK_BASE_TOKEN> --table-id "Journal Tracker" \
  --record-id <record_id> --json '{"Active":false}' --as user
```

## Scheduled Execution

Set up a cron job to automatically check for new papers:

```
# Every Monday 9:00 AM
openclaw cron add --schedule "0 9 * * 1" --message "Check for new journal papers" --payload-kind agentTurn
```

The agent will then run `python3 scripts/fetch_papers.py fetch --all` and report findings.

## Key Parameters

| Parameter     | Default    | Description                            |
| ------------- | ---------- | -------------------------------------- |
| --since       | 7 days ago | Fetch papers published after this date |
| --journal     | (all)      | Filter to a specific journal name      |
| --all         | false      | Process all active journals            |
| --dry-run     | false      | Show results without writing           |
| --json-output | false      | Output as JSON for programmatic use    |
