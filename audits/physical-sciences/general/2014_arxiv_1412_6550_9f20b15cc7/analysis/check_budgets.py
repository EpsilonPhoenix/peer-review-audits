# Standalone check: actual multiplications of the depth-experiment architectures.
# Same counting as for the efficiency table: listed channels are maxout units
# (2 filters each), 3x3 zero-padded conv, pool 2x2 after blocks 1-2, pool 8x8 last.
# Spatial sizes per block are therefore 32, 16 and 8. FC (1000 filters) + softmax
# (500x10) are added; they are below 0.14M and do not drive the differences.
# Channels are the depth-experiment numbers outside parentheses (30M budget)
# and inside parentheses (107M budget), transcribed from the architecture table.
arch = {
    "5-layer (3 conv)": ([64, 64, 64], [128, 128, 128], [1, 1, 1]),
    "7-layer (5 conv)": ([16, 32, 32, 64, 64], [32, 64, 80, 80, 128], [2, 2, 1]),
    "9-layer (7 conv)": ([16, 32, 32, 32, 32, 48, 64], [32, 32, 64, 80, 80, 96, 128], [2, 3, 2]),
    "11-layer (9 conv)": ([16, 16, 16, 32, 32, 32, 48, 48, 64], [16, 32, 32, 48, 64, 80, 96, 96, 128], [3, 3, 3]),
}
def total_mult_m(channels, blocks):
    spatial = [32, 16, 8]
    mult = 0
    cin = 3
    idx = 0
    for block_i, block_len in enumerate(blocks):
        h = spatial[block_i]
        for _ in range(block_len):
            cout = channels[idx]
            idx += 1
            mult += cin * (2 * cout) * 9 * h * h
            cin = cout
    mult += channels[-1] * 1000 + 500 * 10
    return mult / 1e6
results_30 = {}
results_107 = {}
for name, (ch30, ch107, blocks) in arch.items():
    results_30[name] = total_mult_m(ch30, blocks)
    results_107[name] = total_mult_m(ch107, blocks)
    print(f"{name}: 30M budget architecture = {results_30[name]:.2f}M mults; 107M budget architecture = {results_107[name]:.2f}M mults")
for label, res, nominal in [("30M", results_30, 30.0), ("107M", results_107, 107.0)]:
    lo = min(res.values())
    hi = max(res.values())
    five = res["5-layer (3 conv)"]
    eleven = res["11-layer (9 conv)"]
    print(f"{label} nominal budget: range {lo:.2f}M to {hi:.2f}M; 11-layer exceeds 5-layer by {eleven-five:.2f}M ({100*(eleven/five-1):.1f}%)")
