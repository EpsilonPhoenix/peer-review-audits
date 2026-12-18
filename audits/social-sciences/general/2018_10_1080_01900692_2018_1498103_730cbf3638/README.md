# Audit Report: Artificial Intelligence and the Public Sector—Applications and Challenges

## Executive Summary

- **Paper ID:** `10_1080_01900692_2018_1498103_730cbf3638`
- **Status:** `in_review`
- **Authors:** Bernd W. Wirtz, Jan C. Weyerer, Carolin Geyer
- **Year:** 2018
- **Venue:** International Journal of Public Administration
- **Discipline:** Social Sciences
- **DOI:** `10.1080/01900692.2018.1498103`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - conceptual literature synthesis (no causal identification strategy; deductive categorization of prior literature)
- **Generated At:** 2026-12-18 02:09:14 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 5 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 2 |
| Total Tickets | 7 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; AI applications in the public sector, Table 2 and Table 2 (Continued)] (Tables: Table 2, Table 2 (Continued)): The public sector has 10 AI application areas, each described by its value creation/function and public-sector use cases.
  > we have identified 10 AI application areas in a public sector context, which are presented in Table 2.
- **`C2`** [Abstract; Challenges of AI related to the public sector, Figure 1]: AI challenges for the public sector are organized into four major dimensions: AI technology implementation, AI law and regulation, AI ethics, and AI society (the Four-AI-Challenges Model, Figure 1).
  > implementation, AI law and regulation, AI ethics, and AI society.
- **`C3`** [AI applications in the public sector, before Table 1] (Tables: Table 1): The authors propose an integrative definition of AI used throughout the article: the capability of a computer system to show humanlike intelligent behavior characterized by perception, understanding, action, and learning.
  > behavior characterized by certain core competencies, including perception, understanding, action, and learning.
- **`C4`** [Introduction - Literature review of AI public sector research] (Tables: Table 1, Table 2, Table 2 (Continued)): The synthesis rests on a final relevant set of 30 articles and studies identified through database title/abstract searches, snowballing of references, and Google Scholar searching.
  > relevant set contained 30 articles and studies, which then were evaluated and analyzed.
- **`C5`** [Discussion and conclusion - limitations]: The framework is conceptual and deductive only: it makes no empirical statements and draws no causal conclusions, so the Four-AI-Challenges Model and application areas require further empirical testing.
  > to draw causal conclusions regarding AI applications and challenges.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 5)

### [MEDIUM] Workforce forecasts mix concern, risk, automatability and elimination before concluding large-scale unemployment (`tkt_c1f5402ad964`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The workforce substitution discussion cites more than one-third of workers concerned about job loss, about one-third of jobs endangered, about half of occupations or workforce activities that could be automated and are at risk, and 80-90% job elimination within 15 years. These are different outcomes with different denominators, ranging from workers' concern and technical automatability to actual job elimination, and spanning roughly 33% to 90%. Although the authors note the estimates vary widely and have been criticised, they then state it becomes apparent that society faces technological unemployment on a large scale. Potential automatability, perceived risk, or worker concern does not by itself establish realised large-scale job elimination on that timetable. This also sits uneasily with the Discussion limitation that the conceptual approach does not allow empirical or causal statements.

**Evidence Anchors:**
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> PwC, more than one-third of workers were concerned about a potential job loss as a consequence of automation
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> about one- third of jobs are endangered in major industrial nations
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> stating that about half of the occupations or workforce
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> activities could be automated and are thus at risk.
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> 80–90%
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> automation-induced job elimination within the next 15 years (Lever, 2017).
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> Although the approaches leading to these figures have been put into perspective and have received criticism
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> it becomes apparent that AI greatly fosters the substitution of human workforce and society is
- **Location:** Challenges of AI related to the public sector, AI society: workforce substitution and transformation (`text`, file `parsed/paper.md`)
> facing technological unemployment on a large scale.
- **Location:** Discussion and conclusion, limitations (`text`, file `parsed/paper.md`)
> the conceptual deductive research approach of this study does not allow to make empirical statements or
- **Location:** Discussion and conclusion, limitations (`text`, file `parsed/paper.md`)
> to draw causal conclusions regarding AI applications and challenges.

**Math / Logic Trace:**

