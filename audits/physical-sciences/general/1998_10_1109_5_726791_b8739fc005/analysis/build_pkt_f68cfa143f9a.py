import json
import pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_b15a370661a2/data/papers/10_1109_5_726791_b8739fc005")
grim_script = (root / "analysis/check_ix_word_error_46.py").read_text().rstrip("\n")
grim_stdout = """n_words=881
reported word error rate (%): 4.6
integer wrong-word counts rounding to 4.6%: []
count=40 rate=4.5403%
count=41 rate=4.6538%"""
forward_script = (root / "analysis/check_forward_penalty_order.py").read_text().rstrip("\n")
forward_stdout = """one-path (subgraph) forward penalty: 1.000000
two-path (full graph) forward penalty: 0.306853
full graph penalty < subgraph penalty: True"""


def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text"}


ticket_grim = {
    "violation_type": "grim_failure",
    "severity": "low",
    "title": "The reported 4.6% word-error rate cannot be obtained from the stated 881-word test",
    "headline": "A 4.6% error rate does not correspond to any whole number of wrong words out of 881",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": (
        "Section IX.D says the lower-case word tests used 881 words, then reports a word error rate of 4.6% twice: "
        "after word normalisation in the HOS system, and again as the starting point for global training with the "
        "25,461-word dictionary. With 881 words, 40 wrong words give 4.54% (which rounds to 4.5%) and 41 give 4.65% "
        "(which rounds to 4.7%); no whole number of wrong words rounds to 4.6%. At least one of the printed test size, "
        "percentage, or rounding is therefore misstated. The discrepancy is about one word in 881, so it does not "
        "overturn the reported fall to 3.2% after global training, but the exact baseline rate, and any relative drop "
        "computed from it, cannot be reproduced as printed."
    ),
    "anchors": [
        anchor("tests were performed on a database of 881 words. First we", "Section IX.D, Experimental Results"),
        anchor("4.6% and 2.0% for word and character errors respectively,", "Section IX.D, Experimental Results"),
        anchor("With a 25 461-word dictionary, errors dropped from 4.6%", "Section IX.D, Experimental Results"),
    ],
    "math_or_logic_trace": (
        "Word error rate = 100 x (wrong words) / 881. Rounded to one decimal place, 4.6% requires "
        "4.55 <= 100k/881 < 4.65, i.e. 40.10 <= k < 40.98, which contains no integer k. The nearest counts are "
        "k=40 (4.5403%, rounds to 4.5%) and k=41 (4.6538%, rounds to 4.7%). The embedded script enumerates "
        "every k from 0 to 881 and finds no count that rounds to the reported 4.6%."
    ),
    "verification_script": grim_script,
    "verification_stdout": grim_stdout,
    "related_flag_ids": [],
}

