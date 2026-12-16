import re, json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_4720697c8acc/data/papers/1286666_9efaf44088")
text = (root/"parsed/paper.md").read_text()
flat = " ".join(text.split())

# C1 domains
domains = ["patient selection","index test","reference standard","flow and timing"]
print("domains all present:", all(d in flat for d in domains), "count=", len(domains))
# C4 phases
phases = ["summarize the review question","tailor the tool and produce review-specific guidance","construct a flow diagram for the primary study","judge bias and applicability"]
print("phases all present:", all(p in flat for p in phases), "count=", len(phases))
# C2: first 3 of 4 -> 3 <=4, excludes flow and timing
print("first3 <= total4:", 3 <= 4)
# bibliographic arithmetic
print("page span 529-536 inclusive =", 536-529+1)
print("volume/issue in citation matches fields:", ("155:8(2011)" in flat), ("N° del Volume\n155" in text), ("Fascicolo\n8" in text))
print("DOI contains 155-8:", "0003-4819-155-8" in flat)
print("DOI occurrences:", flat.count("10.7326/0003-4819-155-8-201110180-00009"))
print("year 2011 occurrences in citation:", flat.count("155:8(2011)"))
# duplicate abstract identical?
abs1 = flat.split("## Abstract")[1].split("• Scheda breve")[0].strip()
abs2 = flat.split("## 4. Articolo su rivista")[1].split("QUADAS-2: a revised tool")[0].strip()
print("abstract copies identical:", abs1==abs2)
print("abstract1:", abs1[:120])
# any statistical reporting?
for pat in [r"\bp\s*[<=>]", r"\b95%\s*CI\b", r"\bmean\b", r"\bSE\b", r"\bp-value\b", r"\bOR\b", r"\bAUC\b", r"\bsensitivity\b", r"\bspecificity\b"]:
    print(pat, len(re.findall(pat, flat, flags=re.I)))
# numbers present
nums = re.findall(r"\d+(?:\.\d+)?", flat)
print("numeric tokens:", nums)
# authors count in Tutti gli autori
m = re.search(r"Tutti gli autori\s+(.*?)\s+Tipologia", flat)
print("author string:", m.group(1) if m else None)
if m:
    authors = [a.strip() for a in m.group(1).split(";")]
    print("n author entries incl group:", len(authors), authors)
# forensics
f=json.load(open(root/"forensics.json"))
print("forensics flags:", len(f["flags"]), "checks:", f["checks_run"], "num_tables:", f["metadata"]["num_tables"])
print("tables dir:", list((root/"parsed/tables").iterdir()))
print("replication:", list((root/"replication").iterdir()))
