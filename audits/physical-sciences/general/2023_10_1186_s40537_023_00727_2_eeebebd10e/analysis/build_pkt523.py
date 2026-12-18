import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_c6dfdbf976c8/data/papers/10_1186_s40537_023_00727_2_eeebebd10e")
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")
lines = paper.splitlines()
doc = (root/"parsed/document.json").read_text(encoding="utf-8")

def line(idx1):
    # 1-based line number from read output
    return lines[idx1-1]

def doc_substr(start_marker, length_marker_end=None, span=260):
    i = doc.find(start_marker)
    assert i >= 0, start_marker
    return doc[i:i+span].split('",')[0]

# --- anchors from paper.md (single lines, exact) ---
# T1 class-count
a_t1_1 = line(730)
a_t1_2 = line(731)
a_t1_3 = line(712)  # "Here, a well-trained CNN model is deployed..."
a_t1_4 = line(713)
a_t1_5 = line(714)
a_t1_6 = line(720)

# T2 spin / overstatement
a_t2_1 = line(724)
a_t2_2 = line(725)
a_t2_3 = line(726)
a_t2_4 = line(727)
a_t2_5 = line(733)
a_t2_6 = line(734)
a_t2_7 = line(753)
a_t2_8 = line(756)
a_t2_9 = line(757)
# bibliography 257 title from document.json (exact substring, contains soft hyphen)
ref257 = doc_substr("257. Kim YJ")
# trim to title sentence ending at "endoscopic images."
end = ref257.find("endoscopic images.")
assert end > 0
ref257_title = ref257[:end+len("endoscopic images.")]

# T3 table
a_t3_tablecap = line(811)
a_t3_med1 = line(816)
a_t3_med2 = line(817)
a_t3_med3 = line(818)
a_t3_plant1 = line(821)
a_t3_plant2 = line(822)
a_t3_samedomain = line(743)
a_t3_samedomain2 = line(744)

ref262 = doc_substr("262. Pham TN")
end = ref262.find("feature selection.")
assert end > 0
ref262_title = ref262[:end+len("feature selection.")]

ref287 = doc_substr("287. Nasser AR")
end = ref287.find("monitoring of diabetes.")
assert end > 0
ref287_title = ref287[:end+len("monitoring of diabetes.")]

for x in [a_t1_1,a_t1_2,a_t2_1,ref257_title,ref262_title,ref287_title]:
    print("ANCHOR:", repr(x[:140]))

script1 = '''# Standalone check of the class-count argument.
# Survey text (Transfer learning for medical imaging): ImageNet models were
# designed for 1000 classes; medical images are stated to range from 2 to 10
# classes; the survey concludes this results in deeply heavy models.
# A classifier head with d input features and c classes has d*c weights + c biases.
# For any positive d it grows with c, so fewer classes make the head smaller.
# The survey itself also describes feature extraction as discarding all
# completely connected layers, so the 1000-class head is not retained at all.

def head_params(d, c):
    return d * c + c

for d in (512, 2048):
    p1000 = head_params(d, 1000)
    p10 = head_params(d, 10)
    p2 = head_params(d, 2)
    print(f"features={d}: 1000-class head={p1000}, 10-class head={p10}, 2-class head={p2}")
    print(f"  10-class head is {p1000/p10:.1f}x smaller; 2-class head is {p1000/p2:.1f}x smaller")
    assert p2 < p10 < p1000

print("Retained 1000-class head after discarding completely connected layers: 0 parameters")
print("Conclusion: reducing classes from 1000 to 2-10 shrinks the replaced/discarded head;")
print("it cannot by itself make the retained backbone heavier.")
'''

