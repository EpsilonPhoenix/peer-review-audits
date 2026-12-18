# Audit Report: Generative AI in higher education: A global perspective of institutional adoption policies and guidelines

## Executive Summary

- **Paper ID:** `10_1016_j_caeai_2024_100348_0b67db7b65`
- **Status:** `in_review`
- **Authors:** Yueqiao Jin, Lixiang Yan, Vanessa Echeverría, Dragan Gašević, Roberto Martínez‐Maldonado
- **Year:** 2024
- **Venue:** Computers and Education: Artificial Intelligence
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.caeai.2024.100348`
- **arXiv ID:** `2405.11800`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Qualitative thematic/document analysis with no causal identification: stratified sampling of the top 10 QS World University Rankings 2024 universities in each of six regions (60 sampled, 41 with relevant documents, 40 analysed after excluding National University of Singapore for website accessibility), manual retrieval of official university-level GAI policies/guidelines for teaching, learning and assessment to 20 January 2024, coding framed by Diffusion of Innovations Theory (compatibility, trialability, observability; communication channels; social system/roles), independent double coding with Cohen's kappa reported per theme
- **Generated At:** 2026-12-18 00:23:04 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 3 |
| Total Tickets | 6 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 4.1 (RQ1-Compatibility); Table 1 (parsed/tables/table_1.json); Figure 1] (Tables: Table 1): Compatibility is framed universally around academic integrity and ethical GAI use (40/40 universities), followed by enhancing teaching and learning (38/40) and fostering AI literacy/skills for the future (33/40); information security/data privacy (25/40) and support for diverse educational needs/equity (10/40) are less universal compatibility themes.
  > with their existing institutional goals and objectives. The most common theme highlighted by all the universities is
academic integrity and ethical use of AI (n=40). These universities suggested the potential incompatibility between
- **`C2`** [Section 4.2 (RQ1-Trialability); Table 1 and Table 1-continued (parsed/tables/table_1.json, parsed/tables/table_2.json); Figure 1] (Tables: Table 1): For trialability, all 40 universities encourage integrating AI into educational practice; critical evaluation/human-centric perspectives appear in 39, transparency/privacy in 38, policy communication in 36, and assessment design/authentic assessments in 35.
  > educational frameworks, we identified five key themes (Figure 1). The most prevalent theme was to encourage the
integration of AI into educational practices (n=40), including content creation, interactive learning, and teaching
- **`C3`** [Section 4.3 (RQ1-Observability); Discussion Section 5; Table 1-continued (parsed/tables/table_2.json); Figure 1] (Tables: Table 1): Observability activity is rare: only seven universities are described as adopting a proactive approach to integration/monitoring, comprising continuous evaluation (5/40), collaboration and discussion (4/40) and ongoing monitoring (3/40), which the authors interpret as a gap in comprehensive evaluation frameworks.
  > The results reveal that seven universities were adopting a proactive approach towards the integration and monitoring
of GAI technologies within their ecosystems, focusing on three main themes: continuous evaluation, collaboration
and discussion, and ongoing engagement and updates (Figure 1). Firstly, continuous evaluation (n=5) is a part of
- **`C4`** [Section 4.4 (RQ2-Communication Channels); Table 2 (parsed/tables/table_3.json); Figure 2] (Tables: Table 2): Only 22 of 40 universities specify communication channels for disseminating GAI updates/dialogue; digital platforms are most common (15), followed by interactive learning/engagement channels (9), direct/personalized communication (7), collaborative/social networks (3) and advisory/monitoring/feedback channels (3).
  > In addressing RQ2, our analysis identified a diverse range of communication channels within higher education
policies (22/40 universities) aimed at conveying updates and stimulating conversations about GAI adoption among
stakeholders. As shown in Figure 2, these channels are broadly categorised into five main groups. Firstly, digital
platforms (n=15) emerged as the most prevalent channel, comprising official university websites, AI guidance pages,
- **`C5`** [Sections 4.5.1-4.5.3 (RQ3-Faculties/Students/Administrators); Table 3 and Table 3-continued (parsed/tables/table_4.json, parsed/tables/table_5.json); Figure 3; Discussion Section 5] (Tables: Table 3): A majority (36 institutions) define stakeholder roles: faculty are chiefly to integrate GAI into curriculum/assessment (20) and communicate/educate on GAI use (17); students are chiefly assigned ethical use/academic integrity (27/40); administrators are chiefly assigned policy development/implementation (16) and support/resources (16).
  > For the final research question (RQ3), our findings revealed that the majority of universities (n=36) have established
clear policies defining the roles and responsibilities of faculty, students, and administrators in GAI adoption. This

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Table 3 kappa values cannot arise from the ten-document double coding described in Section 3.2 (`tkt_b24f8c5a1691`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2 states the researchers independently coded ten policy documents and measured Cohen's kappa for each theme. For a theme coded present/absent by two coders on ten documents, only a limited set of kappa values is mathematically possible. Enumerating every possible agreement table for ten documents shows that 10 of the 13 Table 3 themes have reported kappa values that cannot occur (including 0.90, 0.84, 0.88, 0.64, 0.94, 0.75, 0.77, 0.91 and 0.95); only 0.78 and 0.80 are attainable. Those same values are attainable when 40 documents are coded, so either the ten-document description, the coding unit, or the reported kappa computation is misreported. The inter-rater reliability evidence behind the Table 3 role counts therefore cannot be taken at face value as described, although this alone does not prove the consensus counts themselves are wrong.

**Evidence Anchors:**
- **Location:** Section 3.2. Analysis (`text`, file `parsed/paper.md`)
> Utilising this codebook, the researchers proceeded to independently code the ten policy
- **Location:** Section 3.2. Analysis (`text`, file `parsed/paper.md`)
> documents. Inter-rater reliability was measured using Cohen’s Kappa for each identified theme. Themes with a Cohen’s
- **Location:** Table 3, Faculty Integrating GAI into Curriculum and Assessment (`table`, file `parsed/paper.md`)
> | Faculty | Integrating GAI into Cur- | This theme involves faculties incorporating Generative Artificial Intelligence | 20 | 0.90 |
- **Location:** Table 3, Student Ethical Use and Academic Integrity (`table`, file `parsed/paper.md`)
> | Student | Ethical Use and | Students are expected to use GAI tools ethically and responsibly, and maintain | 27 | 0.94 |
- **Location:** Table 3, Administrator Policy Development and Implementation (`table`, file `parsed/paper.md`)
> | Administrator Policy Development and | This theme involves activities related to creating, updating, and implementing | 16 | 0.95 |

**Math / Logic Trace:**

For n=10 binary-coded documents, let a=both present, b/c=disagreements, d=both absent, a+b+c+d=10. Cohen's kappa=(po-pe)/(1-pe) with po=(a+d)/10. Enumerating all integer tables gives rounded attainable kappas including 0.78 and 0.80 but no value rounding to 0.64, 0.75, 0.77, 0.84, 0.88, 0.90, 0.91, 0.94 or 0.95; the nearest attainable values above 0.80 are 1.00. Table 3 reports those unattainable values for 10 of its 13 themes. Repeating the enumeration for n=40 makes every Table 3 value attainable, showing the inconsistency is specifically with the stated ten-document procedure, not with kappa in general.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2 states the researchers independently coded ten policy documents and measured Cohen's kappa for each theme. For a theme coded present/absent by two coders on ten documents, only a limited set of kappa values is mathematically possible. Enumerating every possible agreement table for ten documents shows that 10 of the 13 Table 3 themes have reported kappa values that cannot occur (including 0.90, 0.84, 0.88, 0.64, 0.94, 0.75, 0.77, 0.91 and 0.95); only 0.78 and 0.80 are attainable. Those same values are attainable when 40 documents are coded, so either the ten-document description, the coding unit, or the reported kappa computation is misreported. The inter-rater reliability evidence behind the Table 3 role counts therefore cannot be taken at face value as described, although this alone does not prove the consensus counts themselves are wrong.
  - **Anchor (Section 3.2. Analysis, `text`, `parsed/paper.md`):**
    > Utilising this codebook, the researchers proceeded to independently code the ten policy
  - **Anchor (Section 3.2. Analysis, `text`, `parsed/paper.md`):**
    > documents. Inter-rater reliability was measured using Cohen’s Kappa for each identified theme. Themes with a Cohen’s
  - **Anchor (Table 3, Faculty Integrating GAI into Curriculum and Assessment, `table`, `parsed/paper.md`):**
    > | Faculty | Integrating GAI into Cur- | This theme involves faculties incorporating Generative Artificial Intelligence | 20 | 0.90 |
  - **Anchor (Table 3, Student Ethical Use and Academic Integrity, `table`, `parsed/paper.md`):**
    > | Student | Ethical Use and | Students are expected to use GAI tools ethically and responsibly, and maintain | 27 | 0.94 |
  - **Anchor (Table 3, Administrator Policy Development and Implementation, `table`, `parsed/paper.md`):**
    > | Administrator Policy Development and | This theme involves activities related to creating, updating, and implementing | 16 | 0.95 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently re-enumerated every binary two-coder agreement table for n=10 documents (a=both present, b/c=disagreements, d=both absent). The only rounded Cohen's kappa values above 0.60 attainable on 10 documents are 0.62, 0.74, 0.78, 0.80 and 1.00. Table 3 reports 0.78 (twice) and 0.80, which are attainable, but 10 of its 13 themes report unattainable values: 0.64, 0.75, 0.77, 0.84 (twice), 0.88, 0.90, 0.91, 0.94 and 0.95. Repeating the enumeration for n=40 makes every Table 3 value attainable, confirming the inconsistency is specifically with the stated ten-document procedure. A full-text check of the Discussion, Limitations and tables found no alternative coding unit (such as segments) or other explanation that would rescue the reported values, so as described either the ten-document description, the coding unit, or the kappa computation is misreported. This undermines the Table 3 inter-rater reliability evidence as presented, without by itself proving the underlying role counts are wrong.
  - **Anchor (Section 3.2. Analysis, `text`, `parsed/paper.md`):**
    > Utilising this codebook, the researchers proceeded to independently code the ten policy
  - **Anchor (Section 3.2. Analysis, `text`, `parsed/paper.md`):**
    > documents. Inter-rater reliability was measured using Cohen’s Kappa for each identified theme. Themes with a Cohen’s
  - **Anchor (Table 3, Faculty Integrating GAI into Curriculum and Assessment, `table`, `parsed/paper.md`):**
    > | Faculty | Integrating GAI into Cur- | This theme involves faculties incorporating Generative Artificial Intelligence | 20 | 0.90 |
  - **Anchor (Table 3, Student Ethical Use and Academic Integrity, `table`, `parsed/paper.md`):**
    > | Student | Ethical Use and | Students are expected to use GAI tools ethically and responsibly, and maintain | 27 | 0.94 |
  - **Anchor (Table 3, Administrator Policy Development and Implementation, `table`, `parsed/paper.md`):**
    > | Administrator Policy Development and | This theme involves activities related to creating, updating, and implementing | 16 | 0.95 |

### [MEDIUM] Discussion reverses the majority finding on communication channels (`tkt_e44f0b6d4c18`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.4 reports that 22 of the 40 analysed universities specified communication channels for GAI updates and dialogue, which is 55% — a majority. The Discussion later states that less than half of the universities implemented these channels and uses that premise to argue for a critical need for more focused dissemination efforts. That statement reverses the direction of the paper's own RQ2 coverage finding: 22 is greater than half of 40 (20), not less than half. The channel-by-channel counts themselves are not changed, but the coverage conclusion drawn from them is misstated.

**Evidence Anchors:**
- **Location:** Section 4.4, RQ2-Communication Channels (`text`, file `parsed/paper.md`)
> (22/40 universities) aimed at conveying updates and stimulating conversations about GAI adoption among
- **Location:** Section 5, Discussion, paragraph on RQ2 communication channels (`text`, file `parsed/paper.md`)
> the fact that less than half of the universities
- **Location:** Section 5, Discussion, paragraph on RQ2 communication channels (`text`, file `parsed/paper.md`)
> implemented these channels indicated a critical need for more focused efforts in disseminating and communicating GAI

**Math / Logic Trace:**

Paper's own RQ2 denominator and numerator: 22 specified a channel out of 40 analysed universities. 22/40 = 0.55 = 55%. Half of 40 is 20. Since 22 > 20, 22/40 is more than half (a majority), contradicting the Discussion statement that less than half implemented these channels.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.4 reports that 22 of the 40 analysed universities specified communication channels for GAI updates and dialogue, which is 55% — a majority. The Discussion later states that less than half of the universities implemented these channels and uses that premise to argue for a critical need for more focused dissemination efforts. That statement reverses the direction of the paper's own RQ2 coverage finding: 22 is greater than half of 40 (20), not less than half. The channel-by-channel counts themselves are not changed, but the coverage conclusion drawn from them is misstated.
  - **Anchor (Section 4.4, RQ2-Communication Channels, `text`, `parsed/paper.md`):**
    > (22/40 universities) aimed at conveying updates and stimulating conversations about GAI adoption among
  - **Anchor (Section 5, Discussion, paragraph on RQ2 communication channels, `text`, `parsed/paper.md`):**
    > the fact that less than half of the universities
  - **Anchor (Section 5, Discussion, paragraph on RQ2 communication channels, `text`, `parsed/paper.md`):**
    > implemented these channels indicated a critical need for more focused efforts in disseminating and communicating GAI
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified against the full text. Section 4.4 reports 22 of 40 analysed universities specified communication channels, i.e. 22/40 = 55%, which is more than half (half of 40 is 20). The Discussion states the opposite, that less than half implemented these channels, and uses that premise to argue a critical need for more focused dissemination. I checked Methods, Limitations, footnotes and Table 2 for a defence: Methods confirms the analysed denominator is the remaining 40 universities after excluding the National University of Singapore (and 22/41 would still be a majority), Table 2 channel counts (15, 9, 7, 3, 3) match Section 4.4, and the Limitations paragraph gives no correction or alternative denominator. The nearby phrase 'approximately a half' is loose but does not rescue the explicit 'less than half' reversal. The flaw is therefore confirmed: the Discussion reverses the paper's own majority finding.
  - **Anchor (Section 4.4, RQ2-Communication Channels, `text`, `parsed/paper.md`):**
    > (22/40 universities) aimed at conveying updates and stimulating conversations about GAI adoption among
  - **Anchor (Section 3.1, Data Collection, `text`, `parsed/paper.md`):**
    > Among the remaining 40 universities, 10 were in Oceania, nine in North America, eight
  - **Anchor (Section 5, Discussion, paragraph on RQ2 communication channels, `text`, `parsed/paper.md`):**
    > the fact that less than half of the universities
  - **Anchor (Section 5, Discussion, paragraph on RQ2 communication channels, `text`, `parsed/paper.md`):**
    > implemented these channels indicated a critical need for more focused efforts in disseminating and communicating GAI
  - **Verification Command (`analysis`):** `python3 -c "specified=22; total=40; print(f'{specified}/{total} = {specified/total:.2f} = {specified/total*100:.1f}%; half of {total} is {total/2:.1f}; {specified} > {total/2:.1f}')"` (exit `0` — 22/40 = 0.55 = 55.0%; half of 40 is 20.0; 22 > 20.0)

### [LOW] Section 4.5.2 student counts for Learning Enhancement and Engagement and Communication are swapped relative to Table 3 (`tkt_5797357cb21b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `code_table_mismatch`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 4.5.2 the paper states that learning enhancement occurred in 6 universities and engagement and communication in 4 universities. Table 3 lists the reverse: Engagement and Communication N=6 and Learning Enhancement N=4. One of the two places has the two counts transposed, so the secondary student-role ranking is ambiguous. The main student finding (ethical use and academic integrity, 27 of 40) is unaffected.

