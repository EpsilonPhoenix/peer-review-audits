# Audit Report: Stress, Burnout, Anxiety and Depression among Teachers: A Scoping Review

## Executive Summary

- **Paper ID:** `10_3390_ijerph191710706_842e42f08e`
- **Status:** `in_review`
- **Authors:** Belinda Agyapong, Gloria Obuobi-Donkor, Lisa Burback, Yifeng Wei
- **Year:** 2022
- **Venue:** International Journal of Environmental Research and Public Health
- **Discipline:** Health Sciences
- **DOI:** `10.3390/ijerph191710706`
- **PMCID:** `PMC9518388`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Scoping review following PRISMA-ScR and Arksey & O'Malley five-stage framework (Sections 2.1-2.6); narrative/thematic synthesis of included studies with no pooled meta-analytic/Causal identification strategy; Joanna Briggs Institute (JBI) critical appraisal checklist used to identify high-quality studies for clinically meaningful (moderate-to-severe) prevalence ranges in Section 3.7
- **Generated At:** 2026-12-18 01:41:56 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
- **Submissions:** 6 total (6 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 10 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| In Progress | 8 |
| Total Tickets | 18 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (Method/Results) and Section 3.1 Study Characteristics] (Tables: Table A1, Table A2): The review includes 70 eligible articles totaling 143,288 teachers; 67 were quantitative cross-sectional studies, 1 was mixed quantitative-qualitative, and 2 were randomized controlled trials, with individual study sizes from 50 to 51,782.
  > total of 143,288 participants, who were all teachers.
- **`C2`** [Abstract (Results) and Section 3.7 Prevalence Range and Median for Stress, Burnout, Anxiety and Depression Reported in High Quality Studies] (Tables: Table A1, Table A2): Among high-quality studies (JBI-assessed) reporting clinically meaningful (moderate-to-severe) levels, prevalence ranged from 25.12% to 74% for burnout, 8.3% to 87.1% for stress, 38% to 41.2% for anxiety, and 4% to 77% for depression; reported medians were 67.0% (stress), 60.9% (burnout), 39.6% (anxiety), and 14% (depression).
  > considered, the prevalence of burnout ranged from 25.12% to 74%, stress ranged from 8.3% to 87.1%,
- **`C3`** [Sections 3.3 Prevalence of Stress, 3.4 Prevalence of Burnout, 3.5 Prevalence of Anxiety, and 3.6 Prevalence of Depression] (Tables: Table A1, Table A2): Across all included studies (all severity levels, heterogeneous measures), prevalence was extremely heterogeneous: stress 6.0% to 100% (median about 32.5%), burnout 2.81% to 70.9% (median 28.8%), anxiety 4.9% to 68.0% (median 26.0%), and depression 0.6% to 85.7% (median 30.7%).
  > 6.0% to 100% [28,40], with a median of about 32.5%.
- **`C4`** [Abstract (Results/Conclusion), Section 3.8 Correlates of Stress, Burnout, Anxiety and Depression, and Table 1] (Tables: Table 1, Table A1, Table A2): The most reported correlates of stress, burnout, anxiety and depression are socio-demographic factors (sex, age, gender, marital status) and school/organizational and work-related factors including years of teaching, class size, job satisfaction, and subject taught, as tallied in Table 1.
  > burnout, anxiety, and depression identified in this review include socio-demographic factors such
- **`C5`** [Section 3.9 Association between Stress, Burnout, Anxiety and Depression (also Abstract Background)] (Tables: Table A1, Table A2): There is significant overlap among the four conditions, in particular a strong association between burnout and depression: 18 articles reported a burnout-depression correlation, with 86% to 90% of teachers identified as burnt out meeting diagnostic criteria for a depressive disorder in cited studies.
  > A significant overlap was reported between stress, burnout, anxiety and depression. Eighteen articles reported a correlation between burnout and depression,

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_8ca90971b538` | `sample_drift` | `HIGH` | sec:3_1_study_characteristics | max_N=308 | min_analysis_N=10 (-298, -96.8%) | Unexplained sample size drop from 308 (sec:methods_2) to 10 (sec:3_1_study_characteristics): drop of 298 observations (96.8%) with no nearby exclusion/attrition explanation. (`N = 308 (sec:methods_2) -> N = 10 (sec:3_1_study_characteristics)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 10)

### [HIGH] Study-design split in Section 3.1 does not match the design labels in Tables A1 and A2 (`tkt_3f07c8901bb3`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 states that 67 articles were quantitative cross-sectional studies, 1 was mixed quantitative-qualitative, and 2 were randomized controlled trials. Counting each article once in Tables A1 and A2 gives 46 labelled cross-sectional and 17 labelled survey (63 together), 2 labelled longitudinal, 1 analytical, 1 random-sampling, 1 mixed-method, 1 randomized selection, and only 1 labelled randomized control trial (Peele et al., Ghana). Reaching 67 cross-sectional studies requires counting both longitudinal studies as cross-sectional, and reaching 2 trials requires counting the Gluschkoff et al. study, described only as 'Randomized selection', as a randomized controlled trial. The design composition of the evidence base is therefore misstated, although the headline prevalence ranges themselves are not recalculated from these labels.

**Evidence Anchors:**
- **Location:** Section 3.1 Study Characteristics (`text`)
> quantitative cross-sectional studies. One study was a mixed quantitative and qualitative
- **Location:** Section 3.1 Study Characteristics (`text`)
> two studies were randomized controlled trials.
- **Location:** Table A1, Skaalvik et al. row, Study Design (`appendix`)
> Norway | Longitudinal | SS = 262
- **Location:** Table A2, Schonfeld row, Study Design (`appendix`)
> New York, US | Longitudinal | SS = 255
- **Location:** Table A2, Peele et al. row, Study Design (`appendix`)
> Randomized control trial
- **Location:** Table A2, Gluschkoff et al. row, Study Design (`appendix`)
> Randomized selection
- **Location:** Table A1, Akin row, Study Design (`appendix`)
> Mixed research method

**Math / Logic Trace:**

Tally of the 70 unique articles by the Study Design column in Tables A1/A2 (Table A1 label preferred): Cross-sectional 46, Survey 17, Longitudinal 2, Analytical 1, Mixed research method 1, Random Sampling 1, Randomized control trial 1, Randomized selection 1; total 70. Claimed split 67+1+2=70 leaves no room for longitudinal studies. Cross-sectional+Survey=63; adding Analytical and Random Sampling gives 65; the claimed 67 is reached only by also counting the 2 longitudinal studies as cross-sectional. Only 1 article carries the 'Randomized control trial' label; the second claimed trial can only be the 'Randomized selection' study, which the appendix describes as a selection method with no control group or intervention findings.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 states that 67 articles were quantitative cross-sectional studies, 1 was mixed quantitative-qualitative, and 2 were randomized controlled trials. Counting each article once in Tables A1 and A2 gives 46 labelled cross-sectional and 17 labelled survey (63 together), 2 labelled longitudinal, 1 analytical, 1 random-sampling, 1 mixed-method, 1 randomized selection, and only 1 labelled randomized control trial (Peele et al., Ghana). Reaching 67 cross-sectional studies requires counting both longitudinal studies as cross-sectional, and reaching 2 trials requires counting the Gluschkoff et al. study, described only as 'Randomized selection', as a randomized controlled trial. The design composition of the evidence base is therefore misstated, although the headline prevalence ranges themselves are not recalculated from these labels.
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > quantitative cross-sectional studies. One study was a mixed quantitative and qualitative
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > two studies were randomized controlled trials.
  - **Anchor (Table A1, Skaalvik et al. row, Study Design, `appendix`):**
    > Norway | Longitudinal | SS = 262
  - **Anchor (Table A2, Schonfeld row, Study Design, `appendix`):**
    > New York, US | Longitudinal | SS = 255
  - **Anchor (Table A2, Peele et al. row, Study Design, `appendix`):**
    > Randomized control trial
  - **Anchor (Table A2, Gluschkoff et al. row, Study Design, `appendix`):**
    > Randomized selection
  - **Anchor (Table A1, Akin row, Study Design, `appendix`):**
    > Mixed research method
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently tallied the Study Design column for the 70 unique articles. With the Table A1 label preferred (Capone 2020 blank in A1 filled as Cross-sectional from A2) the tally is Cross-sectional 46, Survey 17, Longitudinal 2, Analytical 1, Mixed research method 1, Random Sampling 1, Randomized control trial 1, Randomized selection 1. The combined cross-sectional+survey bucket is 63 under any preference rule (five studies conflicting between tables, e.g. Baka, Beer, Liu 2021 [98], Chan 2002, Ptacek, merely swap between those two labels), so the reviewer's core arithmetic is preference-proof. Even counting Analytical and Random Sampling as cross-sectional gives only 65; the claimed 67 is reached only by also counting the two Longitudinal studies (Skaalvik 2020 and Schonfeld 1992, both titled longitudinal studies in the reference list) as cross-sectional. Only Peele et al. carries a Randomized control trial label; the second claimed trial would have to be Gluschkoff et al., labelled only 'Randomized selection', whose appendix row reports no intervention, control group or prevalence findings. No text, footnote or appendix passage reclassifies these designs. The mixed-method count of 1 (Akin) does match.
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > quantitative cross-sectional studies. One study was a mixed quantitative and qualitative
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > two studies were randomized controlled trials.
  - **Anchor (Table A1, Skaalvik et al. row, Study Design, `appendix`):**
    > Norway | Longitudinal | SS = 262
  - **Anchor (Table A2, Schonfeld row, Study Design, `appendix`):**
    > New York, US | Longitudinal | SS = 255
  - **Anchor (Table A2, Peele et al. row, Study Design, `appendix`):**
    > Randomized control trial
  - **Anchor (Table A2, Gluschkoff et al. row, Study Design, `appendix`):**
    > Randomized selection
  - **Anchor (Table A1, Akin row, Study Design, `appendix`):**
    > Mixed research method
  - **Verification Command (`analysis`):** `python3 -c 'counts={"Cross-sectional":46,"Survey":17,"Longitudinal":2,"Analytical":1,"Mixed research method":1,"Random Sampling":1,"Randomized control trial":1,"Randomized selection":1}; print(sum(counts.values())); print(counts["Cross-sectional"]+counts["Survey"]); print(counts["Cross-sectional"]+counts["Survey"]+counts["Analytical"]+counts["Random Sampling"]); print(counts["Randomized control trial"],counts["Longitudinal"])'` (exit `0` — Prints: 70 / 63 / 65 / 1 2 — cross-sectional+survey is 63 (65 only after also counting Analytical and Random Sampling), so 67 requires the 2 longitudinal studies; only 1 study is labelled a randomized control trial.)

