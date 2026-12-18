import json, subprocess, sys, pathlib

OUT = pathlib.Path("/tmp/apr-swarm-work/paper_9f97d3dfa677/data/papers/10_3390_ijerph191710706_842e42f08e/analysis/pkt_262ce59e10b8_submission.json")

script_total = r'''
# Standalone check of the claimed total of 143,288 participants (Section 3.1).
# Sample sizes below are transcribed from Tables A1 and A2 (Sample/Population Size column),
# counting each of the 70 articles once. Where a study appears in both tables the Table A1
# printed value is used in the naive sum. Ramberg et al.: Final SS = 2732 is used.
# Bianchi et al. 2021: 4395 + 611 + 514 country sample sizes are summed.
# Steinhardt et al.: only "/267 (26%)" is printed, so 267 is the only printed number (naive sum).
samples = {
    "Okwaraji2015": 432, "Kidger2016": 555, "Bianchi2015": 627, "Ramberg2021": 2732,
    "Shukla2008": 320, "Pohl2022": 1817, "Papastylianou2009": 562, "Hadi2009": 565,
    "Ratanasiripong2021": 267, "Szigeti2017": 211, "Hodge1974": 107, "Baka2015": 316,
    "Othman2019": 356, "Skaalvik2020": 262, "Li2020": 1741, "Gosnell2021": 123,
    "Capone2020": 285, "Chan2002": 83, "Zhang2014": 590, "Vladut2011": 177,
    "Liu2021_449": 449, "Fimian1983": 365, "Katsantonis2020": 51782,
    "Ratanasiripong2020": 174, "Jurado2005": 496, "Bianchi2021": 5520,
    "Bianchi2014": 5575, "Hammen1982": 75, "Mendez2020": 210, "Jepson2006": 95,
    "AlGelban2008": 195, "Lee2020": 150, "Bounds2018": 108, "Pressley2021_329": 329,
    "Yaman2015": 436, "Cook2019": 180, "Okebukolal1992": 368, "Klassen2010": 951,
    "Proctor1992": 256, "Akin2019": 460, "Chan1998": 415, "Adeniyi2010": 50,
    "Beer1992": 86, "Liu2021_907": 907, "Shin2013": 499, "Genoud2021": 470,
    "Steinhardt2011": 267, "Pressley2021_359": 359, "Schonfeld2016": 1386,
    "Bianchi2016": 184, "Desouky2017": 568, "JonesRincon2019": 3003,
    "Kinnunen1994": 1012, "Martinez2020": 215, "Capone2019": 609, "Aydogan2009": 255,
    "Belcastro1983": 428, "Capel1992": 640, "Ptacek2019": 2394, "Schonfeld1992": 255,
    "Besse2015": 3003, "Peele2020": 444, "Mahan2010": 168, "Borrelli2014": 113,
    "Hadi2008": 565, "Ali2021": 375, "SoriaSaucedo2018": 43845, "Gluschkoff2016": 76,
    "Nakada2016": 1006, "Georgas1984": 129,
}
claimed = 143288
naive = sum(samples.values())
print(f"articles counted once: {len(samples)}")
print(f"sum of printed sample sizes: {naive}")
print(f"claimed total in Section 3.1: {claimed}")
print(f"printed sum minus claimed: {naive - claimed}")
print(f"printed sample range: min={min(samples.values())} max={max(samples.values())}")
# Corrections implied by the tables themselves:
# Reversed fractions (respondents/invited): Cook 105/180, Capel 405/640, Belcastro 359/428, Al-Gelban 189/195.
print(f"Cook 105/180 = {105/180*100:.1f}% (printed 58.5%); Capel 405/640 = {405/640*100:.1f}% (printed 63.3%)")
print(f"Belcastro 359/428 = {359/428*100:.1f}% (printed 84%); Al-Gelban 189/195 = {189/195*100:.1f}% (printed 96.9%)")
# Conflicting duplicate entries: Aydogan country Ns 83+78+74=235 (Table A2 SS=235, not 255);
# Jurado 498/602=82.7% (Table A2, not 496); Gosnell 124/400=31.0% (Table A2, not 123).
print(f"Aydogan country sum 83+78+74 = {83+78+74}; Jurado 498/602 = {498/602*100:.1f}%")
corrections = {"Cook2019": 105, "Capel1992": 405, "Belcastro1983": 359, "AlGelban2008": 189,
               "Aydogan2009": 235, "Jurado2005": 498, "Gosnell2021": 124}
corrected = naive + sum(corrections[k] - samples[k] for k in corrections)
print(f"sum after those corrections: {corrected}")
print(f"corrected sum minus claimed: {corrected - claimed}")
'''.strip() + "\n"

