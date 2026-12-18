import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_e188b9b3fea0/data/papers/10_18653_v1_d19_1002_3d54faeb57")
paper = (root / "parsed/paper.md").read_text()

def anchor(quote, location, kind="text"):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def run(script_path):
    script = (root / script_path).read_text()
    out = subprocess.run(["python3", str(root / script_path)], capture_output=True, text=True, check=True).stdout
    return script, out.strip()

script_a, stdout_a = run("analysis/check_ticketA.py")
script_c, stdout_c = run("analysis/check_ticketC.py")

ticket_a = {
    "violation_type": "non_significant_spin",
    "severity": "high",
    "title": "Dataset usefulness and diagnostic rankings rest on sub-noise single-run gaps",
    "headline": "Tiny score gaps are treated as clear rankings, yet the paper's own two base runs differ by more",
    "impact_tier": "major",
    "claim_ids": ["C1", "C3"],
    "direction": "weakens",
    "summary": (
        "Section 3.2 declares three datasets useless for testing attention because learned attention barely beats a frozen uniform baseline, "
        "and Section 3.4 calls the ordering base-LSTM weights > MLP-learned weights > uniform weights consistent across datasets. "
        "Those conclusions are drawn from single reported scores with no repeat runs, confidence intervals, or significance tests for Tables 2 and 3. "
        "The gaps are smaller than the run-to-run variation visible in the paper itself: in Table 2 the reproduced-minus-uniform gap is 0.009 for SST, "
        "while the same table's reported and reproduced base scores for SST differ by 0.021 (and the uniform score actually exceeds the reported base score by 0.012). "
        "For IMDb the reproduced gap is 0.023, about the same as its 0.022 reported-versus-reproduced difference, so the gap is 0.001 against the reported column. "
        "In Table 3 the SST margins are 0.007 and 0.005, and the Anemia base-versus-trained margin is 0.011, again below the corresponding Table 2 cross-run differences (0.021 and 0.018). "
        "The paper's own Section 3.3 shows it considers seed-to-seed variation essential background, yet no equivalent repeats are reported for the F1 tables on which these rankings rest, so the SST/Anemia parts of the claims are not established beyond noise."
    ),
    "anchors": [
        anchor("appears to offer little to no improvement whatsoever. We conclude that these datasets, notably AG", "Section 3.2, discussion of Table 2"),
        anchor("using pre-trained LSTM attention weights is better than letting the MLP learn them on its own,", "Section 3.4, discussion of Table 3"),
        anchor("do this by repeating their analysis on eight models trained from the main setup using different initialization random seeds. The variance introduced", "Section 3.3, seed-variance analysis"),
        anchor("to a satisfactory degree (see middle columns of Table 2). We refer to this architecture as the main", "Section 3.1, reproduction of Jain and Wallace results"),
    ],
    "math_or_logic_trace": (
        "1) Table 2 gaps (reproduced base minus uniform): AgNews 0.004, 20News 0.008, SST 0.009, IMDb 0.023, Anemia 0.039, Diabetes 0.069. "
        "Section 3.2 uses the three smallest to declare datasets not useful and keeps SST as borderline. "
        "2) The same setup run twice (Jain and Wallace reported vs authors' reproduction) differs by Diabetes 0.015, Anemia 0.018, IMDb 0.022, SST 0.021, AgNews 0.004, 20News 0.002. "
        "Hence the SST gap (0.009) is less than half the demonstrated cross-run swing (0.021), reported-minus-uniform for SST is -0.012, and the IMDb classification flips between +0.023 (reproduced) and +0.001 (reported). "
        "3) Table 3 margins: SST BASE-TRAINED 0.007, TRAINED-UNIFORM 0.005, BASE-guided MLP minus LSTM-uniform 0.002; Anemia BASE-TRAINED 0.011 < cross-run 0.018. "
        "4) Seeds are reported only for the Section 3.3 attention-variance analysis (8 seeds); Tables 2 and 3 report one score per cell with no variance estimate. "
        "Therefore the ordering and dataset-usefulness conclusions for SST (and the Anemia base-vs-trained step) are within the paper's own demonstrated run-to-run noise scale. "
        "Large gaps (e.g. Diabetes Table 3 uniform 0.404 vs base 0.753; adversary gaps in Table 3) are unaffected, so this weakens rather than overturns the main claims."
    ),
    "verification_script": script_a,
    "verification_stdout": stdout_a,
    "related_flag_ids": [],
}

