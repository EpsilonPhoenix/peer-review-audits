import json

ROOT = "/tmp/apr-swarm-work/paper_701e6f71a6c8/data/papers/10_1111_jofi_12505_f61a022444"
pkt = json.load(open(f"{ROOT}/packets/pkt_e0f88d7505b6/packet.json"))
paper = open(f"{ROOT}/parsed/paper.md").read()
tickets = {t["ticket_id"]: t for t in pkt["visible_tickets"]}

def anchors(tid, extra=()):
    out = list(tickets[tid]["anchors"]) + list(extra)
    for a in out:
        assert a["exact_quote"] in paper, f"anchor not verbatim in paper.md: {a['exact_quote'][:80]!r}"
    return out

conclusion_anchor = {
    "exact_quote": "find that the excess returns are higher for firms headquartered in regions where individuals are more trusting.",
    "location": "Conclusion",
    "source_kind": "text",
    "file_path": "parsed/paper.md",
}
sensitivity_anchor = {
    "exact_quote": "Overall, our results are not sensitive to the time period in which CSR investments are measured.",
    "location": "Section III.G Further robustness tests",
    "source_kind": "text",
    "file_path": "parsed/paper.md",
}

decisions = [
    {
        "ticket_id": "tkt_cbca1b937936",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Confirmed after checking Section III.E in full, the two caveats that follow the Panel C discussion, and the Conclusion. "
            "The authors transparently report the raw-return high-minus-low difference as significant only at the 6% level, but then describe "
            "the abnormal-return gap as a 'substantial difference' and conclude that the evidence supports the trust channel; the Conclusion "
            "repeats without qualification that excess returns were higher in more trusting regions. Table IV Panel C's direct difference test "
            "gives raw 0.0121 (p=0.06, not significant at 5%) and abnormal 0.0041 (p=0.64), i.e. about 0.16 percentage points per month per "
            "standard deviation of CSR, statistically indistinguishable from zero. That both regional crisis coefficients are individually "
            "significant does not test their equality. The stated caveats (trust in people versus trust in firms; stability of regional trust) "
            "do not address the insignificant abnormal-return difference. This weakens claim C5's regional-trust channel but does not overturn "
            "the main Panel A crisis premium."
        ),
        "anchors": anchors("tkt_cbca1b937936", [conclusion_anchor]),
        "verification_command": None,
    },
    {
        "ticket_id": "tkt_8835a814e1af",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Confirmed. The Table IV/V notes define stars by whether the estimate is significantly different from zero at the 1%, 5% or 10% "
            "level (two-sided), verified against the source PDF table notes. Int. Stakeholder CSR x Post-crisis (abnormal): t=0.0049/0.0029=1.69, "
            "p~0.091, merits one star, and even the smallest p-value compatible with four-decimal rounding is 0.082 > 0.05, so '**' is impossible. "
            "Ext. Stakeholder CSR x Post-crisis (raw): t=0.0057/0.0040=1.43, p~0.154, merits no stars; smallest rounding-compatible p~0.146 > 0.10. "
            "A one-sided rescue is rejected: the notes say 'different from zero', and other positive post-crisis cells in the same tables with "
            "t~1.4-1.5 (Table V CSR2008 post-crisis 0.0030 (0.0021) and 0.0036 (0.0024)) correctly carry no stars. The crisis-period coefficients "
            "in Panel D have correct stars, so only the post-crisis persistence reading of these two cells is overstated (minor)."
        ),
        "anchors": anchors("tkt_8835a814e1af", [tickets["tkt_40a3aad7e025"]["anchors"][4], tickets["tkt_40a3aad7e025"]["anchors"][5]]),
        "verification_command": None,
    },
    {
        "ticket_id": "tkt_40a3aad7e025",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Confirmed in both the parsed tables and the source PDF. A reported Crisis-minus-Post-crisis linear combination from a given "
            "regression must equal the subtraction of the two same-column coefficients. Auditing every difference row in Tables IV Panels A-D "
            "and Table V, all match within four-decimal rounding except the two flagged abnormal-return cells: Table IV Panel A reports 0.0124 "
            "whereas 0.0153-0.0020=0.0133 (rounding-compatible range 0.0132-0.0134, disjoint from 0.0124); Table V (CSR 2005) reports 0.0076 "
            "whereas 0.0097-0.0023=0.0074 (compatible range 0.0073-0.0075, disjoint from 0.0076). One printed number in each trio is therefore "
            "misstated. Because the crisis coefficients are strongly significant and post-crisis coefficients are not, the qualitative "
            "crisis-only conclusion (C2) is unchanged; the flaw is minor and confined to the printed gap magnitude."
        ),
        "anchors": anchors("tkt_40a3aad7e025"),
        "verification_command": None,
    },
    {
        "ticket_id": "tkt_4ce16dd03f80",
        "decision": "CONSENSUS_FLAW",
        "rationale": (
            "Confirmed, with one nuance noted. The authors' immediate rationale for year-end 2008 CSR was to check the cut-excess-investment "
            "alternative, and they use the word 'associated'; a year-end score also summarises activities over 2008 rather than a December event. "
            "Nevertheless, Table V columns (v)-(vi) are grouped under timing robustness ('results are not sensitive to the time period in which "
            "CSR investments are measured'), and five of the eight crisis months (August-December 2008) precede the year-end measurement. Those "
            "columns therefore cannot corroborate the predetermined-CSR interpretation of the 2006 design, and the 2008 score may itself embody "
            "crisis-period cuts, retention or performance; a clean version would restrict outcomes to January-March 2009 or model the change in CSR. "
            "The pre-crisis 2005 and 2007 checks are unaffected, so the impact is minor and confined to this robustness column."
        ),
        "anchors": anchors("tkt_4ce16dd03f80", [sensitivity_anchor]),
        "verification_command": None,
    },
]

submission = {
    "ticket_decisions": decisions,
    "new_meta_tickets": [],
    "notes": (
        "Meta-review checked Sections III.C-III.G and Tables IV-V (table_10-table_14) in full, including footnotes, caveats and the Conclusion, "
        "and verified table numbers and star rules against the source PDF (raw/paper.pdf). All four R1 verification scripts were rerun standalone "
        "and reproduced the reported t/p-values, difference gaps and month counts. Considered but did not open new meta tickets: region-level "
        "clustering / undisclosed high-low trust split in Panel C (overlaps the consensus regional-trust ticket and the reported abnormal test is "
        "already null), credit-shock placebo dosage (speculative from the text alone), and sample-composition changes across Table V CSR-year "
        "columns (no demonstrable major bias). No additional major missed flaw meeting the R2 threshold was found."
    ),
}

out = f"{ROOT}/analysis/pkt_e0f88d7505b6_submission.json"
with open(out, "w") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
print("wrote", out)
print("decisions:", [(d["ticket_id"], d["decision"], len(d["anchors"])) for d in decisions])