The cited figures are 100/3% (=33.33%) workers concerned, 100/3% (=33.33%) jobs endangered, 50% occupations or activities that could be automated and are at risk, and 80% to 90% job elimination within 15 years. The numerical spread is 90.00 - 33.33 = 56.67 percentage points (upper/lower ratio 2.70), across four distinct constructs (concerned, endangered, could be automated/at risk, eliminated) with different denominators (workers, jobs, occupations or activities). Treating potential automatability and concern as converging proof of realised large-scale technological unemployment conflates technical potential with actual elimination, despite the authors' own note that the approaches were criticised and their Discussion statement that empirical and causal conclusions are not allowed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The workforce substitution discussion cites more than one-third of workers concerned about job loss, about one-third of jobs endangered, about half of occupations or workforce activities that could be automated and are at risk, and 80-90% job elimination within 15 years. These are different outcomes with different denominators, ranging from workers' concern and technical automatability to actual job elimination, and spanning roughly 33% to 90%. Although the authors note the estimates vary widely and have been criticised, they then state it becomes apparent that society faces technological unemployment on a large scale. Potential automatability, perceived risk, or worker concern does not by itself establish realised large-scale job elimination on that timetable. This also sits uneasily with the Discussion limitation that the conceptual approach does not allow empirical or causal statements.
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > PwC, more than one-third of workers were concerned about a potential job loss as a consequence of automation
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > about one- third of jobs are endangered in major industrial nations
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > stating that about half of the occupations or workforce
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > activities could be automated and are thus at risk.
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > 80–90%
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > automation-induced job elimination within the next 15 years (Lever, 2017).
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > Although the approaches leading to these figures have been put into perspective and have received criticism
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > it becomes apparent that AI greatly fosters the substitution of human workforce and society is
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > facing technological unemployment on a large scale.
  - **Anchor (Discussion and conclusion, limitations, `text`, `parsed/paper.md`):**
    > the conceptual deductive research approach of this study does not allow to make empirical statements or
  - **Anchor (Discussion and conclusion, limitations, `text`, `parsed/paper.md`):**
    > to draw causal conclusions regarding AI applications and challenges.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after a full-text check, including the Discussion limitation. The passage cites workers being concerned about job loss, jobs being endangered, occupations or activities that could be automated and are at risk, and 80-90% job elimination within 15 years. These are different outcomes measured on different bases, spanning roughly one-third to 90%. The authors do note that the estimates vary widely and have been criticised, but that brief caveat is not carried through: they then say it becomes apparent that society faces technological unemployment on a large scale, treating worry, risk, and technical automatability as converging support for a realised outcome. That also conflicts with their own Discussion statement that their conceptual approach does not allow empirical statements or causal conclusions. The caveats being present does not remove the overreach, because the concluding sentence is stronger than the cited measures support.
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > PwC, more than one-third of workers were concerned about a potential job loss as a consequence of automation
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > about one- third of jobs are endangered in major industrial nations
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > activities could be automated and are thus at risk.
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > 80–90%
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > automation-induced job elimination within the next 15 years (Lever, 2017).
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > Although the approaches leading to these figures have been put into perspective and have received criticism
  - **Anchor (Challenges of AI related to the public sector, AI society: workforce substitution and transformation, `text`, `parsed/paper.md`):**
    > facing technological unemployment on a large scale.
  - **Anchor (Discussion and conclusion, limitations, `text`, `parsed/paper.md`):**
    > the conceptual deductive research approach of this study does not allow to make empirical statements or
  - **Anchor (Discussion and conclusion, limitations, `text`, `parsed/paper.md`):**
    > to draw causal conclusions regarding AI applications and challenges.

### [MEDIUM] Search and coding steps behind the Four-AI-Challenges Model are not reported in reproducible form (`tkt_c3e9982096f9`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The Introduction names three EBSCOhost databases, gives keywords only as examples introduced by 'like', and mentions title and abstract searching, reference snowballing and Google Scholar searching, yielding 14 plus 16 studies. It does not provide exact database-specific search strings, a search date for the overall search, a list identifying the 30 included studies, study-by-study eligibility or exclusion decisions, or coding rules mapping the 17 challenge studies to the four dimensions and their sub-challenges in Figure 1. As a result, the derivation and completeness of the Four-AI-Challenges Model cannot be independently reproduced from the paper. The authors' Discussion caveat that the conceptual approach needs further empirical examination mitigates causal overreach but does not substitute for a reproducible record of how the categories were derived.

**Evidence Anchors:**
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> we conducted a title and abstract search in the following EBSCOhost
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> databases: Academic Search Complete Business Source Complete and EconLit with Full Text.
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> we used keywords like
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> we screened the references of these publications by means of a snowballing
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> we searched the Google Scholar database with the above-mentioned search terms.
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> procedure revealed 16 additional studies, which could not be found in the primary database search.
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> relevant set contained 30 articles and studies, which then were evaluated and analyzed.
- **Location:** Challenges of AI related to the public sector (`text`, file `parsed/paper.md`)
> we could identify 17 studies
- **Location:** Discussion and conclusion, limitations (`text`, file `parsed/paper.md`)
> the conceptual deductive research approach of this study does not allow to make empirical statements or

**Math / Logic Trace:**

