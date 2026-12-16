# Audit Report: PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews

## Executive Summary

- **Paper ID:** `10_1136_bmj_n160_f0b6aaabc6`
- **Status:** `completed`
- **Authors:** Matthew James Page, David Moher, Patrick M. Bossuyt, Isabelle Boutron, Tammy Hoffmann, Cynthia D. Mulrow, Larissa Shamseer, Jennifer Tetzlaff, Elie A. Akl, Sue Brennan, Roger Chou, Julie Glanville, Jeremy Grimshaw, Asbjørn Hróbjartsson, Manoj Mathew Lalu, Tianjing Li, Elizabeth Loder, Evan Mayo‐Wilson, Steve J McDonald, Luke Aidan McGuinness, Lesley A. Stewart, James Thomas, Andrea C. Tricco, Vivian Andrea Welch, Penny F. Whiting, Joanne E. McKenzie
- **Year:** 2021
- **Venue:** BMJ
- **Discipline:** Social Sciences
- **DOI:** `10.1136/bmj.n160`
- **PMCID:** `PMC8005925`
- **Paper Type:** `methodological`
- **Identification Strategy:** None applicable - methodological reporting guideline (PRISMA 2020 explanation and elaboration); no primary empirical identification strategy. Guideline content was informed by a literature review, a survey of contributors, and a development meeting, per the contributor notes.
- **Generated At:** 2026-12-16 05:35:46 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract [sec:abstract]]: This paper is the explanation and elaboration paper for PRISMA 2020: for each checklist item it explains why reporting is recommended, gives bullet-point reporting recommendations, and presents examples from published reviews.
  > Here, we present the explanation and elaboration paper for PRISMA 2020, where we explain why reporting of each item is recommended, present bullet points that detail the reporting recommendations, and present examples from published reviews.
- **`C2`** [Scope of this guideline [sec:sec1]]: PRISMA 2020 is designed primarily for systematic reviews of studies evaluating effects of health interventions, regardless of included study design, while its items also apply to non-health interventions and to reviews with other objectives (e.g. aetiology, prevalence, prognosis).
  > The PRISMA 2020 statement has been designed primarily for systematic reviews of studies that evaluate the effects of health interventions, irrespective of the design of the included studies.
- **`C3`** [PRISMA 2020 explanation and elaboration [sec:sec2]]: PRISMA 2020 is published as a suite of three papers (statement paper with the 27-item checklist, development paper, and this explanation and elaboration paper).
  > PRISMA 2020 is published as a suite of three papers: a statement paper (consisting of the 27-item checklist, an expanded checklist that details reporting recommendations for each item, the PRISMA 2020 abstract checklist, and the revised flow diagram23); a development paper (which outlines the steps taken to update the PRISMA 2009 statement and provides rationale for modifications to the original items24); and this paper, the updated explanation and elaboration for PRISMA 2020.
- **`C4`** [Contributors note [fn:fn_group1_1]]: The guideline content was informed by a literature review and a survey designed by the named authors who conceived this paper (with proposals then taken to a development meeting, per the same contributor note).
  > MJP, JEM, PMB, IB, TCH, CDM, LS and DM conceived this paper and designed the literature review and survey conducted to inform the guideline content.
- **`C5`** [PRISMA 2020 explanation and elaboration [sec:sec2]] (Tables: tbl1, tbl2, tbl3): One example of good reporting is presented for each checklist item in this paper, with more examples available in supplementary table S1 on bmj.com.
  > We sought examples of good reporting for each checklist item from published systematic reviews and present one for each item below; more examples are available in table S1 in the data supplement on bmj.com.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_d2105f9f74b7` | `sample_drift` | `HIGH` | sec:sec101 | max_N=159086 | min_analysis_N=401 (-158685, -99.7%) | Unexplained sample size drop from 159086 (sec:sec98) to 401 (sec:sec101): drop of 158685 observations (99.7%) with no nearby exclusion/attrition explanation. (`159,086 patients (sec:sec98) -> 401 patients (sec:sec101)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
