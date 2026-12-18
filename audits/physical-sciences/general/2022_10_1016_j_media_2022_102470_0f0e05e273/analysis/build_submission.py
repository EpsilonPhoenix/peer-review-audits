import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_19e58e4ced35/data/papers/10_1016_j_media_2022_102470_0f0e05e273")
lines = (root/"parsed/paper.md").read_text(encoding="utf-8").splitlines()
def L(n): return lines[n-1]  # 1-based whole line, exact

script1 = """# Counts hardcoded from Table 2 of the paper (178 visual-explanation papers in total).
mil_papers = [
    "Saab et al. (2019)",
    "Maicas et al. (2019)",
    "Z. Li et al. (2019)",
    "Schwab et al. (2020)",
    "Araujo et al. (2020)",
    "Costa et al. (2019)",
    "Shapira et al. (2020)",
]
integrated_gradient_papers = ["Papanastasopoulos et al. (2020)"]
visual_total = 178
uncharted = len(mil_papers) + len(integrated_gradient_papers)
print(f"MIL papers in Table 2: {len(mil_papers)}")
print(f"Integrated gradient papers in Table 2: {len(integrated_gradient_papers)}")
print(f"Papers whose Table 2 label has no row in Table 1: {uncharted}")
print(f"MIL share of visual papers: {len(mil_papers)}/{visual_total} = {100*len(mil_papers)/visual_total:.2f}%")
print(f"Combined uncharted share: {uncharted}/{visual_total} = {100*uncharted/visual_total:.2f}%")
"""

script2 = """# Counts hardcoded from Section 3.1.2.3 and Table 2 of the paper.
discussed_medical_meaningful_perturbation = [
    "Akselrod-Ballin et al. (2019)",
    "Uzunova et al. (2019)",
    "Lenis et al. (2020)",
]
listed_in_table2 = ["Akselrod-Ballin et al. (2019)"]
missing = [name for name in discussed_medical_meaningful_perturbation if name not in listed_in_table2]
perturbation_listed_in_table2 = 4 + 3 + 2 + 1  # occlusion 4 + prediction difference 3 + LIME 2 + meaningful 1
print(f"Medical meaningful-perturbation papers discussed in the text: {len(discussed_medical_meaningful_perturbation)}")
print(f"Of those, listed in Table 2: {len(listed_in_table2)}")
print(f"Missing from Table 2: {len(missing)} {missing}")
print(f"Missing share of discussed subcategory: {100*len(missing)/len(discussed_medical_meaningful_perturbation):.2f}%")
print(f"Perturbation-based papers listed in Table 2: {perturbation_listed_in_table2}")
print(f"Perturbation-based papers after adding the missing two: {perturbation_listed_in_table2 + len(missing)}")
"""

script3 = """# Counts hardcoded from Table 2, Table 3 and Table 4 of the paper.
visual_entries = 178
textual_entries = 30
example_entries = 15
xu_rows_in_table2 = [
    ("H. Xu et al. (2019)", "Brain", "MRI", "Trainable attention"),
    ("H. Xu et al. (2019)", "Brain", "MRI", "LRP"),
]
identical_label_rows = 2
total_entries_as_printed = visual_entries + textual_entries + example_entries
total_if_xu_counted_once = total_entries_as_printed - (identical_label_rows - 1)
print(f"Table 2 entries as printed: {visual_entries}")
print(f"Identical H. Xu et al. (2019) Brain/MRI rows in Table 2: {len(xu_rows_in_table2)}")
print(f"Total entries across Tables 2-4 as printed: {total_entries_as_printed}")
print(f"Total if the repeated H. Xu row is counted only once: {total_if_xu_counted_once}")
print(f"Paper's stated total of discussed papers: 223")
"""

def anchor(q, loc, kind="text"):
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

