# Section 5.2 text vs Table 1 homogeneity coding.
# Text: multiple-case studies (Fehrer et al. 2024; Klammer et al. 2023) "offer heterogeneous views across different contexts"
rows = [
    ("Fehrer et al. (2024)", "Case homogeneity high (case and informant)"),
    ("Klammer et al. (2023)", "Case homogeneity high, Informant [word missing/truncated in Table 1 entry]"),
]
for name, coding in rows:
    print(f"{name}: Table 1 coding = '{coding}'")
print("Both Table 1 case codings say homogeneity high, not heterogeneity.")
print("Section 5.2 itself later also describes Fehrer et al. (2024) as informant homogeneity.")
print("Contradiction count (named studies whose case coding is homogeneity high): 2 of 2")
