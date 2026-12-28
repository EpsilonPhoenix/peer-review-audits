# Results para 2: 49 (74.2%), 7 (10.6%), 10 (16.6%) out of 66 occasions
counts = {"choice_design": 49, "process_med_mod": 7, "post_hoc": 10}
total = sum(counts.values())
reported = {"choice_design": 74.2, "process_med_mod": 10.6, "post_hoc": 16.6}
for k, v in counts.items():
    actual = v / total * 100
    print(f"{k}: {v}/{total} = {actual:.2f}% (reported {reported[k]}%)")
print(f"Sum of reported %: {sum(reported.values()):.1f}% (expected 100.0%)")
assert total == 66 and round(10/66*100, 1) == 15.2 and abs(sum(reported.values()) - 101.4) < 1e-9
print("CONFIRMED: 10/66 is 15.15% (15.2%), not 16.6%; reported sum is 101.4%.")
