import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_f532a96c4340/data/papers/10_1016_j_inffus_2023_101805_86c3811e23")
def script(p):
    return (root/"analysis"/p).read_text().strip("\n")
def run(p):
    import subprocess
    return subprocess.check_output(["python3", str(root/"analysis"/p)], text=True).strip("\n")

paper = "parsed/paper.md"
submission = {
  "new_tickets": [
    {
      "violation_type": "sample_size_drift",
      "severity": "medium",
      "title": "Corpus date window differs between Abstract and Appendix A",
      "headline": "The review gives two different closing dates for its literature search, so readers cannot tell which articles were meant to be included.",
      "impact_tier": "major",
      "summary": "The Abstract describes 410 articles published between January 2016 and October 2022. Appendix A instead says the selected articles were published between January 2016 and June 2022, and that the publication-trend statistics were retrieved in June 2022. The closing dates differ by four months (an 82-month versus a 78-month inclusive window from January 2016). As written, the October 2022 corpus described in the Abstract cannot be reproduced from the June 2022 search described in Appendix A, and no step in Appendix A explains an extension to October.",
      "claim_ids": ["C2"],
      "direction": "weakens",
      "anchors": [
        {"exact_quote": "and evaluation was conducted by looking at 410 critical articles, published between January 2016 and October", "location": "Abstract", "source_kind": "text", "file_path": paper},
        {"exact_quote": "2022, in reputed journals and using a wide range of research databases as a source of information. The article", "location": "Abstract", "source_kind": "text", "file_path": paper},
        {"exact_quote": "between January 2016 and June 2022, and as shown in Fig. 30,", "location": "Appendix A. Literature search strategy", "source_kind": "appendix", "file_path": paper},
        {"exact_quote": "were retrieved from the Scopus database in June 2022.", "location": "Appendix A, Fig. 30 caption", "source_kind": "appendix", "file_path": paper}
      ],
      "math_or_logic_trace": "October 2022 minus June 2022 = 4 months. Inclusive window January 2016-October 2022 = 82 months; January 2016-June 2022 = 78 months. The Abstract window and the Appendix A window therefore describe different eligibility periods for the same claimed 410-article corpus, with no reconciliation in the text.",
      "verification_script": script("check_date_window.py"),
      "verification_stdout": run("check_date_window.py"),
      "related_flag_ids": []
    },
    {
      "violation_type": "citation_misrepresentation",
      "severity": "high",
      "title": "Claim that no prior review covered assessment or tools is contradicted by Table 1",
      "headline": "Earlier surveys already covered assessment and tools, despite the paper saying none had.",
      "impact_tier": "major",
      "summary": "The Abstract states that no earlier reviews looked at assessment methods or available tools. Table 1 nevertheless ticks 11 of the 39 prior surveys for assessment methods, 3 prior surveys for XAI tools, and 2 prior surveys for both assessment methods and XAI tools. Section 2.2 also excepts reference 82, a systematic review on evaluating explainable AI, from its statement about a lack of thorough surveys, yet that assessment review is not a Table 1 row. A narrower claim that this review is the only row ticking every Table 1 dimension would be supported; the blanket no-prior-review claim in the Abstract is not.",
      "claim_ids": ["C3"],
      "direction": "weakens",
      "anchors": [
        {"exact_quote": "and post-hoc explainability methods but there have not been any reviews that have looked at the assessment", "location": "Abstract", "source_kind": "text", "file_path": paper},
        {"exact_quote": "methods, available tools, XAI datasets, and other related aspects. Therefore, in this comprehensive study, we", "location": "Abstract", "source_kind": "text", "file_path": paper},
        {"exact_quote": "| Reference | Published year | Number of reviewed papers | Literature coverage range | Analyzed research trend | Existing surveys are reviewed | Concepts of XAI | Terms related to XAI | Concern of XAI | Experimental analysis | XAI tools | Detailed recommendation of future direction | Data explainability | Model explainability | Post-hoc explainability | Assessment methods | Main theme |", "location": "Table 1", "source_kind": "table", "file_path": paper},
        {"exact_quote": "| [72] | 2021 | 113 | 1991–2020 | ■ | ■ |  |  |  | ■ | ■ |  |  | ■ | ■ | ■ | Contrastive and Counterfactual XAI |", "location": "Table 1, row for reference [72]", "source_kind": "table", "file_path": paper},
        {"exact_quote": "| [26] | 2021 | 123 | 2016–2020 |  |  | ■ | ■ |  |  | ■ |  |  | ■ | ■ | ■ | XAI methods classification |", "location": "Table 1, row for reference [26]", "source_kind": "table", "file_path": paper},
        {"exact_quote": "classification of these studies, except [82]. There are numerous review", "location": "Section 2.2 Related surveys", "source_kind": "text", "file_path": paper},
        {"exact_quote": "methods: a systematic review on evaluating explainable AI, ACM Comput. Surv.", "location": "References, reference [82]", "source_kind": "text", "file_path": paper}
      ],
      "math_or_logic_trace": "Counting the Table 1 tick columns over the 39 prior-survey rows (excluding the Ours row): assessment methods ticked for 11 prior surveys, XAI tools ticked for 3 prior surveys, and both ticked for 2 prior surveys ([26] and [72] in the paper's reference numbering). Both counts are greater than zero, contradicting the Abstract claim of zero prior reviews looking at assessment methods and available tools.",
      "verification_script": script("check_table1_novelty.py"),
      "verification_stdout": run("check_table1_novelty.py"),
      "related_flag_ids": []
    },
    {
      "violation_type": "other",
      "severity": "medium",
      "title": "Table 16 labels interpretable-by-design models as black-box only",
      "headline": "Simple transparent models are marked as black-box in the tools table, which could mislead readers choosing a tool.",
      "impact_tier": "major",
      "summary": "Section 10 defines interpretable-by-design methods as including logistic regression, decision trees, and decision rules. In Table 16, the rows for Decision Tree, Decision Rule List, and Linear/Logistic Regression leave the Glass box column blank and tick only Black-box; Explainable Boosting shows the same pattern. That coding contradicts the paper's own Section 10 definition and its introduction of simple models such as decision trees as glass-box models, and it distorts the tool-selection comparison in Table 16.",
      "claim_ids": ["C3"],
      "direction": "weakens",
      "anchors": [
        {"exact_quote": "LR, DT, decision rules, or kNN models, among others. Careful model", "location": "Section 10, interpretable-by-design methods", "source_kind": "text", "file_path": paper},
        {"exact_quote": "|  |  | Tabular | Text | Image | Data | Model | Post-hoc | Global | Local | Glass box | Black-box | Metrics |", "location": "Table 16 column headings", "source_kind": "table", "file_path": paper},
        {"exact_quote": "|  | Decision Tree | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |", "location": "Table 16, Decision Tree row", "source_kind": "table", "file_path": paper},
        {"exact_quote": "|  | Decision Rule List | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |", "location": "Table 16, Decision Rule List row", "source_kind": "table", "file_path": paper},
        {"exact_quote": "| InterpretML | Linear/Logistic Regression | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |", "location": "Table 16, Linear/Logistic Regression row", "source_kind": "table", "file_path": paper},
        {"exact_quote": "|  | Explainable Boosting | ■ |  |  |  | ■ | ■ | ■ | ■ |  | ■ |  |", "location": "Table 16, Explainable Boosting row", "source_kind": "table", "file_path": paper}
      ],
      "math_or_logic_trace": "Section 10 named interpretable-by-design set includes LR, DT, and decision rules. Table 16 ticks for Decision Tree, Decision Rule List, and Linear/Logistic Regression are Glass box = blank and Black-box = ticked in every case: 3 of 3 named methods contradict the definition (Explainable Boosting has the same blank/ticked pattern).",
      "verification_script": script("check_table16_glassbox.py"),
      "verification_stdout": run("check_table16_glassbox.py"),
      "related_flag_ids": []
    }
  ],
  "checks_performed": [
    "Compared the Abstract January 2016-October 2022 window for the 410 articles against Appendix A's January 2016-June 2022 selected-article window and June 2022 Scopus retrieval date; computed the 4-month (82 versus 78 inclusive months) discrepancy with a standalone script.",
    "Recounted every Table 1 tick column for the 39 prior surveys (11 ticked for assessment methods, 3 for XAI tools, 2 for both) and checked those counts against the Abstract no-prior-review claim and the Section 2.2 exception for reference 82, a systematic review on evaluating explainable AI.",
    "Checked Table 14 and Table 15 and Section 9: the five Section 9 families (cognitive psychological measures, understandability and satisfaction, trust and transparency, human-AI interface assessment, computational assessment) match the five Table 15 families, and no arithmetic contradiction in the Table 14 quality list was verifiable enough to ticket.",
    "Checked Table 16 against Section 10: extracted the Glass box and Black-box ticks for Decision Tree, Decision Rule List, Linear/Logistic Regression, and Explainable Boosting and compared them with the Section 10 interpretable-by-design definition (LR, DT, decision rules); counted 3 of 3 named contradictions with a standalone script.",
    "Checked numeric statements in Sections 11-13 that could be verified internally: the seven-item trustworthy-AI requirements list in the Conclusion contains seven items, the Section 12.2 comparison correctly orders 2% below 15%, and the Appendix A 3790-to-410 screening counts are arithmetically consistent as a subset (410 retained, 3380 excluded); no additional ticket was opened for these.",
    "Reviewed forensics.json (9 checks run, 0 flags), claims.json, and the replication directory (no replication files supplied); internal textual and table contradictions above were verified directly from the paper text and tables rather than from external reruns."
  ]
}
out = root/"analysis/pkt_178b88b02479_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n")
print(out)