ticket_b = {
    "violation_type": "identification_flaw",
    "severity": "medium",
    "title": "Diagnostic MLP can receive neighbour context through the imposed base-LSTM weights",
    "headline": "The supposedly context-free check can still receive context through the weights it is fed",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": (
        "The Section 3.4 diagnostic is presented as a clean test in which the trained parts of the simpler model cannot see neighbouring tokens, "
        "and the fact that base-LSTM weights help that model is taken to show the weights encode token importance that is not model-dependent. "
        "That identification does not hold for the base-LSTM guide: those weights are produced by the base model's bidirectional LSTM attention layer, "
        "whose hidden state at each token summarises surrounding context, and one imposed weight per token is then fed to the diagnostic model. "
        "Neighbour information can therefore enter the supposedly non-contextual model through the weight channel, so beating uniform weights and a token-level MLP that must learn its own weights may partly reflect smuggled contextual information rather than purely context-free token importance. "
        "This does not by itself invalidate the separate base-versus-adversary comparison in Table 3, because adversary weights are also produced by a contextual LSTM model; it undermines the specific interpretation that the weights' usefulness is shown to be independent of LSTM context and not model-dependent."
    ),
    "anchors": [
        anchor("no access to neighboring tokens of the instance.", "Section 3.4, diagnostic setup"),
        anchor("We use a single-layer bidirectional LSTM with", "Section 3.1, experimental setup"),
        anchor("tanh activation, followed by an additive attention", "Section 3.1, experimental setup"),
        anchor("LSTM, where we take the weights learned by the", "Section 3.4, guide weights definition"),
        anchor("base LSTM model\u2019s attention layer; and Adversary, based on distributions found adversarially", "Section 3.4, guide weights definition"),
        anchor("token-level models that have no access to contextual information find them useful, indicating that", "Section 3.4, interpretation of Table 3"),
        anchor("which is not model-dependent.", "Section 3.4, interpretation of Table 3"),
    ],
    "math_or_logic_trace": (
        "Step 1: The base model is a single-layer bidirectional LSTM followed by additive attention (Section 3.1), so the attention weight at token t is a function of the bidirectional hidden state at t, which by construction incorporates tokens before and after t. "
        "Step 2: Section 3.4 imposes those base-LSTM weights, one scalar per token, on the diagnostic MLP during training and testing, and describes the setting as one where the trained parts have no access to neighbouring tokens. "
        "Step 3: 'Trained parts have no access' does not imply the diagnostic input representation has no access: the imposed per-token scalars are themselves computed from neighbouring tokens, opening a contextual channel into the MLP. "
        "Step 4: The comparisons against uniform weights (no channel) and MLP-learned token-level weights (channel computed without LSTM context) therefore confound (a) better context-free token scoring with (b) contextual information carried by base-LSTM weights. "
        "Step 5: The conclusion that the weights encode importance 'which is not model-dependent' (and, in the extracted claim, not dependent on LSTM context) is consequently not identified by this design; a context-free control (e.g. weights computed from the token alone, or shuffled-context controls) would be needed. "
        "Scope: adversary weights come from a similarly contextual trained model, so this flaw targets the base-vs-uniform/trained-MLP interpretation (claim C3), not automatically the base-vs-adversary gap."
    ),
    "related_flag_ids": [],
}

