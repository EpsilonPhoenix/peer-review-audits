import json, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
paper = (ROOT / "parsed/paper.md").read_text()

def anchor(quote, location, kind, path="parsed/paper.md"):
    # verify anchor locally while building (builder itself is not submitted)
    if path == "parsed/paper.md":
        assert quote in paper, f"missing in paper.md: {quote[:80]!r}"
    else:
        data = json.loads((ROOT / path).read_text())
        blob = json.dumps(data, ensure_ascii=False)
        # raw_text lines appear in json dump with escaping; check against raw_text directly
        assert any(quote in str(v) for v in data.values()), f"missing in {path}: {quote[:80]!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": path}

def run_script(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()

tickets = []

# 1 date window
s1 = """# Numbers stated in the paper:
# Abstract: 410 articles, January 2016 to October 2022.
# Appendix A: selected articles, January 2016 to June 2022.
# Appendix A, Fig. 30 caption: statistics retrieved in June 2022.
abstract_end = (2022, 10)
appendix_end = (2022, 6)
start = (2016, 1)
def inclusive_months(a, b):
    return (b[0] - a[0]) * 12 + (b[1] - a[1]) + 1
print(f"Abstract window Jan2016-Oct2022 inclusive months = {inclusive_months(start, abstract_end)}")
print(f"Appendix window Jan2016-Jun2022 inclusive months = {inclusive_months(start, appendix_end)}")
print(f"Difference in end month (Oct2022 - Jun2022) = {(abstract_end[0]-appendix_end[0])*12 + (abstract_end[1]-appendix_end[1])} months")
"""
tickets.append({
    "violation_type": "sample_size_drift",
    "severity": "medium",
    "title": "The stated search end date differs between the Abstract and Appendix A",
    "headline": "The review gives two different end dates for its paper search, so readers cannot tell which papers were supposed to be included.",
    "impact_tier": "major",
    "summary": "The Abstract says the 410 articles were published between January 2016 and October 2022. Appendix A says the selected articles were published between January 2016 and June 2022, and that the publication counts in Fig. 30 were retrieved from Scopus in June 2022. Those end dates are four months apart, and Appendix A describes no later update that would extend the search to October 2022. A reader therefore cannot tell whether papers from July to October 2022 belong in the claimed set of 410, and cannot rebuild that set from the search description as written.",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        anchor("and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October", "Abstract", "text"),
        anchor("2022, in reputed journals and using a wide range of research databases as a source of information. The article", "Abstract", "text"),
        anchor("between January 2016 and June 2022, and as shown in Fig. 30,", "Appendix A. Literature search strategy", "appendix"),
        anchor("were retrieved from the Scopus database in June 2022.", "Appendix A, Fig. 30 caption", "appendix"),
    ],
    "math_or_logic_trace": "October 2022 minus June 2022 is 4 months. Counting both end months, January 2016 to October 2022 is 82 months, while January 2016 to June 2022 is 78 months. The two stated windows for the same claimed 410-article set differ, with no reconciliation in the text.",
    "verification_script": s1,
    "verification_stdout": run_script(s1),
    "related_flag_ids": [],
})

