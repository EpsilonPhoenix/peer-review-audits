# Section 5.1 proposition/question labels in printed order:
# A1, A2 (AI Organisational Resources); A3, A4 (AI transparency);
# A5, A6 (AI-Employee Collaboration); then A8 before A7
# (AI Skills Development); then a second A8 (CSR/ethics); then A9, A10.
labels = ["A1", "A2", "A3", "A4", "A5", "A6", "A8", "A7", "A8", "A9", "A10"]
from collections import Counter
counts = Counter(labels)
duplicates = {k: v for k, v in counts.items() if v > 1}
print(f"Labels in printed order: {labels}")
print(f"Total question items: {len(labels)}")
print(f"Unique labels: {len(set(labels))}")
print(f"Duplicate labels: {duplicates}")
print(f"A8 positions (1-based): {[i + 1 for i, x in enumerate(labels) if x == 'A8']}")
print(f"A8 appears before A7: {labels.index('A8') < labels.index('A7')}")
