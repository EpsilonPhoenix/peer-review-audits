import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_044d93d342be/data/papers/arxiv_2303_10130_ca0779ceaf")
paper = (root / "parsed/paper.md").read_text()

def run_script(name):
    code = (root / "analysis" / name).read_text()
    out = subprocess.run(["python3", str(root / "analysis" / name)], capture_output=True, text=True, check=True)
    stdout = out.stdout.rstrip("\n")
    assert "open(" not in code and "parsed/" not in code, name
    return code.rstrip("\n"), stdout

def anchor(q, loc, kind):
    assert q in paper, f"ANCHOR NOT FOUND: {q!r}"
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

s1, o1 = run_script("verify_skills_identity.py")
s2, o2 = run_script("verify_skills_stars.py")
s3, o3 = run_script("verify_r2_range.py")

ticket1 = {
    "violation_type": "table_arithmetic_error",
    "severity": "high",
    "title": "Skills regression table breaks the exact link between its three exposure measures in the first four rows",
    "headline": "Part of the skills table cannot be correct because its three exposure scores do not add up",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "The paper defines the middle exposure score as the average of the lower-bound and upper-bound scores, so in a regression on the same skills and occupations the middle column must equal the average of the other two columns. Eight rows satisfy this to rounding, but the constant and the next three skills are off by 0.07 to 0.57, and reading comprehension changes sign. The printed upper-bound values for those rows match, in order, the values implied for the following rows, which points to a one-row shift in that column rather than to a different model. The skills named in the headline claim (programming, writing, science and critical thinking) do satisfy the link, so that directional claim survives, but the upper-bound column for the affected rows cannot be trusted as printed.",
    "anchors": [
        anchor(r"$\beta$, which is the sum of E1 and 0.5*E2", "Methods and Data Collection - Exposure, definitions of the three exposure measures", "text"),
        anchor(r"and (iii) $\zeta$, the sum of E1 and E2", "Methods and Data Collection - Exposure, definitions of the three exposure measures", "text"),
        anchor("Task ratings within each occupation for exposure have equal weight.", "Skills regression table caption", "table"),
        anchor("| Constant | 0.082*** | -0.112*** | 0.300*** |", "Skills regression table, Constant row (alpha, beta, zeta columns)", "table"),
        anchor("| Active Listening | 0.128** | 0.214*** | 0.449*** |", "Skills regression table, Active Listening row", "table"),
        anchor("| Mathematics | -0.127*** | 0.161*** | 0.787*** |", "Skills regression table, Mathematics row", "table"),
        anchor("| Reading Comprehension | 0.153*** | 0.470*** | -0.346*** |", "Skills regression table, Reading Comprehension row", "table"),
        anchor("| Science | -0.114*** | -0.230*** | -0.346*** |", "Skills regression table, Science row", "table"),
        anchor("| Programming | 0.637*** | 0.623*** | 0.609*** |", "Skills regression table, Programming row (a matching control row)", "table"),
    ],
    "math_or_logic_trace": "Definitions: alpha = E1, beta = E1 + 0.5*E2, zeta = E1 + E2, so beta = (alpha + zeta)/2 for every occupation. The three columns are regressions of alpha, beta and zeta on the same skill regressors with the same (equal) task weights, and OLS coefficients are linear in the dependent variable, so coef(beta) must equal (coef(alpha) + coef(zeta))/2 row by row, up to rounding of about 0.001. Recomputation: Constant predicted beta 0.191 vs printed -0.112 (diff -0.303); Active Listening 0.288 vs 0.214 (-0.074); Mathematics 0.330 vs 0.161 (-0.169); Reading Comprehension -0.096 vs 0.470 (+0.567). The other eight rows (Science through Programming) match within 0.001. Implied zeta = 2*beta - alpha for the first five rows is -0.306, 0.300, 0.449, 0.787, -0.346, while the printed zeta column reads 0.300, 0.449, 0.787, -0.346, -0.346: each printed value equals the implied value for the next row, and Science's -0.346 is duplicated. This is the signature of a one-row shift in the zeta column for the top rows, not of sampling variation (which cannot break an exact algebraic identity). Under the printed alpha and beta columns, reading comprehension's zeta coefficient should be about +0.787, not the printed -0.346, and the constant's zeta should be about -0.306, not +0.300.",
    "verification_script": s1,
    "verification_stdout": o1,
}