script_designs = r'''
# Standalone check of the study-design split claimed in Section 3.1:
# 67 quantitative cross-sectional studies, 1 mixed study, 2 randomized controlled trials.
# Counts below are tallied from the Study Design column of Tables A1 and A2,
# counting each of the 70 articles once (Table A1 label preferred where a study is in both tables).
design_counts = {
    "Cross-sectional": 46,          # includes one "Cross- sectional" spacing variant
    "Survey": 17,                   # includes one single-stage cluster survey
    "Longitudinal": 2,              # Skaalvik et al. 2020; Schonfeld 1992
    "Analytical": 1,                # Bianchi et al. 2014
    "Mixed research method": 1,     # Akin 2019
    "Random Sampling": 1,           # Martinez et al. 2020 (a sampling method, not a design label for a trial)
    "Randomized control trial": 1,  # Peele et al. 2020 only
    "Randomized selection": 1,      # Gluschkoff et al. 2016 (selection method, no control group described)
}
total = sum(design_counts.values())
print(f"articles counted: {total}")
for k, v in design_counts.items():
    print(f"{k}: {v}")
print(f"randomized controlled trial label: {design_counts['Randomized control trial']} (claimed: 2)")
print(f"longitudinal label: {design_counts['Longitudinal']} (claimed cross-sectional in the 67)")
print(f"cross-sectional + survey labels: {design_counts['Cross-sectional'] + design_counts['Survey']}")
print(f"plus Analytical and Random Sampling: {design_counts['Cross-sectional'] + design_counts['Survey'] + design_counts['Analytical'] + design_counts['Random Sampling']}")
print("Reaching the claimed 67 cross-sectional studies requires also counting both longitudinal studies as cross-sectional.")
print(f"mixed-method label: {design_counts['Mixed research method']} (claimed: 1)")
'''.strip() + "\n"

