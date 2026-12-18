# Participants could complete an integer number of cases, from 0 to 6.
# With 50 participants, the median is the average of the 25th and 26th
# ordered counts, so it can only be a whole number or half a number.
possible_medians = sorted({(a + b) / 2 for a in range(7) for b in range(7)})
print("Participants: 50")
print("Completed cases per participant: integers from 0 to 6")
print(f"Possible medians for n=50: {possible_medians}")
print(f"5.2 is a possible median: {5.2 in possible_medians}")
print("Reported in Results: median number of completed cases = 5.2")
print("Reported in Abstract: average (mean) cases completed = 5.2")
