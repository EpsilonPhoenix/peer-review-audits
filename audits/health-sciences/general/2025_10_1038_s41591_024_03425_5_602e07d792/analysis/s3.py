# Roles stated in Methods for DSB and JG
roles_each = [
    "drafted the initial candidate item list",
    "collated and analyzed free-text responses and used themes to rephrase, merge, or suggest items",
    "chaired the consensus meetings",
]
print(f"Distinct stated process roles for DSB: {len(roles_each)}")
print(f"Distinct stated process roles for JG: {len(roles_each)}")
for role in roles_each:
    print(f"- {role}")
