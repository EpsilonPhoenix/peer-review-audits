# Audit Report: Global Carbon Budget 2024

## Executive Summary

- **Paper ID:** `10_5194_essd_17_965_2025_4ad95ddaa3`
- **Status:** `in_review`
- **Authors:** Pierre Friedlingstein, Michael O’Sullivan, Matthew W. Jones, Robbie M. Andrew, Judith Hauck, Peter Landschützer, Corinne Le Quéré, Hongmei Li, Ingrid T. Luijkx, Are Olsen, Glen P. Peters, Wouter Peters, Julia Pongratz, Clemens Schwingshackl, Stephen A. Sitch, Josep G. Canadell, Philippe Ciais, Robert B. Jackson, Simone R. Alin, Almut Arneth, Vivek K. Arora, Nicholas Robert Bates, Meike Becker, Nicolas Bellouin, Carla F. Berghoff, Henry C. Bittig, Laurent Bopp, Patricia Cadule, Katie Campbell, Matthew A. Chamberlain, Naveen Chandra, Frédéric Chevallier, Louise Parsons Chini, Thomas H. Colligan, Jeanne Decayeux, Laique Djeutchouang, Xinyu Dou, Maria Carolina Duran Rojas, Kazutaka Enyo, Wiley Evans, Amanda R. Fay, Richard A. Feely, Daniel J. Ford, Adrianna C. Foster, Thomas Gasser, Marion Gehlen, Thanos Gkritzalis, Giacomo Grassi, Luke Gregor, Nicolas Gruber, Özgür Gürses, Ian Andrew Harris, Matthew Hefner, Jens Heinke, George C. Hurtt, Yosuke Iida, Tatiana Ilyina, A. R. Jacobson, Atul Kumar Jain, Tereza Jarníková, Annika L. Jersild, Fei Jiang, Zhe Jin, Etsushi Kato, Ralph F. Keeling, Kees Klein Goldewijk, Jürgen Knauer, Jan Ivar Korsbakken, Xin Lan, Siv Kari Lauvset, Nathalie Lefèvre, Zhu Liu, Junjie Liu, Lei Ma, Shamil S. Maksyutov, Gregg H. Marland, Nicolas Mayot, Patrick Charles McGuire, Nicolas Metzl, Natalie Monacci, Eric J. Morgan, Shin‐Ichiro Nakaoka, Craig C. Neill, Yosuke Niwa, Tobias Nützel, Léa Olivier, Tsuneo Ono, Paul I. Palmer, Denis Pierrot, Zhangcai Qin, Laure Resplandy, Alizée Roobaert, Thais Michele Rosan, Christian Rödenbeck, Jörg Schwinger, T. Luke Smallman, Stephen M. Smith, Reinel Sospedra‐Alfonso, Tobias Steinhoff, Qing Sun, Adrienne J. Sutton, Roland Séférian, Shintaro Takao, Hiroaki Tatebe, Hanqin Tian, Bronte Tilbrook, Olivier Torres, Étienne Tourigny, Hiroyuki Tsujino, Francesco Nicola Tubiello, Guido R. van der Werf, Rik H. Wanninkhof, Xuhui Wang, Dongxu Yang, Xiaojuan Yang, Zhen Yu, Wenping Yuan, Xu Yue, Sönke Zaehle, Ning Zeng, Jiye Zeng
- **Year:** 2025
- **Venue:** Earth system science data
- **Discipline:** Physical Sciences
- **DOI:** `10.5194/essd-17-965-2025`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** No causal identification strategy; descriptive observational and model-ensemble synthesis / carbon-budget accounting. Components are estimated independently (fossil emissions from energy/cement statistics, land-use emissions from bookkeeping models, atmospheric growth from direct concentration measurements, ocean sink from ocean models and fCO2 products, land sink from dynamic global vegetation models, with atmospheric inversions, atmospheric oxygen and Earth system models as additional lines of evidence) and combined as BIM = EFOS + ELUC - (GATM + SOCEAN + SLAND). 2024 values are projections from partial-year data and regression/seasonal methods cross-checked against Carbon Monitor.
- **Generated At:** 2026-12-17 22:43:25 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 5 |
| Flags by Severity | medium: 5 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Sect. 3.9.1; Table 7 (2023 column)] (Tables: Table 7): For 2023, fossil CO2 emissions (EFOS, including cement carbonation) were 10.1 ± 0.5 GtC yr−1 and land-use change emissions (ELUC) were 1.0 ± 0.7 GtC yr−1, for total anthropogenic emissions of 11.1 ± 0.9 GtC yr−1; atmospheric growth (GATM) was 5.9 ± 0.2 GtC yr−1, the ocean sink (SOCEAN) 2.9 ± 0.4 GtC yr−1 and the land sink (SLAND) 2.3 ± 1.0 GtC yr−1, giving a near-zero budget imbalance (BIM) of −0.02 GtC yr−1.
  > (11.1 ± 0.9 GtC yr−1) leads to a BIM of −0.02 GtC, suggesting a near-perfect closure of the global carbon budget.
