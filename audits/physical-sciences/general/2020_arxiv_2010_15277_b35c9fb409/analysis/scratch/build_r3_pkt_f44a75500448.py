import json, pathlib

cmd1 = """python3 << 'PY'
cols = ["10/10 fixed", "10/10 growing", "11/50-5 fixed", "11/50-5 growing"]
ft = [37.9, 34.6, 39.0, 37.5]
fam = {
    "iCaRL": [33.5, 34.6, 43.4, 42.4],
    "EEIL": [41.9, 38.7, 42.6, 40.8],
    "BiC": [42.0, 36.5, 47.0, 45.1],
    "LUCIR": [36.1, 31.8, 43.4, 41.7],
    "IL2M": [41.8, 38.5, 41.0, 40.0],
}
for j, c in enumerate(cols):
    vals = [fam[k][j] for k in fam]
    mean = sum(vals) / 5
    print(c, "family_mean=", round(mean, 2), "FT-E=", ft[j], "mean_minus_FTE=", round(mean - ft[j], 2))
    print("  iCaRL-FTE=", round(fam["iCaRL"][j] - ft[j], 1), "LUCIR-FTE=", round(fam["LUCIR"][j] - ft[j], 1))
PY"""

cmd2 = """python3 << 'PY'
bic_1010, eeil_1010, il2m_1010, gd_1010 = 42.0, 41.9, 41.8, 43.7
bic_1150, gd_1150, eeil_1150, il2m_1150 = 47.0, 44.5, 42.6, 41.0
print("10/10 fixed GD-BiC=", round(gd_1010 - bic_1010, 1))
print("10/10 fixed BiC-EEIL=", round(bic_1010 - eeil_1010, 1), "BiC-IL2M=", round(bic_1010 - il2m_1010, 1))
print("11/50-5 fixed BiC-GD=", round(bic_1150 - gd_1150, 1), "BiC-EEIL=", round(bic_1150 - eeil_1150, 1), "BiC-IL2M=", round(bic_1150 - il2m_1150, 1))
PY"""

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_4c4ef281ca98",
            "decision": "WITHDRAWN",
            "rationale": (
                "Withdrawn because the meta-reviewer supplied the invalidating full Conclusions bullet that my R1 quote had truncated. "
                "That full bullet, in the same breath as the generic opening sentence, states that iCaRL and EEIL fail to outperform FT-E on some datasets and that LUCIR needs a good starting representation, for example a larger first task. "
                "The starting-scenario passage likewise says overall better performance and that FT-E is similar to the lowest member of the family, not that every listed method wins everywhere. "
                "The new calculation below confirms the qualified pattern rather than a universal one: the five-method family mean is above FT-E in all four table columns, and in the larger-first-task (11/50-5) columns both iCaRL and LUCIR are above FT-E, while the conceded (10/10) losses for those two methods are exactly the kind of exception the full bullet describes. "
                "My R1 framing of an unqualified universal claim therefore does not stand against the paper's qualified, method-by-method claim."
            ),
            "anchors": [
                {
                    "exact_quote": r"\item Methods that explicitly address the task-recency bias obtain better performance for \mbox{class-IL} (see Figs. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot}, \ref{fig:vggface2}, \ref{fig:multi_plot}, \ref{fig:imagenet_plot}): we found that BiC obtains state-of-the-art on several experiments (notably on ImageNet). IL2M obtains consistent good performance on most datasets. Also, iCaRL and EEIL obtain good performance on several datasets, but fail to outperform the baseline FT-E on others. Methods like LUCIR require a good starting representation -- for example in the scenario with the larger first task or smaller domain shifts, LUCIR can be state-of-the-art.",
                    "location": "Conclusions, bias-correction bullet (full bullet including qualifications)",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": r"It is quite clear that the approaches that tackle task-recency bias have an overall better performance than the others. Furthermore, as already noted \cite{belouadah2019il2m}, FT-E achieves competitive performance similar to the lowest performance of that family.",
                    "location": "Experimental results, On different starting scenarios",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": r"FT-E & $37.9 \pm 2.1$ & $34.6 \pm 2.3$ & $39.0 \pm 1.7$ & $37.5 \pm 3.2$ \\",
                    "location": "More-on-CIFAR-100 table (Table tab:more-cifar), FT-E row",
                    "source_kind": "table",
                    "file_path": "raw/latex/resources.tex"
                },
                {
                    "exact_quote": r"iCaRL & $33.5 \pm 1.7$ & $34.6 \pm 1.3$ & $43.4 \pm 4.7$ & $42.4 \pm 5.1$ \\",
                    "location": "More-on-CIFAR-100 table (Table tab:more-cifar), iCaRL row",
                    "source_kind": "table",
                    "file_path": "raw/latex/resources.tex"
                },
                {
                    "exact_quote": r"LUCIR & $36.1 \pm 3.5$ & $31.8 \pm 3.5$ & $43.4 \pm 3.0$ & $41.7 \pm 2.9$ \\",
                    "location": "More-on-CIFAR-100 table (Table tab:more-cifar), LUCIR row",
                    "source_kind": "table",
                    "file_path": "raw/latex/resources.tex"
                }
            ],
            "verification_command": {
                "command": cmd1,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": "10/10 fixed family_mean=39.06 FT-E=37.9 mean_minus_FTE=1.16, iCaRL-FTE=-4.4 LUCIR-FTE=-1.8; 10/10 growing family_mean=36.02 FT-E=34.6 mean_minus_FTE=1.42, iCaRL-FTE=0.0 LUCIR-FTE=-2.8; 11/50-5 fixed family_mean=43.48 FT-E=39.0 mean_minus_FTE=4.48, iCaRL-FTE=4.4 LUCIR-FTE=4.4; 11/50-5 growing family_mean=42.0 FT-E=37.5 mean_minus_FTE=4.5, iCaRL-FTE=4.9 LUCIR-FTE=4.2"
            }
        },
        {
            "ticket_id": "tkt_7f79e8df28c3",
            "decision": "WITHDRAWN",
            "rationale": (
                "Withdrawn because the meta-reviewer's joint-group quotes invalidate the premise of this ticket. "
                "For the CIFAR-100 (10/10) fixed-memory figure the paper itself says GD, BiC, EEIL and IL2M achieve the best results, and the appendix repeats that same four-method group for growing memory just as it was for fixed memory. "
                "It does not single BiC out as the sole winner in that setting. The new calculation also shows GD at 43.7 is above BiC at 42.0 in (10/10) fixed memory, consistent with that group wording, while BiC's clear lead at 47.0 in the (11/50-5) fixed setting is an example of the separate several-experiments wording. "
                "The conceded 0.1-0.2 point tie among BiC, EEIL and IL2M therefore confirms the paper's own joint description instead of refuting a sole-winner claim the paper does not make there."
            ),
            "anchors": [
                {
                    "exact_quote": r"In Fig. \ref{fig:cifar100_fixd_plot_cifar100_fixd_lft_plot} (left), the methods GD, BiC, EEIL and IL2M achieve the best results.",
                    "location": "Experimental results, On different starting scenarios",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": r"In Figure \ref{fig:cifar100_grow_plot_cifar100_grow_lft_plot}, GD, BiC, EEIL and IL2M achieve the best results after learning 10 tasks with a growing memory, just as it was for a fixed memory.",
                    "location": "Appendix, More on CIFAR-100",
                    "source_kind": "appendix",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": r"GD & $43.7 \pm 1.6$ & $40.5 \pm 2.0$ & $44.5 \pm 1.4$ & $42.4 \pm 1.5$ \\",
                    "location": "More-on-CIFAR-100 table (Table tab:more-cifar), GD row",
                    "source_kind": "table",
                    "file_path": "raw/latex/resources.tex"
                },
                {
                    "exact_quote": r"BiC & $42.0 \pm 2.6$ & $36.5 \pm 3.5$ & $47.0 \pm 1.1$ & $45.1 \pm 1.6$ \\",
                    "location": "More-on-CIFAR-100 table (Table tab:more-cifar), BiC row",
                    "source_kind": "table",
                    "file_path": "raw/latex/resources.tex"
                },
                {
                    "exact_quote": r"EEIL & $41.9 \pm 3.0$ & $38.7 \pm 2.7$ & $42.6 \pm 1.0$ & $40.8 \pm 1.6$ \\",
                    "location": "More-on-CIFAR-100 table (Table tab:more-cifar), EEIL row",
                    "source_kind": "table",
                    "file_path": "raw/latex/resources.tex"
                },
                {
                    "exact_quote": r"IL2M & $41.8 \pm 1.8$ & $38.5 \pm 2.2$ & $41.0 \pm 1.6$ & $40.0 \pm 1.5$ \\",
                    "location": "More-on-CIFAR-100 table (Table tab:more-cifar), IL2M row",
                    "source_kind": "table",
                    "file_path": "raw/latex/resources.tex"
                }
            ],
            "verification_command": {
                "command": cmd2,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": "10/10 fixed GD-BiC=1.7, BiC-EEIL=0.1, BiC-IL2M=0.2; 11/50-5 fixed BiC-GD=2.5, BiC-EEIL=4.4, BiC-IL2M=6.0"
            }
        }
    ],
    "meta_ticket_decisions": []
}

out = pathlib.Path("/tmp/apr-swarm-work/paper_1b10afc740c9/data/papers/arxiv_2010_15277_b35c9fb409/analysis/pkt_f44a75500448_submission.json")
out.write_text(json.dumps(submission, indent=2))
print(out)
print(cmd1)
print("---cmd2---")
print(cmd2)
