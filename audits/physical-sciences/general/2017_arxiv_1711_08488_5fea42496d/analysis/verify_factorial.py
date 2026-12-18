# Standalone check: normalization ablation completeness and conditional effects.
# Accuracy values hardcoded from the paper's normalization table (IoU 0.7),
# columns are (frustum rotation, mask centralize, T-Net).
tested = {
    (0, 0, 0): 12.5,
    (1, 0, 0): 48.1,
    (0, 1, 0): 64.6,
    (1, 1, 0): 71.5,
    (1, 1, 1): 74.3,
}
all_combos = [(r, c, t) for r in (0, 1) for c in (0, 1) for t in (0, 1)]
missing = [combo for combo in all_combos if combo not in tested]
print(f"tested {len(tested)} of {len(all_combos)} combinations; missing (rot,cent,T-Net): {missing}")
print(f"rotation alone gain: {tested[(1,0,0)] - tested[(0,0,0)]:.1f} pp; rotation gain after centering: {tested[(1,1,0)] - tested[(0,1,0)]:.1f} pp")
print(f"centering alone gain: {tested[(0,1,0)] - tested[(0,0,0)]:.1f} pp; centering gain after rotation: {tested[(1,1,0)] - tested[(1,0,0)]:.1f} pp")
print(f"interaction (both - rot only - cent only + neither): {tested[(1,1,0)] - tested[(1,0,0)] - tested[(0,1,0)] + tested[(0,0,0)]:.1f} pp")
print(f"T-Net gain is measured only on top of both other steps: {tested[(1,1,1)] - tested[(1,1,0)]:.1f} pp")
# Loss table: corner loss appears in exactly one of the tested rows.
loss_rows = [
    ("regression only", "-"),
    ("cls-reg", "-"),
    ("cls-reg (normalized)", "-"),
    ("cls-reg (normalized)", "corner loss"),
]
corner_rows = [r for r in loss_rows if r[1] == "corner loss"]
print(f"loss table rows with corner loss: {len(corner_rows)} of {len(loss_rows)} (only with normalized cls-reg; no corner+regression-only or corner+unnormalized cls-reg row)")
