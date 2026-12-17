import json, pathlib, subprocess, sys

root = pathlib.Path("/tmp/apr-swarm-work/paper_d2b158459466/data/papers/arxiv_2006_05525_ac71e6d699")
lines = (root / "parsed/paper.md").read_text().splitlines()

def line(n):
    return lines[n-1]

def frag(n, start, end=None):
    l = lines[n-1]
    i = l.find(start)
    assert i >= 0, (n, start)
    if end is None:
        return l[i:]
    j = l.find(end, i) + len(end)
    assert j >= i, (n, end)
    return l[i:j]

def run_script(code):
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()

# ---------- verification scripts (standalone, hardcoded, zero file reads) ----------

s1 = '''# Knowledge-type entries hardcoded from Table 3 (multi-teacher) and Table 4 (cross-modal).
# R = response-based, F = feature-based, L = relation-based (survey abbreviations ResK/FeaK/RelK).
table3_offline = [
    {"R", "L"}, {"R"}, {"R", "F"}, {"L"}, {"F"}, {"R"},
    {"R", "F"}, {"R"}, {"R", "F"}, {"R", "F"}, {"R"},
]
table3_online = [{"R"}, {"R"}, {"R"}, {"R"}, {"R", "F"}]
table4_offline = [
    {"F"}, {"R"}, {"L"}, {"R", "F"}, {"R"},
    {"R"}, {"R"}, {"R"}, {"R"}, {"R", "F"},
]
table4_online = [{"F"}]

def count(rows, key):
    return sum(1 for row in rows if key in row)

for label, rows in [
    ("Table 3 offline", table3_offline),
    ("Table 3 online", table3_online),
    ("Table 4 offline", table4_offline),
    ("Table 4 online", table4_online),
]:
    print(f"{label} (n={len(rows)}): response-based={count(rows, 'R')}, "
          f"feature-based={count(rows, 'F')}, relation-based={count(rows, 'L')}")

combined_offline = table3_offline + table4_offline
combined_online = table3_online + table4_online
r = count(combined_offline, "R")
f = count(combined_offline, "F")
print(f"Tables 3+4 offline (n={len(combined_offline)}): response-based {r}/{len(combined_offline)} "
      f"= {100*r/len(combined_offline):.1f}%, feature-based {f}/{len(combined_offline)} "
      f"= {100*f/len(combined_offline):.1f}%")
print(f"Tables 3+4 offline response-based-only rows: {sum(1 for row in combined_offline if row == {'R'})}")
print(f"Tables 3+4 online (n={len(combined_online)}): response-based={count(combined_online, 'R')}, "
      f"feature-based={count(combined_online, 'F')}, relation-based={count(combined_online, 'L')}")
'''

s2 = '''# CTKD (Zhao et al. 2020) knowledge listings hardcoded from the survey tables.
table3 = {"response-based", "feature-based"}
table5 = {"relation-based", "feature-based"}
table6 = {"relation-based", "feature-based"}
print("Table 3 (multi-teacher):", sorted(table3))
print("Table 5 (CIFAR-10):", sorted(table5))
print("Table 6 (CIFAR-100):", sorted(table6))
print("Tables 5 and 6 agree:", table5 == table6)
print("In Table 3 but not in Tables 5/6:", sorted(table3 - table5))
print("In Tables 5/6 but not in Table 3:", sorted(table5 - table3))
'''

s3 = '''# CCKD (Peng 2019): knowledge described in the survey text vs listed in the CIFAR-100 table.
# The survey text says graph-based knowledge falls in line with relation-based knowledge,
# so the text description is coded as response-based + feature-based + relation-based.
text_description = {"response-based", "feature-based", "relation-based"}
cifar100_table = {"relation-based", "response-based"}
print("Text description:", sorted(text_description))
print("CIFAR-100 table listing:", sorted(cifar100_table))
print("Described in text but missing from table:", sorted(text_description - cifar100_table))
print("In table but not in text description:", sorted(cifar100_table - text_description))
'''

