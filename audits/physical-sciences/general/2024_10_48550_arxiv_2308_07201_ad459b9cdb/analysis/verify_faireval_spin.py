# Standalone verification for the FairEval small-sample spin ticket.
# Numbers are hardcoded from the paper itself:
# - Section 3.2: FairEval has 80 open-ended questions.
# - Table 1: ChatGPT single-agent 53.8% (43/80), multi-agent 60.0% (48/80);
#   GPT-4 single-agent 61.3% (49/80), multi-agent 63.8% (51/80);
#   FairEval GPT-4 MEC+BPC 62.5% (50/80).
# - Table 3: diverse-role 60% (48/80) vs same-role 53.8% (43/80).
# - Table 4: one-by-one 60% (48/80) vs simultaneous-talk 55% (44/80).
# - Figure 3 text (Section 4.3): peak 62.5% at 3 roles (50/80).
N = 80
comparisons = [
    ("Table 1 ChatGPT multi-agent vs single-agent", 48, 43),
    ("Table 1 GPT-4 multi-agent vs single-agent", 51, 49),
    ("Table 1 GPT-4 multi-agent vs FairEval MEC+BPC", 51, 50),
    ("Table 3 diverse-role vs same-role prompt", 48, 43),
    ("Table 4 one-by-one vs simultaneous-talk", 48, 44),
    ("Table 4 simultaneous-talk vs single-agent in Table 1", 44, 43),
    ("Figure 3 peak at 3 roles vs 2-role default in Table 1", 50, 48),
]
for label, a, b in comparisons:
    d = a - b
    # Most favourable possible pairing for the authors: every discordant
    # question changed in their favour (b discordant = d, c discordant = 0).
    # Exact two-sided sign/McNemar p-value in that best case is 2*(1/2)^d.
    # Any additional balanced discordant pairs can only move p toward 1.
    best_p = min(1.0, 2 * (0.5 ** d))
    print(
        f"{label}: {a} vs {b} correct out of {N}; "
        f"net difference={d} questions; "
        f"most favourable exact two-sided paired p={best_p:.4f}"
    )
print(
    "All most-favourable p-values above exceed 0.05, even if every "
    "changed question moved in ChatEval's favour."
)
