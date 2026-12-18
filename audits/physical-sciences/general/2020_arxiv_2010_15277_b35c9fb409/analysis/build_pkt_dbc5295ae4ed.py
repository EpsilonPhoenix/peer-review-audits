import json, io, contextlib

WS = "/tmp/apr-swarm-work/paper_1b10afc740c9/data/papers/arxiv_2010_15277_b35c9fb409"

script1 = '''import math
from scipy import stats

# Hardcoded from Table tab:more-cifar ("More on CIFAR-100"), CIFAR-100 (10/10),
# mean +/- SD over 10 runs. Each tuple: (mean, SD).
fixed = {
    "FT-E": (37.9, 2.1), "iCaRL": (33.5, 1.7), "EEIL": (41.9, 3.0),
    "BiC": (42.0, 2.6), "LUCIR": (36.1, 3.5), "IL2M": (41.8, 1.8),
}
growing = {
    "FT-E": (34.6, 2.3), "iCaRL": (34.6, 1.3), "EEIL": (38.7, 2.7),
    "BiC": (36.5, 3.5), "LUCIR": (31.8, 3.5), "IL2M": (38.5, 2.2),
}

def welch(m1, s1, m2, s2, n=10):
    se = math.sqrt(s1*s1/n + s2*s2/n)
    t = (m1 - m2) / se
    df = (s1*s1/n + s2*s2/n)**2 / ((s1*s1/n)**2/(n-1) + (s2*s2/n)**2/(n-1))
    p = 2 * stats.t.sf(abs(t), df)
    return m1 - m2, se, t, p

for label, data in [("10/10 fixed memory", fixed), ("10/10 growing memory", growing)]:
    fm, fs = data["FT-E"]
    print(f"CIFAR-100 (10/10) {label}: method minus FT-E ({fm} +/- {fs})")
    for name in ["iCaRL", "EEIL", "BiC", "LUCIR", "IL2M"]:
        m, s = data[name]
        d, se, t, p = welch(m, s, fm, fs)
        print(f" {name}: {m} - {fm} = {d:.1f} points, Welch t = {t:.2f}, p = {p:.4f}")
'''

script2 = '''# Hardcoded from Appendix Tables tab:more-imagenet (ImageNet 10/100) and
# tab:more-imagenet-large (ImageNet 11/500-50): average accuracy by task.
t10 = {  # final column T10
    "FT-E": 15.6, "EWC-E": 14.6, "GD": 18.4, "EEIL": 18.4,
    "BiC": 17.3, "LUCIR": 18.0, "IL2M": 20.0,
}
t11 = {  # final column T11
    "FT-E": 31.3, "EWC-E": 34.6, "GD": 35.9, "LwF-E": 29.3,
    "EEIL": 34.9, "BiC": 35.5, "IL2M": 34.1,
}
bic_10100 = [78.9, 35.2, 32.3, 29.3, 26.8, 24.3, 21.8, 20.2, 19.3, 17.3]
il2m_10100 = [78.1, 30.3, 25.3, 23.5, 22.9, 21.0, 20.6, 20.1, 20.0, 20.0]
bic_11500 = [71.6, 66.9, 62.9, 59.5, 55.9, 51.8, 48.7, 45.7, 42.7, 39.3, 35.5]
gd_11500 = [71.6, 55.0, 49.3, 46.7, 45.1, 43.2, 39.7, 39.0, 39.4, 38.8, 35.9]

def ranked(d):
    return sorted(d.items(), key=lambda kv: -kv[1])

print("ImageNet (10/100) final T10 ranking (best first):")
for i, (k, v) in enumerate(ranked(t10), 1):
    print(f" {i}. {k}: {v}")
print(f"IL2M minus BiC at T10 = {t10['IL2M'] - t10['BiC']:.1f} points")
print("BiC minus IL2M by task T1..T10:", [round(a - b, 1) for a, b in zip(bic_10100, il2m_10100)])
print()
print("ImageNet (11/500-50) final T11 ranking (best first):")
for i, (k, v) in enumerate(ranked(t11), 1):
    print(f" {i}. {k}: {v}")
print(f"GD minus BiC at T11 = {t11['GD'] - t11['BiC']:.1f} points")
print("BiC minus GD by task T1..T11:", [round(a - b, 1) for a, b in zip(bic_11500, gd_11500)])
'''