Reported method elements: 3 named databases, example keywords ('like'), title/abstract search, snowballing, Google Scholar search, and counts 14 + 16 = 30 with a later subset of 17 challenge studies. Missing reproducibility elements needed to reconstruct that derivation: exact search strings per database, search date or date limits, the identity list for the 30 studies, per-study inclusion/exclusion decisions, and coding rules assigning the 17 studies to the 4 dimensions and 14 sub-challenges in Figure 1 (4 implementation + 3 law/regulation + 4 ethics + 3 society = 14). The standalone tally script encodes this audit: 6 reported elements versus 5 missing elements. Without those steps an independent reader cannot verify that no relevant public-sector challenge studies were missed or that sub-challenges were assigned consistently.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The Introduction names three EBSCOhost databases, gives keywords only as examples introduced by 'like', and mentions title and abstract searching, reference snowballing and Google Scholar searching, yielding 14 plus 16 studies. It does not provide exact database-specific search strings, a search date for the overall search, a list identifying the 30 included studies, study-by-study eligibility or exclusion decisions, or coding rules mapping the 17 challenge studies to the four dimensions and their sub-challenges in Figure 1. As a result, the derivation and completeness of the Four-AI-Challenges Model cannot be independently reproduced from the paper. The authors' Discussion caveat that the conceptual approach needs further empirical examination mitigates causal overreach but does not substitute for a reproducible record of how the categories were derived.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we conducted a title and abstract search in the following EBSCOhost
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > databases: Academic Search Complete Business Source Complete and EconLit with Full Text.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we used keywords like
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we screened the references of these publications by means of a snowballing
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we searched the Google Scholar database with the above-mentioned search terms.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > procedure revealed 16 additional studies, which could not be found in the primary database search.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > relevant set contained 30 articles and studies, which then were evaluated and analyzed.
  - **Anchor (Challenges of AI related to the public sector, `text`, `parsed/paper.md`):**
    > we could identify 17 studies
  - **Anchor (Discussion and conclusion, limitations, `text`, `parsed/paper.md`):**
    > the conceptual deductive research approach of this study does not allow to make empirical statements or
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after reading the whole paper, including the tables and Discussion, and checking for any appendix, footnote, or replication material that supplies the missing record. The paper does name three databases, a title and abstract search, example keywords introduced with 'like', snowballing, a Google Scholar search, and counts of 14 plus 16 studies. But it gives no exact search strings for each database, no overall search date, no list identifying the 30 included studies, no per-study inclusion or exclusion decisions, and no rules for assigning the 17 challenge studies to the four dimensions and fourteen sub-challenges. A reader therefore cannot reproduce which studies produced the Four-AI-Challenges Model or check that relevant studies were not missed. The Discussion caveat that further empirical testing is needed limits causal claims, but it does not substitute for this missing record of how the categories were derived.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we conducted a title and abstract search in the following EBSCOhost
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > databases: Academic Search Complete Business Source Complete and EconLit with Full Text.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we used keywords like
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we screened the references of these publications by means of a snowballing
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > we searched the Google Scholar database with the above-mentioned search terms.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > procedure revealed 16 additional studies, which could not be found in the primary database search.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > relevant set contained 30 articles and studies, which then were evaluated and analyzed.
  - **Anchor (Challenges of AI related to the public sector, `text`, `parsed/paper.md`):**
    > we could identify 17 studies

### [LOW] Table 2 example from 2007 breaches the stated eight-year recency limit (`tkt_fdb0e301b225`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The authors say they restricted the Table 2 listing to examples from the last eight years, presenting them as contemporary applications in use. Yet the immigration-forms example for AI Process Automation Systems is dated 2007. The article is cited as a 2018 publication, so that example is 11 years old, outside the stated window. This is a localized breach: the same row has two other, in-window examples, so the category itself does not disappear, but the recency claim for the listing is not met.

**Evidence Anchors:**
- **Location:** AI applications in the public sector section, paragraph introducing Table 2 (`text`)
> contemporary applications in use, we restrict our listing of AI tools to examples from the last 8 years.
- **Location:** Table 2, AI Process Automation Systems row, Public Sector Use Cases column (`table`)
> immigration application forms (Chun 2007)
- **Location:** Article citation line on the opening page (`text`)
> To cite this article: Bernd W. Wirtz, Jan C. Weyerer & Carolin Geyer (2018): Artificial Intelligence and the Public Sector—

**Math / Logic Trace:**

