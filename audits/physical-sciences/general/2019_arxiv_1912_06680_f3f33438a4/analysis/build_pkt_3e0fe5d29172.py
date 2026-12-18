import json, subprocess, sys, re
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_f75354a16b38/data/papers/arxiv_1912_06680_f3f33438a4")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8", errors="replace")
substudies = (root/"raw/latex/section-substudies.tex").read_text(encoding="utf-8", errors="replace")

def norm(s): return re.sub(r"\s+", " ", s).strip()
def check(quote, text, label):
    if norm(quote) not in norm(text):
        raise SystemExit(f"ANCHOR MISSING {label}: {quote[:120]!r}")

script1 = '''import math

# Numbers from Experiments and Evaluation > Batch Size in the paper:
# baseline batch = 123k timesteps, Final Experiment batch = 983k timesteps,
# reported speedup to the TrueSkill 175 threshold = around 2.5x in versions,
# and the Final Experiment took two months.
baseline_k = 123
large_k = 983
speedup_in_versions = 2.5
final_months = 2.0

batch_ratio = large_k / baseline_k
# Total timesteps consumed to reach the same threshold:
# large-batch run uses large_k per version for (baseline_versions / 2.5) versions.
total_timesteps_ratio = batch_ratio / speedup_in_versions
# Power-law exponent implied by speedup = (batch ratio) ** exponent.
exponent = math.log(speedup_in_versions) / math.log(batch_ratio)

print(f"batch ratio 983k/123k = {batch_ratio:.4f}")
print(f"linear-speedup ideal in versions would be {batch_ratio:.2f}x, not 2.5x")
print(f"total timesteps to same threshold, large/small = {batch_ratio:.4f}/2.5 = {total_timesteps_ratio:.4f}")
print(f"implied speedup exponent = {exponent:.4f}")
print(f"two months x 2.5 speedup = {final_months * speedup_in_versions:.1f} months (the stated 5-month figure)")
'''

script2 = '''# Sample-reuse labels in the main text versus measured values in the appendix.
# Main text: "reusing it 8 times may prevent the learning of a competent policy".
# Appendix: the 1/8-rollout run had measured sample reuse around 6.3, and all
# adjusted runs measured between 0.57 and 6.3.
label_top = 8.0
measured_top = 6.3
label_low = 0.5
measured_low = 0.57

print(f"top labelled reuse {label_top:.1f} vs measured {measured_top:.1f}: "
      f"ratio {measured_top/label_top:.4f}, {(measured_top-label_top)/label_top*100:.1f}%")
print(f"low labelled reuse {label_low:.1f} vs measured {measured_low:.2f}: "
      f"ratio {measured_low/label_low:.2f}")

# Reuse was induced by cutting rollout workers by 2x, 4x and 8x (appendix).
# With each rollout worker's production rate stable, simultaneous games scale as 1/factor.
for factor in (2, 4, 8):
    print(f"rollouts cut by {factor}x -> simultaneous games fraction {1/factor:.3f}")
'''

script3 = '''import math

# Horizon section: H = T / (1 - gamma), with T = 0.133 seconds per step.
# Elsewhere the paper states GAE lambda = 0.95 and smoothing over >> 1/lambda = 20 steps.
# GAE weights a reward l steps back by (gamma * lambda) ** l, so the direct
# advantage-trace horizon is T / (1 - gamma*lambda), not T / (1 - gamma).
T = 0.133
lam = 0.95

print(f"GAE lambda = {lam}, 1/(1-lambda) = {1/(1-lam):.1f} steps = {T/(1-lam):.3f} seconds")
for nominal_h in (45, 90, 180, 360, 720):
    gamma = 1 - T / nominal_h
    gae_horizon = T / (1 - gamma * lam)
    print(f"nominal {nominal_h:>3}s: gamma={gamma:.6f}  T/(1-gamma)={T/(1-gamma):6.1f}s  "
          f"T/(1-gamma*lambda)={gae_horizon:.3f}s")

gamma_baseline_reported = 0.9993
print(f"reported baseline gamma=0.9993 gives T/(1-gamma) = {T/(1-gamma_baseline_reported):.1f}s "
      f"and GAE trace horizon = {T/(1-gamma_baseline_reported*lam):.3f}s")

g180 = 1 - T/180
g720 = 1 - T/720
h180 = T/(1-g180*lam)
h720 = T/(1-g720*lam)
print(f"GAE trace horizon change 180s->720s nominal: {h180:.3f}s -> {h720:.3f}s "
      f"({(h720-h180)/h180*100:.2f}% increase) while bare discount horizon quadruples")
steps_6min = 360 / T
print(f"direct GAE weight (gamma*lambda)^steps at 6 minutes (180s nominal): {(g180*lam)**steps_6min:.3e}")
print(f"direct GAE weight (gamma*lambda)^steps at 6 minutes (720s nominal): {(g720*lam)**steps_6min:.3e}")
'''

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(p.stderr)
    return p.stdout.strip()

