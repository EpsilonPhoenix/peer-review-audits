import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
script1 = (root / "analysis" / "check_weight_share.py").read_text()
script2 = (root / "analysis" / "check_fig5_bands.py").read_text()

stdout1 = """mean dose overall = 0.3870
weight on positive-dose hospitals below the mean = 0.02694
weight on untreated hospitals = 0.05883
weighted share on positive-dose hospitals = 0.314
Equation (3.1) denominator check = 0.5287 (paper reports 0.53)
unweighted headcount share on positive-dose hospitals = 0.572"""

stdout2 = """share of treated hospitals in stated range 0.05 to 0.78 = 0.9831
share in uniform-band range 0.101 to 0.782 = 0.9655
share in point-wise range 0.048 to 0.882 = 0.9885
point-wise endpoints = 0.048 and 0.882; uniform endpoints = 0.101 and 0.782"""

ticket1 = {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Comparison-group weight on treated hospitals is about a third, not more than half",
    "headline": "Most of the comparison group's weighted weight is on untreated hospitals, not treated ones",
    "summary": "In Section 6.2 the paper explains why the TWFE coefficient is pulled down by saying that slightly more than half of the weight on the comparison group's outcome paths falls on hospitals with a positive dose. In the weighted comparison of Equation (3.1), each hospital is weighted by how far its dose is from the overall mean dose (about 0.39). Integrating the dose density plotted in Figure 7, positive-dose hospitals below that mean contribute a weight integral of 0.0269, while untreated hospitals contribute 0.0588, so the weighted share on positive-dose hospitals is 31 percent, not more than half. The more-than-half figure matches the unweighted headcount share (57 percent of below-mean hospitals have a positive dose), which is not the weight used in Equation (3.1). The direction of the bias is unchanged, since any positive weighted share pulls the comparison group's average up, and the reported numerator (0.60) and denominator (0.53) themselves check out, so the main estimates are unaffected.",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "more than half of the weight on paths of outcomes in the effective comparison group falls on hospitals",
            "location": "Section 6.2, paragraph discussing Equation (3.1) and the TWFE numerator and denominator",
            "source_kind": "text",
        },
        {
            "exact_quote": "with a positive dose. This biases βtwfe downward relative to ATT loc—our estimate of the numerator",
            "location": "Section 6.2, paragraph discussing Equation (3.1) and the TWFE numerator and denominator",
            "source_kind": "text",
        },
        {
            "exact_quote": "Figure 7: Weighting Schemes for TWFE and Dose Distribution Among Treated",
            "location": "Section 6.2, Figure 7 caption",
            "source_kind": "text",
        },
    ],
    "math_or_logic_trace": "Of the 5,881 hospitals, 4,987 have a positive dose (Section 6.2), so the untreated share is 894/5881 = 0.1520 and the treated share is 0.8480. The treated-dose density plotted in Figure 7 integrates to a treated mean dose of 0.4564 (the paper reports 0.45), giving an overall mean dose E[D] = 0.8480 x 0.4564 = 0.3870. Equation (3.1) weights below-mean hospitals in proportion to their distance below E[D]. Integrating the Figure 7 density, the positive-dose contribution is integral from 0 to E[D] of (E[D]-m) f(m) dm = 0.02694 over all hospitals, while untreated hospitals (dose 0, distance E[D]) contribute E[D] x 0.1520 = 0.05883. The weighted share on positive-dose hospitals is therefore 0.02694 / (0.02694 + 0.05883) = 0.314, not more than one half. The same extracted density reproduces the paper's Equation (3.1) denominator (upper component 0.5818 minus lower component 0.0531 = 0.5287, reported as 0.53) and, combined with the Figure 5 effect curve, the reported numerator of 0.60, which validates the extraction. By contrast, the unweighted headcount share P(0<D<E[D]) / P(D<=E[D]) = 0.203/(0.203+0.152) = 0.572 is indeed slightly more than half, but that is a count share, not the distance weight in Equation (3.1).",
    "verification_script": script1,
    "verification_stdout": stdout1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "low",
    "title": "Stated significance range mixes the point-wise and uniform bands in Figure 5",
    "headline": "The range quoted for clear effects combines the endpoints of two different confidence bands",
    "summary": "Section 6.2 states that the effect is rejected as zero for doses between 0.05 and 0.78, a range said to contain 96 percent of treated hospitals. Reading the two plotted bands in Figure 5, the dark point-wise band excludes zero from about 0.048 to 0.882, while the wider uniform band excludes zero from about 0.101 to 0.782. The quoted range therefore takes its lower endpoint from the point-wise band and its upper endpoint from the uniform band, and its 96 percent figure matches the uniform band's range (about 96.5 percent of treated hospitals), not the stated range, which contains about 98.3 percent of treated hospitals. Under either band on its own the effect is still rejected over most of the dose support, so the average level effect and the paper's conclusions are unaffected.",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "for values of m below 5 percent, but we reject zero for doses between 0.05 and 0.78, which contains",
            "location": "Section 6.2, discussion of the Figure 5 estimates of ATT(m|m)",
            "source_kind": "text",
        },
        {
            "exact_quote": "96 percent of treated hospitals.",
            "location": "Section 6.2, discussion of the Figure 5 estimates of ATT(m|m)",
            "source_kind": "text",
        },
        {
            "exact_quote": "confidence interval, and the lighter-shaded region is the 95-percent honest and sup-norm rate-adaptive uniform confidence band.",
            "location": "Section 6.2, Figure 5 notes",
            "source_kind": "text",
        },
    ],
    "math_or_logic_trace": "Figure 5's notes define the dark band as the 95-percent point-wise interval and the lighter band as the uniform band. Reading the plotted band edges in Figure 5, the dark band's lower edge crosses zero at doses 0.048 and 0.882, while the light band's lower edge crosses zero at doses 0.101 and 0.782. So no single band gives the quoted 0.05 to 0.78 range: 0.05 matches the point-wise lower crossing and 0.78 matches the uniform upper crossing. Cumulative treated-hospital shares at these thresholds, from the dose histogram plotted in Figure 5 (the Figure 7 density gives the same values within 0.002), are F(0.05)=0.0109 and F(0.78)=0.9940, so the stated range contains 0.9940-0.0109 = 0.9831, about 98.3 percent, not 96 percent. The uniform band's own range contains F(0.782)-F(0.101) = 0.9942-0.0287 = 0.9655, about 96.5 percent, matching the quoted percent; the point-wise range contains 0.9990-0.0105 = 0.9885. The sentence thus combines three numbers from two different bands.",
    "verification_script": script2,
    "verification_stdout": stdout2,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Verified the headline level effect arithmetic: 0.80 divided by the 1983 mean outcome of 4.5 equals 0.178, matching the reported about-18-percent increase, and 0.80 with standard error 0.05 is clearly different from zero.",
        "Checked the sample counts: 6,741 hospitals minus 860 dropped for missing outcomes equals the 5,881 hospitals used; 4,987 with a positive dose implies 894 untreated hospitals, about 15 percent; digitizing the Figure 5 dose histogram gives about 1.2 percent of treated hospitals above a 0.75 dose, consistent with the reported count of 57.",
        "Digitized Figure 5's effect curve and Figure 7's dose density: the curve gives about 0.44 at dose 0.1 and 0.88 at dose 0.41 as reported, and integrating the curve against the treated dose density gives 0.797, matching the reported average level effect of 0.80.",
        "Reconstructed the Equation (3.1) decomposition in Section 6.2 from the plotted density and Figure 5 curve: numerator 0.597 (reported 0.60), denominator 0.529 (reported 0.53), and ratio about 1.13-1.14 matching the TWFE coefficient of 1.14 (1.138, standard error 0.099 in Figure 1).",
        "Tested the introduction's statement that the level effect is about 50 percent larger than the comparable TWFE estimate under the average-hospital scaling used for Acemoglu and Finkelstein: 1.138 times the treated mean dose of about 0.45-0.46 equals about 0.52, and 0.80 is about 54 percent larger, so that statement is consistent on that scaling.",
        "Digitized Figure 9's effect curve: it crosses zero at dose 0.41 as reported, is negative above 0.41, and integrating it against the treated dose density gives -0.082, matching the reported dose-weighted average causal response of -0.08 (standard error 0.19, hence not significantly different from zero); the share of treated hospitals above 0.41 from the plotted density is 70.8 percent, matching the reported 71 percent.",
        "Checked Figure 9's band statements: the uniform band covers zero everywhere, the point-wise band is positive below about 0.34 and negative between about 0.50 and 0.70, matching the text; independently re-derived Equation (6.1)'s relationship between the average causal response, the subsidy derivative, and the elasticity of substitution, which is algebraically correct.",
        "Checked the pre-trend diagnostics in Figures 8 and 10: the Figure 10 estimate for 1981 (about 0.85) has point-wise and uniform intervals above zero as stated, the post-treatment averages printed in Figures 8 (0.755) and 10 (0.220) match the plotted post-treatment points, and the summary parameter estimates in the text use pre-period averages that differ from the 1983-baseline event studies for the reasons discussed in the paper's footnote on partial treatment in 1983.",
    ],
}

out = root / "analysis" / "pkt_a71f0e051193_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(out)