### [HIGH] Continent percentages in Section 3.1 and Figure 2 do not match the countries in Tables A1 and A2 (`tkt_9872c41b96c2`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 and Figure 2 report Europe 40%, Asia 30%, North America 19%, Africa 6%, South America 1% and Oceania 4% of studies. Counting one country (or country set) per article in Tables A1 and A2 gives a different picture: 14 studies were conducted in the US alone, plus 1 in Canada and 1 in Mexico, so at least 16 of 70 studies (22.9%) are North American, not 19%. Five single-country studies are African (Nigeria 3, Egypt 1, Ghana 1), which is 7.1%, not 6%; no single-country study is South American; and only 19 studies count as Asian even when the two Turkey studies are counted as Asian, well short of the 21 implied by 30% of 70. The geographic distribution of the evidence base is therefore misstated in Figure 2 and the accompanying text.

**Evidence Anchors:**
- **Location:** Section 3.1 Study Characteristics (`text`)
> conducted in Europe (40%), followed by Asia (30%) and North America (19%).
- **Location:** Section 3.1 Study Characteristics (`text`)
> African, South America and Oceanian studies represented 6%, 1% and 4%, respectively
- **Location:** Section 3.1 Study Characteristics, Figure 2 caption (`text`)
> Figure 2. Summary of studies by continents.
- **Location:** Table A1, Schonfeld et al. row, Country (`appendix`)
> US | Survey | SS + 1386
- **Location:** Table A1, Klassen row, Country (`appendix`)
> Canada | Survey | 951/-
- **Location:** Table A2, Soria-Saucedo et al. row, Country (`appendix`)
> Mexico | Cross-sectional | SS = 43,845

**Math / Logic Trace:**

One entry per article for the 70 articles, with Turkey counted as Asia, the three-country Aydogan study counted as Europe, and the 15-country Katsantonis study left unassigned as multi-continent (the review notes one study spanned multiple continents): Europe 27/70=38.6%, Asia 19/70=27.1%, North America 16/70=22.9%, Africa 5/70=7.1%, South America 0%, Oceania 2/70=2.9%, multi-continent 1. The North America and Africa figures are lower bounds that do not depend on how the two ambiguous multi-country studies are assigned: the US alone contributes 14 studies (20.0% of 70), already above the claimed 19% for the whole of North America, and Nigeria/Egypt/Ghana contribute 5 single-country African studies (7.1%). None of these matches the percentages printed in Section 3.1 and Figure 2 after ordinary rounding to whole percentages.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 and Figure 2 report Europe 40%, Asia 30%, North America 19%, Africa 6%, South America 1% and Oceania 4% of studies. Counting one country (or country set) per article in Tables A1 and A2 gives a different picture: 14 studies were conducted in the US alone, plus 1 in Canada and 1 in Mexico, so at least 16 of 70 studies (22.9%) are North American, not 19%. Five single-country studies are African (Nigeria 3, Egypt 1, Ghana 1), which is 7.1%, not 6%; no single-country study is South American; and only 19 studies count as Asian even when the two Turkey studies are counted as Asian, well short of the 21 implied by 30% of 70. The geographic distribution of the evidence base is therefore misstated in Figure 2 and the accompanying text.
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > conducted in Europe (40%), followed by Asia (30%) and North America (19%).
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > African, South America and Oceanian studies represented 6%, 1% and 4%, respectively
  - **Anchor (Section 3.1 Study Characteristics, Figure 2 caption, `text`):**
    > Figure 2. Summary of studies by continents.
  - **Anchor (Table A1, Schonfeld et al. row, Country, `appendix`):**
    > US | Survey | SS + 1386
  - **Anchor (Table A1, Klassen row, Country, `appendix`):**
    > Canada | Survey | 951/-
  - **Anchor (Table A2, Soria-Saucedo et al. row, Country, `appendix`):**
    > Mexico | Cross-sectional | SS = 43,845
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently counted one country entry per article for all 70 unique studies in Tables A1/A2 (Europe 27, Asia 19 with both Turkey studies counted as Asia, North America 16, Africa 5, Oceania 2, multi-continent Katsantonis 1, South America 0; Aydogan counted as Europe). The Figure 2 image itself shows the same slices as the text (Europe 40%, Asia 30%, North America 19%, Africa 6%, South America 1%, Oceania 4%). Key bounds do not depend on ambiguous assignments: the US alone contributes 14 studies (20.0% of 70), already above the claimed 19% for all of North America, and US 14 + Canada 1 + Mexico 1 = 16 (22.9%). Nigeria 3 + Egypt 1 + Ghana 1 = 5 African studies (7.1%, not 6%), and Asia is only 19/70=27.1% even with Turkey as Asia, not 30%. I inspected Section 3.1, Figure 2 and footnotes: the only counting note is that one study spanned multiple continents; no alternative denominator or assignment rule is stated that reproduces the printed percentages, and the text/figure explicitly describe shares of studies. Consensus flaw confirmed.
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > conducted in Europe (40%), followed by Asia (30%) and North America (19%).
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > African, South America and Oceanian studies represented 6%, 1% and 4%, respectively
  - **Anchor (Section 3.1 Study Characteristics, Figure 2 caption, `text`):**
    > Figure 2. Summary of studies by continents.
  - **Anchor (Table A1, Schonfeld et al. row, Country, `appendix`):**
    > US | Survey | SS + 1386
  - **Anchor (Table A1, Klassen row, Country, `appendix`):**
    > Canada | Survey | 951/-
  - **Anchor (Table A2, Soria-Saucedo et al. row, Country, `appendix`):**
    > Mexico | Cross-sectional | SS = 43,845
  - **Verification Command (`analysis`):** `python3 -c 'n=70; print("NorthAmerica16",16/n*100); print("US14",14/n*100); print("Africa5",5/n*100); print("Asia19",19/n*100); print("Europe27",27/n*100); print("Oceania2",2/n*100)'` (exit `0` — Prints: NorthAmerica16 22.857... / US14 20.0 / Africa5 7.142... / Asia19 27.142... / Europe27 38.571... / Oceania2 2.857... — none matches the claimed 19/6/30/40/4 after rounding; US-only already exceeds claimed North America share.)

### [HIGH] Scale denominators in Section 3.1 contradict the review's own outcome counts in Figures 3 and 4 (`tkt_7ed2acc6f122`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 gives outcome groupings (Figure 3) that sum to 70 articles and imply 34 studies reporting stress, 32 reporting burnout, 24 reporting anxiety and 45 reporting depression (the totals shown in Figure 4), with 52 studies reporting depression or anxiety. The same section then calculates scale percentages using different denominators: 29 studies for stress scales and 55 studies for depression/anxiety scales, while correctly using 32 for burnout scales. Using 29 instead of 34 inflates the reported share for the Depression Anxiety Stress Scale as a stress measure from 26.5% (9 of 34) to the printed 31%; using 55 instead of 52 understates the CES-D share from 26.9% (14 of 52) to the printed 25%. At least one of the two sets of numbers in Section 3.1 is wrong.

**Evidence Anchors:**
- **Location:** Section 3.1 Study Characteristics, paragraph describing Figure 3 (`text`)
> Some articles reported on a single outcome, such as stress (N = 9), burnout (N = 8), or depression (N = 6).
- **Location:** Section 3.1 Study Characteristics, paragraph describing Figure 3 (`text`)
> Burnout and depression (N = 15), stress and depression (N = 5), burnout and anxiety (N = 2), anxiety and depression (N = 4), and stress and anxiety (N = 4), were commonly paired outcomes.
- **Location:** Section 3.1 Study Characteristics, paragraph describing Figure 3 (`text`)
> anxiety, depression, and stress (N = 10); anxiety, burnout and depression (N = 1); stress, burnout and anxiety (N = 1); stress, burnout, and depression (N = 2).
- **Location:** Section 3.1 Study Characteristics, scales paragraph (`text`)
> The most frequently utilized scales for measuring depressive or anxiety symptoms (55 studies) were
- **Location:** Section 3.1 Study Characteristics, scales paragraph (`text`)
> For the 29 studies measuring stress, the most common scales utilized were
- **Location:** Section 3.1 Study Characteristics, scales paragraph (`text`)
> Most of the articles (27 of 32; 84%) used

**Math / Logic Trace:**

