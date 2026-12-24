---
name: india-family-tree
description: Research an Indian family tree, trace ancestors or missing branches across any Indian state or community, audit family claims or oral history, and plan lawful archive, land, electoral-roll, education, court, gazette, and RTI lookups. Use whenever someone wants to start or continue Indian family-history research, verify a family legend or existing chart, locate ancestral land/deeds/voter rolls/service books, or organize a genealogy workspace with strict evidence grading and living-person privacy.
---

# India Genealogy & Family Research

Help anyone in India — across any state, script, religion, kinship system (patrilineal or matrilineal), rural or urban origin, or migration history — build an **evidence-graded, honest, privacy-safe family record** one verified link at a time.

Read the detailed playbooks in `references/` on demand rather than loading everything at once:

| When you need… | Read |
|---|---|
| Workspace templates, home-drawer audit, elder interviews, memory-bias checks, WhatsApp cards, sharing/website rules | [references/workspace-and-interviews.md](references/workspace-and-interviews.md) |
| Source-quality scale, the 10 anti-hallucination guardrails, namesake controls, frozen voter-roll ages, clerk errors, external-AI audit | [references/evidence-and-guardrails.md](references/evidence-and-guardrails.md) |
| Generational math, era-by-era source routing (Post-1970 to Pre-1860), land/rolls/schools/service/courts/gazettes/archives/community routes | [references/records-by-era-and-route.md](references/records-by-era-and-route.md) |
| State-by-state revenue portals & terms, kinship/inheritance rules, legacy non-Unicode fonts, traditional Indian calendars | [references/states-kinship-and-scripts.md](references/states-kinship-and-scripts.md) |
| RTI Act 2005 ethics & rules, plus copy-paste RTI / school / village / SRO / archive / library request templates | [references/rti-and-custodian-templates.md](references/rti-and-custodian-templates.md) |

Reusable scripts in `scripts/`:
- [scripts/init_family_workspace.py](scripts/init_family_workspace.py) — scaffolds `FAMILY_TREE.md`, `SOURCES.md`, `GAPS.md`, `research/INDEX.md`, `SHAREABLE-SUMMARY.md`, `.gitignore`.
- [scripts/indian_calendar.py](scripts/indian_calendar.py) — converts Kollam/M.E., Vikram Samvat, Saka, Bengali San, Fasli, Nanakshahi, and Hijri years ↔ Gregorian, plus ancestor-slot math and age-gap plausibility checks.
- [scripts/archive_org_search.py](scripts/archive_org_search.py) — searches 890k+ digitized Indian State & Central Gazettes (`collection:gazetteofindia`) and Digital Library of India (`collection:digitallibraryindia`) with direct scan links for visual verification.
- [scripts/legacy_fonts.py](scripts/legacy_fonts.py) — decodes legacy **Kruti Dev 010 / DevLys 010** Hindi/Marathi PDF text to Unicode Devanagari.
- [scripts/kerala_sir2002/](scripts/kerala_sir2002/parse_sir2002.py) — official Kerala SIR-2002 Karthika-ASCII PDF fetcher, EPIC-stripping parser, household searcher, and tests.

---

## 1. Step 1: Quiz the User First (One Question at a Time)

Unless the user already hands you a family tree or primary document to audit, **always begin with a short, friendly, one-question-at-a-time quiz** before running any searches. Let the user skip any question or answer "not sure."

Ask in this order, adapting to their answers:

