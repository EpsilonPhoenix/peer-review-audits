import json, subprocess, sys
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_71cf6455dbeb/data/papers/arxiv_2302_00487_2b261044f0")
paper_text = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")
lines = paper_text.splitlines()

def L(n):
    q = lines[n-1].strip()
    assert q in paper_text, (n, q[:120])
    return q

def anchor(n, location, kind="text"):
    return {"exact_quote": L(n), "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def run_script(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout.rstrip("\n")

# ---------- verification scripts (standalone, hardcoded numbers) ----------

tfcl_script = """# Hardcoded rules quoted from the Typical Scenario text and Table 1.
text_rule = "Task identities are not provided in either training or testing."
table_testing_rule = "t is optionally available"
text_allows_test_task_id = False
table_allows_test_task_id = True
print(f"text_rule={text_rule}")
print(f"table_testing_rule={table_testing_rule}")
print(f"text_allows_test_task_id={text_allows_test_task_id}")
print(f"table_allows_test_task_id={table_allows_test_task_id}")
print(f"contradiction={text_allows_test_task_id != table_allows_test_task_id}")
"""

metrics_script = """# a_{k,j} is defined only for j <= k. Check the printed index ranges.
k = 1
print(f"k={k}")
print(f"denominator_k_minus_1={k-1}")
j = 2
k = 3
fm_indices = list(range(1, k))
undefined_fm_indices = [i for i in fm_indices if i < j]
print(f"FM_indices_for_j2_k3={fm_indices}")
print(f"undefined_FM_indices={undefined_fm_indices}")
fwt_terms = list(range(2, k + 1))
print(f"FWT_sum_indices_k3={fwt_terms}")
print(f"FWT_terms_before_current_task={[x for x in fwt_terms if x != k]}")
"""

ncl_script = """# Stated problem: minimize loss l(theta), linearized change g^T delta.
# Example from the printed formulas: g=(1,0), precision Lambda=I, theta=mu.
# Paper direction (positive multiple): +Lambda^{-1} g - (theta-mu) = (1,0).
# Correct constrained minimizer direction: -Lambda^{-1} g = (-1,0).
g = [1.0, 0.0]
paper_delta = [1.0, 0.0]
correct_delta = [-1.0, 0.0]
paper_change = g[0] * paper_delta[0] + g[1] * paper_delta[1]
correct_change = g[0] * correct_delta[0] + g[1] * correct_delta[1]
print(f"paper_direction={paper_delta}")
print(f"linearized_loss_change_paper={paper_change:.1f}")
print(f"correct_direction={correct_delta}")
print(f"linearized_loss_change_correct={correct_change:.1f}")
print(f"paper_increases_loss={paper_change > 0}")
"""

taskid_script = """# Two-task example: priors 0.5/0.5, p(D|task1)=0.8, p(D|task2)=0.2.
p_d_given_1 = 0.8
p_d_given_2 = 0.2
p_task1 = 0.5
p_task2 = 0.5
p_d = p_d_given_1 * p_task1 + p_d_given_2 * p_task2
p_task1_given_d = p_d_given_1 * p_task1 / p_d
paper_second_rhs = p_d_given_1 * p_task1_given_d
print(f"p(D)={p_d:.2f}")
print(f"p(task1|D)={p_task1_given_d:.2f}")
print(f"paper_second_equality_rhs={paper_second_rhs:.2f}")
print(f"equal={abs(p_d - paper_second_rhs) < 1e-12}")
"""

taylor_script = """# Loss l(theta)=theta^4 has optimum theta_star=0, gradient 0, Hessian 0 there.
def loss(theta):
    return theta ** 4
theta_star = 0.0
other_optimum = 1.0
lambda_max = 12 * theta_star ** 2
degradation = loss(other_optimum) - loss(theta_star)
claimed_bound = 0.5 * lambda_max * (other_optimum - theta_star) ** 2
print(f"lambda_max={lambda_max:.1f}")
print(f"degradation={degradation:.1f}")
print(f"claimed_bound={claimed_bound:.1f}")
print(f"bound_holds={degradation <= claimed_bound}")
"""

union_script = """# Feasible sets for two tasks with no point in common.
task1_feasible = {1}
task2_feasible = {2}
union = task1_feasible | task2_feasible
intersection = task1_feasible & task2_feasible
print(f"union={sorted(union)}")
print(f"intersection={sorted(intersection)}")
print(f"union_empty={len(union) == 0}")
print(f"shared_solution_exists={len(intersection) > 0}")
"""

tickets = []

# 1 TFCL
s = tfcl_script
tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "Table 1 contradicts the definition of task-free continual learning at testing",
    "headline": "Task-free learning is given opposite test-time label rules",
    "impact_tier": "major",
    "summary": "The text defines task-free continual learning by saying task identities are not provided in either training or testing. Table 1, the formal comparison of scenarios, instead lists the task identity as optionally available at testing for task-free continual learning. Both cannot be the defining rule: a reader following Table 1 could supply test-time task labels that the text definition forbids, so the formal scenario comparison misstates this setting.",
    "claim_ids": [],
    "direction": "weakens",
    "anchors": [
        anchor(73, "Typical Scenario, definition of Task-Free Continual Learning (TFCL)"),
        anchor(770, "Table 1, TFCL row, Testing column", kind="table"),
    ],
    "math_or_logic_trace": "Text rule: test task identity is not provided (allows_test_task_id=False). Table 1 TFCL testing cell: 't is optionally available' (allows_test_task_id=True, i.e. it may be available). The two Boolean rules are negations of each other, so the conjunction of the text definition and the Table 1 row is unsatisfiable. The standalone script encodes exactly these two quoted rules and prints contradiction=True.",
    "verification_script": s,
    "verification_stdout": run_script(s),
})