ticket2 = {
    "violation_type": "statcheck_decision_error",
    "severity": "low",
    "title": "Stars in the skills table understate significance for five coefficients",
    "headline": "Five significance stars in the skills table are one level too low",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "Using the conventional star thresholds that reproduce every star in the comparison-to-earlier-measures regression table (three stars for a two-sided p-value below 0.01, two below 0.05, one below 0.10), five coefficients in the skills table carry fewer stars than their own printed estimate and standard error imply. All five remain statistically significant at at least the 5 percent level, so this understates rather than creates evidence and does not change the direction of the headline skills claim; it is a localized reporting error in the same table as the larger upper-bound-column problem.",
    "anchors": [
        anchor("| Active Listening | 0.128** | 0.214*** | 0.449*** |", "Skills regression table, Active Listening row", "table"),
        anchor("| Active Learning | -0.157*** | -0.065** | 0.028 |", "Skills regression table, Active Learning row", "table"),
        anchor("| Critical Thinking | -0.264*** | -0.196*** | -0.129** |", "Skills regression table, Critical Thinking row", "table"),
        anchor("| Learning Strategies | -0.072* | -0.209*** | -0.346*** |", "Skills regression table, Learning Strategies row", "table"),
        anchor("| Monitoring | -0.067** | -0.149*** | -0.232*** |", "Skills regression table, Monitoring row", "table"),
        anchor(r"AI (Webb) | 0.00080\sym{***} | 0.00090\sym{***} | 0.00036 |", "Comparison-to-earlier-measures regression table, AI (Webb) row (star-threshold control)", "table"),
    ],
    "math_or_logic_trace": "For each printed coefficient, t = estimate / standard error and the two-sided normal p-value is erfc(|t|/sqrt(2)). Five entries mismatch the conventional thresholds that match all stars in the comparison table: Active Listening alpha t=2.72, p=0.0065, should be *** but is **; Active Learning beta t=-2.71, p=0.0068, *** vs **; Critical Thinking zeta t=-3.07, p=0.0021, *** vs **; Learning Strategies alpha t=-2.57, p=0.0101, ** vs *; Monitoring alpha t=-2.91, p=0.0036, *** vs **. The skills table does not report its sample size, so the check uses the large-sample approximation appropriate for an occupation-level regression on hundreds of occupations (the human exposure rating elsewhere in the paper has 750 occupations); rounding of the printed estimates and standard errors (3 decimal places) cannot move any of these t-values across the relevant threshold except possibly the borderline Learning Strategies case, which is still below 0.05 and therefore at least **. In the comparison table the same calculation reproduces all 57 printed star assignments, confirming the thresholds.",
    "verification_script": s2,
    "verification_stdout": o2,
}

ticket3 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Text misreports the range of fit in the comparison-to-earlier-measures regressions",
    "headline": "The text gives the wrong best and worst fit values for the comparison regressions",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "The validation text says the fit ranges from 60.7 percent in column 3 to 72.8 percent in column 5. The printed table values are 60.737 percent in column 3, a lower 60.198 percent in column 4, and a maximum of 71.213 percent in column 5. The correct range is therefore 60.2 to 71.2 percent, leaving 28.8 to 39.8 percent unexplained. The rounded conclusion that roughly 28 to 40 percent of variance is unexplained is broadly unchanged, but both stated endpoints and the identity of the lowest-fitting column are wrong.",
    "anchors": [
        anchor("In all regressions, the $R^2$ ranges between 60.7% (column 3) and 72.8% (column 5).", "Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit", "text"),
        anchor("This suggests that our measure, which explicitly focuses on LLM capabilities, has between 28 and 40% unexplained variance compared to other measurements.", "Validation of Measures - Comparison to Earlier Efforts, paragraph reporting fit", "text"),
        anchor("| $R^2$ | 0.68741 | 0.68212 | 0.60737 | 0.60198 | 0.71213 | 0.71126 |", "Comparison-to-earlier-measures regression table, R-squared row, columns 1 to 6", "table"),
    ],
    "math_or_logic_trace": "Printed R-squared by column: 0.68741, 0.68212, 0.60737, 0.60198, 0.71213, 0.71126. Minimum = 0.60198 (60.198 percent, column 4), maximum = 0.71213 (71.213 percent, column 5). The text instead gives 60.7 percent (column 3) as the minimum, missing the lower column-4 value, and 72.8 percent (column 5) as the maximum, overstating the table's 71.213 percent by about 1.6 percentage points. Unexplained share = 1 - R-squared, giving 28.79 percent (column 5) to 39.80 percent (column 4), not the range implied by the text endpoints.",
    "verification_script": s3,
    "verification_stdout": o3,
}

