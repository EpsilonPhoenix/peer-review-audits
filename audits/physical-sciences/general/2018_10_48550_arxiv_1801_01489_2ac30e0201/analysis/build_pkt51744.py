import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_3e692241d6fb/data/papers/10_48550_arxiv_1801_01489_2ac30e0201")
paper = (ROOT / "parsed/paper.md").read_bytes().replace(b"\x00", b"").decode("utf-8", errors="replace")

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        print("SCRIPT FAILED", r.stdout, r.stderr)
        raise SystemExit(1)
    return r.stdout

def anchor(q, loc, kind="text"):
    assert q in paper, f"anchor missing: {q!r}"
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

# ---------------- Ticket 1: Lemma 18 ----------------
s1 = """# Standalone verification of Lemma 18 (Section 7.4.2, RKHS loss bound).
# Numbers hardcoded from the lemma's printed Bind formula:
#   printed Bind = max{(min_y - (mu+S))^2, (max_y + (mu+S))^2},  S = sqrt(rD*rk)
# Correct worst case: predictions lie in [mu-S, mu+S], so the largest-y endpoint is
#   (max_y - (mu-S))^2 = (max_y - mu + S)^2.
mu = -0.5
S = 0.0
y_min = -1.0
y_max = 1.0
printed_Bind = max((y_min - (mu + S)) ** 2, (y_max + (mu + S)) ** 2)
correct_Bind = max((y_min - (mu + S)) ** 2, (y_max - (mu - S)) ** 2)
# rk = 0 gives S = 0 and forces alpha = 0 (for positive-definite KD), so f(x) = mu.
actual_loss_at_y_max = (y_max - mu) ** 2
actual_loss_at_y_min = (y_min - mu) ** 2
print(f"mu = {mu}, S = {S}, Y range = [{y_min}, {y_max}]")
print(f"printed Lemma 18 Bind = {printed_Bind}")
print(f"actual loss at y_max=1 with prediction mu=-0.5: {actual_loss_at_y_max}")
print(f"actual loss at y_min=-1 with prediction mu=-0.5: {actual_loss_at_y_min}")
print(f"correct endpoint Bind = {correct_Bind}")
print(f"actual loss exceeds printed Bind: {actual_loss_at_y_max > printed_Bind}")
assert actual_loss_at_y_max > printed_Bind
assert correct_Bind == actual_loss_at_y_max
"""

# ---------------- Ticket 2: Hoeffding floor ----------------
s2 = """# Standalone verification of the odd-n exponent in Appendix B.3, Line B.15.
# Hardcoded from the proof: for the switched-loss U-statistic (degree 2) the threshold is
#   t = Bind * sqrt(log(6/delta)/n),
# and Line B.15 uses the exponent -n * t^2 / Bind^2.
# Hoeffding (1963, Eq. 5.7) / Serfling (1980, Theorem A) for a degree-2 U-statistic instead give
#   -2*floor(n/2) * t^2 / Bind^2.
# Example below uses the proof's own delta allocation: Step 1 contributes delta/3 and each
# Step-3 term is claimed to contribute delta/3, for a total claimed failure bound of delta.
import math
n = 3
delta = 0.05
Bind = 1.0
t_switch = Bind * math.sqrt(math.log(6.0 / delta) / n)
claimed_switch_term = 2.0 * math.exp(-n * t_switch**2 / Bind**2)
floor_term = 2.0 * math.exp(-2.0 * (n // 2) * t_switch**2 / Bind**2)
claimed_total = delta
proven_total_with_cited_bound = delta / 3.0 + delta / 3.0 + floor_term
print(f"n = {n}, delta = {delta}, Bind = {Bind}")
print(f"t_switch = {t_switch:.6f}")
print(f"2*floor(n/2) = {2 * (n // 2)}  (proof uses n = {n})")
print(f"claimed switched term delta/3 = {delta/3.0:.6f}")
print(f"Line B.15 exponent term 2*exp(-n*t^2/Bind^2) = {claimed_switch_term:.6f}")
print(f"cited Hoeffding term 2*exp(-2*floor(n/2)*t^2/Bind^2) = {floor_term:.6f}")
print(f"total failure bound proven with cited inequality = {proven_total_with_cited_bound:.6f}")
print(f"claimed total = {claimed_total}")
assert floor_term > delta / 3.0
assert proven_total_with_cited_bound > claimed_total
"""