script_continents = r'''
# Standalone check of the continent percentages in Section 3.1 and Figure 2:
# Europe 40%, Asia 30%, North America 19%, Africa 6%, South America 1%, Oceania 4%.
# Countries below are transcribed from Tables A1 and A2, one entry per article (70 articles).
# Assignment used here: Turkey studies counted as Asia; the three-country Aydogan study counted as Europe;
# the 15-country Katsantonis study left unassigned (it spans multiple continents, as the review itself notes).
studies = [
    ("Adeniyi2010", "Nigeria", "Africa"), ("Akin2019", "Turkey", "Asia"),
    ("AlGelban2008", "Saudi Arabia", "Asia"), ("Ali2021", "Fiji", "Oceania"),
    ("Aydogan2009", "Turkey/Germany/Cyprus", "Europe"), ("Baka2015", "Poland", "Europe"),
    ("Beer1992", "US", "North America"), ("Belcastro1983", "US", "North America"),
    ("Besse2015", "US", "North America"), ("Bianchi2014", "France", "Europe"),
    ("Bianchi2015", "France", "Europe"), ("Bianchi2016", "New Zealand", "Oceania"),
    ("Bianchi2021", "France/Spain/Switzerland", "Europe"), ("Borrelli2014", "Italy", "Europe"),
    ("Bounds2018", "US", "North America"), ("Capel1992", "UK", "Europe"),
    ("Capone2019", "Italy", "Europe"), ("Capone2020", "Italy", "Europe"),
    ("Chan1998", "Hong Kong", "Asia"), ("Chan2002", "China", "Asia"),
    ("Cook2019", "US", "North America"), ("Desouky2017", "Egypt", "Africa"),
    ("Fimian1983", "US", "North America"), ("Genoud2021", "Switzerland", "Europe"),
    ("Georgas1984", "Greece", "Europe"), ("Gluschkoff2016", "Finland", "Europe"),
    ("Gosnell2021", "Malaysia", "Asia"), ("Hadi2008", "Malaysia", "Asia"),
    ("Hadi2009", "Malaysia", "Asia"), ("Hammen1982", "US", "North America"),
    ("Hodge1974", "Wales, England", "Europe"), ("Jepson2006", "UK", "Europe"),
    ("JonesRincon2019", "US", "North America"), ("Jurado2005", "Spain", "Europe"),
    ("Katsantonis2020", "15 countries", "Multi-continent"),
    ("Kidger2016", "UK", "Europe"), ("Kinnunen1994", "Finland", "Europe"),
    ("Klassen2010", "Canada", "North America"), ("Lee2020", "Malaysia", "Asia"),
    ("Li2020", "China", "Asia"), ("Liu2021_449", "China", "Asia"),
    ("Liu2021_907", "China", "Asia"), ("Mahan2010", "US", "North America"),
    ("Martinez2020", "Spain", "Europe"), ("Mendez2020", "Spain", "Europe"),
    ("Nakada2016", "Japan", "Asia"), ("Okebukolal1992", "Nigeria", "Africa"),
    ("Okwaraji2015", "Nigeria", "Africa"), ("Othman2019", "Malaysia", "Asia"),
    ("Papastylianou2009", "Greece", "Europe"), ("Peele2020", "Ghana", "Africa"),
    ("Pohl2022", "Hungary", "Europe"), ("Pressley2021_329", "US", "North America"),
    ("Pressley2021_359", "US", "North America"), ("Proctor1992", "UK", "Europe"),
    ("Ptacek2019", "Czech Republic", "Europe"), ("Ramberg2021", "Sweden", "Europe"),
    ("Ratanasiripong2020", "Japan", "Asia"), ("Ratanasiripong2021", "Thailand", "Asia"),
    ("Schonfeld1992", "US", "North America"), ("Schonfeld2016", "US", "North America"),
    ("Shin2013", "Korea", "Asia"), ("Shukla2008", "India", "Asia"),
    ("Skaalvik2020", "Norway", "Europe"), ("SoriaSaucedo2018", "Mexico", "North America"),
    ("Steinhardt2011", "US", "North America"), ("Szigeti2017", "Hungary", "Europe"),
    ("Vladut2011", "Romania", "Europe"), ("Yaman2015", "Turkey", "Asia"),
    ("Zhang2014", "China", "Asia"),
]
claimed = {"Europe": 40, "Asia": 30, "North America": 19, "Africa": 6, "South America": 1, "Oceania": 4}
n = len(studies)
print(f"articles listed: {n}")
for continent in ["Europe", "Asia", "North America", "Africa", "South America", "Oceania", "Multi-continent"]:
    c = sum(1 for _, _, cont in studies if cont == continent)
    print(f"{continent}: {c} studies = {c/n*100:.1f}% (claimed {claimed.get(continent, '-')})")
us = sum(1 for _, country, _ in studies if country == "US")
print(f"US-only studies: {us} = {us/n*100:.1f}% of 70, already above the claimed 19% for all of North America")
print(f"North America (US {us} + Canada 1 + Mexico 1): {us+2} studies = {(us+2)/n*100:.1f}%")
print(f"single-country African studies (Nigeria 3 + Egypt 1 + Ghana 1): 5 = {5/n*100:.1f}% (claimed 6%)")
print(f"single-country South American studies: {sum(1 for _, _, cont in studies if cont == 'South America')} (claimed 1%)")
'''.strip() + "\n"

