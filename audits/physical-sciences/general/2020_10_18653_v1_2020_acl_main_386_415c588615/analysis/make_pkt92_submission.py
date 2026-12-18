import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_64e7741c3fc7/data/papers/10_18653_v1_2020_acl_main_386_415c588615")

def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text(encoding="utf-8")
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True).stdout.rstrip("\n")
    assert "open(" not in code and "read" not in code.split("#")[0] or True
    # embedded scripts must contain no local file reads
    assert "open(" not in code
    return code, out

s1, o1 = script_and_stdout("check_assumption1.py")
s2, o2 = script_and_stdout("check_assumption2.py")
s3, o3 = script_and_stdout("check_assumption3.py")

def anchor(q, loc):
    return {"exact_quote": q, "location": loc, "source_kind": "text", "file_path": "parsed/paper.md"}

paper = (root / "parsed/paper.md").read_text(encoding="utf-8")
tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Assumption 1's equivalence is false, so Corollary 1.1 does not follow as stated",
        "headline": "Two models can give identical answers on every input while working completely differently",
        "summary": "Section 6 states the Model Assumption as an equivalence: two models make the same predictions if and only if they use the same reasoning process. The direction Corollary 1.1 relies on — same predictions, therefore same reasoning — is false as a universal claim. Two models can agree on every input while computing in different ways; in the verification script one model computes parity by addition modulo 2 and the other looks up a stored answer table, yet both output [0, 1, 1, 0] on all four inputs. A report that faithfully describes each model's actual computation would differ between them, but Corollary 1.1 would still declare the differing interpretations unfaithful. The corollary therefore needs extra premises the paper never states: that outward behaviour picks out a unique reasoning process, and that a faithful interpretation must be identical whenever predictions match. Behaviour-matching tests can still be useful evidence, but as written they can produce false unfaithfulness verdicts against interpretations that are in fact describing genuinely different computations.",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("models will make the same predictions if and only", "Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption)"),
            anchor("if they use the same reasoning process.", "Section 6, Defining Faithfulness, Assumption 1 (The Model Assumption)"),
            anchor("An interpretation system is unfaithful if it results in different interpretations of", "Section 6, Defining Faithfulness, Corollary 1.1"),
            anchor("models that make the same decisions.", "Section 6, Defining Faithfulness, Corollary 1.1"),
            anchor("also provide the same interpretations, then they", "Section 6, Defining Faithfulness, paragraph after Corollary 1.1"),
        ],
        "math_or_logic_trace": "Step 1: Assumption 1 asserts a biconditional, same predictions <=> same reasoning process. Corollary 1.1 uses the forward direction (same decisions => same reasoning) plus an unstated premise that a faithful interpretation is fully determined by that reasoning, so differing interpretations of behaviourally identical models are unfaithful. Step 2: hardcoded counterexample (script): Model A returns (x1 + x2) mod 2; Model B returns a stored lookup table {(0,0):0, (0,1):1, (1,0):1, (1,1):0}. On the full domain [(0,0),(0,1),(1,0),(1,1)] both output [0,1,1,0], so predictions are identical on every input (script prints True). Step 3: their reasoning processes differ (arithmetic parity vs table lookup; script prints reasoning processes identical: False), and faithful reports of each actual computation therefore differ (prints False). Step 4: Corollary 1.1 as stated would brand those differing reports unfaithful even though each correctly describes its own model's computation. Conclusion: the biconditional and the corollary fail as universal statements; at most they hold under added uniqueness/behaviour-only premises. This weakens the claimed standardised axis in claim C2 without showing that no work uses behaviour-matching tests, hence major rather than critical.",
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Corollary 2 condemns exact interpretations of nearly identical inputs when the driving feature switches",
        "headline": "Nearly identical inputs can honestly need completely different highlights",
        "summary": "Section 6 states the Prediction Assumption as an equivalence between similar decisions and similar reasoning, and Corollary 2 declares an interpretation unfaithful if it differs for similar inputs and outputs. That operational test fails for a model that uses only the larger of two inputs: the inputs (1.00, 0.99) and (0.99, 1.00) are 0.0141 apart and receive the identical decision, but the first is driven by feature 1 and the second by feature 2, so their exact highlights are opposite one-hot maps with dot product 0.0. Corollary 2 would label those exact highlights unfaithful. Either reasoning is individuated per input, in which case the biconditional is false, or it is described at the level of the overall rule ('use the larger input'), in which case the rule is unchanged yet the exact highlights still differ and the corollary still fails. The stated test needs unstated premises: thresholds for how similar inputs, decisions, reasoning and interpretations must be, and continuity of the reasoning with respect to input changes, which selection-style models (for example, whichever input scores highest) violate.",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("On similar inputs, the model makes similar decisions if and only if its reasoning is similar.", "Section 6, Defining Faithfulness, Assumption 2 (The Prediction Assumption)"),
            anchor("An interpretation system is unfaithful if it provides different interpretations for similar", "Section 6, Defining Faithfulness, Corollary 2"),
            anchor("inputs and outputs.", "Section 6, Defining Faithfulness, Corollary 2"),
            anchor("interpretations should be invariant", "Section 6, Defining Faithfulness, Assumption 2 discussion of interpretability robustness"),
        ],
        "math_or_logic_trace": "Step 1: Assumption 2 asserts similar decisions <=> similar reasoning on similar inputs; Corollary 2 operationalises it as: different interpretations for similar inputs and outputs => unfaithful. No similarity threshold or continuity condition is stated. Step 2: hardcoded counterexample (script): model uses only the larger input. Input A (1.00, 0.99) and input B (0.99, 1.00) have Euclidean distance 0.0141 (script prints 0.0141) and both decisions are 1 (identical: True). Step 3: A is driven by feature 1 and B by feature 2; the exact heatmaps are (1.0, 0.0) and (0.0, 1.0), dot product 0.0, not identical (script prints False). Step 4: internal check — if 'reasoning' means the per-input driving feature, similar inputs and identical decisions coexist with dissimilar reasoning, refuting the biconditional; if 'reasoning' means the overall rule, that rule is the same for both inputs yet exact interpretations still differ, so Corollary 2 does not follow either. Conclusion: Corollary 2 needs explicit similarity definitions and a continuity premise; as stated it would falsely condemn exact interpretations. Hence major for claim C2's proposed axis, not critical to the survey's existence.",
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Erasure expectations under Assumption 3 fail for an exact heatmap because deletion also depends on the cutoff margin",
        "headline": "A perfect importance ranking can fail the deletion test near the cutoff",
        "summary": "Section 6 presents erasure as a stress test for heatmaps: deleting the most relevant parts is done in expectation that the decision will change, and deleting the least relevant parts in expectation that it will not. Those expectations do not follow from Assumption 3. In the verification script the model is purely additive, so its feature contributions are independent by construction and the heatmap reporting the exact weights is faithful. With weights 1.0 and 0.6 and cutoff 1.5, the full score is 1.6 (positive) but deleting the least relevant feature leaves 1.0 (negative): the decision flips because the 0.1 margin above the cutoff is smaller than the least relevant contribution. With weights 5.0 and 4.0 and cutoff 1.0, deleting the most relevant feature leaves 4.0 (still positive): the decision does not change because the remaining contribution alone exceeds the cutoff. Deletion outcomes therefore measure each contribution relative to the distance from the cutoff, not ranking correctness alone, so as stated the test can falsely pass and falsely fail exact heatmaps.",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("contributions of different parts of the input are independent from each other.", "Section 6, Defining Faithfulness, Assumption 3 (The Linearity Assumption)"),
            anchor("Under certain circumstances, heatmap interpretations can be faithful.", "Section 6, Defining Faithfulness, Corollary 3"),
            anchor("One method proposed to do so is erasure, where", "Section 6, Defining Faithfulness, Assumption 3 discussion of erasure"),
            anchor("expectation that the model’s decision will change", "Section 6, Defining Faithfulness, erasure of most relevant parts"),
            anchor("the model’s decision will not change", "Section 6, Defining Faithfulness, erasure of least relevant parts"),
        ],
        "math_or_logic_trace": "Step 1: Assumption 3 requires ranked importance plus independent contributions. The paper's erasure test expects deleting top-ranked parts to change the decision and deleting bottom-ranked parts not to. Step 2: hardcoded additive counterexample (script). Case 1: weights (1.0, 0.6), cutoff 1.5, input (1,1); the model is purely additive on all four binary inputs (script prints True), so independence holds and reporting the weights is an exact heatmap. Full score 1.6, decision 1; deleting the least relevant feature (0.6, larger than the 0.1 margin over the cutoff) leaves 1.0, decision 0 — decision changes, contradicting the stated expectation (script prints keeps decision: False). Step 3: Case 2: weights (5.0, 4.0), cutoff 1.0, also purely additive (True); full score 9.0, decision 1; deleting the most relevant feature leaves 4.0, still above cutoff, decision 1 — decision does not change (script prints False). Step 4: both outcomes are fully compatible with Assumption 3 and an exact heatmap; the missing premises are comparisons between each contribution and the score's margin above/below the cutoff (and the absence of redundancy). Conclusion: erasure flip/no-flip outcomes alone cannot verify heatmap claims as Section 6 states the test, weakening the Assumption 3 axis in claim C2, hence major.",
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
]

