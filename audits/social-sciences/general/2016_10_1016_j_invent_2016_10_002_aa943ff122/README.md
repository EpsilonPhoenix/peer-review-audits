# Audit Report: Gamification for health and wellbeing: A systematic review of the literature

## Executive Summary

- **Paper ID:** `10_1016_j_invent_2016_10_002_aa943ff122`
- **Status:** `completed`
- **Authors:** Daniel M. Johnson, Sebastian Deterding, Kerri-Ann Kuhn, Aleksandra Staneva, Stoyan R. Stoyanov, Leanne M. Hides
- **Year:** 2016
- **Venue:** Internet Interventions
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.invent.2016.10.002`
- **PMCID:** `PMC6096297`
- **Paper Type:** `review_survey`
- **Identification Strategy:** PRISMA/MOOSE systematic review of 19 peer-reviewed empirical studies (from 365/366 searched records) evaluating gamification for health and well-being, rated on Connolly et al.'s (2012) 5-15 quality-of-evidence scale by two independent coders (ICC = 0.91).
- **Generated At:** 2026-12-28 21:53:34 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 2.1 (Data collection) & Section 3 (Results)]: Database searches across 8 electronic databases plus 3 manually identified studies yielded 365 papers (221 after deduplication, 30 full-text screened, 19 included).
  > Our search identified 365 papers. After removing duplicates 221 papers remained. Of these 191 were removed based on screening of title and abstract. The remaining 30 articles were considered and assessed as full texts. Of them eleven did not pass the inclusion and exclusion criteria. Nineteen final eligible studies remained and were individually assessed for this review.
- **`C2`** [Section 2.4 (Quality assessment tool), Section 3 (Results), & Table 1] (Tables: t0005): Methods defines quality-of-evidence tiers on the 5-15 scale as weaker (<=8), moderate (>8 to 12), and stronger (>12), whereas Results reports mean=10.3, mode/median=10.5, and 8 weaker (42%), 3 moderate (16%), 8 stronger (42%).
  > We elected to categorise in slightly more detail, with papers with a rating 8 or below categorised as “weaker evidence”, papers with a rating above 8 to 12 as “moderate evidence”, and papers with a rating above 12 as “stronger evidence”.
- **`C3`** [Section 3 (Results), Section 4.2 (RQ2), & Table 2] (Tables: t0010): Across the 19 included studies, 46 game design element instances were coded, dominated by rewards (n=16, 35% of instances; 16/19 = 84% of studies), leaderboards (n=6), and avatars (n=6).
  > A total of 46 instances of implemented gamification elements were found across the 19 papers. The most commonly employed elements were rewards (n = 16), leaderboards (n = 6) and avatars (n = 6).
- **`C4`** [Abstract, Section 3 (Results), & Table 3] (Tables: t0015): Across 37 assessed health/well-being outcomes, 22 (59%) were positive, 15 (41%) mixed/neutral, and 0 negative (behaviour: 13 pos / 6 mixed; cognition: 8 pos / 9 mixed; affect: 1 pos).
  > Overall (see Table 3), positive effects of gamified interventions were reported in the majority of cases (n = 22, 59%), with a significant proportion of neutral or mixed effects (n = 15, 41%) and no purely negative effects reported.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_3d26359b9a83` | `sample_drift` | `HIGH` | sec:s0085 | max_N=108 | min_analysis_N=10 (-98, -90.7%) | Unexplained sample size drop from 108 (sec:s0040) to 10 (sec:s0085): drop of 98 observations (90.7%) with no nearby exclusion/attrition explanation. (`n = 108 (sec:s0040) -> n = 10 (sec:s0085)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Quality-of-evidence tier counts in Results (8/3/8) contradict the cutoffs defined in Methods Section 2.4 (5/9/5) (`tkt_62d01d39b397`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 2.4 ('Quality assessment tool'), the authors explicitly define the three evidence-quality tiers on Connolly et al.'s 5-15 scale as weaker (<=8), moderate (>8 to 12), and stronger (>12). Applying those stated cutoffs to the 19 unique study ratings in Table 1 yields 5 weaker (26.3%), 9 moderate (47.4%), and 5 stronger (26.3%). However, Section 3 ('Results') and Section 4.1 ('Discussion') report 8 weaker (42%), 3 moderate (16%), and 8 stronger (42%) by silently switching to splitting around the sample mode/median of 10.5 (<10.5, =10.5, >10.5). This unacknowledged cutoff shift inflates both the 'weaker' and 'stronger' evidence counts by 60% (from 5 to 8 studies) and shrinks the 'moderate' tier by two-thirds (from 9 to 3 studies), distorting the evidence-quality summary compared to the Methods specification.

**Evidence Anchors:**
- **Location:** Section 2.4 (Quality assessment tool) (`text`, file `parsed/paper.md`)
> We elected to categorise in slightly more detail, with papers with a rating 8 or below categorised as “weaker evidence”, papers with a rating above 8 to 12 as “moderate evidence”, and papers with a rating above 12 as “stronger evidence”.
- **Location:** Section 3 (Results) (`text`, file `parsed/paper.md`)
> Based on this, 8 papers (42%) were categorised as providing weaker evidence, 3 papers (16%) were categorised as providing moderate evidence and 8 papers (42%) were categorised as providing stronger evidence.

**Math / Logic Trace:**

Table 1 lists 19 unique studies with ratings (sorted): [6.5, 6.5, 7.0, 7.0, 7.0, 8.5, 8.5, 10.0, 10.5, 10.5, 10.5, 11.0, 12.0, 12.0, 13.0, 13.5, 13.5, 14.0, 15.0]. Mean = 196.5/19 = 10.342 (reported 10.3); median/mode = 10.5 (reported 10.5). Applying Section 2.4 cutoffs: <=8 gives 5 papers (26.3%), (8, 12] gives 9 papers (47.4%), >12 gives 5 papers (26.3%). Splitting around 10.5 instead gives <10.5 = 8 papers (42.1%), =10.5 = 3 papers (15.8%), >10.5 = 8 papers (42.1%), exactly matching the numbers reported in Section 3 (8/3/8).

**Reproducible Verification Command:**
- **Working Subdir:** `.` (expected exit code: `0`)
```bash
python3 analysis/verify_quality_tiers.py
```
- **Observed Summary:** Sec 2.4 cutoffs yield 5 (26.3%) / 9 (47.4%) / 5 (26.3%), while median split at 10.5 yields 8 (42.1%) / 3 (15.8%) / 8 (42.1%) matching Sec 3.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 2.4 ('Quality assessment tool'), the authors explicitly define the three evidence-quality tiers on Connolly et al.'s 5-15 scale as weaker (<=8), moderate (>8 to 12), and stronger (>12). Applying those stated cutoffs to the 19 unique study ratings in Table 1 yields 5 weaker (26.3%), 9 moderate (47.4%), and 5 stronger (26.3%). However, Section 3 ('Results') and Section 4.1 ('Discussion') report 8 weaker (42%), 3 moderate (16%), and 8 stronger (42%) by silently switching to splitting around the sample mode/median of 10.5 (<10.5, =10.5, >10.5). This unacknowledged cutoff shift inflates both the 'weaker' and 'stronger' evidence counts by 60% (from 5 to 8 studies) and shrinks the 'moderate' tier by two-thirds (from 9 to 3 studies), distorting the evidence-quality summary compared to the Methods specification.
  - **Anchor (Section 2.4 (Quality assessment tool), `text`, `parsed/paper.md`):**
    > We elected to categorise in slightly more detail, with papers with a rating 8 or below categorised as “weaker evidence”, papers with a rating above 8 to 12 as “moderate evidence”, and papers with a rating above 12 as “stronger evidence”.
  - **Anchor (Section 3 (Results), `text`, `parsed/paper.md`):**
    > Based on this, 8 papers (42%) were categorised as providing weaker evidence, 3 papers (16%) were categorised as providing moderate evidence and 8 papers (42%) were categorised as providing stronger evidence.
  - **Verification Command (`.`):** `python3 analysis/verify_quality_tiers.py` (exit `0` — Sec 2.4 cutoffs yield 5 (26.3%) / 9 (47.4%) / 5 (26.3%), while median split at 10.5 yields 8 (42.1%) / 3 (15.8%) / 8 (42.1%) matching Sec 3.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 2.4, Section 3, and all 19 unique study ratings in Table 1. While Section 3 explains that the authors created a 3-category split around the sample mode/median of 10.5 (yielding <10.5: 8 [42%], =10.5: 3 [16%], >10.5: 8 [42%]), Section 2.4 explicitly defines the same three labels using completely different fixed cutoffs (<=8, >8 to 12, >12), which yield 5 (26.3%) / 9 (47.4%) / 5 (26.3%) on Table 1. The paper never reconciles or retracts the Section 2.4 cutoffs, leaving a genuine Methods-vs-Results contradiction that shifts 6 of 19 studies (31.6%) between tiers and inflates both the 'stronger' and 'weaker' evidence counts by 60% relative to the stated rubric. Confirmed as CONSENSUS_FLAW (major).
  - **Anchor (Section 2.4 (Quality assessment tool), `text`, `parsed/paper.md`):**
    > We elected to categorise in slightly more detail, with papers with a rating 8 or below categorised as “weaker evidence”, papers with a rating above 8 to 12 as “moderate evidence”, and papers with a rating above 12 as “stronger evidence”.
  - **Anchor (Section 3 (Results), `text`, `parsed/paper.md`):**
    > Based on this, 8 papers (42%) were categorised as providing weaker evidence, 3 papers (16%) were categorised as providing moderate evidence and 8 papers (42%) were categorised as providing stronger evidence.
  - **Verification Command (`.`):** `python3 analysis/verify_quality_tiers.py` (exit `0` — Confirmed: Sec 2.4 cutoffs yield 5/9/5 vs Sec 3 median split at 10.5 yielding 8/3/8.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