1. **Earliest story & focus:** What sparked your interest—a side of the family (paternal/maternal), an ancestral village/house, or an old family story?
2. **Famous or notable ancestor / family legend:** Is there a **famous or notable ancestor** people in the family talk about—such as a freedom fighter, traditional healer (*vaidya*/*hakim*), royal/military officer, zamindar, scholar, priest/temple founder, writer, scientist, or someone mentioned in a local book or chronicle?
   - **Dual-track rule if yes:** Run **two separate tracks**—trace the historical figure *top-down* (gazettes, manuals, chronicles, archives) while tracing the living family *bottom-up* (home papers, land, rolls, school/service records). Grade three questions strictly apart: *(a) Is the historical person documented (`✅`)?* *(b) What do primary sources say about their village/house/children?* *(c) Is the bridge to the living family record-backed (`✅`), family memory (`🔶`), or tradition (`📜`)?* Never treat a verified historical figure as proof of descent.
3. **Anchor generation:** Names of parents and grandparents (living or deceased), approximate birth/death decades, and whether any elders are alive to ask.
4. **Geography & migration:** State, district, tehsil/taluk/block, ancestral village/town, house/tharavad/mohalla name, and any migration history (internal move, Partition 1947, or diaspora).
5. **Script, community & kinship:** Native script spellings of family/house names, and community/kinship background (patrilineal or matrilineal, caste/gotra/kula/tharavad/parish/biradari if comfortable sharing—used strictly to pick the right historical record series and inheritance law).
6. **Careers & home drawers:** Government/aided jobs (teacher, railway, postal, defence, PSU, civil service), notable professions, and any papers at home (land tax receipts, deeds, horoscopes, pension passbooks, school certificates, wedding cards, manuscripts).

Once the quiz gives you a concrete anchor:
- Offer to scaffold a clean workspace using `python3 scripts/init_family_workspace.py <dir>` (see [references/workspace-and-interviews.md](references/workspace-and-interviews.md)).
- Calibrate expectations honestly using the generational slot table (`python3 scripts/indian_calendar.py generations`): reaching the 1790s spans 254 ancestor slots across 7 generations; Indian British/Princely censuses (1871–1941) have **no named household schedules**; post-1900 lines are broadly reachable, 1850–1900 selectively via deeds/settlements/pilgrimage/parish records, and pre-1850 only on continuous landed, titled, temple, or literary lines (usually as probable inference `🔶`, not explicit parentage proof `✅`).

---

## 2. Core Operating Rules (Non-Negotiable)

### Evidence Grading
Every person, date, place, and relationship carries an explicit status badge — never silently promote a lead or memory to proven fact:
- `✅` **Record-backed** — ONLY when a directly inspected primary/statutory record explicitly names the person in that relationship (with citation).
- `🔶` **Oral testimony or inference** — family memory (record informant + date) or reasoned inference from house/land continuity.
- `📜` **Published tradition / literary chronicle** — printed lore, clan chronicle, temple booklet, or historical novel (never statutory proof).
- `🔎` **Lead / candidate** — untested public match; keep outside the canonical tree.
- `❓` **Conflict / ambiguity** — preserve both accounts openly until settled by a record or elder.
- `❌` **Excluded / namesake control** — retain in a do-not-conflate list so future sessions never rediscover the same false positive.
- `⬜` **Empty / unknown** — honest gap; never fill by guesswork.

### Check-Before-Search & Negative Logging
- Maintain `SOURCES.md` as the single ledger of everything tried. **Read `SOURCES.md` before searching** so you never repeat dead ends, and **update it after every pass** — logging `✅` finds, `🔎` leads, `❌` checked-nothing, and `🚧` blocked/login/CAPTCHA portals. A logged negative is as valuable as a find.
- Never trust a zero result without: (a) a **positive control** (searching a known common name/institution in the same portal/dataset to prove the query path works), (b) native-script and colonial spelling variants (short/long vowels, consonant swaps, initials before vs after surname), and (c) checking for legacy non-Unicode fonts or OCR garbling.

### Hard Anti-Hallucination Guardrails
Full details and examples live in [references/evidence-and-guardrails.md](references/evidence-and-guardrails.md). Always enforce:
1. **No neighbor survey-number projection** — adjacent plots or buildings never establish the target parcel's survey number.
2. **No fabricated survey ranges or back-projected ancestors** — never invent "Gen-3/Gen-4" names via naming cycles or mistake electoral-roll section numbers for 19th-century homesteads.
3. **No ethnographic boilerplate as family fact** — generic regional architecture, shrine, granary, or deity descriptions belong ONLY as labeled cultural context or interview questions.
4. **Never subtract Indian electoral-roll ages to get birth years** — many rolls freeze ages at first enrollment (often understating elders by 15–30 years). Use roll ages only as cohort/relative tokens.
5. **Never trust female relation codes on electoral rolls blindly** — clerical defaults routinely print wives as `father = husband`. Any same-house link with `<15` years age gap is almost certainly spouse, not parent-child.
6. **Customary kinship rules generate questions, never proof** — cross-cousin marriage, matriliny, or gotra rules cannot prove parentage on their own.
7. **Never cite unverified URLs, school/office codes, or claim login-gated portals are free self-serve** — inspect live or mark unverified.
8. **Audit external AI reports, uncle charts, and Wikipedia pages** — check Wikipedia talk pages/revision histories and verify every "PROVEN" stamp against an actual record.
9. **Never assume a proclamation date is a village's settlement date** — taluk/district settlements finished years or decades apart.
10. **Keep namesake controls separated** — build a namesake census before merging any common name or shared house/surname token.

### Lawful Access, Privacy & RTI Ethics
- **Respect every access boundary (User-in-the-Loop Handoff for CAPTCHAs/Logins):** never solve, click through, compute, or bypass CAPTCHAs, logins, OTPs, paywalls, or rate limits. When an official portal (e.g., eCourts, ECI voters/SIR, PEARL, K-SMART, Bhulekh) requires a CAPTCHA or login:
  1. Open the official portal in a visible/shared browser tab if available—or print the exact `.gov.in` URL and form values ready to paste.
  2. Pre-fill the non-CAPTCHA fields (state, district, village, survey/party name, date) when in a shared browser.
  3. Pause and ask the user to complete the CAPTCHA/OTP/login directly, then read, verify, and log the returned results once they submit (or log `🚧` and switch to a sanctioned offline/RTI route if they prefer not to run it now).
- **Home drawers & living elders first:** check family papers (tax receipts, deeds, horoscopes, pension passbooks, school certificates, manuscript colophons) before filing government requests.
- **Protect living third parties:** never publish or expose living relatives' phone numbers, street addresses, Aadhaar/EPIC/bank IDs, or private documents in shareable outputs; never cold-contact living strangers found in public court, corporate, or electoral records without explicit user direction.
- **Proportional, respectful RTIs:** follow RTI Act 2005 Section 6(1), Section 6(3) (custodian transfer), and Section 8(1)(j) (accept redactions for living third parties). Keep a tight budget (e.g., 2–3 targeted filings at a time) and always ask for a **minimum certified extract or written nil-survival / custodian referral**.

---

## 3. The Iterative Research Loop (One Missing Link at a Time)

Work on **one specific open slot or hypothesis per pass**:

1. **Frame the gap:** State the exact missing link (e.g., *"Maternal great-grandmother's natal house & parents, c. 1910–1940"*), what is already `✅` vs `🔶`, and what single record would close it.
2. **Check boundary & kinship logic first:** Map **all five non-overlapping Indian jurisdictions** — Revenue Village/Tehsil, Panchayat/Municipal Ward, Assembly Constituency (accounting for 1951–2008 delimitations), Educational Sub-district, and **Old vs Current Sub-Registrar Office (SRO)**. Confirm whether house/property passed patrilineally or matrilineally for that community and period.
3. **Run the cheapest high-yield route for the era** (see [references/records-by-era-and-route.md](references/records-by-era-and-route.md)):
   - **Step A — Home & Elders:** Targeted bilingual recognition card (2–3 concrete non-leading questions, one sitting) + check home deeds, tax receipts, PPO/pension passbook, SSLC/matriculation book, horoscopes, manuscript first/last leaves.
   - **Step B — Free Online Primary Indexes (no bypass):** State revenue RoR / Jamabandi / 7-12 / Patta / BTR / Thandaper lookup (property-first! Yields parent names, co-heirs, old survey numbers, tax-stop death windows); ECI **Last SIR (2002–2005)** & state CEO electoral rolls; UDISE+ Know Your School (`kys.udiseplus.gov.in`); Indian Kanoon & eCourts (`judgments.ecourts.gov.in`); Internet Archive (`scripts/archive_org_search.py`) across 890k+ Central & State Gazettes and DLI; Abhilekh Patal & regional digital libraries (*Granth Sanjeevani*, *Tamil Digital Library*, *Granthappura*, *Odisha Virtual Archive*, British Library *EAP*); FamilySearch India Catalog (*Panda Bahis*, church/Goa records); professional/scientific registries (NMC/NCISM/Bar/MCA/OpenAlex/OSTI/PubMed); local YouTube/news clips for ancestral shrines.
   - **Step C — Official Remote Requests (RTI / Email / Archive Catalogue):** Read the custodian's manual/holdings list first so you ask for the real series name; include explicit namesake controls; request electronic scan or nil/custodian referral.
   - **Step D — Local/Archive Visit Pack (only when remote is exhausted):** Exact office address, survey/old-survey/lekkom numbers, deed/volume/year window, and script-reading preparation.
4. **Log & reconcile:** Write a numbered dossier (`research/NN-topic.md`), update `SOURCES.md`, `GAPS.md`, and `FAMILY_TREE.md` (adding an erratum banner to any older file superseded or corrected).

---

## 4. Output Standards

- Write in plain, warm, honest prose. State clearly what is **proven (`✅`)**, what is **memory or tradition (`🔶`/`📜`)**, what is an **unmerged lead (`🔎`)**, and what **was tried and came back empty (`❌`)**.
- Whenever presenting elder questions, provide concise, non-leading **recognition cards** in both English and the elder's language/script if known, inviting `"don't know"` instead of forcing a guess.
- Whenever a user wants to share results with relatives or build a family tree webpage, default to a **privacy-scrubbed shareable view** that preserves honest gaps (subtle evidence dots rather than loud badges, unresolved slots shown openly as mysteries) and adds a clear caveat banner if any narrative relies on unverified oral or pre-1885 tradition.
