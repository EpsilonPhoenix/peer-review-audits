# Audit Report: Interventions for preventing obesity in children

## Executive Summary

- **Paper ID:** `10_1002_14651858_cd001871_pub2_ce42edf20e`
- **Status:** `completed`
- **Authors:** Carolyn Summerbell, Elizabeth B. Waters, Laurel D. Edmunds, Sarah Kelly, Tamara J. Brown, Karen Jane Campbell
- **Year:** 2005
- **Venue:** Cochrane Database of Systematic Reviews
- **Discipline:** Health Sciences
- **DOI:** `10.1002/14651858.cd001871.pub2`
- **PMCID:** `PMC10896578`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Cochrane systematic review summary and commentary (random-effects/inverse-variance meta-analysis of 37 controlled studies out of 55 included studies, stratified by age group 0-5, 6-12, and 13-18 years)
- **Generated At:** 2026-12-28 22:14:34 UTC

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

- **`C1`** [Abstract MAIN RESULTS and COMMENTS]: The Cochrane review includes 55 studies (36 newly added), and the meta-analysis includes 37 studies covering 27,946 children across age groups 0-5, 6-12, and 13-18 years (whereas the Comments section states 37 studies in the review and 27,496 children aged 6 to 12 years).
  > This review includes 55 studies (an additional 36 studies found for this update). The majority of studies targeted children aged v 6-12 years. The meta-analysis included 37 studies of 27,946 children
- **`C2`** [Abstract MAIN RESULTS]: Overall, intervention-group children had a reported 'standardised mean difference' in adiposity of -0.15 kg/m2 (95% CI: -0.21 to -0.09), with high heterogeneity (I2 = 82%).
  > Overall, children in the intervention group had a standardised mean difference in adiposity (measured as BMI or zBMI) of -0.15kg/m2 (95% confidence interval (CI): -0.21 to -0.09).
- **`C3`** [Abstract MAIN RESULTS]: Age-subgroup effects were -0.26 kg/m2 (95% CI -0.53 to 0.00) for ages 0-5, -0.15 kg/m2 (95% CI -0.23 to -0.08) for ages 6-12, and -0.09 kg/m2 (95% CI -0.20 to 0.03) for ages 13-18.
  > Intervention effects by age subgroups were -0.26kg/m2 (95% CI -0.53 to 0.00) (0- 5 years), - 0.15 kg/m2 (95% CI -0.23 to -0.08) (6-12 years), and -0.09 kg/m2 (95% CI -0.20 to 0.03) (13-18 years).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 2)

### [MEDIUM] Comments section transposes sample size (27,496 vs 27,946), misstates total included studies (37 vs 55), and misstates age scope (`tkt_7baa86886cd9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Comparing the Abstract (MAIN RESULTS) with the accompanying COMMENTS section reveals three factual discrepancies on the same sample description: (1) digit transposition in the total sample size (27,496 in Comments vs 27,946 in Abstract, a difference of 450 children); (2) conflation of the meta-analysis subset (37 studies) with the full review total (55 studies); and (3) misstating the entire meta-analysis sample as 'aged 6 to 12 years' when the Abstract reports age subgroups 0–5, 6–12, and 13–18 years.

**Evidence Anchors:**
- **Location:** Abstract, MAIN RESULTS (`text`, file `parsed/paper.md`)
> This review includes 55 studies (an additional 36 studies found for this update). The majority of studies targeted children aged v 6-12 years. The meta-analysis included 37 studies of 27,946 children
- **Location:** COMMENTS (`text`, file `parsed/paper.md`)
> The authors included 37 studies in the review, corresponding to 27,496 children aged 6 to 12 years

**Math / Logic Trace:**

