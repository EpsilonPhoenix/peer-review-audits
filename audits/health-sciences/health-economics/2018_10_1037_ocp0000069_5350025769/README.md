# Audit Report: The cost of work-related stress to society: A systematic review.

## Executive Summary

- **Paper ID:** `10_1037_ocp0000069_5350025769`
- **Status:** `completed`
- **Authors:** Juliet Hassard, Kevin Teoh, Gintare Visockaite, Philip J. Dewe, Tom Cox
- **Year:** 2018
- **Venue:** Journal of Occupational Health Psychology
- **Discipline:** Health Sciences
- **DOI:** `10.1037/ocp0000069`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Systematic review and comparative synthesis of societal-level cost-of-illness (COI) studies (top-down, bottom-up, and deductive approaches). Cost figures are standardized to 2014 USD using country-specific consumer price indexes and World Bank purchasing power parities, and included studies are evaluated against an adapted 10-item COI quality assessment checklist.
- **Generated At:** 2026-12-28 22:11:12 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 4 total (3 passed, 1 failed)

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

- **`C1`** [sec:results] (Tables: table_2, table_3): Fifteen cost-of-illness studies met inclusion criteria across Australia, Canada, Denmark, France, Sweden, Switzerland, the UK, the US, and the EU-15; the review reports classifying them as top-down (n=8), bottom-up (n=4), or deductive (n=4).
  > In total, 15 articles were included in the review.
- **`C2`** [sec:methods / sec:results_2 / table_4] (Tables: table_4, table_5, table_6): Across included studies, total estimated annual societal costs of work-related stress in 2014 USD ranged from $221.13 million to $187 billion, with estimated cost per worker ranging from $17.79 to $1,211.84.
  > At a national and pan-European level, the total estimated cost of work-related stress in 2014 was observed to be considerable and ranged substantially from US$221.13 million to $187 billion.
- **`C3`** [sec:methods / sec:results_2] (Tables: table_4): Productivity-related (indirect) losses contributed 70% to 90% of total estimated work-related stress costs, while healthcare and medical (direct) costs constituted the remaining 10% to 30%.
  > In general, production-related costs comprised the largest proportion of the estimated total costs, constituting approximately 70% to 90%. Conversely, the remaining 10% to 30% of the estimated costs were borne by the healthcare system and associated medical costs.
- **`C4`** [sec:quality_assessment_of_included_studies / table_7] (Tables: table_7): On the 10-item COI quality assessment checklist (out of 20), 6 studies were classified as good (16-20), 7 as average (8-15), and 2 as poor (0-7), with 10 of 15 studies having criterion 8 (discounting) marked NA.
  > In general, the reviewed studies met the vast majority of the set quality criteria, with six studies classed as good2-5,8-9, seven average1,6-7,10-12,14, and two poor13,15.
