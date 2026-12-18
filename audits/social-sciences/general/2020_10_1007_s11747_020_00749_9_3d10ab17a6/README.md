# Audit Report: A strategic framework for artificial intelligence in marketing

## Executive Summary

- **Paper ID:** `10_1007_s11747_020_00749_9_3d10ab17a6`
- **Status:** `completed`
- **Authors:** Ming‐Hui Huang, Roland T. Rust
- **Year:** 2020
- **Venue:** Journal of the Academy of Marketing Science
- **Discipline:** Social Sciences
- **DOI:** `10.1007/s11747-020-00749-9`
- **Paper Type:** `theoretical_formal`
- **Identification Strategy:** None - conceptual/theoretical framework development based on narrative literature synthesis and illustrative practice examples; no empirical causal identification strategy (no RCT, IV, DiD, RDD, or regression design)
- **Generated At:** 2026-12-17 23:34:45 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Abstract; Conceptual foundation - The strategic AI framework (Fig. 1, Table 1)] (Tables: Table 1, Table 3): At the marketing research stage, mechanical AI is for data collection, thinking AI is for market analysis, and feeling AI is for customer understanding.
  > mechanical AI can be used for data collection, thinking AI for market analysis, and feeling AI for customer understanding.
- **`C2`** [Abstract; Marketing strategy (STP) section (Fig. 1, Table 1)] (Tables: Table 1, Table 3, Table 4): At the marketing strategy (STP) stage, mechanical AI is for segmentation (segment recognition), thinking AI is for targeting (segment recommendation), and feeling AI is for positioning (segment resonance).
  > marketing strategy (STP) stage, mechanical AI can be used for segmentation (segment recognition), thinking AI for targeting
- **`C3`** [Abstract; Marketing action section (Fig. 1, Tables 1, 2 and 4)] (Tables: Table 1, Table 2, Table 4): At the marketing action stage, mechanical AI delivers standardization, thinking AI delivers personalization, and feeling AI delivers relationalization, applied across the marketing 4Ps/4Cs.
  > can be used for standardization, thinking AI for personalization, and feeling AI for relationalization.
- **`C4`** [Introduction; Contributions and Managerial implications (Tables 3 and 4)] (Tables: Table 3, Table 4): The three-stage framework can be used for strategic marketing planning, for organizing existing AI marketing studies, and for identifying research gaps in AI marketing.
  > studies, and for identifying research gaps in AI marketing.
