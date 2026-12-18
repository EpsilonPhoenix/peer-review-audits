import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
script = (root / "analysis" / "check_pigeonhole.py").read_text(encoding="utf-8").rstrip("\n")
stdout = """model scores: [3.0, -0.5, 10.0, -4.0]
interpretation scores: [3.0, -0.5, 10.0, -4.0]
max deviation: 0.0
distinct reasonings: 4
interpretation codes available: 8
premise |I| < |R| needed for a forced collision: False
forced deviation in this lossless case: False"""

def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

ticket = {
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Section 7 pigeonhole argument does not prove that strictly faithful interpretation is impossible",
    "summary": "Section 7 argues that every interpretation by definition loses information, so by the pigeonhole principle some input must deviate from the model's true reasoning. That conclusion only follows if there are fewer distinct interpretations available than distinct reasonings they need to represent, which the paper never establishes. An interpretation that states a simple model's reasoning exactly, such as the exact weights of a linear model, loses nothing and deviates nowhere, so the unrestricted claim in the Conclusion that a strictly faithful interpretation will likely never be found is not derived. At most the argument applies to compressed explanations of complex models once that extra premise is stated and justified.",
    "headline": "The proof that perfect faithfulness is impossible overlooks simple models that can be stated exactly",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("functions as an approximation of the model or decision’s true reasoning process, so it by definition", "Section 7, Is Faithful Interpretation Impossible?"),
        anchor("loses information. By the pigeonhole principle,", "Section 7, Is Faithful Interpretation Impossible?"),
        anchor("there will be inputs with deviation between inter-pretation and reasoning.", "Section 7, Is Faithful Interpretation Impossible?"),
        anchor("Second, faithfulness is often evaluated in a binary “faithful or not faithful” manner, and we believe strictly faithful interpretation is a “unicorn”", "Conclusion"),
        anchor("which will likely never be found. We should instead", "Conclusion"),
        anchor("Under certain circumstances, heatmap interpretations can be faithful.", "Section 6, Corollary 3"),
    ],
    "math_or_logic_trace": "Step 1: Section 7 asserts an interpretation 'by definition loses information' and invokes the pigeonhole principle to conclude some input must deviate. Step 2: A pigeonhole collision is forced only under a missing premise: fewer interpretation codes than distinct reasonings to be distinguished (|I| < |R|), with the interpretation acting as a many-to-one map from reasonings to codes. The paper specifies neither set nor its sizes, and never requires interpretations to be compressed relative to the model. Step 3 (counterexample): for a linear model the exact weights (2.0, -1.0, 0.5) are themselves the reasoning contributions; a heatmap reporting those exact weights reproduces every model score on the tested inputs with maximum deviation 0.0, and in the cardinality check 8 available codes for 4 distinct reasonings make |I| < |R| false, so no collision is forced (see verification script). Loss of irrelevant input information likewise need not misrepresent reasoning. Step 4: the paper itself concedes in Section 6, Corollary 3 that under certain circumstances heatmap interpretations can be faithful, which matches the conditional picture and contradicts a universal derivation. Conclusion: the argument proves at most that compressed explanations of complex models may fail; it does not derive the unrestricted 'unicorn ... likely never be found' claim. This weakens the stated rationale for claim C4 without by itself refuting the separate practical proposal for graded criteria (C5), hence major rather than critical.",
    "verification_script": script,
    "verification_stdout": stdout,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket],
    "checks_performed": [
        "Read Section 7 (Is Faithful Interpretation Impossible?), Section 8 (Towards Better Faithfulness Criteria) and the Conclusion in full and traced the pigeonhole derivation premise by premise.",
        "Triaged the deterministic forensics report (0 flags) and confirmed Sections 7-8 contain no tables, datasets or numerical results to recheck statistically; the audit is therefore logical.",
        "Built and ran a standalone Python counterexample using exact linear-model weights: all interpretation scores matched the model scores (max deviation 0.0), and the required pigeonhole premise |I| < |R| was False for 8 codes representing 4 distinct reasonings.",
        "Checked the paper's own Section 6, Corollary 3 statement that heatmap interpretations can be faithful under certain circumstances against the universal impossibility derivation in Section 7.",
        "Verified that Section 8 explicitly poses the exact formalization of graded criteria as a future challenge, so the mere absence of a finished graded metric was not flagged as a flaw.",
        "Verified every evidence anchor verbatim against the paper text (Section 7, Section 6 Corollary 3, and Conclusion).",
    ],
}

out = root / "analysis" / "pkt_846a76b1feae_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(out)
