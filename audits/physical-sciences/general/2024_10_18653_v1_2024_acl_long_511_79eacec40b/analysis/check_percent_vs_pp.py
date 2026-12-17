# Numbers hardcoded from the paper:
# Table 4 (Section 4.3): GPT-4 VANILLA 52.7%, GPT-4 MEC+BPC 62.5%;
# ChatGPT VANILLA 44.4%, ChatGPT MEC+BPC 58.7%.
# Table 5 (Section 5.3): ChatGPT VANILLA SCORING 44.4%, COMPARING 50.2%.
cases = [
    ("GPT-4 VANILLA -> MEC+BPC", 52.7, 62.5),
    ("ChatGPT VANILLA -> MEC+BPC", 44.4, 58.7),
    ("ChatGPT VANILLA SCORING -> COMPARING", 44.4, 50.2),
]
for name, base, new in cases:
    pp = new - base
    relative = (new - base) / base * 100
    print(f"{name}: {base}% -> {new}% = {pp:.1f} percentage points; relative increase = {relative:.1f}%")
