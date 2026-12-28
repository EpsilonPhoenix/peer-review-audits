# Verify Appendix 1 vs stated 0.70 loading threshold and Appendix 2 mismatches
app1_retained = {
    "Information overload":      [0.83, 0.85, 0.75],
    "Purchasing self-efficacy":  [0.76, 0.93],
    "Cyberchondria":             [0.78, 0.81, 0.75],
    "Perceived severity":        [0.60, 0.81],
    "Unusual purchases":         [0.72, 0.83],
    "Isolation self-efficacy":   [0.84, 0.75, 0.70],
    "Intention to self-isolate": [0.79, 0.70, 0.69, 0.79],
}

below = []
for name, vals in app1_retained.items():
    for i, v in enumerate(vals, 1):
        if v < 0.70:
            below.append((name, i, v))
            print(f"BELOW 0.70: {name} item {i} loading = {v:.2f} (diff = {v - 0.70:+.2f})")

io_app1 = [0.83, 0.85, 0.75]
io_app2 = [0.80, 0.86, 0.77]
for i, (a, b) in enumerate(zip(io_app1, io_app2), 1):
    print(f"IO{i}: App1={a:.2f}, App2={b:.2f}, diff={b - a:+.2f}")

assert len(below) == 2
assert io_app1 != io_app2
print("VERIFIED: 2 retained items < 0.70 and IO loadings differ between App 1 and App 2.")
