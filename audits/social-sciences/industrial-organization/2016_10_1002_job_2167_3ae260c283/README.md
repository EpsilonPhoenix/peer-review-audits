# Audit Report: Building work engagement: A systematic review and meta‐analysis investigating the effectiveness of work engagement interventions

## Executive Summary

- **Paper ID:** `10_1002_job_2167_3ae260c283`
- **Status:** `completed`
- **Authors:** Caroline Knight, Malcolm G. Patterson, Jeremy Dawson
- **Year:** 2016
- **Venue:** Journal of Organizational Behavior
- **Discipline:** Social Sciences
- **DOI:** `10.1002/job.2167`
- **PMCID:** `PMC5516176`
- **Paper Type:** `meta_analysis`
- **Identification Strategy:** Random-effects meta-analysis (Hedges' g) of 20 controlled work engagement intervention studies (14 measuring overall work engagement, N=3692) with Q-test moderator analyses and trim-and-fill publication bias checks
- **Generated At:** 2026-12-28 22:14:04 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 4 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 4 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Results - Overall effectiveness (sec:job2167_sec_0011), Table 2] (Tables: job2167_tbl_0002): Controlled work engagement interventions have a small, positive, statistically significant overall effect on work engagement (g=0.29, 95% CI 0.12-0.46) and larger effects on vigour (g=0.95), dedication (g=0.75), and absorption (g=0.78), with high heterogeneity (I2=76.72%-93.13%).
  > The meta‐analysis revealed a small, positive, but reliable effect on work engagement (Hedges g = 0.29, 95%‐CI = 0.12–0.46), vigour (Hedges g = 0.95, 95%‐CI = 0.49–1.41), dedication (Hedges g = 0.75, 95%‐CI = 0.36–1.14) and absorption (Hedges g = 0.78, 95%‐CI = 0.33–1.22, Table 2).
- **`C2`** [Results - Overall effectiveness (sec:job2167_sec_0011), Table 3] (Tables: job2167_tbl_0003): Post-intervention (T2) versus follow-up (T3) subgroup analyses yield mixed sustainability patterns across overall work engagement and sub-components, and meta-regression finds no significant moderation by follow-up duration.
  > The sustainability of these effects is unclear, with work engagement and vigour demonstrating larger effects immediately post‐intervention than at follow‐up, and dedication and absorption demonstrating the opposite (Table 3).
- **`C3`** [Results - Intervention type as a moderator (sec:job2167_sec_0012), Table 4] (Tables: job2167_tbl_0004): Intervention type is not a significant moderator (Q(3)=3.18, p=0.36); intervention style is significant (Q(3)=10.89, p=0.01) but drops to borderline after removing the single individual study (reported Q(3)=4.641, p=0.10); organisation type is non-significant (Q(2)=1.76, p=0.42).
  > This reduced the significance to borderline, Q(3) = 4.641, p = 0.10.
- **`C4`** [Results - Intervention type as a moderator (sec:job2167_sec_0012)]: Publication bias checks yield Rosenthal's Fail-Safe N = 127 and Trim-and-Fill imputing 3 studies (adjusted g=0.40, 95% CI 0.22-0.57), while Cochrane Risk of Bias rates all included studies at high risk of bias.
  > However, the quality assessment using The Cochrane Collaboration's (2011) ‘Risk of Bias’ tool revealed all studies to be at high risk of bias.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 4)

### [HIGH] Table 4 Public organisation row has impossible p-value (0.90) and asymmetric 95% CI (-0.03 to 0.38) (`tkt_897b258f915d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 4 (Type of organisation: Public, k=4), the paper reports g=0.12, SE=0.10, 95% CI=-0.03 to 0.38, and p=0.90. From g=0.12 and SE=0.10, z=1.20 gives a two-tailed p=0.230 (not 0.90) and a symmetric 95% CI of [-0.08, 0.32]. Conversely, the CI [-0.03, 0.38] has midpoint 0.175 and half-width 0.205 (implied SE=0.105), corresponding to p=0.094 (likely transposed as 0.90 alongside a misreported point estimate).

**Evidence Anchors:**
- **Location:** Table 4, Public row (`table`, file `parsed/tables/job2167_tbl_0004.json`)
> Public | 4 | 549 | 676 | 0.12 | 0.10 | −0.03–0.38 | 0.90 | 8.41 | 3 | 0.04 | 64.31

**Math / Logic Trace:**

