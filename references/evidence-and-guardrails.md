# Evidence Grading & The 10 Anti-Hallucination Guardrails

## 1. Status Legend & Source-Quality Scale

### Relationship & Fact Status Badges
| Badge | Meaning | Promotion Rule |
|---|---|---|
| `✅` | **Record-backed** | ONLY when an inspected A1/A2 record explicitly names the person *in that exact relationship* (e.g., "X, son/daughter/wife of Y", or joint heir on a deed/RoR). |
| `🔶` | **Oral testimony / inference** | Family memory (attribute informant + date) OR reasoned inference from matching house/land/cohort without explicit parentage text. Most pre-1850 links stay `🔶`. |
| `📜` | **Published tradition / chronicle** | Printed legends, *vamshavali*, *bakhar*, *buranji*, *khyat*, temple booklets, community memoirs, or historical novels. Useful historical anchor, NEVER statutory proof of descent. |
| `🔎` | **Open lead / candidate** | Untested public record match (voter roll, court docket, directory, gazette). Keep outside the canonical tree until bridged. |
| `❓` | **Conflict / ambiguity** | Two testimonies or sources disagree. Preserve BOTH visibly until a primary record or decisive elder check settles it. |
| `❌` | **Discredited / namesake control** | Proved unrelated or chronologically impossible. Keep logged in a do-not-conflate list so nobody re-merges it later. |
| `⬜` | **Empty / unknown** | Confirmed gap with no name yet. |

### Source-Quality Scale (Copies Count Once!)
- **A1 (Primary institutional/statutory):** Original or certified civil register, land/revenue settlement register, registered deed, court judgment/decree, service book, school admission register, contemporary gazette notification, contemporary archival manuscript.
- **A2 (Near-primary contemporary):** Contemporary eyewitness memoir, contemporaneous newspaper report, dated personal correspondence, family manuscript colophon, printed wedding/obituary card.
- **B (Scholarly / curated secondary):** Peer-reviewed history, Official District Gazetteers, university PhD theses (Shodhganga), documented archival guides.
- **C (Tertiary / community-edited):** Wikipedia, Schoolwiki histories, third-party corporate/PIN aggregators, unsourced blogs, family websites. **Always check for circular citations** (Blog A → Wikipedia → Blog B = ONE unverified source, not three!). On Wikipedia, **inspect the revision history and Talk page** — a single editor adding *"from what I know"* with no citation is oral lore (`📜`), not a reference.
- **D (Absence / unsourced claim):** Zero search hits (proves only non-indexing or spelling mismatch unless calibrated) or unsourced AI/family assertion.

---

## 2. The 10 Documented Failure Modes to Actively Block

Every guardrail below addresses a real error pattern observed in large Indian genealogy investigations:

### 1. Neighbor Survey-Number Projection
- **Trap:** Finding a survey number on a municipal/panchayat building record or neighbor's plot on the same street and projecting it onto the ancestral house (e.g., assuming the family house is Old Survey 40–45 because nearby buildings use those numbers, when the real revenue plot turns out to be in a completely different survey block).
- **Rule:** Building tax assessment ≠ land title. Assign a survey/khasra/khata number ONLY from a land tax receipt, BTR/RoR/7-12/Jamabandi, registered deed, or official Village Office correlation statement explicitly naming the target holder/parcel.

### 2. Fabricated Survey Ranges & Back-Projected Ancestors
- **Trap:** Inventing plausible survey blocks (e.g., guessing a round range like `Old Survey 100–130`) or fabricating 19th-century ancestors (`Ancestor I`, `Matriarch I`) by running an imagined A→B→A→B naming cycle backwards — or mistaking modern electoral-roll section/house numbers for 19th-century homestead settlements!
- **Rule:** Never invent a numbered ancestor (`Name I / II`) or survey range not printed on an inspected source. If an 1800s generation has no recorded name, leave the slot `⬜` empty.

### 3. Ethnographic & Architectural Boilerplate Projected as Family Fact
- **Trap:** Generating rich descriptions of typical regional manor houses, granaries, ancestral shrines, weapons, groves, or rituals (*haveli*, *nalukettu*, *wada*, *rajbari*, *kuldevi*, *kavu*) and presenting them as specific features of the user's ancestral home without witness or record confirmation.
- **Rule:** Generic regional history is welcome ONLY under a clearly labeled **"Regional Context / Questions to Ask Elders"** heading — never inside the family's confirmed history.

### 4. Frozen Electoral-Roll Age Back-Calculation
- **Trap:** Subtracting an Indian voter's printed roll age from the roll year (`2002 - 63 = 1939`) and presenting it as a confirmed birth year. Across many Indian states, electoral rolls **freeze ages at first enrollment** — often understating older voters by 15–30 years while young adults are near-accurate (identical frozen ages can recur unchanged across a 2002 roll and a 2020s roll!).
- **Rule:** Use roll ages ONLY as **relative cohort cues** (e.g., spotting twins who share exact age + father + house, or rough generation ordering). Verify exact birth years via school/SSLC records, service books, horoscopes, or civil certificates.