script3 = '''import math
from scipy import stats

# Hardcoded from Table tab:more-cifar, CIFAR-100 (10/10) fixed memory,
# mean +/- SD over 10 runs.
data = {"BiC": (42.0, 2.6), "EEIL": (41.9, 3.0), "IL2M": (41.8, 1.8)}
n = 10

def welch(m1, s1, m2, s2):
    se = math.sqrt(s1*s1/n + s2*s2/n)
    t = (m1 - m2) / se
    df = (s1*s1/n + s2*s2/n)**2 / ((s1*s1/n)**2/(n-1) + (s2*s2/n)**2/(n-1))
    return m1 - m2, se, t, 2 * stats.t.sf(abs(t), df)

for a, b in [("BiC", "EEIL"), ("BiC", "IL2M"), ("EEIL", "IL2M")]:
    m1, s1 = data[a]
    m2, s2 = data[b]
    d, se, t, p = welch(m1, s1, m2, s2)
    print(f"{a} vs {b}: diff = {d:.1f} points, Welch SE = {se:.3f}, t = {t:.2f}, p = {p:.4f}")
    for r in (0.9, 0.99):
        sd_diff = math.sqrt(s1*s1 + s2*s2 - 2*r*s1*s2)
        t_paired = d / (sd_diff / math.sqrt(n))
        p_paired = 2 * stats.t.sf(abs(t_paired), n - 1)
        print(f"  if per-seed correlation r = {r}: paired SD of diff = {sd_diff:.3f}, t(9) = {t_paired:.2f}, p = {p_paired:.4f}")
'''

def run(s):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(s, {})
    return buf.getvalue()