z = g/SE = 0.12/0.10 = 1.20 -> two-tailed p = 2*norm.sf(1.20) = 0.2301 (not 0.90), and 95% CI = 0.12 +/- 1.96*0.10 = [-0.076, 0.316] (not [-0.03, 0.38]). Meanwhile, CI [-0.03, 0.38] has midpoint 0.175 and implied SE = 0.205/1.96 = 0.1046, giving p = 2*norm.sf(0.175/0.1046) = 0.0943 (~0.09).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 4 (Type of organisation: Public, k=4), the paper reports g=0.12, SE=0.10, 95% CI=-0.03 to 0.38, and p=0.90. From g=0.12 and SE=0.10, z=1.20 gives a two-tailed p=0.230 (not 0.90) and a symmetric 95% CI of [-0.08, 0.32]. Conversely, the CI [-0.03, 0.38] has midpoint 0.175 and half-width 0.205 (implied SE=0.105), corresponding to p=0.094 (likely transposed as 0.90 alongside a misreported point estimate).
  - **Anchor (Table 4, Public row, `table`, `parsed/tables/job2167_tbl_0004.json`):**
    > Public | 4 | 549 | 676 | 0.12 | 0.10 | −0.03–0.38 | 0.90 | 8.41 | 3 | 0.04 | 64.31
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Table 4. For Public organisation (k=4), g=0.12 and SE=0.10 yield z=1.20, p=0.2301, and symmetric 95% CI=[-0.08, 0.32], contradicting reported p=0.90 and CI=[-0.03, 0.38] (which implies midpoint 0.175, SE=0.105, p=0.094).

### [MEDIUM] Table 3 contains two asymmetric 95% CIs (Absorption T3, Work engagement T2) and duplicated Q=55.84 across k=14 vs k=12 (`tkt_991f67f2ed22`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3, two reported 95% confidence intervals are incompatible with their own point estimates and standard errors: Absorption T3 (g=0.67, SE=0.33) reports [0.19, 1.33] instead of [0.02, 1.32] (lower bound off by 0.17), and Work engagement T2 (g=0.31, SE=0.10) reports [0.12, 0.45] instead of [0.11, 0.51] (upper bound off by 0.06). Additionally, Work engagement T2 (k=12, N=2860) reports Q=55.84, identical to two decimal places to the overall Table 2 Work engagement statistic (k=14, N=3692).

**Evidence Anchors:**
- **Location:** Table 3, Absorption T3 row (`table`, file `parsed/tables/job2167_tbl_0003.json`)
> T3b | 4 | 276 | 257 | 0.67 | 0.33 | 0.19–1.33 | 0.04 | 30.33 | 3 | 0.00 | 90.11
- **Location:** Table 3, Work engagement T2 row (`table`, file `parsed/tables/job2167_tbl_0003.json`)
> T2g | 12 | 1343 | 1517 | 0.31 | 0.10 | 0.12–0.45 | 0.00 | 55.84 | 11 | 0.00 | 80.30
- **Location:** Table 2, Work engagement row (`table`, file `parsed/tables/job2167_tbl_0002.json`)
> Work engagementd | 14 | 1758 | 1934 | 0.29 | 0.09 | 0.12–0.46 | 0.00 | 55.84 | 13 | 0.00 | 76.72

**Math / Logic Trace:**

Symmetric Wald 95% CI = g +/- 1.96*SE. Absorption T3: 0.67 +/- 1.96*0.33 = [0.023, 1.317] vs reported [0.19, 1.33] (lower bound off by +0.167). Work engagement T2: 0.31 +/- 1.96*0.10 = [0.114, 0.506] vs reported [0.12, 0.45] (upper bound off by -0.056). Table 2 (k=14) and Table 3 T2 (k=12) also both report Q=55.84 identically.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3, two reported 95% confidence intervals are incompatible with their own point estimates and standard errors: Absorption T3 (g=0.67, SE=0.33) reports [0.19, 1.33] instead of [0.02, 1.32] (lower bound off by 0.17), and Work engagement T2 (g=0.31, SE=0.10) reports [0.12, 0.45] instead of [0.11, 0.51] (upper bound off by 0.06). Additionally, Work engagement T2 (k=12, N=2860) reports Q=55.84, identical to two decimal places to the overall Table 2 Work engagement statistic (k=14, N=3692).
  - **Anchor (Table 3, Absorption T3 row, `table`, `parsed/tables/job2167_tbl_0003.json`):**
    > T3b | 4 | 276 | 257 | 0.67 | 0.33 | 0.19–1.33 | 0.04 | 30.33 | 3 | 0.00 | 90.11
  - **Anchor (Table 3, Work engagement T2 row, `table`, `parsed/tables/job2167_tbl_0003.json`):**
    > T2g | 12 | 1343 | 1517 | 0.31 | 0.10 | 0.12–0.45 | 0.00 | 55.84 | 11 | 0.00 | 80.30
  - **Anchor (Table 2, Work engagement row, `table`, `parsed/tables/job2167_tbl_0002.json`):**
    > Work engagementd | 14 | 1758 | 1934 | 0.29 | 0.09 | 0.12–0.46 | 0.00 | 55.84 | 13 | 0.00 | 76.72
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Tables 2 and 3. Absorption T3 (g=0.67, SE=0.33) gives Wald 95% CI [0.02, 1.32] vs reported [0.19, 1.33]; Work engagement T2 (g=0.31, SE=0.10) gives [0.11, 0.51] vs reported [0.12, 0.45]; and Q=55.84 is duplicated identically across Table 2 (k=14) and Table 3 T2 (k=12).