script2 = '''# Standalone check of the absolute wording "does not help".
# Survey-internal Figure 9 description, hardcoded from the survey text:
# row 1: both the ImageNet-transfer model and the same-domain model correct.
# row 2: ImageNet-transfer model missed, same-domain model correct.
# So the ImageNet model is correct on 1 of the 2 rows shown, not 0 of 2.
imagenet_correct = [True, False]   # row 1 correct, row 2 missed
same_domain_correct = [True, True] # both rows correct
print(f"Figure 9 rows shown: {len(imagenet_correct)}")
print(f"ImageNet-transfer correct: {sum(imagenet_correct)}/{len(imagenet_correct)} = {sum(imagenet_correct)/len(imagenet_correct):.2f}")
print(f"Same-domain correct: {sum(same_domain_correct)}/{len(same_domain_correct)} = {sum(same_domain_correct)/len(same_domain_correct):.2f}")

# Cited medical example checked in its abstract (Kim et al., endoscopic polyp
# classification, reference 257 in the survey): fine-tuning after ImageNet
# pre-training gave an 18.9% accuracy improvement over the non-transfer
# AlexNet baseline, described there as statistically significant.
improvement_257_pct = 18.9
print(f"Reference 257 cited-example improvement over non-transfer baseline: +{improvement_257_pct}%")
print("A universal 'does not help' claim means a benefit of exactly 0 in medical imaging.")
assert improvement_257_pct > 0
assert sum(imagenet_correct) > 0
print("Conclusion: benefit is not exactly 0 in the cited medical example, and the")
print("survey's own two-row example shows 1/2 correct, not 0/2. 'Little benefit /")
print("nearly as well' does not support the stronger absolute wording.")
'''

script3 = '''# Standalone counts from Table 1 of the survey ("Some examples of TL from
# the literature"), hardcoded from the printed reference ranges.
table = {
    "Industrial automation": [128, 234] + list(range(279, 286)),
    "Medical imaging": [22, 23, 123, 124, 213, 256] + list(range(286, 291)),
    "Wireless communications": list(range(291, 298)),
    "Plant diseases": [262] + list(range(298, 304)),
    "Machinery fault": list(range(304, 311)),
    "Software defect": list(range(311, 316)),
    "Activity recognition": list(range(316, 325)),
    "Object detection": [126] + list(range(325, 332)),
    "Internet of Things": list(range(332, 339)),
}
all_refs = [r for v in table.values() for r in v]
print(f"Table 1 entries total: {len(all_refs)}; unique: {len(set(all_refs))}; duplicates: {len(all_refs)-len(set(all_refs))}")
print(f"Missing numbers in 279-338 block: {sorted(set(range(279,339))-set(all_refs))}")
# The two mismatched listings verified against the cited papers' abstracts:
# 287 sits in the Medical imaging row (11 entries): a wearable diabetes
# glucose-monitoring study using a cascaded RNN-RBM time-series model.
# 262 sits in the Plant diseases row (7 entries): its proposed method is a
# feed-forward network with metaheuristic feature selection; transfer-learning
# CNNs (AlexNet, VGG16, ResNet-50) are only the baselines it compares against.
print(f"Medical imaging row entries: {len(table['Medical imaging'])}; mismatched example 287 is 1 of them = {1/len(table['Medical imaging'])*100:.1f}%")
print(f"Plant diseases row entries: {len(table['Plant diseases'])}; mismatched example 262 is 1 of them = {1/len(table['Plant diseases'])*100:.1f}%")
assert len(set(all_refs)) == len(all_refs) == 70
assert 287 in table["Medical imaging"] and 262 in table["Plant diseases"]
print("Conclusion: Table 1 has no duplicate or missing numbers in 279-338,")
print("so the problem is classification of listed studies, not range arithmetic.")
'''

def run(code):
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    return out.stdout.strip()

s1_out, s2_out, s3_out = run(script1), run(script2), run(script3)
print(s1_out); print("---"); print(s2_out); print("---"); print(s3_out)

