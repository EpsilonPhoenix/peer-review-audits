# Standalone check of Table C8 (many-instrument simulation).
# Numbers hardcoded from the paper's Table C8, columns J = 1, 5, 10, 25, 50.
# Panel A is SSIV; Panel B is conventional shock-level IV.
import math

J = [1, 5, 10, 25, 50]
F_A = [54.3, 14.8, 9.1, 6.4, 7.7]        # Panel A median first-stage F
F_B = [59.4, 19.4, 13.2, 10.0, 11.2]     # Panel B median first-stage F
bias_A = [0.3, 14.6, 28.3, 43.2, 72.1]   # Panel A median bias, % of SD
bias_B = [-0.3, 10.1, 27.1, 57.0, 80.2]  # Panel B median bias, % of SD
rej_A = [8.0, 8.9, 11.5, 15.0, 23.0]     # Panel A 5% rejection rate, %
rej_B = [13.6, 13.9, 14.9, 17.7, 22.0]   # Panel B 5% rejection rate, %

print("Panel A median F changes step to step:", [round(F_A[i+1]-F_A[i], 1) for i in range(len(J)-1)])
print("Panel B median F changes step to step:", [round(F_B[i+1]-F_B[i], 1) for i in range(len(J)-1)])
print(f"Last step J=25 to 50: Panel A F {F_A[3]} -> {F_A[4]} (+{F_A[4]-F_A[3]:.1f}), bias {bias_A[3]}% -> {bias_A[4]}%, rejection {rej_A[3]}% -> {rej_A[4]}%")
print(f"Last step J=25 to 50: Panel B F {F_B[3]} -> {F_B[4]} (+{F_B[4]-F_B[3]:.1f}), bias {bias_B[3]}% -> {bias_B[4]}%, rejection {rej_B[3]}% -> {rej_B[4]}%")
print("Panel B / Panel A median F ratios by J:", [round(b/a, 3) for a, b in zip(F_A, F_B)])
print(f"At J=10 Panel B: F={F_B[2]} (>10) yet bias={bias_B[2]}% of SD and rejection={rej_B[2]}%")
print(f"At J=5 Panel A: F={F_A[1]} (>10) yet bias={bias_A[1]}% of SD and rejection={rej_A[1]}%")
print("Conclusion: median F does not decline at the last step in either panel, the two panels' F values are not approximately matched beyond J=1, and F above 10 coexists with large bias in the many-instrument cases shown.")
