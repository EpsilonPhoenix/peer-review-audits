import json, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_7b7d3a38bc4f/data/papers/arxiv_1804_05785_6b2f48bd30")
paper = (root / "parsed/paper.md").read_text()

def q(s):
    assert s in paper, f"anchor not verbatim: {s!r}"
    return s

script_h = (root / "analysis/verify_h_set.py").read_text()
script_pt = (root / "analysis/verify_relaxed_pt.py").read_text()

stdout_h = """ell=-3 appendix_h=[4] correct_identified=[3] match=False
ell=-2 appendix_h=[3, 4] correct_identified=[2, 3] match=False
ell=0 appendix_h=[1, 2, 3] correct_identified=[1, 2, 3] match=True
ell=1 appendix_h=[1, 2] correct_identified=[1, 2] match=True"""

stdout_pt = """displayed_condition_e=0 displayed_condition_c=0 holds=True
did_with_s1=-100 true_catt=0 bias=-100"""

ticket1 = {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Appendix cohort set for the IW weights is shifted for pre-treatment periods",
    "headline": "Appendix cohort set for pre-treatment periods includes the wrong cohorts",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": (
        "In the Online Appendix definition of the interaction-weighted estimator (Step 2, "
        "no-never-treated case), the set of cohorts averaged at relative period l is written as "
        "e from 1-l to max(E)-1-l. For post-treatment periods l=0,1 in the example below this "
        "gives the right cohorts, but for pre-treatment periods l=-2,-3 it is shifted up by one: "
        "it drops the earliest cohort that actually has an estimated cohort effect at that lead "
        "and instead includes the last-treated (control) cohort, whose effect Step 1 explicitly "
        "does not estimate. As written, the appendix asymptotic result therefore targets the "
        "wrong weighted average for lead (pre-treatment) IW estimates. The main-text estimator "
        "and the hospitalization application use the correct cohorts, so the empirical findings "
        "are not affected; the error is localized to the appendix formula/proof for leads."
    ),
    "anchors": [
        {
            "exact_quote": q("$h^{\\ell}=\\{e:1-\\ell\\leq e\\leq\\max\\{E_{i}\\}-1-\\ell\\}$"),
            "location": "Online Appendix, Supplementary results related to IW estimator, Step 2 definition of h^ell",
            "source_kind": "appendix",
        },
        {
            "exact_quote": q("Y_{i,t} & =\\alpha_{i}+\\lambda_{t}+\\sum_{e\\neq\\max\\{E_{i}\\}}\\sum_{\\ell\\neq-1}\\delta_{e,\\ell}(\\mathbf{1}\\{E_{i}=e\\}\\cdot D_{i,t}^{\\ell})+\\epsilon_{i,t}"),
            "location": "Online Appendix, Supplementary results related to IW estimator, Step 1 interacted specification (control cohort excluded)",
            "source_kind": "appendix",
        },
        {
            "exact_quote": q("on observations from $t=0,\\dots,\\max\\{E_{i}\\}-1$ and $E_{i}\\neq0$."),
            "location": "Online Appendix, Supplementary results related to IW estimator, Step 1 estimation window",
            "source_kind": "appendix",
        },
    ],
    "math_or_logic_trace": (
        "Take the paper's no-never-treated hospitalized example cohorts E in {1,2,3,4}, "
        "max(E)=4, estimation window t=0,...,3. Appendix Step 2 as written gives "
        "h^{-2}={e:3<=e<=5} intersected with support = {3,4}, and h^{-3}={4}. "
        "Step 1 estimates interactions only for e != max(E)=4 on t<=3, so at l=-2 the "
        "identified cohorts are e in {1,2,3} with t=e-2 in [0,3], i.e. {2,3}; at "
        "l=-3 only {3}. The appendix set therefore omits cohort 2 at l=-2 (whose "
        "delta_{2,-2} is estimated) and includes control cohort 4, whose delta is not "
        "in the Step-1 vector at all. For l=0,1 the written set happens to match "
        "{1,2,3} and {1,2}, which is why the appendix l=0 example is unaffected. "
        "Correct lower bound for leads is -l (intersected with e>=1, e!=max), not 1-l. "
        "Verification script hardcodes support {1,2,3,4}, max=4, window t<=3 and prints "
        "appendix_h vs correct_identified for l=-3,-2,0,1."
    ),
    "verification_script": script_h,
    "verification_stdout": stdout_h,
}

