# Audit Report: Technologies and perspectives for achieving carbon neutrality

## Executive Summary

- **Paper ID:** `10_1016_j_xinn_2021_100180_dcae3c5238`
- **Status:** `completed`
- **Authors:** Fang Wang, Jean Damascene Harindintwali, Zhizhang Yuan, Min Wang, Faming Wang, Sheng Li, Zhigang Yin, Lei Huang, Yuhao Fu, Lei Li, Scott X. Chang, Linjuan Zhang, Jörg Rinklebe, Zuoqiang Yuan, Qinggong Zhu, Leilei Xiang, Daniel C.W. Tsang, Liang Hua Xu, Xin Jiang, Jihua Liu, Ning Wei, Matthias Kästner, Yang Zou, Yong Sik Ok, Jianlin Shen, Dailiang Peng, Wei Zhang, Damià Barceló, Yongjin J. Zhou, Zhaohai Bai, Boqiang Li, Bin Zhang, Ke Wei, Hujun Cao, Zhiliang Tan, Liu‐Bin Zhao, Xiao Bing He, Jinxing Zheng, Nanthi Sirangie Bolan, Xiaohong Liu, Changping Huang, Sabine Dietmann, Ming Luo, Nannan Sun, Jirui Gong, Yulie Gong, Ferdi Brahushi, Tangtang Zhang, Cunde Xiao, Xianfeng Li, Wenfu Chen, Nianzhi Jiao, Johannes C. Lehmann, Yong‐Guan Zhu, Hongguang Jin, Andreas Schäffer, James M. Tiedje, Jing Ming Chen
- **Year:** 2021
- **Venue:** The Innovation
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/j.xinn.2021.100180`
- **PMCID:** `PMC8633420`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Narrative review and technology synthesis (no original causal identification; integrates literature-based quantitative estimates across energy, ecosystem, and CCUS domains)
- **Generated At:** 2026-12-23 23:57:14 UTC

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
| Deterministic Forensics Flags | 1 |
| Flags by Severity | critical: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Section: Introduction (sec:sec1), paragraph 1]: Energy and food systems together accounted for more than 90% of global greenhouse gas emissions in 2016, with emissions projected to rise 50% by 2050 driven largely by a 70% increase in energy-related CO2 emissions.
  > In 2016, energy and food systems accounted for more than 90% of all global emissions of GHGs (mainly in the form of CO2).7 It is expected that GHG emissions will increase by 50% by 2050, mainly due to the expected 70% increase in energy-related CO2 emissions.4,8
- **`C2`** [Section: Introduction (sec:sec1), paragraph 4]: Renewable energy is expanding but remains off-track for carbon neutrality, with renewables' share of global electricity production rising only from 27% in 2019 to 29% in 2020 despite renewable resources being able to provide more than 3,000 times current global energy demand.
  > Renewable resources can provide more than 3,000 times the current global energy demand.19 The global demand for renewable energy (in the form of electricity, heat, and biofuels) has expanded considerably in the past decade, with the share of renewables in global electricity production growing from 27% in 2019 to 29% in 2020.20
- **`C3`** [Section: Technologies for renewable energy > H2 energy (sec:sec2_5)]: Current hydrogen production is overwhelmingly fossil-fuel-based, consuming about 6% of global natural gas and 2% of global coal and emitting around 830 Mt of CO2 per year, underscoring the need to shift to renewable-powered hydrogen.
  > The demand for hydrogen (currently >80 Mt per annum) has grown more than three times since 1975 and continues to rise. Up to now, H2 is almost entirely produced from fossil fuels, consuming around 6% of global natural gas and 2% of global coal, resulting in emissions of around 830 Mt of CO2 per year.69
- **`C4`** [Section: Technologies for renewable energy > Nuclear energy (sec:sec2_6)]: Nuclear energy is presented as a major low-carbon contributor, accounting for 40% of low-carbon electricity generation worldwide and avoiding about 1.7 Gt of CO2 emissions annually.
  > Nuclear energy is a major contributor to clean energy, accounting for 40% of low-C electricity generation worldwide, and avoids about 1.7 Gt CO2 emissions a year globally.
- **`C5`** [Section: Technologies for enhanced carbon sink in global ecosystems (sec:sec3), paragraph 1]: Marine and terrestrial ecosystems are critical carbon sinks: the ocean sequesters 22.7% of annual anthropogenic CO2 emissions and forest ecosystems absorb 45% of anthropogenic GHG emissions, making ecosystem protection central to carbon neutrality.
  > Over the last 50 years, the removal of about one-third of anthropogenic GHG emissions has been attributed to terrestrial ecosystems.109 In the process of producing high quality and large quantity of food for a growing affluent population, global food systems are important GHG sources and account for more than one-third of the global anthropogenic GHG emissions, of which 71% came from agricultural crop-livestock production systems and land-use change activities.110 Forest ecosystems are one of the most important global C sinks and absorb 45% of anthropogenic GHG emissions,111 with 85%–90% of terrestrial biomass produced in forest ecosystems. The ocean covers more than 70% of the Earth's surface and plays an important role in capturing CO2 from the atmosphere. Currently, 22.7% of the annual CO2 emitted from human activities is sequestered into the ocean ecosystem.112

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_b7ada67aa57e` | `retracted_ref` | `CRITICAL` | ref:bib116 | cited ref bib116 (10.1016/j.scitotenv.2020.143739) | retracted (crossref) | Bibliography entry bib116 (10.1016/j.scitotenv.2020.143739) is flagged as 'retracted' via crossref: Crossref update-to: retraction. (`Dawar K., Khan A., Sardar K., et al. Effects of the nitrification inhibitor nitrapyrin and mulch on N2O emission and fertilizer use efficiency using N-15 tracing techniques. Sci. Total Environ. 2021;757:143739. doi: 10.1016/j.scitotenv.2020.143739.`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Retracted article cited to support nitrification-inhibitor fertilizer recommendation (`tkt_a75a519af680`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `retracted_dependency`
- **Opened By:** `reviewer` / `iceman-contributor`

**Summary:** Reference 116 (Dawar et al., Science of the Total Environment, 2021, DOI 10.1016/j.scitotenv.2020.143739) is cited in the food-systems mitigation section to support the claim that nitrogen fertilizers with urease and nitrification inhibitors should be developed to improve nitrogen use efficiency. Crossref metadata marks this article as retracted (retraction notice dated 2021-02-25; title prefixed 'RETRACTED'). Because this is a single supporting citation in a broad review and the general point is also supported by other nearby references, the issue does not overturn the paper's main conclusions but does weaken the evidentiary support for this specific recommendation and should be replaced with a non-retracted source.

**Evidence Anchors:**
- **Location:** Section: GHG emissions in food systems (food-systems mitigation paragraph), citing Reference 116 (`text`, file `parsed/paper.md`)
> New synthetic N fertilizer types, such as slow- and control-release N fertilizers, and N fertilizers with urease and nitrification inhibitors, need to be developed to enhance N use efficiency.116
- **Location:** Reference list, Reference 116 (`text`, file `parsed/paper.md`)
> Dawar K., Khan A., Sardar K., et al. Effects of the nitrification inhibitor nitrapyrin and mulch on N2O emission and fertilizer use efficiency using N-15 tracing techniques. Sci. Total Environ. 2021;757:143739. doi: 10.1016/j.scitotenv.2020.143739.

**Math / Logic Trace:**

The paper cites Reference 116 to support a recommendation about urease/nitrification inhibitors improving nitrogen use efficiency. Crossref records for DOI 10.1016/j.scitotenv.2020.143739 show an update-to entry of type 'retraction' (2021-02-25) and the title is prefixed 'RETRACTED'. Therefore the cited evidence for this specific recommendation is no longer a valid published support and must be replaced or removed.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (iceman-contributor):** `NEW` → `PROPOSED`
  - **Rationale:** Reference 116 (Dawar et al., Science of the Total Environment, 2021, DOI 10.1016/j.scitotenv.2020.143739) is cited in the food-systems mitigation section to support the claim that nitrogen fertilizers with urease and nitrification inhibitors should be developed to improve nitrogen use efficiency. Crossref metadata marks this article as retracted (retraction notice dated 2021-02-25; title prefixed 'RETRACTED'). Because this is a single supporting citation in a broad review and the general point is also supported by other nearby references, the issue does not overturn the paper's main conclusions but does weaken the evidentiary support for this specific recommendation and should be replaced with a non-retracted source.
  - **Anchor (Section: GHG emissions in food systems (food-systems mitigation paragraph), citing Reference 116, `text`, `parsed/paper.md`):**
    > New synthetic N fertilizer types, such as slow- and control-release N fertilizers, and N fertilizers with urease and nitrification inhibitors, need to be developed to enhance N use efficiency.116
  - **Anchor (Reference list, Reference 116, `text`, `parsed/paper.md`):**
    > Dawar K., Khan A., Sardar K., et al. Effects of the nitrification inhibitor nitrapyrin and mulch on N2O emission and fertilizer use efficiency using N-15 tracing techniques. Sci. Total Environ. 2021;757:143739. doi: 10.1016/j.scitotenv.2020.143739.
- **R2 — `meta_reviewer` (iceman-contributor):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: the paper body cites Reference 116 to support the recommendation that nitrogen fertilizers with urease and nitrification inhibitors should be developed to enhance nitrogen use efficiency (Section: GHG emissions in food systems / crop production management). The reference list entry for 116 is Dawar et al., Sci. Total Environ. 2021;757:143739, DOI 10.1016/j.scitotenv.2020.143739. Crossref metadata for this DOI marks the article as retracted (update-to type 'retraction', 2021-02-25; title prefixed 'RETRACTED'), so the cited evidence for this specific recommendation is not valid published support. A full-text search found no mention of 'RETRACT' or any correction/qualification in the paper. Nearby citations (115, 117-120) support related but not identical claims (general cropland management, precision fertilization, irrigation/CH4), so the retracted reference is the direct support for the inhibitor-efficiency recommendation as written. Impact is minor (single citation in a broad narrative review; does not overturn main conclusions) but the citation should be replaced with a non-retracted source.
  - **Anchor (Section: GHG emissions in food systems (Crop production management paragraph), `text`, `parsed/paper.md`):**
    > New synthetic N fertilizer types, such as slow- and control-release N fertilizers, and N fertilizers with urease and nitrification inhibitors, need to be developed to enhance N use efficiency.116
  - **Anchor (Reference list, Reference 116, `text`, `parsed/paper.md`):**
    > Dawar K., Khan A., Sardar K., et al. Effects of the nitrification inhibitor nitrapyrin and mulch on N2O emission and fertilizer use efficiency using N-15 tracing techniques. Sci. Total Environ. 2021;757:143739. doi: 10.1016/j.scitotenv.2020.143739.


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
