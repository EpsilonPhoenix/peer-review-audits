import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_89475d375e85/data/papers/arxiv_2104_14951_1215a45120")
packet = json.loads((root/"packets/pkt_0b821eca8c90/packet.json").read_text())
by_id = {t["ticket_id"]: t for t in packet["visible_tickets"]}

def anchors(tid):
    # reuse R1 anchors verbatim (already exact-character from paper)
    return [ {"exact_quote": a["exact_quote"], "location": a["location"], "source_kind": a["source_kind"], "file_path": a.get("file_path")} for a in by_id[tid]["anchors"] ]

decisions = [
 {
  "ticket_id": "tkt_15946cc0309d",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Independently verified against Table 3 in parsed/paper.md and parsed/tables/table_3.json. Sorted by diffusion steps at c=64 with residual on, T=100->200 lowers LR-PSNR 52.34->52.31 while SSIM (0.74) and LPIPS (0.106) are unchanged at reported precision; sorted by width at T=100, c=64->128 leaves SSIM and LPIPS unchanged with PSNR only +0.02 dB (25.38->25.40); T=100->1000 PSNR gain is only +0.05 dB. The ablation text makes unqualified trend claims ('image quality is enhanced as total diffusion steps increases'; 'larger model width results in better performance') covering the reported metric suite. I checked the full paper including footnotes and found no Discussion/Limitations/appendix, no repeated runs, seed variation, uncertainty, or statement of how many stochastic samples per test image underlie Table 3 rows, and no replication files exist. The possible defense that PSNR is monotonic and endpoints improve does not rescue the unqualified stepwise claim for the full suite (LR-PSNR contradicts it at 100->200) and does not establish expected monotonic gains from single rounded values per setting. This confirms the ticket as scoped; as the ticket notes, it does not by itself overturn the default T=100,c=64 tradeoff choice.",
  "anchors": anchors("tkt_15946cc0309d")
 },
 {
  "ticket_id": "tkt_2a5830796bfe",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Independently verified: Table 3 row 1 (T=100,c=64,residual on) reports 300k steps while row 7 (same T,c,residual off) reports 600k steps, a 2.0x difference, and the stated schedule (learning rate 2e-4 halved every 100k steps) therefore gives different LR trajectories (standalone check: 2 halvings/5.000e-05 vs 5 halvings/6.250e-06). Full-text, footnote, caption and settings check found no defined convergence criterion for the Steps column, no wall-clock or time-to-quality/time-to-threshold measurement for these rows, and no equal-budget run; the generic training UNTIL-converged line and the fixed 300k/400k budgets elsewhere do not operationalize a threshold for row 7, and no replication files exist. The defense that the off-row still loses despite double training supports the direction of the quality gap (which the ticket explicitly does not dispute: PSNR +0.50, SSIM +0.04, LPIPS -0.005, LR-PSNR +0.44 for residual-on) but does not isolate residual prediction's effect on training speed or its effect size at equal budget/schedule from different-quality endpoints. The identification flaw as scoped is therefore confirmed.",
  "anchors": anchors("tkt_2a5830796bfe")
 },
 {
  "ticket_id": "tkt_d070dcdbabd4",
  "decision": "CONSENSUS_FLAW",
  "rationale": "Independently verified the three verbatim mismatches in the Extensions. (1) Text samples latents from q(x_bar|x0) and decodes their mixture by the reverse process, and the paper defines q(x_t|x0)=N(sqrt(alpha_bar_t)x0,(1-alpha_bar_t)I) while reserving N(0,I) for the terminal latent x_T; the Latent Space Interpolation algorithm instead samples both intermediate (t_bar=50) latents from N(0,I). (2) That algorithm computes each reverse step with epsilon_theta(bar{x_t},x_e,t) on the fixed pre-loop interpolated value, whereas the parameterization, Inference algorithm and Content Fusion algorithm all call epsilon_theta(x_t,x_e,t) on the current sample. (3) For the algorithm's independent N(0,I) sources Var(lambda X+(1-lambda)Y)=(lambda^2+(1-lambda)^2)I, i.e. 0.52 at lambda=0.4 and 0.68 at lambda=0.8 vs 1.00 at endpoints, matching the ticket script. I checked footnotes and the rest of the paper (no appendix/limitations/replication) and found no erratum or notation explanation reconciling these. The ticket is correctly scoped to the written specification (a reader following Algorithm box cannot reproduce the described reverse chain) and makes no claim about unpublished code or main SR results, so it is confirmed at minor impact.",
  "anchors": anchors("tkt_d070dcdbabd4")
 },
]
sub = {"ticket_decisions": decisions, "new_meta_tickets": [], "notes": "Meta-review round 2, scope ablation_and_extensions (C4,C5,Table 3). Checked parsed/paper.md in full (no Discussion/Limitations/appendix sections; footnotes address baselines/L1 loss/LR patch source, none address these tickets), parsed/tables/table_3.json, claims.json C4-C5, and forensics.json (0 flags; none of its checks address these logic/specification issues). No replication files are present. Re-ran the standalone arithmetic underlying the tickets (Table 3 differences/steps/LR halvings and lambda-variance factors) and confirmed the numbers; adjudicated the scoped claims including the defenses noted in each rationale. No additional major high-impact flaw missed by R1 was found in the ablation/extensions scope, so new_meta_tickets is empty."}
out = root/"analysis/pkt_0b821eca8c90_submission.json"
out.write_text(json.dumps(sub, indent=2, ensure_ascii=False)+"\n")
print(out)
print([d["ticket_id"]+":"+d["decision"] for d in decisions])