ticket_math = {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "A sentence in Section VI.D reverses how the combined training penalty changes when paths are added",
    "headline": "One explanation sentence states the opposite of the penalty formula given just above it",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "neutral",
    "summary": (
        "Section VI.D correctly states that the constrained graph, which contains only the correct-label paths, has a "
        "forward penalty at least as large as the complete graph, which contains all paths. Its justification for the "
        "training difference then says the opposite: that a graph's forward penalty is always larger than that of its "
        "subgraph. Under the paper's own definition, the combined penalty is minus the logarithm of the sum of the "
        "exponentiated path scores, so adding paths can only increase that sum and lower the combined penalty. For two "
        "paths costing 1.0 each, one path alone gives a combined penalty of 1.0 while both together give 0.307. The "
        "correct ordering is stated just above, and the ideal case described next (the difference is zero when incorrect "
        "paths have infinite penalty) is unaffected, so this is a localized reversal in the explanation rather than an "
        "error in the reported handwriting experiments."
    ),
    "anchors": [
        anchor("the negative exponentials of the penalties of the individual", "Section VI.C, Forward Scoring and Forward Training"),
        anchor("Note that the forward penalty of the constrained graph", "Section VI.D, Discriminative Forward Training"),
        anchor("is always larger or equal to the forward penalty of the", "Section VI.D, Discriminative Forward Training"),
        anchor("forward penalty of a graph is always larger than the forward", "Section VI.D, Discriminative Forward Training"),
        anchor("penalty of a subgraph of this graph. In the ideal case, the", "Section VI.D, Discriminative Forward Training"),
    ],
    "math_or_logic_trace": (
        "Forward penalty F(S) = -ln(sum over paths i in S of exp(-p_i)). If S is a subset of T then the sum over T is "
        "at least the sum over S, so F(T) <= F(S): a larger graph cannot have a larger forward penalty than its subgraph. "
        "Example with path penalties [1.0, 1.0]: F(one path) = 1.0 and F(both paths) = -ln(2 x exp(-1)) = 0.306853. "
        "The paper states the constrained (subgraph) penalty is always larger or equal to the unconstrained penalty, "
        "which is correct, and then justifies the training difference with the reverse claim that a graph's penalty is "
        "always larger than its subgraph's. The embedded script reproduces the numeric example."
    ),
    "verification_script": forward_script,
    "verification_stdout": forward_stdout,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket_grim, ticket_math],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read Sections V-VIII (HOS, global training criteria and SDNN) and Section IX in full, focusing on Section IX.C-D and Fig. 32, and audited claim C4's word-normalisation, global-training and dictionary numbers against the text.",
        "Recomputed every relative drop in Section IX.D from the displayed percentages: word normalisation 7.3->4.6% (36.99%, reported 37%) and 3.5->2.0% (42.86%, reported 43%); SDNN/HMM 38->26% (31.58%, reported 32%) and 12.4->8.2% (33.87%, reported 34%); HOS without dictionary 22.5->17% (24.44%, reported 24.4%); HOS with dictionary 4.6->3.2% (30.43%, reported 30.4%) and 2.0->1.4% (30.00%, reported 30.0%). The one mismatch, HOS character error 8.5->6.3% giving 25.88% versus the reported 25.6%, is attainable from unrounded rates that display as 8.5% and 6.3% (attainable range about 25.0-26.8%), so no ticket was opened for it.",
        "Ran integer-count feasibility (standard rounding) for every rate with a stated denominator in Section IX.D: isolated-character rates are feasible (273/9122 uppercase, 340/8201 lowercase, 40-42/2938 digits, 38/881 punctuation), and word rates on 881 words are feasible (64 before word normalisation; 198 and about 150 for HOS without dictionary; 28 after dictionary global training; 14 with the 350-word dictionary) except the reported 4.6%, which no whole number of wrong words rounds to (ticket 1).",
        "Checked Fig. 32 visually against the text: its character-error bars (SDNN/HMM 12.4 to 8.2, HOS without dictionary 8.5 to 6.3, HOS with a 25K lexicon 2 to 1.4) match the Section IX.D character-error percentages.",
        "Checked the Section VI training derivations: the discriminative Viterbi difference is non-negative because the constrained graph is a subset of the interpretation graph, the forward posterior exp(-constrained)/exp(-unconstrained) is at most 1, and the forward penalty is below every individual path penalty, all as stated; one reversed subgraph justification sentence was found and ticketed (ticket 2).",
        "Triaged forensics.json (9 checks run, 0 flags): no deterministic flag falls in this scope to confirm or dismiss.",
        "Computed worst-case paired (McNemar) bounds from the reported word-error marginals on 881 words: the SDNN/HMM drop (about 335 to 229 wrong words) and the HOS no-dictionary drop (198 to about 150) remain clear under any pairing of before/after outcomes (minimum z of 4.46 and 2.57), so the main global-training conclusion is not sensitive to the absence of per-word paired counts; no ticket was opened on uncertainty alone.",
        "Checked what else changes in the before/after comparisons (global training adds a 3,500-word lower-case training set to the roughly 100,000 isolated characters, and the HOS no-dictionary experiment is stated to use a slightly improved architecture) and assessed the reported effects as the package-level comparisons Section IX.D describes; the 350-word dictionary result is reported only as a final rate (1.6%/0.94%) with no before-training counterpart, so no relative drop was computed for it.",
        "Verified that every evidence anchor quote appears verbatim in the paper text and ran both embedded standalone verification scripts, whose outputs match the reported values above.",
    ],
}

out = root / "analysis/pkt_f68cfa143f9a_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out)

paper = (root / "parsed/paper.md").read_text(encoding="utf-8")
for i, t in enumerate(submission["new_tickets"], 1):
    for a in t["anchors"]:
        q = a["exact_quote"]
        print(i, "EXACT" if q in paper else "MISS", q[:70])