Summing the Figure 3 outcome groups that include stress: 9 (stress only) + 5 (stress/depression) + 4 (stress/anxiety) + 1 (burnout/stress) + 10 (anxiety/depression/stress) + 1 (stress/burnout/anxiety) + 2 (stress/burnout/depression) + 2 (all four) = 34, matching Figure 4 (Stress 34, Burnout 32, Anxiety 24, Depression 45). Depression-or-anxiety studies = 70 minus the 18 studies reporting neither (9 stress-only + 8 burnout-only + 1 burnout/stress) = 52; equivalently 45 + 24 - 17 reporting both. The scales paragraph nevertheless uses 29 for stress and 55 for depression/anxiety. Corrected shares: DASS stress 9/34=26.5% not 9/29=31.0%; CES-D 14/52=26.9% not 14/55=25.5%. The burnout denominator (32) is the only one that agrees with Figure 4.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 gives outcome groupings (Figure 3) that sum to 70 articles and imply 34 studies reporting stress, 32 reporting burnout, 24 reporting anxiety and 45 reporting depression (the totals shown in Figure 4), with 52 studies reporting depression or anxiety. The same section then calculates scale percentages using different denominators: 29 studies for stress scales and 55 studies for depression/anxiety scales, while correctly using 32 for burnout scales. Using 29 instead of 34 inflates the reported share for the Depression Anxiety Stress Scale as a stress measure from 26.5% (9 of 34) to the printed 31%; using 55 instead of 52 understates the CES-D share from 26.9% (14 of 52) to the printed 25%. At least one of the two sets of numbers in Section 3.1 is wrong.
  - **Anchor (Section 3.1 Study Characteristics, paragraph describing Figure 3, `text`):**
    > Some articles reported on a single outcome, such as stress (N = 9), burnout (N = 8), or depression (N = 6).
  - **Anchor (Section 3.1 Study Characteristics, paragraph describing Figure 3, `text`):**
    > Burnout and depression (N = 15), stress and depression (N = 5), burnout and anxiety (N = 2), anxiety and depression (N = 4), and stress and anxiety (N = 4), were commonly paired outcomes.
  - **Anchor (Section 3.1 Study Characteristics, paragraph describing Figure 3, `text`):**
    > anxiety, depression, and stress (N = 10); anxiety, burnout and depression (N = 1); stress, burnout and anxiety (N = 1); stress, burnout, and depression (N = 2).
  - **Anchor (Section 3.1 Study Characteristics, scales paragraph, `text`):**
    > The most frequently utilized scales for measuring depressive or anxiety symptoms (55 studies) were
  - **Anchor (Section 3.1 Study Characteristics, scales paragraph, `text`):**
    > For the 29 studies measuring stress, the most common scales utilized were
  - **Anchor (Section 3.1 Study Characteristics, scales paragraph, `text`):**
    > Most of the articles (27 of 32; 84%) used
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified purely from Section 3.1 text and the Figure 3/Figure 4 images. The Figure 3 outcome groups sum to 70 and imply stress 34, burnout 32, anxiety 24, depression 45, matching the Figure 4 bars (45/34/32/24) exactly; depression-or-anxiety union = 70 minus the 18 studies reporting neither (9 stress-only + 8 burnout-only + 1 burnout/stress) = 52. The same section then uses denominators of 29 studies for stress scales and 55 studies for depressive/anxiety scales, while correctly using 32 for burnout (27 of 32 = 84%). No footnote or later passage redefines the 29/55 denominators as a subset (e.g. studies naming a scale); the text presents them as the studies measuring stress and the studies measuring depressive or anxiety symptoms. Hence at least one set in Section 3.1 is wrong: DASS as a stress scale is 9/29=31.0% as printed but 9/34=26.5% on the Figure 4 denominator, and CES-D is 14/55=25.5% as printed but 14/52=26.9% on the computed denominator.
  - **Anchor (Section 3.1 Study Characteristics, paragraph describing Figure 3, `text`):**
    > Some articles reported on a single outcome, such as stress (N = 9), burnout (N = 8), or depression (N = 6).
  - **Anchor (Section 3.1 Study Characteristics, paragraph describing Figure 3, `text`):**
    > Burnout and depression (N = 15), stress and depression (N = 5), burnout and anxiety (N = 2), anxiety and depression (N = 4), and stress and anxiety (N = 4), were commonly paired outcomes.
  - **Anchor (Section 3.1 Study Characteristics, paragraph describing Figure 3, `text`):**
    > anxiety, depression, and stress (N = 10); anxiety, burnout and depression (N = 1); stress, burnout and anxiety (N = 1); stress, burnout, and depression (N = 2).
  - **Anchor (Section 3.1 Study Characteristics, scales paragraph, `text`):**
    > The most frequently utilized scales for measuring depressive or anxiety symptoms (55 studies) were
  - **Anchor (Section 3.1 Study Characteristics, scales paragraph, `text`):**
    > For the 29 studies measuring stress, the most common scales utilized were
  - **Anchor (Section 3.1 Study Characteristics, scales paragraph, `text`):**
    > Most of the articles (27 of 32; 84%) used
  - **Verification Command (`analysis`):** `python3 -c 'stress=9+5+4+1+10+1+2+2; burnout=8+15+2+1+1+1+2+2; anxiety=2+4+4+10+1+1+2; depression=6+15+5+4+10+1+2+2; print(stress,burnout,anxiety,depression); print("dep_or_anx",70-(9+8+1)); print("DASSstress",9/29*100,9/34*100); print("CESD",14/55*100,14/52*100)'` (exit `0` — Prints: 34 32 24 45 / dep_or_anx 52 / DASSstress 31.03 26.47 / CESD 25.45 26.92 — Figure 3/4 imply denominators 34 and 52, contradicting the printed scale denominators 29 and 55 (burnout 32 matches).)

### [HIGH] Table 1 gives the same twelve-study list to five different burnout demographics (`tkt_7e9062f02703`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 repeats one identical list of twelve studies for sex, age, gender, marital status and years taught as burnout correlates, and another identical nine-study list for sex, age and gender as stress correlates. The study summaries in Tables A1 and A2 show that individual studies in those lists examined only one or two of these demographics, so Table 1 greatly inflates how many studies support each demographic link. The ranking of the most reported correlates in the review cannot be trusted from this table.

**Evidence Anchors:**
- **Location:** Table 1, Demographic Correlates, Sex row (`table`)
> Sex | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,41,52,63,74,80]
- **Location:** Table 1, Demographic Correlates, Marital Status row (`table`)
> Marital Status | ✓ | [40,47,51–55,63,67,68,72,73] |  |  | ✓ | [66] |  |
- **Location:** Section 4.2, first paragraph (`text`)
> degree of burnout [40,47,51–55,63,67,68,72,73], although conflicting results were reported
- **Location:** Table A1, Beer et al. 1992 row (`appendix`)
> Burnout and stress: gender, level
- **Location:** Table A1, Akin 2019 row (`appendix`)
> DP: marital status.
- **Location:** Table A1, Kinnunen et al. 1994 row (`appendix`)
> EE: gender.

**Math / Logic Trace:**

Table 1 repeats one exact citation string for Burnout under Sex, Age, Gender, Marital Status and Years taught/Teaching Experience: [40,47,51-55,63,67,68,72,73], which expands to 12 studies. Five rows x 12 studies = 60 study-row credits. It likewise repeats [42,53,57,66,74-78] (9 studies) under Sex, Age and Gender for Stress. Section 4.2 supplies the likely source: one lumped sentence says gender, sex, age, marital status and years teaching correlated with burnout followed by that same 12-study list, and Table 1 then splits the lumped list into every row. The appendix rows contradict the split: Beer et al. list only gender and level taught for burnout/stress; Akin lists only marital status for depersonalization and number of children for reduced personal accomplishment; Kinnunen lists only gender for emotional exhaustion. A reader tallying Table 1 therefore counts each of the 12 studies as supporting all five demographics, inflating the claim in Section 3.8 that these are the most reported correlates.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 repeats one identical list of twelve studies for sex, age, gender, marital status and years taught as burnout correlates, and another identical nine-study list for sex, age and gender as stress correlates. The study summaries in Tables A1 and A2 show that individual studies in those lists examined only one or two of these demographics, so Table 1 greatly inflates how many studies support each demographic link. The ranking of the most reported correlates in the review cannot be trusted from this table.
  - **Anchor (Table 1, Demographic Correlates, Sex row, `table`):**
    > Sex | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,41,52,63,74,80]
  - **Anchor (Table 1, Demographic Correlates, Marital Status row, `table`):**
    > Marital Status | ✓ | [40,47,51–55,63,67,68,72,73] |  |  | ✓ | [66] |  |
  - **Anchor (Section 4.2, first paragraph, `text`):**
    > degree of burnout [40,47,51–55,63,67,68,72,73], although conflicting results were reported
  - **Anchor (Table A1, Beer et al. 1992 row, `appendix`):**
    > Burnout and stress: gender, level
  - **Anchor (Table A1, Akin 2019 row, `appendix`):**
    > DP: marital status.
  - **Anchor (Table A1, Kinnunen et al. 1994 row, `appendix`):**
    > EE: gender.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified in Table 1 (parsed table_1): the Burnout column repeats the identical citation string [40,47,51-55,63,67,68,72,73] (12 studies) for Sex, Age, Gender, Marital Status and Years taught/Teaching Experience, and the Stress column repeats [42,53,57,66,74-78] (9 studies) for Sex, Age and Gender. Section 4.2 shows the likely source - one lumped sentence listing gender, sex, age, marital status and years teaching against that single 12-study list - which Table 1 then splits into every row. The appendix summaries contradict the split: e.g. Beer et al. list only gender and level taught, Akin lists marital status only for depersonalisation, and Kinnunen et al. list gender only for emotional exhaustion. No footnote, limitation or appendix note explains the citations as pooled group citations. Table 1 therefore credits each of the 12 studies with all five burnout demographics (60 study-row credits) and inflates the Section 3.8 claim that these are the most reported correlates. Consensus flaw confirmed.
  - **Anchor (Table 1, Demographic Correlates, Sex row, `table`):**
    > Sex | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,41,52,63,74,80]
  - **Anchor (Table 1, Demographic Correlates, Gender row, `table`):**
    > Gender | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,42,51,70,81,82]
  - **Anchor (Table 1, Demographic Correlates, Marital Status row, `table`):**
    > Marital Status | ✓ | [40,47,51–55,63,67,68,72,73] |  |  | ✓ | [66] |  |
  - **Anchor (Section 4.2, first paragraph, `text`):**
    > degree of burnout [40,47,51–55,63,67,68,72,73], although conflicting results were reported
  - **Anchor (Table A1, Beer et al. 1992 row, `appendix`):**
    > Burnout and stress: gender, level
  - **Anchor (Table A1, Akin 2019 row, `appendix`):**
    > DP: marital status.

### [HIGH] Sex and gender are counted twice while opposite and no-difference findings are hidden in single tick marks (`tkt_7dc7d4e1e133`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 counts sex and gender as two separate most-reported factors, but their study lists are identical for burnout, stress and anxiety and overlap in only one study for depression. The ticks also show no direction, hiding that included studies point in opposite directions for women and men and sometimes find no difference, and that younger versus older teachers are each reported as more depressed. This makes a disputed comparison look like settled evidence.

**Evidence Anchors:**
- **Location:** Table 1, Demographic Correlates, Gender row (`table`)
> Gender | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,42,51,70,81,82]
- **Location:** Section 4.4, paragraph on gender and depression (`text`)
> no gender differences in teacher depression levels [53].
- **Location:** Section 4.2, paragraph on sex differences in burnout (`text`)
> whilst other studies reported that burnout was higher
- **Location:** Section 3.8, paragraph after Table 1 introduction (`text`)
> and that depressive symptoms in men and women were similar [64,69].
- **Location:** Section 4.4, paragraph on age and depression (`text`)
> reporting higher depression levels in younger teachers [42] and others reporting higher

**Math / Logic Trace:**

