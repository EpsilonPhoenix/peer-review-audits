import numpy as np

# Paper: Alzubaidi et al., LAPGAN description, Eqs. (3)-(5) (journal p. 27).
# Eq. (3) as printed: h_k = I_k - u(I_{k+1}); u(.) is upsampling, d(.) downsampling.
# Eq. (4) as printed: I_k = u(I_{k+1} + h_k).
# Illustrative one-level example: coarse level has length 2, fine level length 4.
I_next = np.array([10.0, 20.0])          # I_{k+1}, coarse
h_k = np.array([1.0, 2.0, 3.0, 4.0])     # h_k, fine-sized detail from Eq. (3)

def u(x):
    return np.repeat(x, 2)               # upsampling: coarse -> fine size

correct = u(I_next) + h_k                # rearranged Eq. (3)
print("u(I_{k+1}) =", u(I_next).tolist())
print("h_k =", h_k.tolist())
print("Correct reconstruction u(I_{k+1})+h_k =", correct.tolist())
print("Recover h_k via Eq. (3), I_k-u(I_{k+1}) =", (correct - u(I_next)).tolist())
try:
    printed = u(I_next + h_k)            # Eq. (4) exactly as printed
    print("Eq. (4) as printed =", printed.tolist())
except ValueError as exc:
    print("Eq. (4) as printed u(I_{k+1}+h_k) fails: shapes", I_next.shape, "and", h_k.shape, "- coarse and fine levels cannot be added")
print("Upsampling the detail as well would change its size, so u(h_k)=h_k is false for an upsampler.")