- **`C2`** [Sect. 3.9.1; Table 7 (2014-2023 column); Fig. 2] (Tables: Table 7): Averaged over 2014-2023, total anthropogenic emissions were 10.8 ± 0.9 GtC yr−1 (90% fossil, 10% land-use change), partitioned among atmospheric growth of 5.2 ± 0.02 GtC yr−1 (48%), ocean sink of 2.9 ± 0.4 GtC yr−1 (26%) and land sink of 3.2 ± 0.9 GtC yr−1 (30%), with a small negative budget imbalance of about −0.4 GtC yr−1 (~4%).
  > partitioned among the atmosphere (48 %), ocean (26 %),
- **`C3`** [Sect. 3.4; Sect. 3.1.1 and 3.2.1; Table 8] (Tables: Table 8, Table 7): Cumulative anthropogenic CO2 emissions for 1850-2023 totalled 710 ± 70 GtC, comprising fossil CO2 emissions of 490 ± 25 GtC and land-use change emissions of 225 ± 65 GtC, with fossil sources contributing 69% and land-use change 31% of the historical total; 70% (500 GtC) occurred since 1960 and 34% (240 GtC) since 2000.
  > 1850–2023 were 225 ± 65 GtC (Table 8; Figs. 3, 16).
- **`C4`** [Sect. 3.1.4, 3.2.4, 3.4 and 3.5.4; Table 7 (2024 projection column); Executive summary] (Tables: Table 7): Preliminary projections for 2024 put fossil CO2 emissions (EFOS, including cement carbonation) at 10.2 GtC yr−1, up 0.8% (−0.2% to +1.7%) on 2023, land-use change emissions at about 1.2 ± 0.7 GtC yr−1, and total anthropogenic emissions at about 11.4 GtC yr−1 (41.6 GtCO2 yr−1), with atmospheric CO2 growth of about 6.1 GtC (2.87 ppm) taking mean concentration to 422.45 ppm.
  > in 2024 (−0.2 % to +1.7 %) to 10.2 GtC (37.4 GtCO2), a historical record high.