Article year 2018 minus example year 2007 equals 11 years, which exceeds the stated maximum of 8 years (11 > 8), so the Chun 2007 example falls outside the paper's own eligibility window for Table 2.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The authors say they restricted the Table 2 listing to examples from the last eight years, presenting them as contemporary applications in use. Yet the immigration-forms example for AI Process Automation Systems is dated 2007. The article is cited as a 2018 publication, so that example is 11 years old, outside the stated window. This is a localized breach: the same row has two other, in-window examples, so the category itself does not disappear, but the recency claim for the listing is not met.
  - **Anchor (AI applications in the public sector section, paragraph introducing Table 2, `text`):**
    > contemporary applications in use, we restrict our listing of AI tools to examples from the last 8 years.
  - **Anchor (Table 2, AI Process Automation Systems row, Public Sector Use Cases column, `table`):**
    > immigration application forms (Chun 2007)
  - **Anchor (Article citation line on the opening page, `text`):**
    > To cite this article: Bernd W. Wirtz, Jan C. Weyerer & Carolin Geyer (2018): Artificial Intelligence and the Public Sector—
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: the authors state they restrict the Table 2 listing to examples from the last 8 years to show contemporary applications in use, yet the immigration-forms example is dated Chun 2007 in a 2018 article (2018 - 2007 = 11 years, which is > 8). I checked the full text, including the Discussion and limitations, and found no footnote, appendix, or other explanation creating an exception for this example. The breach is localized because the same row lists in-window examples from 2016 and 2017, so the reviewer correctly rated it minor, but the stated recency rule itself is not met.
  - **Anchor (AI applications in the public sector section, paragraph introducing Table 2, `text`):**
    > contemporary applications in use, we restrict our listing of AI tools to examples from the last 8 years.
  - **Anchor (Table 2, AI Process Automation Systems row, Public Sector Use Cases column, `table`):**
    > immigration application forms (Chun 2007)
  - **Anchor (Article citation line on the opening page, `text`):**
    > To cite this article: Bernd W. Wirtz, Jan C. Weyerer & Carolin Geyer (2018): Artificial Intelligence and the Public Sector—

### [LOW] Equal-coverage claim contradicted by stated counts of 16 versus 17 (`tkt_456e82693c33`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the literature review the authors state that articles dealing with AI applications and articles dealing with AI challenges are equal in number. Later they state the two counts explicitly: 16 publications address AI applications, while 17 studies address AI challenges. Sixteen is not equal to seventeen. The one-article difference is small and does not change the overall framework, but the equal-number statement is arithmetically inconsistent with the paper's own later counts, and a reader cannot tell which count is intended.

**Evidence Anchors:**
- **Location:** Introduction, Literature review of AI public sector research, paragraph reporting the final set of 30 (`text`)
> research results reveals that the articles dealing with AI applications and AI challenges are equal in number while
- **Location:** AI applications in the public sector section, paragraph introducing the application examples (`text`)
> a set of 16 publications that address AI applications related to the public sector.
- **Location:** Challenges of AI related to the public sector section, opening paragraph (`text`)
> we could identify 17 studies

**Math / Logic Trace:**

Applications count = 16 and challenges count = 17 as stated in the paper. 16 == 17 is False and the absolute difference is 1, contradicting the claim that the two groups are equal in number.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the literature review the authors state that articles dealing with AI applications and articles dealing with AI challenges are equal in number. Later they state the two counts explicitly: 16 publications address AI applications, while 17 studies address AI challenges. Sixteen is not equal to seventeen. The one-article difference is small and does not change the overall framework, but the equal-number statement is arithmetically inconsistent with the paper's own later counts, and a reader cannot tell which count is intended.
  - **Anchor (Introduction, Literature review of AI public sector research, paragraph reporting the final set of 30, `text`):**
    > research results reveals that the articles dealing with AI applications and AI challenges are equal in number while
  - **Anchor (AI applications in the public sector section, paragraph introducing the application examples, `text`):**
    > a set of 16 publications that address AI applications related to the public sector.
  - **Anchor (Challenges of AI related to the public sector section, opening paragraph, `text`):**
    > we could identify 17 studies
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: the literature review says articles on applications and articles on challenges are equal in number, but the paper later gives 16 publications for applications and 17 studies for challenges. 16 is not equal to 17 (difference = 1). An overlap of 3 could reconcile 16 + 17 - 3 = 30 with the stated final set of 30, but no overlap count can make 16 equal 17, and no passage in the Discussion or limitations reconciles the equality statement with the later counts. The reviewer correctly rated this a minor inconsistency.
  - **Anchor (Introduction, Literature review of AI public sector research, paragraph reporting the final set of 30, `text`):**
    > research results reveals that the articles dealing with AI applications and AI challenges are equal in number while
  - **Anchor (AI applications in the public sector section, paragraph introducing the application examples, `text`):**
    > a set of 16 publications that address AI applications related to the public sector.
  - **Anchor (Challenges of AI related to the public sector section, opening paragraph, `text`):**
    > we could identify 17 studies

### [LOW] Application and challenge study counts are described as equal but reported as 16 and 17 (`tkt_9603723b9a6b`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `sample_size_drift`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the Introduction literature review the authors state that articles on applications and on challenges are equal in number, with only a few covering both, after reporting a final set of 30 studies. Later they report 16 publications on applications and 17 studies on challenges. Those later counts differ by one, so the equal-number description cannot hold for the same sets. If the two groups together covered the 30-study set, the overlap would be 3 studies (16 + 17 - 30); the paper does not report that overlap or any studies in neither group, so readers cannot reconcile the three numbers.

