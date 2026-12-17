# Section 4.3.2.4.4 (fish) claim and References entry 440, transcribed from the paper.
claim = "eating fish two to four times a week is associated with a 6% lower risk of stroke.440"
reference_440_title = "Vitamin D and risk of cause-specific death: systematic review and meta-analysis of observational cohort and randomised intervention studies"
claim_is_about_fish_servings = ("fish" in claim) and ("times a week" in claim)
reference_440_is_about_fish_servings = "fish" in reference_440_title.lower()
print("Claim is about fish servings per week:", claim_is_about_fish_servings)
print("Reference 440 title is about fish servings per week:", reference_440_is_about_fish_servings)
print("Citation mismatch confirmed:", claim_is_about_fish_servings and not reference_440_is_about_fish_servings)
