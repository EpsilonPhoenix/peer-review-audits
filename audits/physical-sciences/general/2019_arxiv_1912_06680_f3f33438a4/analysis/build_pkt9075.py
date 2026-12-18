import json, subprocess, sys
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_f75354a16b38/data/papers/arxiv_1912_06680_f3f33438a4")
paper_text = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")
OUT = ROOT / "analysis/pkt_9075e9a3b599_submission.json"

def stdout_of(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout.strip()

def anchor(quote, location, kind="text"):
    assert quote in paper_text, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind}

arena_script = """# Numbers hardcoded from the Human Evaluation section: 7,257 total games,
# 7,215 wins including abandoned games, 3,140 abandoned wins, 42 games lost.
total_games = 7257
wins_including_abandoned = 7215
abandoned_wins = 3140
losses = 42
assert wins_including_abandoned + losses == total_games
completed_wins = wins_including_abandoned - abandoned_wins
completed_games = total_games - abandoned_wins
print(f"wins_plus_losses={wins_including_abandoned + losses} total_games={total_games}")
print(f"headline_win_rate={wins_including_abandoned / total_games * 100:.4f}%")
print(f"abandoned_share_of_wins={abandoned_wins / wins_including_abandoned * 100:.4f}%")
print(f"abandoned_share_of_total={abandoned_wins / total_games * 100:.4f}%")
print(f"completed_wins={completed_wins} completed_games={completed_games}")
print(f"completed_games_win_rate={completed_wins / completed_games * 100:.4f}%")
print(f"headline_minus_completed={(wins_including_abandoned / total_games - completed_wins / completed_games) * 100:.4f} percentage points")
"""

hero_script = """# Numbers hardcoded from the Dota section: 17 supported heroes out of a normal pool of 117.
supported_heroes = 17
normal_pool = 117
missing_heroes = normal_pool - supported_heroes
print(f"supported={supported_heroes}/{normal_pool} = {supported_heroes / normal_pool * 100:.4f}%")
print(f"missing={missing_heroes}/{normal_pool} = {missing_heroes / normal_pool * 100:.4f}%")
print("scripted_categories=item_and_ability_purchase_order,courier_control,reserve_items count=3")
"""

bo3_script = """# Numbers hardcoded from Human Evaluation: a best-of-three won 2-0, so 2 wins in 2 played games.
from scipy.stats import beta
wins = 2
played = 2
for p in [0.5, 0.4, 0.3, 0.2]:
    print(f"sweep_probability_if_true_win_chance={p:.1f}: {p ** 2:.4f}")
lower_95 = beta.ppf(0.025, wins, played - wins + 1)
upper_95 = 1.0 if wins == played else beta.ppf(0.975, wins + 1, played - wins)
print(f"exact_95pct_interval_for_2_wins_in_2=[{lower_95:.4f}, {upper_95:.4f}]")
"""

reaction_script = """# Numbers hardcoded from the paper: engine 30 frames/sec, agent acts every 4th frame,
# agent reaction 217ms, typical human visual reaction about 250ms.
fps = 30
frames_per_action = 4
agent_ms = 217
generic_human_ms = 250
timestep_ms = 1000 * frames_per_action / fps
print(f"action_timestep_ms={timestep_ms:.4f}")
print(f"agent_reaction_in_timesteps={agent_ms / timestep_ms:.4f}")
print(f"difference_ms={generic_human_ms - agent_ms}")
print(f"agent_below_generic_human={(generic_human_ms - agent_ms) / generic_human_ms * 100:.4f}%")
"""

