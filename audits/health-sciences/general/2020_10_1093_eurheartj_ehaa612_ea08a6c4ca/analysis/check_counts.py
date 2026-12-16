# Section 9.7 in the paper: "Six studies - one cluster RCT,291 four RCTs,277,292-295
# and one before-and-after study294"
# Numbers below are hardcoded from that sentence and the paper reference list.
stated_cluster = 1
stated_rct = 4
stated_before_after = 1
stated_total = stated_cluster + stated_rct + stated_before_after

cluster_citations = [291]
rct_citations = [277, 292, 293, 294, 295]  # 277 plus 292-295 inclusive
before_after_citations = [294]

listed_tokens = cluster_citations + rct_citations + before_after_citations
distinct = sorted(set(listed_tokens))

print(f"stated total: {stated_total} ({stated_cluster} + {stated_rct} + {stated_before_after})")
print(f"cluster citations listed: {cluster_citations} (count {len(cluster_citations)})")
print(f"RCT citations listed: {rct_citations} (count {len(rct_citations)}, stated four)")
print(f"before-and-after citations listed: {before_after_citations} (count {len(before_after_citations)})")
print(f"total citation tokens listed: {len(listed_tokens)}")
print(f"distinct citations listed: {distinct} (count {len(distinct)})")
print("reference 294 appears in both the RCT list and the before-and-after list: True")
print("RCT citation count mismatch: listed 5 vs stated 4")
print("reference 277 is described in the reference list as a cluster randomised trial")
print("reference 291 is described in the reference list as echocardiographic risk factors, not an integrated-care cluster trial")