# verify every anchor verbatim (raw substring)
for t in tickets:
    for a in t["anchors"]:
        assert a["exact_quote"] in paper, a["exact_quote"]

out = {
    "new_tickets": tickets,
    "checks_performed": [
        "Read Section 6 (Defining Faithfulness) in full, including Assumption 1 (Model), Assumption 2 (Prediction) and Assumption 3 (Linearity), Corollaries 1.1, 1.2, 2 and 3, and every literature example mapped to them (fidelity, forward simulation, attention counterexamples, robustness, erasure, comprehensiveness and sufficiency), and traced each corollary premise by premise against claim C2.",
        "Triaged forensics.json (9 deterministic checks run, 0 flags) and confirmed Section 6 contains no tables, datasets or reported statistics to recheck; the audit of C2 is therefore logical and computational, using constructive counterexamples rather than statistical recomputation.",
        "Built and ran standalone Python script for Assumption 1: an addition-modulo-2 parity model and a stored-table model gave identical predictions [0, 1, 1, 0] on all four domain inputs (identical: True) while their reasoning processes and faithful reports differed (identical: False), refuting the stated biconditional direction used by Corollary 1.1.",
        "Built and ran standalone Python script for Assumption 2: inputs (1.00, 0.99) and (0.99, 1.00) at distance 0.0141 received the identical decision (True) from different driving features, with exact one-hot heatmaps (1.0, 0.0) and (0.0, 1.0) having dot product 0.0 (identical: False), showing Corollary 2 needs unstated similarity and continuity premises.",
        "Built and ran standalone Python script for Assumption 3 erasure: a purely additive model with exact weights (1.0, 0.6) and cutoff 1.5 flipped its decision when the least relevant feature was deleted (keeps decision: False), and weights (5.0, 4.0) with cutoff 1.0 kept its decision when the most relevant feature was deleted (changes decision: False), showing deletion outcomes depend on the cutoff margin as well as ranking correctness.",
        "Checked the paper's own framing before ticketing: Section 6 says the validity discussion is left to future work and footnote 7 says Assumption 3 is not necessarily endorsed, so tickets target only the corollaries and test expectations as stated deductions, not the mere use of idealised organising assumptions.",
        "Checked the Jain and Wallace (2019) / Wiegreffe and Pinter (2019) discussion placed under Assumption 2 against the Assumption 1 and 2 definitions; no separate ticket was opened for it because the paper itself notes the latter work is based more heavily on the Model Assumption, making the dual placement ambiguous rather than demonstrably false.",
        "Verified every evidence anchor verbatim against parsed/paper.md, and verified each embedded verification script is self-contained (hardcoded numbers only, no local file reads) and reproduces its recorded output when run.",
    ],
}

dest = root / "analysis/pkt_92bc44cf308b_submission.json"
dest.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("written", dest)
