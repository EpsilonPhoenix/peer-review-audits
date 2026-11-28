# Audit Report: A Large and Persistent Carbon Sink in the World’s Forests

## Executive Summary

- **Paper ID:** `10_1126_science_1201609_79c4d37585`
- **Status:** `completed`
- **Authors:** Yude Pan, Richard A. Birdsey, Jingyun Fang, R. A. Houghton, Pekka E. Kauppi, Werner A. Kurz, Oliver L. Phillips, А. Shvidenko, Simon L. Lewis, Josep G. Canadell, Philippe Ciais, Robert B. Jackson, Stephen W. Pacala, Anthony David McGuire, Shilong L. Piao, Aapo Rautiainen, Stephen A. Sitch, Daniel Hayes
- **Year:** 2011
- **Venue:** Science
- **DOI:** `10.1126/science.1201609`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Bottom-up global carbon stock and flux accounting combining national forest inventories, long-term permanent ecosystem monitoring networks (for tropical intact forests in Africa and South America, with SE Asia assumed to change at their mean rate), and statistical/process models across five carbon pools (live biomass, deadwood, litter, soil to 1 m depth, and harvested wood products) for 1990-1999 and 2000-2007, reconciled against top-down global carbon budget constraints (fossil fuel/cement emissions, atmospheric CO2 growth, and ocean sink).
- **Generated At:** 2026-11-28 23:11:41 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-hydrogen-medium`
- **`reviewer`:** `gemini-4-neon-high`
- **`meta_reviewer`:** `gemini-4-neon-high`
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

- **`C1`** [Main Text (sec:main_text), Page 1-2; Table 1] (Tables: table_1, table_2): Global established forests acted as a persistent carbon sink of 2.4 ± 0.4 Pg C yr–1 during 1990-2007 (2.50 ± 0.36 Pg C yr–1 in 1990-1999 and 2.30 ± 0.49 Pg C yr–1 in 2000-2007), and together with tropical regrowth forests yielded a global gross forest sink of 4.05 ± 0.67 Pg C yr–1.
  > Using forest inventory data and long-term ecosystem C studies, we estimated a total forest sink of 2.4 ± 0.4 Pg C yr–1 globally for 1990-2007.
- **`C2`** [Main Text (sec:0_7_pg_c_yr_1_from_tropical_land_use_change_cons), Page 1, 3; Table 1] (Tables: table_1, table_2): Net tropical land-use change emissions of 1.3 ± 0.7 Pg C yr–1 (1990-2007) reflect a gross tropical deforestation emission of 2.9 ± 0.5 Pg C yr–1 partially offset by a tropical regrowth sink of 1.6 ± 0.5 Pg C yr–1, resulting in a global net forest sink of 1.1 ± 0.8 Pg C yr–1.
  > a gross tropical deforestation emission of 2.9 ± 0.5 Pg C yr–1 partially compensated by a C sink in tropical forest regrowth of 1.6 ± 0.5 Pg C yr–1. Together, the fluxes comprise a net global forest sink of 1.1 ± 0.8 Pg C yr–1, with tropical estimates having the largest uncertainties.
- **`C3`** [Main Text (sec:0_7_pg_c_yr_1_from_tropical_land_use_change_cons), Page 1-2]: Total global forest carbon stock is estimated at 861 ± 66 Pg C, with 44% in soil (to 1 m), 42% in live biomass, 8% in deadwood, and 5% in litter; geographically, 55% is in tropical, 32% in boreal, and 13% in temperate forests.
  > The current C stock in the world’s forests is estimated to be 861 ± 66 PgC, with 383 ± 30 PgC (44%) in soil (to 1m depth), 363 ± 28 PgC (42%) in live biomass (above- and below-ground), 73 ± 6 PgC (8%) in deadwood, and 43 ± 3 PgC (5%) in litter (table S3). Geographically, 471 ± 93 PgC (55%) is stored in tropical forests, with 272 ± 23 PgC (32%) in boreal and 119 ± 6 PgC (13%) in temperate forests.
- **`C4`** [Main Text (sec:0_7_pg_c_yr_1_from_tropical_land_use_change_cons), Page 2; Table 1; Table 2] (Tables: table_1, table_2): Across biomes from 1990-1999 to 2000-2007, the temperate forest sink increased by 17% (0.67 to 0.78 Pg C yr–1), the boreal sink remained stable (0.50 Pg C yr–1), and the tropical intact forest sink decreased non-significantly by 23% (1.33 to 1.02 Pg C yr–1).
  > Despite the consistency of the global C sink since 1990, our analysis revealed important regional and temporal differences in sink sizes. The C sink in temperate forests increased by 17% in 2000-2007 compared to 1990-1999, in contrast to C uptake in intact tropical forests that decreased by 23% (but non-significantly). Boreal forests, on average, showed little difference between the two time periods (Fig. 1).
- **`C5`** [Main Text (sec:0_7_pg_c_yr_1_from_tropical_land_use_change_cons), Page 4; Table 3] (Tables: table_3): Global established forests account for the entire terrestrial carbon sink within uncertainty, closing the global carbon budget with near-zero residuals (0.1 ± 1.0 and 0.0 ± 1.0 Pg C yr–1) and implying non-forest ecosystems are collectively neither a major (>1 Pg) sink nor source.
  > Our results suggest that, within the limits of reported uncertainty, the entire terrestrial C sink is accounted for by C uptake of global established forests (Table 3), since the balanced global budget yields near-zero residuals with ±1.0 PgC yr–1 uncertainty for both 1990-1999 and 2000-2007 (Table 3). Consequently, our results imply that non-forest ecosystems are collectively neither a major (>1 Pg) C sink or source over the two time periods we monitored.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Global forest carbon stock uncertainty (±66 PgC) is mathematically incompatible with constituent biome uncertainties (±93, ±23, ±6 PgC) (`tkt_d712e5dc1b68`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** In the Global forest C stocks section (pp. 1–2; Claim C3), the total global forest carbon stock is reported as 861 ± 66 PgC, yet the uncertainty of a single disjoint constituent biome—tropical forests (471 ± 93 PgC)—is 41% larger than the reported global total uncertainty. Under the independent quadrature error propagation used throughout Tables 1–3, the three biome uncertainties (tropical ±93, boreal ±23, temperate ±6 PgC) imply a global uncertainty of ±96.0 PgC (+45% larger than ±66 PgC). Even allowing arbitrary correlations, if boreal and temperate uncertainties are independent, achieving ±66 PgC globally requires a correlation of -1.099 < -1 between tropical and extratropical stock errors (violating the Cauchy–Schwarz inequality). Simultaneously, the four pool uncertainties (±30, ±28, ±6, ±3 PgC) sum linearly to 67 ≈ 66 PgC (each ~7.7% of its pool) rather than in quadrature (41.6 PgC), confirming an internal uncertainty-propagation inconsistency in Claim C3.

**Evidence Anchors:**
- **Location:** Main Text, Page 1 (Global forest C stocks and changes, lines 61–68) (`text`, file `parsed/paper.md`)
> The current C stock
> in the world’s forests is estimated to be 861 ± 66 PgC, with
> 383 ± 30 PgC (44%) in soil (to 1m depth), 363 ± 28 PgC
> (42%) in live biomass (above- and below-ground), 73 ± 6
> PgC (8%) in deadwood, and 43 ± 3 PgC (5%) in litter (table
> S3). Geographically, 471 ± 93 PgC (55%) is stored in tropical
> forests, with 272 ± 23 PgC (32%) in boreal and 119 ± 6 PgC
> (13%) in temperate forests.

**Math / Logic Trace:**

1. The three disjoint geographic biomes partition global forest carbon stock: 471 + 272 + 119 = 862 PgC (consistent with 861 PgC within integer rounding).
2. Throughout Tables 1–3, the paper propagates regional and biome uncertainties in quadrature (assuming independent regional errors). Applying quadrature to the reported biome stock uncertainties gives sigma_global = sqrt(93^2 + 23^2 + 6^2) = sqrt(8649 + 529 + 36) = sqrt(9214) = 95.99 PgC, which exceeds the reported ±66 PgC by 30.0 PgC (+45.4%).
3. Tropical forests alone carry ±93 PgC uncertainty, exceeding the reported global total uncertainty (±66 PgC) by 27 PgC (+40.9%).
4. Testing whether negative covariance could reconcile the numbers: if boreal and temperate errors are independent, sigma_NT = sqrt(23^2 + 6^2) = 23.77 PgC, and solving 66^2 = 93^2 + 23.77^2 + 2*rho*93*23.77 yields rho = (4356 - 8649 - 565) / 4421.2 = -1.0988 < -1, which is mathematically impossible (violates Cauchy–Schwarz). Even if boreal and temperate errors were perfectly positively correlated (sigma_NT = 29 PgC), achieving ±66 PgC would still require rho = (4356 - 8649 - 841) / (2*93*29) = -0.9518 across disjoint continental inventory systems.
5. Furthermore, the four pool uncertainties (soil ±30, biomass ±28, deadwood ±6, litter ±3 PgC) have quadrature sum sqrt(30^2 + 28^2 + 6^2 + 3^2) = 41.58 PgC, while their linear sum is 67 PgC (with each pool's relative uncertainty ~7.0–8.2%, matching the global 66/861 = 7.67%). Verified directly against raw/paper.pdf page 1 (not a parsing error). Thus either the global stock uncertainty (±66 PgC) substantially understates total stock uncertainty (~±96 PgC) or the tropical stock uncertainty (±93 PgC) is misstated.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_stock_uncertainty.py
```
- **Observed Summary:** Biome quadrature uncertainty is ±95.99 PgC vs reported ±66 PgC (+45.4%); tropical alone (±93 PgC) exceeds global ±66 PgC; required rho(Tropical, Boreal+Temperate) = -1.0988 (< -1, impossible under independent extratropical biomes); pool quadrature is ±41.58 PgC vs linear sum ±67 PgC.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** In the Global forest C stocks section (pp. 1–2; Claim C3), the total global forest carbon stock is reported as 861 ± 66 PgC, yet the uncertainty of a single disjoint constituent biome—tropical forests (471 ± 93 PgC)—is 41% larger than the reported global total uncertainty. Under the independent quadrature error propagation used throughout Tables 1–3, the three biome uncertainties (tropical ±93, boreal ±23, temperate ±6 PgC) imply a global uncertainty of ±96.0 PgC (+45% larger than ±66 PgC). Even allowing arbitrary correlations, if boreal and temperate uncertainties are independent, achieving ±66 PgC globally requires a correlation of -1.099 < -1 between tropical and extratropical stock errors (violating the Cauchy–Schwarz inequality). Simultaneously, the four pool uncertainties (±30, ±28, ±6, ±3 PgC) sum linearly to 67 ≈ 66 PgC (each ~7.7% of its pool) rather than in quadrature (41.6 PgC), confirming an internal uncertainty-propagation inconsistency in Claim C3.
  - **Anchor (Main Text, Page 1 (Global forest C stocks and changes, lines 61–68), `text`, `parsed/paper.md`):**
    > The current C stock
    > in the world’s forests is estimated to be 861 ± 66 PgC, with
    > 383 ± 30 PgC (44%) in soil (to 1m depth), 363 ± 28 PgC
    > (42%) in live biomass (above- and below-ground), 73 ± 6
    > PgC (8%) in deadwood, and 43 ± 3 PgC (5%) in litter (table
    > S3). Geographically, 471 ± 93 PgC (55%) is stored in tropical
    > forests, with 272 ± 23 PgC (32%) in boreal and 119 ± 6 PgC
    > (13%) in temperate forests.
  - **Verification Command (`analysis`):** `python3 verify_stock_uncertainty.py` (exit `0` — Biome quadrature uncertainty is ±95.99 PgC vs reported ±66 PgC (+45.4%); tropical alone (±93 PgC) exceeds global ±66 PgC; required rho(Tropical, Boreal+Temperate) = -1.0988 (< -1, impossible under independent extratropical biomes); pool quadrature is ±41.58 PgC vs linear sum ±67 PgC.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against both parsed/paper.md (lines 61-68) and raw/paper.pdf (Page 1), and stress-tested against potential author defenses. All three geographic biomes are disjoint and partition global forest C stock (471 + 272 + 119 = 862 PgC vs. 861 PgC; areas 1949 + 1135 + 767 = 3851 Mha ~ 3.9 billion ha). Across Tables 1-3, every regional/biome subtotal and global total propagates uncertainty via independent quadrature (sqrt(sum(sigma_i^2))); applying the same rule to the reported biome stock uncertainties yields sqrt(93^2 + 23^2 + 6^2) = 95.99 PgC (+45.4% above reported ±66 PgC), and tropical forests alone (±93 PgC) exceed the reported global uncertainty (±66 PgC) by +40.9%. Adversarial counter-hypotheses fail: (1) Under independent boreal and temperate errors (sigma_NT = 23.77 PgC), achieving ±66 PgC globally requires corr(Tropical, Boreal+Temperate) = -1.0988 < -1 (violating Cauchy-Schwarz); even at the extreme corr(Boreal, Temperate) = +1 (sigma_NT = 29 PgC), it still requires an implausible rho = -0.9518 across independent continental inventory systems. (2) A scale-factor mismatch (1-sigma vs. 1.96-sigma or 2-sigma) also fails to reconcile ±66 PgC (halving tropical uncertainty gives ±52.22 PgC; dividing by 1.96 gives ±53.07 PgC; scaling all three biomes by 1/1.96 or 1/2 gives ±48.97 or ±47.99 PgC). (3) The four pool uncertainties (±30, ±28, ±6, ±3 PgC) each equal ~7.0-8.2% of their pool (matching global 66/861 = 7.67%) and sum linearly to 67 PgC rather than in quadrature (41.58 PgC), confirming an internal uncertainty-propagation error in Claim C3. No footnote, limitation, or caveat in the paper resolves this contradiction.
  - **Anchor (Main Text, Page 1 (Global forest C stocks and changes, lines 61-68), `text`, `parsed/paper.md`):**
    > The current C stock
    > in the world’s forests is estimated to be 861 ± 66 PgC, with
    > 383 ± 30 PgC (44%) in soil (to 1m depth), 363 ± 28 PgC
    > (42%) in live biomass (above- and below-ground), 73 ± 6
    > PgC (8%) in deadwood, and 43 ± 3 PgC (5%) in litter (table
    > S3). Geographically, 471 ± 93 PgC (55%) is stored in tropical
    > forests, with 272 ± 23 PgC (32%) in boreal and 119 ± 6 PgC
    > (13%) in temperate forests.
  - **Verification Command (`analysis`):** `python3 meta_verify_tickets.py` (exit `0` — Confirmed biome quadrature is ±95.99 PgC (+45.4% vs ±66 PgC), rho=-1.0988 (< -1) under independent extratropical errors and -0.9518 even at corr(B,M)=+1, all 1-sigma vs 1.96/2-sigma scale-factor counter-hypotheses fail (±47.99 to ±53.07 PgC != ±66 PgC), and pool uncertainties sum linearly to 67 PgC (quadrature ±41.58 PgC).)

### [MEDIUM] Main text misstates Canada's managed forest biomass flux reversal (+6 to -53 Tg C yr-1 in Table 2) as 'reduced by half' (`tkt_1641588ca058`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-neon-high`

**Summary:** On Page 2, the main text claims that 'the biomass C sink in Canadian managed forests was reduced by half between the two periods, mostly due to the biomass loss from intensified wildfires and insect outbreaks (9, 10).' However, Table 2 reports that Canada's biomass C flux did not decrease by half (which would imply +3 Tg C yr-1); instead, it reversed sign from a small net sink of +6 Tg C yr-1 in 1990–1999 to a large net carbon source of -53 Tg C yr-1 in 2000–2007 (a -59 Tg C yr-1 / -983.3% swing). Even for Canada's total forest-sector sink (which stays positive only due to +21 Tg C yr-1 in harvested wood products and positive deadwood/litter/soil transfers), Table 2 shows a 61.5% drop from 26 ± 6 to 10 ± 3 Tg C yr-1, while forest ecosystem pools excluding HWP also reversed from +2 to -11 Tg C yr-1.

**Evidence Anchors:**
- **Location:** Main Text, Page 2 (Forest carbon sinks by regions, biomes, and pools, lines 122–127) (`text`, file `parsed/paper.md`)
> In contrast to the
> large increase of biomass sinks in European Russia and
> northern Europe, the biomass C sink in Canadian managed
> forests was reduced by half between the two periods, mostly
> due to the biomass loss from intensified wildfires and insect
> outbreaks (9, 10).
- **Location:** Table 2, Boreal — Canada row (Page 8) (`table`, file `parsed/tables/table_2.json`)
> Canada | 6 | ‐24 | 14 | 6 23 | 26 | 6 | 0.11 | ‐53 | 16 | 19 | 7 21 | 10 | 3 | 0.04
- **Location:** Table 2, Boreal — Subtotal row (Page 8) (`table`, file `parsed/tables/table_2.json`)
> Subtotal | 117 | 53 | 103 | 125 94 | 493 | 76 | 0.45 | 120 | 132 | 100 | 73 73 | 499 | 83 | 0.44

**Math / Logic Trace:**

1. Table 2 (verified directly against raw/paper.pdf page 8) lists Canada's C stock changes (Tg C yr-1) as:
   - 1990–1999: Biomass = +6, Dead Wood = -24, Litter = +14, Soil = +6, HWP = +23, Total = 26 ± 6 (0.11 Mg C ha-1 yr-1).
   - 2000–2007: Biomass = -53, Dead Wood = +16, Litter = +19, Soil = +7, HWP = +21, Total = 10 ± 3 (0.04 Mg C ha-1 yr-1).
2. Canada's biomass C flux therefore changed by (-53) - (+6) = -59 Tg C yr-1 (-983.3% relative to +6 Tg C yr-1), reversing from a small net sink to a substantial net carbon source—not 'reduced by half' (+6 -> +3 Tg C yr-1).
3. The Boreal Subtotal biomass column confirms that -53 Tg C yr-1 (not +3 Tg C yr-1) is the actual number used in the accounting: in 2000–2007, Asian Russia (69) + European Russia (84) + Canada (-53) + European boreal (20) = 120 Tg C yr-1, matching the reported Boreal Subtotal of 120 Tg C yr-1 exactly (vs. 117 Tg C yr-1 in 1990–1999: 61 + 37 + 6 + 13 = 117).
4. Even if the sentence were intended to refer to Canada's total forest-sector sink rather than biomass, the total declined from 26 to 10 Tg C yr-1 (-16 Tg C yr-1, or -61.5%), and the forest ecosystem pools excluding harvested wood products (Biomass + Dead Wood + Litter + Soil) also switched from a net sink (+2 Tg C yr-1) to a net source (-11 Tg C yr-1).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_canada_biomass.py
```
- **Observed Summary:** Canada Biomass changed from +6 (1990-1999) to -53 (2000-2007) Tg C yr-1 (-59 Tg C yr-1, -983.3% sign reversal to source), confirmed by Boreal biomass subtotal (69+84-53+20=120); Canada Total declined -61.5% (26 to 10 Tg C yr-1) and ecosystem excl. HWP flipped from +2 to -11 Tg C yr-1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-neon-high):** `NEW` → `PROPOSED`
  - **Rationale:** On Page 2, the main text claims that 'the biomass C sink in Canadian managed forests was reduced by half between the two periods, mostly due to the biomass loss from intensified wildfires and insect outbreaks (9, 10).' However, Table 2 reports that Canada's biomass C flux did not decrease by half (which would imply +3 Tg C yr-1); instead, it reversed sign from a small net sink of +6 Tg C yr-1 in 1990–1999 to a large net carbon source of -53 Tg C yr-1 in 2000–2007 (a -59 Tg C yr-1 / -983.3% swing). Even for Canada's total forest-sector sink (which stays positive only due to +21 Tg C yr-1 in harvested wood products and positive deadwood/litter/soil transfers), Table 2 shows a 61.5% drop from 26 ± 6 to 10 ± 3 Tg C yr-1, while forest ecosystem pools excluding HWP also reversed from +2 to -11 Tg C yr-1.
  - **Anchor (Main Text, Page 2 (Forest carbon sinks by regions, biomes, and pools, lines 122–127), `text`, `parsed/paper.md`):**
    > In contrast to the
    > large increase of biomass sinks in European Russia and
    > northern Europe, the biomass C sink in Canadian managed
    > forests was reduced by half between the two periods, mostly
    > due to the biomass loss from intensified wildfires and insect
    > outbreaks (9, 10).
  - **Anchor (Table 2, Boreal — Canada row (Page 8), `table`, `parsed/tables/table_2.json`):**
    > Canada | 6 | ‐24 | 14 | 6 23 | 26 | 6 | 0.11 | ‐53 | 16 | 19 | 7 21 | 10 | 3 | 0.04
  - **Anchor (Table 2, Boreal — Subtotal row (Page 8), `table`, `parsed/tables/table_2.json`):**
    > Subtotal | 117 | 53 | 103 | 125 94 | 493 | 76 | 0.45 | 120 | 132 | 100 | 73 73 | 499 | 83 | 0.44
  - **Verification Command (`analysis`):** `python3 verify_canada_biomass.py` (exit `0` — Canada Biomass changed from +6 (1990-1999) to -53 (2000-2007) Tg C yr-1 (-59 Tg C yr-1, -983.3% sign reversal to source), confirmed by Boreal biomass subtotal (69+84-53+20=120); Canada Total declined -61.5% (26 to 10 Tg C yr-1) and ecosystem excl. HWP flipped from +2 to -11 Tg C yr-1.)
- **R2 — `meta_reviewer` (gemini-4-neon-high):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against parsed/paper.md (Page 2, lines 122-134), parsed/tables/table_2.json, and raw/paper.pdf (Pages 2 and 8), and stress-tested against every plausible author defense. (1) Could the prose have intended Canada's total sink rather than biomass? Refuted directly by the contrast in the same sentence ('In contrast to the large increase of biomass sinks in European Russia and northern Europe'): in Table 2, European boreal (northern Europe) saw its total sink fall by 58.5% (65 to 27 Tg C yr-1 due to soil C loss +38 to -10), whereas only its biomass sink increased (13 to 20 Tg C yr-1, +53.8%). Two sentences later the text again specifies 'a net reduction in Canadian biomass sink offset by increased biomass sink in all other boreal regions.' Even for Canada's total sink, the decline is -61.5% (26 to 10 Tg C yr-1) and ecosystem pools excluding HWP reversed from +2 to -11 Tg C yr-1. (2) Could '-53' in Table 2 be a table typo? Refuted by both horizontal and vertical accounting checks: Canada's 2000-2007 pools sum exactly to its total (-53 + 16 + 19 + 7 + 21 = 10), and Boreal 2000-2007 biomass sums exactly to the Boreal Subtotal (69 + 84 - 53 + 20 = 120). (3) Could 'Canadian managed forests' differ from Table 2's 'Canada' row? Refuted by Page 3 and Table 2 Footnote (9), which explicitly exclude unmanaged Northern Canada (118 x 10^6 ha), confirming Table 2's Canada row represents Canadian managed forests. Thus the prose factually misstates both the magnitude and sign of Canada's biomass C flux reversal (+6 to -53 Tg C yr-1, a -59 Tg C yr-1 / -983.3% swing to a large net carbon source) as 'reduced by half.'
  - **Anchor (Main Text, Page 2 (Forest carbon sinks by regions, biomes, and pools, lines 122-134), `text`, `parsed/paper.md`):**
    > In contrast to the
    > large increase of biomass sinks in European Russia and
    > northern Europe, the biomass C sink in Canadian managed
    > forests was reduced by half between the two periods, mostly
    > due to the biomass loss from intensified wildfires and insect
    > outbreaks (9, 10). A net loss of soil C in northern Europe was
    > attributed to the draining of water-logged soils (11). Overall,
    > the relatively stable boreal C sink is the sum of a net
    > reduction in Canadian biomass sink offset by increased
    > biomass sink in all other boreal regions, and a balance
    > between decreased litter and soil C sinks in northern Eurasia
    > and a region-wide increase in the accumulation of dead wood
    > (Table 2).
  - **Anchor (Table 2, Boreal — Canada row (Page 8), `table`, `parsed/tables/table_2.json`):**
    > Canada | 6 | ‐24 | 14 | 6 23 | 26 | 6 | 0.11 | ‐53 | 16 | 19 | 7 21 | 10 | 3 | 0.04
  - **Anchor (Table 2, Boreal — European boreal row (Page 8), `table`, `parsed/tables/table_2.json`):**
    > European boreal (5) | 13 | 0 | 3 | 38 11 | 65 | 16 | 1.12 | 20 | 0 | 4 | ‐10 13 | 27 | 7 | 0.45
  - **Anchor (Table 2, Boreal — Subtotal row (Page 8), `table`, `parsed/tables/table_2.json`):**
    > Subtotal | 117 | 53 | 103 | 125 94 | 493 | 76 | 0.45 | 120 | 132 | 100 | 73 73 | 499 | 83 | 0.44
  - **Anchor (Table 2, Footnote (9) (Page 9, lines 1247-1248), `footnote`, `parsed/paper.md`):**
    > Areas excluded from this table include Interior Alaska (51 × 106 ha in
    > 2007), Northern Canada (118 × 106 ha in 2007), and “other wooded land” reported to FAO.
  - **Verification Command (`analysis`):** `python3 meta_verify_tickets.py` (exit `0` — Confirmed Canada biomass reversed from +6 to -53 Tg C yr-1 (-59 Tg C yr-1, -983.3%), verified by exact horizontal sum (-53+16+19+7+21=10) and Boreal biomass subtotal (69+84-53+20=120); European boreal contrast (biomass +53.8% from 13 to 20 while total fell -58.5% from 65 to 27) confirms the prose sentence explicitly addresses the Biomass column.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
