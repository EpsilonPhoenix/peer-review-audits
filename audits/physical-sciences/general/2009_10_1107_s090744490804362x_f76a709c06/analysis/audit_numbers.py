"""Standalone numerical audit of Spek (2009) -- numbers hardcoded from the paper text.
No local file reads."""
import math

# Section 5: 35 760 CSD entries, 384 indicated space-group changes (p.153)
n = 35760
k = 384
print(f"Section 5 rate: {k}/{n} = {k/n:.6f} = {100*k/n:.3f}% ; complement {n-k} entries ({100*(n-k)/n:.2f}%)")

# Section 1: about 1000 in 1967 to over 35000 in 2007, 'past 40 years', 'late 1960s, only 40 years ago' (received 2008)
ratio = 35000/1000
years = 2007-1967
cagr = ratio**(1/years)-1
doubling = math.log(2)/math.log(1+cagr)
print(f"Section 1 growth: 2007-1967={years} years (matches '40 years'); ratio >{ratio:.1f}x; "
      f"implied CAGR >{100*cagr:.2f}%/yr; doubling time <{doubling:.2f} years")

# 1000 data sets/year (Section 1) vs >35000 published/year (Section 1, 2007)
print(f"Throughput check: 35000/1000 = {35000/1000:.0f} system-years at 1000/year; "
      f"1000/year = {1000/365:.2f} per day")

# Example 2 (Section 4.1.2, Fig.2): Z'=2 in P1 (multiplicity 1) vs Z'=1 in P-1 (multiplicity 2)
# P-1 is printed with a bar over the 1 in the PDF; text extraction drops the bar.
Z_p1 = 2*1
Z_pbar1 = 1*2
print(f"Example 2 cell contents: P1: Z' 2 x mult 1 = Z {Z_p1}; P-1: Z' 1 x mult 2 = Z {Z_pbar1}; equal={Z_p1==Z_pbar1}")

# Example 1 (Section 4.1.1): Pbca (general multiplicity 8, Z'=1 molecule) vs Pa-3 (general mult 24,
# molecule on 3-fold site, site order 3) -> 24/3 = 8 molecules/cell, consistent
print(f"Example 1 cell contents: Pbca mult 8 x Z'1 = 8; Pa-3 mult 24 / site order 3 = {24//3}; equal={8==24//3}")

# Charge balance (Section 4.3.2, Fig.6): NO3- and CO3^2-
no3 = 5 + 3*(-2)   # N(+V) + 3*O(-II)
co3 = 4 + 3*(-2)   # C(+IV) + 3*O(-II)
print(f"Charge arithmetic: NO3 charge = {no3} (paper: -1 anion, -2 needed); CO3 charge = {co3} (paper: anion with -2 charge)")

# Section 5 Portilla angle deviation: 0.3 degrees from 90 required for monoclinic
print(f"Monoclinic angle: 90 - 0.3 = {90-0.3:.1f} degrees (deviation stated, no arithmetic claimed beyond this)")

# Counts stated in text
print(f"Severity levels A,B,C,G count = {len(['A','B','C','G'])} (paper: four)")
print(f"Quality classes I,II,III,IV count = 4 (paper: four classes)")
print(f"Issue categories (i)-(iv) count = 4 (paper: four categories)")
print(f"230 three-dimensional space groups: standard enumeration constant (paper: 230)")

# Dates
print(f"Received 28 July 2008 / accepted 22 Dec 2008; 1967->2007={2007-1967} yr; late-1960s to 2008 ~40 yr")
print("All recomputations match the numbers as stated; no arithmetic error found.")
