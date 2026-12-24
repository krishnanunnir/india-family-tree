#!/usr/bin/env python3
"""Search Internet Archive (archive.org) for Indian Gazettes, Gazetteers & historical texts.

Uses Internet Archive's official public APIs:
  - FTS inside-page search: /services/search/beta/page_production/?service_backend=fts
  - Metadata catalog search: /advancedsearch.php

Always visually inspect returned page images (/details/<id>/page/<n>/mode/1up)
before citing OCR hits as record-backed evidence.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from typing import Any

USER_AGENT = "india-family-tree-archive-helper/1.0 (https://github.com/krishnanunnir/india-family-tree)"

PRESETS: dict[str, str] = {
    "all": "",
    "gazettes": "collection:gazetteofindia",
    "dli": "collection:digitallibraryindia",
    "india-gazette": "identifier:in.gazette.*",
    "kerala-gazette": "identifier:gazette.kerala.archive.*",
    "tn-gazette": "identifier:in.gazette.tamilnadu.*",
    "odisha-gazette": "identifier:in.gazette.odisha.*",
}


def build_query(
    query: str,
    preset: str = "all",
    year: int | None = None,
    year_range: tuple[int, int] | None = None,
) -> str:
    parts = [query.strip()]
    scope = PRESETS.get(preset, "")
    if scope:
        parts.append(scope)
    if year is not None:
        parts.append(f"year:{year}")
    elif year_range is not None:
        lo, hi = year_range
        parts.append(f"year:[{lo} TO {hi}]")
    return " AND ".join(p for p in parts if p)


def fetch_json(url: str, timeout: int = 45) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def search_fts(
    query: str,
    preset: str = "all",
    year: int | None = None,
    year_range: tuple[int, int] | None = None,
    rows: int = 10,
    timeout: int = 45,
) -> dict[str, Any]:
    full_q = build_query(query, preset=preset, year=year, year_range=year_range)
    url = "https://archive.org/services/search/beta/page_production/?" + urllib.parse.urlencode(
        {
            "service_backend": "fts",
            "user_query": full_q,
            "hits_per_page": rows,
        }
    )
    data = fetch_json(url, timeout=timeout)
    hits_block = data.get("response", {}).get("body", {}).get("hits", {})
    total = hits_block.get("total", 0)
    results = []
    for item in hits_block.get("hits", []):
        fields = item.get("fields", {})
        ident = fields.get("identifier", "")
        year_val = fields.get("year")
        title = fields.get("title")
        if isinstance(title, list):
            title = title[0] if title else ""
        snippets = []
        for h in item.get("highlight", {}).values():
            if isinstance(h, list):
                snippets.extend(h[:2])
        results.append(
            {
                "identifier": ident,
                "year": year_val,
                "title": title or "",
                "url": f"https://archive.org/details/{ident}" if ident else "",
                "text_url": f"https://archive.org/download/{ident}/{ident}_djvu.txt" if ident else "",
                "snippets": snippets[:3],
            }
        )
    return {"mode": "fts", "query": full_q, "total": total, "results": results}


def search_meta(
    query: str,
    preset: str = "all",
    year: int | None = None,
    year_range: tuple[int, int] | None = None,
    rows: int = 10,
    timeout: int = 45,
) -> dict[str, Any]:
    full_q = build_query(query, preset=preset, year=year, year_range=year_range)
    url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
        {
            "q": full_q,
            "fl[]": ["identifier", "title", "year", "creator", "mediatype"],
            "rows": rows,
            "output": "json",
        },
        doseq=True,
    )
    data = fetch_json(url, timeout=timeout)
    resp = data.get("response", {})
    results = []
    for doc in resp.get("docs", []):
        ident = doc.get("identifier", "")
        results.append(
            {
                "identifier": ident,
                "year": doc.get("year"),
                "title": doc.get("title", ""),
                "creator": doc.get("creator", ""),
                "url": f"https://archive.org/details/{ident}" if ident else "",
                "text_url": f"https://archive.org/download/{ident}/{ident}_djvu.txt" if ident else "",
            }
        )
    return {"mode": "meta", "query": full_q, "total": resp.get("numFound", 0), "results": results}


def format_report(payload: dict[str, Any]) -> str:
    lines = [
        f"Mode: {payload['mode']} | Query: {payload['query']}",
        f"Total matches: {payload['total']} (showing {len(payload['results'])})",
        "",
    ]
    for i, r in enumerate(payload["results"], 1):
        yr = r.get("year") or "n.d."
        lines.append(f"{i}. [{yr}] {r['title']} ({r['identifier']})")
        lines.append(f"   View scan: {r['url']}")
        if r.get("snippets"):
            for snip in r["snippets"]:
                clean = " ".join(str(snip).split())
                lines.append(f"   Snippet: {clean[:180]}")
    lines.append("")
    lines.append("Reminder: visually inspect scanned pages on archive.org before marking a finding ✅.")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Search terms (use quotes for exact phrases)")
    parser.add_argument(
        "--mode",
        choices=("fts", "meta"),
        default="fts",
        help="fts = search inside page text (default); meta = title/metadata catalog search",
    )
    parser.add_argument(
        "--preset",
        choices=sorted(PRESETS.keys()),
        default="gazettes",
        help="Collection filter preset (default: gazettes)",
    )
    parser.add_argument("--year", type=int, help="Restrict to a single year")
    parser.add_argument("--year-range", nargs=2, type=int, metavar=("START", "END"), help="Inclusive year range")
    parser.add_argument("--rows", type=int, default=10, help="Max results to return (default: 10)")
    parser.add_argument("--timeout", type=int, default=45, help="HTTP timeout in seconds (default: 45)")
    parser.add_argument("--json", action="store_true", help="Emit raw JSON")
    args = parser.parse_args()

    yr_range = tuple(args.year_range) if args.year_range else None
    try:
        if args.mode == "fts":
            payload = search_fts(
                args.query,
                preset=args.preset,
                year=args.year,
                year_range=yr_range,
                rows=args.rows,
                timeout=args.timeout,
            )
        else:
            payload = search_meta(
                args.query,
                preset=args.preset,
                year=args.year,
                year_range=yr_range,
                rows=args.rows,
                timeout=args.timeout,
            )
    except Exception as exc:
        print(f"Archive.org request failed: {exc}", file=sys.stderr)
        if args.mode == "fts":
            print(
                "Tip: inside-page FTS across 890k+ gazettes is slow without a narrow filter. "
                "Add --year YYYY, --year-range START END, a specific --preset, or use --mode meta.",
                file=sys.stderr,
            )
        raise SystemExit(1) from exc

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(format_report(payload))


if __name__ == "__main__":
    main()