ticket1 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Main classification chart omits multiple instance learning and integrated gradient",
    "headline": "One listed explanation method is missing from the main classification chart",
    "impact_tier": "minor",
    "claim_ids": ["C3", "C5"],
    "direction": "weakens",
    "summary": "Section 3 promises to classify each method with the framework in Table 1, and Table 1 is described as an overview of the most frequently used techniques. Yet Table 1 has no row for multiple instance learning (Section 3.1.3), even though Table 2 lists seven papers using it, and no row for the integrated gradient label used for one Table 2 paper. Table 1 does include rarer categories with only one or two Table 2 papers, such as meaningful perturbation (one paper). A reader therefore cannot look up whether those eight papers are post hoc or model-based, or local or global, from the paper's own chart. The paper's broad trends still hold after recounting, so this is a localized completeness error rather than a reversal of the main conclusion.",
    "anchors": [
        anchor(L(181), "Section 3 introduction, sentence introducing Table 1"),
        anchor(L(479), "Section 3.1.3 heading"),
        anchor(L(2565), "Table 2, Brain rows (Saab et al. 2019, multiple instance learning)", "table"),
        anchor(L(2588), "Table 2, Breast rows (Papanastasopoulos et al. 2020, integrated gradient)", "table"),
        anchor(L(2515), "Table 1, first row after the visual-explanation rows (Textual explanation, Section 3.2)", "table"),
    ],
    "math_or_logic_trace": "Table 2 technique counts (178 visual papers): multiple instance learning = Saab 2019, Maicas 2019, Z. Li 2019, Schwab 2020, Araujo 2020, Costa 2019, Shapira 2020 = 7 papers. Integrated gradient = Papanastasopoulos 2020 = 1 paper. Table 1 visual rows cover Sections 3.1.1.1-3.1.1.6 and 3.1.2.1-3.1.2.4, with no 3.1.3 row and no integrated-gradient row. Uncharted papers = 7+1 = 8 of 178 = 4.49%. By comparison Table 2 has only 1 meaningful-perturbation paper and 2 deconvolution papers, both of which do have Table 1 rows, so the omission is not explained by frequency.",
    "verification_script": script1,
}

ticket2 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Two medical meaningful-perturbation papers discussed in Section 3.1.2.3 are absent from Table 2",
    "headline": "Two picture-highlight papers described in the text are missing from the visual-methods list",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "Section 3.1.2.3 discusses two medical imaging papers that replace unhealthy regions with healthy-looking tissue to pinpoint pathology: Uzunova et al. (2019), tested on eye OCT and brain MRI, and Lenis et al. (2020), tested on breast mammography and chest X-rays using heatmaps derived from saliency maps. Neither paper appears in Table 2, which the text introduces as the overview of papers using saliency maps. Table 2's meaningful-perturbation row therefore lists only Akselrod-Ballin et al. (2019), understating that subcategory by two of the three medical papers the section itself describes. Adding the two papers raises the perturbation-based count from 10 to 12 and does not overturn the finding that backpropagation-based labels dominate, so the effect is localized.",
    "anchors": [
        anchor(L(448), "Section 3.1.2.3, Uzunova et al. discussion opening"),
        anchor(L(452), "Section 3.1.2.3, Uzunova et al. medical imaging examples (eye OCT)"),
        anchor(L(457), "Section 3.1.2.3, Lenis et al. discussion opening"),
        anchor(L(461), "Section 3.1.2.3, Lenis et al. saliency-map heatmaps"),
        anchor(L(335), "Section 3.1 introduction, sentence pointing to Table 2"),
        anchor(L(2579), "Table 2, Breast rows (only meaningful-perturbation entry)", "table"),
    ],
    "math_or_logic_trace": "Medical meaningful-perturbation papers described in Section 3.1.2.3 and listed in Table 2: Akselrod-Ballin et al. (2019) is listed; Uzunova et al. (2019) and Lenis et al. (2020) are described as medical applications in the text but have no Table 2 row. Discussed = 3, listed = 1, missing = 2, i.e. 66.67% of the discussed subcategory. Table 2 perturbation-based total as printed = occlusion 4 + prediction difference 3 + LIME 2 + meaningful perturbation 1 = 10; corrected = 12. The backpropagation-based majority is unaffected in direction.",
    "verification_script": script2,
}

