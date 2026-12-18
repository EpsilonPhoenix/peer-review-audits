# Standalone check of the weighted-coordinate formula as written in the paper.
# Equation: B_new = (C' x B) / Repmat_4(sum_i C'(i,:)), where C = A x X,
# X is upper-triangular with zero diagonal, and C' scales row i by score s_i.
# Numbers below are constructed directly here; no files are read.

# Example 1: two boxes that both survive NMS because IoU = 0.4 < 0.5.
# B1 = [0,0,10,10], B2 shifted by 30/7 so IoU = (10-d)/(10+d) = 0.4.
d = 30/7
B = [[0.0, 0.0, 10.0, 10.0], [d, 0.0, 10+d, 10.0]]
scores = [0.9, 0.8]
X = [[0.0, 0.4], [0.0, 0.0]]          # triu(X), x_ii = 0
A_diag = [1, 1]                       # both boxes kept
Cp = [[A_diag[i] * X[i][j] * scores[i] for j in range(2)] for i in range(2)]
col_sums = [sum(Cp[i][j] for i in range(2)) for j in range(2)]
print("Example 1: two separate kept boxes, IoU=0.4")
print("C' =", Cp)
print("column sums of C' =", col_sums)
for j in range(2):
    if col_sums[j] == 0:
        print(f"box {j+1}: denominator 0 -> formula gives 0/0 (undefined); original box = {B[j]}")
    else:
        out = [sum(Cp[i][j]*B[i][k] for i in range(2))/col_sums[j] for k in range(4)]
        print(f"box {j+1}: formula output = {[round(v,4) for v in out]}; original box = {[round(v,4) for v in B[j]]}")

# Example 2: three mutually overlapping boxes. Plain NMS keeps only box 1.
B3 = [[0.0,0.0,10.0,10.0],[1.0,0.0,11.0,10.0],[2.0,0.0,12.0,10.0]]
s3 = [0.9,0.8,0.7]
X3 = [[0.0,0.8,0.8],[0.0,0.0,0.8],[0.0,0.0,0.0]]
A3 = [1,0,0]
Cp3 = [[A3[i]*X3[i][j]*s3[i] for j in range(3)] for i in range(3)]
cs3 = [sum(Cp3[i][j] for i in range(3)) for j in range(3)]
print("Example 2: three overlapping boxes, only box 1 survives plain NMS")
print("C' =", Cp3)
print("column sums of C' =", cs3)
print("entries below the diagonal (lower-score boxes -> kept box 1):", Cp3[1][0], Cp3[2][0], Cp3[2][1])
print("kept box 1 denominator:", cs3[0], "-> its updated coordinates are undefined")

# The paper's own YOLO v3 table: Weighted-NMS vs Cluster-NMS_W (AP, AR100)
print("YOLO v3 table: Weighted-NMS AP=43.6 AR100=63.0; Cluster-NMS_W AP=43.6 AR100=63.8")
print("AR100 difference =", round(63.8-63.0,1))
