import json, subprocess, tempfile, sys
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_1b10afc740c9/data/papers/arxiv_2010_15277_b35c9fb409")
paper = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")
res = (ROOT / "raw/latex/resources.tex").read_text(encoding="utf-8")
paper_lines = paper.splitlines()
res_lines = res.splitlines()

def pl(n):  # 1-based paper.md line
    return paper_lines[n-1].strip()

def rl(n):
    return res_lines[n-1].strip()

def sub(text, s):
    assert s in text, f"substring/register not found: {s[:100]!r}"
    return s

def run_script(code):
    with tempfile.TemporaryDirectory(prefix="apr_check_") as td:
        p = Path(td) / "verify.py"
        p.write_text(code, encoding="utf-8")
        r = subprocess.run([sys.executable, str(p)], cwd=td, capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()

S1 = r'''
# Numbers transcribed from the paper itself:
# - CIFAR-100 final-task means (10 runs) from the "More on CIFAR-100" table.
# - VGGFace2 task counts from the main text (25 tasks of 40 classes) and the
#   appendix small-domain table caption (40/25) and its "task 40" row.
# - Method lists transcribed from the VGGFace2 and ImageNet figure legends.
cifar = {  # label: (EWC-E, LwF-E)
    "10/10 fixed": (28.1, 30.8),
    "10/10 growing": (25.4, 27.2),
    "11/50-5 fixed": (42.9, 36.9),
    "11/50-5 growing": (41.7, 34.0),
}
print("CIFAR-100 final EWC-E minus LwF-E (percentage points):")
for label, (ewc, lwf) in cifar.items():
    print(f" {label}: {ewc:.1f} - {lwf:.1f} = {ewc-lwf:.1f}")
text_tasks, text_classes = 25, 40
caption_tasks, caption_classes = 40, 25
table_row_task = 40
print(f"VGGFace2 main text: {text_tasks} tasks x {text_classes} classes = {text_tasks*text_classes}")
print(f"VGGFace2 appendix caption: {caption_tasks} tasks x {caption_classes} classes = {caption_tasks*caption_classes}")
print(f"Appendix table row is 'task {table_row_task}'; task {table_row_task} exists in main-text split: {table_row_task <= text_tasks}")
table_methods = ["FZ-E", "LwF-E", "LwM-E", "iCaRL"]
print(f"Appendix small-domain table methods: {table_methods}; EWC-E present: {'EWC-E' in table_methods}")
print(f"Appendix text comparison EWC-E 70.0 vs LwF-E 43.5: diff = {70.0-43.5:.1f} points")
vgg_fig = ["FT-E", "GD", "EEIL", "LUCIR", "Joint", "EWC-E", "BiC", "IL2M"]
img_fig = ["FT-E", "iCaRL", "EEIL", "LUCIR", "EWC-E", "GD", "BiC", "IL2M"]
print(f"VGGFace2 figure legend contains LwF-E: {'LwF-E' in vgg_fig}")
print(f"ImageNet figure legend contains LwF-E: {'LwF-E' in img_fig}")
print(f"ImageNet figure EWC-E=28.4 vs text-only LwF-E=19.8: diff = {28.4-19.8:.1f} points")
'''.strip()

S2 = r'''
import math
from scipy import stats
# Table "More on CIFAR-100": mean +/- SD over n=10 runs, CIFAR-100.
# GD* / DMC* = with external data; GD / DMC = external data replaced by exemplars.
gd = [
    ("10/10 fixed", 44.6, 1.0, 43.7, 1.6),
    ("10/10 growing", 41.3, 0.7, 40.5, 2.0),
    ("11/50-5 fixed", 44.7, 0.6, 44.5, 1.4),
    ("11/50-5 growing", 43.5, 1.4, 42.4, 1.5),
]
dmc = [
    ("10/10 fixed", 25.9, 1.3, 20.6, 2.8),
    ("10/10 growing", 25.9, 1.3, 15.4, 1.5),
]
def welch(m1, s1, m2, s2, n=10):
    se = math.sqrt(s1*s1/n + s2*s2/n)
    t = (m1-m2)/se
    df = (s1*s1/n + s2*s2/n)**2 / ((s1*s1/n)**2/(n-1) + (s2*s2/n)**2/(n-1))
    return t, 2*stats.t.sf(abs(t), df)
print("GD with external data minus GD with exemplars instead (percentage points):")
for label, m1, s1, m2, s2 in gd:
    t, p = welch(m1, s1, m2, s2)
    print(f" {label}: diff = {m1-m2:.1f}, Welch t = {t:.2f}, p = {p:.3f}")
print("DMC with external data instead of exemplars minus DMC with exemplars instead of external data:")
for label, m1, s1, m2, s2 in dmc:
    t, p = welch(m1, s1, m2, s2)
    print(f" {label}: diff = {m1-m2:.1f} ({100*(m1-m2)/m2:.1f}% relative), Welch t = {t:.2f}, p = {p:.2g}")
'''.strip()

S3 = r'''
# Regularization-methods table, CIFAR-100 (10/10), average accuracy.
print("Growing memory after task 2: FT-E=49.9, LwF-E=51.0, LwM-E=53.7")
print(f" LwF-E minus FT-E = {51.0-49.9:.1f} points")
print(f" LwM-E minus FT-E = {53.7-49.9:.1f} points")
print("Fixed memory after task 5 (the acknowledged LwM-E exception): FT-E=51.7, LwM-E=52.7")
print(f" LwM-E minus FT-E = {52.7-51.7:.1f} points")
print("Final task 10: fixed FT-E=37.9, LwF-E=30.8; growing FT-E=34.6, LwF-E=27.2")
print(f" fixed FT-E minus LwF-E = {37.9-30.8:.1f} points")
print(f" growing FT-E minus LwF-E = {34.6-27.2:.1f} points")
'''.strip()

S4 = r'''
# Regularization-methods table, CIFAR-100 (10/10), exemplar-free (class-IL), average accuracy.
rows = {
    "after task 2": {"LwF": 55.4, "LwM": 57.8, "EWC": 39.8, "PathInt": 41.2, "MAS": 39.9, "RWalk": 40.3},
    "after task 5": {"LwF": 41.6, "LwM": 37.4, "EWC": 21.9, "PathInt": 23.5, "MAS": 22.1, "RWalk": 22.9},
    "after task 10": {"LwF": 30.2, "LwM": 21.9, "EWC": 13.1, "PathInt": 13.6, "MAS": 13.9, "RWalk": 14.0},
}
weight = ["EWC", "PathInt", "MAS", "RWalk"]
for label, vals in rows.items():
    best = max(vals, key=vals.get)
    data_min = min(vals["LwF"], vals["LwM"])
    weight_max = max(vals[k] for k in weight)
    print(f"{label}: best = {best} ({vals[best]:.1f}); LwM minus LwF = {vals['LwM']-vals['LwF']:.1f}; "
          f"lowest data-regularization minus highest weight-regularization = {data_min-weight_max:.1f}")
'''.strip()

out1, out2, out3, out4 = run_script(S1), run_script(S2), run_script(S3), run_script(S4)
print("==S1==\n"+out1+"\n==S2==\n"+out2+"\n==S3==\n"+out3+"\n==S4==\n"+out4)

PAPER = "parsed/paper.md"
RES = "raw/latex/resources.tex"

tickets = [
  {
    "violation_type": "table_arithmetic_error",
    "severity": "high",
    "title": "EWC-E versus LwF-E reversal is not established by the cited VGGFace2 and figure evidence",
    "headline": "The headline VGGFace2 comparison rests on mismatched experiment labels",
    "impact_tier": "major",
    "claim_ids": ["C1", "C2"],
    "direction": "weakens",
    "summary": "The paper concludes that, in several scenarios, the weight-regularization method EWC-E (EWC with stored examples) significantly outperforms the data-regularization method LwF-E (LwF with stored examples). The displays cited for that conclusion do not show it as presented: the CIFAR-100 (10/10) panel shows the opposite at the final task (EWC-E 28.1% versus LwF-E 30.8%), while the VGGFace2 and ImageNet figures do not include LwF-E at all. For VGGFace2 the appendix text compares EWC-E at 70.0% with LwF-E at 43.5%, but the cited appendix table contains no EWC-E result, is captioned for a different split (40 tasks of 25 classes rather than the main text's 25 tasks of 40 classes), and reports accuracy at a nonexistent 'task 40' for a 25-task run. The reversal does hold in the CIFAR-100 (11/50-5) numbers in the More-on-CIFAR table, so the flaw is the broken evidence trail and the unsupported word 'significantly' for VGGFace2/ImageNet, where no spread or test is reported, rather than proof that the reversal never occurs.",
    "anchors": [
      {"exact_quote": sub(paper, "We found that, in several scenarios, weight regularization method EWC-E outperforms data regularization method LwF-E significantly"), "location": "Conclusions, EWC-E versus LwF-E bullet", "source_kind": "text", "file_path": PAPER},
      {"exact_quote": sub(paper, "We divide the 1,000 classes equally into 25 tasks of 40 classes, store 5,000 exemplars in a fixed memory, and train ResNet-18 from scratch."), "location": "Experimental results, smaller domain shift (VGGFace2)", "source_kind": "text", "file_path": PAPER},
      {"exact_quote": sub(paper_lines[505], pl(506)), "location": "Appendix, More on small domain shifts", "source_kind": "appendix", "file_path": PAPER},
      {"exact_quote": sub(paper_lines[506], pl(507)), "location": "Appendix, small-domain table caption", "source_kind": "appendix", "file_path": PAPER},
      {"exact_quote": sub(res, rl(456)), "location": "Small-domain appendix table, method header", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(458)), "location": "Small-domain appendix table, accuracy row", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(424)), "location": "More-on-CIFAR table, EWC-E row", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(433)), "location": "More-on-CIFAR table, LwF-E row", "source_kind": "table", "file_path": RES},
    ],
    "math_or_logic_trace": "1) CIFAR-100 final-task EWC-E minus LwF-E from the More-on-CIFAR table: (10/10) fixed 28.1-30.8=-2.7 points and (10/10) growing 25.4-27.2=-1.8 (opposite direction in the main (10/10) setting whose panel is cited), versus (11/50-5) fixed 42.9-36.9=+6.0 and growing 41.7-34.0=+7.7 (reversal holds there). 2) VGGFace2: paper defines (A/B) as A tasks of B classes. Main text and figure caption use (25/40) and LUCIR accuracy 'after 25 tasks'; appendix table caption uses (40/25) and its row is 'Accuracy at task 40'. Under the main-text split there is no task 40 (40>25), so the table as labelled cannot be the final-task row of the described 25-task run, or the main description is wrong. 3) The appendix small-domain table lists only FZ-E, LwF-E, LwM-E and iCaRL; EWC-E is absent, so the text's EWC-E 70.0% versus LwF-E 43.5% comparison (a 26.5-point gap) cannot be read from the table said to extend the figure, and the VGGFace2 figure legend (FT-E, GD, EEIL, LUCIR, Joint, EWC-E, BiC, IL2M) contains no LwF-E. 4) The ImageNet figure legend likewise contains no LwF-E, so EWC-E 28.4% there can only be compared with the text-only LwF-E 19.8%. No standard deviations or tests are reported for the VGGFace2 (5-run) or ImageNet (25/40) values, so 'significantly' is unsupported for those scenarios as presented.",
    "verification_script": S1,
    "verification_stdout": out1,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "External-data gain called 'rather small' despite a large DMC gain",
    "headline": "External data helps one method a lot, despite being called a small gain",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": "The paper says the gain from distilling with an external dataset is rather small, and repeats that conclusion after comparing the starred (external-data) and unstarred versions. That is correct for GD, where adding external data to stored examples changes accuracy by only 0.2 to 1.1 points. It is not correct for DMC, where external data replaces stored examples: DMC improves from 20.6% to 25.9% with a fixed memory (5.3 points, about 26% relative) and from 15.4% to 25.9% with growing memory (10.5 points, about 68% relative). Those DMC differences are many times the reported run-to-run spread. Lumping an addition (GD: external data on top of exemplars) together with a substitution (DMC: external data instead of exemplars) under one 'rather small' verdict misstates how much external data matters for DMC.",
    "anchors": [
      {"exact_quote": sub(paper, "DMC uses external data instead of exemplars and GD uses both external data and exemplars. We found that the gain obtained by distillation from an external dataset to be rather small."), "location": "Experimental results, On external data", "source_kind": "text", "file_path": PAPER},
      {"exact_quote": sub(paper, "$DMC^*$ obtains an average accuracy of 25.9% on CIFAR-100 (10/10). However, if the auxiliary data is not used, and it uses exemplars instead, performance drops to 20.6%."), "location": "Appendix, More on external data (DMC results)", "source_kind": "appendix", "file_path": PAPER},
      {"exact_quote": sub(paper, "In conclusion, we found that the gain obtained by distillation from an additional dataset is rather small."), "location": "Appendix, More on external data (closing sentence)", "source_kind": "appendix", "file_path": PAPER},
      {"exact_quote": sub(res, rl(429)), "location": "More-on-CIFAR table, DMC with external data row", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(430)), "location": "More-on-CIFAR table, DMC with exemplars row", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(431)), "location": "More-on-CIFAR table, GD with external data row", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(432)), "location": "More-on-CIFAR table, GD without external data row", "source_kind": "table", "file_path": RES},
    ],
    "math_or_logic_trace": "GD (external data added to exemplars): 44.6-43.7=+0.9, 41.3-40.5=+0.8, 44.7-44.5=+0.2, 43.5-42.4=+1.1 points across the four CIFAR-100 columns — genuinely small. DMC (external data substituted for exemplars, per the paper's own description): fixed 25.9-20.6=+5.3 points (+25.7% relative) and growing 25.9-15.4=+10.5 points (+68.2% relative). Using the reported means, standard deviations and n=10 runs per cell, Welch t-tests (treating runs as independent, since per-run paired values are not reported) give t=5.43, p<0.001 for the fixed-memory DMC difference and t=16.7 for the growing-memory difference, versus |t|<=1.70 for every GD difference. A single 'gain ... is rather small' conclusion therefore holds for GD-as-addition but is contradicted by the paper's own DMC-as-substitution numbers; the appendix text itself only quotes the smaller fixed-memory DMC drop (to 20.6%) and never mentions the growing-memory value (15.4%).",
    "verification_script": S2,
    "verification_stdout": out2,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "low",
    "title": "'Only exception' to FT-E superiority omits an LwF-E win in the growing-memory setting",
    "headline": "Plain finetuning is not always better than adding LwF in short runs",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": "Discussing the regularization-methods table, the paper says plain finetuning with stored examples (FT-E) obtains the best results and that the only exception is LwM-E beating FT-E in some short sequences. The table itself contains another short-sequence exception of the same size: with growing memory after task 2, LwF-E scores 51.0% against FT-E at 49.9% (a 1.1-point win), comparable to the acknowledged LwM-E fixed-memory win after task 5 (52.7% versus 51.7%, a 1.0-point win). The main final-task conclusion is unaffected: after task 10 FT-E beats LwF-E in both memory settings (37.9% versus 30.8% fixed; 34.6% versus 27.2% growing). The flaw is the unqualified 'only exception' wording across task horizons.",
    "anchors": [
      {"exact_quote": sub(paper, "The baseline method FT-E obtains the best results, even better than LwF-E"), "location": "Experimental results, On regularization methods", "source_kind": "text", "file_path": PAPER},
      {"exact_quote": sub(paper, "The only exception is LwM-E (originally not proposed with exemplars) that outperforms FT-E in some short sequence cases."), "location": "Experimental results, On regularization methods (exception sentence)", "source_kind": "text", "file_path": PAPER},
      {"exact_quote": sub(res, rl(110)), "location": "Regularization-methods table, exemplar-method header", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(118)), "location": "Regularization-methods table, growing memory after task 2", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(114)), "location": "Regularization-methods table, fixed memory after task 5", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(115)), "location": "Regularization-methods table, fixed memory after task 10", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(120)), "location": "Regularization-methods table, growing memory after task 10", "source_kind": "table", "file_path": RES},
    ],
    "math_or_logic_trace": "Column order in the exemplar block is FT-E, LwF-E, EWC-E, PathInt-E, MAS-E, RWalk, LwM-E. Growing memory after task 2 reads FT-E=49.9, LwF-E=51.0, LwM-E=53.7, so LwF-E minus FT-E = +1.1 points — a short-sequence case where adding LwF to exemplars beats plain finetuning with exemplars, contradicting 'only exception is LwM-E'. Scale comparison: the acknowledged exception (fixed memory after task 5) is LwM-E 52.7 minus FT-E 51.7 = +1.0 points, the same magnitude, so the omitted case cannot be dismissed as smaller than the acknowledged one. Final-task check: fixed 37.9-30.8=+7.1 and growing 34.6-27.2=+7.4 in favour of FT-E, so this is a horizon-wording flaw only; the after-task-10 claim (C2) stands.",
    "verification_script": S3,
    "verification_stdout": out3,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "low",
    "title": "Unqualified 'LwF obtains the best results' fails at the shortest horizon shown",
    "headline": "The best memory-free method depends on how many tasks are learned",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": "The conclusions state that among methods that store no examples, LwF obtains the best results. In the regularization-methods table that is true after tasks 5 and 10, but not after task 2, where LwM leads in both settings: 57.8% versus 55.4% in class-incremental learning and 74.2% versus 72.0% when the task identity is known. The broader conclusion that data-based regularization (LwF and LwM) beats weight-based regularization (EWC, PathInt, MAS, RWalk) holds at every horizon shown, by at least 7.9 points at the final task. The flaw is only the missing horizon qualifier on 'best': for a two-task sequence the table's own winner is LwM, not LwF.",
    "anchors": [
      {"exact_quote": sub(paper, "When comparing exemplar-free methods, LwF obtains the best results (see Table \\ref{tab:regul-methods})."), "location": "Conclusions, first bullet (exemplar-free methods)", "source_kind": "text", "file_path": PAPER},
      {"exact_quote": sub(paper, "each method and setting shows average accuracy at the second, fifth and final tasks to illustrate different sequence lengths"), "location": "Experimental results, On regularization methods (horizon description)", "source_kind": "text", "file_path": PAPER},
      {"exact_quote": sub(res, rl(98)), "location": "Regularization-methods table, exemplar-free header", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(101)), "location": "Regularization-methods table, task-identity-known after task 2", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(106)), "location": "Regularization-methods table, exemplar-free class-incremental after task 2", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(107)), "location": "Regularization-methods table, exemplar-free class-incremental after task 5", "source_kind": "table", "file_path": RES},
      {"exact_quote": sub(res, rl(108)), "location": "Regularization-methods table, exemplar-free class-incremental after task 10", "source_kind": "table", "file_path": RES},
    ],
    "math_or_logic_trace": "Exemplar-free class-incremental standings from the table: after task 2, LwM=57.8 > LwF=55.4 (margin +2.4 for LwM, and LwM carries the bold 'best' marker); after task 5, LwF=41.6 > LwM=37.4 (+4.2); after task 10, LwF=30.2 > LwM=21.9 (+8.3). The task-identity-known block shows the same task-2 reversal (LwM 74.2 > LwF 72.0). Data-versus-weight check at each horizon: lowest of (LwF, LwM) minus highest weight-regularization value = 55.4-41.2=+14.2 (task 2), 37.4-23.5=+13.9 (task 5), 21.9-14.0=+7.9 (task 10), so the data-over-weight conclusion (C1) is intact at all horizons — only the unqualified 'LwF best' ranking needs the 'after longer sequences' qualifier the table itself supports.",
    "verification_script": S4,
    "verification_stdout": out4,
    "related_flag_ids": []
  },
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Cross-checked every final-task value shared between the baselines table, the regularization-methods table, and the More-on-CIFAR table (FT-E, FZ-E, EWC-E, MAS-E, PathInt-E, RWalk, LwM-E, LwF-E in fixed and growing memory) — all agree at task 10.",
    "Recomputed exemplar-free rankings (LwF, LwM versus EWC, PathInt, MAS, RWalk, FT+) after tasks 2, 5 and 10 in both class-incremental and task-identity-known blocks, and the data-versus-weight margins at each horizon.",
    "Recomputed FT-E versus LwF-E and LwM-E differences at tasks 2, 5 and 10 for both memory settings, and at the final task for all four CIFAR-100 columns of the More-on-CIFAR table (including mean +/- SD comparisons over 10 runs).",
    "Computed EWC-E minus LwF-E for all four CIFAR-100 final-task columns and compared them with the VGGFace2, ImageNet and CIFAR figure legends and text values cited for the reversal claim.",
    "Checked VGGFace2 internal consistency: main-text split (25 tasks of 40 classes, accuracy after 25 tasks) against the appendix table caption (40/25), its 'task 40' row, and its method list (FZ-E, LwF-E, LwM-E, iCaRL).",
    "Computed GD-with-external minus GD-without-external and DMC-with-external minus DMC-with-exemplars gains in all four CIFAR-100 columns, with Welch t-tests from the reported standard deviations (n=10 runs).",
    "Verified baseline claims: FT+ over FT and FZ+ over FZ at every task in the baselines table, FZ+ as the strongest exemplar-free baseline, and FT-E over LwF-E at the final task in all four CIFAR-100 columns.",
    "Triaged the deterministic forensics flags (none reported) and confirmed there are no replication files in the workspace to check code against, so all checks were table/figure/text cross-checks with standalone recomputation."
  ]
}

out_path = ROOT / "analysis/pkt_7158c15fe790_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out_path, "tickets:", len(tickets))
