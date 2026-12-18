import json

packet = json.load(open("packets/pkt_d48001e79ebb/packet.json"))
anchors_by_id = {t["ticket_id"]: t["anchors"] for t in packet["visible_tickets"]}

rationales = {
    "tkt_2de97e296409": (
        "CONSENSUS_FLAW. I independently read the Figure 2 bars as printed: 114, 54, 52, 39, 60, 64, 53, 53, 37, 34 for endings 0-9, summing to 560. "
        "Under the paper's stated null (equally likely to end on any integer) the expected count is 56 per ending, and sum((observed-56)^2/56) = 82.4286, not the reported 108.475 (difference 26.0464). "
        "Footnotes 16-17 give only generic definitions of the test and null hypothesis, with no alternative expected counts or exclusion that could produce 108.475; expected counts proportional to how many integers 1-95 end in each digit give 90.15, also not 108.475. "
        "The Discussion repeats the conclusion but not the value. The corrected 82.43 still far exceeds the 27.877 critical value (df=9, alpha=0.001; p about 5.3e-14), so rejection of the null stands, but the reported statistic is wrong."
    ),
    "tkt_7aa6c9ec1fe7": (
        "CONSENSUS_FLAW. Figure 1 as printed has bars only for individual sample sizes 1 to 55 (axis ends at 55); its 55 bar labels sum to 501 studies, leaving 560-501=59 studies (10.5%) with sizes 56-95 unplotted. "
        "The text and Table 1 give an overall range of 1 to 95 and even discuss prevalence at size 60 in the 60-69 range, yet there is no axis break, truncation note, caption qualification, footnote or Discussion remark explaining the omission. "
        "The visible peaks at 20, 30 and 40 remain, but the published chart is incomplete and hides the right-hand tail, exactly as ticketed."
    ),
    "tkt_a114787aa962": (
        "CONSENSUS_FLAW. The Ethnomethodology row (confirmed in the printed Table 1, not only the parsed text) lists 2 included studies, High 55, Low 11, Mean 31, Median 31, St.Dev. 27.6. "
        "With n=2 the only two values must be 11 and 55, forcing mean=median=33, not 31. Their sample SD would be 31.1 and population SD 22.0, neither equal to the reported 27.6. "
        "No footnote redefines the columns for this row. The group has only 2 studies and the overall weighted mean/SD still reconstruct to about 31/18.7, so the main findings are unaffected, but the row is impossible as printed."
    ),
    "tkt_0090127d8ee8": (
        "CONSENSUS_FLAW. The Symbolic interactionism row (confirmed in the printed Table 1) lists High 4 and Low 87 with Mean 33 and Median 28 for 12 studies. "
        "High cannot be below Low, and a mean/median must lie between the group's lowest and highest values, whereas 33 and 28 are both above the printed High of 4 and below the printed Low of 87. "
        "Transposing the two range figures (High 87, Low 4) would be compatible with the mean and median. No footnote or text explains a different column order for this row, so the reversal stands as a minor flaw."
    ),
    "tkt_700b9678fac0": (
        "CONSENSUS_FLAW. Counting the found column of Table 1 gives nine approaches with zero found (Ecological Psychology, Educational ethnography, Education connoisseurship, Ethnoscience, Event structure, Heuristic research, Reflective phenomenology, Structural ethnography, Transcendental realism), plus Holistic ethnography with 1 found and 0 included. "
        "The text's seven-with-none-found plus one-further-with-none-included therefore contradicts the table's nine plus one (ten contributing no included studies). "
        "The Method and table headings distinguish studies found from studies after inclusion criteria, and no footnote redefines the search criteria; the column totals 2533 and 560 do reconcile, so this is a text-count error only."
    ),
    "tkt_ff3f8944ba30": (
        "CONSENSUS_FLAW. From the Figure 1 counts, sizes 1-49 sum to 466 studies = 83.2% of 560, while size 50 contributes 10 studies, giving 476 = 85.0% for sizes 50 or under - exactly the reported percentage. "
        "The quoted guideline is that samples 'often lie under 50', so studies of exactly 50 should not be counted as under 50. The Discussion's contrast with studies using 'more than 50' shows the author operationalised the threshold as 50-or-under, but that does not make the under-50 statement correct. "
        "Neighbouring checks from the same counts pass (20 or under: 186 = 33.2%; 25 or under: 251 = 44.8%; 15 or over: 446 = 79.6%), confirming the Figure 1 counts and localising the error to this boundary."
    ),
}

submission = {
    "ticket_decisions": [
        {
            "ticket_id": tid,
            "decision": "CONSENSUS_FLAW",
            "rationale": rationales[tid],
            "anchors": anchors_by_id[tid],
        }
        for tid in [t["ticket_id"] for t in packet["visible_tickets"]]
    ],
    "new_meta_tickets": [],
    "notes": (
        "Checked the full text including Discussion, Conclusion, footnotes 13-17 and Tables/Figures as printed; no footnote, appendix or discussion defence rescues any ticket, and all six recomputations above were done independently from the printed figures/tables. "
        "The deterministic forensics flags are artefacts, not flaws: the two table_math flags split Table 1 across parsed files (combined rows sum to 2533 found and 560 included), and the sample_drift flag compares a cited Mohrman et al. study of over 350 participants in the Discussion with a guideline threshold, not Mason's analytic sample. "
        "No additional major flaw missed by the Reviewer meets the meta threshold, so new_meta_tickets is empty."
    ),
}

out = "analysis/pkt_d48001e79ebb_submission.json"
with open(out, "w") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("wrote", out, "decisions", len(submission["ticket_decisions"]))
