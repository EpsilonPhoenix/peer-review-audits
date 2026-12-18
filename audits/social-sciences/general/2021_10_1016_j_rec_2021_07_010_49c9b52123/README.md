# Audit Report: Declaración PRISMA 2020: una guía actualizada para la publicación de revisiones sistemáticas

## Executive Summary

- **Paper ID:** `10_1016_j_rec_2021_07_010_49c9b52123`
- **Status:** `completed`
- **Authors:** Matthew James Page, Joanne E. McKenzie, Patrick M. Bossuyt, Isabelle Boutron, Tammy Hoffmann, Cynthia D. Mulrow, Larissa Shamseer, Jennifer Tetzlaff, Elie A. Akl, Sue Brennan, Roger Chou, Julie Glanville, Jeremy Grimshaw, Asbjørn Hróbjartsson, Manoj Mathew Lalu, Tianjing Li, Elizabeth Loder, Evan Mayo‐Wilson, Steve J McDonald, Luke Aidan McGuinness, Lesley A. Stewart, James Thomas, Andrea C. Tricco, Vivian Andrea Welch, Penny F. Whiting, David Moher
- **Year:** 2021
- **Venue:** Revista Española de Cardiología (English Edition)
- **Discipline:** Social Sciences
- **DOI:** `10.1016/j.rec.2021.07.010`
- **Paper Type:** `methodological`
- **Identification Strategy:** No causal identification strategy. Consensus-based reporting-guideline development following EQUATOR guidance: review of prior reporting-completeness studies and 60 guidance documents, expert online survey, in-person consensus meeting, and iterative coauthor/external feedback. This article is the Spanish translation of the PRISMA 2020 statement (BMJ 2021;372:n71).
- **Generated At:** 2026-12-18 00:25:06 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 5 total (5 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; 'Cómo utilizar PRISMA 2020' (introducing Tabla 1 and Tabla 2)] (Tables: Table 1 (PRISMA 2020 checklist, parsed as table_3/table_4), Table 2 (PRISMA 2020 abstract checklist, parsed as table_5)): PRISMA 2020 replaces PRISMA 2009 and presents a 27-item checklist (in seven sections/domains, with sub-items), an expanded checklist, a PRISMA 2020 abstract checklist, and revised flow diagrams for original and updated systematic reviews.
  > modified to facilitate implementation. In this article, we present the PRISMA 2020 27-item checklist, an
- **`C2`** [Declaración PRISMA 2020 — Alcance de la guía] (Tables: Table 1 (PRISMA 2020 checklist)): PRISMA 2020 is designed primarily for systematic reviews of studies evaluating healthcare intervention effects regardless of included study design, although its items also apply to non-health interventions and many items apply to systematic reviews with other objectives (e.g. aetiology, prevalence, prognosis); it is not intended to guide conduct of reviews or to assess methodological quality.
  > La declaracio ́n PRISMA 2020 ha sido disen ̃ada principalmente para revisiones sistema ́ticas de estudios que evalu ́ an los efectos de
- **`C3`** [Desarrollo de PRISMA 2020; Discusión (summary of development steps)]: PRISMA 2020 was developed by (i) examining studies of reporting transparency/completeness, (ii) reviewing 60 documents providing reporting instructions for systematic reviews, (iii) an online survey of invited systematic-review methodologists and journal editors (110 of 220 invited responded), (iv) a two-day in-person meeting in September 2018 in Edinburgh with 21 members, (v) iterative drafting/feedback in 2019-2020, and (vi) an April 2020 feedback round on a preliminary checklist (feedback from 15 of 22 invited review authors).
  > incompleta. Identificaron posibles modificaciones en la declaracio ́n PRISMA 2009 tras revisar 60 documentos que proporcionan instrucciones para la publicacio ́n de revisiones sistema ́ticas
- **`C4`** [Introducción (discussion of PRISMA 2009 adoption and evidence, references 16-19)]: PRISMA 2009 was widely approved and adopted (published in multiple journals, cited in more than 60,000 reports in Scopus as of August 2020, endorsed by almost 200 journals and systematic-review organisations), and observational evidence suggests its use is associated with more complete reporting of systematic reviews, although adherence could be improved further.
  > sugiere que el uso de la declaracio ́ n PRISMA 2009 esta ́ asociada a publicaciones ma ́s completas de revisiones sistema ́ticas16–19 aunque se podrı ́a hacer ma ́s para mejorar la adhesio ́n a la guı ́a20.