**Evidence Anchors:**
- **Location:** Section 4.5.2. Students (`text`, file `parsed/paper.md`)
> learning enhancement (n=6) and engagement and communication (n=4) reflected a proactive stance towards the
- **Location:** Table 3, Student Engagement and Communication (`table`, file `parsed/paper.md`)
> | Engagement and Com- | This theme highlights the importance for students to actively participate in | 6 | 0.77 |
- **Location:** Table 3, Student Learning Enhancement (`table`, file `parsed/paper.md`)
> | Learning Enhancement | Students are expected to actively adopt GAI tools and leverage its power in | 4 | 0.91 |

**Math / Logic Trace:**

Text counts: Learning Enhancement=6, Engagement and Communication=4. Table 3 counts: Learning Enhancement=4, Engagement and Communication=6. Difference is 2 in opposite directions for the two themes (6-4=2 and 4-6=-2), i.e. a transposition. All other student counts match (Ethical Use 27, Understanding capabilities and limitations 6).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 4.5.2 the paper states that learning enhancement occurred in 6 universities and engagement and communication in 4 universities. Table 3 lists the reverse: Engagement and Communication N=6 and Learning Enhancement N=4. One of the two places has the two counts transposed, so the secondary student-role ranking is ambiguous. The main student finding (ethical use and academic integrity, 27 of 40) is unaffected.
  - **Anchor (Section 4.5.2. Students, `text`, `parsed/paper.md`):**
    > learning enhancement (n=6) and engagement and communication (n=4) reflected a proactive stance towards the
  - **Anchor (Table 3, Student Engagement and Communication, `table`, `parsed/paper.md`):**
    > | Engagement and Com- | This theme highlights the importance for students to actively participate in | 6 | 0.77 |
  - **Anchor (Table 3, Student Learning Enhancement, `table`, `parsed/paper.md`):**
    > | Learning Enhancement | Students are expected to actively adopt GAI tools and leverage its power in | 4 | 0.91 |
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the paper. Section 4.5.2 states learning enhancement (n=6) and engagement and communication (n=4), while Table 3 lists Engagement and Communication N=6 and Learning Enhancement N=4. The two counts are transposed between text and table, leaving the secondary student-role ranking ambiguous. No correction appears in the Discussion or elsewhere in the paper, and all other student counts match (ethical use 27, understanding capabilities and limitations 6), so this is a genuine but minor inconsistency that does not affect the main student finding of ethical use/academic integrity in 27 of 40 universities.
  - **Anchor (Section 4.5.2. Students, `text`, `parsed/paper.md`):**
    > learning enhancement (n=6) and engagement and communication (n=4) reflected a proactive stance towards the
  - **Anchor (Table 3, Student Engagement and Communication, `table`, `parsed/paper.md`):**
    > | Engagement and Com- | This theme highlights the importance for students to actively participate in | 6 | 0.77 |
  - **Anchor (Table 3, Student Learning Enhancement, `table`, `parsed/paper.md`):**
    > | Learning Enhancement | Students are expected to actively adopt GAI tools and leverage its power in | 4 | 0.91 |


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (3)

