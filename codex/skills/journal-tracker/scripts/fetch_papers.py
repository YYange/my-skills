#!/usr/bin/env python3
"""
Journal Paper Fetcher - Fetch new papers from tracked journals via OpenAlex API.

Usage:
  python3 fetch_papers.py [--since YYYY-MM-DD] [--journal "Journal Name"] [--all]

Options:
  --since YYYY-MM-DD   Only fetch papers published after this date (default: 7 days ago)
  --journal NAME       Only fetch from this specific journal
  --all                Fetch from all active journals in the tracker table
"""

import argparse
import json
import sys
import urllib.request
import urllib.parse
from datetime import datetime, timedelta


BASE_TOKEN = "<LARK_BASE_TOKEN>"
TRACKER_TABLE = "Journal Tracker"
PAPERS_TABLE = "Recent Papers"


def fetch_active_journals():
    """Fetch active journals from the Journal Tracker table via lark-cli."""
    import subprocess
    result = subprocess.run(
        ["lark-cli", "base", "+record-list",
         "--base-token", BASE_TOKEN,
         "--table-id", TRACKER_TABLE,
         "--as", "user", "--limit", "100"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"Error fetching journals: {result.stderr}", file=sys.stderr)
        return []

    data = json.loads(result.stdout)["data"]
    fields = data["fields"]
    journals = []
    for row in data["data"]:
        rec = dict(zip(fields, row))
        if rec.get("Active") is True:
            keywords_raw = rec.get("Keywords", "") or ""
            keywords = [k.strip() for k in keywords_raw.split("\n") if k.strip()]
            ignored_raw = rec.get("Ignored Keywords", "") or ""
            ignored = [k.strip() for k in ignored_raw.split("\n") if k.strip()]
            min_score = rec.get("Min Relevance Score") or 3
            journals.append({
                "name": rec.get("Journal Name", ""),
                "keywords": keywords,
                "ignored_keywords": ignored,
                "min_relevance_score": int(min_score) if min_score else 3,
                "last_checked": rec.get("Last Checked"),
                "record_id": None,  # Would need record_id mapping
            })
    return journals


def openalex_find_source_id(journal_name):
    """Find OpenAlex source ID for a journal by name."""
    base_url = "https://api.openalex.org/sources"
    params = {
        "search": journal_name,
        "filter": "type:journal",
        "per_page": 5,
    }
    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "JournalTracker/1.0 (mailto:research@example.com)"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
        for r in data.get("results", []):
            if r.get("display_name", "").lower() == journal_name.lower():
                # Extract short ID from https://openalex.org/Sxxxxx
                return r["id"].split("/")[-1]
        # Return first result if no exact match
        if data.get("results"):
            return data["results"][0]["id"].split("/")[-1]
    except Exception as e:
        print(f"Error finding source ID for {journal_name}: {e}", file=sys.stderr)
    return None


def openalex_get_journal_info(journal_name):
    """Get journal info from OpenAlex including homepage URL."""
    base_url = "https://api.openalex.org/sources"
    params = {
        "search": journal_name,
        "filter": "type:journal",
        "per_page": 3,
    }
    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "JournalTracker/1.0 (mailto:research@example.com)"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
        for r in data.get("results", []):
            if r.get("display_name", "").lower() == journal_name.lower():
                return {
                    "id": r["id"].split("/")[-1],
                    "display_name": r.get("display_name", ""),
                    "homepage_url": r.get("homepage_url", ""),
                    "issn": ", ".join(r.get("issn", [])[:2]),
                    "publisher": r.get("host_organization_name", ""),
                }
        # Return first result if no exact match
        if data.get("results"):
            r = data["results"][0]
            return {
                "id": r["id"].split("/")[-1],
                "display_name": r.get("display_name", ""),
                "homepage_url": r.get("homepage_url", ""),
                "issn": ", ".join(r.get("issn", [])[:2]),
                "publisher": r.get("host_organization_name", ""),
            }
    except Exception as e:
        print(f"Error getting journal info for {journal_name}: {e}", file=sys.stderr)
    return None


def openalex_search(journal_name, since_date, keywords=None, per_page=50):
    """Search OpenAlex for papers from a specific journal published after since_date."""
    base_url = "https://api.openalex.org/works"
    
    # Find source ID first
    source_id = openalex_find_source_id(journal_name)
    if not source_id:
        print(f"Could not find OpenAlex source for: {journal_name}", file=sys.stderr)
        return []
    
    # Build filter using source ID
    filters = []
    filters.append(f"from_publication_date:{since_date}")
    filters.append(f"primary_location.source.id:{source_id}")
    
    params = {
        "filter": ",".join(filters),
        "sort": "publication_date:desc",
        "per_page": per_page,
    }
    
    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    
    req = urllib.request.Request(url, headers={"User-Agent": "JournalTracker/1.0 (mailto:research@example.com)"})
    
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode())
    except Exception as e:
        print(f"Error querying OpenAlex for {journal_name}: {e}", file=sys.stderr)
        return []
    
    papers = []
    for work in data.get("results", []):
        # Extract paper info
        title = work.get("title", "")
        if not title:
            continue
            
        doi = work.get("doi", "") or ""
        if doi and not doi.startswith("https://"):
            doi = f"https://doi.org/{doi}"
        
        pub_date = work.get("publication_date", "")
        authors = ", ".join(
            a.get("author", {}).get("display_name", "")
            for a in work.get("authorships", [])[:5]
        )
        if len(work.get("authorships", [])) > 5:
            authors += " et al."
        
        abstract_parts = work.get("abstract_inverted_index")
        abstract = reconstruct_abstract(abstract_parts) if abstract_parts else ""
        
        source = work.get("primary_location", {}).get("source", {}).get("display_name", "")
        
        # Calculate relevance score based on keywords
        relevance_score = 0
        matched_topics = []
        if keywords:
            text_lower = (title + " " + abstract).lower()
            for kw in keywords:
                if kw.lower() in text_lower:
                    relevance_score += 3
                    matched_topics.append(kw)
        
        # Determine relevance tier
        if relevance_score == 0:
            tier = "No Match"
        elif relevance_score <= 4:
            tier = "Low"
        elif relevance_score <= 5:
            tier = "Medium"
        else:
            tier = "High"
        
        # Determine publication stage
        oa_type = work.get("type", "")
        if oa_type == "preprint":
            pub_stage_val = "EXPRESS"
        elif oa_type in ("article", "article-economic"):
            pub_stage_val = "Published"
        else:
            pub_stage_val = "Online"

        papers.append({
            "title": title,
            "doi": doi,
            "publication_date": pub_date,
            "authors": authors,
            "journal": source,
            "abstract": abstract[:2000] if abstract else "",
            "article_type": oa_type,
            "relevance_score": relevance_score,
            "relevance_tier": tier,
            "matched_topics": ", ".join(matched_topics),
            "source_used": "OpenAlex",
            "url": work.get("id", ""),
            "publication_stage": pub_stage_val,
            "first_seen": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })
    
    return papers