**Evidence Anchors:**
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> relevant set contained 30 articles and studies, which then were evaluated and analyzed.
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> research results reveals that the articles dealing with AI applications and AI challenges are equal in number while
- **Location:** Introduction, Literature review of AI public sector research (`text`, file `parsed/paper.md`)
> only few articles address both topics.
- **Location:** AI applications in the public sector (`text`, file `parsed/paper.md`)
> a set of 16 publications that address AI applications related to the public sector.
- **Location:** Challenges of AI related to the public sector (`text`, file `parsed/paper.md`)
> we could identify 17 studies
- **Location:** Challenges of AI related to the public sector (`text`, file `parsed/paper.md`)
> that address AI challenges in a public sector context.

**Math / Logic Trace:**

Reported counts: total relevant set = 30; application publications = 16; challenge studies = 17. Difference = 17 - 16 = 1, not 0, so 16 == 17 is false and the groups are not equal in number as stated. If the two groups' union were the full 30-study set, inclusion-exclusion gives overlap = 16 + 17 - 30 = 3 studies addressing both. The paper never reports this overlap or a neither-group count, so the equal-number statement, the 16 and 17 counts, and the 30 total cannot all be reconciled from what is reported.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the Introduction literature review the authors state that articles on applications and on challenges are equal in number, with only a few covering both, after reporting a final set of 30 studies. Later they report 16 publications on applications and 17 studies on challenges. Those later counts differ by one, so the equal-number description cannot hold for the same sets. If the two groups together covered the 30-study set, the overlap would be 3 studies (16 + 17 - 30); the paper does not report that overlap or any studies in neither group, so readers cannot reconcile the three numbers.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > relevant set contained 30 articles and studies, which then were evaluated and analyzed.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > research results reveals that the articles dealing with AI applications and AI challenges are equal in number while
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > only few articles address both topics.
  - **Anchor (AI applications in the public sector, `text`, `parsed/paper.md`):**
    > a set of 16 publications that address AI applications related to the public sector.
  - **Anchor (Challenges of AI related to the public sector, `text`, `parsed/paper.md`):**
    > we could identify 17 studies
  - **Anchor (Challenges of AI related to the public sector, `text`, `parsed/paper.md`):**
    > that address AI challenges in a public sector context.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Confirmed after a full-text check. The Introduction says the articles on applications and on challenges are equal in number, with only a few addressing both, right after the final set of 30 studies. The later sections, presented as based on that same literature search, report 16 publications on applications and 17 studies on challenges. 16 and 17 differ by one, so the equal-number statement cannot hold for those same groups, and no footnote, appendix, or other passage explains different bases for the counts. If the two groups together made up the 30-study set, the shared count would be 3 (16 + 17 - 30), which the paper never reports. This is a small reporting inconsistency, as the ticket tiers it.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > relevant set contained 30 articles and studies, which then were evaluated and analyzed.
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > research results reveals that the articles dealing with AI applications and AI challenges are equal in number while
  - **Anchor (Introduction, Literature review of AI public sector research, `text`, `parsed/paper.md`):**
    > only few articles address both topics.
  - **Anchor (AI applications in the public sector, `text`, `parsed/paper.md`):**
    > a set of 16 publications that address AI applications related to the public sector.
  - **Anchor (Challenges of AI related to the public sector, `text`, `parsed/paper.md`):**
    > we could identify 17 studies
  - **Anchor (Challenges of AI related to the public sector, `text`, `parsed/paper.md`):**
    > that address AI challenges in a public sector context.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (2)

### [MEDIUM] Integrative AI definition presents perception and understanding as derived although neither appears in any of the six Table 1 definitions (`tkt_0cbc1146b92e`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The authors present their integrative definition as derived from the six definitions quoted in Table 1, and define AI through four core competencies: perception, understanding, action, and learning. Checking the six quoted definitions word by word, 'perception' appears in none of them and 'understanding' appears in none of them, whereas the learn stem appears in three. No mapping is provided to show how the two absent competencies were derived from the quoted wording. Because the authors say this definition is used throughout the article, the untraceable elements weaken the stated foundation of the definition, even though the Table 2 application examples are listed independently of any test using those competencies.

**Evidence Anchors:**
- **Location:** AI applications in the public sector section, paragraph before Table 1 (`text`)
> Based on these definitions, it is possible to derive an integrative definition of AI that is used
- **Location:** AI applications in the public sector section, statement of the integrative definition (`text`)
> behavior characterized by certain core competencies, including perception, understanding, action, and learning.
- **Location:** AI applications in the public sector section, paragraph introducing Table 1 (`text`)
> we identified six definitions of AI from relevant articles, which are presented in Table 1.

**Math / Logic Trace:**

