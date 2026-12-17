from datetime import date
# Methods dates: Round 1 participants; Ethics; Consensus Meeting
round_start = date(2024, 3, 1)      # Round 1: 01 March to 23 April 2024
ethics_exemption = date(2024, 3, 26)
round_end = date(2024, 4, 23)
meeting_1 = date(2024, 4, 22)       # consensus meetings 22 and 24 April
meeting_2 = date(2024, 4, 24)
registration = date(2024, 5, 2)     # EQUATOR registration
print(f"Ethics exemption minus Round 1 start: {(ethics_exemption - round_start).days} days")
print(f"Round 1 end minus first consensus meeting: {(round_end - meeting_1).days} day(s)")
print(f"Registration minus second consensus meeting: {(registration - meeting_2).days} days")
