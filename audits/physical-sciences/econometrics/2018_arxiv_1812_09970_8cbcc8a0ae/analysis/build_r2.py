import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_25fb763c5313/data/papers/arxiv_1812_09970_8cbcc8a0ae")
text = (root/"parsed/paper.md").read_text()
lines = text.splitlines()
def L(n):
    s = lines[n-1].strip()
    assert s and s in text, n
    return s
def frag(s):
    assert s in text, s[:80]
    return s
def A(quote, location, kind):
    assert quote in text, quote[:100]
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

decisions = [
 {
  "ticket_id": "tkt_496a34ccb63f",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Independently verified in the Table 4 caption and headings and in parsed/tables/table_4.json. The caption orders the blocks Placebo, Jackknife, Bootstrap, while the printed headings order them Bootstrap, Jackknife, Placebo. The single-treated-unit rows fill only the last block, and the caption itself says bootstrap (and jackknife) are not reported for N_tr=1, so the filled last block must be Placebo, matching the headings and contradicting the caption sentences. No footnote or appendix resolves the swap; a reader following the caption reverses bootstrap and placebo attributions throughout (e.g. Education DID 0.30 in the first block and 0.94 in the last).",
  "anchors": [
    A(L(1961), "Table 4 caption, first sentence on column order", "table"),
    A(L(1963), "Table 4 caption, sentence on the last column block", "table"),
    A(L(1970), "Table 4 printed column headings", "table"),
    A(L(1967).split(" We do not report jackknife coverage rates for SC")[0], "Table 4 caption, note on unreported methods for a single treated unit", "table"),
    A(L(1980), "Table 4, single-treated-unit row (only the last block filled)", "table"),
  ],
  "verification_command": None,
 },
 {
  "ticket_id": "tkt_dce208162579",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Independently recomputed the binomial tests from the reviewer's hardcoded Table 4 cells (400 replications, nominal 0.95). Even using the rounding-compatible count closest to nominal, SDID Urate jackknife 0.86 (p about 5e-11), Urate placebo 0.88 (p about 1e-7), Hours jackknife 0.89 (p about 3e-6) and Penn World Table Education placebo 0.99 (p about 1.2e-4) are all below the Bonferroni threshold 0.05/38=0.00132 for the 38 reported SDID cells. The text's blanket statements that bootstrap yields nearly nominal coverage and that placebo/jackknife are close to nominal, with only a Gaussian/homoskedastic caveat for the placebo estimator, contain no setting-specific qualification for these cells. The flaw is therefore confirmed as an overstatement, not a rounding artifact.",
  "anchors": [
    A(L(856), "Large-Sample Inference, discussion of Table 4 (bootstrap claim)", "text"),
    A(L(857), "Large-Sample Inference, discussion of Table 4 (placebo/jackknife claim)", "text"),
    A(L(1968), "Table 4 caption, replication count", "table"),
    A(L(1977), "Table 4, Hours row (SDID jackknife 0.89, placebo 0.91)", "table"),
    A(L(1978), "Table 4, Urate row (SDID jackknife 0.86, placebo 0.88)", "table"),
    A(L(1985), "Table 4, Education row (SDID placebo 0.99 in the last block)", "table"),
  ],
  "verification_command": None,
 },
 {
  "ticket_id": "tkt_7b80a18c7c7f",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Verified the algebra against the main theorem, the implemented choice in Algorithm 1, and the appendix restatements. The theorem needs (N_tr*T_post)^{1/2} log(N_c) to be o(zeta^2), i.e. zeta^2/[(N_tr*T_post)^{1/2} log(N_c)] to diverge. Substituting the implemented zeta=(N_tr*T_post)^{1/4} sigma-hat collapses that ratio to sigma-hat^2/log(N_c). With the error scale normalised as in the proof (eigenvalues bounded and bounded away from zero; the corollary proof takes sigma=1 after absorbing bounded powers of Sigma), sigma-hat^2 is O_p(1), so the ratio tends to 0 (e.g. 2/log(40)=0.54 and falling) rather than diverging. I checked the appendix defense: it says refinements from a nontrivial spectral gap will not be explored, notes only that this might justify weak regularization in gap models, and then restates the lower bound zeta >> m1^{1/2} log^{1/2}. That caveat is not part of the main theorem's assumptions and does not make the implemented formula satisfy the stated theorem. The scoped claim stands: as stated, the theorem covers a larger penalty sequence than Algorithm 1 implements.",
  "anchors": [
    A(L(731), "Asymptotic Properties, main theorem hypothesis on zeta (first factor)", "text"),
    A(L(732), "Asymptotic Properties, main theorem growth condition on zeta", "text"),
    A(frag(r"&\zeta= (N_\ttt T_\post)^{1/4} \ \hat \sigma"), "Implementing SDID, implemented choice of zeta", "text"),
    A(L(171), "Algorithm 1, step computing zeta from the implemented formula", "text"),
    A(frag("to match the size of a typical one-period outcome change"), "Implementing SDID, interpretation of sigma-hat", "text"),
    A(L(1690), "Appendix proof of corollary, spectral-gap refinement not explored", "appendix"),
    A(L(1697), "Appendix proof of corollary, restated lower bound on zeta", "appendix"),
  ],
  "verification_command": None,
 },
 {
  "ticket_id": "tkt_2976cbc56387",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Independently recomputed the one-pre/one-post example. The time-weight loss sums over all N_c control units, so its expected noise term is N_c times lambda-star' Sigma lambda-star for the signed vector [lambda_pre;-lambda_post]. The main-text printed term ||tildeSigma lambda||^2 equals lambda-star' Sigma^2 lambda-star with no N_c factor because tildeSigma=D Sigma D. With Sigma=[[2,0.5],[0.5,1]] and N_c=40: printed term at pre-weight 0 is 1.25 versus correct expected total 40; printed minimiser 0.353 versus correct shrinkage target psi=0.25. The appendix condensed-form oracle time weights use the correct N_0*||Sigma^{1/2}(lambda-psi)||^2 form, confirming this is a localised main-text mischaracterisation and not a defence of the printed formula.",
  "anchors": [
    A(frag(r"\ell_{time}(\lambda_0, \lambda) = \sum_{i=1}^{N_\ccc}"), "Implementing SDID, definition of the time-weight loss (sum over control units)", "text"),
    A(frag(r"+ \Norm{\tilde\Sigma \lambda}_2^2,"), "Oracle and Adaptive Synthetic Control Weights, printed oracle time-weight characterisation", "text"),
    A(frag(r"\tilde\Sigma=\begin{pmatrix}\ \Sigma_{\pre,\pre} & -\Sigma_{\pre,\post}"), "Oracle and Adaptive Synthetic Control Weights, definition of tildeSigma", "text"),
    A(L(1174), "Formal Results appendix, condensed-form oracle time weights (correct form used in the proof)", "appendix"),
  ],
  "verification_command": None,
 },
 {
  "ticket_id": "tkt_9c365c2088f8",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Independently rebuilt the small design matrices. Algorithm 3 sums over remaining units j while multiplying tau by W_it for the fixed left-out unit i. For a treated left-out unit that column is the post indicator, spanned by the post-period time effects; for a control left-out unit it is identically zero. In a 3-unit/4-period design the printed tau column adds no rank (rank stays 6) in either case, whereas the intended W_jt interaction raises rank to 7. The main SDID regression and the jackknife proof's leave-one-out Delta_i formulas use the intended unit-specific regressor, which confirms the printed algorithm is erroneous as written (a minor, localised flaw) rather than defining the claimed leave-one-out estimates.",
  "anchors": [
    A(L(779), "Large-Sample Inference, Algorithm 3 (jackknife), leave-one-out objective as printed", "text"),
    A(L(177), "Algorithm 1 / main SDID regression (each unit paired with its own treatment status)", "text"),
    A(L(1728), "Appendix proof of jackknife theorem, unit-specific leave-one-out formula (intended quantity)", "appendix"),
  ],
  "verification_command": None,
 },
]

out = {
 "ticket_decisions": decisions,
 "new_meta_tickets": [],
 "notes": "Checked the Formal Results, Weighted Double-Differencing, Oracle/Adaptive Weights, Asymptotic Properties and Large-Sample Inference sections in full, including footnotes, the appendix proof sketch/details and jackknife proof, Table 4 in parsed/paper.md and parsed/tables/table_4.json, claims.json and forensics.json (0 flags, no replication files). All five R1 tickets were independently verified; no footnote, appendix or related-work passage supplies a valid defence that overturns any of them. No additional major flaw meeting the meta-ticket threshold was found that the reviewer completely missed, so new_meta_tickets is empty."
}
p = root/"analysis/pkt_19f488acbccd_submission.json"
p.write_text(json.dumps(out, indent=2))
print(p)
print(json.dumps(out)[:500])