submission = {
    "new_tickets": [ticket1, ticket2, ticket3],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the exact identity beta = (alpha + zeta)/2 for all 12 rows of the skills regression table from the paper's E1/E2 definitions: 8 rows match to rounding, the constant and the first three skill rows fail by 0.074 to 0.567, with a one-row-shift pattern in the zeta column (ticketed).",
        "Recomputed t = estimate / standard error and conventional star thresholds for all 36 skills-table coefficients and all 57 coefficients in the comparison-to-earlier-measures table: the comparison table matches perfectly, the skills table has 5 mismatches (ticketed).",
        "Recomputed the minimum, maximum and column identities of the six printed R-squared values in the comparison table and compared them with the validation text: both endpoints and the lowest column are misstated in the text (ticketed).",
        "Checked comparison-table sample sizes against the summary-statistics counts: columns without log salary have N=681, exactly the Frey and Osborne count, and columns with log salary have N=680, consistent with one occupation missing log salary (749 vs 750); no unexplained sample drift found.",
        "Plugged the summary-statistics means into the comparison-table coefficients: predicted outcomes are about 0.329 (GPT-4 rubric 1), 0.260 (rubric 2) and 0.296 (human), matching the reported outcome means 0.33, 0.26 and 0.29 within rounding and the smaller regression subsample, so the constants and coefficients are mutually coherent.",
        "Checked every directional claim in the validation text against the comparison table signs and stars: software, suitability for machine learning and routine cognitive are positive and significant at 1 percent; Webb AI is positive except in the secondary-prompt columns; robot and routine manual are negative; Frey and Osborne automation is negative for the primary GPT-4 and human columns. All match the text.",
        "Checked the headline skills claim (science and critical thinking negative; programming and writing positive) in all three printed exposure columns: it holds for the named skills, whose rows satisfy the alpha/beta/zeta identity, so the claim itself survives the upper-bound-column error, which is why that ticket is major rather than critical.",
        "Checked the summary-statistics table for internal ordering (min below quartiles below median below max, means within range): no impossibility found; the routine-score means deviating slightly from zero are explained in the caption as imperfect occupational matching.",
        "Noted that the skills table reports no sample size or R-squared; this limits replication but was not ticketed on its own, beyond informing the star check, which uses the large-sample approximation and the thresholds confirmed on the comparison table.",
        "Triaged the single deterministic forensics flag (agreement percentages in the human-vs-model comparison table summing to 704.9 percent): dismissed as a false positive, because those nine rows are separate agreement rates for different rater pairs and rubric variants, not shares of a total; this table is also outside the assigned scope.",
        "Checked the duplicated skills table in the source: the second copy is commented out in the source, so readers see one skills table; the same erroneous upper-bound numbers appear in both source copies and were ticketed once, as a single reader-facing table error.",
        "Verified that no replication files are present in the workspace, so the regressions could only be audited internally (identities, t-values, sample counts, fitted-at-means coherence), not recomputed from raw data.",
    ],
}

out = root / "analysis/pkt_fe3489910a9d_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out} tickets={len(submission['new_tickets'])}")
for i, t in enumerate(submission["new_tickets"], 1):
    print(i, t["title"][:80], "| script check:", "open(" not in t["verification_script"])
