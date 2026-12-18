# Standalone check of the grading contradiction.
# Quotes are hardcoded from Section 3.7.1 (Discussion) and
# Section 3.7.4 (Implications for practice) of the chapter.
discussion_3_7_1 = "In a scoping review no rating of the quality of evidence is provided, therefore recommendations for practice cannot be graded."
implications_3_7_4_no_assessment = "no assessment of methodological quality takes place as part of a scoping review"
implications_3_7_4_must_use_grades = "If implications for practice are included, the JBI Grades of Recommendation must be used (The Joanna Briggs Institute, 2014)."

cannot_be_graded = "cannot be graded" in discussion_3_7_1
no_quality_assessment = implications_3_7_4_no_assessment in "It may not be possible to develop recommendations for practice from the results of a scoping review as no assessment of methodological quality takes place as part of a scoping review."
must_use_grades_if_included = "must be used" in implications_3_7_4_must_use_grades

print(f"Section 3.7.1 says recommendations cannot be graded: {cannot_be_graded}")
print(f"Section 3.7.4 says no methodological quality assessment takes place: {no_quality_assessment}")
print(f"Section 3.7.4 says Grades of Recommendation must be used if implications are included: {must_use_grades_if_included}")
print(f"Contradiction present: {cannot_be_graded and must_use_grades_if_included}")
assert cannot_be_graded and must_use_grades_if_included
print("CONTRADICTION CONFIRMED: practice recommendations both cannot be graded and must be graded if included.")
