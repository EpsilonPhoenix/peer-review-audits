# Audit Report: Developing risk prediction models for type 2 diabetes: a systematic review of methodology and reporting

## Executive Summary

- **Paper ID:** `10_1186_1741_7015_9_103_b22ca624fa`
- **Status:** `completed`
- **Authors:** Gary S. Collins, Susan Mallett, Omar Omar, Ly‐Mee Yu
- **Year:** 2011
- **Venue:** BMC Medicine
- **Discipline:** Physical Sciences
- **DOI:** `10.1186/1741-7015-9-103`
- **PMCID:** `PMC3180398`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic methodological review of 39 studies (43 multivariable risk prediction models) for prevalent or incident type 2 diabetes identified in PubMed and EMBASE before May 2011
- **Generated At:** 2026-12-28 22:19:17 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract and Results (sec9)] (Tables: t1, t2, t3): Thirty-nine studies comprising 43 risk prediction models were included: 17 (44%) incident, 15 (38%) prevalent/undiagnosed; by geography: 8 USA, 13 Europe, 13 Asia, 2 Africa, 1 Australia, 1 Brazil.
  > Thirty-nine studies comprising 43 risk prediction models were included.
- **`C2`** [Abstract, Results (sec12), and Discussion (sec20)]: Events per variable (EPV) was <10 in 9 studies (23% in Abstract) / 9 models (21% in Results) and could not be calculated in 14 studies/models (33% in Discussion).
  > The number of events per variable could not be calculated for 14 models. Nine risk prediction models (21%) were developed in which the number of events per variable was < 10.
- **`C3`** [Results (sec15), Table 4, and Discussion (sec20)] (Tables: t4): Automated variable selection (stepwise, forward, backward) was reported in 22 studies (56%) in Results, 20 studies (51%) in Table 4, and 50% in Discussion.
  > Twenty-two studies (56%) reported using automated variable selection (forward selection, backward elimination and stepwise) procedures to derive the final multivariable model (Table 4).
- **`C4`** [Abstract and Results (sec15)] (Tables: t4): Univariate screening was used in 8 studies (21%), while predictor selection was unclear in 10 studies (26%) in the Abstract vs 9 studies (23%) in Results.
  > A method, not recommended to select risk predictors for inclusion in the multivariate model, using statistical significance from univariate screening was carried out in eight studies (21%), whilst the selection procedure was unclear in ten studies (26%).