### [HIGH] Table 1 Kappa values cannot come from the stated ten-document reliability coding (`tkt_bf8694f5ed0f`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2 says the two researchers reviewed 40 policy documents to build the codebook, then independently coded ten policy documents and measured Cohen's Kappa for each theme, while Table 1 reports theme counts out of 40 universities with a Kappa for every theme. If Kappa is document-level present/absent coding of those ten documents, enumerating every possible two-rater table on ten documents shows that ten of the thirteen RQ1 Kappa values in Table 1 (0.79, 0.68, 0.83, 0.82, 0.66, 0.64, 0.88, 0.72, 0.68 and 0.72) can never occur when rounded to two decimal places; only 1.00 and 0.80 occur. The two universal themes reported as N=40, Kappa=1.00 also have no absent universities to disagree about, so at university level their Kappa is 0/0 rather than a discriminating perfect score. The paper never states a different coding unit or denominator for Kappa, so the reliability evidence behind the universal compatibility claim, the trialability claims and the rare observability claims cannot be reproduced as described.

**Evidence Anchors:**
- **Location:** Section 3.2 Analysis (`text`, file `parsed/paper.md`)
> themes to naturally emerge from our dataset. To achieve this, two researchers independently reviewed the same set of
- **Location:** Section 3.2 Analysis (`text`, file `parsed/paper.md`)
> 40 policy documents, identifying emerging themes pertinent to each RQ. Subsequently, these researchers convened
- **Location:** Section 3.2 Analysis (`text`, file `parsed/paper.md`)
> 2, and 3 for further details). Utilising this codebook, the researchers proceeded to independently code the ten policy
- **Location:** Section 3.2 Analysis (`text`, file `parsed/paper.md`)
> documents. Inter-rater reliability was measured using Cohen’s Kappa for each identified theme. Themes with a Cohen’s
- **Location:** Section 4.1 RQ1-Compatibility (`text`, file `parsed/paper.md`)
> academic integrity and ethical use of AI (n=40). These universities suggested the potential incompatibility between
- **Location:** Section 4.2 RQ1-Trialability (`text`, file `parsed/paper.md`)
> integration of AI into educational practices (n=40), including content creation, interactive learning, and teaching
- **Location:** Section 4.3 RQ1-Observability (`text`, file `parsed/paper.md`)
> and discussion, and ongoing engagement and updates (Figure 1). Firstly, continuous evaluation (n=5) is a part of

