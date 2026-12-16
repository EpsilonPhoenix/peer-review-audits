import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_5ad26015aca7/data/papers/arxiv_1506_01497_d5f58ec853")
paper = (root/"parsed/paper.md").read_text()

def A(q, loc, kind):
    assert q in paper, f"ANCHOR NOT FOUND: {q!r}"
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

def C(cmd, obs):
    return {"command": cmd, "working_subdir": "analysis", "expected_exit_code": 0, "observed_summary": obs}

decisions = [
 {
  "ticket_id": "tkt_6cdef031df3b",
  "decision": "CHALLENGED",
  "rationale": "Challenged as overstated and already addressed in the table itself. The arithmetic in the ticket is correct (69.9-68.1=1.8 and 68.5-68.1=0.4, versus 3.0 and 1.6 against the printed 66.9), but the 66.9 cell carries a dagger whose caption footnote in the same table explicitly gives the released-repository Selective Search value of 68.1, so the corrected comparator is disclosed where the table is read. The text makes only qualitative claims that remain true against 68.1: 68.5 is indeed slightly higher (+0.4) and 69.9 is indeed better than the baseline (+1.8), and the text states no numeric +3.0 margin. Presenting the published Girshick value with an explicit daggered correction is at most an ordering/emphasis choice, not a major undisclosed headline flaw; the direction of the shared-system result and even of the unshared result is unchanged.",
  "anchors": [
    A(r"$^\dag$: this number was reported in \cite{Girshick2015a}; using the repository provided by this paper, this result is higher (68.1).", "Experiments on PASCAL VOC, Performance of VGG-16, VOC 2007 VGG-16 results table footnote", "footnote"),
    A(r"| SS | 2000 | 07 | 66.9$^\dag$ |", "VOC 2007 VGG-16 results table (Table 3)", "table"),
    A("Using RPN+VGG, the result is 68.5% for unshared features, slightly higher than the SS baseline.", "Experiments on PASCAL VOC, Performance of VGG-16", "text"),
    A("For the feature-shared variant, the result is 69.9%---better than the strong SS baseline, yet with nearly cost-free proposals.", "Experiments on PASCAL VOC, Performance of VGG-16", "text"),
  ],
  "verification_command": C("""python3 -c "print(f'shared_vs_68.1={69.9-68.1:.1f} unshared_vs_68.1={68.5-68.1:.1f}')" """.strip(), "prints shared_vs_68.1=1.8 unshared_vs_68.1=0.4; both systems remain above the corrected 68.1 baseline"),
 },
 {
  "ticket_id": "tkt_f76e3b749f05",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Consensus flaw (mechanism attribution, not the descriptive scores). I verified the four-step description and the ablation text in full. The unshared run stops after step 2, when the two networks are separate. The shared run then adds step 3, which retrains the RPN-specific layers on detector-tuned features, and step 4, which retrains the Fast R-CNN-specific layers with the shared convolutions fixed, i.e. the final detector is retrained on the new step-3 proposals. The paper attributes the gain to improved proposal quality in step 3, but Table 2 contains plug-in tests holding an SS-trained detector fixed for unshared RPN variants and for RPN+VGG, yet no test holding a fixed detector while swapping shared versus unshared RPN proposals. The 1.2-point ZF gap (59.9-58.7) and 1.4-point VGG gap (69.9-68.5) are therefore the joint effect of sharing, retrained proposal layers, and a retrained detector, so attributing the whole gap to proposal quality alone is not identified. No footnote, appendix, or replication file in the workspace supplies the missing fixed-detector comparison.",
  "anchors": [
    A("To do this, we stop after the second step in the 4-step training process.", "Experiments on PASCAL VOC, ablation experiments on the region proposal network", "text"),
    A("We observe that this is because in the third step when the detector-tuned features are used to fine-tune the RPN, the proposal quality is improved.", "Experiments on PASCAL VOC, ablation experiments on the region proposal network", "text"),
    A("In the third step, we use the detector network to initialize RPN training, but we fix the shared convolutional layers and only fine-tune the layers unique to RPN.", "Faster R-CNN, sharing features, four-step alternating training", "text"),
    A("Finally, keeping the shared convolutional layers fixed, we fine-tune the unique layers of Fast R-CNN.", "Faster R-CNN, sharing features, four-step alternating training", "text"),
    A("| RPN+ZF, shared | 2000 | RPN+ZF, shared | 300 | 59.9 |", "VOC 2007 ZF results and ablation table (Table 2)", "table"),
    A("| RPN+ZF, unshared | 2000 | RPN+ZF, unshared | 300 | 58.7 |", "VOC 2007 ZF results and ablation table (Table 2)", "table"),
  ],
  "verification_command": C("""python3 -c "print(f'zf={59.9-58.7:.1f} vgg={69.9-68.5:.1f}')" """.strip(), "prints zf=1.2 vgg=1.4; these are the joint shared-vs-unshared gaps whose attribution to proposal quality alone is not isolated"),
 },
 {
  "ticket_id": "tkt_3482bc4ba013",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Consensus flaw (minor, auxiliary claim). For the fixed SS-trained detector, Table 2 reports 56.8% with 300 test proposals with duplicate removal, 56.3% with 1000, and 55.2% with the top-ranked 6000 proposals without duplicate removal. Turning duplicate removal off therefore coincides with a twenty-fold proposal-count increase (6000/300) and with drops of 1.6 and 1.1 points, the same magnitude as gaps the paper treats as meaningful elsewhere. There is no same-count comparison, so the effect of duplicate removal alone is not identified despite the hedged wording 'comparable' and 'suggesting'. The accompanying suggestion about reducing false alarms is likewise not backed by any false-alarm count in the table, which reports only mAP. This weakens only the duplicate-removal interpretation, not the main shared-system score.",
  "anchors": [
    A("On the other extreme, using the top-ranked 6000 RPN proposals (without NMS) has a comparable mAP (55.2%), suggesting NMS does not harm the detection mAP and may reduce false alarms.", "Experiments on PASCAL VOC, ablation experiments on the region proposal network", "text"),
    A("| SS | 2000 | RPN+ZF | 300 | 56.8 |", "VOC 2007 ZF results and ablation table (Table 2)", "table"),
    A("| SS | 2000 | RPN+ZF | 1000 | 56.3 |", "VOC 2007 ZF results and ablation table (Table 2)", "table"),
    A("| SS | 2000 | RPN+ZF (no NMS) | 6000 | 55.2 |", "VOC 2007 ZF results and ablation table (Table 2)", "table"),
  ],
  "verification_command": C("""python3 -c "print(f'gap300={56.8-55.2:.1f} gap1000={56.3-55.2:.1f} ratio={6000//300}')" """.strip(), "prints gap300=1.6 gap1000=1.1 ratio=20; count and duplicate-removal status change together"),
 },
 {
  "ticket_id": "tkt_d3b628726d48",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Consensus flaw (minor). Training is stochastic by the paper's own description (random Gaussian initialization of new layers and random sampling of 256 anchors per mini-batch), yet Tables 8 and 9 report a single value per ablation cell and the full text reports no seed, repeated runs, or spread anywhere. The arithmetic is correct: the anchor gap is 0.1 points (69.9 vs 69.8, described as 'as good as'), the loss-weight range over lambda 1 to 100 is 1.0 point (68.9, 69.9, 69.1, described as insensitive), and the score at lambda 0.1 is 2.7 points below the default. The qualifiers 'on this dataset' and the bounded 1-to-100 range limit the scope of the claims but supply no run-to-run variability, which is what an equivalence or insensitivity conclusion requires. The single-run descriptive scores stand; the general equivalence/insensitivity conclusions are overstated. No footnote, appendix, or replication file remedies this.",
  "anchors": [
    A("Using just 3 scales with 1 aspect ratio (69.8%) is as good as using 3 scales with 3 aspect ratios on this dataset, suggesting that scales and aspect ratios are not disentangled dimensions for the detection accuracy.", "Experiments on PASCAL VOC, sensitivities to hyper-parameters", "text"),
    A(r"This demonstrates that the result is insensitive to $\lambda$ in a wide range.", "Experiments on PASCAL VOC, sensitivities to hyper-parameters", "text"),
    A(r"when $\lambda$ is within a scale of about two orders of magnitude (1 to 100)", "Experiments on PASCAL VOC, sensitivities to hyper-parameters", "text"),
    A("Instead, we randomly sample 256 anchors in an image to compute the loss function of a mini-batch", "Faster R-CNN, training region proposal networks", "text"),
    A("We randomly initialize all new layers by drawing weights from a zero-mean Gaussian distribution with standard deviation 0.01.", "Faster R-CNN, training region proposal networks", "text"),
  ],
  "verification_command": C("""python3 -c "l={0.1:67.2,1:68.9,10:69.9,100:69.1}; print(f'anchor_gap={69.9-69.8:.1f} lambda_range_1_100={max(l[1],l[10],l[100])-min(l[1],l[10],l[100]):.1f} lambda0.1_gap={l[10]-l[0.1]:.1f}')" """.strip(), "prints anchor_gap=0.1 lambda_range_1_100=1.0 lambda0.1_gap=2.7; single-run gaps invoked for equivalence/insensitivity language with no reported variability"),
 },
]

sub = {
 "ticket_decisions": decisions,
 "new_meta_tickets": [],
 "notes": "I inspected the full paper text, all footnotes in the text and table captions, and Tables 2, 3, 4, 6, 7, 8, 9 and 10 (there are no appendices and no replication files in the workspace). Per-class APs in Tables 6 and 7 average to the reported mAPs within rounding, and the remaining ablation arithmetic (one-stage vs two-stage, anchors, lambda) checks out, so I found no additional major flaw in the assigned scope meeting the threshold for a new meta ticket. Decision summary: tkt_6cdef031df3b CHALLENGED (daggered 68.1 correction disclosed in the same table caption and qualitative text claims survive it); tkt_f76e3b749f05, tkt_3482bc4ba013 and tkt_d3b628726d48 CONSENSUS_FLAW (mechanism confound, duplicate-removal confound, and single-run equivalence/insensitivity language respectively, none addressed elsewhere in the paper)."
}
out = root/"analysis/pkt_2151385d9a9a_submission.json"
out.write_text(json.dumps(sub, indent=2, ensure_ascii=False)+"\n")
print("wrote", out)
print("decisions", [(d["ticket_id"], d["decision"]) for d in decisions])
