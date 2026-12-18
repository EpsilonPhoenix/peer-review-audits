# Section 5.2 named saturation examples vs Table 1 clear reporters.
# Text (Section 5.2): data saturation (Bouncken and Tiberius 2023; Buesching et al. 2023),
# code saturation (Nag and Gioia 2012), theoretical saturation (Diaz-Moriana et al. 2024;
# Piepponen et al. 2022; Schell et al. 2023).
text_named = {
    "Bouncken and Tiberius (2023)",
    "Buesching et al. (2023)",
    "Nag and Gioia (2012)",
    "Diaz-Moriana et al. (2024)",
    "Piepponen et al. (2022)",
    "Schell et al. (2023)",
}
# Table 1 rows whose Saturation entry describes continuing until saturation / no new insights / reached:
table1_reporters = {
    "Weniger and Jarchow (2024)",
    "Bouncken et al. (2023)",
    "Buesching et al. (2023)",
    "Schell et al. (2023)",
    "Piepponen et al. (2022)",
    "Diaz-Moriana et al. (2024)",
    "Tiberius et al. (2021)",
    "Nag and Gioia (2012)",
}
print(f"Named in Section 5.2 text: {len(text_named)}")
print(f"Clear saturation reporters coded in Table 1: {len(table1_reporters)}")
print(f"In both: {sorted(text_named & table1_reporters)}")
print(f"Named in text but NOT a Table 1 Gioia reporter: {sorted(text_named - table1_reporters)}")
print(f"Table 1 reporters omitted from the Section 5.2 list: {sorted(table1_reporters - text_named)}")
print("Note: 'Bouncken and Tiberius (2023)' is a Table 3 / Bouncken-approach study in the paper,")
print("whereas Table 1's study is 'Bouncken et al. (2023)'.")
print("Note: Piepponen et al. in Table 1: 'reached data saturation'; Section 5.2 list places it under theoretical saturation.")
