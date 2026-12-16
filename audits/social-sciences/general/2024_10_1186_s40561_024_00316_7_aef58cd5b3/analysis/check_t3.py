# Database/article counts hardcoded from the paper:
# Abstract and Systematic review method: four databases named
#   ProQuest, IEEE Xplore, ScienceDirect, and Web of Science; 14 articles included.
# Fig. 1 per-database identified counts: 18 + 22 + 16 + 14 = 70.
# Limitations wording: "review of literature from only 14 databases"
databases_named = ["ProQuest", "IEEE Xplore", "ScienceDirect", "Web of Science"]
per_database_identified = [18, 22, 16, 14]
articles_included_in_text = 14
databases_claimed_in_limitations = 14

print(f"databases_named_count = {len(databases_named)}")
print(f"databases_named = {databases_named}")
print(f"per_database_identified_sum = {sum(per_database_identified)}")
print(f"articles_included_in_text = {articles_included_in_text}")
print(f"databases_claimed_in_limitations = {databases_claimed_in_limitations}")
print(f"limitations_overstatement_factor = {databases_claimed_in_limitations / len(databases_named)}")