- **`C5`** [Conceptual foundation - Multiple AI intelligences; Limitations of feeling AI; Directions for future research] (Tables: Table 1, Table 3): The framework is qualified by the limitation that true feeling AI does not yet exist, so current applications substitute thinking or mechanical AI for feeling tasks and assignments are purpose-based.
  > given that we do not have true feeling AI yet.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Ten cited works lack matching reference-list entries (`tkt_799fc1d345f7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** This conceptual paper organizes prior artificial intelligence research in Table 3 and also cites studies in the body text. Ten distinct cited works have no matching entry in the paper's reference list: Antons and Breidbach (2018), cited in the product discussion and in Table 3, and, in Table 3, Chen, Iyengar, and Iyengar (2017), Chen et al. (2019), Danaher et al. (2020), Glushko and Nomorosa (2013), Kietzmann et al. (2018), Kim, Barasz, and John (2019), Lu, Xiao, and Ding (2016), Overgoor et al. (2019), and Ramaswamy and DeClerck (2018). The closest entries are different works: the reference list's Chen entry is a 2020 cancer-outreach paper, and its Kim (2019) entry is a robot paper by Kim, Schmitt, and Thalmann, not the Kim, Barasz, and John paper described in Table 3. The conceptual mappings are not thereby disproved, but readers cannot locate or verify these ten studies behind the evidence table that supports the paper's claim to organize existing research.

**Evidence Anchors:**
- **Location:** Product/branding section, Thinking AI paragraph (also Table 3, Product/Consumer Personalization cell) (`text`)
> (Antons and Breidbach 2018), adaptive systems can be used
- **Location:** Table 3, Segmentation cell (`table`)
> Iyengar, and Iyengar 2017)
- **Location:** Table 3, Promotion/Communication cell (cited for both media buying and programmatic creative) (`table`)
> process (Chen et al. 2019)
- **Location:** Table 3, Targeting cell (`table`)
> and channel (Danaher et al. 2020)
- **Location:** Table 3, Product/Consumer Relationalization cell: Glushko and Nomorosa (2013) (`table`)
> (Glushko
- **Location:** Table 3, Promotion/Communication Thinking AI cell (`table`)
> (Kietzmann et al. 2018)
- **Location:** Table 3, Promotion/Communication Feeling AI cell: Kim, Barasz, and John (2019) (`table`)
> concern is heightened (Kim, Barasz,
- **Location:** Table 3, Product/Consumer Personalization cell (also cited as Lu et al. 2016 in the Place/Convenience cell) (`table`)
> systems (Lu, Xiao, and Ding 2016)
- **Location:** Table 3, Market analysis cell (`table`)
> (Overgoor et al. 2019)
- **Location:** Table 3, Customer understanding cell: Ramaswamy and DeClerck (2018) (`table`)
> customer perceptions (Ramaswamy

**Math / Logic Trace:**

Extracted every unique author-year citation string from the body text and Tables 1-4 (104 strings; the Lu, Xiao, and Ding (2016) work also appears in the short form Lu et al. (2016), giving 10 distinct works to test). Matched each against all 101 reference-list entries by first author and year, and additionally by explicit coauthors where the citation names them. Result: 0 of the 10 have a matching entry. Near-miss checks: the only first-author Chen entry is Chen et al. (2020), so Chen, Iyengar, and Iyengar (2017) and Chen et al. (2019) do not match; the only Kim (2019) entry has coauthors Schmitt and Thalmann, so Kim, Barasz, and John (2019) does not match; Lu has no first-author entry (Lu appears only as a coauthor of Wirtz et al. 2018); Antons, Danaher, Glushko, Kietzmann, Overgoor, and Ramaswamy have no first-author entry at any year. The verification script hardcodes the 101 reference entries and the 10 cited works and prints 'Without matching reference entry: 10'.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** This conceptual paper organizes prior artificial intelligence research in Table 3 and also cites studies in the body text. Ten distinct cited works have no matching entry in the paper's reference list: Antons and Breidbach (2018), cited in the product discussion and in Table 3, and, in Table 3, Chen, Iyengar, and Iyengar (2017), Chen et al. (2019), Danaher et al. (2020), Glushko and Nomorosa (2013), Kietzmann et al. (2018), Kim, Barasz, and John (2019), Lu, Xiao, and Ding (2016), Overgoor et al. (2019), and Ramaswamy and DeClerck (2018). The closest entries are different works: the reference list's Chen entry is a 2020 cancer-outreach paper, and its Kim (2019) entry is a robot paper by Kim, Schmitt, and Thalmann, not the Kim, Barasz, and John paper described in Table 3. The conceptual mappings are not thereby disproved, but readers cannot locate or verify these ten studies behind the evidence table that supports the paper's claim to organize existing research.
  - **Anchor (Product/branding section, Thinking AI paragraph (also Table 3, Product/Consumer Personalization cell), `text`):**
    > (Antons and Breidbach 2018), adaptive systems can be used
  - **Anchor (Table 3, Segmentation cell, `table`):**
    > Iyengar, and Iyengar 2017)
  - **Anchor (Table 3, Promotion/Communication cell (cited for both media buying and programmatic creative), `table`):**
    > process (Chen et al. 2019)
  - **Anchor (Table 3, Targeting cell, `table`):**
    > and channel (Danaher et al. 2020)
  - **Anchor (Table 3, Product/Consumer Relationalization cell: Glushko and Nomorosa (2013), `table`):**
    > (Glushko
  - **Anchor (Table 3, Promotion/Communication Thinking AI cell, `table`):**
    > (Kietzmann et al. 2018)
  - **Anchor (Table 3, Promotion/Communication Feeling AI cell: Kim, Barasz, and John (2019), `table`):**
    > concern is heightened (Kim, Barasz,
  - **Anchor (Table 3, Product/Consumer Personalization cell (also cited as Lu et al. 2016 in the Place/Convenience cell), `table`):**
    > systems (Lu, Xiao, and Ding 2016)
  - **Anchor (Table 3, Market analysis cell, `table`):**
    > (Overgoor et al. 2019)
  - **Anchor (Table 3, Customer understanding cell: Ramaswamy and DeClerck (2018), `table`):**
    > customer perceptions (Ramaswamy
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** I independently verified this ticket against the full manuscript, Tables 1-4, the Discussion and Limitations sections, the footnotes, and the parsed reference list, and found no valid defence. Each of the ten cited works appears in the body text or in Table 3, which the paper uses to organise prior AI research, yet none has a matching entry in the reference list. The surnames Antons, Breidbach, Iyengar, Danaher, Glushko, Nomorosa, Kietzmann, Barasz, Xiao, Ding, Overgoor, Ramaswamy and DeClerck do not occur in any reference entry. The near misses are different papers: the only first-author Chen entry is Chen et al. (2020) on cancer outreach, not Chen, Iyengar and Iyengar (2017) or Chen et al. (2019); the only Kim (2019) entry is by Kim, Schmitt and Thalmann on consumer robots, not Kim, Barasz and John (2019); and Lu occurs only as a coauthor of Wirtz et al. (2018), not as first author of Lu, Xiao and Ding (2016). Nothing in the limitations discussion or footnotes explains these omissions or says that Table 3 citations are exempt from the reference list. Readers therefore cannot locate or check the ten studies behind a central evidence table, even though this omission by itself does not disprove the conceptual framework.
  - **Anchor (Product/branding section, Thinking AI paragraph (also Table 3, Product/Consumer Personalization cell), `text`):**
    > (Antons and Breidbach 2018), adaptive systems can be used
  - **Anchor (Table 3, Segmentation cell, `table`):**
    > Iyengar, and Iyengar 2017)
  - **Anchor (Table 3, Promotion/Communication cell (cited for both media buying and programmatic creative), `table`):**
    > process (Chen et al. 2019)
  - **Anchor (Table 3, Targeting cell, `table`):**
    > and channel (Danaher et al. 2020)
  - **Anchor (Table 3, Product/Consumer Relationalization cell: Glushko and Nomorosa (2013), `table`):**
    > (Glushko
  - **Anchor (Table 3, Promotion/Communication Thinking AI cell, `table`):**
    > (Kietzmann et al. 2018)
  - **Anchor (Table 3, Promotion/Communication Feeling AI cell: Kim, Barasz, and John (2019), `table`):**
    > concern is heightened (Kim, Barasz,
  - **Anchor (Table 3, Product/Consumer Personalization cell (also cited as Lu et al. 2016 in the Place/Convenience cell), `table`):**
    > systems (Lu, Xiao, and Ding 2016)
  - **Anchor (Table 3, Market analysis cell, `table`):**
    > (Overgoor et al. 2019)
  - **Anchor (Table 3, Customer understanding cell: Ramaswamy and DeClerck (2018), `table`):**
    > customer perceptions (Ramaswamy


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
