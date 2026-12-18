import json
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_63e3ea5c0392/data/papers/10_1007_s11846_025_00881_2_f593aa4e0d")
packet = json.loads((ROOT / "packets/pkt_1c9aefd0332a/packet.json").read_text())
tickets = {t["ticket_id"]: t for t in packet["visible_tickets"]}

def anchors_for(tid):
    # reuse reviewer anchors verbatim (exact strings already grounded in corpus)
    return tickets[tid]["anchors"]

submission = {
    "ticket_decisions": [
        {
            "ticket_id": "tkt_1e1c46ce5bd8",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Independent recount of Table 3 (parsed tables table_7 and table_8) confirms 14 distinct studies, not 13: Kallmuenzer, Leso, Gernsheimer, Antonio, Gartner, Bouncken and Tiberius, Cardinali, Bootz and Lievre, Schonherr, Gatignon and Capron, Yigit and Kanbach, Czakon, Lingens, and Smiljic. Coding the Saturation cells as printed gives 5 entries stating 'not explicitly reported' (Leso, Bouncken and Tiberius, Bootz and Lievre, Gatignon and Capron, Smiljic), 6 clear saturation-reached reports, 2 entries with no saturation-reached claim (Gartner describes only triangulation/reliability/quality control; Lingens describes getting as many interviews as possible to check inconsistencies), and 1 ambiguous entry (Yigit and Kanbach describe searching for additional data without stating saturation was reached). Depending on whether the ambiguous/no-claim entries are counted as reported, natural rules give 5, 7 or 8 of 14, never the printed pair 6 of 13. A count of 6 in isolation could only be manufactured by silently treating one no-claim entry differently from the others or by silently excluding one listed study, and the paper states no such exclusion or coding rule. I checked Section 8 (Discussion), Section 9 (Limitations), table footnotes (none/footnotes [] in the parsed tables), appendices and footnotes in parsed/document.json (both empty), and there is no replication code; none of these supplies a defense or a corrected denominator. The denominator error alone (14 listed vs 13 claimed) is objective, and the saturation count is irreproducible as a pair under a consistent, stated rule."
            ),
            "anchors": anchors_for("tkt_1e1c46ce5bd8"),
        },
        {
            "ticket_id": "tkt_34ffd94bdc6d",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Independent check of the Case # column in Table 3 confirms the reviewer: Antonio et al. (2024) have 15 cases, but Bouncken and Tiberius (2023), named in Section 7.1 as the other 15-case example, are listed with 17 cases, and Cardinali et al. (2023) are listed with 19 cases, which is the maximum over all 14 values (7, 4, 3, 15, 1, 17, 19, 1, 12, 1, 13, 15, 8, 5). The stated maximum of 15 is therefore four cases too low and one of its two named examples contradicts its own table entry. Section 8, Section 9, table footnotes, appendices and footnotes provide no redefinition of 'Case #' or correction that would rescue the 15-case maximum."
            ),
            "anchors": anchors_for("tkt_34ffd94bdc6d"),
        },
        {
            "ticket_id": "tkt_96754a8bc777",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Independent check confirms Section 7.1 attributes four cases to Artyukhov et al. (2024), yet no Artyukhov study appears among the 14 sources in Table 3; the sole four-case entry in Table 3 is Leso et al. (2024) with 13 interviews. The only Artyukhov et al. (2024) entry in the parsed reference list is 'Educational resilience through the armed conflicts: a bibliometric analysis', which is inconsistent with a four-case empirical flexible-pattern-matching study. Section 8, Section 9, footnotes and appendices contain no erratum or alternative Artyukhov reference. As printed, the name and the four-case count come from different studies; at most this is a name/count substitution error, but it remains a genuine minor citation misattribution in the published text and table comparison."
            ),
            "anchors": anchors_for("tkt_96754a8bc777"),
        },
    ],
    "new_meta_tickets": [],
    "notes": (
        "Meta-review checked Section 7, Section 7.1, Table 3 (parsed/tables/table_7.json and table_8.json), Section 8 Discussion, Section 9 Limitations, footnotes/appendices in parsed/document.json (empty), forensics.json (0 flags) and the absence of replication files. No additional major, high-impact flaw within the Bouncken/Table 3 scope that the reviewer completely missed was verified to the standard required for a PROPOSED_BY_META ticket, so new_meta_tickets is left empty. Other Section 7.1 statements checked (majority multi-case, Gernsheimer three firms/34 interviews, Kallmuenzer seven cases) were consistent with Table 3."
        ),
}

out = ROOT / "analysis/pkt_1c9aefd0332a_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"Wrote {out}")
print(json.dumps({"decisions": [(d['ticket_id'], d['decision']) for d in submission['ticket_decisions']], "new_meta": len(submission['new_meta_tickets'])}, indent=2))
