"""Standalone audit arithmetic for Graham et al. (2006), DOI 10.1002/chp.47.
All numbers below are hardcoded from the paper text (Introduction, It's All in
the Name, Knowledge Creation / Action Cycle, Figure 1). No local files read.
"""
# Truth-survival partition (Introduction): still valid / obsolete / false
valid, obsolete, false_pct = 60, 19, 21
assert valid + obsolete + false_pct == 100
print(f"truth-survival partition: {valid}+{obsolete}+{false_pct} = {valid+obsolete+false_pct}")

# Action-cycle bullets as listed in the Action Cycle section
action_phases = [
    "Identify a problem that needs addressing",
    "Identify, review, and select the knowledge or research relevant to the problem",
    "Adapt the identified knowledge or research to the local context",
    "Assess barriers to using the knowledge",
    "Select, tailor, and implement interventions to promote the use of knowledge",
    "Monitor knowledge use",
    "Evaluate the outcomes of using the knowledge",
    "Sustain ongoing knowledge use",
]
assert len(action_phases) == 8
print(f"action-cycle phases listed: {len(action_phases)}")

# Knowledge-creation generations as listed (Figure 1 funnel + text)
knowledge_creation = ["knowledge inquiry", "knowledge synthesis", "knowledge tools or products"]
assert len(knowledge_creation) == 3
print(f"knowledge-creation generations: {len(knowledge_creation)}")

# Five dissemination questions listed after Lavis et al. citation
questions = ["What", "To whom", "By whom", "How", "With what effect"]
assert len(questions) == 5
print(f"dissemination questions listed: {len(questions)}")

# Google hit counts as printed (descriptive snapshot; paper derives no ratio/test)
hits = {
    "knowledge translation": 11800,
    "knowledge transfer": 300000,
    "knowledge exchange": 114000,
    "implementation": 59800000,
    "research utilization": 18400,
    "dissemination": 8930000,
    "diffusion": 7020000,
}
assert len(hits) == 7
print(f"Google terms listed: {len(hits)}; total hits = {sum(hits.values()):,}")
print(f"max/min ratio (descriptive only, not used by paper): {max(hits.values())/min(hits.values()):.1f}")

# Distinct ranges use different denominators, so they are not summed by the paper
print("30-45% denominator: patients; 20-25% denominator: care provided (distinct)")
print("ALL AUDIT ARITHMETIC CHECKS PASSED")