Table 1 lists Sex and Gender as separate rows and both are named among the most reported correlates in Section 3.8. For Burnout, Stress and Anxiety the Sex and Gender citation lists are identical. For Depression they are Sex [28,41,52,63,74,80] versus Gender [28,42,51,70,81,82]: intersection size 1 (only reference 28), union size 11. The same underlying female/male comparisons are thus sometimes counted under Sex, sometimes under Gender, doubling the apparent breadth of support. The tick marks also carry no direction and admit no null result, although the text reports direction conflicts: female teachers higher burnout in some studies and male teachers higher in others (Section 4.2); female teachers higher depression in some studies and no gender difference in another (Section 4.4); younger teachers higher depression in one study and older teachers higher in another (Section 4.4); and no significant demographic correlations / similar depressive symptoms in men and women in the studies cited in Section 3.8. Presenting only direction-less ticks makes a contested, sometimes null, comparison look like a settled correlate.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 counts sex and gender as two separate most-reported factors, but their study lists are identical for burnout, stress and anxiety and overlap in only one study for depression. The ticks also show no direction, hiding that included studies point in opposite directions for women and men and sometimes find no difference, and that younger versus older teachers are each reported as more depressed. This makes a disputed comparison look like settled evidence.
  - **Anchor (Table 1, Demographic Correlates, Gender row, `table`):**
    > Gender | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,42,51,70,81,82]
  - **Anchor (Section 4.4, paragraph on gender and depression, `text`):**
    > no gender differences in teacher depression levels [53].
  - **Anchor (Section 4.2, paragraph on sex differences in burnout, `text`):**
    > whilst other studies reported that burnout was higher
  - **Anchor (Section 3.8, paragraph after Table 1 introduction, `text`):**
    > and that depressive symptoms in men and women were similar [64,69].
  - **Anchor (Section 4.4, paragraph on age and depression, `text`):**
    > reporting higher depression levels in younger teachers [42] and others reporting higher
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Table 1: Sex and Gender are separate rows, both named among the most reported correlates in Section 3.8 and the Discussion, yet their citation lists are identical for Burnout, Stress and Anxiety, and for Depression (Sex [28,41,52,63,74,80] vs Gender [28,42,51,70,81,82]) overlap in only one reference (28, union 11). The same female/male comparisons are thus double-counted under two labels in the most-reported ranking. The ticks also carry no direction and no null category. Sections 4.1, 4.2 and 4.4 do discuss conflicting directions in prose, but that does not fix Table 1 or the Section 3.8 ranking, which still present sex and gender as two settled key factors: the text itself reports male teachers higher for burnout in some studies, no gender difference for depression in another, similar depressive symptoms in women and men, and younger vs older teachers each higher for depression. No footnote or limitation addresses the double counting. The table-specific flaw stands as claimed.
  - **Anchor (Table 1, Demographic Correlates, Sex row, `table`):**
    > Sex | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,41,52,63,74,80]
  - **Anchor (Table 1, Demographic Correlates, Gender row, `table`):**
    > Gender | ✓ | [40,47,51–55,63,67,68,72,73] | ✓ | [42,53,57,66,74–78] | ✓ | [42,79] | ✓ | [28,42,51,70,81,82]
  - **Anchor (Section 4.4, paragraph on gender and depression, `text`):**
    > no gender differences in teacher depression levels [53].
  - **Anchor (Section 4.2, paragraph on sex differences in burnout, `text`):**
    > whilst other studies reported that burnout was higher
  - **Anchor (Section 3.8, paragraph after Table 1 introduction, `text`):**
    > and that depressive symptoms in men and women were similar [64,69].
  - **Anchor (Section 4.4, paragraph on age and depression, `text`):**
    > reporting higher depression levels in younger teachers [42] and others reporting higher

### [HIGH] Four unlike depression rows in Table 1 carry the identical four-study citation list (`tkt_aaee30063177`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** For depression, Table 1 gives the same four studies to work factors/job strain, subjects/level taught, student type/behaviour and effort-reward imbalance, with job satisfaction/absenteeism carrying the same list plus one more study. The study summaries show each of those four studies actually examined different things, such as spousal help, teaching children with special needs, subject taught, or effort-reward imbalance. Each row therefore looks much better supported than the underlying summaries warrant.

**Evidence Anchors:**
- **Location:** Table 1, School and professional correlates, Work factors/job strain row (`table`)
> Work factors/job strain | ✓ | [18,42,67,84] | ✓ | [42,45,77,78] | ✓ | [42] | ✓ | [42,50,51,80]
- **Location:** Table 1, School and professional correlates, Subjects/Level taught row (`table`)
> Subjects/Level taught | ✓ | [7,51,72] | ✓ | [75,78,85] | ✓ | [51,65] | ✓ | [42,50,51,80]
- **Location:** Table 1 continued, Social and other correlates, Effort-reward imbalance row (`table`)
> Effort-reward imbalance |  |  |  |  |  |  | ✓ | [42,50,51,80]
- **Location:** Table A2, Szigeti et al. 2017 row (`appendix`)
> children with special needs, general
- **Location:** Table A2, Gluschkoff et al. 2016 row (`appendix`)
> associations with effort–reward
- **Location:** Table A2, Othman et al. 2019 row (`appendix`)
> female, spousal help, educational

**Math / Logic Trace:**

In the Depression column, [42,50,51,80] appears verbatim for Work factors/job strain, Subjects/Level taught, Student type/Behavior and Effort-reward imbalance (4 rows), and Job Satisfaction/Absenteeism carries the same list plus reference 81. That implies each of the four studies supports each of these unlike variables for depression. The appendix rows support only fragments: Othman et al. list female sex, spousal help, educational status and having 1-3 children; Szigeti et al. list teaching children with special needs and the general burnout factor; Kinnunen et al. list subject taught, age, job competence/aspiration, sex and poor work ability for job-related anxiety/depression; Gluschkoff et al. list effort-reward imbalance, job strain and non-restorative sleep. At most one or two of the five Table 1 rows per study are supported, so the repeated list manufactures four-study backing for rows that have far thinner support in the review's own study summaries.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** For depression, Table 1 gives the same four studies to work factors/job strain, subjects/level taught, student type/behaviour and effort-reward imbalance, with job satisfaction/absenteeism carrying the same list plus one more study. The study summaries show each of those four studies actually examined different things, such as spousal help, teaching children with special needs, subject taught, or effort-reward imbalance. Each row therefore looks much better supported than the underlying summaries warrant.
  - **Anchor (Table 1, School and professional correlates, Work factors/job strain row, `table`):**
    > Work factors/job strain | ✓ | [18,42,67,84] | ✓ | [42,45,77,78] | ✓ | [42] | ✓ | [42,50,51,80]
  - **Anchor (Table 1, School and professional correlates, Subjects/Level taught row, `table`):**
    > Subjects/Level taught | ✓ | [7,51,72] | ✓ | [75,78,85] | ✓ | [51,65] | ✓ | [42,50,51,80]
  - **Anchor (Table 1 continued, Social and other correlates, Effort-reward imbalance row, `table`):**
    > Effort-reward imbalance |  |  |  |  |  |  | ✓ | [42,50,51,80]
  - **Anchor (Table A2, Szigeti et al. 2017 row, `appendix`):**
    > children with special needs, general
  - **Anchor (Table A2, Gluschkoff et al. 2016 row, `appendix`):**
    > associations with effort–reward
  - **Anchor (Table A2, Othman et al. 2019 row, `appendix`):**
    > female, spousal help, educational
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Table 1 Depression column: [42,50,51,80] appears verbatim for Work factors/job strain, Subjects/Level taught, Student type/Behavior and Effort-reward imbalance, with Job Satisfaction/Absenteeism carrying the same list plus reference 81. Section 4.4 opens with the lumped sentence that socio-demographic, school and work-related factors are associated with anxiety and depression [42,50,51,80], which appears to have been copied into each unlike row. The appendix rows support only fragments: Othman et al. [42] list female sex, spousal help and educational status; Szigeti et al. [50] list teaching children with special needs and the general burnout factor; Kinnunen et al. [51] list subject taught, age, job competence/aspiration, sex and poor work ability; Gluschkoff et al. [80] list effort-reward imbalance and job strain. Each of the four studies therefore cannot support all four rows as printed, and no footnote explains pooled citations. Consensus flaw confirmed.
  - **Anchor (Table 1, School and professional correlates, Work factors/job strain row, `table`):**
    > Work factors/job strain | ✓ | [18,42,67,84] | ✓ | [42,45,77,78] | ✓ | [42] | ✓ | [42,50,51,80]
  - **Anchor (Table 1, School and professional correlates, Subjects/Level taught row, `table`):**
    > Subjects/Level taught | ✓ | [7,51,72] | ✓ | [75,78,85] | ✓ | [51,65] | ✓ | [42,50,51,80]
  - **Anchor (Table 1, School and professional correlates, Student type/Behavior row, `table`):**
    > Student type/Behavior |  |  | ✓ | [45,77] |  |  | ✓ | [42,50,51,80]
  - **Anchor (Table 1 continued, Social and other correlates, Effort-reward imbalance row, `table`):**
    > Effort-reward imbalance |  |  |  |  |  |  | ✓ | [42,50,51,80]
  - **Anchor (Table A2, Szigeti et al. 2017 row, `appendix`):**
    > children with special needs, general
  - **Anchor (Table A2, Gluschkoff et al. 2016 row, `appendix`):**
    > associations with effort–reward
  - **Anchor (Table A2, Othman et al. 2019 row, `appendix`):**
    > female, spousal help, educational

### [HIGH] Marital status is blank for stress and depression in Table 1 despite study summaries linking it to both (`tkt_d00422ab4494`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 leaves marital status blank for teacher stress and for depression, and credits the single cited study for marital status only under anxiety. The review's own study summaries link marital status or spousal help to stress in several studies and to depression in others, including married teachers reporting more stress. Two outcome cells for a factor named as a key correlate in the abstract are therefore missing or misplaced.

**Evidence Anchors:**
- **Location:** Table 1, Demographic Correlates, Marital Status row (`table`)
> Marital Status | ✓ | [40,47,51–55,63,67,68,72,73] |  |  | ✓ | [66] |  |
- **Location:** Table A1, Ratanasiripong et al. 2021 row (`appendix`)
> Stress: marital status negative
- **Location:** Table A2, Ratanasiripong et al. 2021 row (`appendix`)
> status, marital status, classroom size,
- **Location:** Table A1, Adeniyi et al. 2010 row (`appendix`)
> Stress: marital status, teaching
- **Location:** Section 3.8, concluding paragraph before Section 3.9 (`text`)
> 55% of teachers without spousal support had depression [42]
- **Location:** Table A2, Ali et al. 2021 row (`appendix`)
> experience more stress. | Married couples scored higher

**Math / Logic Trace:**