### [MEDIUM] Results text undercounts k by 1 for all three engagement sub-components compared to Table 2 (`tkt_fb5d006162a1`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Results Demographics section states that 10 studies measured vigour (N=1501), 9 measured dedication (N=946), and 6 measured absorption (N=732). Table 2 lists the exact same total sample sizes (1501, 946, 732) but with k=11, k=10, and k=7 studies respectively—and its footnotes enumerate 11, 10, and 7 studies.

**Evidence Anchors:**
- **Location:** Results - Demographics (`text`, file `parsed/paper.md`)
> Ten measured vigour (N = 1501), nine measured dedication (N = 946) and six measured absorption (N = 732).
- **Location:** Table 2, Absorption row (`table`, file `parsed/tables/job2167_tbl_0002.json`)
> Absorptiona | 7 | 360 | 372 | 0.78 | 0.23 | 0.33–1.22 | 0.00 | 43.45 | 6 | 0.00 | 86.19
- **Location:** Table 2, Dedication row (`table`, file `parsed/tables/job2167_tbl_0002.json`)
> Dedicationb | 10 | 458 | 488 | 0.75 | 0.20 | 0.36–1.14 | 0.00 | 62.52 | 9 | 0.00 | 85.60
- **Location:** Table 2, Vigour row (`table`, file `parsed/tables/job2167_tbl_0002.json`)
> Vigourc | 11 | 708 | 793 | 0.95 | 0.23 | 0.49–1.41 | 0.00 | 145.64 | 10 | 0.00 | 93.13

**Math / Logic Trace:**

Vigour: 708 + 793 = 1501 (Table 2 k=11 vs text 10). Dedication: 458 + 488 = 946 (Table 2 k=10 vs text 9). Absorption: 360 + 372 = 732 (Table 2 k=7 vs text 6). Every sub-component is off by 1 study between prose and table.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Results Demographics section states that 10 studies measured vigour (N=1501), 9 measured dedication (N=946), and 6 measured absorption (N=732). Table 2 lists the exact same total sample sizes (1501, 946, 732) but with k=11, k=10, and k=7 studies respectively—and its footnotes enumerate 11, 10, and 7 studies.
  - **Anchor (Results - Demographics, `text`, `parsed/paper.md`):**
    > Ten measured vigour (N = 1501), nine measured dedication (N = 946) and six measured absorption (N = 732).
  - **Anchor (Table 2, Absorption row, `table`, `parsed/tables/job2167_tbl_0002.json`):**
    > Absorptiona | 7 | 360 | 372 | 0.78 | 0.23 | 0.33–1.22 | 0.00 | 43.45 | 6 | 0.00 | 86.19
  - **Anchor (Table 2, Dedication row, `table`, `parsed/tables/job2167_tbl_0002.json`):**
    > Dedicationb | 10 | 458 | 488 | 0.75 | 0.20 | 0.36–1.14 | 0.00 | 62.52 | 9 | 0.00 | 85.60
  - **Anchor (Table 2, Vigour row, `table`, `parsed/tables/job2167_tbl_0002.json`):**
    > Vigourc | 11 | 708 | 793 | 0.95 | 0.23 | 0.49–1.41 | 0.00 | 145.64 | 10 | 0.00 | 93.13
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Results Demographics and Table 2 footnotes. Both give identical total N (1501, 946, 732), while prose states k=10, 9, 6 and Table 2 lists and enumerates k=11, 10, 7.

### [LOW] Intervention style sensitivity analysis reports Q(3)=4.641, p=0.10 instead of Q(2)=4.641, p=0.10 (`tkt_a872fd3b8dde`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `statcheck_decision_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** After removing the single-study 'individual' category from the 4-group intervention style moderator test, only 3 groups remain, so the between-group Q-test has df = 3 - 1 = 2 (not 3). Computing chi2.sf(4.641, df=2) gives p=0.0982 (rounding to 0.10), whereas df=3 would give p=0.2001.

**Evidence Anchors:**
- **Location:** Results - Intervention type as a moderator (`text`, file `parsed/paper.md`)
> This reduced the significance to borderline, Q(3) = 4.641, p = 0.10.

**Math / Logic Trace:**

Removing 1 of 4 categories leaves 3 categories, so df = 3 - 1 = 2. For Q = 4.641: chi2.sf(4.641, 2) = 0.0982 (~0.10), matching the reported p-value; chi2.sf(4.641, 3) = 0.2001 (~0.20).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** After removing the single-study 'individual' category from the 4-group intervention style moderator test, only 3 groups remain, so the between-group Q-test has df = 3 - 1 = 2 (not 3). Computing chi2.sf(4.641, df=2) gives p=0.0982 (rounding to 0.10), whereas df=3 would give p=0.2001.
  - **Anchor (Results - Intervention type as a moderator, `text`, `parsed/paper.md`):**
    > This reduced the significance to borderline, Q(3) = 4.641, p = 0.10.
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Results text. Dropping the 1-study 'individual' category leaves 3 categories (df=2). For Q=4.641, df=2 gives p=0.0982 (~0.10) while df=3 gives p=0.2001.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