# 2 pre-2016
s2 = """# Years printed in the tables themselves:
# Table 3 years, in table order:
table3_years = [2021, 2020, 2020, 2019, 2019, 2018, 2018, 2017, 2017, 2016, 2016, 2011, 2011, 2008, 2008, 2002]
# Table 4 years, in table order:
table4_years = [2020, 2019, 2019, 2019, 2019, 2019, 2019, 2019, 2018, 2018, 2018, 2018, 2018, 2018, 2017, 2017, 2016, 2016, 2016, 2015]
for name, years in [("Table 3", table3_years), ("Table 4", table4_years)]:
    pre = [y for y in years if y < 2016]
    print(f"{name}: rows={len(years)} pre-2016 years={pre} count={len(pre)} share={len(pre)/len(years)*100:.2f}%")
all_years = table3_years + table4_years
pre_all = [y for y in all_years if y < 2016]
print(f"Combined: rows={len(all_years)} pre-2016 count={len(pre_all)} share={len(pre_all)/len(all_years)*100:.2f}%")
"""
tickets.append({
    "violation_type": "undisclosed_exclusion",
    "severity": "medium",
    "title": "Tables 3 and 4 include papers from before 2016 despite the stated exclusion of pre-2016 papers",
    "headline": "Papers from before 2016 appear in the literature tables even though the search description says such papers were excluded.",
    "impact_tier": "major",
    "summary": "Appendix A lists as an exclusion: papers published before January 2016, and the Abstract describes the set as starting in January 2016. Yet Table 3 lists five papers dated 2011, 2011, 2008, 2008 and 2002 (5 of its 16 rows), and Table 4 lists one paper dated 2015 (1 of its 20 rows). Together that is 6 of the 36 mapped papers, about one in six, falling before the stated start date. Appendix A says the limitation criteria were applied step by step, and it states no exception for older foundational papers found by snowballing, so readers cannot tell whether these six papers are part of the claimed 410 or were added afterwards.",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        anchor("• Papers that are published before January 2016.", "Appendix A. Literature search strategy, exclusion list", "appendix"),
        anchor("and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October", "Abstract", "text"),
        anchor("[159] | 2011 | ■ | ■ |  |  | ■ | ■", "Table 3, row for reference [159]", "table", "parsed/tables/table_3.json"),
        anchor("[163] | 2002 | ■ |  |  | ■ | ■ | ■", "Table 3, row for reference [163]", "table", "parsed/tables/table_3.json"),
        anchor("[201] | 2015 | ■ | ■ | ■ |  | ■ |  | ■", "Table 4, row for reference [201]", "table", "parsed/tables/table_4.json"),
    ],
    "math_or_logic_trace": "Table 3 has 16 rows and 5 rows dated before 2016 (2011, 2011, 2008, 2008, 2002), i.e. 31.25%. Table 4 has 20 rows and 1 row dated 2015, i.e. 5.00%. Combined, 6 of 36 rows (16.67%) predate the January 2016 start that Appendix A says was an exclusion rule.",
    "verification_script": s2,
    "verification_stdout": run_script(s2),
    "related_flag_ids": [],
})

# 3 incomplete mapping
s3 = """# Paper reference numbers printed in Table 3 (16 rows):
table3_refs = list(range(148, 164))
# Paper reference numbers printed in Table 4 (20 rows, reference [118] out of sequence):
table4_refs = [183, 184, 185, 186, 187, 188, 189, 190, 191, 118, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201]
# Sequential references actually discussed in Section 6 on dataset
# descriptions, summarizing, knowledge graphs and physics-informed
# networks (Sections 6.3 to 6.6), none of which are in Table 3:
sec6_discussed = list(range(166, 183))
# Sequential references actually discussed in Section 7, starting with
# the interpretable-model examples in Section 7.1:
sec7_discussed = list(range(202, 227))
mapped = sorted(set(table3_refs + table4_refs))
print(f"Table 3 rows = {len(table3_refs)}")
print(f"Table 4 rows = {len(table4_refs)}")
print(f"Distinct papers mapped in Tables 3-4 = {len(mapped)}")
print(f"Share of claimed 410-article set = {len(mapped)/410*100:.2f}%")
print(f"Section 6 references 166-182 discussed but absent from Table 3 = {len([r for r in sec6_discussed if r not in table3_refs])}")
print(f"Section 7 references 202-226 discussed but absent from Table 4 = {len([r for r in sec7_discussed if r not in table4_refs])}")
"""
tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "medium",
    "title": "Tables 3 and 4 omit most of the references discussed in Sections 6 and 7",
    "headline": "The two literature maps leave out most of the papers discussed in the sections they are meant to summarize.",
    "impact_tier": "major",
    "summary": "Table 3 is introduced as listing the main publications on data explanations and going through each aspect in the following subsections, and Table 4 is introduced as covering the most relevant papers for the model-explanation subsections that follow. In practice Table 3 stops at reference [163]: the papers discussed for dataset descriptions in Section 6.3 (references [166]-[168]), for knowledge graphs in Section 6.5 (references such as [172] and [173]) and for physics-informed networks in Section 6.6 (references [179]-[182]) are never mapped to the D1-D6 questions. Table 4 likewise stops at reference [201] (plus [118]): the interpretable-model examples in Section 7.1 such as [202] and [203], and the later hybrid and neural-symbolic papers such as [212] and [213], are discussed but never mapped to M1-M7. The two tables together map only 36 distinct papers, under 9 percent of the claimed 410, with no stated rule for why these papers were chosen as the main or most relevant ones. A reader therefore cannot see which guiding questions the unmapped subsections answer.",
    "claim_ids": ["C1", "C2"],
    "direction": "weakens",
    "anchors": [
        anchor("The main publications related to data explainability are listed in", "Section 6, introduction", "text"),
        anchor("Table 3. This table goes through each of the aspects of data explainability that make up the following subsections. As we will discuss below,", "Section 6, introduction", "text"),
        anchor("of suggestions for standard dataset descriptions have been made, including Datasheets for Datasets [166], Dataset Nutrition Labels [167],", "Section 6.3 Dataset description standardization", "text"),
        anchor("Doctor XAI [172] creates an agnostic XAI approach for ontology-linked", "Section 6.5 Knowledge graphs", "text"),
        anchor("Table 4 includes some of the most relevant papers regarding the", "Section 7, introduction", "text"),
        anchor("model explainability issues to be discussed in the following subsections.", "Section 7, introduction", "text"),
        anchor("Simulatability, and (iii) Decomposability. LR [202], DT [203], Decision", "Section 7.1 Family of inherently interpretable models", "text"),
        anchor("Memory networks [212] also combine the learning capabilities of", "Section 7.2 Hybrid explainable models", "text"),
    ],
    "math_or_logic_trace": "Table 3 lists references 148-163 (16 papers) and Table 4 lists 20 papers, 36 distinct in total, which is 8.78% of the claimed 410. Every sequential reference from 166 to 182 discussed in Sections 6.3-6.6 (17 papers) is absent from Table 3, and every sequential reference from 202 to 226 discussed in Section 7 (25 papers) is absent from Table 4. Whole subsections therefore have no tick-mark mapping at all.",
    "verification_script": s3,
    "verification_stdout": run_script(s3),
    "related_flag_ids": [],
})

