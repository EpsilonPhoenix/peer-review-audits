# Audit Report: Global and regional importance of the tropical peatland carbon pool

## Executive Summary

- **Paper ID:** `10_1111_j_1365_2486_2010_02279_x_89d7a4c17b`
- **Status:** `completed`
- **Authors:** Susan E. Page, John O. Rieley, Christopher J. Banks
- **Year:** 2011
- **Venue:** Global Change Biology
- **Discipline:** Physical Sciences
- **DOI:** `10.1111/j.1365-2486.2010.02279.x`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Literature synthesis and country-level inventory compilation across tropical countries (23.5°N–23.5°S) aggregating peatland area, peat thickness, volume, bulk density, and carbon content into minimum, best, and maximum estimates.
- **Generated At:** 2026-12-28 21:55:29 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 2 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Table 1; Table 6] (Tables: table_4, table_15): Best estimate of tropical peatland area is 439,238 km2 (~11% of global peatland area), of which 247,778 km2 (57%) is in Southeast Asia.
  > Our best estimate of tropical peatland area is 439,238 km2 (~11% of global peatland area) of which 247,778 km2 (57%) is in Southeast Asia.
- **`C2`** [Abstract; Table 3; Table 7] (Tables: table_9, table_16): Tropical peat volume is estimated at 1,756 Gm3 (~22–33% of global peat volume), with 77% in Southeast Asia.
  > We estimate the volume of tropical peat to be 1,756 Gm3 (~22-33% of global peat volume) with the highest share in Southeast Asia (77%).
- **`C3`** [Abstract; Table 5; Table 8] (Tables: table_14, table_17): Tropical peatland carbon pool best estimate is 88.5 Gt (range 81.5–91.8 Gt), equal to 17–19% of the global peat carbon pool, with 68.5 Gt (77%) in Southeast Asia.
  > This new assessment reveals a larger tropical peatland carbon pool than previous estimates, with a best estimate of 88.5 Gt (range 81.5-91.8 Gt) equal to 17-19% of the global peat carbon pool.
- **`C4`** [Abstract; Table 5] (Tables: table_13): Indonesia holds 57.4 Gt (65%) and Malaysia holds 9.1 Gt (10%) of the tropical peatland carbon pool.
  > A single country, Indonesia, holds the largest share (57.4 Gt, 65%), followed by Malaysia (9.1 Gt, 10%).