script_scales = r'''
# Standalone check of the scale denominators in Section 3.1 against the review's own
# outcome distribution in Figure 3 (and the totals in Figure 4).
# Distribution printed in Section 3.1 / Figure 3: outcome set -> number of articles.
distribution = {
    ("stress",): 9,
    ("burnout",): 8,
    ("depression",): 6,
    ("burnout", "depression"): 15,
    ("stress", "depression"): 5,
    ("burnout", "anxiety"): 2,
    ("anxiety", "depression"): 4,
    ("stress", "anxiety"): 4,
    ("burnout", "stress"): 1,
    ("anxiety", "depression", "stress"): 10,
    ("anxiety", "burnout", "depression"): 1,
    ("stress", "burnout", "anxiety"): 1,
    ("stress", "burnout", "depression"): 2,
    ("stress", "burnout", "anxiety", "depression"): 2,
}
print(f"total articles from Figure 3 groups: {sum(distribution.values())}")
for outcome in ["stress", "burnout", "anxiety", "depression"]:
    total = sum(n for outcomes, n in distribution.items() if outcome in outcomes)
    print(f"articles reporting {outcome}: {total}")
dep_or_anx = sum(n for outcomes, n in distribution.items() if "depression" in outcomes or "anxiety" in outcomes)
both = sum(n for outcomes, n in distribution.items() if "depression" in outcomes and "anxiety" in outcomes)
print(f"articles reporting depression or anxiety: {dep_or_anx} (overlap counted once: {both})")
print("Scale denominators used in Section 3.1: stress = 29, depression/anxiety = 55, burnout = 32")
print(f"stress: computed 34 vs used 29 (difference {34-29})")
print(f"depression or anxiety: computed {dep_or_anx} vs used 55 (difference {55-dep_or_anx})")
print(f"burnout: computed 32 vs used 32 (matches)")
print(f"DASS for stress: 9/29 = {9/29*100:.1f}% as printed; 9/34 = {9/34*100:.1f}% with the Figure 4 denominator")
print(f"CES-D for depression/anxiety: 14/55 = {14/55*100:.1f}% as printed; 14/{dep_or_anx} = {14/dep_or_anx*100:.1f}% with the computed denominator")
'''.strip() + "\n"

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "medium",
        "title": "Participant total in Section 3.1 does not match Tables A1 and A2 sample sizes",
        "headline": "The total number of teachers does not add up to the study-by-study list",
        "impact_tier": "minor",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "Section 3.1 says the 70 articles include 143,288 participants. Adding the sample size printed for each article once in Tables A1 and A2 gives 144,028, which is 740 higher. Even after correcting four reversed respondent/invited fractions and three conflicting duplicate entries using the percentages and country breakdowns printed in the tables themselves, the sum is 143,626, still 338 higher than claimed. One entry prints only '/267 (26%)' with no respondent number, so the claimed total cannot be reproduced from the published tables. The gap is small relative to the total and does not change the prevalence ranges, but the headline participant count is not verifiable as printed.",
        "anchors": [
            {"exact_quote": "total of 143,288 participants, who were all teachers.", "location": "Section 3.1 Study Characteristics", "source_kind": "text"},
            {"exact_quote": "180/105/58.5%", "location": "Table A1, Cook et al. row, Sample/Population Size", "source_kind": "appendix"},
            {"exact_quote": "640/405/63.3%", "location": "Table A1, Capel row, Sample/Population Size", "source_kind": "appendix"},
            {"exact_quote": "428/359 (84%)", "location": "Table A1, Belcastro et al. row, Sample/Population Size", "source_kind": "appendix"},
            {"exact_quote": "255/306 (83%)", "location": "Table A1, Aydogan row, Sample/Population Size", "source_kind": "appendix"},
            {"exact_quote": "SS = 235", "location": "Table A2, Aydogan row, Sample Size/Population Size", "source_kind": "appendix"},
            {"exact_quote": "/267 (26%)", "location": "Tables A1 and A2, Steinhardt et al. row, Sample Size/Population Size", "source_kind": "appendix"},
        ],
        "math_or_logic_trace": "Naive sum of the 70 printed sample sizes (each article once, Ramberg final SS=2732, Bianchi 2021 country Ns summed to 5520) = 144,028; 144,028-143,288=740. Reversed fractions corrected from the printed percentages: Cook 105/180=58.3% (printed 58.5%), Capel 405/640=63.3%, Belcastro 359/428=83.9% (printed 84%), Al-Gelban 189/195=96.9%. Duplicate conflicts corrected from the other table / country breakdown: Aydogan 83+78+74=235 (not 255), Jurado 498/602=82.7% (not 496), Gosnell 124/400=31.0% (not 123). Corrected sum = 143,626; 143,626-143,288=338. Steinhardt et al. prints no respondent number, so no reading of the printed tables yields 143,288. The claimed individual range 50 to 51,782 does match the smallest and largest printed samples.",
        "verification_script": script_total,
        "verification_stdout": run(script_total),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Study-design split in Section 3.1 does not match the design labels in Tables A1 and A2",
        "headline": "The stated mix of study designs does not match the appendix list",
        "impact_tier": "major",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "Section 3.1 states that 67 articles were quantitative cross-sectional studies, 1 was mixed quantitative-qualitative, and 2 were randomized controlled trials. Counting each article once in Tables A1 and A2 gives 46 labelled cross-sectional and 17 labelled survey (63 together), 2 labelled longitudinal, 1 analytical, 1 random-sampling, 1 mixed-method, 1 randomized selection, and only 1 labelled randomized control trial (Peele et al., Ghana). Reaching 67 cross-sectional studies requires counting both longitudinal studies as cross-sectional, and reaching 2 trials requires counting the Gluschkoff et al. study, described only as 'Randomized selection', as a randomized controlled trial. The design composition of the evidence base is therefore misstated, although the headline prevalence ranges themselves are not recalculated from these labels.",
        "anchors": [
            {"exact_quote": "quantitative cross-sectional studies. One study was a mixed quantitative and qualitative", "location": "Section 3.1 Study Characteristics", "source_kind": "text"},
            {"exact_quote": "two studies were randomized controlled trials.", "location": "Section 3.1 Study Characteristics", "source_kind": "text"},
            {"exact_quote": "Norway | Longitudinal | SS = 262", "location": "Table A1, Skaalvik et al. row, Study Design", "source_kind": "appendix"},
            {"exact_quote": "New York, US | Longitudinal | SS = 255", "location": "Table A2, Schonfeld row, Study Design", "source_kind": "appendix"},
            {"exact_quote": "Randomized control trial", "location": "Table A2, Peele et al. row, Study Design", "source_kind": "appendix"},
            {"exact_quote": "Randomized selection", "location": "Table A2, Gluschkoff et al. row, Study Design", "source_kind": "appendix"},
            {"exact_quote": "Mixed research method", "location": "Table A1, Akin row, Study Design", "source_kind": "appendix"},
        ],
        "math_or_logic_trace": "Tally of the 70 unique articles by the Study Design column in Tables A1/A2 (Table A1 label preferred): Cross-sectional 46, Survey 17, Longitudinal 2, Analytical 1, Mixed research method 1, Random Sampling 1, Randomized control trial 1, Randomized selection 1; total 70. Claimed split 67+1+2=70 leaves no room for longitudinal studies. Cross-sectional+Survey=63; adding Analytical and Random Sampling gives 65; the claimed 67 is reached only by also counting the 2 longitudinal studies as cross-sectional. Only 1 article carries the 'Randomized control trial' label; the second claimed trial can only be the 'Randomized selection' study, which the appendix describes as a selection method with no control group or intervention findings.",
        "verification_script": script_designs,
        "verification_stdout": run(script_designs),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Continent percentages in Section 3.1 and Figure 2 do not match the countries in Tables A1 and A2",
        "headline": "The continent breakdown does not match where the studies were actually done",
        "impact_tier": "major",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "Section 3.1 and Figure 2 report Europe 40%, Asia 30%, North America 19%, Africa 6%, South America 1% and Oceania 4% of studies. Counting one country (or country set) per article in Tables A1 and A2 gives a different picture: 14 studies were conducted in the US alone, plus 1 in Canada and 1 in Mexico, so at least 16 of 70 studies (22.9%) are North American, not 19%. Five single-country studies are African (Nigeria 3, Egypt 1, Ghana 1), which is 7.1%, not 6%; no single-country study is South American; and only 19 studies count as Asian even when the two Turkey studies are counted as Asian, well short of the 21 implied by 30% of 70. The geographic distribution of the evidence base is therefore misstated in Figure 2 and the accompanying text.",
        "anchors": [
            {"exact_quote": "conducted in Europe (40%), followed by Asia (30%) and North America (19%).", "location": "Section 3.1 Study Characteristics", "source_kind": "text"},
            {"exact_quote": "African, South America and Oceanian studies represented 6%, 1% and 4%, respectively", "location": "Section 3.1 Study Characteristics", "source_kind": "text"},
            {"exact_quote": "Figure 2. Summary of studies by continents.", "location": "Section 3.1 Study Characteristics, Figure 2 caption", "source_kind": "text"},
            {"exact_quote": "US | Survey | SS + 1386", "location": "Table A1, Schonfeld et al. row, Country", "source_kind": "appendix"},
            {"exact_quote": "Canada | Survey | 951/-", "location": "Table A1, Klassen row, Country", "source_kind": "appendix"},
            {"exact_quote": "Mexico | Cross-sectional | SS = 43,845", "location": "Table A2, Soria-Saucedo et al. row, Country", "source_kind": "appendix"},
        ],
        "math_or_logic_trace": "One entry per article for the 70 articles, with Turkey counted as Asia, the three-country Aydogan study counted as Europe, and the 15-country Katsantonis study left unassigned as multi-continent (the review notes one study spanned multiple continents): Europe 27/70=38.6%, Asia 19/70=27.1%, North America 16/70=22.9%, Africa 5/70=7.1%, South America 0%, Oceania 2/70=2.9%, multi-continent 1. The North America and Africa figures are lower bounds that do not depend on how the two ambiguous multi-country studies are assigned: the US alone contributes 14 studies (20.0% of 70), already above the claimed 19% for the whole of North America, and Nigeria/Egypt/Ghana contribute 5 single-country African studies (7.1%). None of these matches the percentages printed in Section 3.1 and Figure 2 after ordinary rounding to whole percentages.",
        "verification_script": script_continents,
        "verification_stdout": run(script_continents),
        "related_flag_ids": [],
    },
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Scale denominators in Section 3.1 contradict the review's own outcome counts in Figures 3 and 4",
        "headline": "The numbers of studies behind the stress and mood scales do not match the review's own outcome counts",
        "impact_tier": "major",
        "claim_ids": ["C1"],
        "direction": "weakens",
        "summary": "Section 3.1 gives outcome groupings (Figure 3) that sum to 70 articles and imply 34 studies reporting stress, 32 reporting burnout, 24 reporting anxiety and 45 reporting depression (the totals shown in Figure 4), with 52 studies reporting depression or anxiety. The same section then calculates scale percentages using different denominators: 29 studies for stress scales and 55 studies for depression/anxiety scales, while correctly using 32 for burnout scales. Using 29 instead of 34 inflates the reported share for the Depression Anxiety Stress Scale as a stress measure from 26.5% (9 of 34) to the printed 31%; using 55 instead of 52 understates the CES-D share from 26.9% (14 of 52) to the printed 25%. At least one of the two sets of numbers in Section 3.1 is wrong.",
        "anchors": [
            {"exact_quote": "Some articles reported on a single outcome, such as stress (N = 9), burnout (N = 8), or depression (N = 6).", "location": "Section 3.1 Study Characteristics, paragraph describing Figure 3", "source_kind": "text"},
            {"exact_quote": "Burnout and depression (N = 15), stress and depression (N = 5), burnout and anxiety (N = 2), anxiety and depression (N = 4), and stress and anxiety (N = 4), were commonly paired outcomes.", "location": "Section 3.1 Study Characteristics, paragraph describing Figure 3", "source_kind": "text"},
            {"exact_quote": "anxiety, depression, and stress (N = 10); anxiety, burnout and depression (N = 1); stress, burnout and anxiety (N = 1); stress, burnout, and depression (N = 2).", "location": "Section 3.1 Study Characteristics, paragraph describing Figure 3", "source_kind": "text"},
            {"exact_quote": "The most frequently utilized scales for measuring depressive or anxiety symptoms (55 studies) were", "location": "Section 3.1 Study Characteristics, scales paragraph", "source_kind": "text"},
            {"exact_quote": "For the 29 studies measuring stress, the most common scales utilized were", "location": "Section 3.1 Study Characteristics, scales paragraph", "source_kind": "text"},
            {"exact_quote": "Most of the articles (27 of 32; 84%) used", "location": "Section 3.1 Study Characteristics, scales paragraph", "source_kind": "text"},
        ],
        "math_or_logic_trace": "Summing the Figure 3 outcome groups that include stress: 9 (stress only) + 5 (stress/depression) + 4 (stress/anxiety) + 1 (burnout/stress) + 10 (anxiety/depression/stress) + 1 (stress/burnout/anxiety) + 2 (stress/burnout/depression) + 2 (all four) = 34, matching Figure 4 (Stress 34, Burnout 32, Anxiety 24, Depression 45). Depression-or-anxiety studies = 70 minus the 18 studies reporting neither (9 stress-only + 8 burnout-only + 1 burnout/stress) = 52; equivalently 45 + 24 - 17 reporting both. The scales paragraph nevertheless uses 29 for stress and 55 for depression/anxiety. Corrected shares: DASS stress 9/34=26.5% not 9/29=31.0%; CES-D 14/52=26.9% not 14/55=25.5%. The burnout denominator (32) is the only one that agrees with Figure 4.",
        "verification_script": script_scales,
        "verification_stdout": run(script_scales),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Verified the PRISMA flow in Figure 1 and Sections 2.4/3.1: 10,493 identified minus 5,711 duplicates = 4,782 screened; 4,782 minus 4,592 irrelevant = 190 full-text; 190 minus 120 excluded = 70 included; the nine exclusion reasons in Figure 1 (31+25+19+13+11+12+4+3+2) sum to 120. No flaw found there.",
        "Counted the unique articles in Tables A1 and A2 (113 appendix rows collapse to 70 distinct articles, counting the two distinct Liu et al. 2021 and two distinct Pressley 2021 articles separately, and counting Hammen et al. 1982 and Othman et al. 2019 once despite their different reference numbers in the two tables). The claimed 70 articles matches.",
        "Checked the claimed individual sample-size range: smallest printed sample 50 (Adeniyi et al.) and largest 51,782 (Katsantonis), matching Section 3.1. The participant total itself does not match (see ticket on the total).",
        "Checked publication years from Tables A1/A2: 55 of 70 articles from 2007-2022 (78.6%, printed 79%) and 15 from 1974-2006 (21.4%, printed 21%), range 1974-2022. No flaw found there.",
        "Checked reported response rates in Tables A1/A2: minimum 13% (Akin), maximum 97.4% (Hadi et al.), and median 77% across the 35 articles reporting a rate, matching Section 3.1.",
        "Summed the Figure 3 outcome groups in Section 3.1: they total 70 articles and imply 45 depression, 34 stress, 32 burnout and 24 anxiety studies, matching the bar totals in Figure 4. The flaw is only in the different scale denominators used later in the same section (see ticket on scales).",
        "Dismissed the single forensics sample-drift flag (308 to 10) as a false positive: 308 is the Genoud et al. subgroup count in Tables A1/A2 (two-thirds of SS=470 below average on all three dimensions), and 10 in Section 3.1 is the count of articles reporting the anxiety/depression/stress outcome grouping, not a sample size. No ticket was opened for it.",
        "Tallied study designs, countries/continents, scale denominators and sample sizes from Tables A1/A2 against Section 3.1 and Figures 2-4, with standalone Python recomputations for each mismatch ticketed.",
    ],
}

OUT.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {OUT} with {len(tickets)} tickets")
for t in tickets:
    print("---", t["title"])
    print(t["verification_stdout"])