# ---------------- Ticket 3: RKHS strict inequality ----------------
s3 = """# Standalone verification of the RKHS constraint inconsistency.
# Eq. (7.6)-(7.7) include boundary models alpha'KD*alpha <= rk.
# Eq. (7.9) imposes the strict constraint alpha'KD*alpha < rk.
# One-dimensional instance of the Eq. (7.8) quadratic form: KD = [[1]], rk = 1,
# objective (alpha - 2)^2, i.e. ||y - mu - Korig*alpha||^2 with Korig = [[1]] and y-mu = 2.
KD = 1.0
rk = 1.0
alpha_boundary = 1.0
lhs_boundary = alpha_boundary**2 * KD
in_definition_Eq76 = lhs_boundary <= rk
in_Eq79_open_problem = lhs_boundary < rk
obj_boundary = (alpha_boundary - 2.0) ** 2
print(f"KD = {KD}, rk = {rk}, boundary alpha = {alpha_boundary}")
print(f"alpha'KD*alpha at boundary = {lhs_boundary}")
print(f"included by Eq. (7.6) closed constraint alpha'KD*alpha <= rk: {in_definition_Eq76}")
print(f"included by Eq. (7.9) strict constraint alpha'KD*alpha < rk: {in_Eq79_open_problem}")
print(f"objective at boundary = {obj_boundary}")
for m in (2, 10, 100, 1000):
    a = 1.0 - 1.0 / m
    print(f"alpha = 1-1/{m} = {a}: objective = {(a-2.0)**2:.6f} (> 1, approaching 1)")
print("infimum over the open set is 1 but is not attained inside it")
assert in_definition_Eq76 and not in_Eq79_open_problem
assert obj_boundary == 1.0
assert all((1.0 - 1.0/m - 2.0)**2 > 1.0 for m in (2, 10, 100, 1000))
"""

