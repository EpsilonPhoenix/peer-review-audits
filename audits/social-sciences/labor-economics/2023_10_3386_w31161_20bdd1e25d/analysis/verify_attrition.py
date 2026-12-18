# Standalone check of attrition specification in Section 6.3 / Appendix Table A.11 / A.3.5.
# Numbers hardcoded from the paper: Table A.11 col.1 -0.0868 (SE 0.0130), DV mean 0.288, N=17,902;
# Table 4 col.3 N=21,839 for the fuller agent-month sample. No local files are read.
import numpy as np

coef = -0.0868
se = 0.0130
dv_mean = 0.288
n_attrition = 17902
n_table4_manager = 21839

print(f"attrition coef / SE = {coef/se:.4f}")
print(f"relative effect vs DV mean = {coef/dv_mean*100:.2f}%")
print(f"N difference (Table 4 col.3 minus Table A.11) = {n_table4_manager-n_attrition} ({(n_table4_manager-n_attrition)/n_table4_manager*100:.2f}% lower)")

# Structural rank check implied by Appendix A.3.5: after dropping treated agents' pre-treatment
# months, every remaining treated-agent month has Post AI = 1 and every never-treated month has
# Post AI = 0, so Post AI is constant within agent and coincides with that agent's dummy.
# Rows: treated agent months 1-2, then never-treated agent months 1-2.
X = np.array([
    [1, 0, 1],  # treated agent, month 1: [agent A dummy, agent B dummy, Post AI]
    [1, 0, 1],  # treated agent, month 2
    [0, 1, 0],  # never-treated agent, month 1
    [0, 1, 0],  # never-treated agent, month 2
], dtype=float)
print(f"columns = 3, rank(agent dummies + Post AI after dropping treated-pre) = {np.linalg.matrix_rank(X)}")
print("Post AI column equals treated-agent dummy column:", np.array_equal(X[:, 2], X[:, 0]))