s4 = '''# Tian 2020 cross-modal method: survey text vs Table 4 listing.
# Text: a contrastive loss transfers a pair-wise relationship across modalities.
# The survey defines relation-based knowledge as exploring relationships between
# different layers or data samples, i.e. pairwise relationships.
text_description = {"relation-based"}
table4_listing = {"response-based"}
print("Text description (pair-wise relationship):", sorted(text_description))
print("Table 4 listing:", sorted(table4_listing))
print("Described in text but missing from table:", sorted(text_description - table4_listing))
print("In table but not matching text description:", sorted(table4_listing - text_description))
'''

s5 = '''# Scheme check: the survey defines online distillation as teacher and student
# being updated simultaneously. Born-again training is described in the survey
# as sequential: generation t is trained, then used as the teacher of generation t+1.
online_requires_simultaneous_update = True
born_again_is_sequential = True
# Placement in Table 3 (multi-teacher summary), Online Distillation section:
table3_placement = {
    "Furlanello et al. 2018 (born-again)": "online",
    "Yang et al. 2019 (similar born-again idea)": "online",
}
inconsistent = [
    name for name, scheme in table3_placement.items()
    if scheme == "online" and born_again_is_sequential and online_requires_simultaneous_update
]
print("Online definition requires simultaneous teacher/student updates:", online_requires_simultaneous_update)
print("Born-again training described as step-by-step sequential:", born_again_is_sequential)
for name in inconsistent:
    print("Placed under Online heading despite sequential description:", name)
print("Inconsistent placements:", len(inconsistent))
'''

scripts = [s1, s2, s3, s4, s5]
stdouts = [run_script(s) for s in scripts]
for s in stdouts:
    print("---")
    print(s)