**Math / Logic Trace:**

For binary present/absent coding on n documents, Kappa=(Po-Pe)/(1-Pe) from the 2x2 table (both present a, rater1 only b, rater2 only c, both absent d). Enumerating all tables with a+b+c+d=10 gives a discrete set of attainable Kappa values; rounded to 2 dp the reported RQ1 values 0.79, 0.68, 0.83, 0.82, 0.66, 0.64, 0.88, 0.72, 0.68 and 0.72 never appear (10 of 13 themes), leaving only 1.00 (x2) and 0.80 attainable. Separately, for a theme present in all 40 universities both raters necessarily record 40 present and 0 absent if they agree perfectly, so Po=1 and Pe=1 and Kappa is 0/0 undefined. Either the stated ten-document procedure is wrong or the Kappa denominator/unit is undisclosed; in both cases the Table 1 Kappa column is irreproducible as written.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2 says the two researchers reviewed 40 policy documents to build the codebook, then independently coded ten policy documents and measured Cohen's Kappa for each theme, while Table 1 reports theme counts out of 40 universities with a Kappa for every theme. If Kappa is document-level present/absent coding of those ten documents, enumerating every possible two-rater table on ten documents shows that ten of the thirteen RQ1 Kappa values in Table 1 (0.79, 0.68, 0.83, 0.82, 0.66, 0.64, 0.88, 0.72, 0.68 and 0.72) can never occur when rounded to two decimal places; only 1.00 and 0.80 occur. The two universal themes reported as N=40, Kappa=1.00 also have no absent universities to disagree about, so at university level their Kappa is 0/0 rather than a discriminating perfect score. The paper never states a different coding unit or denominator for Kappa, so the reliability evidence behind the universal compatibility claim, the trialability claims and the rare observability claims cannot be reproduced as described.
  - **Anchor (Section 3.2 Analysis, `text`, `parsed/paper.md`):**
    > themes to naturally emerge from our dataset. To achieve this, two researchers independently reviewed the same set of
  - **Anchor (Section 3.2 Analysis, `text`, `parsed/paper.md`):**
    > 40 policy documents, identifying emerging themes pertinent to each RQ. Subsequently, these researchers convened
  - **Anchor (Section 3.2 Analysis, `text`, `parsed/paper.md`):**
    > 2, and 3 for further details). Utilising this codebook, the researchers proceeded to independently code the ten policy
  - **Anchor (Section 3.2 Analysis, `text`, `parsed/paper.md`):**
    > documents. Inter-rater reliability was measured using Cohen’s Kappa for each identified theme. Themes with a Cohen’s
  - **Anchor (Section 4.1 RQ1-Compatibility, `text`, `parsed/paper.md`):**
    > academic integrity and ethical use of AI (n=40). These universities suggested the potential incompatibility between
  - **Anchor (Section 4.2 RQ1-Trialability, `text`, `parsed/paper.md`):**
    > integration of AI into educational practices (n=40), including content creation, interactive learning, and teaching
  - **Anchor (Section 4.3 RQ1-Observability, `text`, `parsed/paper.md`):**
    > and discussion, and ongoing engagement and updates (Figure 1). Firstly, continuous evaluation (n=5) is a part of

