# Section 3.7: high-quality burnout from three studies [25,46,47], range 25.12% to 74%, median 60.9%.
# Table A1 values for the three cited studies:
mendez_25 = {"high": 33.3, "low": 39.1, "moderate": 27.6}
martinez_46_profiles = [48.37, 25.12, 26.51]
okwaraji_47 = {"EE": 40.0, "DP": 39.4, "reduced_PA": 36.8}
# Pohl et al. [48] Table A1 severity partition (study 48 is not in the cited trio):
pohl_48 = {"mild": 26.0, "moderate": 70.9, "severe": 3.1}
print(f"Mendez [25] moderate + high = {mendez_25['moderate'] + mendez_25['high']:.1f} (reported median: 60.9)")
print(f"Martinez [46] profile shares sum = {round(sum(martinez_46_profiles), 2)}")
print(f"Pohl [48] moderate + severe = {pohl_48['moderate'] + pohl_48['severe']:.1f} (reported upper bound: 74%)")
cited_single_values = list(mendez_25.values()) + martinez_46_profiles + list(okwaraji_47.values())
print("74.0 appears as a single Table A1 value for [25,46,47]:", 74.0 in cited_single_values)
print("60.9 appears as a single Table A1 value for [25,46,47]:", 60.9 in cited_single_values)
print("study 48 (Pohl) is in cited trio [25,46,47]:", 48 in [25, 46, 47])
