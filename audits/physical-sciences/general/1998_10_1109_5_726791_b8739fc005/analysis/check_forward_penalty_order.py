# Hardcoded example using the paper's own definition (Section VI.C):
# penalty = -log(sum(exp(-penalty_of_each_path))).
# Two paths each have penalty 1.0. Compare a subgraph with one path
# against the full graph with both paths.
import math

path_penalties = [1.0, 1.0]


def forward_penalty(penalties):
    return -math.log(sum(math.exp(-p) for p in penalties))


subgraph_penalty = forward_penalty(path_penalties[:1])
full_graph_penalty = forward_penalty(path_penalties)
print(f"one-path (subgraph) forward penalty: {subgraph_penalty:.6f}")
print(f"two-path (full graph) forward penalty: {full_graph_penalty:.6f}")
print(f"full graph penalty < subgraph penalty: {full_graph_penalty < subgraph_penalty}")