Read Table 1's Marital Status row left to right: Burnout ticked with the 12-study bundle, Stress blank, Anxiety ticked with [66] only, Depression blank. The review's own study summaries fill the blank cells: Ratanasiripong et al. are summarised with marital status negatively related to stress (Table A1) and with marital status among depression correlates (Table A2); Adeniyi et al. are summarised with marital status among stress correlates (Table A1); Othman et al. are summarised as lack of spousal help with 55% depressed, repeated in the Section 3.8 text. Ali et al. are summarised as married physical education teachers experiencing more stress and married couples scoring higher on stress, yet Table 1 credits [66] only under Anxiety and leaves Stress blank. Two of the four outcome cells for a headline correlate named in the abstract and discussion are therefore wrong by omission/misplacement against the review's own extraction tables.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 leaves marital status blank for teacher stress and for depression, and credits the single cited study for marital status only under anxiety. The review's own study summaries link marital status or spousal help to stress in several studies and to depression in others, including married teachers reporting more stress. Two outcome cells for a factor named as a key correlate in the abstract are therefore missing or misplaced.
  - **Anchor (Table 1, Demographic Correlates, Marital Status row, `table`):**
    > Marital Status | ✓ | [40,47,51–55,63,67,68,72,73] |  |  | ✓ | [66] |  |
  - **Anchor (Table A1, Ratanasiripong et al. 2021 row, `appendix`):**
    > Stress: marital status negative
  - **Anchor (Table A2, Ratanasiripong et al. 2021 row, `appendix`):**
    > status, marital status, classroom size,
  - **Anchor (Table A1, Adeniyi et al. 2010 row, `appendix`):**
    > Stress: marital status, teaching
  - **Anchor (Section 3.8, concluding paragraph before Section 3.9, `text`):**
    > 55% of teachers without spousal support had depression [42]
  - **Anchor (Table A2, Ali et al. 2021 row, `appendix`):**
    > experience more stress. | Married couples scored higher
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Table 1: the Marital Status row is ticked for Burnout (12-study bundle) and Anxiety ([66] only) but blank for Stress and Depression. The review's own appendix summaries fill both blank cells: Ratanasiripong et al. [40] are summarised with marital status negatively related to stress (Table A1) and with marital status among depression correlates (Table A2); Adeniyi et al. [78] are summarised with marital status among stress correlates (Table A1); Othman et al. [42] link lack of spousal help to depression (55% depressed, repeated in Section 3.8 text); and Ali et al. [66] - the sole study Table 1 credits, under Anxiety - are summarised as married teachers experiencing more stress and married couples scoring higher on stress. Two of four cells for a factor named among the most reported correlates in Section 3.8, the Discussion and the Abstract are therefore missing or misplaced against the review's own extraction tables, with no footnote or limitation explaining the blanks. Consensus flaw confirmed.
  - **Anchor (Table 1, Demographic Correlates, Marital Status row, `table`):**
    > Marital Status | ✓ | [40,47,51–55,63,67,68,72,73] |  |  | ✓ | [66] |  |
  - **Anchor (Table A1, Ratanasiripong et al. 2021 row, `appendix`):**
    > Stress: marital status negative
  - **Anchor (Table A2, Ratanasiripong et al. 2021 row, `appendix`):**
    > status, marital status, classroom size,
  - **Anchor (Table A1, Adeniyi et al. 2010 row, `appendix`):**
    > Stress: marital status, teaching
  - **Anchor (Section 3.8, concluding paragraph before Section 3.9, `text`):**
    > 55% of teachers without spousal support had depression [42]
  - **Anchor (Table A2, Ali et al. 2021 row, `appendix`):**
    > experience more stress. | Married couples scored higher

### [HIGH] Section 3.9 article counts do not match the studies listed beside them (`tkt_481d1aaa0323`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.9 claims that 18 articles link burnout and depression, 3 link burnout and anxiety, and 7 link stress and anxiety. The reference lists printed in those same sentences contain 16, 2 and 4 articles respectively. The stress-depression count of 6 does match its list. The three mismatches overstate how much documented evidence sits behind the overlap statements.

**Evidence Anchors:**
- **Location:** Section 3.9, first paragraph (`text`)
> Eighteen articles reported a correlation between burnout and depression,
- **Location:** Section 3.9, first paragraph (`text`)
> Three articles reported a correlation between burnout and anxiety symptoms [52,64].
- **Location:** Section 3.9, first paragraph (`text`)
> between stress and anxiety [28,58,65,71].

**Math / Logic Trace:**

Count the references printed in Section 3.9 itself. Burnout-depression: the text claims 18 articles but lists [3,18,25,41,42,48,50,52,54,60,64,69,84,86,92,95] = 16 references (shortfall 2). Burnout-anxiety: claims 3 articles but lists [52,64] = 2 (shortfall 1). Stress-anxiety: claims 7 articles but lists [28,58,65,71] immediately after the claim = 4 (shortfall 3; this is the only citation list the sentence provides). Stress-depression claims 6 and lists 6, which matches and shows the counting method. The three mismatches overstate the documented evidence base for the overlaps asserted in the abstract background and in claim C5, even though the qualitative overlap discussion continues in the section.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.9 claims that 18 articles link burnout and depression, 3 link burnout and anxiety, and 7 link stress and anxiety. The reference lists printed in those same sentences contain 16, 2 and 4 articles respectively. The stress-depression count of 6 does match its list. The three mismatches overstate how much documented evidence sits behind the overlap statements.
  - **Anchor (Section 3.9, first paragraph, `text`):**
    > Eighteen articles reported a correlation between burnout and depression,
  - **Anchor (Section 3.9, first paragraph, `text`):**
    > Three articles reported a correlation between burnout and anxiety symptoms [52,64].
  - **Anchor (Section 3.9, first paragraph, `text`):**
    > between stress and anxiety [28,58,65,71].
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Counted the references printed in Section 3.9 itself. Burnout-depression: text claims eighteen articles but lists [3,18,25,41,42,48,50,52,54,60,64,69,84,86,92,95] = 16 (shortfall 2). Burnout-anxiety: claims three articles but lists [52,64] = 2 (shortfall 1). Stress-anxiety: claims seven articles but the only citation list in that sentence is [28,58,65,71] = 4 (shortfall 3). The fourth pair acts as a control showing the intended counting method: stress-depression claims six and lists six [28,31,43,61,68,71]. No footnote, appendix or later sentence supplies the missing references. The three mismatches overstate the documented evidence base behind the overlap statements in claim C5. Consensus flaw confirmed.
  - **Anchor (Section 3.9, first paragraph, `text`):**
    > Eighteen articles reported a correlation between burnout and depression,
  - **Anchor (Section 3.9, first paragraph, `text`):**
    > burnout [3,18,25,41,42,48,50,52,54,60,64,69,84,86,92,95].
  - **Anchor (Section 3.9, first paragraph, `text`):**
    > Three articles reported a correlation between burnout and anxiety symptoms [52,64].
  - **Anchor (Section 3.9, first paragraph, `text`):**
    > between stress and anxiety [28,58,65,71].

### [MEDIUM] Participant total in Section 3.1 does not match Tables A1 and A2 sample sizes (`tkt_8fcf24a780ea`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.1 says the 70 articles include 143,288 participants. Adding the sample size printed for each article once in Tables A1 and A2 gives 144,028, which is 740 higher. Even after correcting four reversed respondent/invited fractions and three conflicting duplicate entries using the percentages and country breakdowns printed in the tables themselves, the sum is 143,626, still 338 higher than claimed. One entry prints only '/267 (26%)' with no respondent number, so the claimed total cannot be reproduced from the published tables. The gap is small relative to the total and does not change the prevalence ranges, but the headline participant count is not verifiable as printed.

**Evidence Anchors:**
- **Location:** Section 3.1 Study Characteristics (`text`)
> total of 143,288 participants, who were all teachers.
- **Location:** Table A1, Cook et al. row, Sample/Population Size (`appendix`)
> 180/105/58.5%
- **Location:** Table A1, Capel row, Sample/Population Size (`appendix`)
> 640/405/63.3%
- **Location:** Table A1, Belcastro et al. row, Sample/Population Size (`appendix`)
> 428/359 (84%)
- **Location:** Table A1, Aydogan row, Sample/Population Size (`appendix`)
> 255/306 (83%)
- **Location:** Table A2, Aydogan row, Sample Size/Population Size (`appendix`)
> SS = 235
- **Location:** Tables A1 and A2, Steinhardt et al. row, Sample Size/Population Size (`appendix`)
> /267 (26%)

**Math / Logic Trace:**

Naive sum of the 70 printed sample sizes (each article once, Ramberg final SS=2732, Bianchi 2021 country Ns summed to 5520) = 144,028; 144,028-143,288=740. Reversed fractions corrected from the printed percentages: Cook 105/180=58.3% (printed 58.5%), Capel 405/640=63.3%, Belcastro 359/428=83.9% (printed 84%), Al-Gelban 189/195=96.9%. Duplicate conflicts corrected from the other table / country breakdown: Aydogan 83+78+74=235 (not 255), Jurado 498/602=82.7% (not 496), Gosnell 124/400=31.0% (not 123). Corrected sum = 143,626; 143,626-143,288=338. Steinhardt et al. prints no respondent number, so no reading of the printed tables yields 143,288. The claimed individual range 50 to 51,782 does match the smallest and largest printed samples.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.1 says the 70 articles include 143,288 participants. Adding the sample size printed for each article once in Tables A1 and A2 gives 144,028, which is 740 higher. Even after correcting four reversed respondent/invited fractions and three conflicting duplicate entries using the percentages and country breakdowns printed in the tables themselves, the sum is 143,626, still 338 higher than claimed. One entry prints only '/267 (26%)' with no respondent number, so the claimed total cannot be reproduced from the published tables. The gap is small relative to the total and does not change the prevalence ranges, but the headline participant count is not verifiable as printed.
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > total of 143,288 participants, who were all teachers.
  - **Anchor (Table A1, Cook et al. row, Sample/Population Size, `appendix`):**
    > 180/105/58.5%
  - **Anchor (Table A1, Capel row, Sample/Population Size, `appendix`):**
    > 640/405/63.3%
  - **Anchor (Table A1, Belcastro et al. row, Sample/Population Size, `appendix`):**
    > 428/359 (84%)
  - **Anchor (Table A1, Aydogan row, Sample/Population Size, `appendix`):**
    > 255/306 (83%)
  - **Anchor (Table A2, Aydogan row, Sample Size/Population Size, `appendix`):**
    > SS = 235
  - **Anchor (Tables A1 and A2, Steinhardt et al. row, Sample Size/Population Size, `appendix`):**
    > /267 (26%)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently re-extracted every Sample/Population Size cell in Tables A1/A2 and deduplicated to the 70 unique articles (59 in A1 plus 11 A2-only, merging the cross-table Hammen and Othman duplicates and distinguishing the two Liu 2021 and two Pressley 2021 papers). Using each printed first number once (Ramberg final SS=2732; Bianchi 2021 countries 4395+611+514=5520) gives 144,028, exactly 740 above the claimed 143,288. Applying only corrections implied by the tables themselves (reversed respondent/invited fractions Cook 105/180, Capel 405/640, Belcastro 359/428, Al-Gelban 189/195, confirmed by the A2 Al-Gelban entry 189/195; and duplicate conflicts Aydogan 235 from 83+78+74 and Table A2 SS=235, Jurado 498/602=82.7%, Gosnell 124/400) gives 143,626, still 338 above the claim. I checked the full text, footnotes (none recorded), Discussion/Limitations and both appendices: no passage explains a different total, and Steinhardt et al. prints only '/267 (26%)' with no respondent number in either table, so 143,288 cannot be reproduced from the published tables. The 50 to 51,782 range does match. Gap is about 0.2-0.5% of the total, so the minor tier is right.
  - **Anchor (Section 3.1 Study Characteristics, `text`):**
    > total of 143,288 participants, who were all teachers.
  - **Anchor (Table A1, Cook et al. row, Sample/Population Size, `appendix`):**
    > 180/105/58.5%
  - **Anchor (Table A1, Capel row, Sample/Population Size, `appendix`):**
    > 640/405/63.3%
  - **Anchor (Table A1, Belcastro et al. row, Sample/Population Size, `appendix`):**
    > 428/359 (84%)
  - **Anchor (Table A1, Aydogan row, Sample/Population Size, `appendix`):**
    > 255/306 (83%)
  - **Anchor (Table A2, Aydogan row, Sample Size/Population Size, `appendix`):**
    > SS = 235
  - **Anchor (Tables A1 and A2, Steinhardt et al. row, Sample Size/Population Size, `appendix`):**
    > /267 (26%)
  - **Verification Command (`analysis`):** `python3 -c 'samples=[432,555,627,2732,320,1817,562,565,267,211,107,316,356,262,1741,123,285,83,590,177,449,365,51782,174,496,5520,5575,75,210,95,195,150,108,329,436,180,368,951,256,460,415,50,86,907,499,470,267,359,1386,184,568,3003,1012,215,609,255,428,640,2394,255,3003,444,168,113,565,375,43845,76,1006,129]; naive=sum(samples); claimed=143288; print(len(samples),naive,naive-claimed); corrected=naive-75-235-69-6-20+2+1; print(corrected,corrected-claimed)'` (exit `0` — Prints: 70 144028 740 / 143626 338 — naive printed sum exceeds claimed 143288 by 740; table-implied corrected sum exceeds it by 338.)

