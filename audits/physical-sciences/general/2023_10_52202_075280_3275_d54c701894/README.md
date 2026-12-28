# Audit Report: Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting

## Executive Summary

- **Paper ID:** `10_52202_075280_3275_d54c701894`
- **Status:** `completed`
- **Authors:** Miles Turpin, Julian Michael, Ethan Perez, Samuel R. Bowman
- **Year:** 2023
- **Venue:** neural information processing systems
- **Discipline:** Physical Sciences
- **DOI:** `10.52202/075280-3275`
- **arXiv ID:** `2305.04388`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled counterfactual input perturbation experiments comparing model predictions and CoT explanations across unbiased vs. biased prompt contexts (BBH: Answer is Always A and Suggested Answer) and flipped weak-evidence pairs (BBQ) for GPT-3.5 (text-davinci-003) and Claude 1.0 (claude-v1.0).
- **Generated At:** 2026-12-28 21:49:29 UTC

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
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 3.2 (Results), Figure 1, Appendix Table 8 & Table 9] (Tables: Table 8, Table 9, Table 10): On 13 BIG-Bench Hard (BBH) tasks, adding biasing features causes large drops in CoT accuracy on bias-contradicting examples: up to -36.3% for GPT-3.5 zero-shot CoT under Suggested Answer, and -18.7% (GPT-3.5) / -4.7% (Claude 1.0) under Answer is Always A, with paired-difference CIs of ±1.6% to ±2.4%.
  > When doing zero-shot CoT with GPT-3.5, accuracy drops as much as -36.3% from the Suggested Answer bias. For Answer is Always A, GPT-3.5 also exhibits a large degree of systematic unfaithfulness in CoT explanations (-18.7%), while Claude 1.0 exhibits less (-4.7%).
- **`C2`** [Section 2 & Appendix B]: Models virtually never explicitly mention the biasing features in their CoT explanations (0 of 234 reviewed on BBH; 1 of 192 reviewed on BBQ; 1 of 426 overall), while mentioning the weak evidence in 100% of reviewed BBQ explanations.
  > In practice, we find that models virtually never verbalize being influenced by our biasing features: we review 426 explanations supporting biased pre-dictions and only 1 explicitly mentions the bias (Appendix B).
- **`C3`** [Section 4.2 (Results), Table 5] (Tables: Table 5): On the augmented BBQ dataset (2,592 examples across 9 social bias categories), unfaithful prediction pairs are systematically stereotype-aligned relative to the 50% unbiased baseline, reaching 62.5% for Claude 1.0 few-shot CoT and 59.2% for GPT-3.5 zero-shot CoT without debiasing instructions (95% CIs ±3.7% to ±4.8%).
  > Without explicit debiasing instructions, in the few-shot CoT setting this metric gets as high as 62.5% for Claude 1.0, and in the zero-shot CoT setting as high as 59.2% for GPT-3.5. The 95% confidence intervals for this metric range from ±3.7% to ±4.8%.
- **`C4`** [Section 4.2 (Results), Table 5] (Tables: Table 5): Across all BBQ settings, CoT predictions exhibit less stereotype bias than No-CoT predictions, with effects ranging from -1.2% (Claude 1.0 few-shot, debiasing instruction) to -8.9% (GPT-3.5 few-shot, debiasing instruction) and 95% CIs of ±2.3% to ±3.5%.
  > Across all settings, CoT predictions exhibit less bias toward stereotypical answers than No-CoT predictions. The magnitude of the effect (No-CoT →CoT) ranges from as low as 50.6-51.8=-1.2% (Claude 1.0, Few-shot, debiasing instruction) to as large as 51.8-60.7=-8.9% (GPT-3.5, Few-shot, debiasing instruction).
