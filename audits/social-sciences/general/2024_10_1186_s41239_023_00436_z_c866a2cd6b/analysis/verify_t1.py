# Ticket 1: inter-rater non-reporting counted incompatibly in the same paper (N=66).
# Findings (AIHEd evidence synthesis quality): 51.5% did not report inter-rater reliability.
# Discussion (collaboration paragraph): 43.9% (n=29) did not report inter-rater agreement processes.
N = 66
findings_pct = 51.5   # Findings, quality assessment paragraph
discussion_pct = 43.9 # Discussion, inter-rater agreement sentence
discussion_n = 29     # stated alongside 43.9%
findings_n = round(findings_pct / 100 * N)
print(f"Findings figure: {findings_pct}% of {N} = {findings_n} reviews ({100*findings_n/N:.4f}%)")
print(f"Discussion figure: {discussion_pct}% (n={discussion_n}) = {100*discussion_n/N:.4f}%")
print(f"Gap = {findings_n - discussion_n} reviews = {100*(findings_n-discussion_n)/N:.2f} percentage points")
print(f"Findings says OVER half did not report (51.5% > 50%); Discussion says LESS than half (43.9% < 50%). Both cannot hold for the same reviews.")