### 5. Electoral-Roll Clerk Relation-Code Miscoding (The "Wife Printed as Daughter" Trap)
- **Trap:** Reading a woman's printed relation code (`Father / പി / S/o / D/o`) literally when she lives in the same house as a man close to her age. Large-scale statistical audits of Indian rolls show that clerks leave the default `father` code unchanged on massive shares of entries — **nearly half of same-house links cannot be parent-child (`<15` year age gap), and ~96% of those miscoded rows are wives listed under their husbands!**
- **Rule:** **Never read a co-resident woman's `father = X` roll entry as "daughter of X" when `age(X) - age(woman) < 15` (or when X is her clear peer).** She is almost certainly X's wife. Check the whole household together before inferring sister vs wife!

### 6. Customary Kinship Logic Treated as "Mathematical Proof"
- **Trap:** Treating cultural marriage rules (e.g., South Indian cross-cousin *murapennu* vs parallel-cousin taboo; matrilineal house inheritance; North Indian gotra exogamy) as "irrefutable proof" that two people were full siblings or born in a specific house. Real families partition, migrate, remarry, adopt, or misremember which side was linked.
- **Rule:** Use kinship rules to **spot anomalies and generate targeted elder/deed questions**, never to upgrade a relationship to `✅`.

### 7. Unverified Portals, Codes & Self-Serve Claims
- **Trap:** Inventing plausible government URL patterns (`/school/12345`), guessing school/village codes, citing book editions never checked, or claiming a login-walled state archive portal offers free instant scans.
- **Rule:** Inspect every portal/URL live before recommending it as self-serve. Explicitly mark portals requiring registration, fees, OTP, or CAPTCHA as `🚧`.

### 8. External AI Reports & Unaudited Family Charts
- **Trap:** Importing claims from an uncle's printed chart, a community souvenir, or an earlier AI "deep research" output that stamps `PROVEN` on everything. Real audits catch fabricated address merges (splicing a building from another district into the ancestral village), wrong-district directory hits, and false negatives caused by bad OCR searches.
- **Rule:** Run a **claim-by-claim reconciliation table** (claim → actual source inspected → real status `✅`/`🔶`/`📜`/`🔎`/`❌`) before adding anything from an external report to `FAMILY_TREE.md`.

### 9. Uncalibrated Zero Results, Legacy Fonts & Narrow Regexes
- **Trap:** Concluding a person "isn't in the archive/roll/book" when (a) the PDF stores vernacular text in a legacy non-Unicode ASCII font, (b) a regex required a compound suffix and missed the shorter house stem, (c) a 19th-century British author used colonial spelling (e.g., `Keshub Chunder`, `Mookerjee`, `Chatterjea`, `Bhattacherjee`, `Nayar`, `Pillay`, `Moodelly`), (d) a portal hasn't digitized that year at all, or (e) OCR garbled the vernacular text.
- **Rule:**
  1. Run a **positive control query** (a known common name or known record from the same year/locality) before trusting zero hits.
  2. Search raw stems, short/long vowels, colloquial consonant shifts (`v↔m`, `l↔r`, `s↔sh`, `b↔v`), and colonial transliterations.
  3. Visually inspect the scanned page image (`.jp2`/PDF) for any decisive match or suspicious negative — never rely on raw OCR text alone.
  4. When you catch an earlier regex/scope error, add a clear **Erratum** banner at the top of the old dossier and record the correction.

### 10. Proclamation Date ≠ Village Settlement Date
- **Trap:** Assuming that because a state/presidency passed a Land Settlement Proclamation in year X (e.g., 1886), your village's printed settlement register carries year X. Taluk-by-taluk survey and settlement operations across British India and Princely States often ran for 15–30 years.
- **Rule:** Check the official **Settlement Final Report** or State Archives Manual for your exact district/tehsil before requesting records, so your RTI/archive request asks for the true record series and actual completion years.

---

## 3. Namesake Control Censuses & Conflation Testing

Indian personal names, patronymics, village surnames, and house names repeat heavily within a single tehsil or taluk (a single house name can occur in 10–90+ unrelated households across Hindu, Muslim, and Christian communities!).

Before merging ANY public-record match into the tree, run a **4-point Conflation Test**:
1. **Chronological Feasibility Check:** Does the candidate's implied birth/death window survive hard cutoffs? (Use `scripts/indian_calendar.py --check-gap`: parent-child gap `<15` or `>55` yrs; sibling span `>30` yrs -> test two-father / remarriage / nephew namesake; candidate born *after* the known parents died -> hard `❌` exclude!)
2. **Whole-Household & Booth/Locality Clustering:** Pull the **entire household** (every co-resident voter or co-holder on a land account), never a single isolated row. Check community/religion markers, exact village/ward/polling-station, and neighboring plots.
3. **Namesake Control Census:** Count how many *other* households in the same constituency/district share the same name pair or house stem. If 15 unrelated families share it, a bare name match is `🔎` at best.
4. **Active Disconfirmation (Overlap Test):** For famous-ancestor or freedom-fighter claims, explicitly test alternative explanations (a village namesake, an older relative, a minor local event) and require **independent convergence** of at least two distinct identifiers (e.g., name + father/mother + exact house/village + era) before linking.
