# Audit Report: Current and future CO 2 emissions from drained peatlands in Southeast Asia

## Executive Summary

- **Paper ID:** `10_5194_bg_7_1505_2010_d7641aa223`
- **Status:** `completed`
- **Authors:** Aljosja Hooijer, Susan E. Page, Josep G. Canadell, Marcel J. Silvius, Jaap Kwadijk, Henk Wösten, Jyrki Jauhiainen
- **Year:** 2010
- **Venue:** Biogeosciences
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/bg-7-1505-2010`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Regional carbon budget accounting and spatial projection combining peatland extent/thickness maps, GLC 2000 land-cover classification, empirical groundwater-depth-to-CO2 regression (R2=0.71, n=8), and historical 1985-2000 deforestation rates extrapolated forward
- **Generated At:** 2026-12-28 22:13:37 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (p. 1), Section 1 (p. 1-2), Table 2 (p. 5)] (Tables: table_2): Southeast Asian lowland peatlands cover 27.1 Mha (Table 2 totals 271,991 km2 = 27.2 Mha) and store at least 42,000 Mt of soil carbon assuming 60 kg m-3.
  > Lowland peatlands in Southeast Asia cover 27.1 Million hectares (Mha) (Wetlands International, 2003, 2004; FAO, 2004) of which over 22.5 Mha are in Indonesia
- **`C2`** [Section 2.1.5 (p. 6), Table 1 (p. 4)] (Tables: table_1): Unit CO2 emissions from drained peatlands equal 91 t ha-1 y-1 per metre of groundwater depth (R2=0.71, n=8), yielding Table 1 unit rates of 73/86/100 (large croplands), 27/48/73 (mixed cropland/shrubland), and 6/15/27 (shrubland) t CO2 ha-1 y-1.
  > CO2 emission = 91 · Groundwater depth [R2=0.71, n = 8]
- **`C3`** [Section 3.1 (p. 7)] (Tables: table_1, table_2): By 2006, 12.9 Mha (47%) of Southeast Asian peatlands were deforested: 2.3 Mha (17%) large-scale cropland, 8.5 Mha (67%) mixed cropland/shrubland, and 2.2 Mha (16%) recently cleared/burnt, yielding 11.1 Mha (9.5-12.7 Mha) drained peatland.
  > Applying the drainage percentages for land cover areas as provided in Table 1, this results in an estimated total drained peatland area for 2006 of 11.1 Mha (9.5 Mha– 12.7 Mha).
- **`C4`** [Abstract (p. 1) and Section 3.1 (p. 7-8)] (Tables: table_1, table_2): Estimated 2006 CO2 emissions from drained peatland decomposition are 632 Mt y-1 (range 355 to 855 Mt y-1), equivalent to 1.3% to 3.1% of 28,000 Mt y-1 global fossil fuel CO2 emissions, with 82% from Indonesia.
  > The resulting total estimated CO2 emission from peat decomposition in drained peatland in 2006 is estimated to be 632 Mt y−1 (with a possible range of 355 Mt y−1 and 855 Mt y−1; Fig. 5).
- **`C5`** [Section 3.1 (p. 7-8)]: Projected decomposition CO2 emissions peak at 745 Mt y-1 in 2015 and decline to 514 Mt y-1 by 2030 and 236 Mt y-1 by 2070 as peat deposits are depleted; combined with fires, total emissions range from 637 to 2,255 Mt y-1.
  > If the various numbers for CO2 emissions for peat decomposition and peatland fires are added up, the minimum total emission would be 637 Mt y−1 CO2 (355+469–187; over 2000–2006, excluding the 1997–98 El Ni ̃no) and the maximum 2255 Mt y−1 CO2 (855+1400; over 1997–2006).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Reported 2006 drained peatland area (9.5–12.7 Mha) and min CO2 emission (355 Mt y-1) disagree with Section 3.1 areas and Table 1 parameters (`tkt_3579508003dc`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Section 3.1 reports 2006 deforested peatland areas of 2.3 Mha (17% large-scale cropland), 8.5 Mha (67% mixed cropland/shrubland), and 2.2 Mha (16% recently cleared/burnt), and states that applying Table 1's drainage percentages yields 11.1 Mha (9.5–12.7 Mha) drained peatland and 632 Mt y-1 (355–855 Mt y-1) CO2 emissions. Recomputing directly from Table 1 produces smaller drained areas in all three scenarios (9.22 / 10.88 / 12.45 Mha using reported Mha, or 9.19 / 10.83 / 12.38 Mha using 12.9 Mha × reported shares)—~0.22–0.32 Mha below the text. For CO2 emissions, the likely (636–640 vs 632 Mt y-1) and max (905–909 vs 855 Mt y-1) shortfalls could reflect dynamic peat depletion prior to 2006, but the reported minimum (355 Mt y-1) is 52–57 Mt y-1 (13%–14%) below Table 1 + Section 3.1 (407–412 Mt y-1) despite the minimum scenario having less depletion and a larger reported drained area.

**Evidence Anchors:**
- **Location:** Section 3.1 (p. 7) (`text`, file `parsed/paper.md`)
> 2.3 Mha (17% of deforested peatlands) of this land had been
- **Location:** Section 3.1 (p. 7) (`text`, file `parsed/paper.md`)
> Applying the drainage percentages for land cover areas as provided in Table 1, this results in an estimated total drained peatland area for 2006 of 11.1 Mha (9.5 Mha– 12.7 Mha).
- **Location:** Section 3.1 (p. 7) (`text`, file `parsed/paper.md`)
> The resulting total estimated CO2 emission from peat decomposition in drained peatland in 2006 is estimated to be 632 Mt y−1 (with a possible range of 355 Mt y−1 and 855 Mt y−1; Fig. 5).

**Math / Logic Trace:**

Using reported areas [2.3, 8.5, 2.2] Mha and Table 1 drained fractions (min [1.00, 0.75, 0.25], likely [1.00, 0.88, 0.50], max [1.00, 1.00, 0.75]) and depths (min [0.80, 0.40, 0.25], likely [0.95, 0.60, 0.33], max [1.10, 0.80, 0.40]) with slope 91 t CO2 ha-1 y-1 m-1: Drained areas = [9.22, 10.88, 12.45] Mha vs reported [9.5, 11.1, 12.7] Mha. CO2 emissions = [412.0, 640.3, 909.1] Mt y-1 vs reported [355, 632, 855] Mt y-1. Using 12.9 Mha * [0.17, 0.67, 0.16] = [2.193, 8.643, 2.064] Mha gives drained [9.19, 10.83, 12.38] Mha and CO2 [407.3, 635.9, 905.1] Mt y-1. The 52–57 Mt y-1 discrepancy in the minimum emission bound is not explained by rounding.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "a=[2.3,8.5,2.2]; print(round(2.3+8.5*0.75+2.2*0.25,2), round(2.3*0.8*91+8.5*0.75*0.4*91+2.2*0.25*0.25*91,1))"
```
- **Observed Summary:** 9.22 412.0 (vs reported 9.5 Mha and 355 Mt y-1)

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 reports 2006 deforested peatland areas of 2.3 Mha (17% large-scale cropland), 8.5 Mha (67% mixed cropland/shrubland), and 2.2 Mha (16% recently cleared/burnt), and states that applying Table 1's drainage percentages yields 11.1 Mha (9.5–12.7 Mha) drained peatland and 632 Mt y-1 (355–855 Mt y-1) CO2 emissions. Recomputing directly from Table 1 produces smaller drained areas in all three scenarios (9.22 / 10.88 / 12.45 Mha using reported Mha, or 9.19 / 10.83 / 12.38 Mha using 12.9 Mha × reported shares)—~0.22–0.32 Mha below the text. For CO2 emissions, the likely (636–640 vs 632 Mt y-1) and max (905–909 vs 855 Mt y-1) shortfalls could reflect dynamic peat depletion prior to 2006, but the reported minimum (355 Mt y-1) is 52–57 Mt y-1 (13%–14%) below Table 1 + Section 3.1 (407–412 Mt y-1) despite the minimum scenario having less depletion and a larger reported drained area.
  - **Anchor (Section 3.1 (p. 7), `text`, `parsed/paper.md`):**
    > 2.3 Mha (17% of deforested peatlands) of this land had been
  - **Anchor (Section 3.1 (p. 7), `text`, `parsed/paper.md`):**
    > Applying the drainage percentages for land cover areas as provided in Table 1, this results in an estimated total drained peatland area for 2006 of 11.1 Mha (9.5 Mha– 12.7 Mha).
  - **Anchor (Section 3.1 (p. 7), `text`, `parsed/paper.md`):**
    > The resulting total estimated CO2 emission from peat decomposition in drained peatland in 2006 is estimated to be 632 Mt y−1 (with a possible range of 355 Mt y−1 and 855 Mt y−1; Fig. 5).
  - **Verification Command (`analysis`):** `python3 -c "a=[2.3,8.5,2.2]; print(round(2.3+8.5*0.75+2.2*0.25,2), round(2.3*0.8*91+8.5*0.75*0.4*91+2.2*0.25*0.25*91,1))"` (exit `0` — 9.22 412.0 (vs reported 9.5 Mha and 355 Mt y-1))
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified from Table 1 (p. 4) and Section 3.1 (p. 7). Applying Table 1 drained-area fractions and groundwater depths (with slope 91 t CO2 ha-1 y-1 m-1) to either the reported 2006 areas [2.3, 8.5, 2.2] Mha or 12.9 Mha * [0.17, 0.67, 0.16] yields drained areas of 9.19–9.22 / 10.83–10.88 / 12.38–12.45 Mha (all 0.22–0.32 Mha below the reported 9.5 / 11.1 / 12.7 Mha) and a minimum CO2 flux of 407.3–412.0 Mt y-1 (52–57 Mt y-1 above the reported 355 Mt y-1). The likely (636–640 vs 632) and max (905–909 vs 855) gaps could reflect pre-2006 peat depletion, so impact is appropriately minor rather than major, but the min gap and drained-area gap are unexplained in the text.
  - **Verification Command (`analysis`):** `python3 -c "print(round(2.3+8.5*0.75+2.2*0.25,2), round(2.3*0.8*91+8.5*0.75*0.4*91+2.2*0.25*0.25*91,1))"` (exit `0` — 9.22 412.0)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