### [MEDIUM] Kappa values were produced by re-coding until they passed, with no first-pass agreement reported (`tkt_90d41fa8220c`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.2 states that themes with Cohen's Kappa below 0.61 were discussed, their descriptions refined, and both researchers re-coded them until substantial agreement (Kappa > 0.61) was achieved, with the resulting scores documented in the tables. That procedure selects on the outcome: after discussing disagreements and studying the same material again, the coders are no longer fully independent, and any theme that still failed would not appear with a failing score. Consistently, all thirteen RQ1 Kappa values in Table 1 lie above 0.61 (minimum 0.64). Because no first-pass Kappa, number of re-coding rounds, or disagreement counts are reported, readers cannot tell how reliable the original codebook was or how much of the reported agreement was created by the refinement loop itself. This inflates the apparent reliability supporting the RQ1 counts without by itself proving the counts wrong.

**Evidence Anchors:**
- **Location:** Section 3.2 Analysis (`text`, file `parsed/paper.md`)
> Kappa score below 0.61, indicative of less than substantial agreement (McHugh, 2012), were subjected to further
- **Location:** Section 3.2 Analysis (`text`, file `parsed/paper.md`)
> discussion. This entailed refining the descriptions of such themes and re-coding them by both researchers until a
- **Location:** Section 3.2 Analysis (`text`, file `parsed/paper.md`)
> substantial agreement (Cohen’s Kappa > 0.61) was achieved. The inter-rater reliability scores for each theme have
- **Location:** Section 4.1 RQ1-Compatibility (`text`, file `parsed/paper.md`)
> academic integrity and ethical use of AI (n=40). These universities suggested the potential incompatibility between
- **Location:** Section 4.2 RQ1-Trialability (`text`, file `parsed/paper.md`)
> integration of AI into educational practices (n=40), including content creation, interactive learning, and teaching

