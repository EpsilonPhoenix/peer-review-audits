# Standalone check of the "2 billion people with obesity" statement.
# Numbers hardcoded from the paper itself:
# - Executive summary: "In 2015, obesity was estimated to affect 2 billion people worldwide."
# - Body ("cluster in time and place" section): the same 2 billion is called
#   "excess bodyweight"; subgroup obesity prevalence in 2016 is at most 14.9%
#   (adult women; girls 5.6%, boys 7.8%, men 10.8%).
# - Urban section: in 2015 urban populations were 54% (4 billion) of the world,
#   implying a 2015 world population of 4 / 0.54 billion.
world_population_2015_billion = 4.0 / 0.54
claimed_people_with_obesity_billion = 2.0
highest_listed_subgroup_prevalence = 0.149  # adult women, 14.9%

claimed_share = claimed_people_with_obesity_billion / world_population_2015_billion
max_possible_with_obesity_billion = world_population_2015_billion * highest_listed_subgroup_prevalence

print(f"Implied 2015 world population (billion): {world_population_2015_billion:.3f}")
print(f"Share implied by 2 billion with obesity: {claimed_share:.1%}")
print(f"Highest subgroup obesity prevalence in paper: {highest_listed_subgroup_prevalence:.1%}")
print(f"Maximum possible people with obesity at that rate (billion): {max_possible_with_obesity_billion:.3f}")
print(f"Claimed minus maximum possible (billion): {claimed_people_with_obesity_billion - max_possible_with_obesity_billion:.3f}")
