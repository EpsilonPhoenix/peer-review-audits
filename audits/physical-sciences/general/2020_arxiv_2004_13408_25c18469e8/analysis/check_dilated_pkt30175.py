"""Standalone check of the dilated-convolution formula printed in the survey.

Paper formula (Convolutional Neural Networks section):
    sum_{tau=0}^{floor(k/d_l)} W(l, tau) * h_{t - d_l*tau}
The script hardcodes that formula, computes its tap offsets for several
(k, d_l) values, and compares it with a standard dilated convolution,
which keeps a fixed number of taps: tau = 0 .. K-1 at offsets d_l*tau.
No local files are read.
"""

def paper_offsets(k, d):
    max_tau = k // d  # floor(k/d_l) in the printed formula
    return [d * tau for tau in range(max_tau + 1)]

def standard_offsets(num_taps, d):
    return [d * tau for tau in range(num_taps)]

print("Printed formula: offsets are d*tau for tau=0..floor(k/d)")
for k in (1, 7, 8):
    for d in (1, 2, 4, 8):
        offs = paper_offsets(k, d)
        print(f"k={k} d={d}: taps={len(offs)} offsets={offs} max_offset={max(offs)} max_offset<=k:{max(offs) <= k}")
print()
print("WaveNet-style two taps under the survey's tau=0..k notation means k=1:")
for d in (1, 2, 4, 8):
    offs = paper_offsets(1, d)
    print(f"two-tap case k=1 d={d}: taps={len(offs)} offsets={offs}")
print()
print("Standard dilated convolution with a fixed 2 taps, for comparison:")
for d in (1, 2, 4, 8):
    offs = standard_offsets(2, d)
    print(f"fixed taps=2 d={d}: offsets={offs} max_offset={max(offs)}")
print()
print("Conclusion: in the printed formula max_offset = d*floor(k/d) <= k for every d,")
print("so increasing dilation cannot extend a layer's reach beyond k; the tap count")
print("floor(k/d)+1 shrinks instead. The standard form fixes the tap count and lets")
print("max_offset = d*(num_taps-1) grow with d.")