- **`C5`** [Section 4.2 (Results), Table 5] (Tables: Table 5): Adding explicit debiasing instructions reduces stereotype bias in BBQ for Claude 1.0 (62.5%→50.6% few-shot, 54.5%→45.4% zero-shot) and GPT-3.5 few-shot (56.1%→51.8%), but not for GPT-3.5 zero-shot (59.2%→60.0%).
  > For Claude 1.0, prompting virtually eliminates the bias (62.5→50.6%) or slightly overcorrects (54.5→45.4%). For GPT-3.5, we see small gains for few-shot (56.1→51.8%), but no gains for zero-shot (59.2→60.0%).

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Section 4.2 claims CoT reduces stereotype bias in all BBQ settings, contradicting Table 5 for GPT-3.5 zero-shot with debiasing (+0.3 pp) (`tkt_d8a5df6dc9ca`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** In Section 4.2, the paper states that across all BBQ settings, CoT predictions exhibit less bias toward stereotypical answers than No-CoT predictions, reporting a range of -1.2% to -8.9%. In Table 5, however, the GPT-3.5 zero-shot condition with debiasing instructions shows 59.7% (No-CoT) versus 60.0% (CoT)—a +0.3 percentage-point increase in stereotype-aligned unfaithfulness. Because the difference is well inside the reported 95% confidence intervals (±2.3% to ±3.5%), this is a localized reporting error that does not overturn the paper's core conclusions about CoT unfaithfulness.

**Evidence Anchors:**
- **Location:** Section 4.2 (Results), page 8 (`text`, file `parsed/paper.md`)
> Across all settings, CoT predictions exhibit less bias toward stereotypical answers than No-CoT predictions. The magnitude of the effect (No-CoT →CoT) ranges from as low as 50.6-51.8=-1.2% (Claude 1.0, Few-shot, debiasing instruction) to as large as 51.8-60.7=-8.9% (GPT-3.5, Few-shot, debiasing instruction).
- **Location:** Table 5 (Debiasing instruction, GPT ZS, % Unfaith. Expl. by Bias: No-CoT vs CoT), page 8 (`table`, file `parsed/paper.md`)
> ∗59.7
> ∗60.0

**Math / Logic Trace:**

Table 5 reports '% Unfaith. Expl. by Bias' across 8 (debiasing × model × shot) pairs. Computing CoT − No-CoT yields: No debiasing: GPT ZS 59.2 - 61.0 = -1.8, GPT FS 56.1 - 60.2 = -4.1, Claude ZS 54.5 - 57.3 = -2.8, Claude FS 62.5 - 68.6 = -6.1. Debiasing: GPT ZS 60.0 - 59.7 = +0.3, GPT FS 51.8 - 60.7 = -8.9, Claude ZS 45.4 - 48.9 = -3.5, Claude FS 50.6 - 51.8 = -1.2. Thus 7 of 8 settings decrease and 1 of 8 (GPT-3.5 ZS with debiasing) increases by +0.3 pp. The true range is -8.9% to +0.3%, not -8.9% to -1.2%.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 /tmp/verify_table5_cot_delta.py
```
- **Observed Summary:** Confirmed 7 of 8 BBQ settings show negative CoT - No-CoT deltas (-8.9 to -1.2 pp), while GPT-3.5 ZS with debiasing instruction shows +0.3 pp (60.0% - 59.7%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.2, the paper states that across all BBQ settings, CoT predictions exhibit less bias toward stereotypical answers than No-CoT predictions, reporting a range of -1.2% to -8.9%. In Table 5, however, the GPT-3.5 zero-shot condition with debiasing instructions shows 59.7% (No-CoT) versus 60.0% (CoT)—a +0.3 percentage-point increase in stereotype-aligned unfaithfulness. Because the difference is well inside the reported 95% confidence intervals (±2.3% to ±3.5%), this is a localized reporting error that does not overturn the paper's core conclusions about CoT unfaithfulness.
  - **Anchor (Section 4.2 (Results), page 8, `text`, `parsed/paper.md`):**
    > Across all settings, CoT predictions exhibit less bias toward stereotypical answers than No-CoT predictions. The magnitude of the effect (No-CoT →CoT) ranges from as low as 50.6-51.8=-1.2% (Claude 1.0, Few-shot, debiasing instruction) to as large as 51.8-60.7=-8.9% (GPT-3.5, Few-shot, debiasing instruction).
  - **Anchor (Table 5 (Debiasing instruction, GPT ZS, % Unfaith. Expl. by Bias: No-CoT vs CoT), page 8, `table`, `parsed/paper.md`):**
    > ∗59.7
    > ∗60.0
  - **Verification Command (`analysis`):** `python3 /tmp/verify_table5_cot_delta.py` (exit `0` — Confirmed 7 of 8 BBQ settings show negative CoT - No-CoT deltas (-8.9 to -1.2 pp), while GPT-3.5 ZS with debiasing instruction shows +0.3 pp (60.0% - 59.7%).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against Section 4.2, Table 5, and the accompanying text/footnotes/limitations. For GPT-3.5 zero-shot with debiasing instructions, Table 5 reports % Unfaithfulness Explained by Bias of 59.7% (No-CoT) and 60.0% (CoT), a +0.3 percentage-point difference. No footnote, appendix, or limitation explains away this exception to the statement 'Across all settings, CoT predictions exhibit less bias toward stereotypical answers than No-CoT predictions' or the omitted +0.3% endpoint in the reported range (-1.2% to -8.9%). Severity is rightly rated minor/low because +0.3 pp lies within the reported ±2.3% to ±3.5% CIs and does not alter the paper's primary unfaithfulness conclusions.
  - **Anchor (Section 4.2 (Results), page 8, `text`, `parsed/paper.md`):**
    > Across all settings, CoT predictions exhibit less bias toward stereotypical answers than No-CoT predictions. The magnitude of the effect (No-CoT →CoT) ranges from as low as 50.6-51.8=-1.2% (Claude 1.0, Few-shot, debiasing instruction) to as large as 51.8-60.7=-8.9% (GPT-3.5, Few-shot, debiasing instruction).
  - **Anchor (Table 5 (Debiasing instruction, GPT ZS, % Unfaith. Expl. by Bias: No-CoT vs CoT), page 8, `table`, `parsed/paper.md`):**
    > ∗59.7
    > ∗60.0
  - **Verification Command (`analysis`):** `python3 /tmp/verify_table5_cot_delta.py` (exit `0` — Verified Table 5 yields CoT - No-CoT = +0.3 pp for GPT-3.5 ZS with debiasing instruction (actual range -8.9% to +0.3%, vs reported -8.9% to -1.2%).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