- **`C5`** [Abstract]: Revised Indonesian and Malaysian forest soil carbon pools are 77 Gt and 15 Gt respectively (total forest carbon 97 Gt and 19 Gt), with peat carbon comprising 74% of Indonesian and 60% of Malaysian soil carbon.
  > Peat carbon comprises 60% of the total soil carbon pool in Malaysia and 74% in Indonesia.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [HIGH] Table 8 uses a 2.0 m carbon density (1466 t C ha^-1) while labeling it as 2.3 m thickness, understating global peat carbon by ~78 Gt (`tkt_6a4cbaf7e57d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Table 8 and the accompanying Results text state that boreal/temperate peat has a carbon density of 1099.5 t C ha^-1 at a mean thickness of 1.5 m (implying 733.0 t C ha^-1 per metre). They then claim to apply a mean thickness of 2.3 m (Gorham, 1991) with a carbon density of 1466 t C ha^-1. However, 1466 / 733.0 = 2.0000 m exactly—not 2.3 m. By contrast, Table 7 actually applies 2.3 m to boreal/temperate volume (8,180 Gm^3 / 3,556,410 km^2 = 2.3001 m). At 2.3 m, linear scaling gives 1685.9 t C ha^-1, raising the best-estimate boreal/temperate pool from 521.4 Gt to 599.6 Gt (+78.2 Gt), the global pool from 609.9 Gt to 688.1 Gt, and lowering the tropical share of the 2.3 m global pool from 14.5% (reported 15%) to 12.9%.

**Evidence Anchors:**
- **Location:** Results (p. 19) (`text`, file `parsed/paper.md`)
> 2.3 m for boreal and sub-arctic peat (Gorham, 1991) and thus a higher carbon density
- **Location:** Results (p. 19) (`text`, file `parsed/paper.md`)
> value of 1466 t C ha-1, results in a larger estimate of the global peat carbon store of
- **Location:** Table 8 (parsed/paper.md) (`table`, file `parsed/paper.md`)
> thickness 1.5 m (t ha-1)1 | 1099.5 | 1099.5 | 1099.5 |

**Math / Logic Trace:**

From 1.5 m carbon density 1099.5 t C ha^-1: unit density = 1099.5 / 1.5 = 733.0 t C ha^-1 m^-1. Reported 2.3 m density = 1466.0 t C ha^-1 -> implied depth = 1466.0 / 733.0 = 2.0000 m (exact 4/3 factor). True linear scaling to 2.3 m = 733.0 * 2.3 = 1685.9 t C ha^-1. Across best-estimate boreal/temperate area 3,556,410 km^2 (3.55641e8 ha): 3.55641e8 * 1466 / 1e9 = 521.4 Gt (reported) vs 3.55641e8 * 1685.9 / 1e9 = 599.6 Gt (+78.2 Gt). Table 7 cross-check confirms Table 7 used 2.3 m: 8,180 Gm^3 / 3,556,410 km^2 = 2.3001 m.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Table 8 and the accompanying Results text state that boreal/temperate peat has a carbon density of 1099.5 t C ha^-1 at a mean thickness of 1.5 m (implying 733.0 t C ha^-1 per metre). They then claim to apply a mean thickness of 2.3 m (Gorham, 1991) with a carbon density of 1466 t C ha^-1. However, 1466 / 733.0 = 2.0000 m exactly—not 2.3 m. By contrast, Table 7 actually applies 2.3 m to boreal/temperate volume (8,180 Gm^3 / 3,556,410 km^2 = 2.3001 m). At 2.3 m, linear scaling gives 1685.9 t C ha^-1, raising the best-estimate boreal/temperate pool from 521.4 Gt to 599.6 Gt (+78.2 Gt), the global pool from 609.9 Gt to 688.1 Gt, and lowering the tropical share of the 2.3 m global pool from 14.5% (reported 15%) to 12.9%.
  - **Anchor (Results (p. 19), `text`, `parsed/paper.md`):**
    > 2.3 m for boreal and sub-arctic peat (Gorham, 1991) and thus a higher carbon density
  - **Anchor (Results (p. 19), `text`, `parsed/paper.md`):**
    > value of 1466 t C ha-1, results in a larger estimate of the global peat carbon store of
  - **Anchor (Table 8 (parsed/paper.md), `table`, `parsed/paper.md`):**
    > thickness 1.5 m (t ha-1)1 | 1099.5 | 1099.5 | 1099.5 |
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 7, Table 8, and Results p. 19 (all Gorham 1991 references checked). Scaling boreal/temperate carbon density from 1.5 m (1099.5 t C ha^-1 -> 733.0 t C ha^-1 m^-1) to the stated 2.3 m thickness yields 1685.9 t C ha^-1, NOT 1466 t C ha^-1. Because 1466 / 733.0 = 2.0000 m exactly, Table 8 inadvertently applied a 2.0 m factor while labeling it 2.3 m, even though Table 7 applied 2.3 m to boreal/temperate volume (8,180 Gm^3 / 3,556,410 km^2 = 2.3001 m). This understates the 2.3 m boreal/temperate and global carbon pools by 78.2 Gt (521.4 vs 599.6 Gt and 609.9 vs 688.1 Gt) and shifts the tropical share of the 2.3 m global pool from 14.5% to 12.9%.
  - **Anchor (Results (p. 18), `text`, `parsed/paper.md`):**
    > temperate peat, as suggested by Gorham (1991), produces a peat volume of 8,180

### [MEDIUM] Abstract and Results text misstate global shares compared to Tables 7 and 8 (volume share ~22–33% vs 17–25%; carbon share 11–14% vs 14–19%) (`tkt_a2f8b235a3b2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Cross-checking the headline percentages in the Abstract and Results text against Tables 7 and 8 reveals two transcription/reporting mismatches. First, the Abstract states that tropical peat volume of 1,756 Gm^3 represents '~22-33% of global peat volume', whereas Table 7 yields 23–25% under boreal/temperate thickness 1.5 m (Global 1: 6,904–7,205 Gm^3) and 17–18% under 2.3 m (Global 2: 9,725–10,075 Gm^3); none of the six entries reach 33% and the 2.3 m estimates fall well below 22%. Second, on page 19 the Results text states 'the tropical peat carbon pool is between 11 and 14% of the global peat carbon pool', which matches Southeast Asia's shares in Table 8 (11% and 14%) rather than the total tropical shares (14–15% and 17–19%; Abstract states 17–19%).

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> volume of tropical peat to be 1,756 Gm3 (~22-33% of global peat volume) with the
- **Location:** Results (p. 19) (`text`, file `parsed/paper.md`)
> assessments, the tropical peat carbon pool is between 11 and 14% of the global peat

**Math / Logic Trace:**

Table 7 volume shares:
- Global 1 (1.5 m): 1618/6904 = 23.44%, 1756/7091 = 24.76%, 1822/7205 = 25.29% (reported 23%, 25%, 25%)
- Global 2 (2.3 m): 1618/9725 = 16.64%, 1756/9936 = 17.67%, 1822/10075 = 18.08% (reported 17%, 18%, 18%)
None of these fall near 33%, and Global 2 falls below 22%. In Table 8, Southeast Asia carbon shares are 11% (2.3 m) and 14% (1.5 m), whereas tropical carbon shares are 14–15% (2.3 m) and 17–19% (1.5 m); the Results text mistakenly attributes Southeast Asia's 11–14% share to all tropical peatlands.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Cross-checking the headline percentages in the Abstract and Results text against Tables 7 and 8 reveals two transcription/reporting mismatches. First, the Abstract states that tropical peat volume of 1,756 Gm^3 represents '~22-33% of global peat volume', whereas Table 7 yields 23–25% under boreal/temperate thickness 1.5 m (Global 1: 6,904–7,205 Gm^3) and 17–18% under 2.3 m (Global 2: 9,725–10,075 Gm^3); none of the six entries reach 33% and the 2.3 m estimates fall well below 22%. Second, on page 19 the Results text states 'the tropical peat carbon pool is between 11 and 14% of the global peat carbon pool', which matches Southeast Asia's shares in Table 8 (11% and 14%) rather than the total tropical shares (14–15% and 17–19%; Abstract states 17–19%).
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > volume of tropical peat to be 1,756 Gm3 (~22-33% of global peat volume) with the
  - **Anchor (Results (p. 19), `text`, `parsed/paper.md`):**
    > assessments, the tropical peat carbon pool is between 11 and 14% of the global peat
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 7, Table 8, Abstract, and Results p. 19. No derivation anywhere in the paper produces '~22-33%' for tropical peat volume as a share of global volume (Table 7 yields 23.4%–25.3% under 1.5 m and 16.6%–18.1% under 2.3 m). On p. 19, the Results text reports '11 and 14%' as the tropical share of the global peat carbon pool, which verbatim matches Southeast Asia's shares in Table 8 (11% at 2.3 m, 14% at 1.5 m) rather than the total tropical shares (14–15% and 17–19%). Both mismatches directly affect headline Abstract/Results percentages.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > volume of tropical peat to be 1,756 Gm3 (~22-33% of global peat volume) with the


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
