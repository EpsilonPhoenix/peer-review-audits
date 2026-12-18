# Audit Report: The Global Syndemic of Obesity, Undernutrition, and Climate Change: The Lancet Commission report

## Executive Summary

- **Paper ID:** `10_1016_s0140_6736_18_32822_8_59ec0f45d7`
- **Status:** `completed`
- **Authors:** Boyd Anthony Swinburn, Vivica I. Kraak, Steven E. Allender, Vincent Atkins, Phillip Baker, Jessica Bogard, Hannah C Brinsden, Alejandro Calvillo, Olivier De Schutter, Raji Devarajan, Majid Ezzati, Sharon Friel, Shifalika Goenka, Ross A. Hammond, Gerard Hastings, Corinna Hawkes, Mario Herrero, Peter S. Hovmand, Mark S. Howden, Lindsay M. Jaacks, Ariadne Beatrice Kapetanaki, Matt Kasman, Harriet V. Kuhnlein, Shiriki Kinika Kumanyika, Bagher A. Larijani, Tim Lobstein, Michael William Long, Victor Keihan Rodrigues Matsudo, Susanna Mills, Gareth Morgan, Alexandra B. Morshed, Patricia Nece, An Pan, David Patterson, Gary Sacks, Meera Shekar, G Simmons, Warren Smit, Ali Tootee, Stefanie Vandevijvere, Wilma Elzeline Waterlander, Luke Wolfenden, William H. Dietz
- **Year:** 2019
- **Venue:** The Lancet
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/s0140-6736(18)32822-8`
- **Paper Type:** `review_survey`
- **Identification Strategy:** None - no causal identification strategy, primary data collection, or econometric model. Narrative evidence synthesis and expert Commission deliberation: two group model-building sessions, review of existing conceptual and computational models, three face-to-face meetings (Feb 2016-Jul 2017), and 2017 consultation workshops worldwide, used to build a systems framework and policy recommendations.
- **Generated At:** 2026-12-18 00:17:35 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 2 |
| Flags by Severity | medium: 2 |

### Extracted Load-Bearing Claims

- **`C1`** [Executive summary, Key messages]: Obesity, undernutrition and climate change together constitute a Global Syndemic because the three pandemics cluster in time and place, interact at biological, psychological or social levels, and share common large-scale societal drivers and determinants.
  > The pandemics of obesity, undernutrition, and climate change represent three of the gravest
threats to human health and survival. These pandemics constitute The Global Syndemic,
consistent with their clustering in time and place, interactions at biological, psychological, or
social levels, and common, large-scale societal drivers and determinants.
- **`C2`** [Executive summary; Changing trends in obesity, undernutrition, and climate change; The economic burden of The Global Syndemic] (Tables: table_3): Malnutrition in all its forms is the leading cause of poor health globally at a very large scale: obesity alone was estimated to affect 2 billion people worldwide in 2015, with obesity-related costs of about $2 trillion annually and undernutrition losses equivalent to 11% of GDP in Africa and Asia (about $3.5 trillion annually).
  > In 2015, obesity
was estimated to affect 2 billion people worldwide.
- **`C3`** [Executive summary, The Global Syndemic (four-part reframing, First); Introduction, The obesity pandemic / The obesity context]: Despite decades of endorsed recommendations, no country has successfully reversed its obesity epidemic and obesity prevalence is increasing in every region of the world, attributed to systemic and institutional drivers remaining largely unabated.
  > First, the prevalence of obesity is increasing in every
region of the world. No country has successfully
reversed its epidemic because the systemic and
institutional drivers of obesity remain largely unabated.
- **`C4`** [Executive summary; Panel 2: Definitions (policy inertia); Introduction] (Tables: table_4): Patchy implementation of Syndemic policies is explained by policy inertia: inadequate political leadership and governance, strong opposition from powerful commercial interests, and lack of public demand for policy action.
  > Such patchy progress is due to what the
Commission calls policy inertia, a collective term for the
combined effects of inadequate political leadership and
governance to enact policies to respond to The Global
Syndemic, strong opposition to those policies by
powerful commercial interests, and a lack of demand
for policy action by the public.
- **`C5`** [Executive summary, Key messages (Double-duty or triple-duty actions) and nine recommendations list] (Tables: table_1, table_2): Because obesity, undernutrition and climate change share common drivers, systems-level interventions can act as double-duty or triple-duty actions that simultaneously change the trajectory of two or all three pandemics; the Commission proposes nine broad recommendations comprising more than 20 actions on this basis.
  > The common drivers of obesity, undernutrition, and
climate change indicate that many systems-level
interventions could serve as double-duty or triple-duty
actions to change the trajectory of all three pandemics
simultaneously.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_553e7aa2064e` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 451.00% | Percentage column 'Prevalence of female obesity*' in table_3 sums to 451.00% instead of 100% (tolerance ±10.50%). (`Column 'Prevalence of female obesity*' percentages (21 rows)`) |
| `flg_63db517357a0` | `table_math` | `MEDIUM` | table:table_3 | expected 100% | 334.00% | Percentage column 'Prevalence of underweight in' in table_3 sums to 334.00% instead of 100% (tolerance ±10.50%). (`Column 'Prevalence of underweight in' percentages (21 rows)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Executive summary mislabels the excess-bodyweight total as obesity alone (`tkt_bf868d9a57ad`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The executive summary states that obesity alone affected 2 billion people in 2015. Elsewhere the paper gives the identical 2-billion figure for excess bodyweight overall, and describes it as people who are overweight or have obesity. The subgroup obesity rates the paper itself reports (at most 14.9%, for adult women) also cannot produce 2 billion cases: that headline count implies about 27% of the 2015 world population had obesity. The scale of obesity alone is therefore substantially overstated in the summary, although the paper's wider syndemic argument does not depend on this single number.

**Evidence Anchors:**
- **Location:** Executive summary, Changing trends in obesity, undernutrition, and climate change (`text`, file `parsed/paper.md`)
> In 2015, obesity
> was estimated to affect 2 billion people worldwide.
- **Location:** Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section (`text`, file `parsed/paper.md`)
> excess bodyweight was estimated to affect 2 billion people
> worldwide
- **Location:** Body text on food systems driving the obesity pandemic (`text`, file `parsed/paper.md`)
> 2 billion people are overweight or have obesity
- **Location:** Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section (`text`, file `parsed/paper.md`)
> increasing to 14∙9% in women
> and 10∙8% in men
- **Location:** Body text, urban and rural environments subsection (`text`, file `parsed/paper.md`)
> By 2015, urban
> populations had grown to an estimated 54% (4 billion)

**Math / Logic Trace:**

Same-estimate relabelling: the 2-billion, 2015 figure is called 'obesity' in the executive summary but 'excess bodyweight' in the body (same estimate, reference 34), and as 'overweight or have obesity' in the food-systems discussion, so at most one label can be correct and the body's own labels show it covers overweight as well as obesity. Bounding check: the paper states 54% of the 2015 world population was 4 billion urban residents, implying 4 / 0.54 = 7.407 billion people worldwide; 2 billion is 27.0% of that total. The highest obesity prevalence the paper lists for any subgroup is 14.9% (adult women; girls 5.6%, boys 7.8%, men 10.8%), so even assigning that highest rate to the entire world population gives at most 7.407 x 0.149 = 1.104 billion people with obesity, 0.896 billion short of the claimed 2 billion. The bound corroborates the textual contradiction: 2 billion cannot be the obesity-alone count on the paper's own numbers.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The executive summary states that obesity alone affected 2 billion people in 2015. Elsewhere the paper gives the identical 2-billion figure for excess bodyweight overall, and describes it as people who are overweight or have obesity. The subgroup obesity rates the paper itself reports (at most 14.9%, for adult women) also cannot produce 2 billion cases: that headline count implies about 27% of the 2015 world population had obesity. The scale of obesity alone is therefore substantially overstated in the summary, although the paper's wider syndemic argument does not depend on this single number.
  - **Anchor (Executive summary, Changing trends in obesity, undernutrition, and climate change, `text`, `parsed/paper.md`):**
    > In 2015, obesity
    > was estimated to affect 2 billion people worldwide.
  - **Anchor (Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section, `text`, `parsed/paper.md`):**
    > excess bodyweight was estimated to affect 2 billion people
    > worldwide
  - **Anchor (Body text on food systems driving the obesity pandemic, `text`, `parsed/paper.md`):**
    > 2 billion people are overweight or have obesity
  - **Anchor (Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section, `text`, `parsed/paper.md`):**
    > increasing to 14∙9% in women
    > and 10∙8% in men
  - **Anchor (Body text, urban and rural environments subsection, `text`, `parsed/paper.md`):**
    > By 2015, urban
    > populations had grown to an estimated 54% (4 billion)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in the full text, including discussion, footnotes and tables, with no valid defence found. The executive summary calls the 2015 figure 'obesity' alone, while the body gives the identical 2-billion figure for 'excess bodyweight' and as people who 'are overweight or have obesity' (same cited estimate). The paper distinguishes overweight from obesity elsewhere and nowhere redefines obesity to include overweight. The bounding check also holds on the paper's own numbers: 4 billion urban residents at 54% implies a 2015 world population of 7.407 billion, so 2 billion is 27.0% of humanity; the highest global subgroup obesity prevalence reported is 14.9% in women (girls 5.6%, boys 7.8%, men 10.8%), and a population-weighted average of those subgroup rates cannot exceed 14.9%, giving at most 1.104 billion people with obesity regardless of higher rates in individual regions. The 2-billion count therefore cannot be obesity alone as the summary presents it.
  - **Anchor (Executive summary, Changing trends in obesity, undernutrition, and climate change, `text`, `parsed/paper.md`):**
    > In 2015, obesity
    > was estimated to affect 2 billion people worldwide.
  - **Anchor (Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section, `text`, `parsed/paper.md`):**
    > excess bodyweight was estimated to affect 2 billion people
    > worldwide
  - **Anchor (Body text on food systems driving the obesity pandemic, `text`, `parsed/paper.md`):**
    > 2 billion people are overweight or have obesity
  - **Anchor (Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section, `text`, `parsed/paper.md`):**
    > increasing to 14∙9% in women
    > and 10∙8% in men
  - **Anchor (Body text, urban and rural environments subsection, `text`, `parsed/paper.md`):**
    > By 2015, urban
    > populations had grown to an estimated 54% (4 billion)

### [MEDIUM] Same $3.5 trillion annual figure assigned to a regional subset and to a global superset (`tkt_9fdb49489063`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In the executive summary, undernutrition losses in Africa and Asia alone are put at about $3.5 trillion a year. In the body, $3.5 trillion a year (at most) is the cost to the whole global economy of undernutrition plus micronutrient deficiencies plus overweight. A part cannot equal the whole when the remaining parts are positive, and the paper itself puts obesity costs alone at about $2 trillion a year. At least one of the two $3.5 trillion labels must therefore be wrong as presented, which distorts the economic-burden scale quoted for undernutrition.

**Evidence Anchors:**
- **Location:** Executive summary, The economic burden of The Global Syndemic (`text`, file `parsed/paper.md`)
> Economic losses attributable to undernutrition are
> equivalent to 11% of the GDP in Africa and Asia, or
> approximately $3∙5 trillion annually.
- **Location:** Body text following the stunting and wasting figures from the 2018 Global Nutrition Report (`text`, file `parsed/paper.md`)
> costs to the global economy from undernutrition,
> micronutrient deficiencies, and overweight are up to
> $3∙5 trillion annually
- **Location:** Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section (`text`, file `parsed/paper.md`)
> estimated costs of obesity are about US$2 trillion
> annually

**Math / Logic Trace:**

Let A = annual undernutrition losses in Africa and Asia = $3.5 trillion (executive summary; this also implies Africa+Asia GDP of 3.5 / 0.11 = $31.82 trillion). Let B = global annual costs of undernutrition plus micronutrient deficiencies plus overweight, stated as 'up to $3.5 trillion'. A is a subset of B, so B >= A = 3.5, with equality only if undernutrition everywhere else and all micronutrient-deficiency costs were zero. B also includes overweight, for which the paper separately estimates obesity alone at about $2 trillion a year. Setting those other positive components to zero anyway gives the lower bound B >= 3.5 + 2.0 = $5.5 trillion, which exceeds the stated 'up to $3.5 trillion' by $2.0 trillion. The two statements are presented as comparable annual costs with no reconciliation, so the same $3.5 trillion figure is mis-scoped in at least one place.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the executive summary, undernutrition losses in Africa and Asia alone are put at about $3.5 trillion a year. In the body, $3.5 trillion a year (at most) is the cost to the whole global economy of undernutrition plus micronutrient deficiencies plus overweight. A part cannot equal the whole when the remaining parts are positive, and the paper itself puts obesity costs alone at about $2 trillion a year. At least one of the two $3.5 trillion labels must therefore be wrong as presented, which distorts the economic-burden scale quoted for undernutrition.
  - **Anchor (Executive summary, The economic burden of The Global Syndemic, `text`, `parsed/paper.md`):**
    > Economic losses attributable to undernutrition are
    > equivalent to 11% of the GDP in Africa and Asia, or
    > approximately $3∙5 trillion annually.
  - **Anchor (Body text following the stunting and wasting figures from the 2018 Global Nutrition Report, `text`, `parsed/paper.md`):**
    > costs to the global economy from undernutrition,
    > micronutrient deficiencies, and overweight are up to
    > $3∙5 trillion annually
  - **Anchor (Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section, `text`, `parsed/paper.md`):**
    > estimated costs of obesity are about US$2 trillion
    > annually
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified; no reconciliation in the text, footnotes or discussion rescues the two labels. The executive summary puts undernutrition losses in Africa and Asia alone at approximately $3.5 trillion annually (11% of regional GDP, implying $31.82 trillion of GDP), while the body puts the global cost of undernutrition plus micronutrient deficiencies plus overweight at up to $3.5 trillion annually. The regional figure is a subset of the global categories, so the global total must exceed the subset by the other positive components (undernutrition elsewhere, micronutrient deficiencies, and overweight/obesity, which the paper separately costs at about $2 trillion a year); even setting all other components to zero gives a lower bound of $5.5 trillion, $2.0 trillion above the stated 'up to $3.5 trillion'. Different underlying sources could explain why externally sourced estimates differ, but the paper presents both as comparable annual costs with no caveat about differing years, scopes or methods, so at least one $3.5 trillion label is mis-scoped as presented, exactly as the ticket claims.
  - **Anchor (Executive summary, The economic burden of The Global Syndemic, `text`, `parsed/paper.md`):**
    > Economic losses attributable to undernutrition are
    > equivalent to 11% of the GDP in Africa and Asia, or
    > approximately $3∙5 trillion annually.
  - **Anchor (Body text following the stunting and wasting figures from the 2018 Global Nutrition Report, `text`, `parsed/paper.md`):**
    > costs to the global economy from undernutrition,
    > micronutrient deficiencies, and overweight are up to
    > $3∙5 trillion annually
  - **Anchor (Body text, 'Obesity, undernutrition, and climate change cluster in time and place' section, `text`, `parsed/paper.md`):**
    > estimated costs of obesity are about US$2 trillion
    > annually

### [LOW] Text says carbon footprint falls as GDP rises, but Figure 3 data show the opposite (`tkt_f0da7afe5b06`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Discussing the regional indicators in Figure 3, the paper states that carbon footprint and GDP are inversely related. Recomputing from the Figure 3 values for the 21 regions shows the opposite: regions with higher GDP per capita have higher carbon footprints per person (correlation about +0.81). The poorest regions emit the least per person and the richest emit the most. The next clause of the sentence (no region is best on both measures) does describe a real trade-off between low emissions and high GDP, so this is a localized direction error in wording rather than a finding the conclusions rest on.

**Evidence Anchors:**
- **Location:** Ecological health and wellbeing section discussing Figure 3 (`text`, file `parsed/paper.md`)
> carbon footprint and GDP are inversely
> related to each other, and no country or region is in the
> best tertile for both indices
- **Location:** Figure 3 caption (`table`, file `parsed/paper.md`)
> Figure 3: Key Global Outcome indicators by region

**Math / Logic Trace:**

Using the 21 regional pairs of carbon footprint (tonnes per capita per year) and GDP per capita (constant 2011 international dollars) printed in Figure 3, the Pearson correlation is +0.807 and the Spearman rank correlation is +0.843: a strong positive relationship, not an inverse one. Illustrative extremes: East Africa has the lowest footprint (1.5 tonnes) and a GDP per capita of 2044, while high-income English-speaking countries have the highest footprint (18.5 tonnes) and the highest GDP per capita (48617). The stated direction therefore contradicts the values in the very figure cited for the sentence; what is inverse is desirability (low emissions are favourable, high GDP is favourable), not the two quantities themselves.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Discussing the regional indicators in Figure 3, the paper states that carbon footprint and GDP are inversely related. Recomputing from the Figure 3 values for the 21 regions shows the opposite: regions with higher GDP per capita have higher carbon footprints per person (correlation about +0.81). The poorest regions emit the least per person and the richest emit the most. The next clause of the sentence (no region is best on both measures) does describe a real trade-off between low emissions and high GDP, so this is a localized direction error in wording rather than a finding the conclusions rest on.
  - **Anchor (Ecological health and wellbeing section discussing Figure 3, `text`, `parsed/paper.md`):**
    > carbon footprint and GDP are inversely
    > related to each other, and no country or region is in the
    > best tertile for both indices
  - **Anchor (Figure 3 caption, `table`, `parsed/paper.md`):**
    > Figure 3: Key Global Outcome indicators by region
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed from the 21 regional carbon-footprint and GDP-per-capita pairs in Figure 3 / parsed table_3: Pearson correlation +0.807 and Spearman rank correlation +0.843, a strong positive relationship, not an inverse one. The extremes make the direction plain: East Africa has the lowest footprint (1.5 tonnes per capita) with GDP per capita of 2044, while high-income English-speaking countries have the highest footprint (18.5 tonnes) with the highest GDP per capita (48617). The sentence's second clause, that no region is in the best tertile for both indices, correctly describes a trade-off in desirability (low emissions are favourable, high GDP is favourable), but that does not make the two quantities themselves inversely related. This is therefore a genuine but localised direction-of-relationship wording error, consistent with the reviewer's minor impact tier.
  - **Anchor (Ecological health and wellbeing section discussing Figure 3, `text`, `parsed/paper.md`):**
    > carbon footprint and GDP are inversely
    > related to each other, and no country or region is in the
    > best tertile for both indices
  - **Anchor (Figure 3 caption, `table`, `parsed/paper.md`):**
    > Figure 3: Key Global Outcome indicators by region


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
