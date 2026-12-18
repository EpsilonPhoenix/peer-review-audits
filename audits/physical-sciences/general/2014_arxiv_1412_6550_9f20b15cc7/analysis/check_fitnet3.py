# Standalone check: Table 1 multiplications/params vs appendix FitNet architectures.
# Counting: zero-padded 3x3 conv, spatial size unchanged by conv; pool 2x2 halves
# spatial size after blocks 1 and 2; final pool 8x8 after block 3 (32 -> 16 -> 8 -> 1).
# Listed channel counts are maxout units; each unit has 2 filters (two linear pieces),
# so a conv from Cin units (3 for the image) to Cout units uses Cin * (2*Cout) * 9
# weights/multiplications per output position. FC assumed 1000 filters feeding
# 500 softmax inputs (128*1000 etc.); FC is <0.14M mults, so the FitNet 3 gap
# in convolution mults alone cannot be explained by the FC/softmax layers.
networks = {
    "FitNet 1": ([16, 16, 16, 32, 32, 32, 48, 48, 64], [3, 3, 3], 250000, 30.0),
    "FitNet 2": ([16, 32, 32, 48, 64, 80, 96, 96, 128], [3, 3, 3], 862000, 108.0),
    "FitNet 3": ([32, 48, 64, 64, 80, 80, 80, 80, 128, 128, 128], [4, 4, 3], 1600000, 392.0),
    "FitNet 4": ([32, 32, 32, 48, 48, 80, 80, 80, 80, 80, 80, 128, 128, 128, 128, 128, 128], [5, 6, 6], 2500000, 382.0),
}
for name, (channels, blocks, claimed_params, claimed_mult_m) in networks.items():
    spatial = [32, 16, 8]
    conv_mult = 0
    conv_params = 0
    cin = 3
    idx = 0
    for block_i, block_len in enumerate(blocks):
        h = spatial[block_i]
        for _ in range(block_len):
            cout = channels[idx]
            idx += 1
            weight_count = cin * (2 * cout) * 9
            conv_params += weight_count
            conv_mult += weight_count * h * h
            cin = cout
    fc_params = channels[-1] * 1000 + 500 * 10
    total_params = conv_params + fc_params
    total_mult_m = (conv_mult + fc_params) / 1e6
    print(
        f"{name}: conv_mult={conv_mult/1e6:.2f}M total_mult_with_fc={total_mult_m:.2f}M "
        f"claimed_mult={claimed_mult_m:.0f}M diff={total_mult_m-claimed_mult_m:+.2f}M "
        f"pred_params={total_params} claimed_params~{claimed_params} "
        f"param_diff={total_params-claimed_params:+d}"
    )
print("FitNet 3 claimed total mults exceed its architecture total by about 68M,")
print("and the ordering vs FitNet 4 reverses: architecture gives FitNet3 < FitNet4,")
print("but Table 1 lists FitNet 3 (~392M) above FitNet 4 (~382M).")