- **`C5`** [sec:review_process]: Of 188 potentially relevant papers (172 database, 16 non-database), 20 duplicates and 121 title/abstract exclusions left 47 short-listed for full-text review, where 32 were excluded to yield 15 included studies.
  > The search strategy identified 188 potentially relevant papers: 172 articles from the database searches and a further 16 from the non-database searches (see Figure 1).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_fbd23d20fee4` | `sample_drift` | `HIGH` | sec:results | max_N=311 | min_analysis_N=10 (-301, -96.8%) | Unexplained sample size drop from 311 (sec:results) to 10 (sec:results): drop of 301 observations (96.8%) with no nearby exclusion/attrition explanation. (`n=311 (sec:results) -> n=10 (sec:results)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Table 3 understates Denmark (Juel et al., 2008) 2014 USD costs by ~35.5% relative to the Findings text and its own cost-per-worker column (`tkt_ad8080c33c16`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Table 3, Denmark's (Juel et al., 2008) 2005 estimates of DKK 2.45 billion and DKK 14.64 billion are converted to 2014 USD as '$245 million-1.46 billion', which equals simply dividing the DKK figures by 10. However, the Findings section reports Denmark's 2014 USD cost as '$379 million to $2.27 billion', and Table 3's own Cost per Worker column ('$130.08-777.26') matches the text's figures divided by Denmark's 2014 labor force (~2.92 million workers), not Table 3's totals (~1.88 million implied workers). Thus Table 3 understates the Danish 2014 USD cost range by 35.4%–35.7%.

**Evidence Anchors:**
- **Location:** sec:results_2 (`text`)
> Denmark ($379 million to $2.27 billion; $130.07 to $777.26)
- **Location:** Table 3 (row 3: Juel et al., 2008; Denmark) (`table`)
> $245 million-
> 1.46 billion

**Math / Logic Trace:**

Using Denmark's reported Cost per Worker ($130.08–$777.26): Text total / CPW gives 379e6 / 130.08 = 2,913,592 and 2,270e6 / 777.26 = 2,920,516 (~2.92M Danish labor force in 2014). Table 3 total / CPW gives 245e6 / 130.08 = 1,883,456 and 1,460e6 / 777.26 = 1,878,393. Comparing Table 3 USD to original 2005 DKK (2.45B and 14.64B): 245e6 / 2.45e9 = 0.1000 and 1.46e9 / 14.64e9 = 0.0997, confirming DKK/10 was entered instead of the CPI+PPP-adjusted 2014 USD figures (understatement of 35.4% low, 35.7% high).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table3_denmark_and_counts.py
```
- **Observed Summary:** Text/CPW implies ~2.92M Danish workers vs ~1.88M from Table 3; Table 3 USD equals DKK/10 and understates text figures by 35.4%–35.7%.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Table 3, Denmark's (Juel et al., 2008) 2005 estimates of DKK 2.45 billion and DKK 14.64 billion are converted to 2014 USD as '$245 million-1.46 billion', which equals simply dividing the DKK figures by 10. However, the Findings section reports Denmark's 2014 USD cost as '$379 million to $2.27 billion', and Table 3's own Cost per Worker column ('$130.08-777.26') matches the text's figures divided by Denmark's 2014 labor force (~2.92 million workers), not Table 3's totals (~1.88 million implied workers). Thus Table 3 understates the Danish 2014 USD cost range by 35.4%–35.7%.
  - **Anchor (sec:results_2, `text`):**
    > Denmark ($379 million to $2.27 billion; $130.07 to $777.26)
  - **Anchor (Table 3 (row 3: Juel et al., 2008; Denmark), `table`):**
    > $245 million-
    > 1.46 billion
  - **Verification Command (`analysis`):** `python3 verify_table3_denmark_and_counts.py` (exit `0` — Text/CPW implies ~2.92M Danish workers vs ~1.88M from Table 3; Table 3 USD equals DKK/10 and understates text figures by 35.4%–35.7%.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed: Table 3 reports Denmark (Juel et al., 2008) 2014 USD costs as '$245 million-1.46 billion' (literally 2005 DKK 2.45B and 14.64B divided by 10), which conflicts with both the Findings text ('$379 million to $2.27 billion') and Table 3's own Cost per Worker column ('$130.08-777.26', implying Denmark's ~2.92M labor force only when paired with the text totals). This is a clear ~35.5% understatement error in Table 3.
  - **Anchor (sec:results_2, `text`):**
    > Denmark ($379 million to $2.27 billion; $130.07 to $777.26)
  - **Verification Command (`analysis`):** `python3 verify_table3_denmark_and_counts.py` (exit `0` — Confirmed Table 3 Denmark USD = DKK/10, understating Findings text by 35.4% (low) and 35.7% (high).)

### [MEDIUM] Undocumented 20/18 proration in Table 4 quality scores shifts 4 of 15 studies across quality bands (`tkt_78ae11027918`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The Methods and Appendix state that composite quality scores are obtained by summing the ten criteria (0–2 each, total out of 20) with no mention of rescaling when criterion 8 (discounting) is marked NA. Re-summing Table 4 reveals 7 of 15 studies do not match their reported totals, and all 9 studies marked NA exactly match the undocumented formula round(raw_sum * 20 / 18). This silent proration upgrades Studies 2, 8, and 9 from Average (14, 15, 14) to Good (16, 17, 16) and Study 14 from Poor (7) to Average (8), changing the headline distribution from 3 Good / 9 Average / 3 Poor to the reported 6 Good / 7 Average / 2 Poor.

**Evidence Anchors:**
- **Location:** sec:quality_checklist_criteria_and_scoring (`text`)
> The score for each criterion were summed to provide a composite score for each study.
- **Location:** sec:quality_assessment_of_included_studies (`text`)
> In general, the reviewed studies met the vast majority of the set quality criteria, with six studies classed as good2-5,8-9, seven average1,6-7,10-12,14, and two poor13,15.

**Math / Logic Trace:**

Checking raw column sums of Table 4 across all 15 studies: non-NA studies (1, 3, 4, 5, 7, 11) match exact sums (13, 17, 18, 18, 9, 14). For all 9 studies with criterion 8 = NA (2, 6, 8, 9, 10, 12, 13, 14, 15), reported totals equal round(raw_sum * 20 / 18): Study 2: 14->16 (Average->Good); Study 6: 10->11; Study 8: 15->17 (Average->Good); Study 9: 14->16 (Average->Good); Study 10: 13->14; Study 12: 11->12; Study 13: 2->2; Study 14: 7->8 (Poor->Average); Study 15: 4->4. No disclosure of this proration appears in the text, Table 4 legend, or Appendix.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table4_sums.py
```
- **Observed Summary:** 7/15 raw-sum mismatches, 4/15 band flips (Studies 2, 8, 9 Average->Good; Study 14 Poor->Average), and 9/9 exact matches to round(raw_sum * 20 / 18).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The Methods and Appendix state that composite quality scores are obtained by summing the ten criteria (0–2 each, total out of 20) with no mention of rescaling when criterion 8 (discounting) is marked NA. Re-summing Table 4 reveals 7 of 15 studies do not match their reported totals, and all 9 studies marked NA exactly match the undocumented formula round(raw_sum * 20 / 18). This silent proration upgrades Studies 2, 8, and 9 from Average (14, 15, 14) to Good (16, 17, 16) and Study 14 from Poor (7) to Average (8), changing the headline distribution from 3 Good / 9 Average / 3 Poor to the reported 6 Good / 7 Average / 2 Poor.
  - **Anchor (sec:quality_checklist_criteria_and_scoring, `text`):**
    > The score for each criterion were summed to provide a composite score for each study.
  - **Anchor (sec:quality_assessment_of_included_studies, `text`):**
    > In general, the reviewed studies met the vast majority of the set quality criteria, with six studies classed as good2-5,8-9, seven average1,6-7,10-12,14, and two poor13,15.
  - **Verification Command (`analysis`):** `python3 verify_table4_sums.py` (exit `0` — 7/15 raw-sum mismatches, 4/15 band flips (Studies 2, 8, 9 Average->Good; Study 14 Poor->Average), and 9/9 exact matches to round(raw_sum * 20 / 18).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full parsed text, Table 4, Table 4 legend, and Appendix: there is zero disclosure of proration, rescaling, or NA-adjustment rules anywhere in the manuscript. While prorating an NA criterion out of 18 to a 20-point scale is a defensible methodological convention in principle, doing so silently contradicts the Methods text ('The score for each criterion were summed to provide a composite score for each study') and upgrades 4 of 15 studies across quality tiers (Studies 2, 8, 9 from Average to Good; Study 14 from Poor to Average). Re-running verify_table4_sums.py confirms 9/9 exact matches to round(raw_sum * 20 / 18) among NA studies and 6/6 exact raw sums among non-NA studies.
  - **Anchor (Table 4 legend, `footnote`):**
    > Legend: 2 marks for fully met criteria; 1 mark for partially met criteria; 0 marks for criteria not met; NA: Not applicable; TD: Top-down; BU: Bottom-up;
  - **Verification Command (`analysis`):** `python3 verify_table4_sums.py` (exit `0` — Confirmed 7/15 raw-sum mismatches, 4/15 band flips, and 9/9 exact matches to round(raw_sum * 20 / 18).)

### [LOW] Study-approach counts sum to 16 instead of 15 and Table 4 caption cites 'fourteen studies' (`tkt_b11d1092e92c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The review consistently identifies 15 included COI studies across the abstract, review process, and Tables 2–4 (8 top-down, 4 bottom-up, 3 deductive). However, the Results section reports 'top-down (n=8), bottom-up (n=4), or deductive (n=4)', which sums to 16, and Table 4's caption reads 'Marks received on quality assessment criteria rating of the fourteen studies' while displaying 15 columns. These are minor internal reporting inconsistencies that do not alter the substantive findings.

**Evidence Anchors:**
- **Location:** sec:results (`text`)
> In order to classify and categorize the identified COI studies, the included studies are presented according to the approach used: top-down (n=8), bottom-up (n=4), or deductive (n=4).
- **Location:** Table 4 caption (`table`)
> Table 4: Marks received on quality assessment criteria rating of the fourteen studies

**Math / Logic Trace:**

8 (top-down) + 4 (bottom-up) + 4 (deductive) = 16 != 15 total included studies. Tables 2, 3, and 4 contain exactly 8 top-down + 4 bottom-up + 3 deductive = 15 studies.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_table3_denmark_and_counts.py
```
- **Observed Summary:** Approach counts sum to 8+4+4=16 vs claimed total=15.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The review consistently identifies 15 included COI studies across the abstract, review process, and Tables 2–4 (8 top-down, 4 bottom-up, 3 deductive). However, the Results section reports 'top-down (n=8), bottom-up (n=4), or deductive (n=4)', which sums to 16, and Table 4's caption reads 'Marks received on quality assessment criteria rating of the fourteen studies' while displaying 15 columns. These are minor internal reporting inconsistencies that do not alter the substantive findings.
  - **Anchor (sec:results, `text`):**
    > In order to classify and categorize the identified COI studies, the included studies are presented according to the approach used: top-down (n=8), bottom-up (n=4), or deductive (n=4).
  - **Anchor (Table 4 caption, `table`):**
    > Table 4: Marks received on quality assessment criteria rating of the fourteen studies
  - **Verification Command (`analysis`):** `python3 verify_table3_denmark_and_counts.py` (exit `0` — Approach counts sum to 8+4+4=16 vs claimed total=15.)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently confirmed: Results states 'top-down (n=8), bottom-up (n=4), or deductive (n=4)' (sum = 16) despite reviewing 15 studies (8 TD, 4 BU, 3 DD in Tables 2–4), and Table 4's caption reads 'fourteen studies'. Confirmed as a minor internal reporting inconsistency.
  - **Anchor (sec:results, `text`):**
    > In order to classify and categorize the identified COI studies, the included studies are presented according to the approach used: top-down (n=8), bottom-up (n=4), or deductive (n=4).
  - **Verification Command (`analysis`):** `python3 verify_table3_denmark_and_counts.py` (exit `0` — Confirmed 8+4+4=16 vs 15 included studies.)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
