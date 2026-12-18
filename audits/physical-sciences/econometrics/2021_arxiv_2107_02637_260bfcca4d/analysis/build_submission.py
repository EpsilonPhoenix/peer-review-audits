import json, subprocess, pathlib
root = pathlib.Path('/tmp/apr-swarm-work/paper_f26a07765ed8/data/papers/arxiv_2107_02637_260bfcca4d')
script = (root/'analysis/selection_counterexample.py').read_text()
stdout = subprocess.run(['python3', str(root/'analysis/selection_counterexample.py')], capture_output=True, text=True, check=True).stdout

ticket = {
  "violation_type": "math_derivation_error",
  "severity": "low",
  "title": "Strong parallel trends does not make the local selection terms zero",
  "headline": "Stronger assumptions do not make that bias term zero",
  "impact_tier": "minor",
  "claim_ids": ["C4"],
  "direction": "weakens",
  "summary": "The TWFE theorem says that under strong parallel trends the selection-bias terms in the causal-response and scaled 2x2 decompositions become zero. As those terms are defined in the theorem, that is not generally true: a concrete example satisfying both ordinary and strong parallel trends has a nonzero local selection term, and the local causal response differs from the global causal response by exactly that amount. The final decomposition written with the global causal response still holds, because the global response equals the local response plus the selection term; what is misstated is the claim that the selection term itself vanishes.",
  "anchors": [
    {
      "exact_quote": "then the selection bias terms from Part (a) and Part (d) become zero",
      "location": "Theorem thm:twfe-pt, closing paragraph after parts (a)-(d), in the section \"What Parameter Does TWFE Estimate?\"",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "\\underbrace{\\frac{\\partial \\LATT(l|h)}{\\partial h}\\Big|_{h=l}}_{selection bias}",
      "location": "Theorem thm:twfe-pt, part (a) Causal Response Decomposition",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "\\E[Y_{t=2}(d) - Y_{t=1}(0)|D>0] = \\E[Y_{t=2}(d) - Y_{t=1}(0) | D=d].",
      "location": "Strong Parallel Trends assumption (strong parallel trends)",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    },
    {
      "exact_quote": "one needs to replace $\\LACRT(l|l)$ with $\\ACRT(l)$ in Part (a)",
      "location": "Theorem thm:twfe-pt, closing paragraph after parts (a)-(d), in the section \"What Parameter Does TWFE Estimate?\"",
      "source_kind": "text",
      "file_path": "parsed/paper.md"
    }
  ],
  "math_or_logic_trace": "Construction: let treated dose H be Uniform(1/5,1) (an atom at 0 does not affect the calculations), set Y_1(0)=0, and for dose group h let the mean of Y_2(d) be phi(d,h)=d+(h-d)*d*u(h) with u(h)=cos(2*pi*(h-1/5)/(4/5)). Then phi(0,h)=0 for every h, so every group's untreated trend is 0 and ordinary parallel trends holds. Also int u = int h*u = 0 over [1/5,1], so E[(H-d)u(H)]=0 for all d; hence E[Y_2(d)-Y_1(0)|D>0]=d=phi(d,d)=E[Y_2(d)-Y_1(0)|D=d] for every treated d, and both sides are 0 at d=0. Thus strong parallel trends as stated in the paper also holds. Now LATT(l|h)=phi(l,h)-phi(0,h)=phi(l,h). At l=0.3, the part (a) selection term d/dh LATT(l|h) at h=l equals l*u(l)=0.3*cos(pi/4)=3*sqrt(2)/20=0.21213, not zero. The local causal response is d/dx phi(x,l) at x=l = 1-l*u(l)=0.78787, their sum is 1, and the global ACRT(l) (derivative of E[phi(d,H)|D>0]=d) is also 1. So ACRT = LACRT + selection, with selection nonzero and LACRT != ACRT. For part (d) at l=0.3, h=0.5, the selection term (LATT(l|h)-LATT(l|l))/(h-l) = l*u(h) = -0.21213, also nonzero. Therefore the literal claim that both selection-bias terms become zero under strong parallel trends is false; only the sum identity (global response = local response + selection) makes the rewritten ACRT decomposition correct. This does not overturn the paper's main TWFE weighting conclusions, hence minor impact.",
  "verification_script": script,
  "verification_stdout": stdout,
  "related_flag_ids": []
}

submission = {
  "new_tickets": [ticket],
  "clean_audit_summary": None,
  "checks_performed": [
    "Read claims.json, forensics.json (0 deterministic flags), and the section 'What Parameter Does TWFE Estimate?' including Theorem thm:twfe-pt parts (a)-(d), the binarized Wald representation, and the surrounding weight discussion. No replication files and no extracted tables were present in the workspace.",
    "Independently derived the four weight systems from beta=Cov(D,Delta Y)/Var(D) and checked them numerically on a distribution satisfying the stated assumptions (30% mass at dose 0, treated dose Uniform[0.2,1], mean dose 0.42): levels weights plus the zero-dose weight sum to 0 and switch sign at the mean; scaled-level weights sum to 1 (1.000000) with the same sign switch; causal-response treated integral 0.7769 plus jump weight 0.2231 sums to 1 with nonnegative treated weights; scaled 2x2 treated-pair weight 0.2314 plus zero-pair weight 0.7686 sums to 1. All four decompositions reproduced Cov/Var to numerical precision in that example.",
    "Checked the binarized Wald representation (Equation eq:twfe-binarized and its footnote weights) algebraically and numerically: with distinct above/below-mean normalizations (conditional mean distances 0.290 and 0.299 in the test example) it reproduced Cov(D,Delta Y)/Var(D) exactly (difference below 1e-12), using E[D-E[D]]=0. Under the continuous-treatment assumption there is no atom at the mean dose (the only atom is at 0 and the mean is positive), so the < versus <= conditioning in the footnote does not affect the representation there.",
    "Checked nearby application arithmetic for the binarized representation: 0.60/0.53=1.132, consistent with the reported TWFE coefficient 1.14 after rounding of the two inputs; rescaling dose by 100 gives 1.14/100=0.0114 as stated; the quoted Acemoglu-Finkelstein calculation 1.129*0.38=0.429 is consistent with 'about 0.42'.",
    "Constructed an explicit example satisfying both ordinary parallel trends and strong parallel trends as stated in the paper (treated dose Uniform[1/5,1], group-specific dose-response phi(d,h)=d+(h-d)*d*cos(2*pi*(h-1/5)/(4/5))) and computed the part (a) and part (d) selection terms with a standalone SymPy script: at l=0.3 the part (a) selection term is 0.21213 (LACRT=0.78787, ACRT=1), and at l=0.3,h=0.5 the part (d) selection term is -0.21213. This is the basis for the ticket above; the final ACRT-based decomposition itself was confirmed correct in the example."
  ]
}

out = root/'analysis/pkt_589a2a37d80d_submission.json'
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out}")
print(stdout)