ticket3 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Same brain MRI paper label appears twice in Table 2 with two different techniques",
    "headline": "The same paper appears twice in the visual-methods list under two different labels",
    "impact_tier": "minor",
    "claim_ids": ["C5", "C2"],
    "direction": "weakens",
    "summary": "Table 2 lists 'H. Xu et al. (2019)', brain, MRI twice in consecutive rows, once as trainable attention and once as LRP, with no distinguishing suffix such as 2019a or 2019b (suffixes the paper uses elsewhere for same-author same-year papers). The reference list contains a single Xu, H. et al. (2019) entry. This also conflicts with Table 2's own caption rule that, when several visual techniques were applied, only the most recent technique based on Table 1 was noted, which implies one row per paper. As printed, the three tables contain 178 + 30 + 15 = 223 entries, matching the stated total only if the repeated row is counted as a separate paper; counting the Xu paper once gives 222. Removing one row does not change the visual-majority finding.",
    "anchors": [
        anchor(L(2575), "Table 2, Brain rows (first H. Xu et al. 2019 row)", "table"),
        anchor(L(2576), "Table 2, Brain rows (second H. Xu et al. 2019 row)", "table"),
        anchor(L(496), "Table 2 caption, rule for papers using multiple techniques"),
        anchor(L(2371), "Reference list entry for Xu, H. et al. (2019)"),
        anchor(L(1438), "Section 4 opening, stated total of discussed papers"),
    ],
    "math_or_logic_trace": "Table 2 has 178 entries, Table 3 has 30 and Table 4 has 15: 178+30+15 = 223, the stated total. The two Xu rows share author label, year, anatomical location (Brain) and modality (MRI) and differ only in technique label, with no 2019a/2019b suffix and one bibliography entry. Counting that paper once reduces the entry total by 1 to 222. The three bare 'Wang et al. (2020)' rows were checked separately and are not counted here, because the reference list shows three distinct Wang 2020 papers (J. Wang, L. Wang and R. Wang).",
    "verification_script": script3,
}

# generate exact stdout by running scripts in-memory via exec with captured namespace is not stdout;
# instead run them as subprocesses in analysis dir
import subprocess, sys
for t in (ticket1, ticket2, ticket3):
    out = subprocess.run([sys.executable, "-c", t["verification_script"]], capture_output=True, text=True, check=True)
    t["verification_stdout"] = out.stdout

submission = {
    "new_tickets": [ticket1, ticket2, ticket3],
    "checks_performed": [
        "Recounted every Table 2 entry in the full text of the paper (178 visual-explanation papers: CAM 67, Grad-CAM 54, trainable attention 13, backpropagation 7, multiple instance learning 7, LRP 6, guided backpropagation 5, occlusion sensitivity 4, prediction difference analysis 3, SHAP 3, deconvolution 2, guided Grad-CAM 2, LIME 2, meaningful perturbation 1, integrated gradient 1, generic attention 1) and compared it with Table 3 (30 papers) and Table 4 (15 papers), confirming visual explanation is the largest group (178 of 223 entries) and that backpropagation-family labels remain a majority even after excluding the 13 trainable-attention papers and the 3 SHAP-labelled papers.",
        "Mapped every Table 1 visual row (Sections 3.1.1.1-3.1.1.6 and 3.1.2.1-3.1.2.4) against the Section 3.1 headings and the Table 2 technique labels, finding no Table 1 row for Section 3.1.3 multiple instance learning (7 papers) or for the integrated gradient label (1 paper); also checked the Deep SHAP footnote and the trainable-attention model-based tick in Table 1 and, after those complications, verified that the post hoc and local majorities described in the Discussion still hold under the recount.",
        "Cross-checked every medical-imaging example named in Sections 3.1.1-3.1.3 against its Table 2 row for technique, anatomy and modality (de Vos, Jiang, Lee et al. 2019b, Liao, Shinde, Garcia-Peraza-Herrera, Ji, Kowsari, Windisch, Bohle, van der Velden, Schlemper, Malhi, Seo, Zintgraf, Schwab and Araujo all found and matching); Uzunova et al. (2019) and Lenis et al. (2020) are the two discussed medical meaningful-perturbation papers with no Table 2 row, while the other unmatched names in the section are the original non-medical method papers, correctly absent from a medical-imaging table.",
        "Checked all repeated author-year labels in Table 2: the three bare Wang et al. (2020) rows resolve to three distinct bibliography papers (Wang, J., Wang, L. and Wang, R., all 2020, with different modalities), so no duplicate was opened for them; the identical H. Xu et al. (2019) Brain/MRI rows have a single bibliography entry and no a/b suffix, which is the duplicate reported.",
        "Checked Figure 2's caption and the year counts implied by Tables 2-4 (visual papers dominate in 2019 with 82 papers and in 2020 up to October with 74 papers, versus at most 18 textual and 6 example-based papers in any year), so the dashed 2020 extrapolation does not create the visual majority and no figure ticket was opened.",
        "Reviewed the deterministic forensics file (no flags from statcheck, GRIM, table arithmetic on statistics, sample drift, p-density, retractions, prompt injection, seeded RNG or matrix SEM checks); those statistical checks have limited applicability to this non-statistical survey, and no replication files were present to audit.",
    ],
}

out_path = root/"analysis/pkt_fba5b1661f73_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print(out_path)
for t in submission["new_tickets"]:
    print("---", t["title"])
    print(t["verification_stdout"])
