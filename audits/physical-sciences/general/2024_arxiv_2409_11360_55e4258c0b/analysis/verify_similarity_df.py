import math

# Participant counts from Table 1 of the paper:
# Indians without AI = 24, Americans without AI = 29,
# Indians with AI = 36, Americans with AI = 29. Topics = 4.
ind_noai, usa_noai, ind_ai, usa_ai = 24, 29, 36, 29
topics = 4

def within_pairs(n):
    # pairs within one topic multiplied by 4 topics
    return topics * n * (n - 1) // 2

ind_noai_pairs = within_pairs(ind_noai)   # 4*C(24,2) = 1104
ind_ai_pairs = within_pairs(ind_ai)       # 4*C(36,2) = 2520
usa_noai_pairs = within_pairs(usa_noai)   # 4*C(29,2) = 1624
usa_ai_pairs = within_pairs(usa_ai)       # 4*C(29,2) = 1624

print(f"Indian within-culture pairs: NoAI={ind_noai_pairs}, AI={ind_ai_pairs}, pooled df={ind_noai_pairs+ind_ai_pairs-2} (reported 3622)")
print(f"American within-culture pairs: NoAI={usa_noai_pairs}, AI={usa_ai_pairs}, pooled df={usa_noai_pairs+usa_ai_pairs-2} (reported 3246)")
print(f"Natural Indian-vs-American within pairs: NoAI Indian={ind_noai_pairs}, NoAI American={usa_noai_pairs}, pooled df={ind_noai_pairs+usa_noai_pairs-2} (reported 2726)")
print(f"Participant-level pooled df if one averaged score per participant: Indian={ind_noai+ind_ai-2}, American={usa_noai+usa_ai-2}, natural={ind_noai+usa_noai-2}")

cross_noai = topics * ind_noai * usa_noai  # 2784
cross_ai = topics * ind_ai * usa_ai        # 4176
print(f"Cross-culture pairs: NoAI={cross_noai}, AI={cross_ai}, pooled df={cross_noai+cross_ai-2} (reported 6958)")
print(f"Essays behind the scores: Indian NoAI={ind_noai*topics}, Indian AI={ind_ai*topics}, American NoAI={usa_noai*topics}, American AI={usa_ai*topics}")
print(f"Reuses per essay within its own group/topic: Indian NoAI={ind_noai-1} partners, Indian AI={ind_ai-1} partners, Americans={usa_noai-1} partners")

# Internal consistency at pair level (not the flaw, but checked):
def implied_d(t, n1, n2):
    return t * math.sqrt(1/n1 + 1/n2)

print(f"Implied d from reported t at pair level: Indian={implied_d(-7.22, ind_noai_pairs, ind_ai_pairs):.3f} (reported -0.26), American={implied_d(-9.45, usa_noai_pairs, usa_ai_pairs):.3f} (reported -0.33)")
# Cross-culture Welch SE from reported SDs 0.11 and 0.13
welch_se = math.sqrt(0.11**2/cross_noai + 0.13**2/cross_ai)
print(f"Cross-culture mean difference implied by t=-17.89 with reported SDs 0.11/0.13: {17.89*welch_se:.3f} cosine units (rounded means 0.48 to 0.54 allow roughly 0.05 to 0.06)")