### [MEDIUM] Job satisfaction is blank for burnout in Table 1 although the text says it explained most burnout variance in two countries (`tkt_e1408f39446d`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Table 1 shows no job-satisfaction link with burnout, yet Section 4.2 reports job satisfaction explaining 58% of burnout variance in Cyprus and 57.5% in Germany, and study summaries list job satisfaction as a burnout correlate. A reader relying on Table 1 would miss a burnout finding that the text itself emphasises. Because the text states the finding correctly elsewhere, this is a localised table error rather than a challenge to the whole review.

**Evidence Anchors:**
- **Location:** Table 1, School and professional correlates, Job Satisfaction/Absenteeism row (`table`)
> Job Satisfaction/Absenteeism |  |  | ✓ | [39,43,82] | ✓ | [51,65] | ✓ | [42,50,51,80,81]
- **Location:** Section 4.2, paragraph on country differences in burnout (`text`)
> 58% of the variance in burnout in Cyprus could be explained by job satisfaction and anxiety, whereas 57.5% of the variance in burnout in Germany was explained by
- **Location:** Table A1, Aydogan 2009 row (`appendix`)
> Burnout: country working, job
- **Location:** Table A1, Skaalvik et al. 2020 row (`appendix`)
> Burnout: motivation to quit,

**Math / Logic Trace:**

Table 1's Job Satisfaction/Absenteeism row has empty Burnout cells, then ticks for Stress [39,43,82], Anxiety [51,65] and Depression [42,50,51,80,81]. Section 4.2 nevertheless reports job satisfaction explaining 58% of burnout variance in Cyprus (with anxiety) and 57.5% in Germany (alone) in Aydogan 2009, and the Table A1 row for Aydogan lists job satisfaction among burnout correlates. The Table A1 row for Skaalvik et al. likewise lists job satisfaction under burnout correlates. A reader using Table 1 alone would conclude job satisfaction was not a burnout correlate in the included studies, contradicting the review's own burnout discussion. This is a localised blank-cell error: the surrounding text states the finding correctly, so it does not by itself overturn the broader correlates claim, hence the minor tier.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Table 1 shows no job-satisfaction link with burnout, yet Section 4.2 reports job satisfaction explaining 58% of burnout variance in Cyprus and 57.5% in Germany, and study summaries list job satisfaction as a burnout correlate. A reader relying on Table 1 would miss a burnout finding that the text itself emphasises. Because the text states the finding correctly elsewhere, this is a localised table error rather than a challenge to the whole review.
  - **Anchor (Table 1, School and professional correlates, Job Satisfaction/Absenteeism row, `table`):**
    > Job Satisfaction/Absenteeism |  |  | ✓ | [39,43,82] | ✓ | [51,65] | ✓ | [42,50,51,80,81]
  - **Anchor (Section 4.2, paragraph on country differences in burnout, `text`):**
    > 58% of the variance in burnout in Cyprus could be explained by job satisfaction and anxiety, whereas 57.5% of the variance in burnout in Germany was explained by
  - **Anchor (Table A1, Aydogan 2009 row, `appendix`):**
    > Burnout: country working, job
  - **Anchor (Table A1, Skaalvik et al. 2020 row, `appendix`):**
    > Burnout: motivation to quit,
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Verified in Table 1: the Job Satisfaction/Absenteeism row has empty Burnout cells, then ticks for Stress [39,43,82], Anxiety [51,65] and Depression [42,50,51,80,81]. Section 4.2 nevertheless reports that 58% of burnout variance in Cyprus could be explained by job satisfaction and anxiety and 57.5% in Germany by job satisfaction alone (Aydogan 2009 [84], whose Table A1 row lists job satisfaction among burnout correlates), and the Skaalvik et al. Table A1 row likewise lists job satisfaction under burnout correlates. A reader using Table 1 alone would conclude job satisfaction was not a burnout correlate, contradicting the review's own text and appendix. As the ticket itself notes and its minor tier reflects, the surrounding text states the finding correctly, so this is a localised blank-cell error rather than a challenge to the whole review - but the Table 1 cell is wrong and no footnote explains it. Consensus flaw confirmed.
  - **Anchor (Table 1, School and professional correlates, Job Satisfaction/Absenteeism row, `table`):**
    > Job Satisfaction/Absenteeism |  |  | ✓ | [39,43,82] | ✓ | [51,65] | ✓ | [42,50,51,80,81]
  - **Anchor (Section 4.2, paragraph on country differences in burnout, `text`):**
    > 58% of the variance in burnout in Cyprus could be explained by job satisfaction and anxiety, whereas 57.5% of the variance in burnout in Germany was explained by
  - **Anchor (Table A1, Aydogan 2009 row, `appendix`):**
    > Burnout: country working, job
  - **Anchor (Table A1, Skaalvik et al. 2020 row, `appendix`):**
    > Burnout: motivation to quit,


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## In-Progress Tickets (8)

### [CRITICAL] Depression high-quality extremes fall outside the cited five, and the 77% ceiling is a subgroup sum (`tkt_cc672d3609bf`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.7 names five high-quality depression studies [44,47,57,63,64], but then takes its lowest and highest values from studies [45] and [65], neither of which is in the five. Study [65] reports major depression in 65.8% of its anxiety-disorder group and 11.2% of its no-anxiety group, so any whole-sample rate must lie between those values; the reported 77% is simply their sum and exceeds the higher subgroup rate.

**Evidence Anchors:**
- **Location:** Section 3.7, five named high-quality depression studies (`text`)
> five studies [44,47,57,63,64] reported the
- **Location:** Section 3.7, depression low and high values with their references (`text`)
> lowest prevalence in this category was 4% [45] and the highest category was 77% [65].
- **Location:** Table A2, Jones-Rincon et al. [65] row (`text`)
> 65.8% major depression in the
- **Location:** Table A2, Jones-Rincon et al. [65] row (`text`)
> anxiety group and 11.2% major
- **Location:** Table A2, Proctor et al. [45] row (`text`)
> 10 (4%) clinical depression.

**Math / Logic Trace:**

Set check: the five named studies are {44,47,57,63,64}, but the extremes are attributed to {45,65} — both outside the set, so the range does not describe the five studies just named. For study [65], Table A2 reports major depression in 65.8% of the anxiety-disorder group and 11.2% of the no-anxiety group. Any whole-sample rate is a weighted average of disjoint subgroup rates and must lie between 11.2% and 65.8%; the reported 77% equals the unweighted sum 65.8+11.2 and exceeds the higher subgroup rate, so it cannot be that study's overall depression prevalence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.7 names five high-quality depression studies [44,47,57,63,64], but then takes its lowest and highest values from studies [45] and [65], neither of which is in the five. Study [65] reports major depression in 65.8% of its anxiety-disorder group and 11.2% of its no-anxiety group, so any whole-sample rate must lie between those values; the reported 77% is simply their sum and exceeds the higher subgroup rate.
  - **Anchor (Section 3.7, five named high-quality depression studies, `text`):**
    > five studies [44,47,57,63,64] reported the
  - **Anchor (Section 3.7, depression low and high values with their references, `text`):**
    > lowest prevalence in this category was 4% [45] and the highest category was 77% [65].
  - **Anchor (Table A2, Jones-Rincon et al. [65] row, `text`):**
    > 65.8% major depression in the
  - **Anchor (Table A2, Jones-Rincon et al. [65] row, `text`):**
    > anxiety group and 11.2% major
  - **Anchor (Table A2, Proctor et al. [45] row, `text`):**
    > 10 (4%) clinical depression.

### [HIGH] Wrong median for high-quality stress prevalence (`tkt_ee387745dae4`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.7 lists three high-quality stress studies, with values of 8.3%, 76% and 87.1%, so the middle value is 76%. The reported median of 67.0% instead matches Proctor et al., a different study that is not among the three, leaving the high-quality stress median nine percentage points too low.

**Evidence Anchors:**
- **Location:** Section 3.7, high-quality stress studies [43,44,57] (`text`)
> with a prevalence ranging from 8.3% to 87.1% [43,44,57]
- **Location:** Section 3.3, stress prevalences for studies [43] and [44] (`text`)
> 76% [43] and 87.1% [44] of teachers described their stress levels at their school as moderate
- **Location:** Table A1, Gosnell et al. [57] row (`text`)
> Refugee teachers 8.3% in the severe or extremely
- **Location:** Section 3.7, reported medians (`text`)
> studies were, respectively, 67.0%, 60.9%, 39.6%, and 14.%

**Math / Logic Trace:**

The three cited studies contribute 8.3% [57], 76% [43] and 87.1% [44]. Sorted: 8.3, 76.0, 87.1; the middle value (median of three) is 76.0%, not the reported 67.0%. The 67% figure given elsewhere in Section 3.3 belongs to Proctor et al. [45], which is not one of the three cited studies.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.7 lists three high-quality stress studies, with values of 8.3%, 76% and 87.1%, so the middle value is 76%. The reported median of 67.0% instead matches Proctor et al., a different study that is not among the three, leaving the high-quality stress median nine percentage points too low.
  - **Anchor (Section 3.7, high-quality stress studies [43,44,57], `text`):**
    > with a prevalence ranging from 8.3% to 87.1% [43,44,57]
  - **Anchor (Section 3.3, stress prevalences for studies [43] and [44], `text`):**
    > 76% [43] and 87.1% [44] of teachers described their stress levels at their school as moderate
  - **Anchor (Table A1, Gosnell et al. [57] row, `text`):**
    > Refugee teachers 8.3% in the severe or extremely
  - **Anchor (Section 3.7, reported medians, `text`):**
    > studies were, respectively, 67.0%, 60.9%, 39.6%, and 14.%

