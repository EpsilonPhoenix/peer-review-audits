import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_ea508fc8e02c/data/papers/arxiv_2004_13408_25c18469e8")
paper = (root / "parsed/paper.md").read_text()
py = "/home/epsilon/Desktop/auto-peer-review/.venv/bin/python"

def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text()
    assert "open(" not in code and "read_text" not in code and "parsed/" not in code
    out = subprocess.run([py, str(p)], capture_output=True, text=True, check=True).stdout
    return code, out.rstrip("\n")

def anchor(quote, location):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote[:120]!r}"
    return {"exact_quote": quote, "location": location, "source_kind": "text"}

loc_cnn = "Convolutional Neural Networks section"
loc_attn = "Attentionbinary".replace("binary"," Mechanisms section")  # Attention Mechanisms section
loc_out = "Outputs and Loss Functions section, Point Estimates paragraph"

s1, o1 = script_and_stdout("check_dilated_pkt30175.py")
s2, o2 = script_and_stdout("check_attention_pkt30175.py")
s3, o3 = script_and_stdout("check_bce_pkt30175.py")

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Dilated convolution summation limit prevents dilation from widening the receptive field",
        "headline": "The formula for spaced-out filters does not actually let the model look further back",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": (
            "The survey first writes an ordinary causal filter as a sum over steps "
            "tau = 0 to k, reaching k steps into the past. Its dilated version then "
            "changes the upper limit to floor(k/d) at the same time as it spaces the "
            "steps out by a factor d. Spacing the steps more makes each step reach "
            "further, but shrinking the number of steps by the same factor cancels "
            "that out: the furthest past input a layer can use never exceeds k steps "
            "back, and in a two-tap filter it collapses to the current input alone. "
            "That contradicts the surrounding text, which says dilation extends the "
            "usable history efficiently and, for WaveNet, reaches 2^l time steps. A "
            "correct dilated convolution keeps the number of filter taps fixed and "
            "lets the spacing grow, so the reach does grow. This is classified major "
            "rather than critical because the survey's overall taxonomy survives, but "
            "the printed equation undermines the mechanism claimed for dilated "
            "convolutions."
        ),
        "anchors": [
            anchor(r"\left(\bm{W} * \bm{h} \right) (l, t) &= \sum_{\tau=0}^{k} \bm{W}(l, \tau) \bm{h}_{t-\tau}^{l},", loc_cnn),
            anchor(r"\left(\bm{W} * \bm{h} \right) (l, t, d_l) &= \sum_{\tau=0}^{\lfloor k/d_l \rfloor } \bm{W}(l, \tau) \bm{h}_{t-d_l\tau }^{l},", loc_cnn),
            anchor("allowing for more history to be used in an efficient manner.", loc_cnn),
            anchor(r"allowing for $2^l$ time steps to be used at layer $l$ as shown in Figure \ref{fig:cnn}.", loc_cnn),
        ],
        "math_or_logic_trace": (
            "Printed dilated sum: tau = 0..floor(k/d_l), offsets d_l*tau. The largest "
            "offset is d_l*floor(k/d_l) <= k for every dilation d_l, while the tap "
            "count floor(k/d_l)+1 decreases as d_l grows. Concrete recomputation: "
            "k=8 gives offsets [0..8] at d=1 (9 taps), [0,2,4,6,8] at d=2, [0,4,8] at "
            "d=4 and [0,8] at d=8 -- the reach stays 8. In the survey's own tau=0..k "
            "notation a two-tap WaveNet-style filter has k=1, so d=2 gives "
            "floor(1/2)=0: a single tap at offset 0, which aggregates nothing and "
            "cannot yield 2^l reachable steps. The standard form "
            "sum_{tau=0}^{K-1} W(tau) h_{t-d*tau} fixes the tap count K and has "
            "largest offset d*(K-1), which grows with d (two fixed taps: offsets "
            "[0,1], [0,2], [0,4], [0,8] for d=1,2,4,8). The printed formula therefore "
            "does not follow from, and contradicts, the extension and WaveNet claims "
            "around it. The accompanying standalone script recomputes all of these "
            "offset sets directly from the printed formula."
        ),
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Attention equations pair retrieved values with features from the wrong times",
        "headline": "The attention formula mixes recent times with times from the very start of the series",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Attention at time t should compare one current query against features "
            "from each past time in the look-back window, and retrieve the value "
            "belonging to that same past time. The printed general equation instead "
            "pairs a fixed feature kappa_t with features q_tau and retrieves values "
            "v_{t-tau}. Because the survey itself later indexes these past features "
            "by absolute time (it writes q_t), q_tau is the feature at absolute "
            "time tau -- for a late forecast time that is near the start of the "
            "series, not in the recent look-back window -- while the retrieved "
            "value v_{t-tau} comes from a recent time. The key and query roles are "
            "also reversed relative to the survey's own description of attention as "
            "a key-value lookup based on a given query: the feature that matches "
            "each past value should be the key at t-tau, and the fixed current "
            "feature should be the query. The worked example has the same index "
            "problem: its score eta_t has no tau index on the left but depends on "
            "q_tau on the right, even though the attention weights it feeds are a "
            "vector with one entry per tau. This distorts the mechanism presented "
            "for attention, although it does not by itself falsify the cited-work "
            "claim that attention implementations can help."
        ),
        "anchors": [
            anchor(r"\bm{h}_t = \sum_{\tau=0}^k\alpha(\bm{\kappa}_t, \bm{q}_\tau) \bm{v}_{t-\tau},", loc_attn),
            anchor(r"Where the key $\bm{\kappa}_t$, query $\bm{q}_\tau$ and value $\bm{v}_{t-\tau}$ are intermediate features produced at different time steps by lower levels of the network.", loc_attn),
            anchor(r"\bm{\eta}_t &= \mathbf{W}_{\eta_1} tanh(\mathbf{W}_{\eta_2} \bm{\kappa}_{t-1} + \mathbf{W}_{\eta_3} \bm{q}_\tau + \bm{b}_\eta),", loc_attn),
            anchor(r"where $\bm{\alpha}(t) = [\alpha(t,0), \dots \alpha(t,k)]$ is a vector of attention weights, $\bm{\kappa}_{t-1}, \bm{q}_t$ are outputs from LSTM encoders used for feature extraction, and $softmax(.)$ is the softmax activation function.", loc_attn),
        ],
        "math_or_logic_trace": (
            "A consistent triplet at lag tau is (query at t, key at t-tau, value at "
            "t-tau). The printed equation uses (kappa_t fixed, q_tau, v_{t-tau}): "
            "the varying feature paired with the score is indexed tau alone, the "
            "retrieved value is indexed t-tau, and the fixed current feature is "
            "called the key. With the survey's absolute-time indexing for these "
            "features (q_t in the following paragraph), a concrete case t=100, k=10 "
            "gives query times {0,...,10} but value times {90,...,100}; the two sets "
            "are disjoint, so every score is computed from a feature outside the "
            "look-back window while retrieving a value inside it. The same holds "
            "whenever t > 2k. In the example equation, eta_t as printed is a single "
            "object with no tau index, yet its right side changes with tau and must "
            "supply k+1 distinct scores for the vector alpha(t) of length k+1; the "
            "score therefore needs a tau index, eta_{t,tau} (equivalently one score "
            "per past position t-tau). The standalone script recomputes the index "
            "sets and the per-tau scores for t=100, k=10."
        ),
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Binary cross-entropy as printed has the wrong sign outside the sum and rewards false alarms",
        "headline": "The written training loss rewards the wrong answer when nothing happens",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": (
            "The survey names binary cross-entropy as the training loss for binary "
            "targets, but the printed formula places its second term outside both "
            "the summation and the leading minus sign, with a dangling time index. "
            "Read literally, when the event did not occur (label 0) the loss becomes "
            "negative and is made smaller by predicting that the event is almost "
            "certain -- the opposite of what training should do. The correct "
            "formula puts both terms inside one negated average over time. This is "
            "classified minor because it is a single localized equation, the correct "
            "loss is named in the text, and this survey reports no original "
            "experiment trained with the printed formula; but anyone implementing "
            "the formula exactly as written would train the network to raise false "
            "alarms."
        ),
        "anchors": [
            anchor(r"networks are trained using binary cross-entropy and mean square error loss functions respectively:", loc_out),
            anchor(r"\mathcal{L}_{classification} &= -\frac{1}{T} \sum_{t=1}^T y_t \log(\hat{y}_t) + (1-y_t) \log(1-\hat{y}_t)", loc_out),
        ],
        "math_or_logic_trace": (
            "As typeset, sum_{t=1}^T and the minus sign bind only to "
            "y_t*log(yhat_t); the term (1-y_t)*log(1-yhat_t) is added, is not "
            "averaged, and still refers to t after the sum has closed. Correct "
            "binary cross-entropy is -(1/T)*sum_t [y_t*log(yhat_t) + "
            "(1-y_t)*log(1-yhat_t)], which is always non-negative. Literal "
            "evaluation at T=1: for label 0 and prediction 0.9 the printed "
            "expression gives -2.302585 versus the correct 2.302585; for label 0 "
            "and prediction 0.1 it gives -0.105361 versus the correct 0.105361. "
            "Minimizing the printed version therefore prefers predicting 0.9 when "
            "nothing happened, and the printed loss takes impossible negative "
            "values. Labels 1 are unaffected, which is why the sign error is easy "
            "to miss. The standalone script recomputes all four cases."
        ),
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the abstract, introduction and the full Basic Building Blocks sequence (convolutional, recurrent, attention, and outputs/loss sections) in the assigned encoder_architectures scope, and audited claims C1, C2 and C3 against those sections.",
        "Triaged the deterministic forensics report (statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem): it contained zero flags, consistent with this being a narrative survey with no data tables, sample sizes, p-values or replication files to recompute.",
        "Recomputed the printed dilated-convolution offsets for k in {1,7,8} and dilations {1,2,4,8} with a standalone script and compared them with a standard fixed-tap dilated convolution; confirmed the printed reach is bounded by k and collapses for the two-tap case, contradicting the extension and WaveNet reach claims (ticket 1).",
        "Checked the WaveNet 2^l reach statement on its own terms: with WaveNet's two-tap filters and dilations doubling per layer the cumulative reach 1+1+2+4+... does equal 2^l, so that sentence alone is correct in context and no separate ticket was opened for it; the problem is that the printed dilated formula cannot produce it.",
        "Recomputed attention index sets for the concrete case t=100, k=10 and inspected the per-tau score equation against the length-(k+1) attention-weight vector; confirmed the printed indices pair retrieved values with features from outside the look-back window and leave tau as a free index (ticket 2).",
        "Evaluated the printed binary cross-entropy literally at T=1 for labels {0,1} and predictions {0.1,0.9} against the correct loss; confirmed the sign/scope error, negative loss values for label 0, and reversed preference between good and bad predictions (ticket 3).",
        "Term-by-term checked the remaining equations in scope and opened no tickets for them: the causal convolution sum, the single linear causal layer as the deterministic part of an autoregressive forecast for a univariate target, the Elman recurrence, all LSTM gate and cell-state equations, the FIR/IIR analogies, the Bayesian-filtering analogy as a hedged 'can be viewed as' comparison, the mean-square-error loss, and the Gaussian output with softplus standard deviation all check out as printed.",
        "Checked terminology that initially looked suspect and dismissed it as below ticket threshold: 'scalar-dot product' for scaled dot-product attention and variance/standard-deviation wording around the Gaussian output are loose wording, not incorrect mathematics, and no finding depends on them.",
        "Verified every quoted anchor character-for-character against the paper text before recording it, and ran each ticket's standalone verification script (standard library only, all numbers hardcoded, no local file reads) to confirm the recorded outputs."
    ],
}

out_path = root / "analysis/pkt_30175c1553ec_submission.json"
out_path.write_text(json.dumps(submission, indent=2))
print(f"wrote {out_path} tickets={len(tickets)}")
for t in tickets:
    print(t["impact_tier"], t["title"][:80], "anchors", len(t["anchors"]))
