# Web Appendix Sec.4, p.11: coarsening D_tilde=h(D); Thm S5 guidance.
import numpy as np
# Paper example p.11: D in {0,1,2,3}, h(d)=min(d,2), tau=5, trend=1.
tau = 5.0
lam = (0.0, 1.0)
def setup(D):
    Y = tau * np.asarray(D, float) + np.array(lam)[None, :]
    return Y[:, 1] - Y[:, 0]
# Case A (p.11): 2->3 switcher, 3->3 stayer; true delta^SCR=5.
dY = setup([[2, 3], [3, 3]])
Dt = np.minimum([[2, 3], [3, 3]], 2)
n_sw = int(np.sum(Dt[:, 1] != Dt[:, 0]))
ctrl_c = (Dt[:, 1] == 2) & (Dt[:, 0] == 2)
did_ctrl = dY[0] - np.mean(dY[ctrl_c])
Darr = np.array([[2, 3], [3, 3]])
ctrl_t = (Darr[:, 1] == Darr[:, 0]) & (Dt[:, 0] == 2)
did_true_stable = dY[0] - np.mean(dY[ctrl_t])
print(f"Case A dY={dY} switchers after coarsening={n_sw}")
print(f"Case A controls-only coarsened DID={did_ctrl:.1f} (true 5.0)")
print(f"Case A truly-stable controls DID={did_true_stable:.1f}")
assert n_sw == 0 and did_ctrl == 2.5 and did_true_stable == 5.0
# Case B: add 2->1 switcher; dY=(6,1,-4), true delta^SCR=5.
D_B = np.array([[2, 3], [3, 3], [2, 1]])
dY_B = setup(D_B)
Dt_B = np.minimum(D_B, 2)
ctrl_B = (Dt_B[:, 1] == 2) & (Dt_B[:, 0] == 2)  # incl. 2->3 group!
sw_B = (Dt_B[:, 1] == 1) & (Dt_B[:, 0] == 2)
did_B = -1.0 * (np.mean(dY_B[sw_B]) - np.mean(dY_B[ctrl_B]))
print(f"Case B dY={dY_B} coarsened controls={ctrl_B}")
print(f"Case B literal DID(D_tilde)={did_B:.1f} (true 5.0, +50%)")
assert np.allclose(dY_B, [6.0, 1.0, -4.0]) and did_B == 7.5
print("CONFIRMED: coarsening p.11 breaks Thm S5; keep D for switchers")
print("and require truly stable controls (D_t=D_{t-1} and h(D)=h(d)).")