27,946 - 27,496 = 450 (digit transposition of '94' -> '49'). Total review studies = 55 vs meta-analysis subset = 37 (difference = 18 studies). Age scope in Abstract covers 0–5, 6–12, and 13–18 years, not exclusively 6–12 years.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "print(27946-27496, 55-37)"
```
- **Observed Summary:** 450 18

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Comparing the Abstract (MAIN RESULTS) with the accompanying COMMENTS section reveals three factual discrepancies on the same sample description: (1) digit transposition in the total sample size (27,496 in Comments vs 27,946 in Abstract, a difference of 450 children); (2) conflation of the meta-analysis subset (37 studies) with the full review total (55 studies); and (3) misstating the entire meta-analysis sample as 'aged 6 to 12 years' when the Abstract reports age subgroups 0–5, 6–12, and 13–18 years.
  - **Anchor (Abstract, MAIN RESULTS, `text`, `parsed/paper.md`):**
    > This review includes 55 studies (an additional 36 studies found for this update). The majority of studies targeted children aged v 6-12 years. The meta-analysis included 37 studies of 27,946 children
  - **Anchor (COMMENTS, `text`, `parsed/paper.md`):**
    > The authors included 37 studies in the review, corresponding to 27,496 children aged 6 to 12 years
  - **Verification Command (`analysis`):** `python3 -c "print(27946-27496, 55-37)"` (exit `0` — 450 18)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim: Abstract reports 55 included studies and 37 meta-analyzed studies of 27,946 children across ages 0–5, 6–12, and 13–18, whereas COMMENTS reports '37 studies in the review, corresponding to 27,496 children aged 6 to 12 years'—a 450-child digit transposition, 18-study conflation, and inaccurate age scope.
  - **Verification Command (`analysis`):** `python3 -c "print(27946-27496, 55-37)"` (exit `0` — 450 18)

### [MEDIUM] Physical units (kg/m2) erroneously attached to standardised mean difference (SMD) effect estimates (`tkt_b7c114051d2d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Abstract MAIN RESULTS states that 'children in the intervention group had a standardised mean difference in adiposity (measured as BMI or zBMI) of -0.15kg/m2 (95% confidence interval (CI): -0.21 to -0.09)' and likewise attaches 'kg/m2' to all three age-subgroup estimates (-0.26, -0.15, -0.09). Because BMI is measured in kg/m2 and zBMI is measured in SD units, pooling them via a standardised mean difference (SMD) yields a dimensionless effect size in SD units—attaching kg/m2 is a unit error that obscures the magnitude and clinical interpretability of the pooled effect.

**Evidence Anchors:**
- **Location:** Abstract, MAIN RESULTS (`text`, file `parsed/paper.md`)
> Overall, children in the intervention group had a standardised mean difference in adiposity (measured as BMI or zBMI) of -0.15kg/m2 (95% confidence interval (CI): -0.21 to -0.09).
- **Location:** Abstract, MAIN RESULTS (`text`, file `parsed/paper.md`)
> Intervention effects by age subgroups were -0.26kg/m2 (95% CI -0.53 to 0.00) (0- 5 years), - 0.15 kg/m2 (95% CI -0.23 to -0.08) (6-12 years), and -0.09 kg/m2 (95% CI -0.20 to 0.03) (13-18 years).

**Math / Logic Trace:**

SMD = (mean_intervention - mean_control) / SD_pooled. Numerator and denominator share the same unit (kg/m2 for BMI, or dimensionless SD for zBMI), so units cancel identically: [kg/m2] / [kg/m2] = 1 (dimensionless). Reporting SMD in kg/m2 is dimensionally inconsistent.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Abstract MAIN RESULTS states that 'children in the intervention group had a standardised mean difference in adiposity (measured as BMI or zBMI) of -0.15kg/m2 (95% confidence interval (CI): -0.21 to -0.09)' and likewise attaches 'kg/m2' to all three age-subgroup estimates (-0.26, -0.15, -0.09). Because BMI is measured in kg/m2 and zBMI is measured in SD units, pooling them via a standardised mean difference (SMD) yields a dimensionless effect size in SD units—attaching kg/m2 is a unit error that obscures the magnitude and clinical interpretability of the pooled effect.
  - **Anchor (Abstract, MAIN RESULTS, `text`, `parsed/paper.md`):**
    > Overall, children in the intervention group had a standardised mean difference in adiposity (measured as BMI or zBMI) of -0.15kg/m2 (95% confidence interval (CI): -0.21 to -0.09).
  - **Anchor (Abstract, MAIN RESULTS, `text`, `parsed/paper.md`):**
    > Intervention effects by age subgroups were -0.26kg/m2 (95% CI -0.53 to 0.00) (0- 5 years), - 0.15 kg/m2 (95% CI -0.23 to -0.08) (6-12 years), and -0.09 kg/m2 (95% CI -0.20 to 0.03) (13-18 years).
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim: Abstract labels the pooled and subgroup estimates as 'standardised mean difference in adiposity (measured as BMI or zBMI)' while attaching 'kg/m2' units to every value (-0.15, -0.26, -0.15, -0.09). A standardised mean difference is dimensionless (SD units), so attaching kg/m2 is a genuine reporting/unit error.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