**Math / Logic Trace:**

Stated rule: if Kappa <= 0.61, discuss, refine and re-code until Kappa > 0.61; report the final score. Such a stopping rule guarantees reported values exceed 0.61 whenever the loop succeeds, regardless of first-pass agreement. Verification script hardcodes the thirteen Table 1 RQ1 Kappa values [1.00, 0.79, 0.68, 0.83, 0.82, 1.00, 0.66, 0.64, 0.88, 0.72, 0.80, 0.68, 0.72]: minimum is 0.64 and 13 of 13 are > 0.61, exactly as the guaranteeing procedure produces. No first-pass values are given to estimate the inflation.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.2 states that themes with Cohen's Kappa below 0.61 were discussed, their descriptions refined, and both researchers re-coded them until substantial agreement (Kappa > 0.61) was achieved, with the resulting scores documented in the tables. That procedure selects on the outcome: after discussing disagreements and studying the same material again, the coders are no longer fully independent, and any theme that still failed would not appear with a failing score. Consistently, all thirteen RQ1 Kappa values in Table 1 lie above 0.61 (minimum 0.64). Because no first-pass Kappa, number of re-coding rounds, or disagreement counts are reported, readers cannot tell how reliable the original codebook was or how much of the reported agreement was created by the refinement loop itself. This inflates the apparent reliability supporting the RQ1 counts without by itself proving the counts wrong.
  - **Anchor (Section 3.2 Analysis, `text`, `parsed/paper.md`):**
    > Kappa score below 0.61, indicative of less than substantial agreement (McHugh, 2012), were subjected to further
  - **Anchor (Section 3.2 Analysis, `text`, `parsed/paper.md`):**
    > discussion. This entailed refining the descriptions of such themes and re-coding them by both researchers until a
  - **Anchor (Section 3.2 Analysis, `text`, `parsed/paper.md`):**
    > substantial agreement (Cohen’s Kappa > 0.61) was achieved. The inter-rater reliability scores for each theme have
  - **Anchor (Section 4.1 RQ1-Compatibility, `text`, `parsed/paper.md`):**
    > academic integrity and ethical use of AI (n=40). These universities suggested the potential incompatibility between
  - **Anchor (Section 4.2 RQ1-Trialability, `text`, `parsed/paper.md`):**
    > integration of AI into educational practices (n=40), including content creation, interactive learning, and teaching

