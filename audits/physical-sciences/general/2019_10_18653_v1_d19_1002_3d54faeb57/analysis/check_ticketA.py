# Numbers hardcoded from the paper: Table 2 (Section 3.2) reported/reproduced/uniform F1,
# and Table 3 (Section 3.4) MLP-diagnostic F1. No file reads.
table2 = {
    # dataset: (reported base, reproduced base, uniform) F1
    "Diabetes": (0.79, 0.775, 0.706),
    "Anemia": (0.92, 0.938, 0.899),
    "IMDb": (0.88, 0.902, 0.879),
    "SST": (0.81, 0.831, 0.822),
    "AgNews": (0.96, 0.964, 0.960),
    "20News": (0.94, 0.942, 0.934),
}
table3_sst = {"UNIFORM": 0.812, "TRAINED MLP": 0.817, "BASE LSTM": 0.824, "ADVERSARY": 0.592}
table3_anemia_base_minus_trained = 0.931 - 0.920

order = ["AgNews", "20News", "SST", "IMDb", "Anemia", "Diabetes"]
gaps = {d: round(table2[d][1] - table2[d][2], 3) for d in order}
print("Table 2 reproduced-minus-uniform gaps: " + ", ".join(f"{d} {gaps[d]:.3f}" for d in order))

run_diff = {d: round(abs(table2[d][0] - table2[d][1]), 3) for d in ["Diabetes", "Anemia", "IMDb", "SST", "AgNews", "20News"]}
print("Table 2 absolute reported-vs-reproduced base differences: " + ", ".join(f"{d} {run_diff[d]:.3f}" for d in run_diff))

sst_rep_minus_uni = round(table2["SST"][0] - table2["SST"][2], 3)
print(f"SST: reproduced-uniform gap {gaps['SST']:.3f} is less than reported-vs-reproduced difference {run_diff['SST']:.3f}; reported-minus-uniform = {sst_rep_minus_uni:.3f}")

imdb_rep_minus_uni = round(table2["IMDb"][0] - table2["IMDb"][2], 3)
print(f"IMDb: reproduced-uniform gap {gaps['IMDb']:.3f} is about the reported-vs-reproduced difference {run_diff['IMDb']:.3f}; reported-minus-uniform = {imdb_rep_minus_uni:.3f}")

sst_base_trained = round(table3_sst["BASE LSTM"] - table3_sst["TRAINED MLP"], 3)
sst_trained_uni = round(table3_sst["TRAINED MLP"] - table3_sst["UNIFORM"], 3)
sst_base_vs_lstmuni = round(table3_sst["BASE LSTM"] - table2["SST"][2], 3)
print(f"Table 3 SST margins: BASE-TRAINED {sst_base_trained:.3f}, TRAINED-UNIFORM {sst_trained_uni:.3f}, BASE-minus-LSTM-uniform {sst_base_vs_lstmuni:.3f}")

print(f"Table 3 Anemia margin BASE-TRAINED {round(table3_anemia_base_minus_trained, 3):.3f} is less than Table 2 Anemia reported-vs-reproduced difference {run_diff['Anemia']:.3f}")
