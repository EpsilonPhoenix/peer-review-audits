# Design codes from Table 2 footnote: M = LLM methods, D = de novo LLM development,
# E = LLM evaluation, H = LLM evaluation in healthcare settings. "All" = {M, D, E, H}.
# Pairs are Table 3 abstract items vs their closest worded main-checklist (Table 2) counterparts.
ALL_DESIGNS = {"M", "D", "E", "H"}
pairs = [
    ("2a vs main 1", ALL_DESIGNS, ALL_DESIGNS),
    ("2b vs main 3a", {"E", "H"}, ALL_DESIGNS),
    ("2c vs main 4", ALL_DESIGNS, ALL_DESIGNS),
    ("2e vs main 5a", {"M", "D", "E"}, ALL_DESIGNS),
    ("2f vs main 6a", ALL_DESIGNS, ALL_DESIGNS),
    ("2g vs main 6b", {"M", "D"}, {"M", "D"}),
    ("2i vs main 7c", ALL_DESIGNS, {"E", "H"}),
    ("2l vs main 14d", {"H"}, {"H"}),
]
mismatches = [
    (name, sorted(abstract), sorted(main), sorted(abstract ^ main))
    for name, abstract, main in pairs
    if abstract != main
]
print(f"pairs checked: {len(pairs)}")
print(f"design-code mismatches: {len(mismatches)}")
for name, abstract, main, diff in mismatches:
    print(f"{name}: abstract={abstract} main={main} symmetric_difference={diff}")