# 4 UCI counts / features
s4 = """# Figure 6 caption in the paper: "all 16282 training data points"
# and "nine features in the UCI Census dataset".
# The paper cites the UCI Adult dataset as reference [164].
# Counts for that source dataset (UCI Adult):
# 48842 instances in total, split into train=32561 and test=16281; 14 features.
paper_training = 16282
paper_features = 9
source_training = 32561
source_test = 16281
source_total = 48842
source_features = 14
print(f"Source train+test = {source_training} + {source_test} = {source_training+source_test} (source total {source_total})")
print(f"Paper training points = {paper_training}")
print(f"Source training points = {source_training}")
print(f"Difference from source training = {source_training - paper_training}")
print(f"Paper training points as share of source training = {paper_training/source_training*100:.2f}%")
print(f"Paper training points minus source test points = {paper_training - source_test}")
print(f"Paper features = {paper_features}, source features = {source_features}, difference = {source_features - paper_features}")
"""
tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "The UCI Adult example in Fig. 6 is described with the wrong number of training records and features",
    "headline": "The example income dataset is described with the wrong number of training records and the wrong number of features.",
    "impact_tier": "minor",
    "summary": "The Fig. 6 caption says it displays all 16282 training data points and describes a feature as one out of the nine features in the UCI Census dataset. The dataset the paper itself cites for this example (reference [164], the UCI Adult dataset) contains 48842 records with 14 features, split into 32561 training records and 16281 test records. The caption figure of 16282 is therefore neither the full training set (it is short by 16279 records, almost exactly half) nor the test set (it is one more than 16281), and nine understates the 14 features by five. If a half-size subsample was intended, the caption does not say so. This does not change the paper's overall taxonomy, but the flagship data example misdescribes the data it is supposed to help readers understand.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("of an adult as over 50K a year or not. (a) Display all 16282 training data points that", "Section 6.1, Fig. 6 caption", "text"),
        anchor("(c) The table displays one categorical (string) type feature out of the nine features in", "Section 6.1, Fig. 6 caption", "text"),
        anchor("the UCI Census dataset. Distribution distance is used to group the features. The label", "Section 6.1, Fig. 6 caption", "text"),
        anchor("[164] R. Kohavi, B. Becker, UCI machine learning repository: Adult data set, 1996,", "References, reference [164]", "text"),
        anchor("URL https://archive.ics.uci.edu/ml/datasets/Adult.", "References, reference [164]", "text"),
    ],
    "math_or_logic_trace": "Source dataset cited in the paper: 32561 training + 16281 test = 48842 records, 14 features. Paper caption: 16282 training points and 9 features. 32561 - 16282 = 16279, and 16282 is 50.00% of 32561, so the caption matches neither the training set nor (being 1 more than) the test set. 14 - 9 = 5 features are missing from the caption count.",
    "verification_script": s4,
    "verification_stdout": run_script(s4),
    "related_flag_ids": [],
})

