import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_3e692241d6fb/data/papers/10_48550_arxiv_1801_01489_2ac30e0201")

script1 = '''import numpy as np
var1 = 0.0
var2 = 0.0
cov = 0.25
Sigma = np.array([[var1, cov], [cov, var2]])
print(f"Cauchy-Schwarz bound on |Cov(X1,X2)|: {np.sqrt(var1*var2):.4f}")
print(f"Printed Cov(X1,X2): {cov:.4f}")
print(f"Determinant of printed covariance matrix: {np.linalg.det(Sigma):.4f}")
print(f"Eigenvalues of printed covariance matrix: {np.linalg.eigvalsh(Sigma)}")
print("A covariance matrix must be positive semidefinite; determinant < 0 is impossible.")
sigmaE2 = 0.0
epsilon = 0.1 * sigmaE2
print("Var(Xj)=0 with mean 0 implies Xj=0 almost surely, so f0(X)=0.")
print(f"sigma_E^2 = Var(f0(X)) = {sigmaE2:.1f}")
print(f"epsilon = 0.1 * sigma_E^2 = {epsilon:.1f}")
print("RESULT: the printed simulation covariate distribution is mathematically impossible and degenerate.")
'''

script2 = '''import math
p = 0.959
nominal = 0.95
print(f"Reported minimum Condition 21 coverage: {p*100:.1f}%")
print(f"Nominal level: {nominal*100:.1f}%")
print(f"Excess over nominal: {(p-nominal)*100:.1f} percentage points")
for R in [100, 200, 500, 1000, 2000, 5000, 10000]:
    se = math.sqrt(p*(1-p)/R)
    print(f"R={R}: Monte Carlo SE = {se*100:.2f} percentage points; z = {(p-nominal)/se:.2f}")
R_needed = math.ceil(p*(1-p)*(1.96/(p-nominal))**2)
print(f"Repetitions needed for the 0.9-point excess to reach z=1.96 (single scenario): {R_needed}")
smallest = None
for R in range(1, 5001):
    if any(95.85 <= 100*k/R < 95.95 for k in range(int(0.95*R), int(0.97*R)+2)):
        smallest = R
        break
print(f"Smallest repetition count that can round to 95.9%: {smallest}")
print("RESULT: without the undisclosed repetition count, the 95.9% claim cannot be judged against the 95% nominal level.")
'''

def run(s):
    return subprocess.run(["python3", "-c", s], capture_output=True, text=True, check=True).stdout

out1, out2 = run(script1), run(script2)
print(out1); print(out2)

# sanity: anchors must exist verbatim in paper.md
paper = (root/"parsed/paper.md").read_text(encoding="utf-8", errors="replace")
anchors_all = [
 "multivariate normal distribution with E(X1) = E(X2) = 0, Var(X1) = Var(X2) = 0, and",
 "Cov(X1, X2) = 1/4; and E is a normally distributed noise variable with mean zero and",
 "E := Var(f0(X)). We consider sample sizes of n = 400 and 800, of which",
 "We set the performance threshold ε equal to 0.1 × σ2",
 "R code for our example in Section 9.1 and analysis in Section 10 is available at https:",
 "MCR-Linear gave proper coverage for up to moderate levels of misspecification (γ = 0.3),",
 "across b = 1, . . . , 500.",
 "aim to have at least 95% coverage for each scenario (dashed horizontal line).",
 "Linear were typically larger than intervals for Standard-Linear by a factor of approximately",
 "appears to hold conservatively for all scenarios studied–within each scenario, at least 95.9%",
 "of bootstrap CIs contained population-level MCR.",
]
for a in anchors_all:
    assert a in paper, f"ANCHOR NOT FOUND: {a!r}"
print("all anchors verified verbatim in parsed/paper.md")

def anchor(q, loc):
    return {"exact_quote": q, "location": loc, "source_kind": "text"}

