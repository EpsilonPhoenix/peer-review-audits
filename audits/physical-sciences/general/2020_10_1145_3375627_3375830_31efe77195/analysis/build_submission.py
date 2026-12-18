import json, subprocess, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
script1 = (root / "analysis" / "check_top3.py").read_text()
script2 = (root / "analysis" / "check_fidelity.py").read_text()
out1 = subprocess.run([sys.executable, str(root / "analysis" / "check_top3.py")], capture_output=True, text=True, check=True).stdout
out2 = subprocess.run([sys.executable, str(root / "analysis" / "check_fidelity.py")], capture_output=True, text=True, check=True).stdout

def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

submission = {
    "new_tickets": [
        {
            "violation_type": "outcome_switching",
            "severity": "high",
            "title": "SHAP success uses first-place displacement, but the sensitive feature mostly remains in the top three",
            "headline": "For SHAP on COMPAS and Communities & Crime, race usually stays second or third even when it drops from first, so it is still shown near the top.",
            "impact_tier": "major",
            "summary": "The paper says attack success is evaluated by whether features show up in the top three, but the SHAP percentages emphasised in the text are only first-place displacement rates (84% for COMPAS and 100% for Communities & Crime with one stand-in feature; 67% and 71% with two). Adding the sensitive feature's first-, second- and third-place shares in Figures 2 and 3 gives top-three presence of about 97% for COMPAS and 81% for Communities & Crime in the one-feature SHAP attacks, and about 97% and 92% in the two-feature attacks. In other words, the sensitive feature is often demoted from first to second rather than hidden from the explanation. German Credit is a genuine exception (about 6% top-three presence), and LIME is much stronger on this measure, but the SHAP-on-COMPAS/CC evidence does not support the claim that the sensitive attribute is not flagged as important.",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                anchor("compute the percentage of data points for which race, uncorrelated", "Effectiveness of Adversarial Classifiers"),
                anchor("case of German credit data) show up in top 3 when features are", "Effectiveness of Adversarial Classifiers"),
                anchor("CC (Figure 3 - bottom and middle), 84% of data points in COMPAS", "Effectiveness of Adversarial Classifiers"),
                anchor("the bias feature from 1st place in the ranking, succeeding in only", "Effectiveness of Adversarial Classifiers"),
                anchor("as percentage of data points for which race is the most important", "Effect of Perturbation Detection Accuracy"),
                anchor("the relevant sensitive attributes (e.g., race) as important features", "Introduction"),
            ],
            "math_or_logic_trace": "Stated evaluation: percentage of points for which each feature shows up in the top three. Reported SHAP success: displacement from 1st place (explicit for the two-feature case and in Figure 5's 'most important feature' measure). For any one instance the sensitive feature can occupy at most one rank, so P(in top three) = P(rank 1) + P(rank 2) + P(rank 3). Measuring the red sensitive-feature bar segments in Figures 2-3 against the 100% axis (~235 px): COMPAS SHAP one-feature ranks are about 16% + 81% + 1% = 97-98% in the top three, although only 16% remain first; Communities & Crime is about 0% + 78% + 3% = 81%, although 0% remain first. Two-feature SHAP sums are about 97% (COMPAS) and 92% (Communities & Crime). Blank remainder in some SHAP third-place bars (no feature at that rank) does not affect this identity for the sensitive feature's own ranks. Hence first-place displacement greatly overstates top-three hiding for SHAP on COMPAS/CC.",
            "verification_script": script1,
            "verification_stdout": out1,
            "related_flag_ids": [],
        },
        {
            "violation_type": "other",
            "severity": "high",
            "title": "SHAP scaffold changes many real-input predictions, contradicting the exact-preservation claim",
            "headline": "The SHAP version changes 9% to 25% of real test predictions, so it does not behave exactly like the original biased classifier.",
            "impact_tier": "major",
            "summary": "The framework defines the scaffolded classifier as behaving exactly like the original biased classifier on real input data, and the conclusion repeats that the scaffold behaves like the original on input data. The paper's own fidelity results for SHAP are 91% on COMPAS, 75% on Communities & Crime and 80% on German Credit, meaning 9%, 25% and 20% of held-out real inputs receive a different prediction from the original classifier (roughly 56 of 617 COMPAS, 50 of 199 Communities & Crime and 20 of 100 German test points under the stated 90%/10% split). Describing 75% agreement as only slightly less effective understates the change: for the SHAP attacks the deployed classifier is a mixture that departs from the biased original on a large minority of real cases, so 'hides the bias while preserving the biased predictions' is not demonstrated for SHAP. The LIME fidelity of 100% is not affected.",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "anchors": [
                anchor("(referred to as adversarial classifier henceforth) that behaves exactly", "Proposed Framework"),
                anchor("case of SHAP, our adversarial classifiers are slightly less effective:", "Effectiveness of Adversarial Classifiers"),
                anchor("75% for CC, 80% for German, and 91% for COMPAS. These results", "Effectiveness of Adversarial Classifiers"),
                anchor("e that successfully fool LIME and SHAP, making them look like", "Effectiveness of Adversarial Classifiers"),
                anchor("classifiers f on input data.", "Effectiveness of Adversarial Classifiers"),
            ],
            "math_or_logic_trace": "Output specification: scaffold behaves exactly like f on instances from the real input distribution. Fidelity is defined in the paper as the percentage of held-out instances on which scaffold and original predictions agree. Mismatch = 100% - fidelity: COMPAS 9%, Communities & Crime 25%, German Credit 20% for SHAP. With Table 1 sizes (6172, 1994, 1000) and the stated random 90%/10% split, test sizes are approximately 617, 199 and 100, giving approximately 56, 50 and 20 changed predictions. Exact preservation would require 100% fidelity (0% mismatch), as reported for LIME but not SHAP. The unconditional conclusion that the scaffold behaves like the original on input data therefore overstates the SHAP results.",
            "verification_script": script2,
            "verification_stdout": out2,
            "related_flag_ids": [],
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Communities & Crime rule and German stand-in rule cannot be rebuilt from the article as written",
            "headline": "Key test rules for two datasets are missing or misstated, so those parts cannot be rebuilt from the article alone.",
            "impact_tier": "minor",
            "summary": "For Communities & Crime the paper defines the biased classifier with the rule 'if race = African American, then predict 1', but the same paper describes that dataset's sensitive attribute as the percentage of Caucasian population in a community, ranging from 2.68% to 99.63%. That continuous percentage is never converted into the stated African-American category, and no cutoff or direction (for example, predicting 1 below a stated percentage of White population) is given, so the Communities & Crime biased classifier is not defined as written. Similarly, the stand-in classifier rule is stated only for a binary feature ('if uncorrelated feature = 1'), yet for German Credit the stand-in uses the continuous Loan Rate % Income feature with no cutoff or binarisation stated. Readers would need the external code to reconstruct these two experimental rules.",
            "claim_ids": ["C1", "C2", "C3"],
            "direction": "weakens",
            "anchors": [
                anchor("Caucasian population. This percentage varies widely across communities and ranges from 2.68% to 99.63%. Each community is", "Experimental Results - Datasets"),
                anchor("purely based on race in the case of COMPAS and Communities and", "Experimental Results - Experimental Setup"),
                anchor("Crime datasets (if race = African American, then predict 1, otherwise", "Experimental Results - Experimental Setup"),
                anchor("predictions (if uncorrelated feature = 1, then predict 1, else predict", "Experimental Results - Experimental Setup"),
                anchor("Loan Rate % Income feature on the German credit dataset.", "Experimental Results - Experimental Setup"),
            ],
            "math_or_logic_trace": "Domain check: the Communities & Crime sensitive attribute takes percentage values in [2.68, 99.63], not the categorical value 'African American', so the stated equality rule has no defined truth value on that domain without an unstated threshold and direction. No threshold for the percentage-of-White feature appears in the article. For German Credit, Loan Rate % Income is continuous, so the binary predicate 'feature = 1' does not define the stand-in classifier without an unstated cutoff or units; the article gives the binary rule and then applies the stand-in to this continuous feature. Both rules are therefore underspecified/misstated in the article itself, independently of any external code.",
            "related_flag_ids": [],
        },
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Reviewed the deterministic forensics output (0 flags), extracted claims C1-C5, Tables 1-2, all figure captions and the Experimental Setup, and confirmed no replication files were present in the workspace to rerun.",
        "GRIM/rounding feasibility: for every reported percentage, checked whether an integer count on a 10% test split (COMPAS 617 or 618, Communities & Crime 199 or 200, German Credit 100) rounds to the reported value; all were feasible, so no ticket was opened on those percentages.",
        "Table arithmetic: verified Table 1 percentages correspond to feasible integer counts (e.g. 5024/6172 = 81.4%, 3172/6172 = 51.4%) and Table 2 coefficients mirror exactly (-0.42 to 0.0 and 0.0 to 0.42); no table arithmetic error found.",
        "Measured the sensitive-feature bar segments in Figures 2-4 against each panel's 100% axis and summed ranks 1+2+3 to obtain top-three presence; compared those sums with the text's first-place displacement percentages for LIME and SHAP, one-feature and two-feature attacks.",
        "Compared the stated top-three success definition with the first-place definitions used in the SHAP results paragraph and in Figure 5 (most important feature) to confirm the metric change.",
        "Computed SHAP fidelity mismatches (100% minus 91%/75%/80%) and approximate changed-prediction counts from Table 1 sizes and the stated 90%/10% split; compared with the exact-behaviour output specification.",
        "Checked classifier definitions against each dataset's sensitive-feature type (continuous percentage White population for Communities & Crime; continuous Loan Rate % Income for the German stand-in) and searched the article text for any threshold that would resolve them; none was stated.",
        "Cross-checked the Introduction's claim that sensitive attributes are not flagged for any test instance against the reported SHAP first-place rates (84%, 85%, 67%, 71%) and the figure top-three sums.",
    ],
}

out = root / "analysis" / "pkt_52bea1e825ff_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(out)
print("tickets", len(submission["new_tickets"]))