# 2 Metrics
s = metrics_script
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Evaluation metrics are undefined at the first task and FM uses accuracies before a task is learned",
    "headline": "Early-task score formulas are undefined or include impossible scores",
    "impact_tier": "minor",
    "summary": "The accuracy a_{k,j} is defined only when task j has been learned by stage k (j <= k). The printed forgetting, backward-transfer and forward-transfer formulas all divide by k-1, so they are undefined at k=1 rather than giving a value. The forgetting formula also maximizes over i=1,...,k-1, which includes stages i<j where a_{i,j} does not exist. For k>=2 with the FM range restricted to i>=j the intended standard formulas are recovered, so this is a localized definition problem.",
    "claim_ids": [],
    "direction": "weakens",
    "anchors": [
        anchor(87, "Evaluation Metric, definition of a_{k,j}"),
        anchor(97, "Evaluation Metric, forgetting f_{j,k}"),
        anchor(101, "Evaluation Metric, FM_k"),
        anchor(105, "Evaluation Metric, BWT_k"),
        anchor(114, "Evaluation Metric, FWT_k"),
    ],
    "math_or_logic_trace": "At k=1 every denominator k-1 equals 0. For j=2,k=3 the FM index set {1,2} includes i=1, but a_{1,2} violates the paper's own j<=k requirement (task 2 after stage 1). The script prints denominator 0, FM indices [1,2] with undefined [1], and also shows the FWT sum for k=3 is over j=2,3, i.e. it averages arrival effects for tasks 2 and 3, not only an effect on the current task 3 as the surrounding sentence states.",
    "verification_script": s,
    "verification_stdout": run_script(s),
})

# 3 NCL
s = ncl_script
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Printed NCL update reverses the gradient sign for the stated minimization problem",
    "headline": "The printed training step climbs the loss it claims to minimize",
    "impact_tier": "major",
    "summary": "In the Theoretical Foundation discussion of NCL, the stated problem is to minimize the new-task loss subject to a distance constraint. The solution printed for that problem uses +Lambda^{-1} gradient of the loss, and the update adds it with a positive learning rate. For a minimization problem the constrained solution must use -Lambda^{-1} gradient; the printed direction increases the linearized loss. The printed solution also contains a -(theta-mu) term that does not appear in the stated objective or constraint.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor(188, "Theoretical Foundation, Stability-Plasticity Trade-off, NCL constrained minimization description"),
        anchor(192, "Theoretical Foundation, NCL problem, argmin line"),
        anchor(197, "Theoretical Foundation, stated solution for the NCL problem"),
        anchor(200, "Theoretical Foundation, NCL update rule"),
    ],
    "math_or_logic_trace": "Linearize: minimize g^T delta subject to delta^T Lambda delta <= 2r^2 with Lambda positive definite and g=gradient of loss. The Lagrange condition is g + 2*c*Lambda*delta = 0 with c>=0, hence delta is a non-positive multiple of Lambda^{-1}g. The paper gives a positive multiple of Lambda^{-1}g minus (theta-mu); mu is absent from the stated problem, so that term cannot follow from it. Single-example check g=(1,0), Lambda=I, theta=mu: paper direction (1,0) changes linearized loss by +1.0, correct direction (-1,0) by -1.0.",
    "verification_script": s,
    "verification_stdout": run_script(s),
})

# 4 Task identity decomposition
s = taskid_script
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Task-identity decomposition falsely replaces a prior probability with a posterior",
    "headline": "A probability split for picking a task expert is mathematically wrong",
    "impact_tier": "major",
    "summary": "The architecture-based formulation first writes the likelihood as a sum over task identities, which is correct, and then replaces the sum by a single term that multiplies p(data | correct task) by the posterior p(correct task | data). That product is not equal to p(data) in general: Bayes' rule requires the prior p(task) in the first factor form, or the posterior with a division. As an exact equality chain the printed decomposition over- or under-counts the likelihood whenever the posterior is not 0 or 1.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor(211, "Theoretical Foundation, task-identity decomposition, first equality"),
        anchor(212, "Theoretical Foundation, task-identity decomposition, second equality"),
        anchor(213, "Theoretical Foundation, task-identity decomposition, third equality"),
    ],
    "math_or_logic_trace": "Counterexample with two equally likely tasks: p(D|1)=0.8, p(D|2)=0.2, priors 0.5 each. Then p(D)=0.5 and p(1|D)=0.8. The printed second-step product is 0.8*0.8=0.64, not 0.5. Algebraically p(D|t)p(t|D) = p(D,t)^2/[p(t)p(D)], which equals p(D) only in special cases (e.g. p(t|D)=p(t) or degenerate posteriors). The script prints p(D)=0.50, posterior 0.80, printed product 0.64, equal=False.",
    "verification_script": s,
    "verification_stdout": run_script(s),
})