ticket1 = {
  "violation_type": "impossible_statistic",
  "severity": "high",
  "title": "Impossible covariate distribution in the Section 9.2 simulation: zero variances paired with covariance 1/4",
  "headline": "Zero spread cannot go with a non-zero link: the Section 9.2 simulation inputs are impossible as printed",
  "impact_tier": "major",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "summary": "The Section 9.2 simulation says each of the two inputs has variance 0 but covariance 1/4 with the other. No pair of random variables can have those values: zero variance means each input is always 0, so the two inputs cannot move together at all. Taken literally, the true regression function is always 0, the noise variance and the threshold epsilon are both 0, and the outcome is always 0, so the reliance measure plotted in Figure 7 is undefined (it divides by a zero loss). The simulation behind Figure 7 therefore cannot be reproduced from the paper as written. Variance 1 for each input would be a valid, plausible intended specification, but the paper does not state that, and its code statement covers Sections 9.1 and 10 rather than this simulation, so a correction naming the values actually used is needed.",
  "anchors": [
    anchor("multivariate normal distribution with E(X1) = E(X2) = 0, Var(X1) = Var(X2) = 0, and", "Section 9.2, page 37"),
    anchor("Cov(X1, X2) = 1/4; and E is a normally distributed noise variable with mean zero and", "Section 9.2, page 37"),
    anchor("E := Var(f0(X)). We consider sample sizes of n = 400 and 800, of which", "Section 9.2, page 37"),
    anchor("We set the performance threshold ε equal to 0.1 × σ2", "Section 9.2, page 37"),
    anchor("R code for our example in Section 9.1 and analysis in Section 10 is available at https:", "Appendix A.1, Code"),
  ],
  "math_or_logic_trace": "Step 1 (Cauchy-Schwarz): |Cov(X1,X2)| <= sqrt(Var(X1)*Var(X2)) = sqrt(0*0) = 0, which contradicts the printed Cov = 1/4. Step 2: the printed covariance matrix [[0, 1/4],[1/4, 0]] has determinant -0.0625 and eigenvalues -0.25 and +0.25, so it is not positive semidefinite; no multivariate normal (indeed no random vector) has these moments. Step 3 (literal consequences): mean 0 with variance 0 implies X1 = X2 = 0 almost surely, hence f0(X) = 0, Var(f0(X)) = 0, sigma_E^2 = 0, epsilon = 0.1*sigma_E^2 = 0, and Y = 0 almost surely; model reliance for f0 then divides by an expected loss of 0 and is undefined. So Figure 7 cannot have been generated from the distribution as printed. (With Var = 1 each, Cov = 1/4 would be a valid correlation of 0.25, which suggests a plausible intended value, but that is not what the paper states.)",
  "verification_script": script1,
  "verification_stdout": out1,
  "related_flag_ids": [],
}

