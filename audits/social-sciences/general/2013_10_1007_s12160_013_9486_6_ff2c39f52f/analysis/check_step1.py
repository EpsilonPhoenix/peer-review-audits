# Numbers hard-coded from Results, Step 1 (prototype classification system):
# "Of the 124 BCTS in the prototype classification system, 32 were removed: five
#  composite BCTs and 26 BCTs overlapping with others were rated to have better definitions.
#  One additional BCT was identified ... This produced a list of 94 BCTs."
prototype = 124
stated_removed = 32
composite_removed = 5
overlapping_removed = 26
added = 1
stated_list = 94

breakdown_removed = composite_removed + overlapping_removed
list_from_stated_removed = prototype - stated_removed + added
list_from_breakdown = prototype - breakdown_removed + added

print(f"breakdown_removed={breakdown_removed} (stated_removed={stated_removed})")
print(f"list_from_stated_removed={list_from_stated_removed} (stated_list={stated_list})")
print(f"list_from_breakdown={list_from_breakdown}")
print(f"breakdown_matches_stated_removed={breakdown_removed == stated_removed}")
print(f"stated_removed_matches_stated_list={list_from_stated_removed == stated_list}")