Counting the six Table 1 definitions quoted in the paper: definitions containing 'perception' = 0 of 6; definitions containing 'understanding' = 0 of 6; definitions containing the learn stem = 3 of 6. Two of the four claimed derived competencies therefore have no counterpart wording in any source definition, and no derivation mapping is given.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The authors present their integrative definition as derived from the six definitions quoted in Table 1, and define AI through four core competencies: perception, understanding, action, and learning. Checking the six quoted definitions word by word, 'perception' appears in none of them and 'understanding' appears in none of them, whereas the learn stem appears in three. No mapping is provided to show how the two absent competencies were derived from the quoted wording. Because the authors say this definition is used throughout the article, the untraceable elements weaken the stated foundation of the definition, even though the Table 2 application examples are listed independently of any test using those competencies.
  - **Anchor (AI applications in the public sector section, paragraph before Table 1, `text`):**
    > Based on these definitions, it is possible to derive an integrative definition of AI that is used
  - **Anchor (AI applications in the public sector section, statement of the integrative definition, `text`):**
    > behavior characterized by certain core competencies, including perception, understanding, action, and learning.
  - **Anchor (AI applications in the public sector section, paragraph introducing Table 1, `text`):**
    > we identified six definitions of AI from relevant articles, which are presented in Table 1.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** The ticket proves only that the words perception and understanding do not appear verbatim in the six Table 1 quotations; it does not prove that the authors' conceptual synthesis is invalid or that the concepts are absent. The authors first ground intelligence in interacting with and resorting to information from experience, and Table 1 itself speaks of thinking like humans, simulating intelligence, and cognitive and intellectual abilities, from which understanding (thinking/cognition) and perception (taking in information through interaction) are ordinary semantic glosses in a synthesis, not word-for-word extraction. The Discussion also frames this as the integrated definition proposed in this study, i.e. a stipulated definition for the article rather than a claim that each word was copied from a source. Because the Table 2 applications are compiled from literature examples and are not coded or tested against the four competencies, the claimed major weakening of the whole article is overstated.
  - **Anchor (AI applications in the public sector section, paragraph defining intelligence before Table 1, `text`):**
    > describing it as the ability to interact, learn, adopt, and resort to information from experiences, as well as to deal with uncertainty.
  - **Anchor (Table 1, Russell and Norvig (2010) definition row, `table`):**
    > AI may be organized into four categories: Systems that think like humans. Systems that act like humans. Systems that think rationally. Systems that act rationally.
  - **Anchor (Table 1, Adams et al. (2012) definition row, `table`):**
    > a system that could learn, replicate, and possibly exceed human-level performance in the full breadth of cognitive and intellectual abilities.
  - **Anchor (Discussion and conclusion, paragraph on the contribution of the proposed definition, `text`):**
    > the integrated AI definition proposed in this study contributes to the
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended in narrowed form. I accept the meta-reviewer's gloss point for one word: thinking/cognitive/intellectual wording in two of the six Table 1 definitions can support an understanding gloss, and Table 2 is not coded against the four competencies, so any whole-article impact claim was overstated. The new standalone count answers the perception half differently. Even widening the search beyond the exact word to input, interaction, information, experience and sensing terms, 0 of 6 Table 1 definitions contain a perception counterpart, while understanding proxies appear in 2 of 6 and the learn stem in 3 of 6. The interact/information/experience wording the meta-review relies on sits in the separate preceding Legg and Hutter definition of intelligence (new anchor below), not in any of the six AI definitions presented in Table 1. The authors' own bridging summary likewise characterises the source material through thinking, learning and problem-solving (new anchor), with no perception, input or sensing term, and no sentence maps which competency came from which definition. The traceability defect therefore stands for perception and for the unmapped derivation as presented, with its scope narrowed as conceded.
  - **Anchor (AI applications in the public sector section, paragraph introducing the separate Legg and Hutter definition of intelligence before Table 1, `text`):**
    > Legg and Hutter (2007); Legg & Hutter (2006) develop an integrated definition of
  - **Anchor (AI applications in the public sector section, paragraph summarising the definitions immediately before the integrative definition, `text`):**
    > All above-mentioned definitions address the characteristics of machine-based systems and human-like intelligent
  - **Anchor (AI applications in the public sector section, paragraph summarising the definitions immediately before the integrative definition, `text`):**
    > special feature is the replication of human thinking and learning as well as problem-solving capabilities intended to
  - **Anchor (Table 1, Rosa et al. (2016) definition row, `table`):**
    > programs that are able to learn, adapt, be creative and solve problems.
  - **Verification Command (`analysis`):** `python3 - << 'PY'
definitions = [
    "The study is to proceed on the basis of the conjecture that every aspect of learning or any other feature of intelligence can in principle be so precisely described that a machine can be made to simulate it.",
    "the study of how to make computers do things which, at the moment, people do better.",
    "AI may be organized into four categories: Systems that think like humans. Systems that act like humans. Systems that think rationally. Systems that act rationally.",
    "a system that could learn, replicate, and possibly exceed human-level performance in the full breadth of cognitive and intellectual abilities.",
    "programs that are able to learn, adapt, be creative and solve problems.",
    "The exhibition of intelligence by a machine. An AI system is capable of undertaking high-level operations; AI can perform near, at, or beyond the abilities of a human. This concept is further divided into weak and strong AI.",
]
legg = "the ability to interact, learn, adopt, and resort to information from experiences, as well as to deal with uncertainty"
def countdefs(terms):
    return sum(1 for d in definitions if any(t in d.lower() for t in terms))
print(f"definitions={len(definitions)}")
print(f"exact_perception={countdefs(['perception'])}/6")
print(f"exact_understand_stem={countdefs(['understand'])}/6")
print(f"perception_proxy_any={countdefs(['perceiv','sens','input','interact','information','experience','environment','receiv'])}/6")
print(f"understanding_proxy_any={countdefs(['think','cognitiv','intellect','reason','understand'])}/6")
print(f"learn_stem={countdefs(['learn'])}/6")
print(f"legg_separate_sentence_perception_proxies={[t for t in ['interact','information','experience'] if t in legg]}")
PY` (exit `0` — definitions=6; exact_perception=0/6; exact_understand_stem=0/6; perception_proxy_any=0/6; understanding_proxy_any=2/6; learn_stem=3/6; legg_separate_sentence_perception_proxies=['interact', 'information', 'experience'])