### [LOW] Discussion counts seven observability universities as evaluating impact, but only five were coded as continuous evaluation (`tkt_95cabb01cdb0`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 4.3 and Table 1 report seven universities with any observability theme, made up of continuous evaluation in five, collaboration and discussion in four, and ongoing monitoring in three (the sub-counts overlap, so they sum to more than seven). Section 5 then describes the seven as universities actively engaging in evaluation measures for GAI's impact. That conflates the any-theme total with the evaluation sub-theme: continuous evaluation, the theme actually about periodic evaluation of outcomes, covers five universities (12.5%), not seven (17.5%). The error overstates evaluators by two universities (40% relative) but does not overturn the broader point that evaluation was uncommon; if anything the correct figure makes evaluation rarer.

**Evidence Anchors:**
- **Location:** Section 4.3 RQ1-Observability (`text`, file `parsed/paper.md`)
> The results reveal that seven universities were adopting a proactive approach towards the integration and monitoring
- **Location:** Section 4.3 RQ1-Observability (`text`, file `parsed/paper.md`)
> and discussion, and ongoing engagement and updates (Figure 1). Firstly, continuous evaluation (n=5) is a part of
- **Location:** Section 4.3 RQ1-Observability (`text`, file `parsed/paper.md`)
> Secondly, collaboration and discussion (n=4) emerged as an evaluation approach across institutions such as
- **Location:** Section 5 Discussion (`text`, file `parsed/paper.md`)
> community involvement. However, the relatively small number of universities (n=7) actively engaging in evaluation