ticket1 = {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "Fewer output classes cannot make the retained model heavier",
    "headline": "Fewer medical classes would make the final layer smaller, not the whole model heavier",
    "summary": "The survey argues that ImageNet models are heavy for medical tasks because they were built for 1000 classes while medical tasks involve only 2 to 10 classes. That reasoning is backwards for the part of the model that depends on class count: a classifier head, the layer that produces class scores, needs fewer weights when there are fewer classes. The survey also explains that in feature extraction all fully connected layers are discarded and only a new classifier is trained, so the original 1000-class head is not kept. The size of the retained backbone does not follow from the number of output classes.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        {"exact_quote": a_t1_1, "location": "Transfer learning section, Research problem in transfer learning for medical imaging", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t1_2, "location": "Transfer learning section, Research problem in transfer learning for medical imaging", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t1_3, "location": "Transfer learning section, Transfer learning approaches, Feature-extraction", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t1_4, "location": "Transfer learning section, Transfer learning approaches, Feature-extraction", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t1_5, "location": "Transfer learning section, Transfer learning approaches, Feature-extraction", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t1_6, "location": "Transfer learning section, Transfer learning approaches, Fine-tuning", "source_kind": "text", "file_path": "parsed/paper.md"},
    ],
    "math_or_logic_trace": "The survey states that ImageNet models were designed for 1000 classes, medical images range between 2 and 10 classes, and therefore deeply heavy models result. A class-score head with d features and c classes has d*c + c parameters, which increases with c for any d>0: with 2048 features it has 2,049,000 parameters for 1000 classes, 20,490 for 10 classes and 4,098 for 2 classes, so fewer classes shrink the head by factors of 100 and 500. The survey's own feature-extraction description discards all completely connected layers and trains only a new classifier, and its fine-tuning description re-initialises classifier layers, so the 1000-class head is replaced rather than retained. Backbone heaviness (depth and width of convolutional layers) is not determined by the discarded/replaced head's class count. The standalone script computes these head sizes for two feature widths and checks the ordering.",
    "verification_script": script1,
    "verification_stdout": s1_out,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "non_significant_spin",
    "severity": "medium",
    "title": "Little benefit is overstated as no benefit for medical imaging",
    "headline": "The survey says ImageNet transfer does not help medical images, but its own cited study and example show it can",
    "summary": "The survey says transfer from ImageNet does not help medical imaging, and that it has been proven not to significantly affect performance, with lightweight models trained from scratch performing nearly as well. Nearly as well and little benefit are not the same as no benefit. One study the survey itself cites for significant improvement from ImageNet transfer is a medical endoscopy study of polyp images, whose abstract reports an 18.9 percent accuracy improvement over a non-transfer baseline described as statistically significant. The survey's own two-row illustration also shows the ImageNet-transfer model classifying the first example correctly. Two illustrated rows, with no overall accuracy numbers, also cannot by themselves prove a general lesson about which transfer source is trustworthy.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        {"exact_quote": a_t2_1, "location": "Transfer learning section, Research problem in transfer learning for medical imaging", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t2_2, "location": "Transfer learning section, Research problem in transfer learning for medical imaging", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t2_3, "location": "Transfer learning section, Research problem in transfer learning for medical imaging", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": ref257_title, "location": "References, entry 257 (polyp image classification using transfer learning in endoscopic images)", "source_kind": "text", "file_path": "parsed/document.json"},
        {"exact_quote": a_t2_5, "location": "Transfer learning section, Research problem in transfer learning for medical imaging", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t2_6, "location": "Transfer learning section, Research problem in transfer learning for medical imaging", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t2_7, "location": "Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t2_8, "location": "Transfer learning section, Figure 9 discussion of two shoulder-abnormality examples", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t2_9, "location": "Transfer learning section, Figure 9 discussion conclusion", "source_kind": "text", "file_path": "parsed/paper.md"},
    ],
    "math_or_logic_trace": "Three different strengths of claim are conflated. (1) The survey sentence citing references 257 and 258 says ImageNet transfer significantly improved results versus training from scratch; reference 257, by its bibliography title, is transfer learning for polyp classification in endoscopic (medical) images, and its abstract reports fine-tuning after ImageNet pre-training with an 18.9 percent accuracy improvement over a non-transfer AlexNet baseline, described as statistically significant. A benefit above zero in a cited medical example contradicts a universal does-not-help claim. (2) The Raghu et al. result paraphrased in the survey is comparative near-equivalence (lightweight models nearly as well, little benefit on the tasks studied), which is weaker than proven no significant effect for medical imaging in general. (3) Figure 9 shows the ImageNet model correct in row 1 and incorrect in row 2 (1 of 2), and same-domain correct in both (2 of 2), with no aggregate accuracy, dataset size or confidence values reported; a two-row illustration cannot establish the general importance conclusion drawn from it. The standalone script hardcodes the 1/2 versus 2/2 outcomes and the +18.9 percent cited-example improvement and checks both are above zero.",
    "verification_script": script2,
    "verification_stdout": s2_out,
    "related_flag_ids": [],
}

