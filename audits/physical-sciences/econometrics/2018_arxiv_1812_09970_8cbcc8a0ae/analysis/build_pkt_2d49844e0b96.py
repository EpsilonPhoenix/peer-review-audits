import json
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_25fb763c5313/data/papers/arxiv_1812_09970_8cbcc8a0ae")
packet = json.loads((root / "packets/pkt_2d49844e0b96/packet.json").read_text())
paper = (root / "parsed/paper.md").read_text()
anchors_by_id = {t["ticket_id"]: t["anchors"] for t in packet["visible_tickets"]}

def extra(quote, location, kind="text"):
    assert quote in paper, f"anchor not found: {quote!r}"
    return {
        "exact_quote": quote,
        "location": location,
        "source_kind": kind,
        "file_path": "parsed/paper.md",
    }

decisions = [
    {
        "ticket_id": "tkt_b34e08196b2e",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Verified narrowly. The Simulation Results text says SDID has excellent performance in both bias and "
            "root-mean-squared error, and that this holds when the outcome is varied from log wages to hours and the "
            "unemployment rate. Table 2 contradicts the across-outcome version of that claim: for Hours, matrix "
            "completion has the lowest RMSE (0.185 vs SDID 0.190) and SDID's bias of 0.111 is the largest in absolute "
            "value of the five methods (SC is 0.049); for U-rate, SC has the lowest RMSE (0.184 vs SDID 0.191) and "
            "SDID's bias of 0.100 exceeds SC (0.080) and DIFP (0.078). Even in Baseline, SDID's bias (0.010) is not "
            "the smallest (DIFP 0.007), although its RMSE is best there. The Hours/U-rate RMSE gaps are small, so "
            "SDID is near-best on RMSE and the baseline/Penn World Table rankings are not overturned; the flaw is "
            "the unqualified claim of excellent bias and RMSE performance across outcomes. The following paragraphs "
            "acknowledge exceptions for dropped-component designs but do not qualify these two outcome rows."
        ),
        "anchors": anchors_by_id["tkt_b34e08196b2e"],
    },
    {
        "ticket_id": "tkt_c81c18c530cd",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Verified. Inclusive calendar counting gives 2019-1979+1=41 years for the CPS range stated as "
            "'1979 to 2019', against the Table 2 caption's T=40. For the Penn World Table, T=48 consecutive years "
            "starting in 1959 and ending in 2007 is 2007-1959+1=49 years, one more than 48. I searched the full "
            "text, footnotes, appendix and tables for an explanation (a dropped or added endpoint year); none is "
            "given (no 2018 CPS endpoint or 2006 Penn World Table endpoint is stated). Inclusive counting is the "
            "paper's convention elsewhere: California 1970 through 2000 with 19 pre-treatment and 12 post-treatment "
            "periods totals 31 years. This is a minor reporting inconsistency in which endpoint year was actually "
            "used; the tables consistently use the stated T values, so rankings are not by themselves overturned."
        ),
        "anchors": anchors_by_id["tkt_c81c18c530cd"] + [
            extra(
                "We consider observations for 39 states (including California) from 1970 through 2000.",
                "An Application, California smoking cessation program",
            ),
            extra(
                r"$T_\pre=19$ pre-treatment periods, $T_\post=T-T_\pre=12$ post-treatment periods",
                "An Application, California smoking cessation program",
            ),
        ],
    },
    {
        "ticket_id": "tkt_93c32834f89d",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Verified narrowly, crediting the authors' footnote disclosure. The main assignment equation presents "
            "independent Bernoulli(pi) draws, but the footnote then caps treated units at 10 (or 1) by uniformly "
            "subsampling from those first selected when the cap binds; whenever the cap binds, the actual marginal "
            "inclusion probabilities are the capped/subs sampled ones, not pi, and the paper reports neither the "
            "effective probabilities nor the treated-count distribution. Table 5 prevalences (7/50 minimum wage, "
            "24/50 unrestricted open carry, 18/50 abortion) against a cap of 10/50 make this central for the "
            "open-carry and abortion rows, so cross-law comparisons are not comparisons of the stated logistic "
            "probabilities alone. I do not rely on the reviewer's intercept-based probability bound, which the "
            "displayed no-intercept formula does not by itself establish; the transformation follows from the "
            "stated subsampling construction. Separately, the Penn World Table democracy and education assignment "
            "indicators are never defined (no source, year, or threshold) anywhere in the text or appendix, while "
            "the Placebo Study Details appendix defines only the three U.S. state-law indicators. Minor: within a "
            "row all methods face the same assignment draws, so within-row rankings are not by themselves overturned."
        ),
        "anchors": anchors_by_id["tkt_93c32834f89d"] + [
            extra(
                "In the first two rows we consider treatment assignment distributions based on democracy status and education metrics,",
                "Table 3 caption",
                "text",
            ),
        ],
    },
    {
        "ticket_id": "tkt_5af7990e4314",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Verified narrowly. Table 6's caption says its simulation designs correspond to those of the CPS and "
            "Penn World Table results tables, yet its Resample N=200 and N=400 rows appear in neither of those "
            "tables; they appear only in the later coverage table. That coverage caption partially describes the "
            "Resample rows (panel artificially enlarged by adding rows, treated share set to 10 percent), but it "
            "does not explain how the added rows were generated, and Table 6's own caption does not point there. "
            "Table 6 also uses the identical row label 'Random' for two different experiments (CPS wage design, "
            "SC RMSE 0.025, and Penn World Table GDP design, SC RMSE 0.046), distinguished only by position in "
            "the table. The unregularized values do match Tables 2 and 3 row-for-row for corresponding designs, "
            "so this is a minor caption/labelling and reproducibility flaw, not evidence against the numbers."
        ),
        "anchors": anchors_by_id["tkt_5af7990e4314"] + [
            extra(
                "we artificially make the panel larger by adding rows",
                "Table 4 caption",
                "text",
            ),
        ],
    },
]

submission = {
    "ticket_decisions": decisions,
    "new_meta_tickets": [],
    "notes": (
        "Full-context adjudication: inspected Placebo Studies, Simulation Results, Penn World Table study, "
        "Placebo Study Details appendix, Tables 2, 3, 5 and 6, the Table 4 caption, relevant footnotes and the "
        "later qualification paragraphs. No defence in text, footnotes, appendices or tables rescues the four "
        "tickets beyond the narrow qualifications stated in the rationales. No distinct major flaw in this scope "
        "was missed by the reviewer, so new_meta_tickets is empty."
    ),
}

for t in packet["visible_tickets"]:
    assert t["ticket_id"] in {d["ticket_id"] for d in decisions}
for d in decisions:
    for a in d["anchors"]:
        assert a["exact_quote"] in paper, (d["ticket_id"], a["exact_quote"][:80])

out = root / "analysis/pkt_2d49844e0b96_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out} with {len(decisions)} decisions")
