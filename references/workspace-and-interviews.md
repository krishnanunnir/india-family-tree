# Workspace Layout, Home-Drawer Audit, Elder Interviews & Sharing

## 1. The Opening User Quiz & Famous-Ancestor Track

When starting with a brand-new user, run a **short, warm, one-question-at-a-time quiz** (skip any question freely; jump straight into auditing if they already bring a tree or primary record):

1. **Opening hook:** *"Which side of your family—or what earliest family story—would you like to explore first?"*
2. **Famous / notable ancestor check:** *"Is there any famous or notable ancestor people in your family talk about (a freedom fighter, traditional doctor/healer, military/royal figure, writer, temple/institution founder, scientist, or local legend)? Even a vague story helps!"*
   - If **yes**, log it as a **Top-Down Historical Track** separate from the **Bottom-Up Lineage Track**. Check: (a) what contemporary/primary records actually document that person, (b) whether any published tradition links them to the family's village/house, and (c) what exact intervening generations are missing. Watch especially for **fame/legend inflation** (pulling an 1800s figure forward into living memory) and **village namesake conflation**.
3. **Anchor names & living elders:** Parents, grandparents, rough decades, and which elders are alive to ask.
4. **Ancestral place & migration:** State, district, tehsil/taluk, village/town, house/tharavad/mohalla name, and any Partition/urban/overseas migration.
5. **Native script & kinship:** Native-script spellings and patrilineal vs matrilineal tradition (to target the right land/deed/archive series).
6. **Careers & home papers:** Government/aided jobs, professions, and what sits in home drawers right now.

---

## 2. Single-Source-of-Truth Workspace Layout

Keep every family research project in one clean folder (ideally a private Git repository so every correction has version history). Scaffold it automatically with:

```bash
python3 scripts/init_family_workspace.py /path/to/my-family --family "Surname / House" --state "State"
```

| File | Role | Update Rule |
|---|---|---|
| `FAMILY_TREE.md` | Canonical tree, slot-by-slot generational gap tracker, ranked leads, and consolidated elder question queue | Update ONLY after verifying against an inspected record or dated oral note; keep `✅` / `🔶` / `📜` / `🔎` / `❓` / `⬜` strict |
| `SOURCES.md` | **Mandatory check-before-search & update-after-search ledger** covering every portal, archive, book, roll, and RTI tried | Log finds (`✅`/`🔎`), negatives (`❌`), and blocks (`🚧`) with exact search terms, dates, and URLs |
| `GAPS.md` | Actionable open gaps separated by vector: **Home/Elder**, **Online Remote**, **RTI/Office**, **In-Person Archive** | Retire or downgrade gaps immediately when resolved or discredited |
| `research/INDEX.md` | Index of all numbered dossiers with **trust rating** (`Current`, `Partially superseded`, `Audit needed`, `Control`) | Prevents old speculative notes from polluting later sessions |
| `research/NN-topic.md` | Numbered, dated research logs (one question or sweep per file) | Never silently rewrite history; add a top **Erratum / Superseded** banner if a later finding corrects it |
| `SHAREABLE-SUMMARY.md` | Living-person privacy-scrubbed summary for relatives | Strip living persons' phones, emails, exact street/door numbers, Aadhaar/EPIC/bank IDs, and unverified leads |
| `.gitignore` | Blocks raw PDFs, bulk roll JSONLs, `.local/`, personal scans from accidental commit | Never commit living third-party bulk dumps or sensitive ID scans to a shared repo |

**Separate Positive Leads from Namesake Watchlists:** Keep promising unmerged matches (`Positive Leads`) physically separate from excluded namesakes (`Negatives / Do-Not-Conflate Watchlist`). Never delete a discredited namesake — retaining why it failed stops you from wasting hours re-discovering it later.

---

## 3. The Home-Drawer Audit (Always Before Online or RTI Search)

One afternoon sorting a grandparent's trunk or file folder routinely saves months of government applications. Ask the family to photograph (front and back, plus cover/last page):

1. **Property & Tax Papers**
   - Latest **Land Tax / Revenue Receipt** (gives Village, Tehsil/Taluk, Survey/Khasra/Khata/Thandaper/Patta/Dag number — the single master key to pre-1950 records!).
   - **Title Deeds, Sale Deeds, Gift Deeds, Partition Deeds (*Bhagapatram* / *Batwara* / *Vibhajan Patra* / *Vantni*)**: Read the **prior-deed recitals** (*Munnaadharam* / *Sabiq Dastavez* / Chain of Title) at the top — a single 1950s deed often recites three earlier generations and an 1890s deed number.
   - **Panchayat / Municipal House Tax Receipts**: Gives Old Door ↔ New Door numbers linking electoral rolls to current houses.
2. **Employment, Pension & Education Papers**
   - **Pension Passbook / PPO (Pension Payment Order)** for any retired government, railway, postal, defence, PSU, or aided-school employee: gives exact PPO number, treasury/bank, and department to unlock Service Book Vol. 1 Page 1 and Family Pension nominations.
   - **SSLC / Matriculation / Board Marksheet & Transfer Certificate (TC)**: Prints exact DOB, father's/guardian's name, caste/community (pre-reform), and school name.
   - **Retirement / Felicitation / School Centenary Souvenirs (*Smaranika* / *Abhinandan Granth*)**.
3. **Vital & Legal Papers**
   - **Paper Death Certificates** (modern Indian death certificates list **both father's and mother's names** and the exact registration number & local body — far easier than brute-forcing online portals).
   - **Legal Heirship / Succession Certificates**, Ration Cards (old paper booklets list entire multi-generational households with ages), Passports, Driving Licences.
