# Table 2 (paper p. "Details of selected articles") rows hardcoded from the paper.
# Publisher cell and Journal/conference/book cell as printed in Table 2.
rows = [
    ("[153]", "Applied Science", "Multidisciplinary Digital Publishing Institute"),
    ("[139]", "Applied Science", "Multidisciplinary Digital Publishing Institute"),
    ("[154]", "Biometrical Journal", "Wiley Online Library"),
    ("[155]", "Applied Artificial Intelligence", "Taylor and Francis"),
    ("[158]", "Elsevier", "Multidisciplinary Digital Publishing Institute"),
    ("[172]", "Sensors", "Multidisciplinary Digital Publishing Institute"),
    ("[176]", "Sustainable and Resilient Infrastructure", "Taylor and Francis"),
]
# Correct-direction controls from the same table (publisher name in Publisher, journal title in Journal):
controls = [
    ("[8]", "Elsevier", "Journal of clinical epidemiology"),
    ("[127]", "Elsevier", "Pattern Recognition"),
    ("[60]", "Elsevier", "Knowledge-Based Systems"),
]
publisher_names = {
    "Multidisciplinary Digital Publishing Institute",
    "Wiley Online Library",
    "Taylor and Francis",
    "Elsevier",
    "IEEE",
    "Springer",
}
flagged = [r for r in rows if r[2] in publisher_names]
print(f"flagged rows with a publisher name in the Journal column: {len(flagged)} (Table 2 has 44 rows in total)")
for cite, pub, jour in flagged:
    print(f"{cite}: Publisher cell={pub!r} | Journal cell={jour!r}")
print("control rows (correct direction):", [(c, p) for c, p, j in controls])
# [158] is internally inconsistent on top of the swap: MDPI in the Journal cell but Elsevier as Publisher.
print("[158] Publisher cell 'Elsevier' does not match the MDPI name in its Journal cell")
print("TOTAL_FLAGGED", len(flagged))
