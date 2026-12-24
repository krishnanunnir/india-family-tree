# India Family Tree

An agent skill and toolkit so anyone in India—across any state, script, religion, kinship system (patrilineal or matrilineal), rural or urban origin, or migration history—can research, verify, and document their family tree honestly.

Built from real multi-month Indian archival research, including the hard lessons learned from real false positives, frozen electoral-roll ages, clerk relation-code errors, neighbor survey-number traps, and RTI ethics.

## What's Inside

- [**SKILL.md**](SKILL.md) — Core research workflow: starts with a friendly **one-question-at-a-time quiz** (including whether the family remembers a **famous/notable ancestor or legend**, investigated on a separate top-down track alongside bottom-up statutory research), strict evidence grading (`✅` record-backed · `🔶` oral/inference · `📜` tradition · `🔎` open lead · `❓` conflict · `❌` excluded namesake · `⬜` unknown), `SOURCES.md` negative-logging discipline, 10 anti-hallucination guardrails, and privacy/RTI ethics.
- **Reference Playbooks (`references/`):**
  - [workspace-and-interviews.md](references/workspace-and-interviews.md) — Workspace scaffold, home-drawer document audit, 6 elder-memory bias checks, bilingual WhatsApp recognition cards, and privacy-safe sharing rules.
  - [evidence-and-guardrails.md](references/evidence-and-guardrails.md) — A1–D source-quality scale, the 10 documented AI/genealogy traps to block, namesake control censuses, and conflation testing.
  - [records-by-era-and-route.md](references/records-by-era-and-route.md) — Generational slot math (`2 → 254` to the 1790s), the 5 non-overlapping Indian jurisdictions, property-first genealogy, electoral rolls, civil registration (hospital-town rule), school/service/pension files, `archive.org` State & India Gazettes, Indian Kanoon/eCourts, professional/scientific registries, and community/pilgrimage/Partition/diaspora sources.
  - [states-kinship-and-scripts.md](references/states-kinship-and-scripts.md) — State-by-state revenue, registration, and archival portals across North, West, Central/East, South, and Northeast India; patrilineal & matrilineal kinship systems; legacy non-Unicode Indian font traps; and traditional calendar eras.
  - [rti-and-custodian-templates.md](references/rti-and-custodian-templates.md) — Lawful RTI Act 2005 playbook (Section 6(1), 6(3), 8(1)(j)) + 7 copy-paste custodian request templates.
- **Reusable Helper Scripts (`scripts/`):**
  - [scripts/init_family_workspace.py](scripts/init_family_workspace.py) — Scaffolds a clean private research repo (`FAMILY_TREE.md`, `SOURCES.md`, `GAPS.md`, `research/INDEX.md`, `SHAREABLE-SUMMARY.md`, `.gitignore`).
  - [scripts/indian_calendar.py](scripts/indian_calendar.py) — Converts Kollam/M.E., Vikram Samvat, Saka, Bengali San, Fasli (North/South), Nanakshahi, and Hijri ↔ Gregorian ranges, plus ancestor-slot tables and age-gap plausibility checks.
  - [scripts/archive_org_search.py](scripts/archive_org_search.py) — Searches 894,000+ digitized Indian Central & State Gazettes (`collection:gazetteofindia`) and Digital Library of India (`collection:digitallibraryindia`) via official `archive.org` APIs with direct visual-verification links.
  - [scripts/legacy_fonts.py](scripts/legacy_fonts.py) — Decodes legacy **Kruti Dev 010 / DevLys 010** Hindi/Marathi government PDF text to Unicode Devanagari.
  - [scripts/kerala_sir2002/](scripts/kerala_sir2002/parse_sir2002.py) — Optional Kerala CEO SIR-2002 Karthika-ASCII booth PDF fetcher (`%PDF-` verified), EPIC-stripping parser, and household searcher.

---

## Install as an Agent Skill

### Claude Code
```sh
git clone https://github.com/krishnanunnir/india-family-tree.git ~/.claude/skills/india-family-tree
```

### Codex
```sh
git clone https://github.com/krishnanunnir/india-family-tree.git ~/.codex/skills/india-family-tree
```

### Antigravity / Gemini
```sh
git clone https://github.com/krishnanunnir/india-family-tree.git ~/.gemini/config/skills/india-family-tree
```

### Pi Agent
```sh
git clone https://github.com/krishnanunnir/india-family-tree.git ~/.pi/agent/skills/india-family-tree
```

Start a fresh conversation and try:
> Help me start researching my Indian family tree using `india-family-tree`.

---

## Using the Helper Scripts Directly

### 1. Scaffold a private family research workspace
```sh
python3 scripts/init_family_workspace.py ~/my-family-history \
  --family "Sharma - Verma" \
  --state "Uttar Pradesh"
```

### 2. Convert Indian archival calendars & check chronological plausibility
```sh
python3 scripts/indian_calendar.py to-ce --era me --year 1012
python3 scripts/indian_calendar.py to-ce --era vs --year 1957
python3 scripts/indian_calendar.py generations --birth-year 1995 --depth 8
python3 scripts/indian_calendar.py check-gap --older 43 --younger 37
```

### 3. Search digitized Indian Gazettes & Colonial Manuals on `archive.org`
```sh
# Catalog/title search across Digital Library of India (colonial gazettes, manuals, gazetteers)
python3 scripts/archive_org_search.py '"Madras" "Gazette"' --preset dli --mode meta --rows 5

# Inside-page full-text search across 894k+ Indian Central & State Gazettes (narrow by --year!)
python3 scripts/archive_org_search.py '"Pass List" "High School"' --preset kerala-gazette --year 1957
```

### 4. Decode legacy Kruti Dev 010 Hindi/Marathi PDF text
```sh
echo 'jke dqekj firk' | python3 scripts/legacy_fonts.py krutidev
# -> राम कुमार पिता
```

### 5. Optional Kerala SIR-2002 Karthika booth PDF tools
Requires Python 3 and Poppler (`brew install poppler` on macOS or `apt install poppler-utils` on Debian/Ubuntu):
```sh
# Download one user-selected official CEO Kerala PDF (verifies %PDF- header)
bash scripts/kerala_sir2002/fetch_sir2002.sh "$PDF_URL" booth_01

# Parse Karthika-ASCII layout PDF to Unicode Malayalam JSONL (drops EPIC IDs)
python3 scripts/kerala_sir2002/parse_sir2002.py .local/booth_01.pdf > .local/booth_01.jsonl

# Search with spelling variants and pull full co-resident households
python3 scripts/kerala_sir2002/search_roll.py .local/booth_01.jsonl \
  --house പാലക്കൽ --household
```

### Run tests
```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts -p 'test_scripts.py' -v
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scripts/kerala_sir2002 -p 'test_roll.py' -v
```

---

## Privacy & Lawful Access

Keep all personal scans, downloaded PDFs, and raw electoral-roll JSONLs private and gitignored (`.local/`). Never bypass CAPTCHAs, logins, or rate limits, and never publish living relatives' contact details or IDs without consent.
