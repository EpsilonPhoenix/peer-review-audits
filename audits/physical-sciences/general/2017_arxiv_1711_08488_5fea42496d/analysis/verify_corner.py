# Standalone check: corner-loss weight sensitivity and printed equation indices.
# The commented-out sweep in the paper source lists accuracy by corner-loss
# weight gamma: 0.1 -> 72.4, 1 -> 73.2, 10 -> 74.3, 50 -> 73.9.
# The rendered loss equation uses gamma only as a symbol, with no numeric
# value in the surrounding text, and its second inner sum is printed with
# index i (already the size-class index) while the summand uses k.
sweep = {0.1: 72.4, 1: 73.2, 10: 74.3, 50: 73.9}
print(f"commented gamma sweep accuracy range: {max(sweep.values()) - min(sweep.values()):.1f} pp across gamma={list(sweep.keys())}")
print(f"best minus worst in sweep: {max(sweep.values()) - min(sweep.values()):.1f} pp, comparable to the claimed corner-loss gain of 74.3-72.2={74.3 - 72.2:.1f} pp")
equation_second_sum = "sum_{i=1}^{8} || P_{k}^{ij} - P_{k}^{**} ||"
print(f"printed second inner sum: {equation_second_sum}")
print("The summation index is i, but the term depends on k; k is bound only in the first inner sum (sum_{k=1}^{8}).")