ticket3 = {
    "violation_type": "citation_misrepresentation",
    "severity": "low",
    "title": "Table 1 misclassifies two listed studies by field and method",
    "headline": "Table 1 lists a glucose wearable study as medical imaging and a non-transfer mango study as a transfer-learning example",
    "summary": "Table 1 lists examples of transfer learning by field. In the medical imaging row, reference 287 is a wearable diabetes study that predicts blood glucose values over time, not a medical imaging study and not a transfer-learning method. In the plant diseases row, and again in the list of studies said to have improved the same-domain approach, reference 262 proposes a feed-forward network with metaheuristic feature selection for mango leaves; transfer-learning networks appear there only as comparison baselines. Listing these studies under the given fields and method overstates what they show, even though the table's reference numbers themselves contain no duplicates or gaps.",
    "impact_tier": "minor",
    "claim_ids": ["C3", "C4"],
    "direction": "weakens",
    "anchors": [
        {"exact_quote": a_t3_tablecap, "location": "Table 1 caption, Some examples of TL from the literature", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t3_med1, "location": "Table 1, Medical imaging row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t3_med2, "location": "Table 1, Medical imaging row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t3_med3, "location": "Table 1, Medical imaging row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": ref287_title, "location": "References, entry 287 (IoT and cloud computing in health-care, wearable device for monitoring of diabetes)", "source_kind": "text", "file_path": "parsed/document.json"},
        {"exact_quote": a_t3_plant1, "location": "Table 1, Plant diseases row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t3_plant2, "location": "Table 1, Plant diseases row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t3_samedomain, "location": "Transfer learning section, list of articles said to have improved the same-domain solutions", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": a_t3_samedomain2, "location": "Transfer learning section, list of articles said to have improved the same-domain solutions", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": ref262_title, "location": "References, entry 262 (early disease classification of mango leaves using feed-forward neural network and hybrid metaheuristic feature selection)", "source_kind": "text", "file_path": "parsed/document.json"},
    ],
    "math_or_logic_trace": "Table 1 medical imaging row expands to 11 references including 286-290, hence including 287. The bibliography title for 287 describes a wearable device and cloud-based algorithm for monitoring diabetes; its abstract confirms continuous glucose monitoring with a cascaded RNN-RBM model predicting glucose levels 30 minutes ahead, with no medical images and no transfer-learning method. The plant diseases row expands to 7 references including 262, and the same-domain sentence lists 261-265, hence also 262. The bibliography title for 262 describes a feed-forward neural network with hybrid metaheuristic feature selection; its abstract confirms that this non-transfer network is the proposed method (89.41 percent) and that AlexNet, VGG16 and ResNet-50 enhanced with transfer learning are comparison baselines (78.64, 79.92 and 84.88 percent). The standalone script expands all Table 1 ranges (70 entries, all unique, no gaps in 279-338) and locates 287 in the 11-entry medical row and 262 in the 7-entry plant row, showing the error is study classification, not range arithmetic.",
    "verification_script": script3,
    "verification_stdout": s3_out,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2, ticket3],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the full Transfer learning section (strategy and approach subsections, the medical-imaging research-problem subsection, Figure 8 and Figure 9 discussion, and surrounding text) and Table 1; triaged forensics.json, which reports 0 deterministic flags, none in scope.",
        "Expanded every Table 1 reference range with a standalone script: 70 entries, all unique, no duplicates across fields and no missing numbers in the 279-338 block, so no table-arithmetic ticket was opened.",
        "Checked the 1000-class versus 2-to-10-class argument against the survey's own feature-extraction and fine-tuning descriptions (fully connected layers discarded or re-initialised) and computed classifier-head parameter counts, confirming the heaviness inference does not follow.",
        "Checked the domain-adaptation notation P(Xs) not equal P(Xt) against the rendered journal page: the inequality is correct in the PDF and the equality in the extracted text is a parsing artefact, so no ticket was opened on it.",
        "Checked the cited sources behind the medical-imaging claim: Raghu et al. (reference 260) report little benefit and comparable lightweight models on the tasks studied, and Kim et al. (reference 257, endoscopic polyp classification) report a statistically significant 18.9 percent improvement from ImageNet fine-tuning over a non-transfer baseline in its abstract, contradicting the survey's absolute wording.",
        "Checked the two Figure 9 rows described in the text (ImageNet-transfer model correct then missed; same-domain model correct twice) and confirmed no aggregate accuracy, dataset size or numeric confidence values are reported for that ongoing-work illustration.",
        "Checked Table 1 entries 287 and 262 against their bibliography titles in the paper and their abstracts: 287 is wearable continuous glucose monitoring with an RNN-RBM time-series model, and 262 proposes a feed-forward network with metaheuristic feature selection with transfer-learning CNNs only as baselines, so both are misclassified in Table 1 (262 also in the same-domain list).",
        "Spot-checked the remaining medical-imaging same-domain citations (references 22, 23, 123, 124, 213 and 261-265 titles) and the other Table 1 field rows for duplicate or out-of-range references; no further title-level misclassification meeting the precision threshold was opened.",
    ],
}

out = root/"analysis/pkt_523d3dca0ec9_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", out)
