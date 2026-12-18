# Standalone check of agent-sentiment statements in Section 6.1 and Table 4, column 2.
# Hardcoded: coef 0.0198, SE 0.00599, DV mean 0.896 (Table 4). Sentiment scale is -1 to 1
# (Sections 6.1 and A.2.7), i.e. a 2-point range.
import math

coef = 0.0198
se = 0.00599
dv_mean = 0.896

t = coef / se
p_two_sided = math.erfc(abs(t) / math.sqrt(2))
print(f"t = {coef}/{se} = {t:.4f}")
print(f"two-sided normal p-value = {p_two_sided:.6f}")

# Bhatia-Davis bound for a variable in [-1, 1] with mean mu: Var <= (1-mu)(mu+1).
var_max = (1 - dv_mean) * (dv_mean + 1)
sd_max = math.sqrt(var_max)
print(f"max possible SD given mean {dv_mean} on [-1,1] = sqrt({var_max:.6f}) = {sd_max:.4f}")
print(f"coef as % of that maximum SD = {coef/sd_max*100:.2f}% (minimum possible % of an SD)")
print(f"SD implied by '1% of a standard deviation' = {coef/0.01:.4f}")
print(f"coef as % of full 2-point scale range = {coef/2*100:.2f}%")
