# Audit Report: Multidisciplinary research priorities for the COVID-19 pandemic: a call for action for mental health science

## Executive Summary

- **Paper ID:** `10_1016_s2215_0366_20_30168_1_1d727c8823`
- **Status:** `completed`
- **Authors:** Emily Alexandra Holmes, Rory C. O’Connor, Victor Hugh Perry, Irene Tracey, Simon C. Wessely, Louise Arseneault, Clive G. Ballard, Helen M Christensen, Roxane Cohen Silver, Ian Paul Everall, Tamsin Jane Ford, Ann Mary John, Thomas Kabir, Kate King, Ira Madan, Susan Michie, Andrew K Przybylski, Roz Shafran, Angela Sweeney, Carol M. Worthman, Lucy Yardley, Katherine Cowan, Claire Cope, Matthew H. Hotopf, Edward Thomas Bullmore
- **Year:** 2020
- **Venue:** The Lancet Psychiatry
- **Discipline:** Social Sciences
- **DOI:** `10.1016/s2215-0366(20)30168-1`
- **PMCID:** `PMC7159850`
- **Paper Type:** `other`
- **Identification Strategy:** None (Position Paper: descriptive cross-sectional surveys plus narrative synthesis of existing evidence; no causal identification design)
- **Generated At:** 2026-12-23 22:29:18 UTC

### Models & Submissions

- **`extractor`:** `subq-savant-1.4-max`
- **`reviewer`:** `subq-savant-1.4-max`
- **`meta_reviewer`:** `subq-savant-1.4-max`
- **Submissions:** 5 total (5 passed, 0 failed)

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

- **`C1`** [Panel 1 (Methodology), Introduction section [sec:cesec10]]: The MQ: Transforming Mental Health stakeholder survey collected 2198 completed responses, yielding 4350 concerns about the mental health effects of COVID-19 and 1987 responses on what helped maintain mental health and wellbeing; a thematic analysis was performed on the full dataset.
  > In total, 2198 people completed the survey, submitting 4350 concerns about the mental health effects of the COVID-19 pandemic and 1987 responses about what has helped to maintain mental health and wellbeing during the pandemic.
- **`C2`** [Panel 1 (Methodology), Introduction section [sec:cesec10]]: The Ipsos MORI online Omnibus survey collected 1099 interviews with adults aged 16-75 across England, Wales and Scotland; data were weighted to the offline population to be nationally representative by gender, age and region, and reported subgroup differences are said to be statistically significant at a 95% confidence interval unless stated otherwise.
  > In total, 1099 interviews were completed with adults aged between 16 and 75 years from across England, Wales, and Scotland.
- **`C3`** [Introduction [sec:cesec10], para 6]: The Ipsos MORI general-population survey found widespread concerns about the effect of social isolation or social distancing on wellbeing, increased anxiety, depression, stress and other negative feelings, and concern about practical implications of the pandemic response including financial difficulties; becoming physically unwell with COVID-19 ranked lower than these social and psychological issues.
  > The general population survey, done by Ipsos MORI,4 revealed widespread concerns about the effect of social isolation or social distancing on wellbeing; increased anxiety, depression, stress, and other negative feelings; and concern about the practical implications of the pandemic response, including financial difficulties.
- **`C4`** [Neuroscience section [sec:cesec90], para 3]: A retrospective study of 214 hospitalised patients in Wuhan reported CNS symptoms or disorders in 36% overall, with a significantly higher frequency (45%) in the subgroup of 88 patients with severe respiratory disease.
  > In a retrospective study of 214 patients in Wuhan, China 36% had CNS symptoms or disorders and the subgroup of 88 patients with severe respiratory disease had significantly increased frequency of CNS problems (45%).