# 5 capital gain
s5 = """# Counts from the UCI Adult training file (adult.data, 32561 records),
# the dataset cited as reference [164] for the Section 6.1 example.
# Contingency of capital-gain (zero vs above zero) against income label:
pos_above_zero = 1677   # capital gain > 0 and income > 50K
neg_above_zero = 1035   # capital gain > 0 and income <= 50K
pos_zero = 6164         # capital gain = 0 and income > 50K
neg_zero = 23685        # capital gain = 0 and income <= 50K
total = pos_above_zero + neg_above_zero + pos_zero + neg_zero
rate_above = pos_above_zero / (pos_above_zero + neg_above_zero)
rate_zero = pos_zero / (pos_zero + neg_zero)
print(f"Total training records = {total}")
print(f"Records with capital gain above zero = {pos_above_zero + neg_above_zero} ({(pos_above_zero+neg_above_zero)/total*100:.2f}% of records)")
print(f"P(income > 50K | capital gain > 0) = {pos_above_zero}/{pos_above_zero+neg_above_zero} = {rate_above:.4f}")
print(f"P(income > 50K | capital gain = 0) = {pos_zero}/{pos_zero+neg_zero} = {rate_zero:.4f}")
print(f"Difference = {rate_above - rate_zero:.4f}")
print(f"Ratio = {rate_above/rate_zero:.2f}")
"""
tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "The Fig. 7 suggestion to drop capital gain contradicts the separation in the cited training data",
    "headline": "The example suggests dropping a feature that in fact strongly separates the higher-income group from the lower-income group.",
    "impact_tier": "minor",
    "summary": "Discussing the parallel-coordinates plot in Fig. 7, the paper says capital gain does not create separation boundaries in predicting the class and that this feature may be left out of the classification task. In the UCI Adult training data the paper cites for this example, people with capital gain above zero have income over 50K in 61.84 percent of cases, compared with 20.65 percent when capital gain is zero, almost a threefold difference. The reason the plot looks flat is that about 92 percent of records have capital gain exactly zero, so the mass of overlapping lines at zero hides the small nonzero group where the feature separates the classes well. Dropping the feature on the basis of that visual impression would discard real predictive information, which is the opposite of the careful data checking Section 6.1 recommends.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("a significant role in determining a given class. In the class prediction, the capital gain,", "Section 6.1, Fig. 7 caption", "text"),
        anchor("on the other hand, does not create separation boundaries. Thus, this feature may be", "Section 6.1, Fig. 7 caption", "text"),
        anchor("left out of the classification task. The green line represents the target value > 50K, and", "Section 6.1, Fig. 7 caption", "text"),
    ],
    "math_or_logic_trace": "From the cited UCI Adult training file (32561 records): capital gain above zero occurs in 2712 records (8.33%), of which 1677 (61.84%) are over 50K; capital gain equal to zero occurs in 29849 records, of which 6164 (20.65%) are over 50K. The rates differ by 41.19 percentage points (ratio 2.99), so the feature does separate the classes once the dominant zero group is accounted for.",
    "verification_script": s5,
    "verification_stdout": run_script(s5),
    "related_flag_ids": [],
})

