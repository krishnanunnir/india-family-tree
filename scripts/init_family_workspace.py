#!/usr/bin/env python3
"""Scaffold a clean, evidence-graded Indian family research workspace.

Creates FAMILY_TREE.md, SOURCES.md, GAPS.md, SHAREABLE-SUMMARY.md,
research/INDEX.md, research/00-intake.md, and .gitignore without overwriting
existing files unless --force is supplied.
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


def templates(family: str, state: str, today: str) -> dict[str, str]:
    return {
        ".gitignore": """# Local downloads, raw electoral rolls, and private document scans
.DS_Store
__pycache__/
*.pyc
*.log
.local/
scans/
private/
*.pdf
*.jsonl
""",
        "FAMILY_TREE.md": f"""# {family} — Family Tree & Canonical Ledger

**Region / State:** {state}
**Last updated:** {today}
**Evidence legend:** `✅` record-backed (inspected record explicitly names the relationship) · `🔶` family memory or reasoned inference · `📜` published tradition / chronicle · `🔎` open candidate lead (not merged) · `❓` conflicting accounts · `❌` excluded namesake control · `⬜` unknown / empty.

---

## 1. Pedigree Slot Tracker (Generations 1 to 4)

*(Generation 1 = Researcher. Expand higher generations only as names appear with explicit sources.)*

| Gen | Slot | Name (English & Native Script) | Vital Dates / Era | Ancestral House / Village | Status | Basis / Citation |
|---|---|---|---|---|---|---|
| 1 | Self | — | — | — | 🔶 | Researcher |
| 2 | Father (F) | — | — | — | ⬜ | — |
| 2 | Mother (M) | — | — | — | ⬜ | — |
| 3 | Father's Father (FF) | — | — | — | ⬜ | — |
| 3 | Father's Mother (FM) | — | — | — | ⬜ | — |
| 3 | Mother's Father (MF) | — | — | — | ⬜ | — |
| 3 | Mother's Mother (MM) | — | — | — | ⬜ | — |
| 4 | FFF / FFM / FMF / FMM | — | — | — | ⬜ | 4 paternal great-grandparent slots |
| 4 | MFF / MFM / MMF / MMM | — | — | — | ⬜ | 4 maternal great-grandparent slots |

---

## 2. Households & Sibling Cohorts

*(Record whole households rather than isolated names. For electoral rolls, remember ages are often frozen and female relation codes often print wives as "father = husband".)*

- **Paternal household anchor:** *(pending intake)*
- **Maternal household anchor:** *(pending intake)*

---

## 3. Ranked Open Leads (Not Merged into Canonical Tree)

| ID | Branch | Candidate / Record | Why Interesting | What Would Confirm or Rule Out |
|---|---|---|---|---|
| L1 | — | — | — | — |

---

## 4. Consolidated Elder Interview Queue (One Sitting)

*(Keep questions short, recognition-based, non-leading, and invite "not sure".)*

1. —
""",
        "SOURCES.md": f"""# {family} — Sources Ledger (Check Before Searching!)

**Rule:** Read this file BEFORE running any search so dead ends are never repeated. Update it AFTER every pass — logging finds (`✅`/`🔎`), checked negatives (`❌`), and login/CAPTCHA/offline blocks (`🚧`).

**Status key:** `✅` record found · `🔎` lead / candidate · `❌` searched, nothing found · `🚧` blocked / CAPTCHA / login / offline · `⬜` untried.

| Date | Source / Portal / Archive | Exact Query / Scope / Positive Control | Status | Result & Dossier Ref |
|---|---|---|---|---|
| {today} | Home drawer & elder intake | Land tax receipts, deeds, horoscopes, PPO, school certs, wedding cards | ⬜ | See `research/00-intake.md` |
| — | State Revenue / RoR / Land Lookup | — | ⬜ | — |
| — | Sub-Registrar Office (SRO) Index I & II | Verify OLD parent SRO for pre-1970 volumes | ⬜ | — |
| — | Electoral Rolls (1951–71 / 2002 SIR) | — | ⬜ | — |
| — | Civil Registration (Birth/Death/Marriage) | Remember hospital-town registration rule | ⬜ | — |
| — | Schools / Service Books / PPOs | — | ⬜ | — |
| — | Indian Kanoon / eCourts | — | ⬜ | — |
| — | State & India Gazettes (`archive.org`) | — | ⬜ | — |
| — | State Archives / Community / Pilgrimage / Church | Read State Archives Manual before requesting series | ⬜ | — |

---

## Do-Not-Conflate Watchlist (`❌` Excluded Namesakes)

*(Never delete excluded namesakes — keeping them here prevents future sessions from re-merging them.)*

| Name / House / Record | Locality / Era | Why Excluded | Dossier Ref |
|---|---|---|---|
| — | — | — | — |
""",
        "GAPS.md": f"""# {family} — Open Gaps & Action Vectors

**Last updated:** {today}

| Gap ID | Open Question | Current Status | Cheapest Next Vector | Vector Type |
|---|---|---|---|---|
| GAP-01 | Complete Gen 2–4 names, native scripts, and ancestral villages/houses | ⬜ | Home-drawer audit + one elder sitting | Home / Elder |