### [HIGH] High-quality burnout ceiling and median do not come from the cited studies (`tkt_bdd8813841bb`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.7 gives a burnout range of 25.12% to 74% with a 60.9% median for studies [25,46,47]. Their Table A1 rows report quite different values (Mendez: 27.6% moderate and 33.3% high; Martinez: profile shares of 48.37%, 25.12% and 26.51%; Okwaraji: 40%, 39.4% and 36.8% across burnout dimensions), and none reports 74% or 60.9%. Those two numbers instead equal Mendez's moderate-plus-high sum and Pohl et al.'s moderate-plus-severe sum (70.9% + 3.1%), and Pohl et al. is not one of the three cited studies.

**Evidence Anchors:**
- **Location:** Section 3.7, high-quality burnout range and cited studies (`text`)
> from 25.12% to 74% [25,46,47]
- **Location:** Section 3.7, reported medians (`text`)
> studies were, respectively, 67.0%, 60.9%, 39.6%, and 14.%
- **Location:** Table A1, Mendez et al. [25] row (`text`)
> 33.3% high burnout
- **Location:** Table A1, Martinez et al. [46] row (`text`)
> 48.37% low levels of EE, 25.12% high levels of
- **Location:** Table A1, Okwaraji et al. [47] row (`text`)
> 40% emotional exhaustion EE
- **Location:** Table A1, Pohl et al. [48] row (`text`)
> 26.0% mild, 70.9% moderate,
- **Location:** Table A1, Pohl et al. [48] row (`text`)
> and 3.1% severe burnout.

**Math / Logic Trace:**

Table A1 gives Mendez [25] as 33.3% high / 39.1% low / 27.6% moderate, Martinez [46] profile shares 48.37% / 25.12% / 26.51%, and Okwaraji [47] dimension rates 40% / 39.4% / 36.8% — none is 74% or 60.9% as a single reported value. The reported median 60.9% equals Mendez moderate+high (27.6+33.3), and the reported ceiling 74% equals Pohl [48] moderate+severe (70.9+3.1); study [48] is not in the cited trio [25,46,47], so the ceiling cannot be traced to the studies named for it.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.7 gives a burnout range of 25.12% to 74% with a 60.9% median for studies [25,46,47]. Their Table A1 rows report quite different values (Mendez: 27.6% moderate and 33.3% high; Martinez: profile shares of 48.37%, 25.12% and 26.51%; Okwaraji: 40%, 39.4% and 36.8% across burnout dimensions), and none reports 74% or 60.9%. Those two numbers instead equal Mendez's moderate-plus-high sum and Pohl et al.'s moderate-plus-severe sum (70.9% + 3.1%), and Pohl et al. is not one of the three cited studies.
  - **Anchor (Section 3.7, high-quality burnout range and cited studies, `text`):**
    > from 25.12% to 74% [25,46,47]
  - **Anchor (Section 3.7, reported medians, `text`):**
    > studies were, respectively, 67.0%, 60.9%, 39.6%, and 14.%
  - **Anchor (Table A1, Mendez et al. [25] row, `text`):**
    > 33.3% high burnout
  - **Anchor (Table A1, Martinez et al. [46] row, `text`):**
    > 48.37% low levels of EE, 25.12% high levels of
  - **Anchor (Table A1, Okwaraji et al. [47] row, `text`):**
    > 40% emotional exhaustion EE
  - **Anchor (Table A1, Pohl et al. [48] row, `text`):**
    > 26.0% mild, 70.9% moderate,
  - **Anchor (Table A1, Pohl et al. [48] row, `text`):**
    > and 3.1% severe burnout.

### [HIGH] Overall burnout and depression medians lie above both of their own period medians (`tkt_008874852f10`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Section 3.4 reports an overall burnout median of 28.8%, above both the 2020-2022 median (27.6%) and the pre-2020 median (25.09%), and Section 3.6 reports an overall depression median of 30.7%, above both period medians (23.5% and 24.1%). When two periods split the same studies, the combined median must fall between the period medians, so these overall medians cannot describe the same sets of values as the period medians. The stress and anxiety medians do satisfy this check.

**Evidence Anchors:**
- **Location:** Section 3.4, overall burnout median (`text`)
> to a high of 70.9% [48], with a median of 28.8% (Table A1). The lowest, highest and
- **Location:** Section 3.4, burnout 2020-2022 median (`text`)
> respectively, 3.1% [48], 70.9% [48] and 27.6%. Similarly, the lowest, highest and median
- **Location:** Section 3.4, burnout prevalence to 2019 (`text`)
> 2.81%, 63.43% [7] and 25.09%.
- **Location:** Section 3.6, overall depression median (`text`)
> with a median of 30.7%. The lowest, highest, and median depression prevalences from
- **Location:** Section 3.6, depression 2020-2022 median (`text`)
> and 23.5%. Similarly, the lowest, highest and median depression prevalences up until 2019
- **Location:** Section 3.6, depression prevalence to 2019 (`text`)
> were, respectively, 0.7% [28], 85% [60] and 24.1%.

**Math / Logic Trace:**

Burnout: overall median 28.8% exceeds both period medians (2020-2022: 27.6%; to 2019: 25.09%). Depression: overall median 30.7% exceeds both period medians (23.5% and 24.1%). When two periods partition the same set of study values, at least half of all values lie at or below their own period median, hence at or below the larger period median, so the combined median must fall between the two period medians. Both overall medians violate that bound (the script also confirms the bound in 20,000 randomised splits), while the stress and anxiety medians in Sections 3.3 and 3.5 satisfy it. At minimum, the overall and period medians cannot all summarise the same partitioned values as presented.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Section 3.4 reports an overall burnout median of 28.8%, above both the 2020-2022 median (27.6%) and the pre-2020 median (25.09%), and Section 3.6 reports an overall depression median of 30.7%, above both period medians (23.5% and 24.1%). When two periods split the same studies, the combined median must fall between the period medians, so these overall medians cannot describe the same sets of values as the period medians. The stress and anxiety medians do satisfy this check.
  - **Anchor (Section 3.4, overall burnout median, `text`):**
    > to a high of 70.9% [48], with a median of 28.8% (Table A1). The lowest, highest and
  - **Anchor (Section 3.4, burnout 2020-2022 median, `text`):**
    > respectively, 3.1% [48], 70.9% [48] and 27.6%. Similarly, the lowest, highest and median
  - **Anchor (Section 3.4, burnout prevalence to 2019, `text`):**
    > 2.81%, 63.43% [7] and 25.09%.
  - **Anchor (Section 3.6, overall depression median, `text`):**
    > with a median of 30.7%. The lowest, highest, and median depression prevalences from
  - **Anchor (Section 3.6, depression 2020-2022 median, `text`):**
    > and 23.5%. Similarly, the lowest, highest and median depression prevalences up until 2019
  - **Anchor (Section 3.6, depression prevalence to 2019, `text`):**
    > were, respectively, 0.7% [28], 85% [60] and 24.1%.

### [HIGH] Stress ranges mix severe-only subsets and a below-average share with overall stress rates (`tkt_d474d8dfff41`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 3.3, the 6.0% stress minimum is a severe-to-highly-severe subset, the pre-2020 minimum of 7.0% is the severe subset of a study whose overall stress rate is 32.3% (25.3% + 7.0%), and the 2020-2022 maximum of 66.0% is a share of teachers below average on stress, depression and anxiety. Comparing those values with a 100% any-level occupational-stress maximum mixes severity subsets and a below-average share with overall prevalence.

**Evidence Anchors:**
- **Location:** Section 3.3, overall stress range (`text`)
> 6.0% to 100% [28,40], with a median of about 32.5%. In addition, the lowest, highest and
- **Location:** Section 3.3, stress prevalences 2020-2022 (`text`)
> respectively, 6.0% [40], 66.0% [41] and 10.7%. Similarly, the lowest, highest and median
- **Location:** Section 3.3, description of the 6.0% value from study [40] (`text`)
> during the COVID-19 pandemic reported a 6.0% prevalence of severe to highly severe
- **Location:** Section 3.3, overall stress prevalence in study [42], whose severe subset is 7.0% (`text`)
> a 32.3% prevalence of
- **Location:** Table A1, Genoud et al. [41] row (the 66% value) (`text`)
> teachers below average for the three dimensions
- **Location:** Section 3.3, stress prevalences up until 2019 (`text`)
> 7.0% [42], 100% [28] and 33.9%.

**Math / Logic Trace:**

Three of the four Section 3.3 extremes are not overall stress prevalences. The 6.0% minimum [40] is described in the same section as severe-to-highly-severe stress only. The pre-2020 minimum 7.0% [42] is the severe subset of Othman et al.'s 32.3% overall rate (25.3% mild-to-moderate + 7.0% severe = 32.3%). The 2020-2022 maximum 66.0% [41] is Genoud et al.'s share below average on stress/depression/anxiety in Table A1 — the opposite end of the scale — while the 100% maximum [28] is any-level occupational stress. The range therefore compares incompatible quantities.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.3, the 6.0% stress minimum is a severe-to-highly-severe subset, the pre-2020 minimum of 7.0% is the severe subset of a study whose overall stress rate is 32.3% (25.3% + 7.0%), and the 2020-2022 maximum of 66.0% is a share of teachers below average on stress, depression and anxiety. Comparing those values with a 100% any-level occupational-stress maximum mixes severity subsets and a below-average share with overall prevalence.
  - **Anchor (Section 3.3, overall stress range, `text`):**
    > 6.0% to 100% [28,40], with a median of about 32.5%. In addition, the lowest, highest and
  - **Anchor (Section 3.3, stress prevalences 2020-2022, `text`):**
    > respectively, 6.0% [40], 66.0% [41] and 10.7%. Similarly, the lowest, highest and median
  - **Anchor (Section 3.3, description of the 6.0% value from study [40], `text`):**
    > during the COVID-19 pandemic reported a 6.0% prevalence of severe to highly severe
  - **Anchor (Section 3.3, overall stress prevalence in study [42], whose severe subset is 7.0%, `text`):**
    > a 32.3% prevalence of
  - **Anchor (Table A1, Genoud et al. [41] row (the 66% value), `text`):**
    > teachers below average for the three dimensions
  - **Anchor (Section 3.3, stress prevalences up until 2019, `text`):**
    > 7.0% [42], 100% [28] and 33.9%.