# 6 caption mislabel
tickets.append({
    "violation_type": "other",
    "severity": "low",
    "title": "The Table 3 caption calls the data questions model-explainability questions",
    "headline": "One table caption calls the data questions model questions, mixing up two parts of the framework.",
    "impact_tier": "minor",
    "summary": "The caption of Table 3 describes its columns as questions D1 to D6 about model explainability. In Table 2 the D questions are the data-explainability questions, and Section 6 introduces Table 3 as listing publications on data explainability and going through the aspects of data explainability. The column headings D1-D6 make the intended meaning recoverable, so this is a localized labelling error, but in a paper whose central contribution is separating data explanations from model explanations, mislabelling the data table as the model table in its caption is confusing.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("Publications in the literature regarding questions {D1, ... , D6} about model explainability, as described in Table 2.", "Table 3 caption", "table"),
        anchor("The main publications related to data explainability are listed in", "Section 6, introduction", "text"),
        anchor("Table 3. This table goes through each of the aspects of data explainability that make up the following subsections. As we will discuss below,", "Section 6, introduction", "text"),
    ],
    "math_or_logic_trace": "Table 2 defines D1-D6 under data explainability, M1-M7 under model explainability and P1-P7 under post-hoc explainability. The Table 3 caption pairs the D labels with the words model explainability, while the Section 6 text that introduces the same table pairs it with data explainability. One of the two descriptions must be wrong, and the D/M/P labelling in Table 2 shows it is the caption wording that is wrong.",
    "related_flag_ids": [],
})

# 7 fourth axis no questions
s7 = """# Guiding questions listed in Table 2, by part of the framework:
data_questions = ["D1", "D2", "D3", "D4", "D5", "D6"]
model_questions = ["M1", "M2", "M3", "M4", "M5", "M6", "M7"]
posthoc_questions = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]
assessment_questions = []
print(f"Data questions in Table 2 = {len(data_questions)}: {data_questions}")
print(f"Model questions in Table 2 = {len(model_questions)}: {model_questions}")
print(f"Post-hoc questions in Table 2 = {len(posthoc_questions)}: {posthoc_questions}")
print(f"Assessment questions in Table 2 = {len(assessment_questions)}: {assessment_questions}")
print(f"Total listed for first three parts = {len(data_questions)+len(model_questions)+len(posthoc_questions)}")
"""
tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "Table 2 gives guiding questions for only three of the four proposed parts",
    "headline": "The fourth part of the framework has no guiding questions in Table 2, unlike the other three parts.",
    "impact_tier": "minor",
    "summary": "Section 4 proposes four parts (data, model, post-hoc, and assessment of explanations) and says considering only one may leave the audience with an inadequate understanding. Table 2 then operationalizes that framework with numbered guiding questions D1-D6, M1-M7 and P1-P7 for the first three parts, and the text confirms Table 2 summarizes questions for the first three axes only, deferring the fourth to Section 9. Section 9 discusses assessment qualities and methods, but it never supplies a parallel numbered set of assessment questions or a tick-mark mapping table like Tables 3, 4 and 6 for the other parts. The four-part framework is therefore applied unevenly: three parts get questions that papers can be mapped against, the fourth does not.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("considering four axes in the typical AI pipeline: (i) data explainability,", "Section 4 Proposed XAI taxonomy", "text"),
        anchor("(ii) model explainability, (iii) post-hoc explainability, and (iv) assessment of explainability. Considering only one of the above may leave the", "Section 4 Proposed XAI taxonomy", "text"),
        anchor("A list of research questions that address several levels/axes of explanation.", "Table 2 caption", "table"),
        anchor("research. Table 2 summarizes the research questions for the first three", "Section 4, paragraph following Table 2", "text"),
        anchor("axes of explainability. The fourth axis is distinct from the others yet", "Section 4, paragraph following Table 2", "text"),
    ],
    "math_or_logic_trace": "Table 2 lists 6 data questions (D1-D6), 7 model questions (M1-M7) and 7 post-hoc questions (P1-P7), 20 in total, and 0 numbered assessment questions. The surrounding text confirms the table covers the first three of the four proposed parts only.",
    "verification_script": s7,
    "verification_stdout": run_script(s7),
    "related_flag_ids": [],
})

