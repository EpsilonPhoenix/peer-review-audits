# Standalone verification: numbers hardcoded from the paper.
# Section 4.4 (RQ2) reports 22 of 40 universities specified communication channels.
# The Discussion claims "less than half" implemented these channels.
specified = 22
total = 40
proportion = specified / total
half = total / 2
print(f"{specified}/{total} = {proportion:.2f} = {proportion*100:.1f}%")
print(f"Half of {total} is {half:.1f}; {specified} > {half:.1f}, so {specified}/{total} is more than half, not less than half.")