# ---------------- Ticket 4: Lemma 24 ----------------
s4 = """# Standalone verification of Lemma 24 (Appendix B.2) as stated for arbitrary real constants.
# Hardcoded instance satisfying every hypothesis printed in the lemma:
#   |Z-muZ| <= kZ, |X-muX| <= kX, 0 < borig <= X,muX, Z,muZ <= Bswitch.
borig = 1.0
Bswitch = 10.0
kX = 9.0
kZ = 9.0
X = 10.0
muX = 1.0
Z = -91.0
muZ = -100.0
qratio = Bswitch / borig - (Bswitch - kZ) / (borig + kX)
ratio_difference = abs(Z / X - muZ / muX)
print(f"borig={borig}, Bswitch={Bswitch}, kX={kX}, kZ={kZ}")
print(f"X={X}, muX={muX}, |X-muX|={abs(X-muX)}")
print(f"Z={Z}, muZ={muZ}, |Z-muZ|={abs(Z-muZ)}")
print(f"qratio(kZ,kX) = {qratio}")
print(f"|Z/X - muZ/muX| = |{Z/X} - ({muZ/muX})| = {ratio_difference}")
print(f"ratio difference exceeds qratio: {ratio_difference > qratio}")
assert abs(Z - muZ) <= kZ and abs(X - muX) <= kX
assert 0 < borig <= X and borig <= muX and Z <= Bswitch and muZ <= Bswitch
assert ratio_difference > qratio
"""

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Lemma 18 RKHS loss bound has the wrong sign on mu in the upper-endpoint term",
        "headline": "A stated worst-case loss bound for kernel models can be too small when the average outcome is negative",
        "impact_tier": "major",
        "summary": "Section 7.4.2 (Lemma 18) claims that the RKHS model class satisfies the bounded-loss assumption with an explicit constant Bind. The second term of that constant uses (largest outcome + (mu + sqrt(rD*rk)))^2. But an RKHS model in the class can output as little as mu - sqrt(rD*rk), so the worst loss at the largest outcome uses (largest outcome - mu + sqrt(rD*rk))^2, with the opposite sign on mu. When mu is negative the printed bound can be below the actual loss, so it is not a valid upper bound. For example, with mu = -0.5, outcomes in [-1, 1] and sqrt(rD*rk) = 0, the printed Bind is 0.25 while the constant model predicting -0.5 loses 2.25 at outcome 1. For mu at least 0 the printed term is conservative, which is why positive-outcome uses are unaffected, but the lemma as stated is false in general and any finite-sample bound fed an understated Bind is anti-conservative.",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("Lemma 18 (Loss upper bound for regression in a RKHS) Assume that Y is bounded within", "Section 7.4.2, Lemma 18 statement"),
            anchor("y∈Y (y) + (μ + √rDrk)", "Section 7.4.2, Lemma 18 Bind formula, second (largest-outcome) term"),
            anchor("Thus, for regression models in a RKHS, we can satisfy Assumption 1 for all models in", "Section 7.4.2, Lemma 18 conclusion"),
            anchor(". The smallest possible model output will similarly be lower bounded by", "Appendix C.8, proof of Lemma 18", "appendix"),
        ],
        "math_or_logic_trace": "1) By construction an RKHS model is f(x) = mu + v(x)'alpha with alpha'KD*alpha <= rk and v(x)'KD^{-1}v(x) <= rD, so by Cauchy-Schwarz in the KD inner product the output lies in [mu - S, mu + S] where S = sqrt(rD*rk). 2) The worst squared loss over outcomes in [y_min, y_max] and outputs in that interval is max{(y_min-(mu+S))^2, (y_max-(mu-S))^2}; the second term is (y_max - mu + S)^2. 3) Lemma 18 instead prints (y_max + (mu+S))^2 = (y_max + mu + S)^2, i.e. it negates mu as well as S in the lower output endpoint; Appendix C.8 makes the same sign slip when it states the smallest output bound. 4) Counterexample: mu = -0.5, S = 0 (rk = 0), Y in [-1,1]. Printed Bind = max{(-1+0.5)^2, (1-0.5)^2} = 0.25. The model is forced to predict mu = -0.5, and at y = 1 its loss is (1+0.5)^2 = 2.25 > 0.25. 5) Hence the printed constant does not upper-bound individual losses, so Assumption 1 is not established by this lemma for negative mu, and downstream bounds using this Bind (Qout/Qin-type terms) can be too narrow.",
        "verification_script": s1,
        "verification_stdout": run(s1),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Theorem 4 proof uses exponent n instead of 2*floor(n/2) in the U-statistic Hoeffding bound",
        "headline": "For odd sample sizes, a probability bound is quoted a little stronger than its cited source gives",
        "impact_tier": "minor",
        "summary": "In Appendix B.3 (Line B.15), the proof of Theorem 4 bounds the deviation of the switched-loss estimator, a degree-2 U-statistic, with an exponent proportional to n. The Hoeffding result it cites (Hoeffding 1963 Eq. 5.7; Serfling 1980 Theorem A) gives the exponent with 2*floor(n/2) in place of n. The two agree for even n but differ for odd n, where the cited bound is weaker by one factor. With the proof's own numbers at n = 3 and delta = 0.05, the claimed switched-loss term is delta/3 = 0.0167 while the cited inequality only yields 0.0822, so the total failure bound actually proven is about 0.116 rather than the stated 0.05. The same exponent is used again in the uniform switched-loss bound in Appendix B.5.4. This is a proof-constant gap for odd sample sizes only; the actual probabilities may still satisfy the stated bound by a sharper argument, and the empirical bootstrap intervals do not use these constants.",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("In Line B.15, above, recall that ˆeorig(f+,ε) and ˆeswitch(f+,ε) are both U-statistics. Note", "Appendix B.3.3, proof of Theorem 4", "appendix"),
            anchor("This allows us to apply Eq 5.7 of Hoeffding, 1963 (see also Eq 1 on page 201 of Serfling,", "Appendix B.3.3, citation for Line B.15", "appendix"),
            anchor("from Hoeffding’s bound", "Appendix B.3, Line B.15 right-hand side", "appendix"),
            anchor("In Line B.34, above, we apply Eq 5.7 of Hoeffding, 1963 (see also Eq 1 on page 201 of", "Appendix B.5.4, uniform switched-loss bound", "appendix"),
        ],
        "math_or_logic_trace": "1) The proof sets the switched-loss threshold t = Bind*sqrt(log(6/delta)/n) and in Line B.15 evaluates its probability by 2*exp(-n*t^2/Bind^2) = 2*exp(-log(6/delta)) = delta/3. 2) For a degree-2 U-statistic, Hoeffding Eq. 5.7 (as in Serfling Theorem A) states P(|U-theta| > t) <= 2*exp(-2*floor(n/2)*t^2/(range)^2). 3) For even n, 2*floor(n/2) = n and the proof's arithmetic is correct; for odd n, 2*floor(n/2) = n-1, so the cited bound gives 2*exp(-(n-1)*log(6/delta)/n) = 2*(delta/6)^((n-1)/n) > delta/3. 4) Numerically, n = 3, delta = 0.05: cited term = 0.0822 versus claimed 0.0167; adding the delta/3 from Step 1 and the correctly computed original-loss term delta/3 gives a proven total of 0.1156 > 0.05. 5) Therefore, for odd n the stated delta-level guarantee of Theorems 4 (and the analogous uniform bound behind Theorem 5) is not established by the cited inequality, although the statement itself might be recoverable with a sharper argument.",
        "verification_script": s2,
        "verification_stdout": run(s2),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Equation 7.9 imposes a strict RKHS constraint that excludes boundary models in Equation 7.6",
        "headline": "A kernel-model constraint in one equation excludes boundary models that the class definition includes",
        "impact_tier": "minor",
        "summary": "Section 7.4 defines the RKHS class by the closed constraint that the model's RKHS norm is at most rk, and Equation 7.7 defines that quantity as alpha'KD*alpha, so models with alpha'KD*alpha exactly equal to rk are included. The equivalent minimization problem in Equations 7.8-7.9, however, imposes the strict constraint alpha'KD*alpha < rk. Boundary models are precisely where a regularized optimum (and often an extreme MCR model) typically lies, and over the open set the problem may have an infimum but no minimizer, while the binary-search lemmas require an actual minimizer. The infimum value is unchanged by continuity, so this is a formulation inconsistency - Equation 7.9 should use at most rk - rather than a change to the optimal value.",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "anchors": [
            anchor("∥fα∥k ≤rk,", "Section 7.4, Equation 7.6 definition of the RKHS class"),
            anchor("Above, the norm ∥fα∥k is defined as", "Section 7.4, text introducing Equation 7.7"),
            anchor("α′KDα < rk.", "Section 7.4.1, Equation 7.9"),
            anchor("minimizing the linear combination ξorigˆeorig(fα)+ξswitchˆeswitch(fα) over FD,rk is equivalent to the minimization problem", "Section 7.4.1, equivalence claim for Equations 7.8-7.9"),
        ],
        "math_or_logic_trace": "1) Eq. 7.6: the class is {f_alpha : ||f_alpha||_k <= rk}. Eq. 7.7 defines ||f_alpha||_k as alpha'KD*alpha, so the class includes every alpha with alpha'KD*alpha = rk. 2) Eq. 7.9 instead constrains alpha'KD*alpha < rk, a strictly smaller, open feasible set; the text nevertheless calls the two problems equivalent. 3) One-dimensional instance of the Eq. 7.8 form, KD = 1, rk = 1, objective (alpha-2)^2: the closed problem is minimized at the boundary alpha = 1 with value 1, which Eq. 7.6 includes and Eq. 7.9 excludes; over alpha < 1 the objective decreases toward 1 as alpha approaches 1 but never attains it. 4) Lemmas 9 and 13 and the Section 2 standing assumption that argmin solutions exist require an attained minimizer g, so as printed the RKHS computation problem does not always supply the object the binary search needs; with <= in place of < the two formulations coincide.",
        "verification_script": s3,
        "verification_stdout": run(s3),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Lemma 24 ratio bound is false as stated without nonnegativity of the switched losses",
        "headline": "A ratio-bound lemma is false as written without an extra nonnegativity condition",
        "impact_tier": "minor",
        "summary": "Appendix B.2 (Lemma 24) states a bound on the difference between two ratios for arbitrary real constants, assuming only that the denominators are at least a positive constant and the numerators are at most another constant. As stated it is false: with borig = 1, Bswitch = 10, error tolerances 9 and 9, denominators 10 and 1, and numerators -91 and -100 (all hypotheses satisfied), the ratio difference is 90.9 while the lemma's bound is 9.9. The proof's interval step implicitly treats the numerators as nonnegative, which is true for the paper's nonnegative losses, so the intended applications in Theorems 4 and 5 are not affected; but the lemma needs the extra condition 0 <= Z, muZ to be correct as written.",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "anchors": [
            anchor("Lemma 24 Let X, Z, μX, μZ, kX, kZ ∈R be constants satisfying |Z −μZ| ≤kZ and |X −μX| ≤", "Appendix B.2, Lemma 24 statement", "appendix"),
            anchor("Further, if there exists constants borig and Bswitch such that 0 < borig ≤X, μX and", "Appendix B.2, Lemma 24 ratio-bound hypotheses", "appendix"),
            anchor("Showing Eq B.7, let AZ = max(Z, μZ), aX = min(X, μX), dZ = |Z −μZ|, and dX =", "Appendix B.2, proof of Lemma 24", "appendix"),
        ],
        "math_or_logic_trace": "1) Lemma 24 asserts |Z/X - muZ/muX| <= qratio(kZ,kX) = Bswitch/borig - (Bswitch-kZ)/(borig+kX) whenever |Z-muZ| <= kZ, |X-muX| <= kX, 0 < borig <= X,muX and Z,muZ <= Bswitch. 2) Take borig=1, Bswitch=10, kX=kZ=9, X=10, muX=1, Z=-91, muZ=-100. All hypotheses hold (|X-muX|=9, |Z-muZ|=9, bounds satisfied), and qratio = 10 - (10-9)/(1+9) = 9.9. 3) But |Z/X - muZ/muX| = |-9.1 - (-100)| = 90.9 > 9.9, contradicting the lemma. 4) The failure is in the proof's claim that both ratios lie in the interval [min(Z,muZ)/max(X,muX), max(Z,muZ)/min(X,muX)]: with negative numerators this ordering reverses, and the width maximization that follows needs AZ-dZ >= 0. 5) Adding the condition 0 <= Z,muZ (satisfied by switched losses under the paper's nonnegative loss definition in Section 2) repairs the lemma; without it the statement is incorrect.",
        "verification_script": s4,
        "verification_stdout": run(s4),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Triaged the deterministic sample-drift flag: the 2,873 figure is the held-out COMPAS count in Section 10 while n = 400 is a Section 9.2 simulation size; these are different analyses, not attrition, and the flag is outside this theory scope, so no ticket was opened for it.",
        "Checked Table 1 row by row against Sections 6-7: the QP1QC references for linear/RKHS classes, Proposition 11 for the lower bound in the irrelevant-covariate case, and the DC-program warning for convex-loss classes are consistent with the text, apart from the Equation 7.9 strict-inequality ticket.",
        "Re-derived Proposition 19 (Section 8.1) and Monte-Carlo checked it on simulated binary-treatment data (5 large runs agreed with the printed formula value 1.7111 within Monte Carlo error); no flaw found.",
        "Numerically checked Proposition 15's empirical switched-loss formula (Eq. 7.2) against a brute-force all-pairs computation on random linear-model data; agreement to numerical precision, no flaw found.",
        "Random finite-set checks of Lemma 9 and Lemma 13 bound formulas (200 random model sets, no violations) and a Monte Carlo check of the Section 8.2/A.7 conditional weighting estimator against its analytic conditional expectation (mean 4.930 vs 4.945, standard error 0.021); no flaw found in either.",
        "Audited the remaining assigned theory: MR/MCR and Rashomon-set definitions (Sections 2-4), Theorem 4 and Theorem 6 probability allocations, Theorem 5 via Theorem 25, Proposition 7 and Corollary 27, Lemmas 10 and 14 monotonicity (exchange argument), Proposition 11's nonnegative-weight argument, Lemma 17's linear loss bound, and the Section 8.2 matching/imputation estimators; apart from the four tickets above, no other substantive flaw was verified.",
        "Ran the standalone verification script embedded in each ticket (Lemma 18 counterexample, odd-n Hoeffding exponent, RKHS boundary example, Lemma 24 counterexample) and captured their exact stdout into the submission.",
    ],
}

out = ROOT / "analysis/pkt_51744ab216d1_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print("-", t["impact_tier"], t["headline"])
