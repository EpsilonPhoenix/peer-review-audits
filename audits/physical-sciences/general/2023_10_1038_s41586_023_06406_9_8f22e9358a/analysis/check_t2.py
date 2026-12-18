# Ticket 2 check: win-win framing vs heterogeneity in the cited reviews (Claim C3).
# Numbers hardcoded from Dawson et al. 2021 full text/results and Leverington et al. 2010 abstract:
# - Dawson: 49/169 (29.0%) positive for both well-being and conservation; trade-offs 29/169 (17.1%);
#   complex outcomes 30.8% of 169 = 52 cases; locally controlled 33/59 positive-both.
# - Leverington abstract: >4,000 sites analysed; about 40% major deficiencies; about 14% significant
#   deficiencies; weakest aspects included community benefit programs.

total = 169
win_win = 49
tradeoffs = 29
complex_n = round(0.308 * total)
local_n, local_win = 59, 33
local_not_winwin = local_n - local_win

leverington_sites = 4000  # lower bound ("over 4,000")
major_deficiency_sites = 0.40 * leverington_sites
significant_deficiency_sites = 0.14 * leverington_sites

print(f"Dawson positive-both overall: {win_win}/{total} = {100*win_win/total:.1f}% (not a general win-win result)")
print(f"Dawson locally controlled NOT positive-both: {local_not_winwin}/{local_n} = {100*local_not_winwin/local_n:.1f}%")
print(f"Dawson trade-off cases: {tradeoffs}/{total} = {100*tradeoffs/total:.1f}%")
print(f"Dawson complex-outcome cases: {complex_n}/{total} = {100*complex_n/total:.1f}%")
print(f"Dawson trade-off + complex cases omitted from win-win wording: {tradeoffs+complex_n}/{total} = {100*(tradeoffs+complex_n)/total:.1f}%")
print(f"Leverington sites with major deficiencies (lower bound): >{major_deficiency_sites:.0f} of >{leverington_sites}")
print(f"Leverington sites with significant deficiencies (lower bound): >{significant_deficiency_sites:.0f} of >{leverington_sites}")
print("Result: mixed, trade-off and complex outcomes are common in the cited evidence, so unqualified 'enhances win-wins' / 'delivers more just and sustainable outcomes' overstates the reviews.")