for s in (script1, script2, script3):
    print(run(s))
    print("---")

tickets = [
  {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Batch-size speedup is confounded by untuned settings and is not a total-compute efficiency gain",
    "headline": "Big batches were tested with settings tuned for a different setup, so the 2.5-fold gain is not a clean effect of batch size alone.",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "The paper reports that a 983k batch reached the early TrueSkill 175 mark about 2.5 times faster, in training versions, than a 123k baseline, and converts that into an expected five months instead of two for the full Final Experiment. That comparison held the learning rate and other settings fixed at the small-scale baseline values for every batch size; the authors disclose they did not tune settings separately for each batch size, and the appendix says this was because they lacked the resources to optimise hyperparameters at each size. Batch size and settings therefore move together, so the 2.5-fold number measures one untuned combination, not the causal effect of batch size alone, and the direction of the bias is unknown because the cited large-batch literature stresses that learning-rate tuning is what makes strong scaling possible. The speed measure is also in versions, with roughly eight times as many machines for the large batch, so reaching the same mark took about 3.2 times as many total timesteps (script-verified below): faster on the wall clock only by spending far more compute, which contradicts the figure caption's claim that higher speedup means training was both faster and more efficient. Finally, the factor was read at an arbitrary early threshold in roughly one-week runs at one-eighth scale, while the paper itself says the speedup appears to grow with TrueSkill and may change later; applying the single early 2.5 factor to the whole two-month run is an extrapolation, not a measurement.",
    "anchors": [
      {"exact_quote": "we ran multiple training runs varying only that parameter", "location": "Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure)", "source_kind": "text", "file_path": None},
      {"exact_quote": "in this ablation study we did not tune hyperparameters such as learning rate separately for each batch size.", "location": "Experiments and Evaluation > Batch Size", "source_kind": "text", "file_path": None},
      {"exact_quote": "\\cleanexpname's batch size (983k time steps) had a speedup factor of around 2.5x over the baseline batch size (123k)", "location": "Experiments and Evaluation > Batch Size", "source_kind": "text", "file_path": None},
      {"exact_quote": "Higher speedup means that training was faster and more efficient.", "location": "Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure)", "source_kind": "text", "file_path": None},
      {"exact_quote": "These runs cover early training (approximately one week) at small scale (8x smaller than \\cleanexpname).", "location": "Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure)", "source_kind": "text", "file_path": None},
      {"exact_quote": "we might expect to wait 5 months for the same result", "location": "Experiments and Evaluation > Batch Size", "source_kind": "text", "file_path": None},
      {"exact_quote": "These four thresholds are chosen arbitrarily; a few are omitted when the uncertainties are too large", "location": "Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure)", "source_kind": "text", "file_path": None},
      {"exact_quote": "Because we do not have the resources to separately optimize these hyperparameters at each individual batch size, we keep all other hyperparameters fixed to those listed under ``baseline'' in \\autoref{table:hyperparams}.", "location": "Appendix > Scale and Data Quality Ablation Details > Batch Size", "source_kind": "appendix", "file_path": "raw/latex/section-substudies.tex"},
    ],
    "math_or_logic_trace": "Batch ratio = 983/123 = 7.9919. Reported speedup in versions at TrueSkill 175 = 2.5, implying a power-law exponent of ln(2.5)/ln(7.9919) = 0.4409, i.e. strongly sublinear. Total timesteps to the same threshold scale as batch size times versions needed, so large/small = 7.9919/2.5 = 3.1967: the large batch consumed about 3.2 times more samples and compute to reach the same early mark, directly contradicting 'faster and more efficient' if efficiency means total compute. The wall-clock conversion 2 months x 2.5 = 5 months additionally assumes (i) the version-time ratio stays 2.5 from TrueSkill 175 to final skill, although the text says the factor appears to increase with TrueSkill and may change later in training, and (ii) one-week, one-eighth-scale, fixed-baseline-hyperparameter runs transfer to the two-month full-scale run whose learning rate and horizon were annealed. Because learning rate was fixed at the baseline value (5e-5 in the baseline table) for all batch sizes, the estimand is 'batch size at baseline settings', not the batch-size scaling effect with settings optimised per size; the signed bias from not tuning is unidentified from the reported runs.",
    "verification_command": None,
    "verification_script": script1,
    "verification_stdout": run(script1),
    "related_flag_ids": []
  },
  {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Sample-reuse test changed game diversity as well as reuse, and its top setting measured 6.3 not 8",
    "headline": "The reuse test changed how many different games were running at once, not just how often data was reused, and its highest setting measured 6.3 rather than 8.",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "The main text attributes a factor-of-two slowdown, and failure at the top setting, to reusing each sample 2-3 times and 8 times. The appendix shows the manipulation was different: sample reuse was raised by cutting the number of rollout workers by factors of 2, 4 and 8 while keeping optimisers fixed, which also cuts the number of simultaneous games and therefore the diversity of training games; the authors themselves flag that diversity effect. The design therefore cannot separate 'the same data was reused more' from 'training saw fewer, more correlated games', yet the main figure caption says the runs varied only that one parameter. The labels are also targets rather than measurements: the run described in the main text as reuse 8 measured about 6.3, and the doubled-rollout run labelled 0.5 measured 0.57 (script below). And because batches are sampled randomly from a buffer, a measured average reuse of 1 does not mean each sample was used once; the appendix notes many samples are used twice and some not at all, so the labelled settings are averages over overlapping distributions, not uniform reuse counts. The direction of the reuse result is large in the figures, but the paper's specific attribution and the '8 times' figure are not what was measured.",
    "anchors": [
      {"exact_quote": "we see that reusing the same data even 2-3 times can cause a factor of two slowdown, and reusing it 8 times may prevent the learning of a competent policy altogether", "location": "Experiments and Evaluation > Data Quality", "source_kind": "text", "file_path": None},
      {"exact_quote": "we ran multiple training runs varying only that parameter", "location": "Experiments and Evaluation > Data Quality (caption to the batch-size, staleness and sample-reuse figure)", "source_kind": "text", "file_path": None},
      {"exact_quote": "so we vary this rate by changing the number of rollout CPU workers and forward pass GPUs while keeping the number of optimizers and everything else fixed.", "location": "Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse", "source_kind": "appendix", "file_path": "raw/latex/section-substudies.tex"},
      {"exact_quote": "To measure the effect of sample reuse we reduced the number of rollouts by 2, 4, and 8x to induce higher sample reuse.", "location": "Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse", "source_kind": "appendix", "file_path": "raw/latex/section-substudies.tex"},
      {"exact_quote": "These adjustments yielded sample reuse measurements between 0.57 and 6.3", "location": "Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse", "source_kind": "appendix", "file_path": "raw/latex/section-substudies.tex"},
      {"exact_quote": "It is important to highlight that adjusting the number of rollouts directly affects the number of simultaneous games being played, which affects the diversity of games that are used for training.", "location": "Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse", "source_kind": "appendix", "file_path": "raw/latex/section-substudies.tex"},
      {"exact_quote": "the run with 1/8th as many rollout workers (sample reuse around 6.3), seems to have converged to less than 75 \\trueskillname", "location": "Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse (caption to the sample-reuse figure)", "source_kind": "appendix", "file_path": "raw/latex/section-substudies.tex"},
      {"exact_quote": "sample reuse 1 just means that on \\emph{average} each sample is used once, but in fact many samples are used twice, and some not used at all.", "location": "Appendix > Scale and Data Quality Ablation Details > Sample Quality - Sampling and Sample Reuse", "source_kind": "appendix", "file_path": "raw/latex/section-substudies.tex"},
    ],
    "math_or_logic_trace": "Manipulation check: labelled top setting 8.0 vs measured 6.3 gives ratio 0.7875, i.e. 21.3% below the value quoted in the main text; labelled low setting 0.5 vs measured 0.57 is 14% above label (script). Causal check: reuse was induced only by scaling rollout workers down by 2x, 4x and 8x at fixed optimiser count, so simultaneous games (and hence game diversity and sample correlation) scale down by the same factors (1/2, 1/4, 1/8) together with reuse; no arm holds diversity fixed while varying reuse (e.g. by re-consuming a fixed buffer), so the reuse coefficient is not identified separately from diversity. Distribution check: with random buffer sampling, mean reuse r is an average over a count distribution (reuse 1 still includes samples used twice and samples used zero times, per the appendix), so statements of the form 'each sample is used 8 times' overstate what the treatment was, independent of the 6.3-vs-8 discrepancy.",
    "verification_command": None,
    "verification_script": script2,
    "verification_stdout": run(script2),
    "related_flag_ids": []
  },
  {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Long-horizon experiment does not show accurate credit assignment over 6-12 minutes",
    "headline": "Changing the discount horizon of an already-trained agent does not prove it can assign credit 6 to 12 minutes ahead, because its advantage smoothing still decays over about twenty steps.",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "The paper defines a reward horizon from the discount factor alone, T over (1 minus gamma) with T equal to 0.133 seconds, resumes an already highly trained agent at longer horizons, observes higher win rates against the agent it resumed from, and concludes the optimiser could accurately assign credit over long time scales and learn actions maximising rewards 6-12 minutes ahead. That derivation omits the paper's own advantage-smoothing parameter: with GAE lambda equal to 0.95, the direct weight given to a reward when scoring an earlier action decays as (gamma times lambda) to the power of the steps in between, giving a trace horizon of only about 2.6 seconds, and quadrupling the nominal discount horizon from 180 to 720 seconds changes that direct trace horizon by only about one percent (script below). Long-range influence could still arrive indirectly through the bootstrapped value network, but then win rate alone cannot show that credit was assigned accurately at 6-12 minutes rather than the change in discount simply shifting the value targets, the effective objective and optimisation variance for a pre-trained agent. The caption itself expects long-horizon planning to be present in the skilled resumed agent but not in from-scratch agents, so the experiment also cannot support a general claim about learning long-horizon credit assignment from scratch. No game counts, replicates or credit-assignment measure are reported for this panel.",
    "anchors": [
      {"exact_quote": "we study the time horizon over which our agent discounts rewards, defined as", "location": "Experiments and Evaluation > Long term credit assignment", "source_kind": "text", "file_path": None},
      {"exact_quote": "Here $\\gamma$ is the discount factor \\cite{schulman2016gae} and $T$ is the real game time corresponding to each step (0.133 seconds).", "location": "Experiments and Evaluation > Long term credit assignment", "source_kind": "text", "file_path": None},
      {"exact_quote": "We resume training from a trained agent using different horizons (we expect long-horizon planning to be present in highly-skilled agents, but not from-scratch agents).", "location": "Experiments and Evaluation > Long term credit assignment (caption to the horizon figure)", "source_kind": "text", "file_path": None},
      {"exact_quote": "The base agent was trained with a horizon of 180 seconds ($\\gamma=0.9993$), and we include as a baseline continued training at horizon 180s.", "location": "Experiments and Evaluation > Long term credit assignment (caption to the horizon figure)", "source_kind": "text", "file_path": None},
      {"exact_quote": "we see that resuming training a skilled agent using a longer horizon makes it perform better, up to the longest horizons we explored (6-12 minutes).", "location": "Experiments and Evaluation > Long term credit assignment", "source_kind": "text", "file_path": None},
      {"exact_quote": "This implies that our optimization was capable of accurately assigning credit over long time scales, and capable of learning policies and actions which maximize rewards 6-12 minutes into the future.", "location": "Experiments and Evaluation > Long term credit assignment", "source_kind": "text", "file_path": None},
      {"exact_quote": "Because we use GAE with $\\lambda=0.95$, the GAE rewards need to be smoothed over a number of timesteps $\\gg1/\\lambda=20$; using 256 timesteps causes relatively little loss.", "location": "Training System (discussion of generalised advantage estimation)", "source_kind": "text", "file_path": None},
    ],
    "math_or_logic_trace": "Paper's horizon: H = T/(1-gamma), T = 0.133s. For nominal H = 180s, gamma = 1 - 0.133/180 = 0.999261 (reported as 0.9993, which itself gives 190.0s, a rounding difference not ticketed). GAE advantage A_t = sum_l (gamma*lambda)^l * delta_{t+l}, so the direct trace horizon is T/(1-gamma*lambda): 2.623s at nominal 180s and 2.651s at nominal 720s, a 1.05% increase while the bare discount horizon quadruples (script output). At a 6-minute lag (2707 steps), the direct GAE weight is 6.825e-62 at nominal 180s and 3.061e-61 at nominal 720s, effectively zero in both cases; any 6-12 minute influence must be bootstrapped through the value function over many training updates, a different mechanism from the stated H formula and one the win-rate panel does not measure. Changing gamma also changes value targets and gradient variance, and the run starts from a pre-trained agent, so the panel identifies 'resuming with a larger discount helped this agent beat its snapshot', not accurate credit assignment over 6-12 minutes or from-scratch long-horizon learning.",
    "verification_command": None,
    "verification_script": script3,
    "verification_stdout": run(script3),
    "related_flag_ids": []
  },
]