- **`C5`** [Sect. 4 (Tracking progress towards mitigation targets); Executive summary]: Averaging updated IPCC AR6 and Forster et al. (2024) estimates, the remaining carbon budget from January 2025 for a 50% likelihood of limiting warming to 1.5, 1.7 and 2 °C is 65 GtC (235 GtCO2), 160 GtC (585 GtCO2) and 305 GtC (1110 GtCO2), respectively, corresponding to about 6, 14 and 27 years at 2024 emission levels.
  > 305 GtC (1110 GtCO2), respectively, from the beginning of 2025,

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_4ca91bb86586` | `table_math` | `MEDIUM` | table:table_13 | expected 100% | 2.30% | Percentage column 'Rest of the world' in table_13 sums to 2.30% instead of 100% (tolerance ±0.10%). (`Column 'Rest of the world' percentages (2 rows)`) |
| `flg_5aed7ca3e1ba` | `table_math` | `MEDIUM` | table:table_13 | expected 100% | 9.40% | Percentage column 'China' in table_13 sums to 9.40% instead of 100% (tolerance ±0.10%). (`Column 'China' percentages (2 rows)`) |
| `flg_8fa38902fd87` | `table_math` | `MEDIUM` | table:table_13 | expected 100% | 3.00% | Percentage column 'World' in table_13 sums to 3.00% instead of 100% (tolerance ±0.10%). (`Column 'World' percentages (2 rows)`) |
| `flg_d3b5d9fe9a78` | `table_math` | `MEDIUM` | table:table_13 | expected 100% | 10.00% | Percentage column 'India' in table_13 sums to 10.00% instead of 100% (tolerance ±0.10%). (`Column 'India' percentages (2 rows)`) |
| `flg_dc66a85eccec` | `table_math` | `MEDIUM` | table:table_13 | expected 100% | 6.70% | Percentage column 'Non-OECD' in table_13 sums to 6.70% instead of 100% (tolerance ±0.10%). (`Column 'Non-OECD' percentages (2 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [LOW] Carbon Monitor range for China in the 2024 projection is reversed and excludes its own estimate (`tkt_564ba1d5e173`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 3.1.4 the paper says Carbon Monitor projects a 0.8% decrease in China's fossil CO2 emissions in 2024, but the range printed next to that estimate is -1.3% to -1.4%. That range is written backwards and, even if the two numbers were swapped, the interval from -1.4% to -1.3% would still not reach the -0.8% estimate. One of the printed bounds must be a typo, and the intended range cannot be worked out from the paper itself. This only affects a side comparison: the Global Carbon Budget's own China projection (a 0.1% increase) and the global 2024 projection are not changed by it.

**Evidence Anchors:**
- **Location:** Section 3.1.4, Year 2024 projection, China paragraph (`text`, file `parsed/paper.md`)
> the Carbon Monitor estimate projects a 2024 decrease of
- **Location:** Section 3.1.4, Year 2024 projection, China paragraph (`text`, file `parsed/paper.md`)
> 0.8 % (range −1.3 % to −1.4 %)
- **Location:** Section 3.1.4, Year 2024 projection, China paragraph (`text`, file `parsed/paper.md`)
> increase slightly by 0.1 % (range −1.7 % to 1.9 %)

**Math / Logic Trace:**

A decrease of 0.8% is an estimate of -0.8%. The stated lower bound is -1.3% and the stated upper bound is -1.4%, so the lower bound is greater than the upper bound (-1.3 > -1.4) and the interval is reversed with width -0.1 percentage points. The estimate -0.8% is also outside the interval as written, and it would still be outside if the bounds were simply swapped to [-1.4%, -1.3%], because -0.8 > -1.3. Therefore at least one printed bound is wrong, not just the order of the two bounds.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.1.4 the paper says Carbon Monitor projects a 0.8% decrease in China's fossil CO2 emissions in 2024, but the range printed next to that estimate is -1.3% to -1.4%. That range is written backwards and, even if the two numbers were swapped, the interval from -1.4% to -1.3% would still not reach the -0.8% estimate. One of the printed bounds must be a typo, and the intended range cannot be worked out from the paper itself. This only affects a side comparison: the Global Carbon Budget's own China projection (a 0.1% increase) and the global 2024 projection are not changed by it.
  - **Anchor (Section 3.1.4, Year 2024 projection, China paragraph, `text`, `parsed/paper.md`):**
    > the Carbon Monitor estimate projects a 2024 decrease of
  - **Anchor (Section 3.1.4, Year 2024 projection, China paragraph, `text`, `parsed/paper.md`):**
    > 0.8 % (range −1.3 % to −1.4 %)
  - **Anchor (Section 3.1.4, Year 2024 projection, China paragraph, `text`, `parsed/paper.md`):**
    > increase slightly by 0.1 % (range −1.7 % to 1.9 %)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I confirmed this independently from the printed text. A decrease of 0.8% means an estimate of -0.8%, but the range printed next to it runs from -1.3% to -1.4%. The first number is larger than the second, so the range is written backwards, and -0.8% lies outside it. Simply swapping the two bounds to -1.4% to -1.3% does not help, because -0.8% is still above -1.3%. At least one printed bound must therefore be a typo, and the intended range cannot be recovered from the paper. I checked the nearby footnote about the leap-year adjustment, the methods sections, the discussion and the rest of Section 3.1.4: none of them explains or corrects this range, and a leap-year adjustment cannot reorder the bounds or move -0.8% into that interval. This affects only a side comparison with Carbon Monitor for China; the paper's own China projection of a 0.1% increase with a range of -1.7% to 1.9% is correctly ordered and contains its estimate, and the global 2024 projection is unaffected.
  - **Anchor (Section 3.1.4, Year 2024 projection, China paragraph, `text`, `parsed/paper.md`):**
    > the Carbon Monitor estimate projects a 2024 decrease of
  - **Anchor (Section 3.1.4, Year 2024 projection, China paragraph, `text`, `parsed/paper.md`):**
    > 0.8 % (range −1.3 % to −1.4 %)
  - **Anchor (Section 3.1.4, Year 2024 projection, China paragraph, `text`, `parsed/paper.md`):**
    > increase slightly by 0.1 % (range −1.7 % to 1.9 %)
  - **Verification Command (`analysis`):** `python3 -c "est=-0.8; lo=-1.3; hi=-1.4; print('estimate',est); print('stated range',lo,'to',hi); print('lower<=upper',lo<=hi); print('estimate inside stated range',lo<=est<=hi); print('estimate inside swapped range',min(lo,hi)<=est<=max(lo,hi)); print('width',hi-lo)"` (exit `0` — Standalone python with the hardcoded values -0.8, -1.3 and -1.4 prints lower<=upper False, estimate inside stated range False, estimate inside swapped range False, and width -0.09999999999999987, confirming the range is reversed and excludes its own estimate even if swapped.)

### [LOW] Cumulative partitioning percentages in Section 3.9.1 do not match the printed cumulative amounts (`tkt_ef7fbf6a970c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.9.1 states the percentage shares that go with its own cumulative amounts, but two of those shares are wrong. For 1850-2023 the amounts are atmosphere 285 GtC, ocean 185 GtC and land 220 GtC out of 710 GtC total emissions, i.e. 40%, 26% and 31%; the text nevertheless calls the land share 32%, while Section 3.7.1 correctly calls the same 220 GtC '31 % of total anthropogenic emissions'. Allowing for the stated rounding of Table 8 values to the nearest 5 GtC, the land share can be at most 31.45%, so it cannot round to 32%. For 1960-2023 the amounts 220, 130 and 150 GtC out of 500 GtC are 44%, 26% and 30%, but the text calls them 45%, 25% and 30%; the 45% and 25% pair is jointly impossible under nearest-5 rounding (see the trace). The underlying GtC amounts and budget imbalances are unaffected, so this is a localized reporting error in the descriptive percentages, not an error in the budget totals.

**Evidence Anchors:**
- **Location:** Section 3.9.1, cumulative 1850-2023 partitioning in the text; Table 8 gives the same 220 GtC land sink and 710 GtC total (`text`, file `parsed/paper.md`)
> (220 ± 60 GtC; 32 %)
- **Location:** Section 3.7.1, cumulative land sink since 1850 (`text`, file `parsed/paper.md`)
> 220 ± 60 GtC, 31 % of total anthropogenic emissions
- **Location:** Section 3.9.1, cumulative 1960-2023 total emissions (`text`, file `parsed/paper.md`)
> amounted to 500 ± 50 GtC
- **Location:** Section 3.9.1, cumulative 1960-2023 partitioning (`text`, file `parsed/paper.md`)
> The total emissions were partitioned among the atmosphere (220 ± 5 GtC; 45 %), ocean (130 ± 26 GtC; 25 %),
- **Location:** Table 8 caption, rounding statement (`text`, file `parsed/paper.md`)
> the nearest 5 GtC, and therefore columns do not necessarily add to zero.

**Math / Logic Trace:**

1850-2023: 285/710=40.14%, 185/710=26.06%, 220/710=30.99%. With Table 8 amounts rounded to the nearest 5 GtC, the land amount lies in [217.5,222.5) and the total in [707.5,712.5), so the land share is at most 100*222.5/707.5=31.45%, below the 31.5% threshold needed to round to 32%. Section 3.7.1's 31% is the consistent value. 1960-2023: 220/500=44.0%, 130/500=26.0%, 150/500=30.0%. For the atmosphere share to round to 45% it must be >=44.5%, so with the atmosphere amount at most 222.5 GtC the total must be <=222.5/0.445=500.0 GtC. For the ocean share to round to 25% it must be <25.5%, so with the ocean amount at least 127.5 GtC the total must be >127.5/0.255=500.0 GtC. The two requirements contradict each other (at a 500 GtC total the shares are exactly 44.5% and 25.5%, rounding to 45% and 26%). A grid search over the nearest-5 ranges finds no combination giving both 45% and 25%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.9.1 states the percentage shares that go with its own cumulative amounts, but two of those shares are wrong. For 1850-2023 the amounts are atmosphere 285 GtC, ocean 185 GtC and land 220 GtC out of 710 GtC total emissions, i.e. 40%, 26% and 31%; the text nevertheless calls the land share 32%, while Section 3.7.1 correctly calls the same 220 GtC '31 % of total anthropogenic emissions'. Allowing for the stated rounding of Table 8 values to the nearest 5 GtC, the land share can be at most 31.45%, so it cannot round to 32%. For 1960-2023 the amounts 220, 130 and 150 GtC out of 500 GtC are 44%, 26% and 30%, but the text calls them 45%, 25% and 30%; the 45% and 25% pair is jointly impossible under nearest-5 rounding (see the trace). The underlying GtC amounts and budget imbalances are unaffected, so this is a localized reporting error in the descriptive percentages, not an error in the budget totals.
  - **Anchor (Section 3.9.1, cumulative 1850-2023 partitioning in the text; Table 8 gives the same 220 GtC land sink and 710 GtC total, `text`, `parsed/paper.md`):**
    > (220 ± 60 GtC; 32 %)
  - **Anchor (Section 3.7.1, cumulative land sink since 1850, `text`, `parsed/paper.md`):**
    > 220 ± 60 GtC, 31 % of total anthropogenic emissions
  - **Anchor (Section 3.9.1, cumulative 1960-2023 total emissions, `text`, `parsed/paper.md`):**
    > amounted to 500 ± 50 GtC
  - **Anchor (Section 3.9.1, cumulative 1960-2023 partitioning, `text`, `parsed/paper.md`):**
    > The total emissions were partitioned among the atmosphere (220 ± 5 GtC; 45 %), ocean (130 ± 26 GtC; 25 %),
  - **Anchor (Table 8 caption, rounding statement, `text`, `parsed/paper.md`):**
    > the nearest 5 GtC, and therefore columns do not necessarily add to zero.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently against Section 3.9.1, Section 3.7.1 and Table 8, with no valid defence in the Table 8 caption, Discussion or footnotes. For 1850-2023, 220/710 = 30.99% (285/710 = 40.14% and 185/710 = 26.06%), so the land share is 31%, as Section 3.7.1 correctly states for the same amount; the printed 32% cannot result from nearest-5 rounding, because the land amount is at most 222.5 GtC and the total at least 707.5 GtC, giving a maximum share of 31.45%, below the 31.5% needed to round to 32%. For 1960-2023, 220/500 = 44.0%, 130/500 = 26.0% and 150/500 = 30.0%, not 45%, 25% and 30%; the 45%/25% pair is jointly impossible under nearest-5 rounding (atmosphere 45% requires total <= 500.0 GtC while ocean 25% requires total > 500.0 GtC, and a grid search/recomputation finds no combination). Recomputed with hardcoded printed amounts. This is a minor localized reporting error in descriptive percentages; the GtC amounts and budget imbalances are unaffected.
  - **Anchor (Section 3.9.1, cumulative 1850-2023 partitioning in the text; Table 8 gives the same 220 GtC land sink and 710 GtC total, `text`, `parsed/paper.md`):**
    > (220 ± 60 GtC; 32 %)
  - **Anchor (Section 3.7.1, cumulative land sink since 1850, `text`, `parsed/paper.md`):**
    > 220 ± 60 GtC, 31 % of total anthropogenic emissions
  - **Anchor (Section 3.9.1, cumulative 1960-2023 total emissions, `text`, `parsed/paper.md`):**
    > amounted to 500 ± 50 GtC
  - **Anchor (Section 3.9.1, cumulative 1960-2023 partitioning, `text`, `parsed/paper.md`):**
    > The total emissions were partitioned among the atmosphere (220 ± 5 GtC; 45 %), ocean (130 ± 26 GtC; 25 %),
  - **Anchor (Table 8 caption, rounding statement, `text`, `parsed/paper.md`):**
    > the nearest 5 GtC, and therefore columns do not necessarily add to zero.
  - **Anchor (Section 3.9.1, cumulative 1850-2023 total emissions and partitioning, `text`, `parsed/paper.md`):**
    > 710 ± 70 GtC and were partitioned among the atmosphere

### [LOW] Combined 2023 sink uncertainty in Section 3.9.1 is understated (`tkt_614ae114ff9d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.9.1 adds the 2023 sources and sinks as '11.1 ± 0.9 GtC yr-1' on both sides and calls the resulting budget imbalance of -0.02 GtC yr-1 a near-perfect closure. The sources side is correct: fossil emissions (10.1 ± 0.5) and land-use emissions (1.0 ± 0.7) combine in quadrature to sqrt(0.5^2+0.7^2)=0.86, i.e. ±0.9. The sinks side is not: atmospheric growth (±0.2), the ocean sink (±0.4) and the land sink (±1.0) combine to sqrt(0.2^2+0.4^2+1.0^2)=1.10, i.e. ±1.1, not ±0.9 - the ±0.9 appears to have been copied from the sources side. Even if every component uncertainty had been rounded down by 0.05, the combined uncertainty would still be 1.02, rounding to 1.0. The central budget imbalance (-0.02 GtC yr-1) is unchanged and remains near zero, so the closure conclusion survives; only the quoted precision of the combined sinks is overstated.

**Evidence Anchors:**
- **Location:** Section 3.9.1, 2023 budget closure statement (`text`, file `parsed/paper.md`)
> (11.1 ± 0.9 GtC yr−1) leads to a BIM of −0.02 GtC, suggesting a near-perfect closure of the global carbon budget.
- **Location:** Abstract, 2023 atmospheric growth and its uncertainty (`text`, file `parsed/paper.md`)
> GATM was 5.9 ± 0.2 GtC yr−1
- **Location:** Abstract, 2023 ocean and land sinks and their uncertainties (`text`, file `parsed/paper.md`)
> SOCEAN was 2.9 ± 0.4 GtC yr−1, and SLAND was 2.3 ± 1.0 GtC yr−1, with a near-zero BIM
- **Location:** Figure 9 caption, uncertainty propagation method (`text`, file `parsed/paper.md`)
> Uncertainties are similarly propagated in quadrature.

**Math / Logic Trace:**

Sources: sqrt(0.5^2 + 0.7^2) = sqrt(0.74) = 0.8602 -> 0.9 (matches the printed sources uncertainty). Sinks, from the paper's own component uncertainties (GATM 0.2, SOCEAN 0.4, SLAND 1.0 GtC yr-1) combined in quadrature as the paper does elsewhere: sqrt(0.2^2 + 0.4^2 + 1.0^2) = sqrt(1.20) = 1.0954 -> 1.1, not the printed 0.9. Lower bound allowing each component uncertainty to be rounded down by 0.05: sqrt(0.15^2+0.35^2+0.95^2)=1.0235 -> 1.0, still not 0.9. Central values are unaffected: 5.9+2.9+2.3=11.1 GtC yr-1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.9.1 adds the 2023 sources and sinks as '11.1 ± 0.9 GtC yr-1' on both sides and calls the resulting budget imbalance of -0.02 GtC yr-1 a near-perfect closure. The sources side is correct: fossil emissions (10.1 ± 0.5) and land-use emissions (1.0 ± 0.7) combine in quadrature to sqrt(0.5^2+0.7^2)=0.86, i.e. ±0.9. The sinks side is not: atmospheric growth (±0.2), the ocean sink (±0.4) and the land sink (±1.0) combine to sqrt(0.2^2+0.4^2+1.0^2)=1.10, i.e. ±1.1, not ±0.9 - the ±0.9 appears to have been copied from the sources side. Even if every component uncertainty had been rounded down by 0.05, the combined uncertainty would still be 1.02, rounding to 1.0. The central budget imbalance (-0.02 GtC yr-1) is unchanged and remains near zero, so the closure conclusion survives; only the quoted precision of the combined sinks is overstated.
  - **Anchor (Section 3.9.1, 2023 budget closure statement, `text`, `parsed/paper.md`):**
    > (11.1 ± 0.9 GtC yr−1) leads to a BIM of −0.02 GtC, suggesting a near-perfect closure of the global carbon budget.
  - **Anchor (Abstract, 2023 atmospheric growth and its uncertainty, `text`, `parsed/paper.md`):**
    > GATM was 5.9 ± 0.2 GtC yr−1
  - **Anchor (Abstract, 2023 ocean and land sinks and their uncertainties, `text`, `parsed/paper.md`):**
    > SOCEAN was 2.9 ± 0.4 GtC yr−1, and SLAND was 2.3 ± 1.0 GtC yr−1, with a near-zero BIM
  - **Anchor (Figure 9 caption, uncertainty propagation method, `text`, `parsed/paper.md`):**
    > Uncertainties are similarly propagated in quadrature.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently from the Abstract/Table 7 component uncertainties and the paper's own quadrature propagation. Sources: sqrt(0.5^2+0.7^2)=0.86, i.e. 0.9, matching the printed sources uncertainty. Sinks: sqrt(0.2^2+0.4^2+1.0^2)=1.095, i.e. 1.1, not the printed 0.9 in Section 3.9.1; even allowing each sink component uncertainty to be rounded down by 0.05 gives sqrt(0.15^2+0.35^2+0.95^2)=1.02, i.e. 1.0, still not 0.9. The Figure 14 caption states total-sink uncertainties are summed in quadrature, and the Figure 9 caption likewise propagates uncertainties in quadrature; no footnote, appendix, table note or Discussion passage defends a different combined sink uncertainty. Recomputed with hardcoded printed numbers. The central BIM of -0.02 GtC yr-1 and the near-closure conclusion are unchanged, so this is a minor overstatement of the quoted precision of the combined sinks only.
  - **Anchor (Section 3.9.1, 2023 budget closure statement, `text`, `parsed/paper.md`):**
    > (11.1 ± 0.9 GtC yr−1) leads to a BIM of −0.02 GtC, suggesting a near-perfect closure of the global carbon budget.
  - **Anchor (Abstract, 2023 atmospheric growth and its uncertainty, `text`, `parsed/paper.md`):**
    > GATM was 5.9 ± 0.2 GtC yr−1
  - **Anchor (Abstract, 2023 ocean and land sinks and their uncertainties, `text`, `parsed/paper.md`):**
    > SOCEAN was 2.9 ± 0.4 GtC yr−1, and SLAND was 2.3 ± 1.0 GtC yr−1, with a near-zero BIM
  - **Anchor (Figure 9 caption, uncertainty propagation method, `text`, `parsed/paper.md`):**
    > Uncertainties are similarly propagated in quadrature.
  - **Anchor (Figure 14 caption, total sink uncertainty propagation, `text`, `parsed/paper.md`):**
    > For the total uncertainty in the process-based estimate of the total sink, uncertainties are summed in quadrature.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
