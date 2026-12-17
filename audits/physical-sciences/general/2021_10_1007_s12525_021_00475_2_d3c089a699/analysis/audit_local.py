"""Local audit checks (not part of submission). Verifies counts, absence of inferential stats, citation presence in PDF bibliography."""
import re, json
import fitz  # pymupdf, deprecated alias warning ok
text = open('parsed/paper.md').read()
flat = re.sub(r'\s+', ' ', text)
print("== inferential-statistic tokens (expect 0) ==")
for name, pat in [('p-value', r'\bp\s*[=<]'), ('t(', r'\bt\s*\('), ('F(', r'\bF\s*\('),
                  ('confidence interval', r'confidence interval'), ('n=', r'\bn\s*=')]:
    print(name, len(re.findall(pat, flat, re.I)))
print("percent contexts:", re.findall(r'.{60}\d+\.?\d*%.{60}', flat))
print("\n== table row counts ==")
for tf in ['parsed/tables/table_1.json','parsed/tables/table_2.json']:
    d=json.load(open(tf)); print(tf, d['caption'], len(d['rows']), [r[0].replace(chr(10),' ') for r in d['rows']])
print("\n== enumerations in text ==")
for phrase in ["data input, feature extraction, model building, and model assessment",
               "four fundamental challenges", "three types of ML", "five groups"]:
    print(phrase, phrase.lower() in flat.lower())
for h in ["Managing the triangle of architecture", "Awareness of bias and drift in data",
          "Unpredictability of predictions and the need for explainability",
          "Resource limitations and transfer learning"]:
    print("challenge heading:", h, h in flat)
print("\n== surnames cited in text present in PDF bibliography (pp.9-11) ==")
doc = fitz.open('raw/paper.pdf')
bib = " ".join(doc[i].get_text() for i in range(8,11))
bibflat = re.sub(r'\s+',' ',bib)
for s in ['García','Kühl','Madani','Amorós','Young','Jayanth Balaji','Zhang, Y.','Rudin','Westerlund']:
    print(s, s in bibflat)
print("\npages:", len(doc))