### [MEDIUM] Virtual Agents, Intelligent Digital Assistants, and Speech Analytics are defined through the same capabilities (`tkt_5ff3afbf483f`)

- **Verdict:** `DEFENDED`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 2 presents ten application areas, but at least three are defined through the same underlying capability. Virtual Agents are described as a system that interacts by means of speech analytics and may include real-time universal translation and natural language processing. Intelligent Digital Assistants are described as software based on speech analytics. Speech Analytics is then defined as software for language recognition and processing that may include the same real-time translation and natural language processing. A speech-based assistant therefore fits the written definitions of more than one area, and the paper gives no rule for assigning such a tool to a single area. Counting the ten labels as distinct areas can thus double-count the same kind of tool, weakening the distinctness of the ten-area list.

**Evidence Anchors:**
- **Location:** Table 2, Virtual Agents row, AI Value Creation and Functional Proposition column (`table`)
> speech analytics, computer vision, written data input but may also
- **Location:** Table 2, Virtual Agents row, AI Value Creation and Functional Proposition column (`table`)
> include real-time universal translation and natural language
- **Location:** Table 2, Intelligent Digital Assistants row, AI Value Creation and Functional Proposition column (`table`)
> Software based on speech analytics
- **Location:** Table 2, Speech Analytics row, AI Value Creation and Functional Proposition column (`table`)
> May include real-time universal translation and natural language

**Math / Logic Trace:**

Among the three overlapping Table 2 rows, the phrase 'speech analytics' appears in 3 of 3 row texts, 'real-time universal translation' in 2 of 3, and 'natural language processing' in 2 of 3. The same defining capabilities therefore appear under multiple supposedly separate application areas, with no assignment rule provided.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 2 presents ten application areas, but at least three are defined through the same underlying capability. Virtual Agents are described as a system that interacts by means of speech analytics and may include real-time universal translation and natural language processing. Intelligent Digital Assistants are described as software based on speech analytics. Speech Analytics is then defined as software for language recognition and processing that may include the same real-time translation and natural language processing. A speech-based assistant therefore fits the written definitions of more than one area, and the paper gives no rule for assigning such a tool to a single area. Counting the ten labels as distinct areas can thus double-count the same kind of tool, weakening the distinctness of the ten-area list.
  - **Anchor (Table 2, Virtual Agents row, AI Value Creation and Functional Proposition column, `table`):**
    > speech analytics, computer vision, written data input but may also
  - **Anchor (Table 2, Virtual Agents row, AI Value Creation and Functional Proposition column, `table`):**
    > include real-time universal translation and natural language
  - **Anchor (Table 2, Intelligent Digital Assistants row, AI Value Creation and Functional Proposition column, `table`):**
    > Software based on speech analytics
  - **Anchor (Table 2, Speech Analytics row, AI Value Creation and Functional Proposition column, `table`):**
    > May include real-time universal translation and natural language
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Shared enabling technology does not make the three areas identical, and the ticket overstates the problem by assuming the paper claims a mutually exclusive partition with each tool assigned to exactly one area and then counted. It makes no such claim: it lists application areas found in the literature and never counts tools by area. The rows specify different functions: Virtual Agents perform tasks for humans with chatbots and avatars across several input modes; Intelligent Digital Assistants provide an interface to search for information or complete simple tasks; Speech Analytics recognizes and processes language and translates between spoken and written or different languages. The Speech Analytics row's own description does not even use the phrase speech analytics apart from its label, so the 3-of-3 count relies on including that label. The Discussion further stresses interdependencies and holistic consideration, which is inconsistent with the ticket's assumption that overlapping components must invalidate the list. At most the hierarchy could be labelled more clearly; a major distinctness flaw and double-counting of tools are not established.
  - **Anchor (Table 2, Virtual Agents row, AI Value Creation and Functional Proposition column, `table`):**
    > Software that can perform tasks for humans
  - **Anchor (Table 2, Virtual Agents row, AI Value Creation and Functional Proposition column, `table`):**
    > Sub-areas are chatbots and avatars
  - **Anchor (Table 2, Intelligent Digital Assistants row, AI Value Creation and Functional Proposition column, `table`):**
    > to search for information or complete simple tasks
  - **Anchor (Table 2, Speech Analytics row, AI Value Creation and Functional Proposition column, `table`):**
    > Software for intelligent recognition and processing of language
  - **Anchor (Table 2, Speech Analytics row, AI Value Creation and Functional Proposition column, `table`):**
    > Translate from spoken to written language or from one to another natural language
  - **Anchor (Discussion and conclusion, paragraph on interdependencies, `text`):**
    > The holistic consideration of applications and challenges also indicates their interdependencies.