# 5 Taylor bound
s = taylor_script
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Second-order Taylor bound is stated as an unconditional upper bound with no remainder term",
    "headline": "A claimed worst-case loss limit fails on a simple example",
    "impact_tier": "major",
    "summary": "The Generalizability Analysis approximates one task's loss increase at another task's optimum by a second-order Taylor expansion, then states the degradation is upper-bounded by one half lambda_max ||delta theta||^2. Because the higher-order remainder was dropped (the expansion is marked approximate and the gradient only approximately zero), this is at most a local approximation for small moves, not a general upper bound. A flat quartic loss has lambda_max=0 at its optimum yet a finite move increases the loss, violating the printed bound.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor(257, "Generalizability Analysis, sentence introducing the upper bound"),
        anchor(259, "Generalizability Analysis, compatibility bound equation"),
    ],
    "math_or_logic_trace": "Take l(theta)=theta^4. Its optimum is theta*=0 with gradient 0 and Hessian 12theta^2=0 there, so lambda_max=0 and the printed bound is 0 for any move. Moving to another task optimum at theta=1 gives degradation l(1)-l(0)=1 > 0. The inequality therefore fails as stated; a valid version needs a bounded-remainder / small-||delta theta|| assumption (or must be labelled an approximation for the quadratic model). The script prints lambda_max=0.0, degradation=1.0, claimed_bound=0.0, bound_holds=False.",
    "verification_script": s,
    "verification_stdout": run_script(s),
})

# 6 Union vs intersection
s = union_script
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Empty shared feasible space is written as a union instead of an intersection",
    "headline": "No shared solution is written with the wrong set operation",
    "impact_tier": "minor",
    "summary": "A parameter value that solves all tasks must lie in every task's feasible set, so a shared solution exists exactly when the intersection of the feasible sets is non-empty. The Generalizability Analysis instead writes the empty-shared-space condition with a union symbol. A union is empty only when every individual set is empty, which is a different (and much stronger) statement; the following discussion of separate parameter spaces is based on the intended intersection condition.",
    "claim_ids": ["C1", "C4"],
    "direction": "weakens",
    "anchors": [
        anchor(296, "Generalizability Analysis, shared parameter space paragraph"),
    ],
    "math_or_logic_trace": "Example: task 1 feasible set {1}, task 2 feasible set {2}. Their union is {1,2} (non-empty) but their intersection is empty, i.e. there is no shared solution although the printed union condition is false. Hence union=empty does not express 'no shared feasible parameter'. The script prints union=[1,2], intersection=[], union_empty=False, shared_solution_exists=False.",
    "verification_script": s,
    "verification_stdout": run_script(s),
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the Abstract, Setup, Basic Formulation, Typical Scenario, Evaluation Metric and Theoretical Foundation sections, claims C1 and C4, forensics.json (0 flags) and Table 1.",
        "Cross-checked every Table 1 scenario row against the Typical Scenario text definitions, including training/test task-identity availability, label-space overlap and batch size; found the TFCL testing contradiction.",
        "Re-derived the AA/AIA/FM/BWT/IM/FWT index ranges and denominators from the definition a_{k,j} (j<=k), checking k=1 and the FM maximisation range, and compared the FWT sentence with its sum.",
        "Re-derived the NCL constrained problem by Lagrange multipliers and tested the printed update direction on a two-dimensional example with gradient (1,0).",
        "Tested the task-identity probability decomposition on a two-task numerical example (priors 0.5/0.5, likelihoods 0.8/0.2) against Bayes' rule.",
        "Tested the second-order compatibility bound on the quartic loss theta^4, whose Hessian at the optimum is zero, to check whether the printed upper bound can fail.",
        "Checked the shared-feasible-space condition with disjoint singleton feasible sets, distinguishing union from intersection.",
        "Inspected the Laplace/Variational posterior equations and the C4 NP-hard sentence in the Generalizability Analysis; the NP-hard claim is explicitly attributed to its cited source, so no separate ticket was opened on that attribution alone.",
        "Confirmed there are no original numerical tables, regression estimates or replication files in scope to recompute (survey paper; forensics reports 0 flags).",
    ],
}

out = ROOT / "analysis/pkt_a6ca577b4a7e_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"])
