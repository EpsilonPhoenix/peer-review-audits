import math

# Numbers stated in the paper:
# - 224x224 network: feature map after conv5 is 13x13 (Section 2.3 example).
# - 180x180 network: "feature map size after conv5 is a*a = 10x10 in this case" (Section 2.3).
# - Both use win = ceil(a/n), str = floor(a/n) for each pyramid level (Section 2.3).
# - Experiments use the 4-level pyramid {6x6, 3x3, 2x2, 1x1}, 50 bins (Section 3.1.2).
# - ZF-5 conv5 has 256 filters (30x256-d fc6 input for the 30-bin control).
# Sliding-window pooling output size along one side is (a - win)//str + 1 (no padding stated).

def bins_for(a):
    total = 0
    for n in (6, 3, 2, 1):
        win = math.ceil(a / n)
        stride = math.floor(a / n)
        out = (a - win) // stride + 1
        total += out * out
        print(f"a={a} level={n}x{n} win={win} stride={stride} -> {out}x{out} = {out*out} bins")
    print(f"a={a} total bins={total}, fc6 input dims at 256 filters = {total*256}")
    return total

b224 = bins_for(13)
print()
b180 = bins_for(10)
print(f"MATCH claimed same fixed length? {b224 == b180} (224-network {b224} bins vs 180-network {b180} bins)")