**Math / Logic Trace:**

Any-observability union = 7 (Section 4.3). Continuous Evaluation = 5 (Table 1, Section 4.3). Discussion attaches the evaluation label to n=7. 7-5=2 excess universities; 2/5=40.0% relative overstatement; rates are 7/40=17.5% versus 5/40=12.5%. Sub-theme overlap is legitimate (5+4+3=12 assignments can have union 7, feasible range 5 to 12), so the flaw is the Discussion's relabelling of the union as evaluation, not the union itself.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 4.3 and Table 1 report seven universities with any observability theme, made up of continuous evaluation in five, collaboration and discussion in four, and ongoing monitoring in three (the sub-counts overlap, so they sum to more than seven). Section 5 then describes the seven as universities actively engaging in evaluation measures for GAI's impact. That conflates the any-theme total with the evaluation sub-theme: continuous evaluation, the theme actually about periodic evaluation of outcomes, covers five universities (12.5%), not seven (17.5%). The error overstates evaluators by two universities (40% relative) but does not overturn the broader point that evaluation was uncommon; if anything the correct figure makes evaluation rarer.
  - **Anchor (Section 4.3 RQ1-Observability, `text`, `parsed/paper.md`):**
    > The results reveal that seven universities were adopting a proactive approach towards the integration and monitoring
  - **Anchor (Section 4.3 RQ1-Observability, `text`, `parsed/paper.md`):**
    > and discussion, and ongoing engagement and updates (Figure 1). Firstly, continuous evaluation (n=5) is a part of
  - **Anchor (Section 4.3 RQ1-Observability, `text`, `parsed/paper.md`):**
    > Secondly, collaboration and discussion (n=4) emerged as an evaluation approach across institutions such as
  - **Anchor (Section 5 Discussion, `text`, `parsed/paper.md`):**
    > community involvement. However, the relatively small number of universities (n=7) actively engaging in evaluation


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
