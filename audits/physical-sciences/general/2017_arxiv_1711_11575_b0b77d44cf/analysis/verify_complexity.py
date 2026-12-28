import math

# Eq. (7): O(Space) = N_r * (2 * d_f * d_k + d_g) + d_f^2
# Eq. (8): O(Comp.) = N * d_f * (2 * N_r * d_k + d_f) + N^2 * N_r * (d_g + d_k + d_f / N_r + 1)
def rm_params(Nr, df, dk, dg):
    return Nr * (2 * df * dk + dg) + df * df

def rm_flops(N, Nr, df, dk, dg):
    return N * df * (2 * Nr * dk + df) + (N * N) * Nr * (dg + dk + df / Nr + 1)

# Instance recognition RM (Section 4.1): df=1024, dk=64, dg=64, Nr=16
ir_p = rm_params(16, 1024, 64, 64)
ir_f_300 = rm_flops(300, 16, 1024, 64, 64)
ir_f_1000 = rm_flops(1000, 16, 1024, 64, 64)
print(f"IR RM params (Eq 7): {ir_p:,} ({ir_p/1e6:.3f}M) | reported: ~3M (Table 2 delta/2 = {(44.0-38.0)/2:.1f}M)")
print(f"IR RM FLOPs N=300 (Eq 8): {ir_f_300:,.0f} ({ir_f_300/1e9:.3f}B) | reported: ~1.2B (Table 2 delta/2 = {(82.6-80.2)/2:.1f}B)")
print(f"IR RM FLOPs N=1000 (Eq 8): {ir_f_1000:,.0f} ({ir_f_1000/1e9:.3f}B) | Table 5 FPN delta/2 = {(157.8-145.8)/2:.1f}B")

# Duplicate removal RM (Section 4.2): df=128, dk=64, dg=64, Nr=16, N=100
dr_p = rm_params(16, 128, 64, 64)
proj_p = 1024 * 128 + 128 * 128 + 128 * 5  # W_f + W_fR + W_s (5 IoU thresholds)
dr_f_100 = rm_flops(100, 16, 128, 64, 64)
dr_f_300 = rm_flops(300, 16, 128, 64, 64)
dr_f_1000 = rm_flops(1000, 16, 128, 64, 64)
print(f"DR RM params (Eq 7): {dr_p:,} ({dr_p/1e6:.3f}M) | +proj(W_f,W_fR,W_s): {(dr_p+proj_p)/1e6:.3f}M | reported: 0.33M")
print(f"DR RM FLOPs N=100 (Eq 8): {dr_f_100:,.0f} ({dr_f_100/1e9:.4f}B) | +proj: {(dr_f_100+100*proj_p)/1e9:.4f}B | reported: ~0.3B")
print(f"DR RM FLOPs N=300 (Eq 8): {dr_f_300:,.0f} ({dr_f_300/1e9:.4f}B) | +proj: {(dr_f_300+300*proj_p)/1e9:.4f}B | Table 5 FRCNN/DCN e2e delta: 0.3B")
print(f"DR RM FLOPs N=1000 (Eq 8): {dr_f_1000:,.0f} ({dr_f_1000/1e9:.4f}B) | Table 5 FPN e2e delta: 0.4B")
print(f"Ratio reported / Eq8(N=100): {0.3 / (dr_f_100/1e9):.2f}x")
print(f"Ratio reported / (Eq8(N=100)+proj): {0.3 / ((dr_f_100+100*proj_p)/1e9):.2f}x")