- **R3 — `reviewer` (muse-ember-1.1-max):** `CHALLENGED` → `DEFENDED`
  - **Rationale:** Defended in narrowed form. I accept that the three rows headline different end-functions, that the paper does not count individual tools by area, and that interdependencies are acknowledged, so the original phrasing about double-counting tools was too strong. What survives on new evidence is the absence of any rule for assigning a speech-based form-filling assistant within the ten-category count the Discussion itself reports (new anchor below). Excluding the row labels, as the meta-review asks, the new count still finds speech analytics defining the Virtual Agents and Intelligent Digital Assistants descriptions (2 of 3), and real-time universal translation plus natural language processing defining Virtual Agents and Speech Analytics (2 of 3 each). Speech Analytics also adds a responding function, to understand or respond to natural language (new anchor), which is an assistant behaviour and not merely back-end technology. The use cases blur the boundary concretely: a refugee chatbot helping users fill out and search documents sits under Virtual Agents (new anchor), while IDA-Amelia, helping residents locate information and complete application forms using speech analytics, sits under Intelligent Digital Assistants (new anchors). Same kind of speech-based form assistance, two categories, and Table 2 states no primary-function rule to place it in one rather than the other. Distinctness of the category count is therefore still weakened, even though tool double-counting was overstated.
  - **Anchor (Table 2, Speech Analytics row, AI Value Creation and Functional Proposition column, `table`):**
    > Understand or respond to natural language
  - **Anchor (Table 2, Virtual Agents row, Public Sector Use Cases column, `table`):**
    > A chatbot for helping refugees that seek asylum to fill
  - **Anchor (Table 2, Intelligent Digital Assistants row, Public Sector Use Cases column, `table`):**
    > IDA-Amelia to help residents locate information and
  - **Anchor (Table 2, Intelligent Digital Assistants row, Public Sector Use Cases column, IDA-Amelia example, `table`):**
    > complete applications forms using speech analytics
  - **Anchor (Discussion and conclusion, paragraph on the formation of the application categories, `text`):**
    > formation of 10 superordinate categories of AI applications is
  - **Verification Command (`analysis`):** `python3 - << 'PY'
rows = {
    "Virtual Agents": "Computer-based system that interacts with the user by means of speech analytics, computer vision, written data input but may also include real-time universal translation and natural language processing systems and affective computing. Software that can perform tasks for humans. Sub-areas are chatbots and avatars.",
    "Intelligent Digital Assistants": "Software based on speech analytics. Providing an intuitive interface between a user and a system/device to search for information or complete simple tasks.",
    "Speech Analytics": "Software for intelligent recognition and processing of language. Understand or respond to natural language. Translate from spoken to written language or from one to another natural language. May include real-time universal translation and natural language processing systems.",
}
for phrase in ["speech analytics", "real-time universal translation", "natural language processing", "software"]:
    hits = [name for name, text in rows.items() if phrase in text.lower()]
    print(f"{phrase}: {hits} ({len(hits)}/3 descriptions, labels excluded)")
virtual_use = "A chatbot for helping refugees that seek asylum to fill out and search documents"
ida_use = "IDA-Amelia to help residents locate information and complete applications forms using speech analytics and affective computing"
print(f"virtual_use_form_or_search_task={('fill' in virtual_use) or ('search' in virtual_use)}")
print(f"ida_use_complete_forms_using_speech={('complete applications forms' in ida_use) and ('speech analytics' in ida_use)}")
PY` (exit `0` — speech analytics: ['Virtual Agents', 'Intelligent Digital Assistants'] (2/3 descriptions, labels excluded); real-time universal translation: ['Virtual Agents', 'Speech Analytics'] (2/3 descriptions, labels excluded); natural language processing: ['Virtual Agents', 'Speech Analytics'] (2/3 descriptions, labels excluded); software: ['Virtual Agents', 'Intelligent Digital Assistants', 'Speech Analytics'] (3/3 descriptions, labels excluded); virtual_use_form_or_search_task=True; ida_use_complete_forms_using_speech=True)


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