def reconstruct_abstract(inverted_index):
    """Reconstruct abstract from OpenAlex inverted index format."""
    if not inverted_index:
        return ""
    word_positions = []
    for word, positions in inverted_index.items():
        for pos in positions:
            word_positions.append((pos, word))
    word_positions.sort()
    return " ".join(w for _, w in word_positions)


def get_existing_dois():
    """Fetch existing DOIs from Recent Papers table to avoid duplicates."""
    import subprocess
    result = subprocess.run(
        ["lark-cli", "base", "+record-list",
         "--base-token", BASE_TOKEN,
         "--table-id", PAPERS_TABLE,
         "--as", "user", "--limit", "500"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        return set()
    
    data = json.loads(result.stdout)["data"]
    fields = data["fields"]
    dois = set()
    for row in data["data"]:
        rec = dict(zip(fields, row))
        doi = rec.get("DOI", "")
        if doi:
            dois.add(doi)
    return dois



def write_paper_to_base(paper):
    """Write a single paper record to the Recent Papers table.
    Returns the paper dict on success (for translation tracking), None on failure."""
    import subprocess
    
    # Mark keyword-matched papers with 🔍 prefix and Keyword Matched checkbox
    has_keywords = bool(paper["matched_topics"])
    title_prefix = "🔍 " if has_keywords else ""
    payload = {
        "Title": f"{title_prefix}{paper['title']}",
        "Title Translation": "",  # Will be filled by post-fetch translation
        "DOI": paper["doi"],
        "Journal": paper["journal"],
        "Publication Date": paper["publication_date"],
        "Authors": paper["authors"],
        "Abstract": paper["abstract"],
        "Abstract Translation": "",  # Will be filled by post-fetch translation
        "Article Type": paper["article_type"],
        "Relevance Score": paper["relevance_score"],
        "Relevance Tier": paper["relevance_tier"],
        "Matched Topics": paper["matched_topics"],
        "Keyword Matched": has_keywords,
        "Source Used": paper["source_used"],
        "URL": paper["url"],
        "Publication Stage": paper["publication_stage"],
        "First Seen": paper["first_seen"],
        "Verified": False,
    }
    
    result = subprocess.run(
        ["lark-cli", "base", "+record-upsert",
         "--base-token", BASE_TOKEN,
         "--table-id", PAPERS_TABLE,
         "--json", json.dumps(payload, ensure_ascii=False),
         "--as", "user"],
        capture_output=True, text=True
    )
    
    try:
        data = json.loads(result.stdout)
        if data.get("ok", False):
            return paper  # Return paper for translation tracking
        return None
    except:
        return None


def update_last_checked(journal_name):
    """Update Last Checked timestamp for a journal in the tracker table."""
    import subprocess
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    payload = {
        "Journal Name": journal_name,
        "Last Checked": now,
    }
    result = subprocess.run(
        ["lark-cli", "base", "+record-upsert",
         "--base-token", BASE_TOKEN,
         "--table-id", TRACKER_TABLE,
         "--json", json.dumps(payload, ensure_ascii=False),
         "--as", "user"],
        capture_output=True, text=True
    )
    return result.returncode == 0


def add_journal(journal_name, keywords=None, ignored_keywords=None, min_relevance_score=3, active=True):
    """Add a new journal to the tracker table with auto-discovered URL."""
    import subprocess
    
    # Get journal info from OpenAlex
    info = openalex_get_journal_info(journal_name)
    if not info:
        print(f"❌ Journal '{journal_name}' not found in OpenAlex.", file=sys.stderr)
        return False
    
    homepage = info.get("homepage_url", "")
    
    # Build payload
    payload = {
        "Journal Name": info["display_name"],
        "Active": active,
        "Min Relevance Score": min_relevance_score,
    }
    
    if homepage:
        payload["Journal Website"] = homepage
    if keywords:
        payload["Keywords"] = "\n".join(keywords) if isinstance(keywords, list) else keywords
    if ignored_keywords:
        payload["Ignored Keywords"] = "\n".join(ignored_keywords) if isinstance(ignored_keywords, list) else ignored_keywords
    
    result = subprocess.run(
        ["lark-cli", "base", "+record-upsert",
         "--base-token", BASE_TOKEN,
         "--table-id", TRACKER_TABLE,
         "--json", json.dumps(payload, ensure_ascii=False),
         "--as", "user"],
        capture_output=True, text=True
    )
    
    if result.returncode == 0:
        print(f"✅ Added journal: {info['display_name']}")
        if homepage:
            print(f"   🌐 Website: {homepage}")
        return True
    else:
        print(f"❌ Failed to add journal: {result.stderr}", file=sys.stderr)
        return False


def list_journals(active_only=True):
    """List all journals in the tracker table."""
    import subprocess
    result = subprocess.run(
        ["lark-cli", "base", "+record-list",
         "--base-token", BASE_TOKEN,
         "--table-id", TRACKER_TABLE,
         "--as", "user", "--limit", "100"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"Error listing journals: {result.stderr}", file=sys.stderr)
        return []
    
    data = json.loads(result.stdout)["data"]
    fields = data["fields"]
    journals = []
    for row in data["data"]:
        rec = dict(zip(fields, row))
        if active_only and not rec.get("Active"):
            continue
        journals.append(rec)
    return journals


def main():
    parser = argparse.ArgumentParser(description="Fetch new papers from tracked journals")
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Fetch command
    fetch_parser = subparsers.add_parser("fetch", help="Fetch new papers from journals")
    fetch_parser.add_argument("--since", help="Only fetch papers after this date (YYYY-MM-DD)")
    fetch_parser.add_argument("--journal", help="Only fetch from this journal")
    fetch_parser.add_argument("--all", action="store_true", help="Fetch from all active journals")
    fetch_parser.add_argument("--dry-run", action="store_true", help="Show what would be fetched without writing")
    fetch_parser.add_argument("--json-output", action="store_true", help="Output results as JSON")
    
    # Add journal command
    add_parser = subparsers.add_parser("add", help="Add a new journal to track")
    add_parser.add_argument("name", help="Journal name")
    add_parser.add_argument("--keywords", help="Keywords (comma-separated)")
    add_parser.add_argument("--ignored", help="Ignored keywords (comma-separated)")
    add_parser.add_argument("--min-score", type=int, default=3, help="Min relevance score (default: 3)")
    add_parser.add_argument("--inactive", action="store_true", help="Add as inactive")
    
    # List journals command
    list_parser = subparsers.add_parser("list", help="List tracked journals")
    list_parser.add_argument("--all", action="store_true", help="Include inactive journals")
    
    # Update last-checked command
    update_parser = subparsers.add_parser("update-checked", help="Update Last Checked for a journal")
    update_parser.add_argument("journal", help="Journal name")
    
    args = parser.parse_args()
    
    if args.command == "add":
        keywords = args.keywords.split(",") if args.keywords else None
        ignored = args.ignored.split(",") if args.ignored else None
        success = add_journal(
            args.name,
            keywords=keywords,
            ignored_keywords=ignored,
            min_relevance_score=args.min_score,
            active=not args.inactive
        )
        sys.exit(0 if success else 1)
    
    elif args.command == "list":
        journals = list_journals(active_only=not args.all)
        print(f"📚 Tracked Journals ({len(journals)} active)\n")
        for j in journals:
            status = "✅" if j.get("Active") else "⏸️"
            last = j.get("Last Checked", "never")
            url = j.get("Journal Website", "")
            print(f"{status} {j.get('Journal Name', 'Unknown')}")
            if url:
                print(f"   🌐 {url}")
            print(f"   📅 Last checked: {last}")
        sys.exit(0)
    
    elif args.command == "update-checked":
        success = update_last_checked(args.journal)
        if success:
            print(f"✅ Updated Last Checked for: {args.journal}")
        sys.exit(0 if success else 1)
    
    elif args.command == "fetch" or args.command is None:
        # Default: fetch papers
        since_date = args.since or (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        
        # Fetch active journals
        journals = fetch_active_journals()
        if not journals:
            print("No active journals found in tracker table.", file=sys.stderr)
            sys.exit(1)
        
        # Filter by specific journal if requested
        if args.journal:
            journals = [j for j in journals if j["name"] == args.journal]
            if not journals:
                print(f"Journal '{args.journal}' not found or not active.", file=sys.stderr)
                sys.exit(1)
        
        # Get existing DOIs to avoid duplicates
        existing_dois = get_existing_dois()
        
        stats = {"journals_checked": 0, "papers_found": 0, "papers_new": 0, "papers_written": 0}
        journals_with_new_papers = []  # Track which journals got new papers
        all_translations_needed = []  # Papers needing translation
        
        for journal in journals:
            print(f"\n📚 Checking: {journal['name']} (since {since_date})")
            stats["journals_checked"] += 1
            
            papers = openalex_search(
                journal["name"],
                since_date,
                keywords=journal["keywords"],
            )
            stats["papers_found"] += len(papers)
            
            # Filter: only new (not already in base) and not containing ignored keywords
            new_papers = []
            for p in papers:
                if p["doi"] and p["doi"] in existing_dois:
                    continue
                # Removed min relevance score filter: all papers are now included
                # Filter out ignored keywords
                if journal["ignored_keywords"]:
                    text_lower = (p["title"] + " " + p["abstract"]).lower()
                    if any(ik.lower() in text_lower for ik in journal["ignored_keywords"]):
                        continue
                new_papers.append(p)
            
            stats["papers_new"] += len(new_papers)
            
            if new_papers:
                print(f"   Found {len(new_papers)} new relevant paper(s)")
                written_count = 0
                translations_needed = []
                for p in new_papers:
                    tier_emoji = {"High": "🔴", "Medium": "🟡", "Low": "🟢", "No Match": "⚪"}.get(p["relevance_tier"], "?")
                    print(f"   {tier_emoji} [{p['relevance_tier']}] {p['title'][:80]}")
                    if not args.dry_run:
                        result = write_paper_to_base(p)
                        if result:
                            stats["papers_written"] += 1
                            written_count += 1
                            if p["doi"]:
                                existing_dois.add(p["doi"])
                            # Track for translation
                            translations_needed.append({
                                "doi": p["doi"],
                                "title": p["title"],
                                "abstract": p["abstract"][:500] if p["abstract"] else "",
                            })
                        else:
                            print(f"      ⚠️ Failed to write to base", file=sys.stderr)
                
                # Store for final output
                if translations_needed:
                    all_translations_needed.extend(translations_needed)
                
                # Track journals that got new papers (for Last Checked update)
                if written_count > 0:
                    journals_with_new_papers.append(journal["name"])
            else:
                print(f"   No new relevant papers found")
            
            # Always update Last Checked after checking the journal (to avoid re-checking)
            if not args.dry_run:
                update_last_checked(journal["name"])
                print(f"   📅 Updated Last Checked for {journal['name']}")
        
        # Summary
        print(f"\n{'='*50}")
        print(f"📊 Summary: {stats['journals_checked']} journals checked, "
              f"{stats['papers_found']} papers found, "
              f"{stats['papers_new']} new & relevant, "
              f"{stats['papers_written']} written to base")
        
        if journals_with_new_papers:
            print(f"\n📅 Updated 'Last Checked' for: {', '.join(journals_with_new_papers)}")
        
        # Output papers needing translation (agent must process these)
        if all_translations_needed and not args.dry_run:
            print(f"\n{'='*50}")
            print(f"🌐 TRANSLATIONS_NEEDED: {len(all_translations_needed)} paper(s)")
            print(f"{'='*50}")
            print(json.dumps(all_translations_needed, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