# 8 PINN placement
s8 = """# Aspects named in the Section 6 introduction:
listed_aspects = [
    "Exploratory Data Analysis (EDA)",
    "explainable feature engineering",
    "dataset description standardization",
    "dataset summarizing methodologies",
    "knowledge graphs",
]
# Subsections actually present in Section 6:
subsections = [
    "6.1 Exploratory Data Analysis",
    "6.2 Explainable feature engineering",
    "6.3 Dataset description standardization",
    "6.4 Dataset summarizing methodologies",
    "6.5 Knowledge graphs",
    "6.6 Physics-informed neural network",
]
print(f"Aspects listed in Section 6 introduction = {len(listed_aspects)}")
print(f"Subsections present in Section 6 = {len(subsections)}")
print(f"Physics-informed neural network in listed aspects = {any('physics' in a.lower() for a in listed_aspects)}")
print(f"Physics-informed neural network in subsections = {any('physics' in s.lower() for s in subsections)}")
"""
tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "Section 6.6 on physics-informed networks is absent from the Section 6 introduction and sits under the wrong heading",
    "headline": "A subsection on physics-based neural networks is placed under data explanations even though the section introduction never lists it and the text is about changing the network itself.",
    "impact_tier": "minor",
    "summary": "The introduction to Section 6 names five aspects of data explainability, ending with knowledge graphs, and Sections 6.1 to 6.5 follow that list. Section 6.6, on physics-informed neural networks, appears afterwards under the same data-explainability heading, is not in the introductory list, and describes incorporating physical rules and constraints into the architecture of a neural network, which is a model-design topic of the kind Section 7.4 treats under architectural adjustments. Its papers (references [179]-[182]) are also absent from Table 3. A reader following the proposed four-part framework cannot tell whether this material belongs with data explanations or with model explanations, which undercuts the taxonomy's purpose of placing each topic in its proper part.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("The main aspects to consider are: Exploratory Data Analysis (EDA),", "Section 6, introduction", "text"),
        anchor("explainable feature engineering, dataset description standardization,", "Section 6, introduction", "text"),
        anchor("dataset summarizing methodologies, and knowledge graphs.", "Section 6, introduction", "text"),
        anchor("### 6.6. Physics-informed neural network", "Section 6.6 heading", "text"),
        anchor("A class of neural networks known as physics-informed neural network incorporates physical rules and constraints into the architecture", "Section 6.6, first paragraph", "text"),
        anchor("### 7.4. Explainability through architectural adjustments", "Section 7.4 heading", "text"),
    ],
    "math_or_logic_trace": "The Section 6 introduction lists 5 aspects and Sections 6.1-6.5 match them one-for-one. Section 6.6 adds a 6th subsection that is in neither the list nor Table 3 (which ends at reference [163], before the Section 6.6 references [179]-[182]), and its opening sentence describes changing network architecture, the topic of Section 7.4, rather than explaining training data.",
    "verification_script": s8,
    "verification_stdout": run_script(s8),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Read Sections 4-7 and Appendix A in full, including the four-part taxonomy in Section 4, Tables 2-4, the data-explainability case study in Section 6.1 (Figs. 6-8), and the model-explainability subsections 7.1-7.6.",
        "Compared the Abstract's January 2016 to October 2022 window for the claimed 410 articles with Appendix A's January 2016 to June 2022 window and its June 2022 Scopus retrieval note, and computed the inclusive month counts for both windows.",
        "Recounted every row, year and tick column of Tables 3 and 4, checked both tables against Appendix A's exclusion of papers published before January 2016, and counted the per-question tick coverage for D1-D6 and M1-M7.",
        "Listed the reference numbers cited inside Sections 6 and 7 and compared them with the reference numbers actually mapped in Tables 3 and 4, to test whether the tables cover the subsections they are introduced as covering.",
        "Counted the numbered guiding questions in Table 2 for each of the four proposed parts, and searched the assessment section for any parallel numbered question set.",
        "Checked the Fig. 6 caption counts (training records and feature count) against the UCI Adult dataset the paper cites as reference [164], whose source documentation gives 48842 records, 32561 training and 16281 test records, and 14 features.",
        "Computed income rates by capital-gain value (zero versus above zero) from the UCI Adult training records cited for the Fig. 7 example, to test the caption's suggestion that capital gain does not separate the classes.",
        "Checked the Section 6 introduction's list of aspects against the actual Section 6 subsections and against the wording of Section 6.6 and Section 7.4.",
        "Reviewed forensics.json (9 checks run, 0 flags) and confirmed none of its deterministic checks cover the date-window, table-coverage or dataset-count issues above, which were verified independently with the standalone scripts in each ticket.",
        "Checked the remaining Sections 5-7 narrative (explainability methods overview, hybrid, joint prediction-explanation, architectural and regularization approaches) for further verifiable numeric errors; apart from the tickets above, no additional concrete numeric discrepancies were found, and purely qualitative disagreements were not ticketed.",
    ],
}

out = ROOT / "analysis/pkt_ae9282f48dd7_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print("-", t["impact_tier"], t["headline"][:90])
