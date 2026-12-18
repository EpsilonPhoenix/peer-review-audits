"""Standalone check of numbers quoted in the paper (hardcoded from the text)."""
# Step 6 worked example (Section 4.2, Step 6)
anticipated_low, anticipated_high = 15, 30
final_sample = 17
cited_saturation_low, cited_saturation_high = 9, 17  # Hennink and Kaiser 2022, as cited
saturation_point = 14  # 14th interview: no new codes thereafter
codes_initial, codes_final = 81, 62
# Step 6 caveat: Kim, Sefcik, and Bradway (2017) review range (NOT this study's sample)
review_low, review_high = 8, 1932
review_common_low, review_common_high = 11, 20
# Step 5 cited Kamau et al. (2023) analysis cascade
kamau = [596, 359, 21, 8]  # meaning units > codes > subcategories > categories

print("final in anticipated 15-30:", anticipated_low <= final_sample <= anticipated_high)
print("saturation point 14 in cited 9-17:", cited_saturation_low <= saturation_point <= cited_saturation_high)
print("interviews after saturation point (17-14):", final_sample - saturation_point)
print("code reduction 81->62:", codes_initial - codes_final, f"({(codes_initial-codes_final)/codes_initial:.1%})")
print("final 17 in most-common 11-20:", review_common_low <= final_sample <= review_common_high)
print("forensic arithmetic 1932-17:", review_high - final_sample,
      f"({(review_high-final_sample)/review_high:.2%})",
      "-- arithmetic correct, but 1932 is the cited review maximum, not this study's N")
print("Kamau cascade strictly decreasing:", all(a > b for a, b in zip(kamau, kamau[1:])))
print("pages 5181-5195 inclusive:", 5195 - 5181 + 1)
import datetime
print("received->accepted days:", (datetime.date(2024, 9, 6) - datetime.date(2024, 8, 14)).days)
