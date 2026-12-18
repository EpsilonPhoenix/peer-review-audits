# Audit Report: Climate Change 2022 - Mitigation of Climate Change: Working Group III Contribution to the Sixth Assessment Report of the Intergovernmental Panel on Climate Change

## Executive Summary

- **Paper ID:** `10_1017_9781009157926_914f5b3492`
- **Status:** `in_review`
- **Authors:** F. Creutzig, J. Roy, Patrick Devine‐Wright, J. Diaz-Jose, Frank Willem Geels, A. Grubler, Nadia Mäızi, E. Masanet, Yacob Mulugetta, C.D. Onyige-Ebeniro, P.E. Perkins, Alessandro Sanches-Pereira, E. Weber
- **Year:** 2023
- **Venue:** Cambridge University Press eBooks
- **Discipline:** Social Sciences
- **DOI:** `10.1017/9781009157926`
- **Paper Type:** `review_survey`
- **Identification Strategy:** No single causal identification design; IPCC literature assessment and synthesis of published studies, scenario and mitigation-potential modelling (Avoid-Shift-Improve framing), and expert graded confidence statements
- **Generated At:** 2026-12-17 23:18:47 UTC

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
| In Progress | 3 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 44 |
| Flags by Severity | high: 35, medium: 9 |

### Extracted Load-Bearing Claims

- **`C1`** [Chapter 5 Executive Summary, Provisioning Systems, p.505 (sections 5.3.1-5.3.2, Figure 5.7, Figure 5.8, Table 5.1)] (Tables: Table 5.1, Figure 5.7, Figure 5.8): Demand-side strategies in buildings, land transport and food could reduce emissions by 40-70% globally by 2050 (high confidence), with technical mitigation potentials of 6.8 GtCO2 for building use and construction, 4.6 GtCO2 for land transport, 8.0 GtCO2-eq for food demand and 4.4 GtCO2 for industry relative to 2050 projections under policies announced by national governments until 2020.
  > The indicative potential of demand-side strategies to reduce emissions of direct and indirect CO2 and non-CO2 GHG emissions in three end-use sectors (buildings, land transport, and food) is 40–70% globally by 2050 (high confidence).
- **`C2`** [Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions, pp.505-506 (sections 5.2.2.1-5.2.2.2, Box 5.3)] (Tables: Table 5.2, Box 5.3): Decent living standards and well-being for all are achievable through high-efficiency, low-demand mitigation pathways (medium confidence); the minimum energy use consistent with enabling well-being for all is 20 to 50 GJ per person per year, depending on context.
  > Minimum requirements of energy use consistent with enabling well-being for all is between 20 and 50 GJ per person per year (cap–1 yr –1) depending on the context.
- **`C3`** [Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions, p.506 (sections 5.2, 5.2.3, Figure 5.6)] (Tables: Figure 5.6): Providing better services with less energy and resource input has high technical potential and is consistent with providing well-being for all (medium confidence); an assessment of 19 demand-side mitigation options against 18 constituents of well-being finds positive impacts on well-being outweigh negative ones by a factor of 11.
  > Assessment of 19 demand-side mitigation options and 18 different constituents of well-being show that positive impacts on well-being outweigh negative ones by a factor of 11.
- **`C4`** [Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions, p.506 (section 5.4, Tables 5.3a-5.3b)] (Tables: Table 5.3a, Table 5.3b): Behavioural interventions work synergistically with price signals, making the combination more effective (medium confidence); green defaults such as automatic enrolment in green energy provision are highly effective, while nudges alone provide only small to medium contributions to reducing energy consumption and emissions.
  > Green defaults, such as automatic enrolment in ‘green energy’ provision, are highly effective.
