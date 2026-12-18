import json, subprocess, sys

script_t2 = '''import math

# Reported claim, "Validating Surgery with Final Experiment" section:
# the clean rerun "reached over 98% winrate against the final version" of
# the original agent. No number of head-to-head games is reported there.
# This script shows how much precision the same 98% headline carries at
# different (hypothetical) sample sizes, using a Wilson 95% interval.
reported_rate = 0.98

def wilson_interval(wins, games, z=1.959964):
    p = wins / games
    denominator = 1 + z * z / games
    centre = p + z * z / (2 * games)
    half_width = z * math.sqrt(p * (1 - p) / games + z * z / (4 * games * games))
    return (centre - half_width) / denominator, (centre + half_width) / denominator

for games in (50, 100, 200, 500, 1000):
    wins = round(reported_rate * games)
    low, high = wilson_interval(wins, games)
    print(f"games={games} wins={wins} rate={wins/games:.4f} "
          f"Wilson95=[{low:.4f}, {high:.4f}]")

# Smallest possible sample that is strictly over 98% (one loss):
for games in range(1, 500):
    if (games - 1) / games > 0.98:
        print(f"smallest strict over-98% result with one loss: "
              f"{games-1} wins in {games} games = {(games-1)/games:.4f}")
        break
'''

script_t3 = '''from datetime import date

# Surgery dates listed in the appendix surgery table (Table list-surgeries),
# excluding the opening "Experiment started" row and commented-out rows:
surgery_dates = [
    "2018-08-17", "2018-08-18", "2018-08-26", "2018-09-27", "2018-10-03",
    "2018-10-12", "2018-10-19", "2018-10-24", "2018-11-07", "2018-11-28",
    "2018-12-10", "2018-12-14", "2018-12-20", "2019-01-23", "2019-04-05",
]
print(f"dated post-start changes in appendix surgery list: {len(surgery_dates)}")

# Rerun dates as printed in the two places in the paper:
main_text_days = (date(2019, 6, 12) - date(2019, 5, 18)).days
appendix_days = (date(2019, 7, 12) - date(2019, 5, 18)).days
print(f"main-text rerun dates May 18 to Jun 12, 2019: {main_text_days} days")
print(f"appendix rerun dates May 18 to Jul 12, 2019: {appendix_days} days")

month_days = 365.25 / 12
print(f"claimed counterfactual: 20 surgeries x 2 months = {20 * 2} months")
print(f"listed count at stated 2 months: 15 x 2 = {15 * 2} months")
for count in (20, 15):
    for days, label in ((main_text_days, "main-text dates"),
                        (appendix_days, "appendix dates")):
        print(f"{count} restarts x {days} days ({label}) = "
              f"{count * days / month_days:.2f} months")

five_days = (date(2019, 4, 22) - date(2018, 6, 30)).days
print(f"original run Jun 30, 2018 to Apr 22, 2019: {five_days} days "
      f"= {five_days / 7:.2f} weeks")
print(f"weeks per surgery at 20 surgeries: {five_days / 7 / 20:.2f}")
'''