ticket2 = {
  "violation_type": "other",
  "severity": "low",
  "title": "No Monte Carlo repetition count or uncertainty reported for the Figure 7 coverage and Condition 21 (95.9%) claims",
  "headline": "Figure 7's success rates are given without the number of simulation runs behind them",
  "impact_tier": "minor",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "summary": "Section 9.2.1 reports coverage rates in Figure 7 and says Condition 21 held 'conservatively' because at least 95.9% of intervals contained the population-level interval. But the paper never reports how many simulation repetitions were run in each scenario (the 500 it mentions is the number of bootstrap resamples used to build each single interval, not the number of repetitions of the whole experiment), and it provides no table of the coverage rates or interval widths behind Figure 7; the statement that MCR intervals were typically 2-4 times larger is likewise given without any widths. The gap between the reported 95.9% and the nominal 95% level is only 0.9 percentage points, which is smaller than ordinary simulation noise unless roughly 1,865 or more repetitions per scenario were used. Readers therefore cannot tell whether the 'proper coverage' and 'holds conservatively' claims are statistically supported or just simulation noise.",
  "anchors": [
    anchor("MCR-Linear gave proper coverage for up to moderate levels of misspecification (γ = 0.3),", "Section 9.2.1, page 37"),
    anchor("across b = 1, . . . , 500.", "Section 9.2, page 37"),
    anchor("aim to have at least 95% coverage for each scenario (dashed horizontal line).", "Figure 7 caption, page 38"),
    anchor("Linear were typically larger than intervals for Standard-Linear by a factor of approximately", "Section 9.2.1, page 38"),
    anchor("appears to hold conservatively for all scenarios studied–within each scenario, at least 95.9%", "Section 9.2.1, page 38"),
    anchor("of bootstrap CIs contained population-level MCR.", "Section 9.2.1, page 38"),
  ],
  "math_or_logic_trace": "For a coverage proportion p estimated from R independent simulation repetitions, the Monte Carlo standard error is sqrt(p(1-p)/R). With the reported p = 0.959 versus the nominal 0.95 (difference 0.9 percentage points): R=100 gives SE 1.98 points (z=0.45), R=500 gives 0.89 points (z=1.01), R=1000 gives 0.63 points (z=1.44), and the excess reaches z=1.96 only at R=1865 repetitions in a single scenario. The repetition count R is nowhere reported in Section 9.2 or Figure 7 (500 is the inner bootstrap count per interval), and the 95.9% figure itself does not pin R down (the smallest R that can round to 95.9% is 49). Hence the 'holds conservatively' and 'proper coverage' conclusions cannot be assessed from what is reported; this is a reporting flaw that weakens, but does not by itself overturn, the qualitative Figure 7 pattern.",
  "verification_script": script2,
  "verification_stdout": out2,
  "related_flag_ids": [],
}

submission = {
  "new_tickets": [ticket1, ticket2],
  "checks_performed": [
    "Read Section 9.1 toy example (pages 34-36 and Figure 6): checked the degree-3 polynomial class (10 terms), the epsilon calibration described as 'approximately 10%', and the stated values MR(f2)=1 (exact by construction for a model not using X1) and MR(fref)=3.47 (consistent with its plotted point); the example is explicitly a single illustrative sample, so no ticket was opened from it.",
    "Read Section 9.2 design and Conditions 20-21 (pages 36-38): verified the logic that Condition 20 (a well-performing model with the same reliance as the true function) implies the population interval contains the true reliance, and checked the described bootstrap interval construction (2.5th percentile of lower bounds, 97.5th percentile of upper bounds).",
    "Inspected Figure 7 (page 38) visually: MCR points lie above the 95% dashed line through gamma=0.3 for both variables and both sample sizes and below it at gamma>=0.4, broadly matching the text; the loose wording about when Standard-Linear 'began to break down' was not ticketed because the qualitative claim (Standard fails earlier than MCR) is consistent with the figure.",
    "Verified the printed Var(X1)=Var(X2)=0 with Cov(X1,X2)=1/4 by independent text extraction and by inspecting the rendered printed page (page 37), confirming it is in the paper and not a parsing artifact; ran a standalone Cauchy-Schwarz / positive-semidefiniteness script (included in the first ticket).",
    "Searched the full text for the number of outer simulation repetitions, a seed, and any numeric table behind Figure 7 coverage rates or the 2-4x width factor: none is reported; distinguished the inner 500 bootstrap resamples per interval from the undisclosed outer repetition count; ran a Monte Carlo standard-error script (included in the second ticket).",
    "Triaged the automated sample-size flag and dismissed it as a false positive: 2,873 is the held-out count in the separate Section 10 COMPAS application, while 400 is a Section 9.2 simulation sample size; these are different analyses with no attrition or exclusion connecting them.",
    "Checked the remaining Section 9.2 design numbers for internal consistency (gamma grid 0 to 0.5, n=400/800 with training sizes 200/300 leaving analysis sizes 200/500, 20,000-observation finite population, epsilon = 0.1 x sigma_E^2 apart from the impossible-variance ticket).",
    "Checked code availability: the workspace contains no simulation code, and the paper's Appendix A.1 code statement covers the Section 9.1 example and Section 10 analysis, not the Section 9.2 simulations.",
  ],
}

out_path = root/"analysis/pkt_9eb178285ce1_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print("wrote", out_path)
