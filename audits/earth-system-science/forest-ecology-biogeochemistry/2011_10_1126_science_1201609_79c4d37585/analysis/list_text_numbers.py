import re

with open("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1126_science_1201609_79c4d37585/parsed/paper.md") as f:
    lines = f.readlines()[:387]

text = "".join(lines)
# Print every line containing a digit (excluding page headers and author affiliations lines 69-82)
for i, line in enumerate(lines, 1):
    if 69 <= i <= 82:
        continue
    if "www.sciencexpress.org" in line:
        continue
    if re.search(r"\d", line):
        print(f"L{i:03d}: {line.rstrip()}")