- **`C5`** [Panel 1 (Methodology), Introduction section [sec:cesec10]]: As of April 1, 2020, the living systematic map identified 643 records in MEDLINE and Embase, of which only ten concerned mental health effects of the pandemic, indicating a very thin evidence base at that date.
  > As of April 1, 2020, 643 records were identified in the databases MEDLINE and Embase. Only ten of these were on mental health effects of the pandemic.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_5a2edc24c556` | `sample_drift` | `HIGH` | sec:bibl10_sec2 | max_N=2198 | min_analysis_N=19 (-2179, -99.1%) | Unexplained sample size drop from 2198 (sec:cesec10) to 19 (sec:bibl10_sec2): drop of 2179 observations (99.1%) with no nearby exclusion/attrition explanation. (`2198 people (sec:cesec10) -> 19 patients (sec:bibl10_sec2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [HIGH] C4 reports all neurologic manifestations as CNS-specific (`tkt_4f02fc3f0a16`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `subq-savant-1.4-max`

**Summary:** The paper states that 36% of 214 hospitalised Wuhan patients had "CNS symptoms or disorders" and that 45% of the 88 severe patients had CNS problems. The cited study (Mao et al., JAMA Neurology 2020, reference 97) actually reports that 78 of 214 patients (36.4%) had nervous-system manifestations of any kind: CNS 53 (24.8%), peripheral nervous system 19 (8.9%) and skeletal-muscle injury 23 (10.7%). Likewise, its severe-versus-non-severe comparison was 45.5% vs 30.2% for all nervous-system manifestations (P=.02), not for CNS problems specifically. The sentence therefore re-labels the all-manifestation rates as CNS-specific, overstating CNS involvement by 11.7 percentage points (a 47% relative inflation). It should say "nervous-system manifestations" and report the CNS subset (24.8%) separately.

**Evidence Anchors:**
- **Location:** Neuroscience section ('Neuroscience: effects of the virus on brain health and mental health'), paragraph beginning 'Neurological symptoms of COVID-19 infection are common, diverse, and often severe.' (`text`)
> In a retrospective study of 214 patients in Wuhan, China 36% had CNS symptoms or disorders and the subgroup of 88 patients with severe respiratory disease had significantly increased frequency of CNS problems (45%).
- **Location:** Reference list, reference 97 (Mao L, et al., JAMA Neurol 2020) (`text`)
> Mao L, Wang M, Chen S, et al. Neurological manifestations of hospitalized patients with coronavirus disease 2019 in Wuhan, China. JAMA Neurol. 2020 doi: 10.1001/jamaneurol.2020.1127. published online April 10.

**Math / Logic Trace:**

The sentence assigns to CNS two percentages that the cited study reports for all nervous-system manifestations combined. From the cited study's published counts: 78/214 = 36.45% (the paper's 36%) had nervous-system manifestations, decomposed into CNS 53 (24.77%), PNS 19 (8.88%) and skeletal-muscle injury 23 (10.75%); the categories overlap (53+19+23 = 95 > 78), so CNS is only a subset. For the 88 severe patients, 40/88 = 45.45% (the paper's 45%) had nervous-system manifestations versus 38/126 = 30.16% of non-severe patients; a chi-square test on these counts gives p = 0.022, matching the source's P = .02, so the 'significantly increased' comparison is also the all-manifestation one. The CNS-specific prevalence is 24.77%, so the sentence overstates CNS involvement by 11.68 percentage points, i.e. (78-53)/53 = 47.2% relative inflation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (subq-savant-1.4-max):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states that 36% of 214 hospitalised Wuhan patients had "CNS symptoms or disorders" and that 45% of the 88 severe patients had CNS problems. The cited study (Mao et al., JAMA Neurology 2020, reference 97) actually reports that 78 of 214 patients (36.4%) had nervous-system manifestations of any kind: CNS 53 (24.8%), peripheral nervous system 19 (8.9%) and skeletal-muscle injury 23 (10.7%). Likewise, its severe-versus-non-severe comparison was 45.5% vs 30.2% for all nervous-system manifestations (P=.02), not for CNS problems specifically. The sentence therefore re-labels the all-manifestation rates as CNS-specific, overstating CNS involvement by 11.7 percentage points (a 47% relative inflation). It should say "nervous-system manifestations" and report the CNS subset (24.8%) separately.
  - **Anchor (Neuroscience section ('Neuroscience: effects of the virus on brain health and mental health'), paragraph beginning 'Neurological symptoms of COVID-19 infection are common, diverse, and often severe.', `text`):**
    > In a retrospective study of 214 patients in Wuhan, China 36% had CNS symptoms or disorders and the subgroup of 88 patients with severe respiratory disease had significantly increased frequency of CNS problems (45%).
  - **Anchor (Reference list, reference 97 (Mao L, et al., JAMA Neurol 2020), `text`):**
    > Mao L, Wang M, Chen S, et al. Neurological manifestations of hospitalized patients with coronavirus disease 2019 in Wuhan, China. JAMA Neurol. 2020 doi: 10.1001/jamaneurol.2020.1127. published online April 10.
- **R2 — `meta_reviewer` (subq-savant-1.4-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the cited source. Mao et al. (JAMA Neurol 2020;77(6):683-690, PMC7149362) report: 'Seventy-eight patients (36.4%) had nervous system manifestations: CNS (53 [24.8%]), PNS (19 [8.9%]), and skeletal muscle injury (23 [10.7%])', and 'nervous system manifestations were significantly more common in severe infections compared with nonsevere infections (40 [45.5%] vs 38 [30.2%], P = .02)'. The source's own tables give CNS-specific rates of 53/214 (24.8%) overall and 27/88 (30.7%) vs 26/126 (20.6%), P=.09, in severe vs nonsevere patients. Thus the paper's 36% and 45% are the all-nervous-system-manifestation rates, not CNS-specific rates; the sentence re-labels them as 'CNS symptoms or disorders' and 'CNS problems', overstating CNS involvement by 11.7 percentage points (a 47% relative inflation) and turning a non-significant CNS comparison (P=.09) into a 'significantly increased' one. I checked the Discussion, Limitations, footnotes, tables, and reference list: nothing in the paper corrects, qualifies, or explains this wording. The ticket is therefore a genuine citation misrepresentation, and the major impact tier is appropriate.
  - **Anchor (Neuroscience section (sec:cesec90), paragraph beginning 'Neurological symptoms of COVID-19 infection are common, diverse, and often severe.', `text`):**
    > In a retrospective study of 214 patients in Wuhan, China 36% had CNS symptoms or disorders and the subgroup of 88 patients with severe respiratory disease had significantly increased frequency of CNS problems (45%).
  - **Anchor (Reference list, reference 97 (the study cited by the sentence), `text`):**
    > Mao L, Wang M, Chen S, et al. Neurological manifestations of hospitalized patients with coronavirus disease 2019 in Wuhan, China. JAMA Neurol. 2020 doi: 10.1001/jamaneurol.2020.1127. published online April 10.
  - **Verification Command (`analysis`):** `python3 -c 'from math import erfc, sqrt; a,b,c,d=40,48,38,88; n=a+b+c+d; chi2=n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d)); p=erfc(sqrt(chi2/2)); print(round(78/214*100,2), round(53/214*100,2), round(40/88*100,2), round(38/126*100,2), round(chi2,3), round(p,3))'` (exit `0` — Prints 36.45 24.77 45.45 30.16 5.233 0.022. The paper's 36% equals 78/214 = 36.45% (all nervous-system manifestations) while CNS-specific is 53/214 = 24.77%; the paper's 45% equals 40/88 = 45.45% vs 38/126 = 30.16%, whose chi-square test gives p = 0.022 (the source's P=.02) - i.e., both figures and the significance claim belong to the all-manifestation comparison, not to CNS.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