ticket2 = {
    "violation_type": "identification_flaw",
    "severity": "low",
    "title": "Relaxed parallel-trends condition uses period 0 instead of the chosen pre-period",
    "headline": "Relaxed parallel-trends condition uses the wrong baseline period",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": (
        "In the discussion of how to choose the pre-period and control cohorts for the "
        "difference-in-differences estimator of a cohort effect, the text says any pre-period "
        "s<e may be chosen and that this relaxes parallel trends to equality of the change "
        "from period 0 to the outcome period. That displayed condition is not sufficient for "
        "a DID that uses an arbitrary pre-period s: what is needed is equality of baseline "
        "trends from s to the outcome period. The period-0 condition works only if s=0 is "
        "specifically chosen, which the text does not state. This does not affect the paper's "
        "main IW estimator, which is proved under the full parallel-trends assumption for all "
        "period pairs; it is a localized error in the stated sufficient condition for the "
        "relaxed version."
    ),
    "anchors": [
        {
            "exact_quote": q("is likely to hold, we can choose any pre-period $s<e$ and include"),
            "location": "Difference-in-differences estimator for CATT_{e,l} section, choice of pre-period and control cohorts",
            "source_kind": "text",
        },
        {
            "exact_quote": q("the parallel trends assumption to be just $E[Y_{i,e+\\ell}^{\\infty}-Y_{i,0}^{\\infty}\\vert E_{i}=e]=E[Y_{i,e+\\ell}^{\\infty}-Y_{i,0}^{\\infty}\\vert E_{i}>e+\\ell]$."),
            "location": "Difference-in-differences estimator for CATT_{e,l} section, relaxed parallel-trends display",
            "source_kind": "text",
        },
    ],
    "math_or_logic_trace": (
        "DID with pre-period s identifies CATT_{e,l} iff "
        "E[Y_{e+l}^inf-Y_s^inf|E=e]=E[Y_{e+l}^inf-Y_s^inf|E in C] (plus no anticipation), "
        "not the same equality with Y_0^inf unless s=0. Counterexample hardcoded in the "
        "script: e=2, l=0, s=1, control c=3. Baseline means cohort e: t0=0,t1=100,t2=0; "
        "control: 0,0,0. Displayed period-0 condition: 0-0=0 vs 0-0=0, holds. DID trend "
        "from s=1: (0-100)-(0-0)=-100, so with true CATT_{2,0}=0 the DID is biased by -100. "
        "Hence the displayed condition alone does not justify the DID for arbitrary s<e."
    ),
    "verification_script": script_pt,
    "verification_stdout": stdout_pt,
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Simulated balanced panels (cohorts {1,2,3,4} with last-treated control and t>=max dropped; cohorts {1,2,3,never-treated} with never-treated control) and verified the saturated-regression coefficients delta_hat_{e,l} exactly equal the claimed DID estimators with pre-period s=e-1 (max abs difference ~1e-14), including lead cells l=-2,-3.",
        "Verified the same equivalence when an always-treated cohort 0 is dropped from the estimation sample (as the appendix Step 1 specifies, E_i != 0), and confirmed that keeping cohort-0 units without interactions would break it, so the drop-cohort reading is the operative one.",
        "Re-derived the DID-to-CATT proof: no-anticipation step is valid for s<e and control cohorts c>e+l, and the parallel-trends step then cancels baseline trends; checked the appendix asymptotic variance/covariance of cohort-share weights against multinomial algebra (Var = E[eta^2|h]/Pr(h), Cov = -beta_e*beta_e'/Pr(h)) and found them correct.",
        "Checked the appendix IW estimand for l=0 (h^0={1,2} when E in {0,1,2,3}, T=3) and the main-text weights Pr(E_i=e | E_i in [-l,T-l]) for post-treatment periods; found the appendix h^l formula shifted only for leads (ticket 1) and the relaxed-trends display using period 0 (ticket 2).",
        "Checked covariate plug-in discussion (inverse-propensity, outcome-regression and doubly-robust CATT estimators in the Callaway-SantAnna/Sant'Anna-Zhao style) and the comparison to Callaway-SantAnna: with never-treated controls and no covariates the cohort DID coincides with the corresponding Callaway-SantAnna group-time DID; no asymptotic-normality claim for the covariate case is made in the appendix proof.",
        "Reviewed forensics.json (0 deterministic flags) and confirmed no replication files are present in the workspace, so Table 2/figure numbers could not be re-run from files; within this packet's scope (claim C3, IW estimator theory) the audit therefore rested on algebraic re-derivation and independent simulations with hardcoded cohort configurations.",
    ],
}

out = root / "analysis/pkt_7e9e041150fa_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n")
print("wrote", out)
