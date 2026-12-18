# Table 4: Shift-Share IV Estimates of the Effect of Chinese Imports on
# Manufacturing Employment (columns 4 and 6), Section 6.2.4 text vs Table 4.
# Numbers hardcoded from the paper:
#  - Table 4, column 4: coefficient -0.314, standard error (0.107)
#  - Section 6.2.4 text on column 4: -0.314, standard error 0.134
#  - Table 4, column 6: coefficient -0.290, standard error (0.129)
#  - Section 6.2.4 text on column 6: -0.293, standard error 0.125
#  - Appendix Table C4, column 2 (a different specification combining
#    10-sector and production controls): -0.293, standard error (0.125)
from scipy.stats import norm

def t_and_p(coef, se):
    t = coef / se
    p = 2 * (1 - norm.cdf(abs(t)))
    return t, p

# Column 4
t_table4, p_table4 = t_and_p(-0.314, 0.107)
t_text4, p_text4 = t_and_p(-0.314, 0.134)
print("Column 4:")
print(f"  Table 4 SE = 0.107, text SE = 0.134, difference = {0.134-0.107:.3f} "
      f"({(0.134-0.107)/0.107*100:.1f}% larger in text)")
print(f"  t using Table 4 SE = {t_table4:.3f}, p = {p_table4:.4f}")
print(f"  t using text SE    = {t_text4:.3f}, p = {p_text4:.4f}")

# Column 6
t_table6, p_table6 = t_and_p(-0.290, 0.129)
t_text6, p_text6 = t_and_p(-0.293, 0.125)
print("Column 6:")
print(f"  Table 4 = -0.290 (0.129), text = -0.293 (0.125)")
print(f"  coefficient difference = {-0.293 - (-0.290):.3f}, "
      f"SE difference = {0.125-0.129:.3f}")
print(f"  t using Table 4 values = {t_table6:.3f}, p = {p_table6:.4f}")
print(f"  t using text values    = {t_text6:.3f}, p = {p_text6:.4f}")
print("  Text column-6 values -0.293 (0.125) match Appendix Table C4 column 2.")
print("Conclusion: both mismatches are real; sign and 5% significance are unchanged.")
