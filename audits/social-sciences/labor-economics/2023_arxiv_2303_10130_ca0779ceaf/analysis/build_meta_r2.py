import json, pathlib
out = pathlib.Path("/tmp/apr-swarm-work/paper_044d93d342be/data/papers/arxiv_2303_10130_ca0779ceaf/analysis/pkt_1d6687bf2af4_submission.json")

def A(q, loc, kind):
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

submission = {
    "ticket_decisions": [
        {
            "ticket_id": "tkt_198cc4d9dfee",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Upheld after independent recomputation and a full-text check for a defence. "
                "The definitions alpha=E1, beta=E1+0.5*E2 and zeta=E1+E2 imply beta=(alpha+zeta)/2 for every occupation, "
                "and Table 6 states equal task weights for the same skill regressors in all three columns. No footnote, "
                "appendix text, Discussion or Limitations passage states a different sample or different weighting for zeta. "
                "Recomputed predicted beta is 0.191 vs printed -0.112 for the Constant, 0.288 vs 0.214 for Active Listening, "
                "0.330 vs 0.161 for Mathematics and -0.096 vs 0.470 for Reading Comprehension, while Science through Programming "
                "match within 0.001. Implied zeta (=2*beta-alpha) for the first five rows is -0.306, 0.300, 0.449, 0.787, -0.346, "
                "whereas the printed zeta column reads 0.300, 0.449, 0.787, -0.346, -0.346: a one-row shift with Science duplicated. "
                "The commented-out duplicate Table 9 repeats the identical numbers and is not a correction. The beta coefficients "
                "behind the headline C4 skills (programming, writing, science, critical thinking) survive, but the printed zeta "
                "values for the Constant, Active Listening, Mathematics and Reading Comprehension cannot be correct as printed."
            ),
            "anchors": [
                A(r"$\beta$, which is the sum of E1 and 0.5*E2", "Methods and Data Collection - Exposure, definitions of the three exposure measures", "text"),
                A(r"and (iii) $\zeta$, the sum of E1 and E2", "Methods and Data Collection - Exposure, definitions of the three exposure measures", "text"),
                A("Task ratings within each occupation for exposure have equal weight.", "Skills regression table caption", "table"),
                A("| Constant | 0.082*** | -0.112*** | 0.300*** |", "Skills regression table, Constant row (alpha, beta, zeta columns)", "table"),
                A("| Active Listening | 0.128** | 0.214*** | 0.449*** |", "Skills regression table, Active Listening row", "table"),
                A("| Mathematics | -0.127*** | 0.161*** | 0.787*** |", "Skills regression table, Mathematics row", "table"),
                A("| Reading Comprehension | 0.153*** | 0.470*** | -0.346*** |", "Skills regression table, Reading Comprehension row", "table"),
                A("| Science | -0.114*** | -0.230*** | -0.346*** |", "Skills regression table, Science row", "table"),
                A("| Programming | 0.637*** | 0.623*** | 0.609*** |", "Skills regression table, Programming row (a matching control row)", "table"),
            ],
            "verification_command": None,
        },
        {
            "ticket_id": "tkt_badc59caa6d4",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Upheld after independent recomputation. With t=coefficient/standard error, the five flagged entries imply "
                "Active Listening alpha t=2.72, p=0.0065 (normal; 0.0066 on t with 738 df), Active Learning beta t=-2.71, p=0.0068, "
                "Critical Thinking zeta t=-3.07, p=0.0021, Learning Strategies alpha t=-2.57, p=0.0101, and Monitoring alpha t=-2.91, "
                "p=0.0036, so each should carry one more star under the conventional *** p<0.01, ** p<0.05, * p<0.10 thresholds. "
                "Those thresholds reproduce all 57 star assignments in the comparison-to-earlier-measures table (Table 12) under both "
                "the normal approximation and a t distribution with about 669 df, confirming the paper's convention. Worst-case rounding "
                "of the 3-decimal printed coefficients and standard errors still leaves the first, second, third and fifth below 0.01 and "
                "Learning Strategies below 0.05, so all five are at least one star too low; Table 6 gives no footnote defining different "
                "thresholds. This understates significance only and does not change any sign or the C4 headline direction, consistent with minor impact."
            ),
            "anchors": [
                A("| Active Listening | 0.128** | 0.214*** | 0.449*** |", "Skills regression table, Active Listening row", "table"),
                A("|  | (0.047) | (0.043) | (0.027) |", "Skills regression table, Active Listening standard-error row", "table"),
                A("| Active Learning | -0.157*** | -0.065** | 0.028 |", "Skills regression table, Active Learning row", "table"),
                A("|  | (0.027) | (0.024) | (0.032) |", "Skills regression table, Active Learning standard-error row", "table"),
                A("| Critical Thinking | -0.264*** | -0.196*** | -0.129** |", "Skills regression table, Critical Thinking row", "table"),
                A("|  | (0.036) | (0.033) | (0.042) |", "Skills regression table, Critical Thinking standard-error row", "table"),
                A("| Learning Strategies | -0.072* | -0.209*** | -0.346*** |", "Skills regression table, Learning Strategies row", "table"),
                A("|  | (0.028) | (0.025) | (0.034) |", "Skills regression table, Learning Strategies standard-error row", "table"),
                A("| Monitoring | -0.067** | -0.149*** | -0.232*** |", "Skills regression table, Monitoring row", "table"),
                A("|  | (0.023) | 0.020) | (0.026) |", "Skills regression table, Monitoring standard-error row", "table"),
                A(r"AI (Webb) | 0.00080\sym{***} | 0.00090\sym{***} | 0.00036 |", "Comparison-to-earlier-measures regression table, AI (Webb) row (star-threshold control)", "table"),
            ],
            "verification_command": None,
        },
        {
            "ticket_id": "tkt_9c055f0df983",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Upheld after direct recomputation from the printed Table 12 R-squared row (columns 1-6: 0.68741, 0.68212, 0.60737, "
                "0.60198, 0.71213, 0.71126). The minimum is 0.60198 (60.198%) in column 4, not 60.7% in column 3, and the maximum is "
                "0.71213 (71.213%) in column 5, not 72.8%. The correct range is therefore 60.2% to 71.2%, leaving 28.79% to 39.80% "
                "unexplained, so the rounded 28-40% conclusion is broadly unchanged but both stated endpoints and the identity of the "
                "lowest-fitting column in the validation text are wrong. No footnote or appendix supplies an alternative R-squared series, "
                "and the Table 12 caption defines columns 1-6 exactly as the text references them."
            ),
            "anchors": [
                A(r"In all regressions, the $R^2$ ranges between 60.7% (column 3) and 72.8% (column 5).", "Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit", "text"),
                A("This suggests that our measure, which explicitly focuses on LLM capabilities, has between 28 and 40% unexplained variance compared to other measurements.", "Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit", "text"),
                A(r"| $R^2$ | 0.68741 | 0.68212 | 0.60737 | 0.60198 | 0.71213 | 0.71126 |", "Comparison-to-earlier-measures regression table, R-squared row, columns 1 to 6", "table"),
            ],
            "verification_command": None,
        },
    ],
    "new_meta_tickets": [],
    "notes": (
        "Checked the Discussion, Limitations, footnotes, skills-definition appendix, and Tables 6, 9, 11 and 12 against every ticket. "
        "Table 9 is a commented-out duplicate of Table 6 with identical values, not a rendered correction. Table 11 counts (Frey & Osborne 681, "
        "Log Avg. Salary 749, the other measures and the new ratings 750) together with the Table 11 caption on imperfect matching explain Table 12's "
        "N=681 without log salary and N=680 with log salary, so no separate undisclosed-exclusion ticket is warranted. No additional major, "
        "high-impact flaw missed by the Round 1 reviewer was independently verified within this scope, so new_meta_tickets is left empty rather "
        "than opening speculative or purely minor tickets."
    ),
}

out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(out)
print("decisions:", [(d["ticket_id"], d["decision"]) for d in submission["ticket_decisions"]])
