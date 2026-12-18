"""Standalone audit of counts hard-coded from the TRIPOD Statement paper.
Numbers transcribed from the paper text and its checklist Table:
- checklist parents 1-22, sub-rows and D/V labels as in the Table
- text lists: development-only 10a,10b,14,15; validation-only 10c,10e,12,13c,17,19a
- survey: 25 invited experts + 2 editors = 27 pool, 24 respondents
- meeting: 24 of 25 invited attended, 22 of attendees had responded to survey
"""
import re

rows = [
    ("1","D;V"),("2","D;V"),("3a","D;V"),("3b","D;V"),("4a","D;V"),("4b","D;V"),
    ("5a","D;V"),("5b","D;V"),("5c","D;V"),("6a","D;V"),("6b","D;V"),("7a","D;V"),
    ("7b","D;V"),("8","D;V"),("9","D;V"),("10a","D"),("10b","D"),("10c","V"),
    ("10d","D;V"),("10e","V"),("11","D;V"),("12","V"),("13a","D;V"),("13b","D;V"),
    ("13c","V"),("14a","D"),("14b","D"),("15a","D"),("15b","D"),("16","D;V"),
    ("17","V"),("18","D;V"),("19a","V"),("19b","D;V"),("20","D;V"),("21","D;V"),("22","D;V"),
]
parents = sorted({int(re.match(r"\d+", i).group()) for i, _ in rows})
print("numbered parents:", parents, "contiguous 1-22:", parents == list(range(1, 23)))
print("lettered sub-rows total:", len(rows))
d_only = [i for i, l in rows if l == "D"]; v_only = [i for i, l in rows if l == "V"]; dv = [i for i, l in rows if l == "D;V"]
print("D-only sub-rows:", d_only, "parents:", sorted({re.match(r'\d+', i).group() for i in d_only}, key=int))
print("V-only sub-rows:", v_only)
print("D;V sub-rows count:", len(dv))
assert sorted({re.match(r'\d+', i).group() for i in d_only}, key=int) == ["10", "14", "15"]  # 10a,10b,14,15 in text
assert v_only == ["10c", "10e", "12", "13c", "17", "19a"]  # exact text list
assert len(d_only) + len(v_only) + len(dv) == len(rows) == 37

# Survey / meeting partition (paper: 24 of 27 respondents; 25 experts + 2 editors;
# meeting 24 of 25 attended, 22 attendees had participated in survey)
assert 25 + 2 == 27
respondents = 24
attendees = 24
overlap = 22
print("survey pool 25+2 =", 25 + 2, "| nonrespondents in pool:", 27 - respondents)
print("meeting attendees not in survey:", attendees - overlap)
print("survey respondents not at meeting (implied, the 2 editors):", respondents - overlap)
print("nonrespondents among 25 experts:", 25 - overlap, "= 2 attendees + 1 absent invitee:", (attendees - overlap) + (25 - attendees))
assert (attendees - overlap) + (25 - attendees) == 25 - overlap
print("ALL COUNT CHECKS PASS - no arithmetic contradiction")