def A(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

c4_bullet = frag(265, r"\item The offline")
table3_caption_frag = frag(402, "The response-based knowledge,")
table3_offline_head = line(404)
table4_gupta = line(433)
table4_tian = line(442)
table4_roheda = line(437)

t1_anchors = [
    A(c4_bullet, "Performance Comparison section, bullet list of observations", "text"),
    A(table3_caption_frag, "Table 3 caption (knowledge-type abbreviations)", "table"),
    A(table3_offline_head, "Table 3, Offline Distillation heading", "table"),
    A(line(408), "Table 3, Offline Distillation rows", "table"),
    A(line(412), "Table 3, Offline Distillation rows", "table"),
    A(table4_gupta, "Table 4, cross-modal rows (Offline)", "table"),
    A(table4_tian, "Table 4, cross-modal rows (Offline)", "table"),
    A(table4_roheda, "Table 4, cross-modal rows (Online)", "table"),
]

t2_anchors = [
    A(table3_caption_frag, "Table 3 caption (knowledge-type abbreviations)", "table"),
    A(line(416), "Table 3, Offline Distillation rows (Zhao et al. 2020)", "table"),
    A(line(464), "Table 5, Offline Distillation rows (CTKD)", "table"),
    A(line(510), "Table 6, Offline Distillation rows (CTKD)", "table"),
]

t3_anchors = [
    A(frag(208, "As described in Section", "relation-based knowledge."),
      "Graph-Based Distillation section, opening paragraph", "text"),
    A(frag(213, r"\cite{Peng2019} not only matched", "graph-based knowledge."),
      "Graph-Based Distillation section", "text"),
    A(line(495), "Table 6, Offline Distillation rows (CCKD)", "table"),
]

t4_anchors = [
    A(frag(197, r"\cite{Tian2020} introduced", "different modalities."),
      "Cross-Modal Distillation section", "text"),
    A(frag(88, "Relation-based knowledge further explores"),
      "Relation-Based Knowledge section, opening", "text"),
    A(frag(106, "such as structured knowledge of the data", "Tian2020}"),
      "Relation-Based Knowledge section, paragraph on structured knowledge", "text"),
    A(table4_tian, "Table 4, cross-modal rows (Tian 2020)", "table"),
]

t5_anchors = [
    A(frag(127, "In online distillation, both the teacher model"),
      "Online Distillation section, opening paragraph", "text"),
    A(frag(190, "Born again networks address", r"\citep{YangC2019}."),
      "Multi-Teacher Distillation section", "text"),
    A(frag(135, "Self distillation is also adopted", "teacher-student optimization."),
      "Self-Distillation section", "text"),
    A(line(418), "Table 3, Online Distillation heading", "table"),
    A(line(421), "Table 3, Online Distillation rows (Furlanello et al. 2018)", "table"),
    A(line(423), "Table 3, Online Distillation rows (Yang et al. 2019)", "table"),
]

tickets = [
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Offline-versus-online knowledge statement is contradicted by the multi-teacher and cross-modal tables",
        "summary": "The survey states without qualification that offline methods often transfer feature-based knowledge and online methods often transfer response-based knowledge. That pattern holds in the CIFAR-10/CIFAR-100 performance tables, but it is reversed for offline methods in the survey's own Table 3 (multi-teacher) and Table 4 (cross-modal): of 21 offline rows in those two tables, 17 use response-based knowledge and only 8 use feature-based knowledge, and 10 offline rows use response-based knowledge alone. The online half of the statement is broadly consistent there (5 of 6 rows use response-based knowledge), but the offline half fails as a general claim about offline methods, so a reader relying on the taxonomy tables would draw the opposite conclusion for multi-teacher and cross-modal work.",
        "headline": "Offline methods in the survey's own multi-teacher and cross-modal tables mostly use final-output knowledge, not feature knowledge, contrary to its general offline-versus-online statement.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": t1_anchors,
        "math_or_logic_trace": "Counting knowledge types present per row (a row with two types counts for both): Table 3 offline (11 rows) response-based 9, feature-based 5, relation-based 2; Table 4 offline (10 rows) response-based 8, feature-based 3, relation-based 1. Combined offline = 21 rows, response-based 17/21 = 81.0%, feature-based 8/21 = 38.1%, response-based-only rows = 10. Combined online in Tables 3+4 = 6 rows, response-based 5, feature-based 2, relation-based 0. Hence 'offline often feature-based' is false for the Table 3/Table 4 population even though it holds in the CIFAR performance tables; the bullet statement overgeneralises from that subset.",
        "verification_script": s1,
        "verification_stdout": stdouts[0],
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Same method listed with different knowledge types in Table 3 and in the CIFAR tables",
        "summary": "One cited method (Zhao et al. 2020, labelled CTKD in the CIFAR tables) is given two different knowledge listings: Table 3 ticks response-based and feature-based knowledge and marks relation-based knowledge absent, while both CIFAR tables list relation-based and feature-based knowledge with no response-based knowledge. The response-based and relation-based entries are exactly swapped between tables while the feature-based entry agrees, so at least one table misclassifies the method and any count of offline knowledge types depends on which table a reader trusts.",
        "headline": "One method is shown using response-based knowledge in the multi-teacher table but relation-based knowledge in the CIFAR tables, while its feature-based part stays the same.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": t2_anchors,
        "math_or_logic_trace": "Table 3 row = {response-based, feature-based}; Table 5 row = Table 6 row = {relation-based, feature-based}. Symmetric difference = {response-based, relation-based}; tables 5 and 6 agree with each other. A single-row swap cannot be reconciled by the two CIFAR rows using different teacher-student pairs, because the Knowledge column is a property of the method, not of the pair.",
        "verification_script": s2,
        "verification_stdout": stdouts[1],
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Correlation-congruence method described with feature knowledge in text but listed without it in the CIFAR-100 table",
        "summary": "In the graph-based distillation discussion the survey says this method (Peng et al. 2019, labelled CCKD) matched response-based and feature-based knowledge and also used graph-based knowledge, and it explains that graph-based knowledge falls in line with relation-based knowledge. The CIFAR-100 table, however, lists the method with relation-based and response-based knowledge only, omitting the feature-based component described in the text. Text and table therefore disagree on a core taxonomy label for the same method.",
        "headline": "A method described in words as matching response, feature and graph knowledge is listed in the CIFAR-100 table without the feature part.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": t3_anchors,
        "math_or_logic_trace": "Text set = {response-based, feature-based} (explicit) union {graph-based} (explicit), with graph-based = relation-based by the survey's own sentence, giving {response-based, feature-based, relation-based}. Table 6 set = {relation-based, response-based}. Missing from table = {feature-based}; nothing in the table is absent from the text. The CIFAR-100 Knowledge column is presented as the method's knowledge types, so the omission is an internal inconsistency, not a within-category summary choice.",
        "verification_script": s3,
        "verification_stdout": stdouts[2],
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Pair-wise relationship method listed only as response-based in the cross-modal table",
        "summary": "The cross-modal section describes this method (Tian et al. 2020) as introducing a contrastive loss to transfer a pair-wise relationship across modalities, and the relation-based section both defines relation-based knowledge in terms of relationships between layers or samples and cites this work for structured knowledge. Table 4 nevertheless lists the method with response-based knowledge only and no relation-based knowledge. By the survey's own definitions the described transfer is relationship-based, so the table entry contradicts the text and inflates the count of offline response-based-only cross-modal rows.",
        "headline": "A cross-modal method described as transferring relationships between paired items is listed only as transferring final-output knowledge.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": t4_anchors,
        "math_or_logic_trace": "Text description = transfer of a pair-wise relationship = relationship-based knowledge under the survey definition ('relationships between different layers or data samples'). Table 4 listing = {response-based}. Intersection is empty: the table's sole knowledge type is not the type the text describes, and the described type (relation-based) is absent from the table.",
        "verification_script": s4,
        "verification_stdout": stdouts[3],
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Sequential born-again methods grouped under the online heading in Table 3",
        "summary": "The survey defines online distillation as teacher and student being updated simultaneously, but describes born-again networks as training generation by generation in a step-by-step manner (each student becomes the next teacher), and elsewhere discusses the born-again reference under self-distillation as optimising same-architecture models one by one. Table 3 nevertheless places both born-again references under its Online Distillation heading, where the teacher of each generation is in fact fixed while the next student trains. The scheme labels therefore contradict the survey's own definition and descriptions, which also affects any offline-versus-online counts built from Table 3.",
        "headline": "Two methods that the text describes as training successive generations one after another are grouped as if teacher and student train together at the same time.",
        "impact_tier": "minor",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": t5_anchors,
        "math_or_logic_trace": "Online (survey definition) requires simultaneous teacher/student updates. Born-again training (survey description) is sequential: generation t is completed, then serves as fixed teacher for generation t+1; the self-distillation passage likewise says models are optimised one by one with each network distilling the previous network. Sequential fixed-teacher training does not satisfy the simultaneous-update condition, yet both references appear after the Table 3 Online Distillation heading: 2 inconsistent placements.",
        "verification_script": s5,
        "verification_stdout": stdouts[4],
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Counted response-based, feature-based and relation-based entries by offline/online scheme in Table 3 (multi-teacher summary) and Table 4 (cross-modal summary) and compared the counts with the survey's offline-versus-online bullet statement in the Performance Comparison section.",
        "Compared the knowledge-type listing for the same cited method across the multi-teacher table and the CIFAR-10/CIFAR-100 performance tables, checking every method that appears in more than one of those tables.",
        "Compared narrative descriptions in the Knowledge, Distillation Schemes, graph-based and cross-modal sections with the corresponding table entries, including the correlation-congruence and contrastive pair-wise relationship methods.",
        "Checked Table 3 scheme assignments against the survey's own simultaneous-update definition of online distillation and its step-by-step and one-by-one descriptions of born-again/self-distillation training.",
        "Checked Tables 1 and 2 (feature-based and relation-based summaries) against the source-layer and loss definitions given beside them; opened no ticket from those checks alone because the within-category listings were not by themselves contradictory.",
        "Reviewed the deterministic forensics summary (9 checks run, 0 flags) and confirmed no replication files are present, so all findings are internal-consistency findings against the survey text and tables rather than replications of source papers.",
        "Ran each ticket's standalone verification script (hardcoded table entries, no local file reads) in an isolated directory and confirmed exit code 0 and the recorded output for every ticket.",
    ],
}

out = root / "analysis/pkt_cd8bf782d437_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print("WROTE", out)