def anchor_paper(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

def anchor_res(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "table", "file_path": "raw/latex/resources.tex"}

concl_quote = r"\item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet)."

tickets = [
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Universal claim that bias-correction methods outperform the baseline is contradicted in the main CIFAR-100 (10/10) setting",
        "headline": "Two bias-fix methods still lose to the plain baseline in the main test",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "The Conclusions state without qualification that methods explicitly addressing newest-task bias obtain better "
            "performance, and the starting-scenario discussion says this family has overall better performance. In the "
            "More-on-CIFAR-100 table for CIFAR-100 (10/10) with fixed memory (mean over 10 runs), iCaRL scores 33.5 +/- 1.7 "
            "and LUCIR 36.1 +/- 3.5, both below plain fine-tuning with stored examples (FT-E) at 37.9 +/- 2.1. With growing "
            "memory, iCaRL exactly ties FT-E (34.6 versus 34.6) and LUCIR is again below it (31.8 versus 34.6). Three other "
            "bias methods (BiC, EEIL and IL2M) do beat FT-E in the fixed-memory setting, so the evidence supports a "
            "method-by-method statement, not a blanket advantage for the whole family."
        ),
        "anchors": [
            anchor_paper(concl_quote, "Conclusions, bias-correction bullet"),
            anchor_paper(
                "It is quite clear that the approaches that tackle task-recency bias have an overall better performance than the others.",
                "Experimental results, On different starting scenarios",
            ),
            anchor_res(r"FT-E & $37.9 \pm 2.1$ & $34.6 \pm 2.3$ & $39.0 \pm 1.7$ & $37.5 \pm 3.2$ \\",
                       "More-on-CIFAR-100 table (Table tab:more-cifar), FT-E row"),
            anchor_res(r"iCaRL & $33.5 \pm 1.7$ & $34.6 \pm 1.3$ & $43.4 \pm 4.7$ & $42.4 \pm 5.1$ \\",
                       "More-on-CIFAR-100 table (Table tab:more-cifar), iCaRL row"),
            anchor_res(r"LUCIR & $36.1 \pm 3.5$ & $31.8 \pm 3.5$ & $43.4 \pm 3.0$ & $41.7 \pm 2.9$ \\",
                       "More-on-CIFAR-100 table (Table tab:more-cifar), LUCIR row"),
        ],
        "math_or_logic_trace": (
            "From Table tab:more-cifar, CIFAR-100 (10/10), n=10 runs. Fixed memory, method minus FT-E (37.9 +/- 2.1): "
            "iCaRL 33.5-37.9 = -4.4 points (Welch SE 0.85, t = -5.15, p = 0.0001 from the reported means/SDs); "
            "LUCIR 36.1-37.9 = -1.8 (SE 1.29, t = -1.39, p = 0.18, a point-estimate deficit); whereas BiC +4.1 (p = 0.001), "
            "EEIL +4.0 (p = 0.003) and IL2M +3.9 (p = 0.0003) are above FT-E. Growing memory: iCaRL 34.6-34.6 = 0.0 and "
            "LUCIR 31.8-34.6 = -2.8 (SE 1.32, t = -2.11, p = 0.051). Per-seed paired values are not reported, so the "
            "Welch tests above are the computable tests from the summaries; the negative/tied point differences alone "
            "contradict the unqualified family-level wording, and the Conclusions bullet itself only caveats iCaRL/EEIL "
            "failing elsewhere. Hence the claim holds for only 3 of the 5 bias methods in the flagship (10/10) setting."
        ),
        "verification_script": script1,
        "verification_stdout": run(script1),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "high",
        "title": "BiC is not the final-task leader in either appendix ImageNet table, despite the 'notably on ImageNet' state-of-the-art claim",
        "headline": "The claimed ImageNet leader falls behind by the final task in two appendix tests",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "The Conclusions say BiC obtains state-of-the-art results on several experiments, notably on ImageNet. The main "
            "text supports this with ImageNet (25/40), where BiC ends at 32.4%. But the paper's own appendix ImageNet tables "
            "tell a different final-task story: on ImageNet (10/100), BiC ends at 17.3 at the last task, behind IL2M (20.0), "
            "GD and EEIL (18.4 each) and LUCIR (18.0) — fifth of seven — after leading until the eighth task. On ImageNet "
            "(11/500-50), GD ends at 35.9 and BiC at 35.5, so BiC is second rather than first after leading through the "
            "tenth task. Both appendix tables report point values only, with no spread, so these are reversals in the "
            "reported final rankings, not significance claims — but the unqualified 'notably on ImageNet' wording needs "
            "to be restricted to the (25/40) setting."
        ),
        "anchors": [
            anchor_paper(concl_quote, "Conclusions, bias-correction bullet"),
            anchor_paper(
                r"Fig. \ref{fig:imagenet_plot} shows that BiC and iCaRL achieve the best performance with 32.4% and 30.2% average accuracy after 25 tasks, respectively.",
                "Experimental results, On large-scale scenarios",
            ),
            anchor_paper(
                r"Some works \cite{hou2019learning, wu2019large} prefer to report in shorter sequences such as ImageNet (10/100) or ImageNet (11/500-50), thus we include the results on these scenarios in Tables \ref{tab:more-imagenet} and \ref{tab:more-imagenet-large} respectively.",
                "Appendix, More on large-scale scenarios",
            ),
            anchor_res(r"BiC   & 78.9 & 35.2 & 32.3 & 29.3 & 26.8 & 24.3 & 21.8 & 20.2 & 19.3 & 17.3 \\",
                       "Appendix ImageNet (10/100) table (Table tab:more-imagenet), BiC row"),
            anchor_res(r"IL2M  & 78.1 & 30.3 & 25.3 & 23.5 & 22.9 & 21.0 & 20.6 & 20.1 & 20.0 & 20.0 \\",
                       "Appendix ImageNet (10/100) table (Table tab:more-imagenet), IL2M row"),
            anchor_res(r"EEIL  & 78.1 & 27.2 & 25.9 & 23.0 & 21.0 & 20.1 & 18.8 & 18.3 & 18.6 & 18.4 \\",
                       "Appendix ImageNet (10/100) table (Table tab:more-imagenet), EEIL row"),
            anchor_res(r"LUCIR & 79.4 & 34.4 & 30.0 & 25.7 & 23.0 & 21.7 & 20.5 & 19.3 & 19.0 & 18.0 \\",
                       "Appendix ImageNet (10/100) table (Table tab:more-imagenet), LUCIR row"),
            anchor_res(r"GD    & 71.6 & 55.0 & 49.3 & 46.7 & 45.1 & 43.2 & 39.7 & 39.0 & 39.4 & 38.8 & 35.9 \\",
                       "Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), GD row"),
            anchor_res(r"BiC   & 71.6 & 66.9 & 62.9 & 59.5 & 55.9 & 51.8 & 48.7 & 45.7 & 42.7 & 39.3 & 35.5 \\",
                       "Appendix ImageNet (11/500-50) table (Table tab:more-imagenet-large), BiC row"),
        ],
        "math_or_logic_trace": (
            "Final-task point rankings from the appendix tables. ImageNet (10/100), T10: IL2M 20.0 > GD 18.4 = EEIL 18.4 > "
            "LUCIR 18.0 > BiC 17.3 > FT-E 15.6 > EWC-E 14.6, so BiC is 5th of 7 and IL2M-BiC = 2.7 points. The BiC-minus-IL2M "
            "gap by task is +0.8, +4.9, +7.0, +5.8, +3.9, +3.3, +1.2, +0.1, -0.7, -2.7: BiC led through T8 and then fell "
            "behind. ImageNet (11/500-50), T11: GD 35.9 > BiC 35.5 > EEIL 34.9 > EWC-E 34.6 > IL2M 34.1 > FT-E 31.3 > "
            "LwF-E 29.3, so GD-BiC = 0.4 points; the BiC-minus-GD gap shrinks from +11.9 at T2 to +0.5 at T10 and -0.4 at "
            "T11. Neither appendix table reports any spread or run count, so no significance claim is made here; the "
            "reported final-task rankings themselves contradict an unqualified 'state-of-the-art, notably on ImageNet' "
            "statement, which is supported only by the separate (25/40) figure values (BiC 32.4, iCaRL 30.2)."
        ),
        "verification_script": script2,
        "verification_stdout": run(script2),
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "BiC's lead in CIFAR-100 (10/10) fixed memory is a three-way tie within the reported variation",
        "headline": "The top three methods in the main CIFAR test are effectively tied",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "In the More-on-CIFAR-100 table for CIFAR-100 (10/10) with fixed memory (mean over 10 runs), BiC ranks first at "
            "42.0 +/- 2.6, but EEIL is 41.9 +/- 3.0 and IL2M is 41.8 +/- 1.8 — gaps of only 0.1 to 0.2 points against "
            "standard deviations of 1.8 to 3.0. Tests computed from the reported summaries give p-values around 0.84 to "
            "0.94 for these pairs, and even allowing for the shared-seed pairing with an implausibly high correlation of "
            "0.99 between methods, the differences remain far from significant. This setting therefore supports a joint "
            "top group, not a singled-out winner. BiC's clear lead is instead in the larger-first-task (11/50-5) fixed "
            "setting (47.0 +/- 1.1, ahead of the next method by 2.5 points or more), so the state-of-the-art wording "
            "needs that qualification."
        ),
        "anchors": [
            anchor_paper(concl_quote, "Conclusions, bias-correction bullet"),
            anchor_res(r"BiC & $42.0 \pm 2.6$ & $36.5 \pm 3.5$ & $47.0 \pm 1.1$ & $45.1 \pm 1.6$ \\",
                       "More-on-CIFAR-100 table (Table tab:more-cifar), BiC row"),
            anchor_res(r"EEIL & $41.9 \pm 3.0$ & $38.7 \pm 2.7$ & $42.6 \pm 1.0$ & $40.8 \pm 1.6$ \\",
                       "More-on-CIFAR-100 table (Table tab:more-cifar), EEIL row"),
            anchor_res(r"IL2M & $41.8 \pm 1.8$ & $38.5 \pm 2.2$ & $41.0 \pm 1.6$ & $40.0 \pm 1.5$ \\",
                       "More-on-CIFAR-100 table (Table tab:more-cifar), IL2M row"),
        ],
        "math_or_logic_trace": (
            "CIFAR-100 (10/10) fixed memory, n=10: BiC 42.0 +/- 2.6, EEIL 41.9 +/- 3.0, IL2M 41.8 +/- 1.8. Pairwise gaps are "
            "0.1 (BiC-EEIL, Welch SE 1.26, t = 0.08, p = 0.94), 0.2 (BiC-IL2M, SE 1.00, t = 0.20, p = 0.84) and 0.1 "
            "(EEIL-IL2M, SE 1.11, t = 0.09, p = 0.93). Because the same seeds were used for every method, a paired test "
            "would be more powerful, but the bound is decisive: even at a per-seed correlation of r = 0.99, the implied "
            "SD of the paired difference is 0.56–1.24 points and the paired t-statistics (9 df) are only 0.25–0.74 "
            "(p >= 0.48). No plausible pairing makes a 0.1–0.2 point gap significant given SDs of 1.8–3.0. Contrast "
            "(11/50-5) fixed memory, where BiC 47.0 +/- 1.1 leads GD (44.5 +/- 1.4) by 2.5 points (Welch t = 4.44, "
            "p = 0.0004) — a genuine lead that should be cited instead of the (10/10) ranking."
        ),
        "verification_script": script3,
        "verification_stdout": run(script3),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Cross-checked all CIFAR-100 (10/10) and (11/50-5) fixed/growing-memory mean +/- SD values for the five bias-correction methods (iCaRL, EEIL, BiC, LUCIR, IL2M) and FT-E in the More-on-CIFAR-100 table against the corresponding figure legends; all bias-method values agree exactly, and the three tickets above recompute the affected comparisons standalone.",
        "Recomputed every bias-method versus FT-E difference (Welch tests from the reported means/SDs, n=10 runs) for CIFAR-100 (10/10) in both memory settings, and pairwise differences among BiC, EEIL and IL2M including a paired-correlation bound (r = 0.9 and 0.99) because seeds were fixed across methods.",
        "Verified the counterpoint settings where the paper's claims do hold, to avoid overclaiming: in CIFAR-100 (11/50-5) fixed memory BiC (47.0 +/- 1.1) leads the next method GD (44.5 +/- 1.4) by 2.5 points (Welch t = 4.44, p = 0.0004), and IL2M does have the smallest maximum SD (2.2) across the four CIFAR columns among bias methods, consistent with the 'more stable' statement — no tickets opened for either.",
        "Recomputed final-task rankings and full crossover trajectories in the appendix ImageNet (10/100) and ImageNet (11/500-50) tables and compared them with the main-text ImageNet (25/40) figure values (BiC 32.4, iCaRL 30.2, LwF-E 19.8); noted that the appendix tables report no spread or run count, so only point rankings were audited there.",
        "Checked the CIFAR-100 (5/20) confusion-matrix bracket accuracies in the On bias-correction section (FT-E 40.9, iCaRL 43.5, EEIL 47.6, BiC 45.7, LUCIR 47.3, IL2M 45.6) against that section's ranking statements; the section itself acknowledges that its two best performers (EEIL, LUCIR) still show task-recency bias, so no additional ticket was opened. The confusion-matrix figure files contain no extractable numeric text, so their diagonals could not be recomputed.",
        "Checked the different-starting-scenario statements against the (11/50-5) columns: LUCIR and EWC-E do improve there (e.g. LUCIR fixed 36.1 to 43.4), and IL2M's (11/50-5) fixed score (41.0) sits below EWC-E/EEIL/LUCIR/iCaRL but above FT-E (39.0), so the 'consistent' wording was not ticketed on that basis alone.",
        "Triaged the deterministic forensics output (0 flags reported) and confirmed there are no replication files or parsed table files in the workspace, so all checks were recomputations from the paper's own tables, figures and text with standalone scripts.",
    ],
}

out = WS + "/analysis/pkt_dbc5295ae4ed_submission.json"
with open(out, "w") as f:
    json.dump(submission, f, indent=2)
print("wrote", out)
for t in tickets:
    print("====", t["title"][:70])
    print(t["verification_stdout"])