---

## Vector Breakdown

### 1. Home & Elder Checks (Zero Cost, Highest Yield)
- [ ] Photograph latest land tax receipts, deeds (*prior-deed recitals*), pension passbook/PPO, SSLC/TC, horoscopes, wedding invitations, and any family manuscript first/last leaves.
- [ ] Run initial bilingual elder recognition card.

### 2. Free Online Remote Checks (Respect CAPTCHAs & Logins)
- [ ] Map the 5 jurisdictions: Revenue Village/Tehsil, Panchayat/Municipal Ward, Assembly Constituency (historical delimitations), Educational Sub-District, and Old vs Current SRO.

### 3. Official Remote Requests (RTI / Email / Archive Catalogue)
- *(Populate only after home drawers and free online indexes are checked.)*

### 4. In-Person Office / Archive Visit Pack
- *(Populate only with verified Old Survey / Khasra / Deed / Archive call numbers.)*
""",
        "SHAREABLE-SUMMARY.md": f"""# {family} — Shareable Family Summary

**Last updated:** {today}
**Privacy note:** Living relatives' phone numbers, street/door addresses, ID numbers (Aadhaar/EPIC/PAN), and financial/pension numbers are intentionally omitted from this shareable copy.
**Honesty note:** Only entries marked *Documented* rest on an inspected statutory or primary record; oral memories and family traditions are clearly labeled as such, and unknown ancestors remain openly marked as gaps.

## Known Lineage Summary

*(Populate from `FAMILY_TREE.md` once initial intake and verification are underway.)*

## Open Family Mysteries (Can You Help?)

*(List 3–5 friendly questions relatives can answer at a family gathering.)*
""",
        "research/INDEX.md": f"""# Research Dossiers Index

**Trust rating key:** `Current` (controls canonical tree) · `Partially superseded` (check erratum) · `Control` (namesake census) · `Archived / Unaudited` (do not cite without re-verification).

| File | Date | Scope | Trust Rating | Key Outcome |
|---|---|---|---|---|
| [00-intake.md](00-intake.md) | {today} | Initial family intake & jurisdictions | Current | Starting baseline |
""",
        "research/00-intake.md": f"""# 00 — Initial Family Intake & Jurisdiction Map

**Date:** {today}
**Family:** {family}
**Primary State(s):** {state}

## 1. Starting Goal & Notable / Famous Ancestor Track
- **Primary focus:** *(Which branch, ancestor, or question are we investigating first?)*
- **Famous / notable ancestor or family legend (if any):** *(Name, era, role/story — tracked top-down separately from bottom-up statutory proof; keep historical existence `✅` distinct from proven descent `✅`/`🔶`/`📜`)*

## 2. Five-Jurisdiction Baseline (Fill per Ancestral Branch)
- **Revenue:** State → District → Tehsil/Taluk → Village (*Mauza/Desam*) → Known Survey/Khasra/Thandaper No.
- **Local Body:** Gram Panchayat / Municipality → Ward → Old Door No. / New Door No.
- **Electoral:** Current Assembly Constituency & Polling Part → Pre-2008 / Pre-1976 Historical AC(s)
- **Education:** District (DEO/DIOS) → Sub-district/Block (AEO/BEO) → Historic local schools
- **Registration (SRO):** Current SRO → **Old Parent SRO (pre-1970)**

## 3. Kinship, Script & Spelling Variants
- **Kinship/Inheritance system:** *(Patrilineal / Matrilineal / Community customs)*
- **Native script spellings & variants:** *(List short/long vowels, consonant variants, colonial English spellings)*
- **Living elders available to ask:** *(Names / relation — keep phone numbers offline)*

## 4. Home-Drawer Inventory
- [ ] Land tax receipts
- [ ] Title / partition deeds
- [ ] Pension passbook / PPO / service papers
- [ ] School certificates / SSLC / TC
- [ ] Paper death certificates / ration cards
- [ ] Horoscopes / wedding cards / old letters / manuscript colophons
""",
    }


def scaffold(target: Path, family: str, state: str, force: bool = False) -> list[Path]:
    today = date.today().isoformat()
    created: list[Path] = []
    target.mkdir(parents=True, exist_ok=True)
    for rel, content in templates(family, state, today).items():
        path = target / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not force:
            continue
        path.write_text(content, encoding="utf-8")
        created.append(path)
    return created


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Workspace directory to create or populate")
    parser.add_argument("--family", default="Family Research", help="Family / lineage title")
    parser.add_argument("--state", default="India", help="Primary Indian state(s)")
    parser.add_argument("--force", action="store_true", help="Overwrite existing template files")
    args = parser.parse_args()
    created = scaffold(args.directory, args.family, args.state, force=args.force)
    if created:
        print(f"Created {len(created)} files in {args.directory}:")
        for p in created:
            print(f"  - {p.relative_to(args.directory)}")
    else:
        print(f"No files created (all templates already exist in {args.directory}; use --force to overwrite).")


if __name__ == "__main__":
    main()
