"""Standalone audit checks for CIFAR (Table 7) and COCO (Table 8), claim C5.
All numbers below are hardcoded from the paper text/tables; no file reads.
"""
from decimal import Decimal

# ---- Table 7: Test error (%) and model size on CIFAR ----
# Wide ResNet 36.5M 4.17 20.50 ; ResNeXt-29 8x64d 34.4M 3.65 17.77 ;
# ResNeXt-29 16x64d 68.1M 3.58 17.31
wide = (Decimal("36.5"), Decimal("4.17"), Decimal("20.50"))
r8   = (Decimal("34.4"), Decimal("3.65"), Decimal("17.77"))
r16  = (Decimal("68.1"), Decimal("3.58"), Decimal("17.31"))

print("CIFAR-10 wide - 8x64d (points):", wide[1] - r8[1])          # 0.52
print("CIFAR-100 wide - 8x64d (points):", wide[2] - r8[2])         # 2.73
print("CIFAR-10 8x64d - 16x64d (points):", r8[1] - r16[1])         # 0.07
print("CIFAR-100 8x64d - 16x64d (points):", r8[2] - r16[2])        # 0.46
print("Params 8x64d vs Wide ResNet diff M:", wide[0] - r8[0],      # 2.1
      " ratio:", float(r8[0] / wide[0]))                            # 0.942...
print("Params 16x64d / 8x64d:", float(r16[0] / r8[0]))              # 1.9796...

# GRIM-style feasibility: CIFAR test set = 10,000 images (appendix),
# values are means of 10 runs -> total errors over 10 runs must be integer.
# error% * (10000*10/100) = error% * 1000 must be an integer for 2-dp values.
for name, v in [("Wide10", wide[1]), ("Wide100", wide[2]),
                ("8x64d-10", r8[1]), ("8x64d-100", r8[2]),
                ("16x64d-10", r16[1]), ("16x64d-100", r16[2])]:
    total = v * 1000
    print(f"GRIM {name}: total errors over 10 runs = {total}, integer={total == total.to_integral_value()}")

# ---- Param-count reconstruction for ResNeXt-29 on CIFAR ----
# Appendix: stem 3x3 conv 64 filters; 3 stages x 3 bottleneck blocks;
# stage output widths 256/512/1024; bottleneck d = 64/128/256 (doubled per stage);
# text template [1x1,64; 3x3,64; 1x1,256] for stage 1 at C=1.
# ResNeXt Cx d: mid width = C*d; grouped 3x3 params per block = C*9*d*d.
# First block of stages 2-3 downsamples/increases dim -> projection shortcut.
# Count 1 BN parameter (weight) per BN channel (convention matching the paper).
def cifar_params(C, nclass=10):
    total = 3 * 64 * 9  # stem
    bn = [64]
    outs = [256, 512, 1024]
    ins_first = [64, 256, 512]
    for si in range(3):
        out = outs[si]
        d = 64 * (2 ** si)
        for bi in range(3):
            cin = ins_first[si] if bi == 0 else out
            mid = C * d
            total += cin * mid + C * 9 * d * d + mid * out
            bn += [mid, mid, out]
            if bi == 0 and cin != out:
                total += cin * out
                bn.append(out)
    total += outs[-1] * nclass
    total += sum(bn)
    return total / 1e6

for C in (8, 16):
    p = cifar_params(C)
    print(f"Reconstructed params C={C}: {p:.4f}M -> {round(p, 1)}M (paper: {34.4 if C==8 else 68.1}M)")

# Layer count: stem(1) + 3 stages*3 blocks*3 convs(27) + fc(1) = 29
print("Layer count:", 1 + 3 * 3 * 3 + 1)

# ---- Table 8: COCO minival AP@0.5 / AP ----
# ResNet-50 47.6/26.5 ; ResNeXt-50 49.7/27.5 ; ResNet-101 51.1/29.8 ; ResNeXt-101 51.9/30.0
print("COCO 50 AP@0.5 gain:", Decimal("49.7") - Decimal("47.6"))  # 2.1 (paper text: 2.1)
print("COCO 50 AP gain:", Decimal("27.5") - Decimal("26.5"))      # 1.0 (paper text: 1.0)
print("COCO 101 AP@0.5 gain:", Decimal("51.9") - Decimal("51.1")) # 0.8
print("COCO 101 AP gain:", Decimal("30.0") - Decimal("29.8"))     # 0.2
# Text says 101 gains are smaller than 50 gains: 0.8 < 2.1 and 0.2 < 1.0 -> holds.

# ---- COCO split / schedule arithmetic stated in text/appendix ----
print("COCO val split 35k train-subset + 5k minival =", 35 + 5, "k (40k val)")
print("RPN minibatches:", 120 + 60, "k ; Fast R-CNN minibatches:", 120 + 60, "k")

# ---- Table 1 complexity similarity supporting Table 8 caption ----
print("ResNet-50 vs ResNeXt-50 params diff M:", Decimal("25.0") - Decimal("25.5"),
      " FLOPs diff B:", Decimal("4.2") - Decimal("4.1"))