def run_script(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip("\n")

out2 = run_script(script_t2)
out3 = run_script(script_t3)
print("---T2 stdout---"); print(out2)
print("---T3 stdout---"); print(out3)

def anchor(q, loc, kind="text", fp=None):
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": fp}

SEC_SURGERY = "Training System > Continual Transfer via Surgery"
SEC_VALID = "Experiments and Evaluation > Validating Surgery with cleanexpname"
SEC_EXP = "Experiments and Evaluation"

tickets = [
  {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Clean rerun cannot validate lossless surgery or the restart counterfactual",
    "headline": "Retraining once at the end, with everything already learned, cannot show that carrying the model forward lost nothing along the way.",
    "impact_tier": "major",
    "claim_ids": ["C3", "C4"],
    "direction": "weakens",
    "summary": ("The paper presents the from-scratch rerun as validation that surgery saved time and worked without loss of performance. "
      "But that rerun was done only after the original ten-month run, using the final game version, network design, code and settings that the original run itself had produced; the authors state that running it from the start was impossible without those lessons. "
      "No version of the agent was restarted at an actual change point for comparison, and the hypothetical restart curve in the surgery comparison figure simply assumes the learning curve would have been identical after every restart, even though each intermediate restart would only have needed to regain the skill reached at that earlier, simpler stage. "
      "The rerun also finished ahead of the surgery-trained agent, which the authors say plateaued at a weaker level than the from-scratch agent, the opposite pattern from a clean demonstration that nothing was lost, and that gap is entangled with the different end-of-training schedule. "
      "So the rerun shows the final recipe can beat the final surgery-trained agent; it does not isolate how much skill, if any, was lost or saved at each surgery, which is the claim it is presented as validating."),
    "anchors": [
      anchor("In order to validate the time and resources saved by our surgery method (see \\autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.", SEC_VALID),
      anchor("The ideal option would be to run \\cleanexpname-like training from the very start, but this is impossible --- the \\openaifive curve represents lessons learned that led to the final codebase, environment, etc., without which it would not be possible to train \\cleanexpname.", SEC_VALID + " (caption to the surgery comparison figure)"),
      anchor("skill (assuming pessimistically that the curve would be identical to \\openaifive).", SEC_VALID + " (caption to the surgery comparison figure)"),
      anchor("Surgery enabled continuous training without loss in performance (see \\autoref{fig:rerun-graphs}).", SEC_SURGERY),
      anchor("However, the model ultimately plateaued at a weaker skill level than the from-scratch model was able to achieve.", SEC_VALID),
      anchor("\\cleanexpname continued to improve beyond \\openaifive's skill, and reached over 98% winrate against the final version of \\openaifive.", SEC_VALID),
    ],
    "math_or_logic_trace": ("Validation logic: to show surgery preserved performance and saved restart time, one needs either (a) skill measured immediately before and after each surgery in a common setting, or (b) a matched arm restarted at change points and trained to the same targets. "
      "The single rerun provides neither: it starts only at the end, with the final environment, architecture and hyperparameters that were themselves learned during the surgery trajectory (authors state the from-start version was impossible without those lessons), so any difference from the original agent combines surgery effects with final-recipe knowledge and schedule differences. "
      "The 40-month counterfactual additionally assumes every intermediate restart would have taken as long as retraining all the way to final skill (identical curve), although intermediate restarts would only have needed to reach intermediate skill in earlier, simpler versions of the task. "
      "The rerun beating the surgery-trained final agent, described as having plateaued weaker, is evidence of a cumulative gap relative to fresh final-recipe training, not evidence of zero loss."),
    "verification_command": None,
    "verification_script": None,
    "verification_stdout": None,
    "related_flag_ids": [],
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "Over-98% winrate reported without a game count at an outcome-dependent stopping point",
    "headline": "The headline win rate over the old agent has no game count behind it, and training was stopped right when that line was crossed.",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "summary": ("For the key rerun result the paper gives only that the clean agent reached over 98% wins against the final original agent, with no number of head-to-head games, win-loss split, or uncertainty range, and it says training was ceased at that point before the settings had been fully annealed to their final values. "
      "A percentage without its denominator cannot be audited: as the verification script shows, 49 wins in 50 games and 980 wins in 1,000 games both give 98% but their 95% Wilson ranges run from about 0.90 to 0.97 at the lower end. "
      "Stopping as soon as a monitored score crosses a target also makes the reported value a selected crossing snapshot rather than a measurement at a pre-set final checkpoint. "
      "This does not overturn the direction of the result — even the small-sample cases above still favour the rerun — but the exact 'over 98%' figure, the paper's sole quantitative endpoint for the rerun comparison, is unverifiable as reported."),
    "anchors": [
      anchor("\\cleanexpname continued to improve beyond \\openaifive's skill, and reached over 98% winrate against the final version of \\openaifive.", SEC_VALID),
      anchor("We wanted to validate that our final code and hyperparameters would reproduce \\openaifive performance, so we ceased training at that point.", SEC_VALID),
      anchor("We believe \\cleanexpname would have continued improving, both because of its upward trend and because we had yet to fully anneal hyperparameters like learning rate and horizon to their final \\openaifive settings.", SEC_VALID),
    ],
    "math_or_logic_trace": ("Reported rate = 0.98 with undisclosed denominator n. Wilson 95% intervals for exactly 98% observed wins: n=50 (49 wins) [0.8950, 0.9965]; n=100 (98) [0.9300, 0.9945]; n=500 (490) [0.9636, 0.9891]; n=1000 (980) [0.9693, 0.9870] (script output). "
      "The smallest sample that can be strictly over 98% at all is 50 wins in 51 games. "
      "Because training was ceased at the crossing point rather than at a pre-set checkpoint with a pre-set evaluation size, the reported crossing value is also subject to selection (first-crossing) optimism. "
      "Hence precision of the headline endpoint cannot be assessed from the paper, although the sign of the comparison (rerun ahead) survives these illustrative sample sizes."),
    "verification_command": None,
    "verification_script": script_t2,
    "verification_stdout": out2,
    "related_flag_ids": [],
  },
  {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Forty-month counterfactual inputs conflict with the paper's own surgery list and rerun dates",
    "headline": "The forty-month figure multiplies twenty restarts by two months each, but the paper lists fifteen major changes and gives the rerun two different spans.",
    "impact_tier": "major",
    "claim_ids": ["C3", "C4"],
    "direction": "weakens",
    "summary": ("The 40-month headline is simple arithmetic: twenty major surgeries times the rerun's stated two months. "
      "The paper's own appendix surgery list, described as all successful surgeries and major environment changes, contains fifteen dated changes after the opening start row, not twenty, and the main text dates the rerun 18 May to 12 June 2019 (25 days) while also calling it two months, whereas the appendix compute note dates it 18 May to 12 July 2019 (55 days). "
      "Using the listed fifteen changes gives 30 months at two months each, or about 27 months at 55 days each — still well above the actual ten months, but roughly a quarter to a third below the headline. "
      "The pace is also described inconsistently, as about one surgery per two weeks and as changing the environment every week, which over the roughly 42-week original run would imply about forty-two changes rather than twenty. "
      "The direction of the saving survives these corrections; the precise 40-month figure does not follow from the paper's own list and dates."),
    "anchors": [
      anchor("As a naive comparison, if we had trained from scratch after each of our twenty major surgeries, the project would have taken 40 months instead of 10 (in practice we likely would have made fewer changes).", SEC_VALID),
      anchor("\\cleanexpname took 2 months and $150\\pm5$ \\pflopsday\\ of compute (see \\autoref{fig:rerun-graphs}).", SEC_VALID),
      anchor("In order to validate the time and resources saved by our surgery method (see \\autoref{sec:surgery}), we trained a second agent between May 18, 2019 and June 12, 2019, using only the final environment, model architecture, etc.", SEC_VALID),
      anchor("In the end, we performed over twenty surgeries (along with many unsuccessful surgery attempts) over the ten-month lifetime of \\openaifive (see \\autoref{table:list-surgeries} in \\autoref{appendix:surgery} for a full list).", SEC_SURGERY),
      anchor("This process of surgery successfully allowed us to change the environment every week.", SEC_VALID),
      anchor("between May 18th and July 12th, 2019.", "Appendix > Compute Usage", "appendix", "raw/latex/section-compute.tex"),
      anchor("All successful surgeries and major environment changes performed during the training of \\openaifive.", "Appendix > Surgery (table list-surgeries caption)", "appendix", "raw/latex/section-surgery-details.tex"),
    ],
    "math_or_logic_trace": ("Claimed: 20 restarts x 2 months = 40 months. "
      "Appendix surgery list post-start dated rows = 15 (script enumerates the 15 dates), so 15 x 2 = 30 months. "
      "Rerun span: main-text dates 2019-05-18 to 2019-06-12 = 25 days, not 2 months; appendix compute dates 2019-05-18 to 2019-07-12 = 55 days = 1.81 months. "
      "At 55 days, 15 restarts = 825 days = 27.10 months and even 20 restarts = 36.14 months, both below 40; at the main-text 25 days the figures fall to 12.32 and 16.43 months. "
      "Frequency check: original run 2018-06-30 to 2019-04-22 = 296 days = 42.29 weeks; 20 surgeries imply 2.11 weeks each, contradicting 'every week' (which would imply about 42 changes). "
      "All inputs are hardcoded in the verification script; month = 365.25/12 days."),
    "verification_command": None,
    "verification_script": script_t3,
    "verification_stdout": out3,
    "related_flag_ids": [],
  },
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Read the surgery and rerun sections in full and extracted every numerical claim (twenty major surgeries, over twenty surgeries, about one per two weeks, every 1-2 weeks, every week, 2 months, 150 +/- 5 PFLOP-days, approximately 20% of resources, over 98% winrate, May 18-June 12 2019) with exact wording.",
    "Recomputed the rerun calendar spans from the stated dates (main text: 25 days; appendix compute note: 55 days) and the resulting restart counterfactuals (20x2=40 claimed; 15 listed changes x 2 months = 30; 15 x 55 days = 27.10 months; script-verified).",
    "Counted the dated post-start rows in the appendix surgery list (15 changes, 2018-08-17 to 2019-04-05) against the twenty major surgeries used in the 40-month calculation, and checked the stated change frequency against the 296-day (42.29-week) original run.",
    "Checked the resource-share arithmetic: 150 PFLOP-days is 19.5% of the original agent's 770 +/- 50 PFLOP-days at the championship match (18.3% of the 820 +/- 50 final total), consistent with the stated approximately 20%; no ticket raised on this point.",
    "Extracted the rerun comparison figure's plotted endpoints (original agent ends near cumulative compute 765 PFLOP-days at rating 254; rerun adds about 150 PFLOP-days and ends about 13 rating points higher), consistent with the stated 150 PFLOP-day rerun cost; no ticket raised on the figure-compute correspondence.",
    "Assessed the over-98% endpoint: computed Wilson 95% intervals at illustrative sample sizes (n=50 to 1000) and noted the absence of any reported head-to-head game count or uncertainty in the surgery/rerun section, plus the outcome-dependent stopping point before settings were fully annealed.",
    "Checked forensics.json (0 flags) and confirmed there are no extracted tables or replication files for this scope; verified that the appendix subfiles listed at the end of the paper were consulted for the surgery list and compute dates.",
    "Traced the validation logic end to end: identified that the single end-of-project rerun uses final lessons/code/settings, that no restart-at-change comparison was run, that the hypothetical restart curve assumes an identical learning curve, and that the text itself reports the surgery-trained agent plateaued weaker than the from-scratch agent.",
  ],
}

path = "/tmp/apr-swarm-work/paper_f75354a16b38/data/papers/arxiv_1912_06680_f3f33438a4/analysis/pkt_95ea55ec3cd8_submission.json"
with open(path, "w") as f:
    json.dump(submission, f, indent=2)
print("wrote", path)