- **`C5`** [Results (sec17) and Table 5] (Tables: t5): All 39 studies reported C-statistics: 31 (79%) on development data and 13 (33%) on internal validation data in Results, vs 30 (77%) apparent and 15 (38%) internal validation in Table 5.
  > All studies reported C-statistics, with 31 studies (79%) reporting C-statistics on the data used to derive the model

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_7f39c6c1a92d` | `sample_drift` | `HIGH` | sec:sec11 | max_N=38 | min_analysis_N=10 (-28, -73.7%) | Unexplained sample size drop from 38 (sec:sec11) to 10 (sec:sec11): drop of 28 observations (73.7%) with no nearby exclusion/attrition explanation. (`n = 38 (sec:sec11) -> n = 10 (sec:sec11)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Automated variable selection reported as 22 (56%) in Results, 20 (51%) in Table 4, and 50% in Discussion (`tkt_571026c5d438`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results (Model building), the authors report that 22 of 39 studies (56%) used automated variable selection (9 backward + 7 forward + 6 stepwise = 22). However, Table 4 (cited in the very same sentence) reports 20 studies (51%) for 'Stepwise, forward selection, backward elimination', and the Discussion cites '50% in our review'. These three figures cannot all be true of the same 39-study denominator.

**Evidence Anchors:**
- **Location:** Results, Model building (sec15) (`text`, file `parsed/paper.md`)
> Twenty-two studies (56%) reported using automated variable selection (forward selection, backward elimination and stepwise) procedures to derive the final multivariable model (Table 4).
- **Location:** Table 4, Stepwise, forward selection, backward elimination (`table`, file `parsed/tables/t4.json`)
> 20 (51%)
- **Location:** Discussion, Main findings (sec20) (`text`, file `parsed/paper.md`)
> (50% in our review).

**Math / Logic Trace:**

Results lists 9 (backward) + 7 (forward) + 6 (stepwise) = 22 studies; 22/39 = 56.4% (reported 56%). Table 4 reports 20 studies; 20/39 = 51.3% (reported 51%). Discussion states 50%. Three conflicting values for the same metric across Table 4, Results, and Discussion.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 -c "print(9+7+6, round(22/39*100,1), round(20/39*100,1))"
```
- **Observed Summary:** 22 56.4 51.3

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results (Model building), the authors report that 22 of 39 studies (56%) used automated variable selection (9 backward + 7 forward + 6 stepwise = 22). However, Table 4 (cited in the very same sentence) reports 20 studies (51%) for 'Stepwise, forward selection, backward elimination', and the Discussion cites '50% in our review'. These three figures cannot all be true of the same 39-study denominator.
  - **Anchor (Results, Model building (sec15), `text`, `parsed/paper.md`):**
    > Twenty-two studies (56%) reported using automated variable selection (forward selection, backward elimination and stepwise) procedures to derive the final multivariable model (Table 4).
  - **Anchor (Table 4, Stepwise, forward selection, backward elimination, `table`, `parsed/tables/t4.json`):**
    > 20 (51%)
  - **Anchor (Discussion, Main findings (sec20), `text`, `parsed/paper.md`):**
    > (50% in our review).
  - **Verification Command (`analysis`):** `python3 -c "print(9+7+6, round(22/39*100,1), round(20/39*100,1))"` (exit `0` — 22 56.4 51.3)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified across Results (9+7+6 = 22 studies, 56%), Table 4 (20 studies, 51%), and Discussion (50%). Clear three-way internal inconsistency for the same metric.
  - **Verification Command (`analysis`):** `python3 -c "print(9+7+6, round(22/39*100,1), round(20/39*100,1))"` (exit `0` — 22 56.4 51.3)

### [MEDIUM] Apparent and internal validation counts disagree between Table 5 and Results text (`tkt_89c2a9922b33`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Results (Model performance), the paper cites Table 5 and states that 31 studies (79%) reported C-statistics on derivation data (apparent validation) and 13 studies (33%) calculated C-statistics on an internal validation data set. Table 5 reports 30 (77%) for Apparent validation and 15 (38%) for Internal validation.

**Evidence Anchors:**
- **Location:** Results, Model performance (sec17) (`text`, file `parsed/paper.md`)
> All studies reported C-statistics, with 31 studies (79%) reporting C-statistics on the data used to derive the model
- **Location:** Results, Model performance (sec17) (`text`, file `parsed/paper.md`)
> 13 studies (33%) calculating C-statistics on an internal validation data set
- **Location:** Table 5, Apparent (`table`, file `parsed/tables/t5.json`)
> 30 (77%)
- **Location:** Table 5, Internal (`table`, file `parsed/tables/t5.json`)
> 15 (38%)

**Math / Logic Trace:**

Apparent validation: Results=31 (31/39=79.5%) vs Table 5=30 (30/39=76.9%). Internal validation: Results=13 (13/39=33.3%) vs Table 5=15 (15/39=38.5%). Differences of 1 study (2 pp) and 2 studies (5 pp).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Results (Model performance), the paper cites Table 5 and states that 31 studies (79%) reported C-statistics on derivation data (apparent validation) and 13 studies (33%) calculated C-statistics on an internal validation data set. Table 5 reports 30 (77%) for Apparent validation and 15 (38%) for Internal validation.
  - **Anchor (Results, Model performance (sec17), `text`, `parsed/paper.md`):**
    > All studies reported C-statistics, with 31 studies (79%) reporting C-statistics on the data used to derive the model
  - **Anchor (Results, Model performance (sec17), `text`, `parsed/paper.md`):**
    > 13 studies (33%) calculating C-statistics on an internal validation data set
  - **Anchor (Table 5, Apparent, `table`, `parsed/tables/t5.json`):**
    > 30 (77%)
  - **Anchor (Table 5, Internal, `table`, `parsed/tables/t5.json`):**
    > 15 (38%)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified verbatim: Results (sec17) states 31 (79%) apparent and 13 (33%) internal validation studies, whereas Table 5 states 30 (77%) apparent and 15 (38%) internal validation studies.

### [LOW] Internal count and denominator mismatches across Abstract, Results, and Discussion (`tkt_2bdc43d5f0db`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Multiple minor count and denominator inconsistencies appear in the text: (1) Abstract reports 'ten studies (26%)' with unclear predictor selection, while Results reports 'nine studies (23%)' with 9 citations; (2) Results geography counts sum to 38 instead of 39 (8 USA + 13 Europe + 13 Asia + 2 Africa + 1 Australia + 1 Brazil = 38), with Europe and Asia each listing 12 citations; (3) Results states candidate predictors were unclear in 'seven studies' but cites 8 references [27,31,37,47,48,52,54,60]; (4) Results cites 16 refs for 'Seventeen studies' (incident) and 13 refs for 'fifteen' (undiagnosed); and (5) EPV <10 is reported as '9 studies (23%)' in Abstract, '9 risk prediction models (21%)' in Results, and '21%' of 'studies' in Discussion.

**Evidence Anchors:**
- **Location:** Abstract (`text`, file `parsed/paper.md`)
> whilst the selection procedure was unclear in ten studies (26%).
- **Location:** Results, Model building (sec15) (`text`, file `parsed/paper.md`)
> whilst it was unclear how the risk predictors were reduced prior to development of the multivariable model in nine studies (23%) [23,29,31,35,37,47,48,55,58].
- **Location:** Results, Number of risk predictors (sec11) (`text`, file `parsed/paper.md`)
> The number of candidate risk predictors was not reported or was unclear in seven studies [27,31,37,47,48,52,54,60].
- **Location:** Discussion, Main findings (sec20) (`text`, file `parsed/paper.md`)
> Of the studies included in this review, 21% had fewer than 10 EPV, whilst there was insufficient detail reported for an EPV to be calculated in 33% of the risk prediction models.

**Math / Logic Trace:**

Geography: 8+13+13+2+1+1 = 38 != 39. Unclear selection: Abstract=10 (25.6%) vs Results=9 (23.1%). Unclear candidate predictors: 8 refs != 7. EPV <10: 9/39=23.1% (studies) vs 9/43=20.9% (models); Discussion mixes 'studies' label with 21% model-level percentage.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Multiple minor count and denominator inconsistencies appear in the text: (1) Abstract reports 'ten studies (26%)' with unclear predictor selection, while Results reports 'nine studies (23%)' with 9 citations; (2) Results geography counts sum to 38 instead of 39 (8 USA + 13 Europe + 13 Asia + 2 Africa + 1 Australia + 1 Brazil = 38), with Europe and Asia each listing 12 citations; (3) Results states candidate predictors were unclear in 'seven studies' but cites 8 references [27,31,37,47,48,52,54,60]; (4) Results cites 16 refs for 'Seventeen studies' (incident) and 13 refs for 'fifteen' (undiagnosed); and (5) EPV <10 is reported as '9 studies (23%)' in Abstract, '9 risk prediction models (21%)' in Results, and '21%' of 'studies' in Discussion.
  - **Anchor (Abstract, `text`, `parsed/paper.md`):**
    > whilst the selection procedure was unclear in ten studies (26%).
  - **Anchor (Results, Model building (sec15), `text`, `parsed/paper.md`):**
    > whilst it was unclear how the risk predictors were reduced prior to development of the multivariable model in nine studies (23%) [23,29,31,35,37,47,48,55,58].
  - **Anchor (Results, Number of risk predictors (sec11), `text`, `parsed/paper.md`):**
    > The number of candidate risk predictors was not reported or was unclear in seven studies [27,31,37,47,48,52,54,60].
  - **Anchor (Discussion, Main findings (sec20), `text`, `parsed/paper.md`):**
    > Of the studies included in this review, 21% had fewer than 10 EPV, whilst there was insufficient detail reported for an EPV to be calculated in 33% of the risk prediction models.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: Abstract (10/26%) vs Results (9/23%) on unclear predictor selection; geography sum 8+13+13+2+1+1 = 38 != 39; 'seven studies' with 8 citations [27,31,37,47,48,52,54,60]; EPV <10 mixes 'studies' label with 21% (9/43 models) denominator.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
