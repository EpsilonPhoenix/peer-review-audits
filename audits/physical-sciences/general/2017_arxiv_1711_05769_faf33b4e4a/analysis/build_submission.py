import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_40d5fe6beafb/data/papers/arxiv_1711_05769_faf33b4e4a")

def anchor(quote, location, kind, path):
    text = (root/path).read_text()
    assert quote in text, f"ANCHOR NOT FOUND in {path}: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": path}

decisions = []

# Ticket 1 - CONSENSUS
decisions.append({
  "ticket_id": "tkt_832380271388",
  "decision": "CONSENSUS_FLAW",
  "rationale": ("Independently verified against the main results table. The sentence is explicitly tied to the 75% pruned initial network, "
    "but Classifier Only minus the table's 75% pruning column is CUBS 36.76-24.95=11.81, Stanford Cars 56.42-15.75=40.67, and Flowers 20.50-9.75=10.75 points, "
    "not the claimed 11.04, 30.41 and 10.41. The claimed CUBS and Flowers values match the 50% column instead (36.76-25.72=11.04; 20.50-10.09=10.41), "
    "and the Cars value matches neither column (50% difference is 38.34). No footnote, appendix, discussion or supplementary note in the workspace explains or corrects this. "
    "The error understates the gains, so it does not invent superiority over Classifier Only, but the paragraph numbers are wrong and appear stale relative to the table."),
  "anchors": [
    anchor(r"When three tasks are added to the 75\% pruned initial network, we achieve errors",
           "Experiments and Results, discussion of the main fine-grained results table (table:results)", "text", "raw/latex/results.tex"),
    anchor(r"At the same time, the errors are reduced by 11.04\%, 30.41\%, and 10.41\% compared to the Classifier Only baseline.",
           "Experiments and Results, discussion of the main fine-grained results table (table:results)", "text", "raw/latex/results.tex"),
    anchor(r"CUBS & 36.76 & 30.42 & 25.72 & 24.95 & 22.57 \\\hline",
           "Experiments and Results, main fine-grained results table (table:results), CUBS row", "table", "raw/latex/results.tex"),
    anchor(r"Stanford Cars & 56.42 & 22.97 & 18.08 & 15.75 & 13.97 \\\hline",
           "Experiments and Results, main fine-grained results table (table:results), Stanford Cars row", "table", "raw/latex/results.tex"),
    anchor(r"Flowers & 20.50 & 15.21 & 10.09 & 9.75 & 8.65 \\\hline\hline",
           "Experiments and Results, main fine-grained results table (table:results), Flowers row", "table", "raw/latex/results.tex"),
  ],
  "verification_command": None
})

# Ticket 2 - CHALLENGED
decisions.append({
  "ticket_id": "tkt_5b466efdc7ee",
  "decision": "CHALLENGED",
  "rationale": ("Overstated and already addressed in the paper as a whole, so it does not sustain a major flaw as stated. Averaging over orderings is explicitly disclosed in the main table caption and text; "
    "Detailed Analysis devotes a subsection to the effect of training order, reports the exact Stanford Cars position errors (16.00, 18.34, 19.91) with an error-bar figure based on 6 runs per value, explicitly notes that Table table:results averages over all orderings, and advises adding the hardest task first. "
    "The supplementary material also publishes the full per-ordering PackNet and LwF tables (3 runs per ordering, 18 total). The very spread arithmetic in the ticket comes from this disclosed analysis, for the 0.50,0.75,0.75 sequence, so the paper does not hide the spread. "
    "The supplement's per-ordering table is for that 0.50 sequence rather than the headline 0.75 column, which is a residual reporting gap, but the ticket provides no 0.75-column per-ordering evidence and mischaracterises an explicitly disclosed average plus a dedicated order-effect analysis as concealment."),
  "anchors": [
    anchor(r"The Pruning columns of Table~\ref{table:results} report the averages of the top-1 errors obtained with our method across these six orderings, with three independent runs per ordering.",
           "Experiments and Results, Multiple fine-grained classification tasks paragraph", "text", "raw/latex/results.tex"),
    anchor(r"Each displayed value and error bar are obtained from 6 different runs.",
           "Detailed Analysis, Effect of training order, Figure fig:training_order_nobias caption", "text", "raw/latex/analysis.tex"),
    anchor(r"the top-1 error increases from 16.00\% to 18.34\% to 19.91\% for the Stanford Cars dataset as we delay its addition to the network.",
           "Detailed Analysis, Effect of training order", "text", "raw/latex/analysis.tex"),
    anchor(r"Note that the results reported in Table~\ref{table:results} are averaged over all orderings for a particular dataset.",
           "Detailed Analysis, Effect of training order", "text", "raw/latex/analysis.tex"),
    anchor(r"These findings suggest that if it is possible to decide the ordering of tasks beforehand, the most challenging or unrelated task should be added first.",
           "Detailed Analysis, Effect of training order", "text", "raw/latex/analysis.tex"),
    anchor(r"Table~\ref{table:pruning_order} shows the errors obtained by adding the datasets in the specified orders.",
           "Supplementary Material, Effect of task ordering on performance", "appendix", "raw/latex/supplementary.tex"),
    anchor(r"The averaged values in the last column correspond to the values under the Pruning: 0.50, 0.75, 0.75 column in Table 2 of the main submission.",
           "Supplementary Material, Effect of task ordering on performance (scope of per-ordering table)", "appendix", "raw/latex/supplementary.tex"),
    anchor(r"Results reported for each ordering are averaged across 3 independent runs, making for a total of 18 runs.",
           "Supplementary Material, Table table:pruning_order caption", "appendix", "raw/latex/supplementary.tex"),
  ],
  "verification_command": None
})

