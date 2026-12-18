import json, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_03499bbc4b61/data/papers/10_5194_essd_14_1917_2022_ee5300ea48")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")

CODE = """gobm = 2.5
dp = 3.1
skin_max = 0.9
reported_best = (gobm + dp) / 2
reported_sigma = 0.4
inv_high = 3.1
bim_reported = -0.3
bim_uncertainty = 1.1
avg_endpoint = (gobm + dp + skin_max) / 2
bim_avg = bim_reported - (avg_endpoint - reported_best)
dp_alone_endpoint = dp + skin_max
bim_dp_alone = bim_reported - (dp_alone_endpoint - reported_best)
print("reported best estimate = (2.5 + 3.1) / 2 = %.2f GtC/yr" % reported_best)
print("A averaged endpoint = (2.5 + 3.1 + 0.9) / 2 = %.2f GtC/yr" % avg_endpoint)
print("A excess over inversion top 3.1 = %.2f GtC/yr" % (avg_endpoint - inv_high))
print("A excess over reported +1sigma bound 3.2 = %.2f GtC/yr" % (avg_endpoint - (reported_best + reported_sigma)))
print("A implied BIM = %.2f GtC/yr; abs(BIM) < 1.1 uncertainty: %s" % (bim_avg, abs(bim_avg) < bim_uncertainty))
print("B data-products-alone endpoint = 3.1 + 0.9 = %.2f GtC/yr" % dp_alone_endpoint)
print("B excess over inversion top 3.1 = %.2f GtC/yr" % (dp_alone_endpoint - inv_high))
print("B implied BIM = %.2f GtC/yr; abs(BIM) > 1.0: %s" % (bim_dp_alone, abs(bim_dp_alone) > 1.0))
"""
assert "'" not in CODE

anchors = [
    {
        "exact_quote": "based on data products alone, with all data products including the Watson et al. (2020) adjustment, this would result in",
        "location": "Section 3.8.2",
        "source_kind": "text",
    },
    {
        "exact_quote": "Atmospheric inversions (2.6 to 3.1 GtC yr−1) also suggest",
        "location": "Section 3.7.3",
        "source_kind": "text",
    },
    {
        "exact_quote": "the BIM uncertainty is large (1.1 GtC yr−1 over the decade).",
        "location": "Section 3.8.2",
        "source_kind": "text",
    },
    {
        "exact_quote": "a larger SOCEAN is also possible given the higher estimates",
        "location": "Section 3.8.2",
        "source_kind": "text",
    },
    {
        "exact_quote": "(−0.3 GtC yr−1) on average over 2011–2020, although",
        "location": "Section 3.8.2",
        "source_kind": "text",
    },
    {
        "exact_quote": "range supported by the atmospheric inversions, with a negative BIM of more than 1 GtC yr−1 indicating that a closure of",
        "location": "Section 3.8.2",
        "source_kind": "text",
    },
    {
        "exact_quote": "carbon sink, up to 0.9 GtC yr−1, that, if correct, should be",
        "location": "Appendix C3.1",
        "source_kind": "appendix",
    },
    {
        "exact_quote": "applied to all f CO2-based flux estimates.",
        "location": "Appendix C3.1",
        "source_kind": "appendix",
    },
    {
        "exact_quote": "result in an ±0.4 GtC yr−1 uncertainty around the best estimate of SOCEAN.",
        "location": "Appendix C3.3",
        "source_kind": "appendix",
    },
]

for a in anchors:
    assert a["exact_quote"] in paper, a["exact_quote"]

rationale = (
    "DEFENDED, narrowed to the estimator the ticket actually faults. "
    "The Meta-Reviewer closure objection relies on the nearly 4 GtC/yr, outside of the "
    "clause in Section 3.8.2, but the condition attached to that clause is dropped in the "
    "challenge: the sentence begins with the data-products-alone condition quoted in the "
    "anchors, including the Watson et al. (2020) adjustment. That is a data-products-only "
    "estimator, not the reported best estimate (the mean of the model ensemble and the "
    "data-product ensemble) that carries the formal 0.4 GtC/yr error bar. The new hardcoded "
    "check separates the two endpoints. Data-products alone plus the up-to-0.9 endpoint gives "
    "4.00 GtC/yr, 0.90 above the top of the 2.6 to 3.1 GtC/yr inversion range in Section 3.7.3, "
    "and shifts the reported 2011-2020 BIM of -0.3 GtC/yr to -1.50 GtC/yr. The same endpoint "
    "applied to the averaged best estimate gives 3.25 GtC/yr, only 0.15 above that inversion top, "
    "and an implied BIM of -0.75 GtC/yr, within the stated decadal BIM uncertainty of 1.1 GtC/yr. "
    "Section 3.8.2 also states in its own voice that a larger ocean uptake is also possible given "
    "the higher estimates and the suggested correction, so the passage does not rule out the "
    "averaged scenario. I accept one statistical correction from the challenge: an up-to bound is "
    "not by itself a Gaussian one-sigma term, so the Round-1 quadrature number should be read as a "
    "scenario sensitivity rather than a refitted sigma. Removing that presentation overstatement "
    "does not justify a zero allowance: the averaged endpoint (3.25) still sits just above the "
    "reported upper one-sigma bound (3.20), yet is not far outside the inversion or budget-closure "
    "constraints the challenge invoked. The core omission therefore survives the full-context check."
)

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_9b0e75e67c07",
            "decision": "DEFENDED",
            "rationale": rationale,
            "anchors": anchors,
            "verification_command": {
                "command": "python3 -c '" + CODE + "'",
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": "reported best estimate = 2.80 GtC/yr; A averaged endpoint = 3.25 GtC/yr (0.15 above inversion top 3.1; implied BIM -0.75, within 1.1 uncertainty); B data-products-alone endpoint = 4.00 GtC/yr (implied BIM -1.50)",
            },
        }
    ],
    "meta_ticket_decisions": [],
}

out = root / "analysis/pkt_77167a3978d1_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out)
print("rationale words:", len(rationale.split()))