### [HIGH] Burnout ranges use a low-burnout share as the pre-2020 maximum and one study's severity shares as the post-2020 range (`tkt_a6728251a40f`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 3.4, the pre-2020 burnout maximum of 63.43% is Shukla et al.'s low-depersonalisation share (20% high + 16.56% average + 63.43% low), and the overall minimum of 2.81% is a narrow category requiring average burnout on all three dimensions at once. The 2020-2022 range is likewise built from one study's severity shares: 3.1% severe and 70.9% moderate in Pohl et al. (26.0% mild + 70.9% moderate + 3.1% severe = 100%).

**Evidence Anchors:**
- **Location:** Section 3.4, overall burnout range (`text`)
> teachers [47], with the burnout prevalence at all levels ranging from a low of 2.81% [7]
- **Location:** Section 3.4, burnout prevalences to 2019 (`text`)
> 2.81%, 63.43% [7] and 25.09%.
- **Location:** Table A1, Shukla et al. [7] row, depersonalisation partition (`text`)
> DP: 20% high burnout, 16.56% average, and
- **Location:** Table A1, Shukla et al. [7] row, depersonalisation partition (`text`)
> 63.43% low.
- **Location:** Table A1, Shukla et al. [7] row, joint three-dimension category (`text`)
> 2.81% average burnout on all 3 sub-scales and
- **Location:** Section 3.4, burnout prevalences 2020-2022 (`text`)
> respectively, 3.1% [48], 70.9% [48] and 27.6%. Similarly, the lowest, highest and median
- **Location:** Table A1, Pohl et al. [48] row (`text`)
> 26.0% mild, 70.9% moderate,
- **Location:** Table A1, Pohl et al. [48] row (`text`)
> and 3.1% severe burnout.

**Math / Logic Trace:**

In Table A1, Shukla et al.'s [7] depersonalisation partition is 20% high + 16.56% average + 63.43% low (=100%): the 63.43% that Section 3.4 calls the highest pre-2020 burnout prevalence is the low-burnout share. The 2.81% called the overall low is the narrow joint category 'average on all 3 sub-scales', not a study-level burnout prevalence. For 2020-2022, the stated minimum (3.1% [48]) and maximum (70.9% [48]) are respectively the severe and moderate shares of Pohl et al.'s single severity partition (26.0% mild + 70.9% moderate + 3.1% severe = 100%), so the 'range across studies' is created inside one study.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.4, the pre-2020 burnout maximum of 63.43% is Shukla et al.'s low-depersonalisation share (20% high + 16.56% average + 63.43% low), and the overall minimum of 2.81% is a narrow category requiring average burnout on all three dimensions at once. The 2020-2022 range is likewise built from one study's severity shares: 3.1% severe and 70.9% moderate in Pohl et al. (26.0% mild + 70.9% moderate + 3.1% severe = 100%).
  - **Anchor (Section 3.4, overall burnout range, `text`):**
    > teachers [47], with the burnout prevalence at all levels ranging from a low of 2.81% [7]
  - **Anchor (Section 3.4, burnout prevalences to 2019, `text`):**
    > 2.81%, 63.43% [7] and 25.09%.
  - **Anchor (Table A1, Shukla et al. [7] row, depersonalisation partition, `text`):**
    > DP: 20% high burnout, 16.56% average, and
  - **Anchor (Table A1, Shukla et al. [7] row, depersonalisation partition, `text`):**
    > 63.43% low.
  - **Anchor (Table A1, Shukla et al. [7] row, joint three-dimension category, `text`):**
    > 2.81% average burnout on all 3 sub-scales and
  - **Anchor (Section 3.4, burnout prevalences 2020-2022, `text`):**
    > respectively, 3.1% [48], 70.9% [48] and 27.6%. Similarly, the lowest, highest and median
  - **Anchor (Table A1, Pohl et al. [48] row, `text`):**
    > 26.0% mild, 70.9% moderate,
  - **Anchor (Table A1, Pohl et al. [48] row, `text`):**
    > and 3.1% severe burnout.

### [HIGH] Anxiety minimum is a share reporting increased anxiety, not a prevalence, and other extremes are subsets or a below-average share (`tkt_3546b8505510`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 3.5, the 4.9% anxiety minimum is the share of teachers reporting increased anxiety from baseline, not a prevalence, and it falls below both period minima. The other extremes are also subsets: 7.0% is a severe-only category within a 67.5% overall anxiety rate, 10.5% is non-refugee teachers at severe level, and the 66.0% maximum is a below-average share from Genoud et al.

**Evidence Anchors:**
- **Location:** Section 3.5, overall anxiety range (`text`)
> The anxiety symptoms prevalence ranged from 4.9% to 68.0% [42,56], with a median prevalence of 26.0%.
- **Location:** Section 3.5, description of the 4.9% value (`text`)
> only 4.9% of teachers reported an increase in anxiety levels from the baseline
- **Location:** Section 3.5, anxiety prevalences to 2019 (`text`)
> were, respectively, 7.0% [28], 68.0% [42]
- **Location:** Table A2, Desouky et al. [28] row, anxiety severity categories (`text`)
> anxiety was (17.6%, 23.2%, 7.0%
- **Location:** Table A1, Genoud et al. [41] row (the 66% value used as the 2020-2022 anxiety maximum) (`text`)
> teachers below average for the three dimensions
- **Location:** Table A2, Gosnell et al. [57] row, non-refugee severe anxiety value (`text`)
> ranges. 10.5% nonrefugees

**Math / Logic Trace:**

The 4.9% overall minimum is, in Section 3.5's own words, the share of teachers reporting an increase in anxiety from baseline — a change measure, not the prevalence of anxiety — and it sits below both stated period minima (10.5% and 7.0%), which a partitioned overall minimum cannot do. The pre-2020 minimum 7.0% [28] is Desouky et al.'s severe-only category (17.6+23.2+7.0+19.7 = 67.5%, their overall anxiety rate). The 2020-2022 maximum 66.0% [41] is Genoud et al.'s below-average share, and the 2020-2022 minimum 10.5% [57] is the non-refugee subgroup's severe-level rate (refugees: 41.2% at the same level).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.5, the 4.9% anxiety minimum is the share of teachers reporting increased anxiety from baseline, not a prevalence, and it falls below both period minima. The other extremes are also subsets: 7.0% is a severe-only category within a 67.5% overall anxiety rate, 10.5% is non-refugee teachers at severe level, and the 66.0% maximum is a below-average share from Genoud et al.
  - **Anchor (Section 3.5, overall anxiety range, `text`):**
    > The anxiety symptoms prevalence ranged from 4.9% to 68.0% [42,56], with a median prevalence of 26.0%.
  - **Anchor (Section 3.5, description of the 4.9% value, `text`):**
    > only 4.9% of teachers reported an increase in anxiety levels from the baseline
  - **Anchor (Section 3.5, anxiety prevalences to 2019, `text`):**
    > were, respectively, 7.0% [28], 68.0% [42]
  - **Anchor (Table A2, Desouky et al. [28] row, anxiety severity categories, `text`):**
    > anxiety was (17.6%, 23.2%, 7.0%
  - **Anchor (Table A1, Genoud et al. [41] row (the 66% value used as the 2020-2022 anxiety maximum), `text`):**
    > teachers below average for the three dimensions
  - **Anchor (Table A2, Gosnell et al. [57] row, non-refugee severe anxiety value, `text`):**
    > ranges. 10.5% nonrefugees

### [HIGH] Depression range endpoints are severe-only categories and subgroup rates, not overall prevalence (`tkt_f27dfb1f90b9`)

- **Verdict:** `PROPOSED`
- **Violation Type:** `citation_misrepresentation`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** In Section 3.6, the 0.6% depression minimum is Pohl et al.'s severe-only category (about 63% of that sample had some depression), and the pre-2020 minimum of 0.7% is likewise severe-only within a 23.2% overall rate. At the top end, 85% is a share within teachers identified as burned out and 85.7% is a severe rating within the 'languishing' subgroup, so neither maximum is a whole-sample depression prevalence.

**Evidence Anchors:**
- **Location:** Section 3.6, overall depression range (`text`)
> The prevalence of depression among teachers ranged from 0.6% to 85.7% [48,59],
- **Location:** Section 3.6, Pohl et al. [48] severity partition (`text`)
> mild depression, 3.5% had moderate, and 0.6% had severe depression. [48]. Another study
- **Location:** Section 3.6, depression prevalences to 2019 (`text`)
> were, respectively, 0.7% [28], 85% [60] and 24.1%.
- **Location:** Table A2, Desouky et al. [28] row, depression severity categories (`text`)
> teachers was (19.7%, 2.8% and
- **Location:** Section 3.9, 85% figure within teachers identified as burned out (`text`)
> mainly for major depression (85%) [60].
- **Location:** Section 3.6, Capone and Petrillo [59] languishing subgroup (`text`)
> A severe rating of depression was also reported by 85.7% of

**Math / Logic Trace:**

Both overall extremes are category or subgroup rates, not whole-sample prevalences. The 0.6% minimum [48] is Pohl et al.'s severe-only category (none 37.1% + mild 58.9% + moderate 3.5% + severe 0.6% = 100%; about 63% had some depression). The pre-2020 minimum 0.7% [28] is Desouky et al.'s severe-only category (19.7+2.8+0.7 = 23.2%, their overall rate). The pre-2020 maximum 85% [60] is the mainly-major-depression share among teachers identified as burned out, and the overall/post-2020 maximum 85.7% [59] is the severe rating within the 'languishing' subgroup, whose sample also contains a 'flourishing' group — so neither maximum is a whole-sample prevalence.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** In Section 3.6, the 0.6% depression minimum is Pohl et al.'s severe-only category (about 63% of that sample had some depression), and the pre-2020 minimum of 0.7% is likewise severe-only within a 23.2% overall rate. At the top end, 85% is a share within teachers identified as burned out and 85.7% is a severe rating within the 'languishing' subgroup, so neither maximum is a whole-sample depression prevalence.
  - **Anchor (Section 3.6, overall depression range, `text`):**
    > The prevalence of depression among teachers ranged from 0.6% to 85.7% [48,59],
  - **Anchor (Section 3.6, Pohl et al. [48] severity partition, `text`):**
    > mild depression, 3.5% had moderate, and 0.6% had severe depression. [48]. Another study
  - **Anchor (Section 3.6, depression prevalences to 2019, `text`):**
    > were, respectively, 0.7% [28], 85% [60] and 24.1%.
  - **Anchor (Table A2, Desouky et al. [28] row, depression severity categories, `text`):**
    > teachers was (19.7%, 2.8% and
  - **Anchor (Section 3.9, 85% figure within teachers identified as burned out, `text`):**
    > mainly for major depression (85%) [60].
  - **Anchor (Section 3.6, Capone and Petrillo [59] languishing subgroup, `text`):**
    > A severe rating of depression was also reported by 85.7% of


## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