# Ticket 3 - CONSENSUS
decisions.append({
  "ticket_id": "tkt_e77c2bb9a61b",
  "decision": "CONSENSUS_FLAW",
  "rationale": ("Verified. The table overhead 595-562=33 MB matches the ideal packed mask: log2(4)=2 bits per parameter for about 134 million parameters is 33.5 MB, and the text presents 595 MB and 'only 33 MB larger' as the model size. "
    "The paper's own footnote states that in practice masks are stored in a PyTorch ByteTensor (1 byte each) because arbitrary-precision storage is not supported. Even on the most favourable byte interpretation (one combined byte code per parameter) the mask is 134 MB, giving at least 562+134=696 MB, an undercount of at least 101 MB versus the table; per-task byte masks would be larger. "
    "The qualitative claim of being much smaller than 2,173 MB survives (about 3.1x rather than 3.65x), but the exact 595 MB and 33 MB figures describe the idealised packed size, not the stated practical storage. No discussion, appendix or supplementary note defends the table figure as a practical size."),
  "anchors": [
    anchor(r"\# Models (Size) & 1 (562 MB) & 1 (562 MB) & 1 (595 MB) & 1 (595 MB) & {4 (2,173 MB)}",
           "Experiments and Results, main fine-grained results table (table:results), size row", "table", "raw/latex/results.tex"),
    anchor(r"our pruning-based model is much smaller than training separate networks per task (595 MB v/s 2,173 MB), and is only 33 MB larger than the classifier-only baseline.",
           "Experiments and Results, discussion of the main fine-grained results table (table:results)", "text", "raw/latex/results.tex"),
    anchor(r"Thus, we need at most $\log_2(N)$ bits to encode the mask per parameter, instead of 1 bit per task, per parameter.",
           "Approach, Pruning Procedure (mask storage overhead)", "text", "raw/latex/approach.tex"),
    anchor(r"In practice, we store masks inside a PyTorch ByteTensor (1 byte = 8 bits) due to lack of support for arbitrary-precision storage.",
           "Approach, Pruning Procedure (mask storage overhead), footnote on practical mask storage", "footnote", "raw/latex/approach.tex"),
    anchor(r"The layers from \texttt{conv1\_1} to \texttt{fc\_7} contain around 134 M parameters.",
           "Detailed Analysis, Effect of training order (parameter count for the mask calculation)", "text", "raw/latex/analysis.tex"),
  ],
  "verification_command": None
})

submission = {
  "ticket_decisions": decisions,
  "new_meta_tickets": [],
  "notes": ("Adjudicated from the raw LaTeX source in raw/latex/ (results.tex, analysis.tex, approach.tex, supplementary.tex, conclusions.tex), because parsed/paper.md and parsed/tables/table_1.json contain only the CVPR template example, not the PackNet results. "
            "All anchors were checked as verbatim substrings of the cited raw files. No additional major flaw in the assigned main_finegrained_packnet_results scope meeting the meta-ticket threshold (beyond the three R1 tickets) was found, so new_meta_tickets is empty.")
}

out = root / "analysis" / "pkt_f2ffb31f8440_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out}")
print("all anchors verbatim OK")