tickets = [
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Headline Arena win rate counts thousands of abandoned games as wins",
        "headline": "More than two-fifths of the celebrated Arena wins were abandoned games, not games played to the finish.",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The paper reports 7,257 Arena games with 99.4% won, and elsewhere repeats that 99.4% figure without explaining the counting rule. Its own note says 3,140 of the 7,215 wins were games that human players abandoned, sometimes right after the hero draft and before the main game began, and that those abandoned games were counted as wins for the AI. Games played to a finish therefore numbered 4,117, with 4,075 wins and 42 losses, which is 98.98% won. The AI still dominates games that were actually completed, but the headline mixes abandoned starts with completed wins, and one summary passage describes the percentage as a share of human players rather than a share of games.",
        "anchors": [
            anchor("In total, Five played 3,193 teams in 7,257 total games, winning 99.4%", "Experiments and Evaluation > Human Evaluation"),
            anchor("even abandoning games right after an unfavorable hero selection draft before the main game begins.", "Experiments and Evaluation > Human Evaluation (note on abandoned games)", "footnote"),
            anchor(r"\openaifive does not abandon games, so we count abandoned games as wins for \openaifive. These abandoned games (3140 of the 7215 wins)", "Experiments and Evaluation > Human Evaluation (note on abandoned games)", "footnote"),
            anchor(r"\openaifive won 99.4% of over 7000 games.", "Introduction"),
            anchor("and 99.4% of human players during a multi-day online showcase", "Experiments and Evaluation"),
        ],
        "math_or_logic_trace": "The totals reconcile: 7,215 wins + 42 losses = 7,257 games, and 7,215 / 7,257 = 99.4212%. The flaw is the definition of a win, not addition. Abandoned games are 3,140 / 7,215 = 43.5204% of all claimed wins and 43.2686% of all counted games. Removing them from both counts gives (7,215 - 3,140) / (7,257 - 3,140) = 4,075 / 4,117 = 98.9798% won among completed games, only 0.4414 percentage points below the headline rate. So dominance in completed games survives, but 43.5% of the claimed wins were not games played to a finish, and the unqualified repetitions (including one phrased as a share of human players, not games) overstate what the 99.4% counts.",
        "verification_script": arena_script,
        "verification_stdout": stdout_of(arena_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Wins in a restricted version are presented as wins in the full game",
        "headline": "The AI beat the champions in a simplified version with far fewer heroes and some hand-scripted choices, not in the unrestricted game.",
        "impact_tier": "major",
        "claim_ids": ["C1", "C2"],
        "direction": "weakens",
        "summary": "Headline passages say that beating Team OG shows play at the highest level and superhuman performance. Elsewhere the paper states that its system used only 17 of the normal 117 heroes, omitted items that let a player control extra units at the same time, and left the order of item and ability purchases, courier control, and which items to keep in reserve to hand-written rules rather than the learned policy. It also received an organized list of game facts for the whole map at once, while a person must click around the map to gather the same facts, and the paper offers only its belief that this difference does not significantly bias the comparison. The result shows very strong play in the restricted version that was actually tested; the headline wording, without that qualification, claims more about the full game than the test covered.",
        "anchors": [
            anchor(r"By defeating the \dota world champion (Team OG), \openaifive demonstrates that self-play reinforcement learning can achieve superhuman performance on a difficult task.", "Abstract"),
            anchor(r"\item Subset of 17 heroes --- in the normal game players select before the game one from a pool of 117 heroes to play; we support 17 of them.", "Dota section"),
            anchor(r"\item No support for items which allow a player to temporarily control multiple units at the same time (Illusion Rune, Helm of the Dominator, Manta Style, and Necronomicon).", "Dota section"),
            anchor("Certain game mechanics were controlled by hand-scripted logic rather than the policy: the order in which heroes purchase items and abilities, control of the unique courier unit, and which items heroes keep in reserve.", "Playing Dota using AI"),
            anchor("the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.", "Playing Dota using AI"),
        ],
        "math_or_logic_trace": "Only 17 / 117 = 14.5299% of the normal hero pool was supported; 100 / 117 = 85.4701% of heroes were absent. Four named item types that create extra controlled units were removed, and three listed decision areas (purchase order, courier control, reserve items) were hand-scripted rather than learned. A win in that restricted variant therefore does not, without qualification, identify performance in the full game with all heroes, all items, and all decisions learned. The limitations are acknowledged in the body of the paper, but the abstract-level claims of highest-level and superhuman play omit them.",
        "verification_script": hero_script,
        "verification_stdout": stdout_of(hero_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "A single best-of-three sweep is treated as stronger proof than two games can provide",
        "headline": "Winning two straight games against the champions is suggestive, but by itself it leaves many possibilities open.",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "The champion match finished 2-0, so only two games were played. Two wins cannot pin down how often the AI would win a single game against that particular opponent: even a team with an even chance in each game would sweep two straight 25% of the time, and the standard 95% range for its true per-game win chance after 2 wins in 2 games runs from about 16% to 100%. The paper itself notes that one showmatch does not prove broad understanding, yet its stronger wording says this result demonstrates play at the highest level. The thousands of public Arena games support dominance over the general player pool, but they do not give the same precision about this specific champion opponent.",
        "anchors": [
            anchor("winning a best-of-three (2-0) and demonstrating that our system can learn to play at the highest levels of skill.", "Experiments and Evaluation > Human Evaluation"),
            anchor("While winning a single high-stakes showmatch against the world champion indicates a very high level of skill, it does not prove a broad understanding of the variety of challenges the human community can present.", "Experiments and Evaluation > Human Evaluation"),
        ],
        "math_or_logic_trace": "With 2 wins in 2 played games, the probability of a 2-0 sweep is p^2 for a true per-game win chance p: p=0.5 gives 0.2500, p=0.4 gives 0.1600, p=0.3 gives 0.0900, and p=0.2 gives 0.0400. The exact 95% interval for p after 2 successes in 2 trials is [0.1581, 1.0000] (lower bound = square root of 0.025). The 2-0 result is therefore consistent with anything from well below even odds to near-certain winning against OG specifically, so on its own it cannot demonstrate the highest level; it is one suggestive match, with the broader Arena evidence covering mainly non-champion opponents.",
        "verification_script": bo3_script,
        "verification_stdout": stdout_of(bo3_script),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Reaction-time comparison mixes unlike ways of seeing and acting",
        "headline": "The faster reaction number compares a system fed game facts directly with a generic human laboratory number, not with professional players in the game.",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "After calling reaction time the key measure of human skill in this game, the paper gives 217 milliseconds for the AI and about 250 milliseconds for typical human visual reaction, while admitting that reliable data on professional players are hard to find. The comparison is not like-for-like: the AI receives organized game facts for the whole map at once and acts every fourth video frame, about every 133 milliseconds, whereas a person must look around the screen and click to collect the same information. The 217-millisecond figure may describe the AI's own internal pipeline, but this passage does not establish that the AI reacts faster than professional players responding inside the actual game.",
        "anchors": [
            anchor(r"\openaifive can react to a game event in 217ms on average.", "Experiments and Evaluation > Human Evaluation"),
            anchor(r"It is difficult to find reliable data on \dota professionals' reaction times, but typical human visual reaction time is approximately 250ms\cite{jain2015reaction}.", "Experiments and Evaluation > Human Evaluation"),
            anchor(r"Although the \dota engine runs at 30 frames per second, \openaifive only acts on every 4th frame which we call a {\it timestep}.", "Playing Dota using AI"),
            anchor("the model does get to see all the information available simultaneously every time step, whereas a human needs to actively click to see various parts of the map and status modifiers.", "Playing Dota using AI"),
        ],
        "math_or_logic_trace": "The arithmetic is possible but the comparison is mismatched. At 30 frames per second acting every 4th frame, one action step is 1000 x 4 / 30 = 133.3333 milliseconds, so 217 milliseconds is 1.6275 action steps (plus any pipeline delay) rather than a direct observation-to-response measure comparable to a person's. The stated gap to the generic human figure is 250 - 217 = 33 milliseconds, i.e. 13.2000% below 250. No professional-player in-game reaction benchmark is supplied (the paper says such data are difficult to find), and the AI's whole-map-at-once input differs from a human's click-to-inspect input, so the passage cannot support a like-for-like claim about beating professional reaction times.",
        "verification_script": reaction_script,
        "verification_stdout": stdout_of(reaction_script),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Arena counts: verified 7,215 wins + 42 losses = 7,257 total games and 7,215 / 7,257 = 99.4212%; computed that abandoned games are 43.5204% of claimed wins and that the win rate among completed games only is 4,075 / 4,117 = 98.9798%.",
        "Restricted-game scope: computed 17 / 117 = 14.5299% of the normal hero pool supported (100 heroes missing) and checked the paper's statements on removed multi-unit items, hand-scripted purchasing/courier/reserve decisions, and whole-map-at-once information versus human clicking.",
        "Champion match sample size: computed sweep probabilities p^2 for p = 0.5, 0.4, 0.3, 0.2 and the exact 95% interval [0.1581, 1.0000] for a true per-game win chance after 2 wins in 2 games.",
        "Reaction time: computed the 133.3333-millisecond action step (4 frames at 30 frames/second), 217 milliseconds = 1.6275 steps, and the 33-millisecond (13.2000%) gap to the generic 250-millisecond human figure; no professional in-game benchmark is given in the text.",
        "Rating scale calibration: checked the stated 8.3-point difference corresponding to about 80% wins; under a simple equal-uncertainty normal rating model this implies a scale constant near 6.97 and is not arithmetically impossible, and the figure caption itself labels the human-opponent levels informal and warns that earlier models are disadvantaged by final-environment evaluation, so no separate calibration ticket was opened.",
        "Deterministic forensics report contains no flags, and there are no extracted tables or replication files to re-check; the acknowledgement figure of 39,356 participating players was compared with 3,193 teams but not ticketed on its own because the paper does not define whether participation means queuing, drafting, or playing a counted game.",
    ],
}

OUT.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {OUT} tickets={len(tickets)}")
for t in tickets:
    print("---", t["title"])
    print(t["verification_stdout"])
