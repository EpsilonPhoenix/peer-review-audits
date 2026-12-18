import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_690b7201f8b8/data/papers/arxiv_2204_04799_0fef1cf0db")
paper = (root/"parsed/paper.md").read_text()
def q(s):
    assert s in paper, f"NOT FOUND: {s!r}"
    return s
def anchor(s, loc, kind):
    return {"exact_quote": q(s), "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

script1 = (root/"analysis/check_table4.py").read_text()
script2 = (root/"analysis/check_ablation_confounds.py").read_text()
script3 = (root/"analysis/check_inequality.py").read_text()

stdout1 = """best_row_by_table_header_i_g_j_g=(3, 5, 67.12)
second_row=(1, 12, 67.09)
best_minus_second=0.03
claimed_G_best_1_2_in_rows=False
best_equals_3_5=True
all_layers_1_12_in_rows=True
text_E_best=(3,5) text_G_best=(1,2)"""

stdout2 = """G_single_stored_rows=5 params=3840
E_single_stored_rows=200 params=153600
E_single_over_G_single_stored_ratio=40.0
E_over_G_length_per_task_ratio=4.0
G_ML_stored_rows=10 params=7680
E_ML_stored_rows=600 params=460800
combined_single_stored_rows=205
combined_ML_stored_rows=610
combined_ML_over_combined_single_ratio=2.98"""

stdout3 = """igp=1 iep=3
paper_claim_igp_gt_iep=False
actual_igp_lt_iep=True
G_layers=[1, 2] E_layers=[3, 4, 5]
max_G_lt_min_E=True
overlap=0"""

tickets = [
  {
    "violation_type": "table_arithmetic_error",
    "severity": "high",
    "title": "Appendix search table labels E-Prompt results as G-Prompt results",
    "headline": "A search table swaps the two prompt types, so its best row points to the wrong one",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "The appendix search table is headed with the G-Prompt layer labels, but its bold best row is layers 3 to 5 at 67.12 and the all-layers row (1 to 12) is 67.09. The appendix text assigns exactly those outcomes to the E-Prompt search: it says E-Prompt layers 3 to 5 are best and E-Prompt on all layers is comparable, while G-Prompt layers 1 to 2 are best and using all layers is negative for G-Prompt. Read as labelled, the table therefore says the G-Prompt is best at layers 3 to 5, fully overlapping the E-Prompt range, and nearly tied for best when spread over all layers, which is the opposite of the stated decoupled choice. The two prompt types' labels are swapped in that table, so it cannot support the chosen prompt positions as printed.",
    "anchors": [
      anchor("| $i_g$ | $j_g$ | Avg. Acc |", "Appendix > Searching for multi-layered prompts, search table headings", "table"),
      anchor(r"| \bf3 | \bf5 | \bf67.12 |", "Appendix > Searching for multi-layered prompts, search table best row", "table"),
      anchor("| 1 | 12 | 67.09 |", "Appendix > Searching for multi-layered prompts, search table all-layers row", "table"),
      anchor(r"We discover that $\iep = 3, \jep = 5$ yields the best performance in terms of average accuracy. Note that when we attach \eprompt to every MSA layer ($\iep = 1, \jep = 12$), it actually leads to comparable accuracy.", "Appendix > Searching for multi-layered prompts, E-Prompt search results", "appendix"),
      anchor(r"We discover that $\igp = 1, \jgp = 2$ leads to best average accuracy. Moreover, simply share all MSA layers results in overall negative effect on the accuracy.", "Appendix > Searching for multi-layered prompts, G-Prompt search results", "appendix"),
    ],
    "math_or_logic_trace": "Max over the printed search-table rows (headed i_g, j_g) is (3,5,67.12); second is (1,12,67.09), a 0.03-point gap. The claimed G-Prompt best (1,2) is absent from those rows, while (3,5) and (1,12) are exactly the values the appendix text attributes to the E-Prompt search. Hence, as labelled, the table's best G-Prompt range would be 3-5 and all-layers G-Prompt would be essentially tied for best, contradicting the text claim that G-Prompt best is 1-2 and that sharing all layers is negative for G-Prompt. The verification script recomputes the maximum and runner-up from the hardcoded rows and prints best_minus_second=0.03, claimed_G_best_1_2_in_rows=False, best_equals_3_5=True.",
    "verification_script": script1,
    "verification_stdout": stdout1,
    "related_flag_ids": []
  },
  {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "G-versus-E ablation confounds prompt type with length, layer and stored parameter count",
    "headline": "The prompt-type ablation also changes prompt length and total size, so it does not isolate the claimed mechanism",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "On Split ImageNet-R, the G-Prompt-only ablation is a single shared prompt of length 5 at layer 2, whereas the E-Prompt-only ablation is a length-20 prompt kept separately for each of the 10 tasks at layer 5. That is 4 times the length per task and 40 times as many stored prompt rows (200 vs 5) before any sharing difference is considered; the multi-layer versions store 10 G-Prompt rows versus 600 E-Prompt rows. The text nevertheless explains the E-over-G ordering as because the E-Prompt separates task-specific knowledge, explains the combined gain as decoupling, and says multi-layer gains come from adding more prompt parameters, with no length-, layer- or total-size-matched control described. The ablation therefore shows the full system works, but it does not isolate decoupling of task-invariant versus task-specific knowledge as the reason the E-Prompt wins or multi-layer beats single-layer.",
    "anchors": [
      anchor(r"Note that G-P (\gprompt) and E-P (\eprompt) alone represent the optimal single-layered version for each type of prompts ($\igp=\jgp=2, \iep=\jep=5$), while ML represents the optimal multi-layered version ($\igp=1, \jgp=2, \iep=3, \jep=5$).", "Experiments > Ablation study, ablation settings", "text"),
      anchor(r"we set $L_g=5$ and $L_e=20$ for all datasets as well", "Appendix > Experimental details, prompt lengths", "appendix"),
      anchor("dividing the 200 classes randomly into 10 tasks with 20 classes per task", "Experiments > Evaluation benchmarks, Split ImageNet-R construction", "text"),
      anchor(r"\gprompt: $\vg \in \mathbb{R}^{L_g \times D}$ with sequence length $L_g$ and embedding dimension $D$, is a shared parameter for all tasks.", "Method section defining the G-Prompt", "text"),
      anchor(r"$\mathbf{E} = \{\ve_t\}_{t=1}^{T}$ is a set of task-dependent parameters, where $\ve_t \in \mathbb{R}^{L_e \times D}$ has a sequence length of $L_e$", "Method section defining the E-Prompt", "text"),
      anchor(r"Thus, \eprompt alone consistently outperforms \gprompt alone, since \eprompt mitigates forgetting by separating knowledge learned from different tasks.", "Experiments > Ablation study, interpretation", "text"),
      anchor(r"extending both prompts to its multi-layered counterparts helps consistently in all cases, due to the fact that properly adding more prompt parameters through different layers offers more representation power", "Experiments > Ablation study, multi-layer interpretation", "text"),
    ],
    "math_or_logic_trace": "Stored prompt rows = layers x length x (1 shared G-Prompt, or T=10 task-specific E-Prompts). Single-layer: G = 1*5 = 5 rows (3,840 parameters at dimension 768); E = 1*20*10 = 200 rows (153,600 parameters), a 40.0x stored ratio and 4.0x length per task. Multi-layer: G = 2*5 = 10 rows; E = 3*20*10 = 600 rows. Combined stored rows rise from 205 (single) to 610 (multi-layer), a 2.98x ratio. Type, length (5 vs 20), layer (2 vs 5 single; 1-2 vs 3-5 multi-layer), task-specific storage and total parameters all change together, so the stated ordering cannot be attributed specifically to decoupling without a matched control. The script prints these counts and ratios from the hardcoded lengths, task count and dimension 768 stated in the paper.",
    "verification_script": script2,
    "verification_stdout": stdout2,
    "related_flag_ids": []
  },
  {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Printed inequality and appendix wording reverse the G/E layer order",
    "headline": "The text reverses which prompt starts at the shallower layer",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": "The main text says the G-Prompt starting layer is greater than the E-Prompt starting layer, and immediately explains this as the G-Prompt working at shallower layers and the E-Prompt at deeper layers. The settings actually used are G-Prompt layers 1 to 2 and E-Prompt layers 3 to 5, so the G-Prompt starting layer (1) is smaller, not larger, than the E-Prompt starting layer (3); the printed inequality is reversed. The appendix likewise calls the G-Prompt indices for layer 2 the best single-layered E-Prompt setting, even though the main text and appendix identify layer 2 as the best single G-Prompt layer and layer 5 as the best single E-Prompt layer. These reversals do not change the settings used in the benchmarks, but they invert the written justification for placing the two prompt types at different depths.",
    "anchors": [
      anchor(r"In particular, $\igp > \iep$, which suggests that \gprompt captures task-invariant knowledge better at shallower layer, while \eprompt captures task-specific knowledge better at deeper layer.", "Experiments > Exploration of where and how to attach prompts, Position of prompts", "text"),
      anchor(r"empirically set $\igp=1, \jgp=2$, $\iep=3, \jep=5$ for all the setting", "Appendix > Experimental details, chosen prompt layers", "appendix"),
      anchor(r"given that we have $\igp = \jgp = 2$ yields the best performance as a single-layered \eprompt", "Appendix > Searching for multi-layered prompts, G-Prompt search setup", "appendix"),
      anchor(r"since $\iep = \jep = 5$ is the best option in the single layer case", "Appendix > Searching for multi-layered prompts, single-layer E-Prompt choice", "appendix"),
      anchor(r"placing \gprompt at the 2nd MSA layer leads to the best performance", "Experiments > Exploration of where and how to attach prompts, Position of prompts", "text"),
    ],
    "math_or_logic_trace": "Chosen ranges are G = {1,2} and E = {3,4,5}. Therefore igp=1 > iep=3 is False, igp < iep is True, max(G)=2 < min(E)=3 is True, and the overlap is 0 layers, i.e. G is shallower and non-overlapping, opposite to the printed greater-than inequality. Separately, layer 2 is identified for single G-Prompt and layer 5 for single E-Prompt, contradicting the appendix phrase calling igp=jgp=2 the best single-layered E-Prompt. The script prints paper_claim_igp_gt_iep=False, actual_igp_lt_iep=True, max_G_lt_min_E=True and overlap=0.",
    "verification_script": script3,
    "verification_stdout": stdout3,
    "related_flag_ids": []
  }
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Recomputed Table 3 prompting-function differences: Prefix Tuning gains 2.70 accuracy points and 0.78 lower forgetting on Split CIFAR-100, and 3.14 points and 2.13 lower forgetting on Split ImageNet-R, so the direction of that claim and its bolding are arithmetically correct and no ticket was opened for it.",
    "Recomputed the maximum and runner-up of the appendix multi-layer search table and checked them against the appendix text for the E-Prompt search (layers 3-5 best, 1-12 comparable) and the G-Prompt search (layers 1-2 best, all layers negative), finding the heading labels reversed relative to those results.",
    "Checked the chosen layer ranges for overlap and order: G-Prompt layers 1-2 and E-Prompt layers 3-5 do not overlap and G is shallower, contradicting the printed greater-than inequality.",
    "Recomputed stored prompt counts for the ablation settings from the stated lengths (5 and 20), the 10 Split ImageNet-R tasks, and dimension 768, finding 40 times as many stored rows for single-layer E-Prompt as for single-layer G-Prompt and a 2.98 times increase for the combined multi-layer version over the combined single-layer version.",
    "Checked the validation-search margins and scope: the E-Prompt search best beats the all-layers setting by only 0.03 points (about 1.44 images on a 4,800-image validation split), the authors describe that setting as comparable and choose fewer parameters, and the appendix states the search is not exhaustive; these points were checked and not ticketed separately beyond the labelling reversal.",
    "Checked prompt-length search description (a 4 by 4 grid on the Split ImageNet-R validation set) and the transfer statement that the same lengths and positions are used for all datasets; no additional arithmetic contradiction was found in the text values available for those searches.",
    "Reviewed deterministic forensics flags (none reported) and cross-checked claims C3, C4 and C5 against Tables 3 and 4, the ablation settings paragraph, the experimental-details paragraph and the appendix search text before opening tickets."
  ]
}
out = root/"analysis/pkt_faf4fe3edf87_submission.json"
out.write_text(json.dumps(submission, indent=2))
print("wrote", out, "tickets", len(tickets))
for t in tickets:
    print(t["title"])
