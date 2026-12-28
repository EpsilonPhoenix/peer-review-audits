# Verification of Games/Computer-Assisted study-design counts
# Sources: Results -> Games or Computer-Assisted Interventions (sec:sec24) and Table 3

total_reported = 23
interventional_prose = 20
rcts = 11
pre_post = 8
observational = 4

interventional_sum = rcts + pre_post
total_with_prose_interventional = interventional_prose + observational
total_with_subtypes = rcts + pre_post + observational

print(f"Subtypes: RCT ({rcts}) + pre-post ({pre_post}) = {interventional_sum} (prose says {interventional_prose})")
print(f"Prose interventional ({interventional_prose}) + observational ({observational}) = {total_with_prose_interventional} (reported total {total_reported})")
print(f"Table 3 / subtypes: {rcts} + {pre_post} + {observational} = {total_with_subtypes} (matches total {total_reported})")
assert interventional_sum != interventional_prose
assert total_with_prose_interventional != total_reported
assert total_with_subtypes == total_reported