ticket_c = {
    "violation_type": "multiple_comparisons",
    "severity": "medium",
    "title": "Table 4 headline adversarial models are test-set maxima selected from a sweep",
    "headline": "The headline adversarial models are the best test-set picks from a sweep, not pre-set models",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": (
        "All analysis is performed on the test set, and Table 4 reports, for each dataset, the highest test F1 among swept adversarial models whose average attention divergence is at least 0.4. "
        "That rule selects the winner of 5 eligible Diabetes models, 6 Anemia models, 10 SST models, and 4 IMDb models (from sweeps of 11, 10, 16, and 10 settings in Appendix Table 5), so the headline scores are maxima over models compared on the same test set used for reporting, with no held-out selection split. "
        "The winning margins over the runner-up eligible model are only 0.016 (Diabetes), 0.004 (Anemia), 0.002 (SST), and 0.001 (IMDb), and the SST winner sits at a discontinuous jump: raising the tradeoff parameter by under 1% moves average divergence from 0.150 to 0.514 with total variation distance unchanged, after which the next setting falls back to 0.420. "
        "The full sweep is disclosed in the appendix, which mitigates the problem, but the Table 4 message that adversarial models stay close to base scores rests on test-set-selected maxima, and the SST pick in particular looks like an isolated lucky run rather than a stable setting."
    ),
    "anchors": [
        anchor("Following Jain and Wallace, all analysis is performed on the test set. We report F1 scores on", "Section 3.1, evaluation protocol"),
        anchor("relationship. We report the highest F1 scores of", "Section 4, adversarial model selection"),
        anchor("the base, on average, by at least 0.4 in JSD, as", "Section 4, adversarial model selection"),
        anchor("Best-performing adversarial models with", "Table 4 caption"),
        anchor("instance-average JSD > 0.4.", "Table 4 caption"),
        anchor("the SST dataset emerges as an outlier: not only", "Section 4, TVD/JSD tradeoff discussion"),
    ],
    "math_or_logic_trace": (
        "1) Evaluation protocol: all analysis on the test set (Section 3.1). 2) Selection rule: report the highest F1 among models with instance-average JSD at least 0.4 (Section 4; Table 4 caption). "
        "3) Applying that rule to the Appendix Table 5 sweep gives eligible counts Diabetes 5, Anemia 6, SST 10, IMDb 4, with winners F1 0.775, 0.942, 0.823, 0.906 and margins over the runner-up eligible model of 0.016, 0.004, 0.002, 0.001 respectively. "
        "Selecting maxima on the reporting set biases the headline 'close to base' comparison upward by an unquantified amount; no validation split or correction is reported. "
        "4) SST winner fragility: at tradeoff parameter 5.2e-4 the sweep has JSD 0.150/TVD 0.036, at 5.25e-4 (a 0.96% increase) JSD 0.514/TVD 0.036, and at 5.35e-4 JSD falls to 0.420/TVD 0.039; across the 15 SST steps JSD decreases on 5 steps and TVD decreases on 6 steps as the parameter increases, with one reported model per setting and no repeats. "
        "A smooth tradeoff parameter should not produce an isolated 0.364 JSD jump at unchanged prediction distance, so the selected SST model is not a stable operating point. "
        "5) Disclosure of the full sweep in Appendix Table 5 means readers can see alternatives, and eligible models at other settings still exist, so this weakens the headline Table 4 evidence rather than erasing the existence of adversarial models."
    ),
    "verification_script": script_c,
    "verification_stdout": stdout_c,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket_a, ticket_b, ticket_c],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed Table 2 reproduced-minus-uniform gaps and reported-versus-reproduced base differences for all six datasets, and Table 3 margins (base vs trained vs uniform guides), confirming the small-gap comparisons in Ticket 1 with a standalone hardcoded script.",
        "Checked every F1 value in Tables 2, 3 and 4 for integer feasibility: for each value, searched for integer true/false positive counts consistent with the positive/negative test sizes in Table 1 at the stated rounding; all values were feasible, so no impossible-F1 ticket was opened.",
        "Verified Table 4 winners against Appendix Table 5: applying the stated rule (highest F1 with average JSD at least 0.4) reproduces all four Table 4 rows, and computed eligible counts and runner-up margins for Ticket 3 with a standalone hardcoded script.",
        "Checked bounds and footnote consistency: all JSD values are at or below ln(2)=0.693, all TVD and F1 values lie in [0,1], and the lambda=0.001 adversary JSD values in Appendix Table 5 (Diabetes 0.646, Anemia 0.576, SST 0.623, IMDb 0.615) match the footnote statement of about 0.58 versus above 0.61.",
        "Checked monotonicity of the Appendix Table 5 sweep in the tradeoff parameter: Diabetes and Anemia JSD are monotonic, while SST shows 5 JSD decreases and 6 TVD decreases over 15 steps including the discontinuous winner jump used in Ticket 3.",
        "Triaged the deterministic forensics file (no flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt injection, seeded RNG and matrix checks) and confirmed no local replication code was available, so all findings are based on recomputation from the reported tables and the paper's stated procedures.",
        "Checked the Anemia adversary exception in Table 3 (adversary 0.932 vs base 0.931): the paper discloses and attempts to explain it in its footnote on the lambda=0.001 adversary, so no separate ticket was opened for the abstract's general wording.",
        "Traced the Section 3.4 diagnostic information flow from the Section 3.1 bidirectional-LSTM architecture through the imposed guide weights to the 'not model-dependent' interpretation, as documented in Ticket 2.",
    ],
}

out = root / "analysis/pkt_3cb81304bb5c_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print("wrote", out)
print("stdout_a:\n" + stdout_a)
print("stdout_c:\n" + stdout_c)