- **`C5`** [Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions, pp.506-507 (sections 5.4.1, 5.4.3, 5.4.4, Figure 5.14)] (Tables: Figure 5.14): Wealthy individuals contribute disproportionately to higher emissions and have a high potential for emissions reductions while maintaining decent living standards and well-being (high confidence).
  > Wealthy individuals contribute disproportionately to higher emissions and have a high potential for emissions reductions

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_638e9181f97c` | `sample_drift` | `HIGH` | sec:what_is_new_since_ar5 | max_N=541 | min_analysis_N=10 (-531, -98.2%) | Unexplained sample size drop from 541 (sec:methods_44) to 10 (sec:what_is_new_since_ar5): drop of 531 observations (98.2%) with no nearby exclusion/attrition explanation. (`n=541 (sec:methods_44) -> 10 people (sec:what_is_new_since_ar5)`) |
| `flg_00109971276c` | `table_math` | `HIGH` | table:table_245 | 3 | 2103 | Row total mismatch in table_245 (MAgPIE): reported total is 3, but row cells sum to 2103 (tolerance ±0.5). (`MAgPIE [Total]: 3`) |
| `flg_09b691b1afa4` | `table_math` | `HIGH` | table:table_245 | 11 | 2105 | Row total mismatch in table_245 (MUSE): reported total is 11, but row cells sum to 2105 (tolerance ±0.5). (`MUSE [Total]: 11`) |
| `flg_1863feab48ea` | `table_math` | `HIGH` | table:table_245 | 14 | 2050 | Row total mismatch in table_245 (Global TIMES): reported total is 14, but row cells sum to 2050 (tolerance ±0.5). (`Global TIMES [Total]: 14`) |
| `flg_1f1cc10fe0ea` | `table_math` | `HIGH` | table:table_245 | 15 | 2067 | Row total mismatch in table_245 (ENV-Linkages): reported total is 15, but row cells sum to 2067 (tolerance ±0.5). (`ENV-Linkages [Total]: 15`) |
| `flg_2908064cd953` | `table_math` | `HIGH` | table:table_245 | 6 | 2056 | Row total mismatch in table_245 (GEMINI-E3): reported total is 6, but row cells sum to 2056 (tolerance ±0.5). (`GEMINI-E3 [Total]: 6`) |
| `flg_35a82e924ee4` | `table_math` | `HIGH` | table:table_109 | 7897.4 | 7906 | Column total mismatch in table_109 [Total emission reductions or offsets (MtCO-eq) 2]: reported total is 7897.4, but constituent rows sum to 7906 (tolerance ±0.55). (`Total [Total emission reductions or offsets (MtCO-eq) 2]: 7,897.4`) |
| `flg_35da78286c06` | `table_math` | `HIGH` | table:table_245 | 4 | 2054 | Row total mismatch in table_245 (Global Transportation Roadmap): reported total is 4, but row cells sum to 2054 (tolerance ±0.5). (`Global Transportation Roadmap [Total]: 4`) |
| `flg_3c0d6a7b43ae` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (SNOW): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`SNOW [Total]: 32`) |
| `flg_445ce9a857dd` | `table_math` | `HIGH` | table:table_245 | 3 | 2101 | Row total mismatch in table_245 (IMACLIM-NLU): reported total is 3, but row cells sum to 2101 (tolerance ±0.5). (`IMACLIM-NLU [Total]: 3`) |
| `flg_46069c8f0658` | `table_math` | `HIGH` | table:table_245 | 4 | 2064 | Row total mismatch in table_245 (GMM): reported total is 4, but row cells sum to 2064 (tolerance ±0.5). (`GMM [Total]: 4`) |
| `flg_52c760d192c0` | `table_math` | `HIGH` | table:table_245 | 19 | 2117 | Row total mismatch in table_245 (TIAM-Grantham): reported total is 19, but row cells sum to 2117 (tolerance ±0.5). (`TIAM-Grantham [Total]: 19`) |
| `flg_619a31846f99` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (WEGDYN): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`WEGDYN [Total]: 32`) |
| `flg_64d928a4f2af` | `table_math` | `HIGH` | table:table_245 | 8 | 2108 | Row total mismatch in table_245 (EDGE-Buildings): reported total is 8, but row cells sum to 2108 (tolerance ±0.5). (`EDGE-Buildings [Total]: 8`) |
| `flg_6ce304888421` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (EDF-GEPA): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`EDF-GEPA [Total]: 32`) |
| `flg_6d7fde6cffe4` | `table_math` | `HIGH` | table:table_245 | 10 | 2060 | Row total mismatch in table_245 (E3ME): reported total is 10, but row cells sum to 2060 (tolerance ±0.5). (`E3ME [Total]: 10`) |
| `flg_6fca5e59d89d` | `table_math` | `HIGH` | table:table_245 | 10 | 2110 | Row total mismatch in table_245 (MIGRATION): reported total is 10, but row cells sum to 2110 (tolerance ±0.5). (`MIGRATION [Total]: 10`) |
| `flg_91b8ebb900db` | `table_math` | `HIGH` | table:table_245 | 32 | 2047 | Row total mismatch in table_245 (DART): reported total is 32, but row cells sum to 2047 (tolerance ±0.5). (`DART [Total]: 32`) |
| `flg_9a94f9c82904` | `table_math` | `HIGH` | table:table_245 | 3 | 2050 | Row total mismatch in table_245 (McKinsey): reported total is 3, but row cells sum to 2050 (tolerance ±0.5). (`McKinsey [Total]: 3`) |
| `flg_9cb4dfa6ce50` | `table_math` | `HIGH` | table:table_172 | 7666 | 1.713e+04 | Column total mismatch in table_172 [CO 2]: reported total is 7666, but constituent rows sum to 1.713e+04 (tolerance ±0.5). (`Total [CO 2]: 7666`) |
| `flg_a8cd83978668` | `table_math` | `HIGH` | table:table_245 | 2 | 2052 | Row total mismatch in table_245 (IRENA REmap GRO2020): reported total is 2, but row cells sum to 2052 (tolerance ±0.5). (`IRENA REmap GRO2020 [Total]: 2`) |
| `flg_ab93d741abbf` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (TEA): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`TEA [Total]: 32`) |
| `flg_b213fab2235f` | `table_math` | `HIGH` | table:table_245 | 1 | 2071 | Row total mismatch in table_245 (IEA ETP): reported total is 1, but row cells sum to 2071 (tolerance ±0.5). (`IEA ETP [Total]: 1`) |
| `flg_b93ff398ab02` | `table_math` | `HIGH` | table:table_245 | 2 | 2052 | Row total mismatch in table_245 (IEA WEM): reported total is 2, but row cells sum to 2052 (tolerance ±0.5). (`IEA WEM [Total]: 2`) |
| `flg_c2dbb702571f` | `table_math` | `HIGH` | table:table_245 | 1 | 2050 | Row total mismatch in table_245 (LUT-ESTM): reported total is 1, but row cells sum to 2050 (tolerance ±0.5). (`LUT-ESTM [Total]: 1`) |
| `flg_c5a173acc868` | `table_math` | `HIGH` | table:table_245 | 16 | 2100 | Row total mismatch in table_245 (BET): reported total is 16, but row cells sum to 2100 (tolerance ±0.5). (`BET [Total]: 16`) |
| `flg_cba1a0a8e910` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (CGE-MOD): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`CGE-MOD [Total]: 32`) |
| `flg_d2f56c8649cd` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (C-GEM): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`C-GEM [Total]: 32`) |
| `flg_ed25ce286315` | `table_math` | `HIGH` | table:table_245 | 2 | 2052 | Row total mismatch in table_245 (GAINS): reported total is 2, but row cells sum to 2052 (tolerance ±0.5). (`GAINS [Total]: 2`) |
| `flg_ef6a46cbdc98` | `table_math` | `HIGH` | table:table_245 | 14 | 2105 | Row total mismatch in table_245 (C3IAM): reported total is 14, but row cells sum to 2105 (tolerance ±0.5). (`C3IAM [Total]: 14`) |
| `flg_f3e281053f0a` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (EC-MSMR): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`EC-MSMR [Total]: 32`) |
| `flg_f50c428af53a` | `table_math` | `HIGH` | table:table_245 | 32 | 2062 | Row total mismatch in table_245 (ENVISAGE): reported total is 32, but row cells sum to 2062 (tolerance ±0.5). (`ENVISAGE [Total]: 32`) |
| `flg_f52f1403e459` | `table_math` | `HIGH` | table:table_245 | 13 | 2100 | Row total mismatch in table_245 (FARM): reported total is 13, but row cells sum to 2100 (tolerance ±0.5). (`FARM [Total]: 13`) |
| `flg_f5f28c83a13b` | `table_math` | `HIGH` | table:table_245 | 7 | 2057 | Row total mismatch in table_245 (PROMETHEUS): reported total is 7, but row cells sum to 2057 (tolerance ±0.5). (`PROMETHEUS [Total]: 7`) |
| `flg_f6095b19ca35` | `table_math` | `HIGH` | table:table_245 | 1 | 2051 | Row total mismatch in table_245 (GENeSYS-MOD): reported total is 1, but row cells sum to 2051 (tolerance ±0.5). (`GENeSYS-MOD [Total]: 1`) |
| `flg_0bba4275d0ad` | `table_math` | `MEDIUM` | table:table_16 | expected 100% | 124.00% | Percentage column 'col_6' in table_16 sums to 124.00% instead of 100% (tolerance ±1.50%). (`Column 'col_6' percentages (3 rows)`) |
| `flg_5ea5f49ab8db` | `table_math` | `MEDIUM` | table:table_154 | expected 100% | 30.34% | Percentage column 'col_4' in table_154 sums to 30.34% instead of 100% (tolerance ±0.08%). (`Column 'col_4' percentages (15 rows)`) |
| `flg_7edafefabe2c` | `table_math` | `MEDIUM` | table:table_92 | expected 100% | 184.00% | Percentage column 'Efficiency [%]' in table_92 sums to 184.00% instead of 100% (tolerance ±3.00%). (`Column 'Efficiency [%]' percentages (6 rows)`) |
| `flg_8aa1bbe29c05` | `table_math` | `MEDIUM` | table:table_103 | expected 100% | 145.00% | Percentage column 'col_6' in table_103 sums to 145.00% instead of 100% (tolerance ±2.00%). (`Column 'col_6' percentages (4 rows)`) |
| `flg_92d997fc8a98` | `table_math` | `MEDIUM` | table:table_154 | expected 100% | 33.53% | Percentage column 'col_6' in table_154 sums to 33.53% instead of 100% (tolerance ±0.07%). (`Column 'col_6' percentages (14 rows)`) |
| `flg_b3382cedb99e` | `table_math` | `MEDIUM` | table:table_154 | expected 100% | 62.46% | Percentage column 'col_5' in table_154 sums to 62.46% instead of 100% (tolerance ±0.09%). (`Column 'col_5' percentages (17 rows)`) |
| `flg_bcc55bc1a21a` | `table_math` | `MEDIUM` | table:table_154 | expected 100% | 30.13% | Percentage column 'Average annual growth rates' in table_154 sums to 30.13% instead of 100% (tolerance ±0.08%). (`Column 'Average annual growth rates' percentages (15 rows)`) |
| `flg_bd164447ab53` | `table_math` | `MEDIUM` | table:table_156 | expected 100% | 501.00% | Percentage column 'Potential GHG reduction' in table_156 sums to 501.00% instead of 100% (tolerance ±3.50%). (`Column 'Potential GHG reduction' percentages (7 rows)`) |
| `flg_d433bfc2bed1` | `table_math` | `MEDIUM` | table:table_157 | expected 100% | 396.00% | Percentage column 'Potential GHG reduction' in table_157 sums to 396.00% instead of 100% (tolerance ±2.00%). (`Column 'Potential GHG reduction' percentages (4 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Executive Summary decent-living energy minimum conflicts with lower final-energy estimates in the same section (`tkt_52b4af58409e`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Executive Summary states that the minimum energy use consistent with enabling well-being for all is 20 to 50 GJ per person per year, and the caption to Figure 5.3 presents that same 20-50 GJ range as the final energy use for decent living standards. In the same part of Chapter 5 the authors give final-energy decent-living thresholds of about 13 to 18.4 GJ per person per year, a 2050 decent-living final-energy estimate of 15.3 GJ per person per year, and estimates of 15 to 25 GJ per person per year for Brazil, South Africa and India. The Executive Summary range therefore does not overlap the 13-18.4 GJ final-energy range at all, and its low end is above the 15.3 GJ estimate and above the low end of the three-country range, with no reconciliation in the summary of the different service bundles or technology assumptions behind these numbers. The qualitative point that decent living standards can be provided at low energy use is not overturned (the lower estimates support it more strongly), but the specific minimum range promoted in the summary cannot be reproduced as a single floor from the chapter's own final-energy figures.

**Evidence Anchors:**
- **Location:** Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions (pp.505-506) (`text`, file `parsed/paper.md`)
> Minimum requirements of energy use consistent with enabling well-being for all is between 20 and 50 GJ per person per year (cap–1 yr –1) depending on the context.
- **Location:** Chapter 5, Figure 5.3 caption (p.516), final energy use for decent living standards (`text`, file `parsed/paper.md`)
> (20–50 GJ cap–1 yr –1) (Rao et al. 2019b) is indicated in the blue column as a reference for global range, rather than dependent on each country
- **Location:** Chapter 5, section 5.2.1 (p.516) (`text`, file `parsed/paper.md`)
> decent living energy thresholds range from about 13 to 18.4 GJ cap–1 yr –1 of fi nal energy consumption
- **Location:** Chapter 5, Figure 5.2 caption, decent living energy scenario panel (p.515) (`text`, file `parsed/paper.md`)
> final energy consumption at 149 EJ (15.3 GJ cap–1 yr –1) in 2050 (Millward-Hopkins et al. 2020)
- **Location:** Chapter 5, section 5.2.2.1 (p.517) (`text`, file `parsed/paper.md`)
> Recent DLS estimates for Brazil, South Africa, and India are in the range between 15 and 25 GJ cap–1 yr –1 (Rao et al. 2019b).
- **Location:** Chapter 5 References, Rao et al. 2019b entry (`text`, file `parsed/paper.md`)
> Rao, N.D., J. Min, and A. Mastrucci, 2019b: Energy requirements for decent living in India, Brazil and South Africa

**Math / Logic Trace:**

Executive Summary / Figure 5.3 range for decent living standards: 20-50 GJ cap-1 yr-1, described in the Figure 5.3 caption as final energy use. Section 5.2.1 final-energy thresholds: 13-18.4 GJ cap-1 yr-1. Overlap of [20,50] with [13,18.4] = max(0, 18.4-20) = 0 GJ; the Executive Summary low end exceeds the threshold maximum by 20-18.4 = 1.6 GJ. Section 5.2.2.1 (p.517) gives a 2050 final-energy requirement for decent living standards of 15.3 GJ cap-1 yr-1: 20-15.3 = 4.7 GJ, and 20/15.3 = 1.307, so the stated minimum low end is about 31% above that estimate. The same paragraph gives 15-25 GJ for Brazil, South Africa and India, so the stated global minimum low end (20 GJ) is also 5 GJ above the low end of that three-country range, even though the text attributes both the 15-25 GJ three-country range and the following 20-50 GJ global sentence to Rao et al. 2019b, whose reference-list title is a three-country study. Different studies may use different service bundles and technology assumptions, but the chapter does not state such a reconciliation where the 20-50 GJ figure is promoted as the minimum, and a global average requirement of 15.3 GJ cannot lie below a context minimum of 20 GJ under the same definition.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Executive Summary states that the minimum energy use consistent with enabling well-being for all is 20 to 50 GJ per person per year, and the caption to Figure 5.3 presents that same 20-50 GJ range as the final energy use for decent living standards. In the same part of Chapter 5 the authors give final-energy decent-living thresholds of about 13 to 18.4 GJ per person per year, a 2050 decent-living final-energy estimate of 15.3 GJ per person per year, and estimates of 15 to 25 GJ per person per year for Brazil, South Africa and India. The Executive Summary range therefore does not overlap the 13-18.4 GJ final-energy range at all, and its low end is above the 15.3 GJ estimate and above the low end of the three-country range, with no reconciliation in the summary of the different service bundles or technology assumptions behind these numbers. The qualitative point that decent living standards can be provided at low energy use is not overturned (the lower estimates support it more strongly), but the specific minimum range promoted in the summary cannot be reproduced as a single floor from the chapter's own final-energy figures.
  - **Anchor (Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions (pp.505-506), `text`, `parsed/paper.md`):**
    > Minimum requirements of energy use consistent with enabling well-being for all is between 20 and 50 GJ per person per year (cap–1 yr –1) depending on the context.
  - **Anchor (Chapter 5, Figure 5.3 caption (p.516), final energy use for decent living standards, `text`, `parsed/paper.md`):**
    > (20–50 GJ cap–1 yr –1) (Rao et al. 2019b) is indicated in the blue column as a reference for global range, rather than dependent on each country
  - **Anchor (Chapter 5, section 5.2.1 (p.516), `text`, `parsed/paper.md`):**
    > decent living energy thresholds range from about 13 to 18.4 GJ cap–1 yr –1 of fi nal energy consumption
  - **Anchor (Chapter 5, Figure 5.2 caption, decent living energy scenario panel (p.515), `text`, `parsed/paper.md`):**
    > final energy consumption at 149 EJ (15.3 GJ cap–1 yr –1) in 2050 (Millward-Hopkins et al. 2020)
  - **Anchor (Chapter 5, section 5.2.2.1 (p.517), `text`, `parsed/paper.md`):**
    > Recent DLS estimates for Brazil, South Africa, and India are in the range between 15 and 25 GJ cap–1 yr –1 (Rao et al. 2019b).
  - **Anchor (Chapter 5 References, Rao et al. 2019b entry, `text`, `parsed/paper.md`):**
    > Rao, N.D., J. Min, and A. Mastrucci, 2019b: Energy requirements for decent living in India, Brazil and South Africa
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against sections 5.2.1-5.2.2.1, Figure 5.2, Figure 5.3 and Box 5.3. The Executive Summary and Figure 5.3 caption present 20-50 GJ per person per year as the (final) energy requirement / minimum for decent living standards, while the same discussion gives final-energy decent-living thresholds of about 13-18.4 GJ per person per year, a 2050 final-energy estimate of 15.3 GJ, and 15-25 GJ for Brazil, South Africa and India. The 20-50 range has zero overlap with 13-18.4 (low end 1.6 GJ above its maximum), and 20 is 4.7 GJ (about 31%) above the 15.3 GJ 2050 estimate and 5 GJ above the 15 GJ three-country low end. Different studies could in principle use different service bundles or technology assumptions, but the chapter presents these figures in the same final-energy / minimum-requirement discussion with no reconciliation of accounting boundary, bundle or technology assumptions, and Figure 5.3 explicitly labels the 20-50 GJ range as final energy use. The qualitative claim that decent living standards need only low energy is not overturned (the lower estimates support it), but the specific 20-50 GJ minimum promoted in the summary is not a reproducible single floor from the chapter's own final-energy figures.
  - **Anchor (Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions, `text`, `parsed/paper.md`):**
    > well-being for all is between 20 and 50 GJ per person per year (cap–1 yr –1)
  - **Anchor (Chapter 5, Figure 5.3 caption, `text`, `parsed/paper.md`):**
    > (20–50 GJ cap–1 yr –1) (Rao et al. 2019b) is indicated in the blue column as a reference for global range, rather than dependent on each country
  - **Anchor (Chapter 5, section 5.2.1, `text`, `parsed/paper.md`):**
    > living energy thresholds range from about 13 to 18.4 GJ cap–1 yr –1 of
  - **Anchor (Chapter 5, section 5.2.1, continuation of decent living energy thresholds sentence, `text`, `parsed/paper.md`):**
    > fi nal energy consumption but the current consumption ranges from
  - **Anchor (Chapter 5, Figure 5.2 caption, `text`, `parsed/paper.md`):**
    > final energy consumption at 149 EJ (15.3 GJ cap–1 yr –1) in 2050 (Millward-Hopkins et al. 2020), requiring advanced technologies in all sectors and radical demand-side changes.
  - **Anchor (Chapter 5, section 5.2.2.1, `text`, `parsed/paper.md`):**
    > 15 and 25 GJ cap–1 yr –1 (Rao et al. 2019b).The most gravely energy

### [HIGH] Figure 5.6 well-being factor of 11 and 19-by-18 count are not reproducible from the printed figure (`tkt_3f4f5efb242c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Executive Summary says an assessment of 19 demand-side mitigation options against 18 constituents of well-being shows positive impacts outweighing negative ones by a factor of 11. The printed Figure 5.6 (p.523) contains 18 strategy rows and 17 well-being dimension columns, i.e. 306 cells, not 19 by 18. The body text (p.521) reports 79% positive, 18% neutral and only 3% negative effects; 79 divided by 3 is 26.3, not 11. Recounting every printed cell gives 249 non-blank cells: 215 purely positive, 8 purely negative, 26 mixed cells containing both a positive and a negative score, and 57 blank cells. The 79% and 18% figures are reproduced only by counting mixed cells solely as positive (241 of 306 cells have any positive score, 78.8%) and blank cells as neutral (57 of 306, 18.6%); the 3% figure is reproduced only by counting purely negative cells (8 of 306, 2.6%) and ignoring the negative scores inside mixed cells. Cells with any negative score are 34 of 306 (11.1%), not 3%. Counting score entries gives 241 positive against 34 negative (ratio 7.1), and summing the scores gives 430 positive against 35 negative in magnitude (ratio 12.3). No natural counting of the printed figure yields the headline factor of 11, and the chapter does not define the counting basis for that factor. The broad pattern that positive effects predominate remains, but the precise factor, the matrix size and the negative share as stated are not reproducible from Figure 5.6.

**Evidence Anchors:**
- **Location:** Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions (p.506) (`text`, file `parsed/paper.md`)
> Assessment of 19 demand-side mitigation options and 18 different constituents of well-being show that positive impacts on well-being outweigh negative ones by a factor of 11.
- **Location:** Chapter 5, section 5.2.3 (p.521), discussion of Figure 5.6 (`text`, file `parsed/paper.md`)
> 79% are positive, 18% are neutral (or not relevant or specified), and only 3% are negative (high confidence)
- **Location:** Chapter 5, Figure 5.6 caption (p.523) (`text`, file `parsed/paper.md`)
> Figure 5.6 | Two-way link between demand-side climate mitigation strategies and multiple dimensions of human well-being and SDGs

**Math / Logic Trace:**

Printed Figure 5.6: 18 strategies (Sufficiency; Efficiency; Lower carbon and renewable energy; Food waste; Over-consumption; Plant based diets; Teleworking and online education system; Non-motorised transport; Shared mobility; Electric vehicles; Compact city; Circular and shared economy; Systems approach in urban policy and practice; Nature-Based Solutions; Using less material by design; Product life extension; Energy efficiency; Circular economy) by 17 dimensions (Food; Water; Air; Health; Sanitation; Energy; Shelter; Mobility; Education; Communication; Social protection; Participation; Personal Security; Social cohesion; Political stability; Economic stability; Material provision) = 306 cells, whereas 19 x 18 = 342 claimed cells, a difference of 36. Recount of all 249 non-blank printed cells: pure positive 215, pure negative 8, mixed (+/-) 26, blank 57. Any-positive cells = 215+26 = 241 (78.8% of 306, matching the text 79%); blank = 57 (18.6%, matching 18%); pure-negative = 8 (2.6%, matching 3% only if mixed cells are excluded from the negative count). Any-negative cells = 8+26 = 34 (11.1%). Positive entries = 241, negative entries = 34, ratio = 7.0882. Score sums: positive = 430, negative magnitude = 35, ratio = 12.2857. Text percentages alone: 79/3 = 26.3333. None of 26.3, 7.1 or 12.3 equals the claimed factor of 11, and the chapter gives no alternative definition that reconciles them.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Executive Summary says an assessment of 19 demand-side mitigation options against 18 constituents of well-being shows positive impacts outweighing negative ones by a factor of 11. The printed Figure 5.6 (p.523) contains 18 strategy rows and 17 well-being dimension columns, i.e. 306 cells, not 19 by 18. The body text (p.521) reports 79% positive, 18% neutral and only 3% negative effects; 79 divided by 3 is 26.3, not 11. Recounting every printed cell gives 249 non-blank cells: 215 purely positive, 8 purely negative, 26 mixed cells containing both a positive and a negative score, and 57 blank cells. The 79% and 18% figures are reproduced only by counting mixed cells solely as positive (241 of 306 cells have any positive score, 78.8%) and blank cells as neutral (57 of 306, 18.6%); the 3% figure is reproduced only by counting purely negative cells (8 of 306, 2.6%) and ignoring the negative scores inside mixed cells. Cells with any negative score are 34 of 306 (11.1%), not 3%. Counting score entries gives 241 positive against 34 negative (ratio 7.1), and summing the scores gives 430 positive against 35 negative in magnitude (ratio 12.3). No natural counting of the printed figure yields the headline factor of 11, and the chapter does not define the counting basis for that factor. The broad pattern that positive effects predominate remains, but the precise factor, the matrix size and the negative share as stated are not reproducible from Figure 5.6.
  - **Anchor (Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions (p.506), `text`, `parsed/paper.md`):**
    > Assessment of 19 demand-side mitigation options and 18 different constituents of well-being show that positive impacts on well-being outweigh negative ones by a factor of 11.
  - **Anchor (Chapter 5, section 5.2.3 (p.521), discussion of Figure 5.6, `text`, `parsed/paper.md`):**
    > 79% are positive, 18% are neutral (or not relevant or specified), and only 3% are negative (high confidence)
  - **Anchor (Chapter 5, Figure 5.6 caption (p.523), `text`, `parsed/paper.md`):**
    > Figure 5.6 | Two-way link between demand-side climate mitigation strategies and multiple dimensions of human well-being and SDGs
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified by recounting the printed Figure 5.6 matrix (parsed as table_74) cell by cell. The figure contains 18 strategy rows and 17 well-being dimension columns (306 cells), not the 19 by 18 (342 cells) stated in the Executive Summary. Of the 249 non-blank cells, 215 are purely positive, 8 purely negative, 26 mixed (containing both a positive and a negative score) and 57 blank. The text percentages (79% positive, 18% neutral, 3% negative) are reproduced only by counting mixed cells as positive regardless of their negative component (241/306 = 78.8% any-positive; 57/306 = 18.6% blank; 8/306 = 2.6% purely negative), while cells with any negative score are 34/306 = 11.1%, not 3%. Counting score entries gives 241 positive against 34 negative (ratio 7.1), summing scores gives 430 against 35 in magnitude (ratio 12.3), and 79/3 = 26.3; none yields the headline factor of 11, and the chapter defines no alternative counting basis for that factor. The broad pattern that positive effects predominate remains supported, but the precise factor, the matrix size and the negative share as stated are not reproducible from Figure 5.6 as printed.
  - **Anchor (Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions, `text`, `parsed/paper.md`):**
    > of 19 demand-side mitigation options and 18 different constituents
  - **Anchor (Chapter 5 Executive Summary, Social Aspects of Demand-side Mitigation Actions, `text`, `parsed/paper.md`):**
    > negative ones by a factor of 11. {5.2, 5.2.3, Figure 5.6}
  - **Anchor (Chapter 5, section 5.2.3, discussion of Figure 5.6, `text`, `parsed/paper.md`):**
    > not relevant or specified), and only 3% are negative (high confidence)
  - **Anchor (Chapter 5, Figure 5.6 caption, `text`, `parsed/paper.md`):**
    > Figure 5.6 | Two-way link between demand-side climate mitigation strategies and multiple dimensions of human well-being and SDGs. All demand-side mitigation strategies improve well-being in sum, though not
  - **Anchor (Chapter 5, Figure 5.6 first strategy row (parsed table_74), `table`, `parsed/tables/table_74.json`):**
    > Sufficiency (adequate floor space, etc.)

### [LOW] Table 5.6 gives diet and food-labelling references for congestion charges (`tkt_0caf947cfcee`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Table 5.6 (p.566), the row for getting people to walk more and drive or fly less lists congestion charges followed by Pearson-Stuttard et al. (2017) and Shangguan et al. (2019). The chapter's own reference list shows that the first study compares mass-media campaigns and price reductions aimed at fruit and vegetable intake, and the second is a meta-analysis of food labelling effects on diet behaviour. The same pair of references is used correctly in another row of the same table for point-of-purchase food labelling. Neither cited study is about congestion charging or transport pricing, so the evidence trail for that policy example is wrong. This is a localised referencing error in an illustrative table and does not change the chapter's wider conclusions about governance, trust, participation or policy sequencing.

**Evidence Anchors:**
- **Location:** Chapter 5, Table 5.6 (p.566), 'More walking, less car use, train rather air travel' row, Policy column (`table`, file `parsed/paper.md`)
> – Congestion charges (Pearson-Stuttard et al. 2017; Shangguan et al.
- **Location:** Chapter 5 References, Pearson-Stuttard et al. 2017 entry (`text`, file `parsed/paper.md`)
> Pearson-Stuttard, J. et al., 2017: Comparing effectiveness of mass media
- **Location:** Chapter 5 References, Shangguan et al. 2019 entry (`text`, file `parsed/paper.md`)
> Shangguan, S. et al., 2019: A Meta-Analysis of Food Labeling Effects on
- **Location:** Chapter 5, Table 5.6 (p.566), 'Shifting from meat to other protein' row, Perceived struggles column (`table`, file `parsed/paper.md`)
> labelling (Pearson-Stuttard et al. 2017; Shangguan et al. 2019)

**Math / Logic Trace:**

1) Table 5.6 attaches Pearson-Stuttard et al. (2017) and Shangguan et al. (2019) directly to 'Congestion charges'. 2) The reference-list titles printed in the same chapter are about mass-media campaigns and price reductions for fruit and vegetable intake, and about food labelling effects on consumer diet behaviour and industry practices; neither title concerns congestion, transport, walking, cycling or car use. 3) The same pair is correctly attached in the meat row of the same table to point-of-purchase labelling, showing the intended topic is food labelling/diet. 4) Therefore the congestion-charge cell cites studies that cannot support that transport-policy example. The standalone script hardcodes the cell text and both titles and confirms zero transport keywords in either title, while food/diet terms are present. Impact is minor: Table 5.6 is an examples table, congestion charges are discussed elsewhere in section 5.6.2.2 without these references, and no carbon-pricing, trust or sequencing conclusion in sections 5.5-5.6 depends on these two diet references.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 5.6 (p.566), the row for getting people to walk more and drive or fly less lists congestion charges followed by Pearson-Stuttard et al. (2017) and Shangguan et al. (2019). The chapter's own reference list shows that the first study compares mass-media campaigns and price reductions aimed at fruit and vegetable intake, and the second is a meta-analysis of food labelling effects on diet behaviour. The same pair of references is used correctly in another row of the same table for point-of-purchase food labelling. Neither cited study is about congestion charging or transport pricing, so the evidence trail for that policy example is wrong. This is a localised referencing error in an illustrative table and does not change the chapter's wider conclusions about governance, trust, participation or policy sequencing.
  - **Anchor (Chapter 5, Table 5.6 (p.566), 'More walking, less car use, train rather air travel' row, Policy column, `table`, `parsed/paper.md`):**
    > – Congestion charges (Pearson-Stuttard et al. 2017; Shangguan et al.
  - **Anchor (Chapter 5 References, Pearson-Stuttard et al. 2017 entry, `text`, `parsed/paper.md`):**
    > Pearson-Stuttard, J. et al., 2017: Comparing effectiveness of mass media
  - **Anchor (Chapter 5 References, Shangguan et al. 2019 entry, `text`, `parsed/paper.md`):**
    > Shangguan, S. et al., 2019: A Meta-Analysis of Food Labeling Effects on
  - **Anchor (Chapter 5, Table 5.6 (p.566), 'Shifting from meat to other protein' row, Perceived struggles column, `table`, `parsed/paper.md`):**
    > labelling (Pearson-Stuttard et al. 2017; Shangguan et al. 2019)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the paper text and Table 5.6 (parsed as table_87): the 'More walking, less car use, train rather air travel' row attaches Pearson-Stuttard et al. (2017) and Shangguan et al. (2019) directly to congestion charges. The chapter reference list shows Pearson-Stuttard et al. (2017) compares mass-media campaigns with price reductions targeting fruit and vegetable intake, and Shangguan et al. (2019) is a meta-analysis of food labeling effects on consumer diet behaviors. The same pair is used correctly in the meat/shift row for point-of-purchase labelling, and used in the surrounding text for information/nudging about health and well-being. I checked the surrounding discussion of congestion charges (which cites transport sources such as Gehl et al. 2011 and Sims et al. 2014, not these two diet studies), Table 5.6 footnotes (none listed), and the wider sections 5.5-5.6 governance discussion; no footnote, appendix, discussion passage, or alternative reading defends these citations as transport evidence. Neither title mentions congestion, transport, walking, cycling or car use, while both mention food/diet topics. This is therefore a genuine localised citation misplacement. Its impact remains minor as stated: Table 5.6 is an illustrative examples table and no main governance, trust, participation, sequencing or carbon-pricing conclusion in sections 5.5-5.6 depends on these two references for congestion charges.
  - **Anchor (Chapter 5, Table 5.6 (p.566), 'More walking, less car use, train rather air travel' row, Policy column, `table`, `parsed/paper.md`):**
    > – Congestion charges (Pearson-Stuttard et al. 2017; Shangguan et al.
  - **Anchor (Chapter 5 References, Pearson-Stuttard et al. 2017 entry, `text`, `parsed/paper.md`):**
    > Pearson-Stuttard, J. et al., 2017: Comparing effectiveness of mass media
  - **Anchor (Chapter 5 References, Shangguan et al. 2019 entry, `text`, `parsed/paper.md`):**
    > Shangguan, S. et al., 2019: A Meta-Analysis of Food Labeling Effects on
  - **Anchor (Chapter 5, Table 5.6 (p.566), 'Shifting from meat to other protein' row, Perceived struggles column, `table`, `parsed/paper.md`):**
    > labelling (Pearson-Stuttard et al. 2017; Shangguan et al. 2019)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [MEDIUM] Executive Summary puts the food potential on the stated-policy baseline, but Figure 5.7 uses a literature baseline for food (`tkt_b01a9852f27c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Executive Summary paragraph on provisioning systems says the technical potentials, compared with the 2050 projection of two scenarios consistent with policies announced by national governments until 2020, amount to 6.8 GtCO2 for buildings, 4.6 GtCO2 for land transport and 8.0 GtCO2-eq for food demand. Figure 5.7 instead says food potentials follow the 2050 food baseline presented in peer-reviewed literature, while the two-scenario mean baseline is stated for industry, land transport, aviation and shipping, and buildings. Food is the largest of the three potentials in that paragraph, so presenting it as sharing the other sectors' denominator makes the three numbers and the 40-70% range look directly comparable on a common baseline when the figure caption says they are not described that way for food.

**Evidence Anchors:**
- **Location:** Chapter 5 Executive Summary, Provisioning Systems (`text`)
> potentials compared to the 2050 emissions projection of two scenarios
- **Location:** Chapter 5 Executive Summary, Provisioning Systems (`text`)
> consistent with policies announced by national governments until 2020
- **Location:** Chapter 5 Executive Summary, Provisioning Systems (`text`)
> amount to 6.8 GtCO2 for building use and construction, 4.6 GtCO2 for
- **Location:** Chapter 5 Executive Summary, Provisioning Systems (`text`)
> land transport and 8.0 GtCO2-eq for food demand, and amount to
- **Location:** Chapter 5, Figure 5.7 caption, panel a (Nutrition) (`text`)
> in 2050 assessment is based on bottom-up studies and estimated following the 2050 baseline for the food sector presented in peer-reviewed literature (more information in
- **Location:** Chapter 5, Figure 5.7 caption, panel b description (`text`)
> SM.2). Baseline is provided by the sectoral mean GHG emissions in 2050 of the two scenarios consistent with policies announced by national governments until 2020. The

**Math / Logic Trace:**

Step 1: the Executive Summary sentence places buildings, land transport and food under one comparison ('compared to the 2050 emissions projection of two scenarios consistent with policies announced...'). Step 2: the Figure 5.7 caption assigns food a different denominator source ('2050 baseline for the food sector presented in peer-reviewed literature') and assigns the two-scenario mean baseline to the panel covering industry, land transport, aviation and shipping, and buildings. Step 3: the verification script recovers the implied food denominator from the chapter's own paired numbers in Section 5.3.1 (8.0 Gt at 44.2% = 18.10 Gt), confirming that a specific food baseline is being used and presented in the headline range, while its stated source conflicts between the summary and the figure caption. This does not by itself change the 8.0 Gt literature estimate, but it distorts comparability of the food potential with the building and land-transport potentials in Claim C1.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Executive Summary paragraph on provisioning systems says the technical potentials, compared with the 2050 projection of two scenarios consistent with policies announced by national governments until 2020, amount to 6.8 GtCO2 for buildings, 4.6 GtCO2 for land transport and 8.0 GtCO2-eq for food demand. Figure 5.7 instead says food potentials follow the 2050 food baseline presented in peer-reviewed literature, while the two-scenario mean baseline is stated for industry, land transport, aviation and shipping, and buildings. Food is the largest of the three potentials in that paragraph, so presenting it as sharing the other sectors' denominator makes the three numbers and the 40-70% range look directly comparable on a common baseline when the figure caption says they are not described that way for food.
  - **Anchor (Chapter 5 Executive Summary, Provisioning Systems, `text`):**
    > potentials compared to the 2050 emissions projection of two scenarios
  - **Anchor (Chapter 5 Executive Summary, Provisioning Systems, `text`):**
    > consistent with policies announced by national governments until 2020
  - **Anchor (Chapter 5 Executive Summary, Provisioning Systems, `text`):**
    > amount to 6.8 GtCO2 for building use and construction, 4.6 GtCO2 for
  - **Anchor (Chapter 5 Executive Summary, Provisioning Systems, `text`):**
    > land transport and 8.0 GtCO2-eq for food demand, and amount to
  - **Anchor (Chapter 5, Figure 5.7 caption, panel a (Nutrition), `text`):**
    > in 2050 assessment is based on bottom-up studies and estimated following the 2050 baseline for the food sector presented in peer-reviewed literature (more information in
  - **Anchor (Chapter 5, Figure 5.7 caption, panel b description, `text`):**
    > SM.2). Baseline is provided by the sectoral mean GHG emissions in 2050 of the two scenarios consistent with policies announced by national governments until 2020. The

### [LOW] Section 5.3.1 calls 28.7% and 44.2% sector cuts a majority of emissions (`tkt_3164be136686`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.3.1 says end-use strategies can help reduce the majority of emissions in all sectors, ranging from 28.7% in industry to 44.2% in food. Both of those cuts are less than half, so the blanket majority wording contradicts the numbers in the same sentence. Buildings at 66% and land transport at 66.75% are above half, but that does not make the claim true for all sectors. The paired percentages and Gt amounts themselves are retained in the chapter; the error is in the majority description of them.

**Evidence Anchors:**
- **Location:** Chapter 5, Section 5.3.1 (`text`)
> strategies can help reduce the majority of emissions, ranging from
- **Location:** Chapter 5, Section 5.3.1 (`text`)
> 28.7% (4.4 GtCO2) emission reductions in the industry sector, to 44.2%
- **Location:** Chapter 5, Section 5.3.1 (`text`)
> (8.0 GtCO2-eq) in the food sector, to 66.75% (4.6 GtCO2) emission
- **Location:** Chapter 5, Section 5.3.1 (`text`)
> reductions in the land transport sector, and 66% (6.8 GtCO2) in the

**Math / Logic Trace:**

A majority means more than 50%. Industry at 28.7% and food at 44.2% are both below 50%. The script also combines the four paired amounts printed in the sentence (4.4, 8.0, 4.6 and 6.8 Gt at 28.7%, 44.2%, 66.75% and 66%): the implied baselines sum to about 50.62 Gt and the combined cut is 47.01%, also below half. So neither the sector-by-sector reading nor the four-sector combined reading supports 'majority in all sectors' as written.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.3.1 says end-use strategies can help reduce the majority of emissions in all sectors, ranging from 28.7% in industry to 44.2% in food. Both of those cuts are less than half, so the blanket majority wording contradicts the numbers in the same sentence. Buildings at 66% and land transport at 66.75% are above half, but that does not make the claim true for all sectors. The paired percentages and Gt amounts themselves are retained in the chapter; the error is in the majority description of them.
  - **Anchor (Chapter 5, Section 5.3.1, `text`):**
    > strategies can help reduce the majority of emissions, ranging from
  - **Anchor (Chapter 5, Section 5.3.1, `text`):**
    > 28.7% (4.4 GtCO2) emission reductions in the industry sector, to 44.2%
  - **Anchor (Chapter 5, Section 5.3.1, `text`):**
    > (8.0 GtCO2-eq) in the food sector, to 66.75% (4.6 GtCO2) emission
  - **Anchor (Chapter 5, Section 5.3.1, `text`):**
    > reductions in the land transport sector, and 66% (6.8 GtCO2) in the

### [LOW] Resource-cascade percentages in Section 5.3.2 do not complement to 100% (`tkt_8c192e826872`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 5.3.2 gives whole-chain losses of 83% for water, 86% for energy and 87% for steel, which leave 17%, 14% and 13% respectively, but the next sentence says only 14% to 17% remains. Figure 5.9's caption correctly gives the low end as 13%. The same section also says 47% of steel inputs end up in purchased products and calls that a 57% loss; 100 minus 47 is 53, not 57. These are localized illustrative cascade errors in Section 5.3.2 and do not change the sector mitigation potentials in Claim C1.

**Evidence Anchors:**
- **Location:** Chapter 5, Section 5.3.2, Figure 5.9 discussion (`text`)
> delivery systems are substantial, ranging from 83% (water) to 86%
- **Location:** Chapter 5, Section 5.3.2, Figure 5.9 discussion (`text`)
> (energy) and 87% (steel) of primary resource inputs (TWI2050 2018).
- **Location:** Chapter 5, Section 5.3.2, Figure 5.9 discussion (`text`)
> In other words, only between 14 to 17% of the harnessed primary
- **Location:** Chapter 5, Figure 5.9 caption (`text`)
> aggregate efficiencies of service delivery chains is with 13–17% low. Source: TWI2050 (2018).
- **Location:** Chapter 5, Section 5.3.2, steel example (`text`)
> globally only 47% of primary iron ore extracted and recovered steel
- **Location:** Chapter 5, Section 5.3.2, steel example (`text`)
> scrap end up as steel in purchased products, (i.e., a loss of 57%)

**Math / Logic Trace:**

Complements to 100%: water 100-83=17, energy 100-86=14, steel 100-87=13, so the remaining range is 13-17%, not 14-17% (Figure 5.9 caption confirms 13-17%). Steel purchased-products example: if 47% remains, the loss is 100-47=53%, not the printed 57% (a 4 percentage-point arithmetic error). The script prints both calculations from the hardcoded printed percentages.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 5.3.2 gives whole-chain losses of 83% for water, 86% for energy and 87% for steel, which leave 17%, 14% and 13% respectively, but the next sentence says only 14% to 17% remains. Figure 5.9's caption correctly gives the low end as 13%. The same section also says 47% of steel inputs end up in purchased products and calls that a 57% loss; 100 minus 47 is 53, not 57. These are localized illustrative cascade errors in Section 5.3.2 and do not change the sector mitigation potentials in Claim C1.
  - **Anchor (Chapter 5, Section 5.3.2, Figure 5.9 discussion, `text`):**
    > delivery systems are substantial, ranging from 83% (water) to 86%
  - **Anchor (Chapter 5, Section 5.3.2, Figure 5.9 discussion, `text`):**
    > (energy) and 87% (steel) of primary resource inputs (TWI2050 2018).
  - **Anchor (Chapter 5, Section 5.3.2, Figure 5.9 discussion, `text`):**
    > In other words, only between 14 to 17% of the harnessed primary
  - **Anchor (Chapter 5, Figure 5.9 caption, `text`):**
    > aggregate efficiencies of service delivery chains is with 13–17% low. Source: TWI2050 (2018).
  - **Anchor (Chapter 5, Section 5.3.2, steel example, `text`):**
    > globally only 47% of primary iron ore extracted and recovered steel
  - **Anchor (Chapter 5, Section 5.3.2, steel example, `text`):**
    > scrap end up as steel in purchased products, (i.e., a loss of 57%)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
