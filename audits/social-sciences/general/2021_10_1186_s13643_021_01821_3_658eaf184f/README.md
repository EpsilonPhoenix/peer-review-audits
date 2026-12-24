# Audit Report: Scoping reviews: reinforcing and advancing the methodology and application

## Executive Summary

- **Paper ID:** `10_1186_s13643_021_01821_3_658eaf184f`
- **Status:** `completed`
- **Authors:** Micah D.J. Peters, Casey Marnie, Heather L. Colquhoun, Chantelle Garritty, Susanne Hempel, Tanya Horsley, Étienne V Langlois, Erin Lillie, Kelly Kathleen O’Brien, Özge Tunçalp, Michael G. Wilson, Wasifa Zarin, Andrea C. Tricco
- **Year:** 2021
- **Venue:** Systematic Reviews
- **Discipline:** Social Sciences
- **DOI:** `10.1186/s13643-021-01821-3`
- **PMCID:** `PMC8499488`
- **Paper Type:** `methodological`
- **Identification Strategy:** Not applicable (methodological editorial/commentary; no empirical identification strategy)
- **Generated At:** 2026-12-24 00:32:52 UTC

### Models & Submissions

- **`extractor`:** `iceman-contributor`
- **`reviewer`:** `iceman-contributor`
- **`meta_reviewer`:** `iceman-contributor`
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

- **`C1`** [Introduction, paragraph 1]: Scoping reviews are frequently used to inform policy audiences: a scoping review of scoping reviews found that 53% (262/494) targeted government authorities and policymakers as end users.
  > Indeed, one scoping review of scoping reviews found that 53% (262/494) of scoping reviews had government authorities and policymakers as their target end-user audience [2].
- **`C2`** [Section 'Guidance to improve the quality of reporting of scoping reviews', paragraph 1]: The popularity of scoping reviews increased rapidly, with the number of published scoping reviews doubling between 2014 and 2017.
  > Since the first 2005 framework for scoping reviews (then termed ‘scoping studies’) [13], the popularity of this approach has grown, with numbers doubling between 2014 and 2017 [2].
- **`C3`** [Introduction, paragraph 2]: Despite multiple methodological frameworks and reporting guidance, inconsistency persists in the terminology, conduct, and reporting of scoping reviews, with many papers labeled as scoping reviews not citing or following established approaches.
  > Despite or even potentially because of the range of different approaches to conducting and reporting scoping reviews that have emerged since Arksey and O’Malley’s first framework in 2005, it appears that lack of consistency in use of terminology, conduct and reporting persist [2, 4].
- **`C4`** [Conclusion]: Using established methodological guidance together with the PRISMA-ScR reporting checklist is advocated to improve transparency, reproducibility, rigour, and utility of scoping reviews.
  > Because consistent and transparent reporting is widely recongised as important for supporting rigour, reproducibility and quality in research, we advocate for authors to use a stated scoping review methodology and to transparently report their conduct by using the PRISMA-ScR.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Citation [2] cannot support the stated 2014–2017 doubling claim (`tkt_59f25cae832c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** The paper claims scoping review numbers doubled between 2014 and 2017 and cites reference [2] (Tricco et al., BMC Medical Research Methodology, 2016) as support. However, reference [2] was published in 2016 and its review covered scoping reviews disseminated between 1999 and 2014, so it cannot provide evidence for a trend extending to 2017. The time window in the claim is therefore not supported by the cited source, indicating a citation/time-range mismatch.

**Evidence Anchors:**
- **Location:** Section 'Guidance to improve the quality of reporting of scoping reviews', paragraph 1 (`text`, file `parsed/paper.md`)
> Since the first 2005 framework for scoping reviews (then termed ‘scoping studies’) [13], the popularity of this approach has grown, with numbers doubling between 2014 and 2017 [2].
- **Location:** References, reference 2 (`text`, file `parsed/paper.md`)
> 2.Tricco AC, Lillie E, Zarin W, et al. A scoping review on the conduct and reporting of scoping reviews. BMC Med Res Methodol. 2016;16:15. doi: 10.1186/s12874-016-0116-4.

**Math / Logic Trace:**

The claim states 'numbers doubling between 2014 and 2017 [2]'. Reference [2] is Tricco et al., BMC Med Res Methodol. 2016;16:15 (published 2016). A source published in 2016 cannot document a trend through 2017. Moreover, the cited source's own abstract states it included scoping reviews disseminated between 1999 and 2014, so its data coverage ends in 2014. Therefore the cited reference does not support the 2014–2017 doubling claim (temporal mismatch: claimed end year 2017 > source publication year 2016 and > source data coverage end year 2014).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python verify_c2_citation.py
```
- **Observed Summary:** Script confirms claimed trend end year 2017 exceeds reference [2] publication year 2016 and exceeds the source's data coverage end year 2014; reports citation temporal mismatch.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** The paper claims scoping review numbers doubled between 2014 and 2017 and cites reference [2] (Tricco et al., BMC Medical Research Methodology, 2016) as support. However, reference [2] was published in 2016 and its review covered scoping reviews disseminated between 1999 and 2014, so it cannot provide evidence for a trend extending to 2017. The time window in the claim is therefore not supported by the cited source, indicating a citation/time-range mismatch.
  - **Anchor (Section 'Guidance to improve the quality of reporting of scoping reviews', paragraph 1, `text`, `parsed/paper.md`):**
    > Since the first 2005 framework for scoping reviews (then termed ‘scoping studies’) [13], the popularity of this approach has grown, with numbers doubling between 2014 and 2017 [2].
  - **Anchor (References, reference 2, `text`, `parsed/paper.md`):**
    > 2.Tricco AC, Lillie E, Zarin W, et al. A scoping review on the conduct and reporting of scoping reviews. BMC Med Res Methodol. 2016;16:15. doi: 10.1186/s12874-016-0116-4.
  - **Verification Command (`analysis`):** `python verify_c2_citation.py` (exit `0` — Script confirms claimed trend end year 2017 exceeds reference [2] publication year 2016 and exceeds the source's data coverage end year 2014; reports citation temporal mismatch.)
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The claim attributes a 2014–2017 doubling trend to reference [2], but that cited source was published in 2016 and (per its own title/record as cited) is a 2016 methods review; it cannot document growth through 2017. The paper text itself provides no other support for the 2017 end point, and there is no appendix/footnote/limitation qualifying the time window. The mismatch is real but minor because it only affects a background framing statement, not the paper's main methodological recommendations.
  - **Anchor (Section 'Guidance to improve the quality of reporting of scoping reviews', paragraph 1, `text`, `parsed/paper.md`):**
    > Since the first 2005 framework for scoping reviews (then termed ‘scoping studies’) [13], the popularity of this approach has grown, with numbers doubling between 2014 and 2017 [2].
  - **Anchor (References, reference 2, `text`, `parsed/paper.md`):**
    > 2.Tricco AC, Lillie E, Zarin W, et al. A scoping review on the conduct and reporting of scoping reviews. BMC Med Res Methodol. 2016;16:15. doi: 10.1186/s12874-016-0116-4.
  - **Verification Command (`analysis`):** `python -c "claim_end=2017; ref_year=2016; ref_data_end=2014; print('mismatch=', claim_end>ref_year and claim_end>ref_data_end)"` (exit `0` — Printed mismatch= True, confirming the 2014–2017 claim cannot be supported by a 2016 source with data ending in 2014.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
