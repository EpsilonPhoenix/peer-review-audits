# Table 1 counts by methodology (n = 19 ICR studies out of N = 103 interview studies)
case_study = 9
mixed_method = 6
others = 3
phenomenology = 1
total_icr = case_study + mixed_method + others + phenomenology
print(f"Table 1 methodology counts: case={case_study} ({100*case_study/103:.1f}%), mixed={mixed_method} ({100*mixed_method/103:.1f}%), others={others}, phenom={phenomenology}, sum={total_icr}")
print(f"Text claims 'both ... each have nine studies' -> mixed_method is {mixed_method}, not 9 (9/103={100*9/103:.1f}% != 5.8%)")
# Disagreement resolution consistency (Fig 4C / RQ2b vs Section 8.3)
print(f"Fig 4(C): no_discussion=10/19 ({100*10/19:.0f}%), no_detail=8/19 ({100*8/19:.0f}%), detail=1/19 ({100*1/19:.0f}%)")
print("Section 8.3 reports '32%' (which matches Fig 4A unknown data%: 6/19 = 31.6%), not 53% (10/19)")