- **`C5`** [Discusión (strategies to increase use of reporting guidelines, reference 65)]: Of 31 proposed interventions to increase adherence to reporting guidelines, only 11 had been evaluated, mainly in observational studies at high risk of bias due to confounding, so it is unclear which strategies should be used to increase uptake/adherence to PRISMA 2020.
  > editoriales)64. Sin embargo, de las 31 intervenciones propuestas para incrementar la adhesio ́n a las guı ́as de presentacio ́n de informes, solo se han evaluado los efectos de 11, principalmente en estudios observacionales con alto riesgo de sesgo debido a confusio ́n

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [LOW] Wrong source number under the abstract checklist in Table 2 (`tkt_98eb8eeac9b6`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The footnote to Table 2 (the 12-item PRISMA 2020 abstract checklist) says the checklist keeps the items from the PRISMA for Abstracts statement published in 2013, but it gives reference 48 for that statement. In the paper's own bibliography, reference 48 is a different 2015 paper about network meta-analysis reporting, while the 2013 PRISMA for Abstracts statement is reference 53. The main text also cites that 2013 statement as reference 53, so the footnote number is internally inconsistent and sends a reader who follows it to an unrelated source. The 12 checklist items themselves are present and unchanged, so the guidance content is not affected.

**Evidence Anchors:**
- **Location:** Table 2 (PRISMA 2020 abstract checklist), footnote (`footnote`, file `parsed/paper.md`)
> * Esta lista de verificacio ́n conserva los mismos ı ́tems que se incluyeron en la declaracio ́n PRISMA para resu ́ menes publicada en 201348
- **Location:** How to use PRISMA 2020 section, introducing Table 2 (`text`, file `parsed/paper.md`)
> de 2013 «PRISMA for
> Abstracts»53
- **Location:** Bibliography, reference 48 (`text`, file `parsed/paper.md`)
> 48. Hutton B, Salanti G, Caldwell DM, et al. The PRISMA extension statement for
>
> reporting of systematic reviews incorporating network meta-analyses of health
> care interventions: checklist and explanations. Ann Intern Med. 2015
- **Location:** Bibliography, reference 53 (`text`, file `parsed/paper.md`)
> 53. Beller EM, Glasziou PP, Altman DG, et al. PRISMA for Abstracts: Reporting System-
>
> atic Reviews in Journal and Conference Abstracts. PLoS Med. 2013

**Math / Logic Trace:**

1) Table 2 footnote states the source is the PRISMA for Abstracts statement published in 2013 and prints reference number 48 after the year. 2) Bibliography entry 48 is Hutton et al., Annals of Internal Medicine 2015, on reporting systematic reviews incorporating network meta-analyses - a different topic and year. 3) Bibliography entry 53 is Beller et al., PLoS Medicine 2013, 'PRISMA for Abstracts: Reporting Systematic Reviews in Journal and Conference Abstracts' - matching the footnote's description. 4) The main text cites that same 2013 statement as reference 53. Therefore 48 != 53: the footnote number does not match the cited source. 5) Table 2 items 1-12 are all present, so this numbering error does not change the checklist content or conclusions; impact is minor.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The footnote to Table 2 (the 12-item PRISMA 2020 abstract checklist) says the checklist keeps the items from the PRISMA for Abstracts statement published in 2013, but it gives reference 48 for that statement. In the paper's own bibliography, reference 48 is a different 2015 paper about network meta-analysis reporting, while the 2013 PRISMA for Abstracts statement is reference 53. The main text also cites that 2013 statement as reference 53, so the footnote number is internally inconsistent and sends a reader who follows it to an unrelated source. The 12 checklist items themselves are present and unchanged, so the guidance content is not affected.
  - **Anchor (Table 2 (PRISMA 2020 abstract checklist), footnote, `footnote`, `parsed/paper.md`):**
    > * Esta lista de verificacio ́n conserva los mismos ı ́tems que se incluyeron en la declaracio ́n PRISMA para resu ́ menes publicada en 201348
  - **Anchor (How to use PRISMA 2020 section, introducing Table 2, `text`, `parsed/paper.md`):**
    > de 2013 «PRISMA for
    > Abstracts»53
  - **Anchor (Bibliography, reference 48, `text`, `parsed/paper.md`):**
    > 48. Hutton B, Salanti G, Caldwell DM, et al. The PRISMA extension statement for
    > 
    > reporting of systematic reviews incorporating network meta-analyses of health
    > care interventions: checklist and explanations. Ann Intern Med. 2015
  - **Anchor (Bibliography, reference 53, `text`, `parsed/paper.md`):**
    > 53. Beller EM, Glasziou PP, Altman DG, et al. PRISMA for Abstracts: Reporting System-
    > 
    > atic Reviews in Journal and Conference Abstracts. PLoS Med. 2013
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed independently. The Table 2 footnote describes the 2013 PRISMA for Abstracts statement but prints reference 48 after 2013. Reference 48 in the bibliography is Hutton et al. 2015 on network meta-analysis reporting, whereas reference 53 is Beller et al. 2013 PRISMA for Abstracts, and the main text cites that 2013 statement as 53. I checked the scope and How-to-use sections, the Discussion, the correction note at the end, and the extension-reference passages (which consistently use 48 for network meta-analysis extensions); none of these explains or corrects the number, and the correction note addresses only authorship/translator credit. Table 2 items 1-12 are present, so this is a genuine but minor citation-number error that does not change checklist content.
  - **Anchor (Table 2 (PRISMA 2020 abstract checklist), footnote, `footnote`, `parsed/paper.md`):**
    > * Esta lista de verificacio ́n conserva los mismos ı ́tems que se incluyeron en la declaracio ́n PRISMA para resu ́ menes publicada en 201348
  - **Anchor (How to use PRISMA 2020 section, introducing Table 2, `text`, `parsed/paper.md`):**
    > de 2013 «PRISMA for
    > Abstracts»53
  - **Anchor (Bibliography, reference 48, `text`, `parsed/paper.md`):**
    > 48. Hutton B, Salanti G, Caldwell DM, et al. The PRISMA extension statement for
    > 
    > reporting of systematic reviews incorporating network meta-analyses of health
    > care interventions: checklist and explanations. Ann Intern Med. 2015
  - **Anchor (Bibliography, reference 53, `text`, `parsed/paper.md`):**
    > 53. Beller EM, Glasziou PP, Altman DG, et al. PRISMA for Abstracts: Reporting System-
    > 
    > atic Reviews in Journal and Conference Abstracts. PLoS Med. 2013


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