# anchor checks
for t in tickets:
    for a in t["anchors"]:
        src = substudies if a["file_path"] else paper
        check(a["exact_quote"], src, a["location"])

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Read the Batch Size, Data Quality and Long term credit assignment sections in full, plus the appendix scale-and-data-quality details and hyperparameter table, and extracted every numerical claim (983k vs 123k, about 2.5x speedup, 5 months, staleness about 8 versions, reuse 2-3x and 8x, factor-of-two slowdown, thresholds 100/125/150/175, horizon 180s with gamma 0.9993, 6-12 minutes).",
    "Recomputed the batch-size arithmetic standalone: 983/123 = 7.9919, total timesteps to the same threshold ratio = 7.9919/2.5 = 3.1967, implied exponent 0.4409, and 2 months x 2.5 = 5.0 months; the 5-month multiplication itself is arithmetically correct, so no ticket was raised on the multiplication, only on its extrapolation and efficiency framing.",
    "Read the batch-size, staleness and sample-reuse figure panels: batch speedup at 983k rises with the chosen threshold (about 1.5x at TrueSkill 100 to about 2.5x at 175) and the 150 curve is absent from the batch panel; staleness speedup falls to roughly 0.5 by measured staleness near 9-10 with downward arrows (threshold never reached) at the largest queue; sample-reuse speedup is already about 0.3-0.4 by measured reuse near 2.5-3. These support the qualitative directions but show the headline factors depend on the arbitrary thresholds the caption acknowledges.",
    "Checked the staleness manipulation in the appendix (artificial rollout queue) and its queue-to-measured-staleness figure, where measured staleness rises roughly one-for-one with queue length on top of a baseline near 1.8; the qualitative claim that staleness near 8-9 versions substantially slows early training is consistent with the panel, so no separate staleness ticket was opened beyond the threshold caveats recorded here.",
    "Checked the sample-reuse manipulation end to end: reuse was induced only by cutting rollout workers 2x/4x/8x (simultaneous games therefore 1/2, 1/4, 1/8), measured reuse spanned 0.57 to 6.3 rather than the labelled 0.5 to 8, and with random buffer sampling the labelled values are averages over a per-sample count distribution.",
    "Recomputed the horizon quantities standalone: T = 0.133s and lambda = 0.95 give a GAE trace horizon T/(1-gamma*lambda) of 2.623s at nominal 180s and 2.651s at nominal 720s (1.05% change), while the reported gamma 0.9993 gives a bare horizon of 190.0s versus the stated 180s, consistent with rounding gamma to four decimals, so no ticket was raised on that rounding.",
    "Checked forensics.json (9 checks run, 0 flags) and confirmed there are no extracted tables or replication files for this scope; the ablation evidence is figure-only, with single runs per condition, a proxy uncertainty built from plus/minus 2 TrueSkill points across four baseline runs, and some threshold curves omitted when uncertainties were too large or fewer than half the runs reached the threshold.",
    "Checked the baseline reproducibility note (four identical-setting baseline runs vary by about 2 TrueSkill points) and the baseline hyperparameter table (learning rate fixed at 5e-5, horizon fixed at 180s for the substudies), confirming that batch-size runs shared the baseline settings rather than per-size tuned settings."
  ]
}

out = root/"analysis/pkt_3e0fe5d29172_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print("wrote", out)