4. **Traditional & Cultural Heirlooms**
   - **Horoscopes (*Jathakam* / *Janampatri* / *Kundali*)**: Exact birth date, time, nakshatra in local calendar era (convert with `scripts/indian_calendar.py`), and often parents' names and natal house/gotra.
   - **Wedding Invitations (*Kalyana Patrika* / *Lagpatrika*) & Death/Shraddha Cards**: Name both sets of parents, grandparents, ancestral villages, and house/clan names in one printed card!
   - **Old Account Books, Rent Receipts, Letters, Family Bibles, Quran Flyleaves, Palm-Leaf/Paper Manuscripts (*Grandhams* / *Pothis* / *Bahis*)**: Photograph the **first and last leaves (colophons)** — scribes and owners frequently signed their names, village, and traditional-era year there. (If fragile palm leaves or rare family records exist, mention institutional preservation programmes such as State Community Archives or the National Mission for Manuscripts.)

---

## 4. Conducting Elder Interviews & Memory-Consistency Audits

### Interview Rules
- **Record verbatim in the elder's own language and script** (plus informant name and date). Never "tidy up" conflicting details silently.
- **Bundle 2–3 concrete questions per sitting** rather than interrogating for an hour.
- **Use recognition over open recall:** Showing a photo, a printed household cluster from a 2002 voter roll, or a specific school/village name triggers memories far better than *"Who was your great-grandfather?"*
- **Explicitly normalize "I don't know":** Always add *"If you're not sure, just say 'not sure' — guessing can mix up two different families."*
- **Run blind independent re-asks:** When two details conflict, ask another sibling/cousin the same neutral question **without telling them the first elder's answer**.

### Six Elder-Memory Biases to Audit Gently
Elders in their 70s–90s preserve priceless truth, but six predictable memory shifts occur across Indian oral histories. Treat every oral name as a separate `🔶` token until cross-checked:

1. **Generation compression (telescoping):** Attributing one remembered grandparent couple to *both* sides of a cousin marriage or collapsing two generations 20 years apart into one couple.
2. **Same-initial / phonetic name swap:** Swapping two similar names from the same generation (e.g., *Raghavan* vs *Ramachandran*, *Harishankar* vs *Harinarayan*, *Suryanarayana* vs *Satyanarayana*). Always anchor by **ancestral house / village / spouse**, not given name alone.
3. **Fame / legend inflation (pulling ancestors forward):** Pulling a famous figure from 150 years ago (a royal physician, freedom fighter, pandit, or zamindar) forward into living memory, or blending a locally famous practitioner into the family tree. Always ask for **exact name, house/mohalla, and town**.
4. **Recycled revered names:** Indian families routinely reuse a grandfather's, grandmother's, or deified ancestor's name across generations. Never merge a ~1900 ancestor with an ~1800 ancestor just because the name and village match.
5. **Kinship-rule anomaly (swapped sibling link):** Memory usually remembers *"they were first cousins"* accurately, but may swap *which* parents were siblings. Check against the community's marriage rules (e.g., cross-cousin preferred vs parallel-cousin taboo in South India; gotra/sapinda rules in North India; both cousin types permitted in Muslim families) to frame a sharp **diagnostic question** — never treat the rule itself as proof.
6. **Public-event blending:** A family memory of "the freedom movement" or "Partition" may refer to a local speech/protest, a khadi/school event, a relative of the same generation, or a famous village namesake. Pivot to **Event-First** verification before assuming a formal government pension file exists.

---

## 5. Bilingual WhatsApp / Phone Recognition Card Template

Send short, respectful, non-leading cards that an elder (or a relative reading aloud to them) can answer in two minutes via voice note:

```text
[Greeting in family language], I am putting together our family tree carefully so we don't mix up families with similar names. Could you check just 2–3 quick questions whenever you have a minute? If anything isn't familiar, just say "not sure" — we don't want to guess!

1. [Anchor name & place]: On an old [year] voter list / land record for [Village/Ward], we see [House/Mohalla Name] with [Name A] and [Name B]. Do you recognize this household as our relatives, or is it a different family with the same house/surname?
2. [Exact discriminator]: Was [Person X]'s father [Candidate 1] or [Candidate 2]? And which village/house did [Mother/Wife] originally come from?
3. [Paper check]: Does anyone at home still have an old land tax receipt, partition deed, horoscope, pension passbook, or wedding card mentioning [Ancestor]? (A quick phone photo is enough — no private bank/ID details needed.)
```

*(Draft the card in the family's native script alongside English when requested.)*

---

## 6. Sharing & Presenting a Family Tree Responsibly

When turning a research workspace into a shareable document or static website for family gatherings:

- **One canonical source of truth:** Generate or update shareable views from `FAMILY_TREE.md`; never let a pretty HTML page drift ahead of verified evidence.
- **Quiet, honest evidence grading:** On family-facing trees, prefer subtle visual cues (e.g., muted color dots for *Record-backed*, *Family memory*, and *Open mystery* with dashed cards for unknown slots) over cluttered warning badges, while keeping full citations in the person detail panel.
- **Keep open gaps visible:** Never invent placeholder ancestors, birth dates, or bios to make the tree look symmetrical. Show unresolved branches openly as **Mysteries** that invite relatives at gatherings to contribute clues.
- **Add an honesty banner on pre-audit narratives:** If sharing an older family chronicle or oral history page that mixes tradition with records, put a clear note at the top stating where statutory documentation stops and where family tradition begins.
- **Living-person privacy gate:** Before sharing outside the immediate household (or hosting on a public URL), scrub living people's exact birth dates, phone numbers, residential door numbers, vehicle numbers, and workplace/court details unless every living individual consents.
