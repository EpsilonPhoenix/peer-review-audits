import json, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_5dcbe388aed7/data/papers/10_48550_arxiv_1502_02791_f4e59480b2")
pkt = json.load(open(root / "packets/pkt_fe765679ba74/packet.json"))
tickets = {t["ticket_id"]: t for t in pkt["visible_tickets"]}

def heredoc(script):
    return "python3 << 'PY'\n" + script.rstrip() + "\nPY"

t1_script = tickets["tkt_c6e58dba8ea7"]["verification_script"]
t2_script = tickets["tkt_0ec2707064f3"]["verification_script"]
t3_script = pathlib.Path(root / "analysis/check_external_baselines.py").read_text()

def vc(script, summary):
    return {
        "command": heredoc(script),
        "working_subdir": "analysis",
        "expected_exit_code": 0,
        "observed_summary": summary,
    }

submission = {
    "ticket_decisions": [
        {
            "ticket_id": "tkt_c6e58dba8ea7",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Independently verified. I re-ran the counterexample and checked Section 3.3 in full; "
                "no appendix, footnote, limitations passage, or later discussion (Sections 4.2-4.3, Conclusion) "
                "qualifies Equations (10)-(11). Equation (10)'s eta is a binary two-sample classifier "
                "(Pr[eta=1], so dH is at most 2), but the last step of Equation (11) replaces the infimum over "
                "that binary class with -dk(p,q), which is the optimum for a real-valued RKHS scorer over a unit "
                "ball - a different optimisation with no justification in the text. For p=delta_0, q=delta_1 with "
                "Gaussian gamma=100, dk=0.141069 and 2(1+dk)=2.282137, while the separating binary eta attains "
                "loss sum -2 and gives Equation (11)'s middle expression 6.000000 (difference 3.717863 before C1; "
                "C1 is already used as the empirical-estimation term in the first inequality, and with large "
                "samples cannot supply a distribution-dependent 3.718). If the last step is instead read as an "
                "inequality whose slack is absorbed into Theorem 1's constant, that constant must absorb at least "
                "2 (the C0 ideal-risk term and the C1 estimation term described in the text are nonnegative), so "
                "the bound is at least 2 even at zero source risk and zero distance, although a risk probability "
                "cannot exceed 1 - i.e. vacuous. Either way the sketch does not establish the advertised useful "
                "guarantee (claim C5) that minimising MK-MMD decreases an informative upper bound on target risk. "
                "Calling it a proof sketch does not rescue that guarantee; benchmark table arithmetic is not in dispute."
            ),
            "anchors": tickets["tkt_c6e58dba8ea7"]["anchors"],
            "verification_command": vc(
                t1_script,
                "dk=0.141069; Eq11 RHS without C1 = 2*(1+dk) = 2.282137; Eq10 dH maximum = 2.000000; "
                "binary-eta Eq11 middle expression = 6.000000; difference = 3.717863; "
                "dk=0.000000 -> min theorem RHS with eps_s=0 and forced constant>=2: 2.000000 (>1, trivial)",
            ),
        },
        {
            "ticket_id": "tkt_0ec2707064f3",
            "decision": "CONSENSUS_FLAW",
            "rationale": (
                "Independently verified. DAN's objective (Equation 4, Section 3.1) adds only unconditional "
                "MK-MMD terms between source and target representation distributions at fc6-fc8 to the source "
                "supervised risk; it never uses target labels. I searched the full text for any stated invariance "
                "assumption for the labelling rule given the representation (and checked the discussion, tables and "
                "conclusion; there is no limitations section or appendix qualifying the sentence): none is stated. "
                "The two-point counterexample is realisable at a DAN optimum: the representation h is uniform on "
                "{0,1} in both domains, so every kernel expectation is 0.683940 (Gaussian, gamma=1), population "
                "MMD^2 = 0.000000 for every kernel, and the fc8 prediction marginal is also uniform in both domains, "
                "yet P_s(y=1|h=0)=0 versus P_t(y=1|h=0)=1 (difference 1.0) and the source-perfect classifier scores "
                "0.0 on the target. Matching unconditional distributions at fc6-fc8 therefore cannot in general "
                "bridge the conditional discrepancy, contrary to the Section 3.1 motivation; an extra assumption "
                "such as an invariant labelling rule given the representation would be needed. This is a minor, "
                "localised overstatement of the rationale (claim C5) and does not by itself contradict the reported "
                "benchmark accuracies."
            ),
            "anchors": tickets["tkt_0ec2707064f3"]["anchors"],
            "verification_command": vc(
                t2_script,
                "E_ss k = 0.683940; E_tt k = 0.683940; E_st k = 0.683940; "
                "population MMD^2 = 0.000000; |P_s(y=1|h=0) - P_t(y=1|h=0)| = 1.0; "
                "source-trained classifier accuracy: source=1.0 target=0.0",
            ),
        },
        {
            "ticket_id": "tkt_5e159b143dc6",
            "decision": "CHALLENGED",
            "rationale": (
                "Challenged as overstated and mis-specified. The ticket's 4/12 count uses the nearest rival among "
                "ALL other table rows, including DAN7, DAN8 and DANSK. But Section 4.1 defines the comparison/"
                "baseline methods as TCA, GFK, CNN, LapCNN and DDC, and only then introduces DAN7/DAN8/DANSK "
                "separately as variants of DAN evaluated to study efficacy - they are ablations of the proposed "
                "method, not the comparison methods named in the sentence. The ticket also truncates that sentence "
                "before its carve-out: DAN significantly outperforms on most tasks 'and achieves comparable "
                "performance on the easy transfer tasks, D->W and W->D', so those two exempted tasks should not be "
                "counted as failures (including W->D, LapCNN 99.1 vs DAN 99.0). Even granting the ticket its own "
                "independent-standard-error z>1.96 calculation (Section 4.1 calls the +/- values standard errors), "
                "against the paper-defined baselines DAN beats the nearest baseline significantly on 8/12 tasks "
                "(Table 1: 3/6; Table 2: 5/6) and on 8/10 after removing the author-exempted easy tasks, and has the "
                "highest point estimate on 10/12 (exceptions: exempted W->D and C->A, LapCNN 92.1 vs DAN 92.0). "
                "The 'only 4/12' figure and the title claim that significance is unsupported 'for most individual "
                "tasks' are therefore artefacts of the wrong rival pool and of ignoring the carve-out. The absence "
                "of repetition counts, pairing information or a named test is a reporting incompleteness, but on "
                "the ticket's own reconstructable calculation with the correct comparison set the 'most tasks' "
                "wording is supported; the ticket as written is wrong/overstated and leaves the average-accuracy "
                "claims C1/C2/C4 (whose arithmetic checks out) untouched in any case."
            ),
            "anchors": [
                {
                    "exact_quote": "We compare to a variety of methods: TCA (Pan et al.,\n2011), GFK (Gong et al., 2012), CNN (Krizhevsky et al.,\n2012),\nLapCNN\n(Weston et al.,\n2008),\nand\nDDC\n(Tzeng et al., 2014).",
                    "location": "Section 4.1, Setup (p.6)",
                    "source_kind": "text",
                    "file_path": None,
                },
                {
                    "exact_quote": "In order to study the efficacy of multi-layer adaptation and\nmulti-kernel MMD, we evaluate several variants of DAN:",
                    "location": "Section 4.1, Setup (p.6)",
                    "source_kind": "text",
                    "file_path": None,
                },
                {
                    "exact_quote": "We can observe that DAN significantly outperforms the comparison methods on most\ntransfer tasks, and achieves comparable performance on the\neasy transfer tasks, D →W and W →D, where source and",
                    "location": "Section 4.2, Results and Discussion (p.6)",
                    "source_kind": "text",
                    "file_path": None,
                },
                {
                    "exact_quote": "For baseline methods, we follow the standard procedures\nfor model selection as explained in their respective papers.",
                    "location": "Section 4.1, Setup (p.6)",
                    "source_kind": "text",
                    "file_path": None,
                },
                {
                    "exact_quote": "| LapCNN | 83.6 ± 0.6 | 77.8 ± 0.5 | 80.6 ± 0.4 | 92.1 ± 0.3 | 81.6 ± 0.4 | 87.8 ± 0.4 | 83.9 |",
                    "location": "Table 2, LapCNN row (p.7)",
                    "source_kind": "table",
                    "file_path": None,
                },
                {
                    "exact_quote": "| DAN | 86.0 ± 0.5 | 81.5 ± 0.3 | 82.0 ± 0.4 | 92.0 ± 0.3 | 92.0 ± 0.4 | 90.5 ± 0.2 | 87.3 |",
                    "location": "Table 2, DAN row (p.7)",
                    "source_kind": "table",
                    "file_path": None,
                },
            ],
            "verification_command": vc(
                t3_script,
                "Table1 vs baselines only: top 5/6, z>1.96 3/6; Table2 vs baselines only: top 5/6, z>1.96 5/6; "
                "Combined vs baselines only: top 10/12, z>1.96 8/12; "
                "Excluding author-exempted easy Table1 tasks D->W,W->D: z>1.96 8/10",
            ),
        },
    ],
    "new_meta_tickets": [],
    "notes": (
        "Checked the full parsed text including Sections 4.2-4.3 (Results/Discussion and Empirical Analysis), "
        "Tables 1-3 and footnotes (none recorded for the tables), the Conclusion, and the absence of any appendix, "
        "limitations section or replication files (0 files listed). No passage qualifies Equations (10)-(11) or the "
        "Section 3.1 conditional-distribution sentence, so tickets tkt_c6e58dba8ea7 and tkt_0ec2707064f3 are confirmed. "
        "For tkt_5e159b143dc6 the ticket's rival pool (including DAN's own ablations) and its omission of the author's "
        "easy-task carve-out overstate the case; the standalone check in its verification command uses only the "
        "paper-defined baselines (TCA, GFK, CNN, LapCNN, DDC) with numbers hardcoded from Tables 1-2. "
        "No additional major flaw missed by the reviewer was found that meets the bar for a new meta ticket; "
        "table Average arithmetic in Tables 1-2 reproduces the printed averages and is not in dispute."
    ),
}

out = root / "analysis/pkt_fe765679ba74_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", out)
