# Audit Report: Carbon emissions from land use and land-cover change

## Executive Summary

- **Paper ID:** `10_5194_bg_9_5125_2012_8d530a2aaa`
- **Status:** `completed`
- **Authors:** Richard A. Houghton, Joanna I. House, Julia Pongratz, Guido R. van der Werf, Ruth S. DeFries, Matthew C. Hansen, Corinne Le Quéré, Navin Ramankutty
- **Year:** 2012
- **Venue:** Biogeosciences
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/bg-9-5125-2012`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Literature synthesis and cross-model comparison of 13-15 global and tropical land-use and land-cover change (LULCC) carbon flux estimates (bookkeeping models, process-based ecosystem models, and satellite/fire-based estimates)
- **Generated At:** 2026-12-28 22:10:06 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (p. 1) and Section 1 (p. 1)]: The net flux of carbon from LULCC accounted for 12.5% of anthropogenic carbon emissions from 1990 to 2010 (Abstract), whereas Section 1 cites 12.5% over 2000 to 2009 and 20% in the 1980s and 1990s.
  > The net flux of carbon from land use and landcover change (LULCC) accounted for 12.5 % of anthropogenic carbon emissions from 1990 to 2010.
- **`C2`** [Abstract (p. 1) and Section 2 (p. 2-3), Table 1 (p. 4)] (Tables: table_1): Across the 13 model estimates of annual LULCC net carbon emissions, the mean and standard deviation are 1.14 ± 0.23 Pg C yr-1 for the 1980s and 1.12 ± 0.25 Pg C yr-1 for the 1990s.
  > Means and standard deviations across the thirteen model estimates of annual emissions for the 1980s and 1990s, respectively, are 1.14 ± 0.23 and 1.12 ± 0.25 Pg C yr−1 (1 Pg = 1015 g carbon).
- **`C3`** [Abstract (p. 1) and Section 2 (p. 3)] (Tables: table_1): Four studies covering 2000-2009 yield mean net LULCC sources of 1.14 ± 0.39, 1.17 ± 0.32, and 1.10 ± 0.11 Pg C yr-1 for the 1980s, 1990s, and 2000-2009, respectively, and 1.14 ± 0.18 Pg C yr-1 for 1990-2009.
  > Four studies also considered the period 2000–2009, and the mean and standard deviations across these four for the three decades are 1.14 ± 0.39, 1.17 ± 0.32, and 1.10 ± 0.11 Pg C yr−1. For the period 1990–2009 the mean global emissions from LULCC are 1.14 ± 0.18 Pg C yr−1.
- **`C4`** [Abstract (p. 1), Table 1 (p. 4), Section 5.1 (p. 12), Table 2 (p. 14)] (Tables: table_1, table_2): None of the reviewed analyses included emissions from tropical peatland degradation/drainage & burning, despite Table 1 listing 'peat fires' for Achard et al. (2004). Combined SE Asia peatland emissions are reported as 289 ± 138 Tg C yr-1.
  > The combined emissions from both oxidation through drainage (165 ± 68 Tg C yr−1) and fire (124 ± 70 Tg C yr−1) in Southeast Asian peatlands are 289 ± 138 Tg C yr−1 (or 0.3 Pg C yr−1)
- **`C5`** [Abstract (p. 1), Section 6.1 (p. 13-14), Table 2 (p. 14)] (Tables: table_2): The overall uncertainty in global LULCC carbon emissions due to data uncertainty and incomplete process understanding is estimated to be on the order of ±0.5 Pg C yr-1, larger than the inter-model SD of ~0.2 Pg C yr-1.
  > If they are not LULCC activities, the over-all error for emissions of carbon from LULCC is estimated to be ±0.5 Pg C yr−1.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Reported 1990s inter-model SD (±0.25) disagrees with Table 1 (±0.21 sample / ±0.20 population) (`tkt_6e8e1d7dabad`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Both the Abstract and Section 2 report the 1990s inter-model net carbon emission flux across 13 model estimates as 1.12 ± 0.25 Pg C yr-1. Recomputing directly from the 13 non-missing 1990–1999 values tabulated in Table 1 (1.10, 1.06, 0.90, 1.50, 1.24, 1.14, 1.30, 1.31, 1.07, 0.75, 0.93, 1.33, 0.97) yields a matching mean of 1.1231 Pg C yr-1, but a sample SD of 0.2086 Pg C yr-1 (population SD 0.2004 Pg C yr-1). The reported ±0.25 Pg C yr-1 is 0.0414 Pg C yr-1 (~20%–25%) larger than Table 1 supports, unless an undisclosed alternative subset of 13 estimates was used for the text summary.

**Evidence Anchors:**
- **Location:** Abstract (p. 1) (`text`, file `parsed/paper.md`)
> Means and standard deviations across the thirteen model estimates of annual emissions for the 1980s and 1990s, respectively, are 1.14 ± 0.23 and 1.12 ± 0.25 Pg C yr−1 (1 Pg = 1015 g carbon).
- **Location:** Section 2 (p. 2-3) (`text`, file `parsed/paper.md`)
> The mean annual net flux of carbon from LULCC based on the thirteen estimates for the 1980s and 1990s is 1.14 ± 0.23 and 1.12 ± 0.25 Pg C yr−1, respectively (mean ± standard deviation across model means).
- **Location:** Table 1, Emissions 1990 to 1999 (p. 4) (`table`, file `parsed/tables/table_1.json`)
> 1.10

**Math / Logic Trace:**

Table 1 lists 15 rows, of which 2 (Reick process, Reick bookkeeping) have '–' for 1990–1999, leaving exactly n=13 values: [1.10, 1.06, 0.90, 1.50, 1.24, 1.14, 1.30, 1.31, 1.07, 0.75, 0.93, 1.33, 0.97]. Sum = 14.60, mean = 14.60/13 = 1.1231 (rounds to 1.12, matching text). Sample variance (ddof=1) = 0.043506, sample SD = 0.2086 (rounds to 0.21). Population variance (ddof=0) = 0.040160, population SD = 0.2004 (rounds to 0.20). Reported SD = 0.25 exceeds sample SD by 0.0414 (+19.9%) and population SD by 0.0496 (+24.8%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "import statistics; v=[1.10,1.06,0.90,1.50,1.24,1.14,1.30,1.31,1.07,0.75,0.93,1.33,0.97]; print(len(v), round(statistics.mean(v),4), round(statistics.stdev(v),4), round(statistics.pstdev(v),4))"
```
- **Observed Summary:** n=13, mean=1.1231, sample SD=0.2086, pop SD=0.2004 (vs reported 1.12 ± 0.25).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Both the Abstract and Section 2 report the 1990s inter-model net carbon emission flux across 13 model estimates as 1.12 ± 0.25 Pg C yr-1. Recomputing directly from the 13 non-missing 1990–1999 values tabulated in Table 1 (1.10, 1.06, 0.90, 1.50, 1.24, 1.14, 1.30, 1.31, 1.07, 0.75, 0.93, 1.33, 0.97) yields a matching mean of 1.1231 Pg C yr-1, but a sample SD of 0.2086 Pg C yr-1 (population SD 0.2004 Pg C yr-1). The reported ±0.25 Pg C yr-1 is 0.0414 Pg C yr-1 (~20%–25%) larger than Table 1 supports, unless an undisclosed alternative subset of 13 estimates was used for the text summary.
  - **Anchor (Abstract (p. 1), `text`, `parsed/paper.md`):**
    > Means and standard deviations across the thirteen model estimates of annual emissions for the 1980s and 1990s, respectively, are 1.14 ± 0.23 and 1.12 ± 0.25 Pg C yr−1 (1 Pg = 1015 g carbon).
  - **Anchor (Section 2 (p. 2-3), `text`, `parsed/paper.md`):**
    > The mean annual net flux of carbon from LULCC based on the thirteen estimates for the 1980s and 1990s is 1.14 ± 0.23 and 1.12 ± 0.25 Pg C yr−1, respectively (mean ± standard deviation across model means).
  - **Anchor (Table 1, Emissions 1990 to 1999 (p. 4), `table`, `parsed/tables/table_1.json`):**
    > 1.10
  - **Verification Command (`analysis`):** `python3 -c "import statistics; v=[1.10,1.06,0.90,1.50,1.24,1.14,1.30,1.31,1.07,0.75,0.93,1.33,0.97]; print(len(v), round(statistics.mean(v),4), round(statistics.stdev(v),4), round(statistics.pstdev(v),4))"` (exit `0` — n=13, mean=1.1231, sample SD=0.2086, pop SD=0.2004 (vs reported 1.12 ± 0.25).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table 1 (p. 4): the 13 non-missing 1990–1999 estimates sum to 14.60 with mean 1.1231 (matching 1.12), sample SD (ddof=1) 0.2086 (0.21), and population SD (ddof=0) 0.2004 (0.20). Neither footnotes nor body text disclose any alternative 13-study subset or weighting scheme that would produce the reported SD of 0.25 Pg C yr-1.
  - **Verification Command (`analysis`):** `python3 -c "import statistics; v=[1.10,1.06,0.90,1.50,1.24,1.14,1.30,1.31,1.07,0.75,0.93,1.33,0.97]; print(round(statistics.mean(v),4), round(statistics.stdev(v),4), round(statistics.pstdev(v),4))"` (exit `0` — 1.1231 0.2086 0.2004)

### [LOW] Abstract misstates 12.5% LULCC emission share period as '1990 to 2010' instead of '2000 to 2009' (`tkt_0877ad4378e4`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The opening sentence of the Abstract states that LULCC net carbon flux accounted for 12.5% of anthropogenic carbon emissions from 1990 to 2010. Section 1 explicitly decomposes the historical fraction as 33% over the last 150 years (Houghton, 1999), 20% in the 1980s and 1990s (Denman et al., 2007), and 12.5% over 2000 to 2009 (Friedlingstein et al., 2010). Applying the 2000–2009 share (12.5%) to the full 1990–2010 period understates the 1990s contribution that the paper itself reports as 20%.

**Evidence Anchors:**
- **Location:** Abstract (p. 1) (`text`, file `parsed/paper.md`)
> The net flux of carbon from land use and landcover change (LULCC) accounted for 12.5 % of anthropogenic carbon emissions from 1990 to 2010.
- **Location:** Section 1 (p. 1) (`text`, file `parsed/paper.md`)
> The contribution of LULCC to anthropogenic carbon emissions were about 33 % of total emissions over the last 150 yr (Houghton, 1999), 20 % of total emissions in the 1980s and 1990s (Denman et al., 2007), and 12.5 % of total emissions over 2000 to 2009 (Friedlingstein et al., 2010).

**Math / Logic Trace:**

If the 1990s share is ~20% (Denman et al., 2007) and the 2000–2009 share is 12.5% (Friedlingstein et al., 2010), the combined 1990–2010 share must lie strictly between 12.5% and 20% (roughly ~16% weighted by total emissions). Therefore the Abstract's '12.5 % ... from 1990 to 2010' directly contradicts Section 1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The opening sentence of the Abstract states that LULCC net carbon flux accounted for 12.5% of anthropogenic carbon emissions from 1990 to 2010. Section 1 explicitly decomposes the historical fraction as 33% over the last 150 years (Houghton, 1999), 20% in the 1980s and 1990s (Denman et al., 2007), and 12.5% over 2000 to 2009 (Friedlingstein et al., 2010). Applying the 2000–2009 share (12.5%) to the full 1990–2010 period understates the 1990s contribution that the paper itself reports as 20%.
  - **Anchor (Abstract (p. 1), `text`, `parsed/paper.md`):**
    > The net flux of carbon from land use and landcover change (LULCC) accounted for 12.5 % of anthropogenic carbon emissions from 1990 to 2010.
  - **Anchor (Section 1 (p. 1), `text`, `parsed/paper.md`):**
    > The contribution of LULCC to anthropogenic carbon emissions were about 33 % of total emissions over the last 150 yr (Houghton, 1999), 20 % of total emissions in the 1980s and 1990s (Denman et al., 2007), and 12.5 % of total emissions over 2000 to 2009 (Friedlingstein et al., 2010).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified verbatim in parsed/paper.md: the Abstract states '12.5 % of anthropogenic carbon emissions from 1990 to 2010', whereas Section 1 assigns 20% to the 1980s and 1990s (Denman et al., 2007) and 12.5% strictly to 2000 to 2009 (Friedlingstein et al., 2010). Minor localized date-range contradiction that does not alter the synthesis estimates.

### [LOW] Abstract and Table 2 state no reviewed analysis included peatland degradation/burning, conflicting with Table 1 entry for Achard et al. (2004) (`tkt_bea42de09d54`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract states that 'None included emissions from the degradation of tropical peatlands,' and Table 2 categorizes 'Peatland drainage & burning' (+0.3 ± 0.1 Pg C yr-1) under 'Processes included in none of the analyses.' However, Table 1 lists 'peat fires' among the LULCC types included in Achard et al. (2004). Although Achard et al. (2004) covers only the tropics and addresses peat fires rather than drainage oxidation (which may explain Section 3.2.4's narrower qualifier 'global model-based estimates'), the unqualified wording in the Abstract and Table 2 is internally inconsistent with Table 1.

**Evidence Anchors:**
- **Location:** Abstract (p. 1) (`text`, file `parsed/paper.md`)
> None included emissions from the degradation of tropical peatlands.
- **Location:** Table 1, row Achard et al. (2004) (p. 4) (`table`, file `parsed/tables/table_1.json`)
> peat fires
- **Location:** Table 2, Processes included in none of the analyses (p. 14) (`table`, file `parsed/tables/table_2.json`)
> Peatland drainage & burning +0.3 ± 0.1

**Math / Logic Trace:**

Abstract asserts universal exclusion ('None included ... degradation of tropical peatlands') and Table 2 asserts universal exclusion ('Peatland drainage & burning' under 'Processes included in none of the analyses'). Table 1 contradicts the universal claim for peat burning by listing 'peat fires' for Achard et al. (2004).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract states that 'None included emissions from the degradation of tropical peatlands,' and Table 2 categorizes 'Peatland drainage & burning' (+0.3 ± 0.1 Pg C yr-1) under 'Processes included in none of the analyses.' However, Table 1 lists 'peat fires' among the LULCC types included in Achard et al. (2004). Although Achard et al. (2004) covers only the tropics and addresses peat fires rather than drainage oxidation (which may explain Section 3.2.4's narrower qualifier 'global model-based estimates'), the unqualified wording in the Abstract and Table 2 is internally inconsistent with Table 1.
  - **Anchor (Abstract (p. 1), `text`, `parsed/paper.md`):**
    > None included emissions from the degradation of tropical peatlands.
  - **Anchor (Table 1, row Achard et al. (2004) (p. 4), `table`, `parsed/tables/table_1.json`):**
    > peat fires
  - **Anchor (Table 2, Processes included in none of the analyses (p. 14), `table`, `parsed/tables/table_2.json`):**
    > Peatland drainage & burning +0.3 ± 0.1
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified verbatim: Abstract states 'None included emissions from the degradation of tropical peatlands' and Table 2 places 'Peatland drainage & burning' under 'Processes included in none of the analyses', while Table 1 lists 'peat fires' for Achard et al. (2004). Although Section 3.2.4 adds the narrower qualifier 'global model-based estimates' and Achard et al. (2004) covers only tropical peat fires (not drainage oxidation), the unqualified statements in the Abstract and Table 2 conflict with Table 1.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
