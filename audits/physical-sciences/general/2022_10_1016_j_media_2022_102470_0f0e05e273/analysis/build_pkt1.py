import json
s=json.load(open("/tmp/scripts.json"))
def anchor(quote, loc, kind="text"):
    return {"exact_quote": quote, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

ticket1={
 "violation_type":"table_arithmetic_error",
 "severity":"high",
 "title":"Discussion 'most papers' chest/brain and X-ray/MRI claim is below a majority in Figure 3 and Tables 2-4",
 "headline":"Chest and brain papers are the largest groups, but they are not most papers",
 "impact_tier":"major",
 "claim_ids":["C4"],
 "direction":"weakens",
 "summary":"Section 4 says most papers focus on chest or brain and on X-ray or MRI, citing Figure 3. The paper's own counts do not reach a majority: Figure 3 and Tables 2-4 give 50 chest papers and 43 brain papers, together 93 of 223 (41.7%), and 51 X-ray papers and 48 MRI papers, together 99 of 223 (44.4%). Only 64 papers (28.7%) are in both a chest/brain location and an X-ray/MRI modality. Chest, brain, X-ray and MRI are the largest single categories, but the combined groups are minorities, so the wording overstates how concentrated the surveyed work is.",
 "anchors":[
   anchor("most papers focus on chest or brain and on X-ray or MRI (Figure 3). This is comparable to what Litjens et","Section 4, Discussion, Overview paragraph citing Figure 3"),
   anchor("We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical","Section 4, Discussion, opening sentence Є223 stated total".replace("Є","—")),
   anchor("Figure 3: Papers included in this survey, categorized by modality (left) and anatomical location (right). Papers","Figure 3 caption"),
 ],
 "math_or_logic_trace":"Figure 3 bar totals and the Tables 2-4 row recount agree: anatomy Chest 50 + Brain 43 = 93; 93/223 = 41.7%, below the majority threshold of more than 111.5 papers. Modality X-ray 51 + MRI 48 = 99; 99/223 = 44.4%, also below a majority. Counting rows that are both in the chest/brain pair and the X-ray/MRI pair gives 64/223 = 28.7%. In the same Discussion paragraph 'majority' and 'most' are used for the post hoc and local trends, so 'most papers' here naturally reads as a majority claim; on the paper's own numbers that majority claim fails under either the separate-pair or the joint reading, even though each named category is the largest in its panel.",
 "verification_script":s["s1"],
 "verification_stdout":s["o1"],
}
ticket2={
 "violation_type":"other",
 "severity":"high",
 "title":"Table 1 omits Sections 3.1.3, 3.2.4 and 3.3.4 despite the promise to classify each method",
 "headline":"The main classification table leaves out whole method groups the paper discusses",
 "impact_tier":"major",
 "claim_ids":["C1","C3"],
 "direction":"weakens",
 "summary":"Section 3 promises to classify each method with the three framework criteria, and Table 1 is described as an overview of the most frequently used techniques. Yet Table 1 has no row for multiple instance learning (Section 3.1.3, 7 papers in Table 2), for examples from the latent space (Section 3.3.4, 8 papers in Table 4, more than half of the example-based papers), or for other textual explanation (Section 3.2.4, 2 papers in Table 3). That leaves 17 of 223 papers (7.6%) with no built-in/after-training, model-specific/model-agnostic or global/local coding in the paper's own chart, even though Table 1 does include meaningful perturbation (1 paper in Table 2) and influence functions (1 paper in Table 4). The broad post hoc and local trends still hold on recount, so this does not reverse the main trend, but the framework table is incomplete for whole discussed groups.",
 "anchors":[
   anchor("methods into three types: visual, textual, and example-based; and we will classify each method according","Section 3 introduction, classification promise"),
   anchor("versus local explanation (Figure 1). Table 1 provides an overview of the most frequently used techniques,","Section 3 introduction, sentence introducing Table 1"),
   anchor("#### 3.1.3. Multiple instance learning-based approaches","Section 3.1.3 heading"),
   anchor("#### 3.3.4. Examples from the latent space","Section 3.3.4 heading"),
   anchor("#### 3.2.4. Other textual explanation techniques","Section 3.2.4 heading"),
   anchor("| Textual explanation | 3.2. |  |  |  |  |  |  |  |","Table 1, row immediately after the visual-explanation rows (no Section 3.1.3 row in between)","table"),
   anchor("|  | Saab et al. (2019) | CT | Multiple instance learning |","Table 2, Brain rows (multiple instance learning example)","table"),
   anchor("| Brain | Y. Li et al. (2019) | MRI | Examples from the latent space |","Table 4, first row (latent-space example)","table"),
 ],
 "math_or_logic_trace":"Table 2 technique recount: multiple instance learning = 7 papers (Saab 2019, Maicas 2019, Z. Li 2019, Schwab 2020, Araujo 2020, Costa 2019, Shapira 2020). Table 4 recount: examples from the latent space = 7 plain labels + 1 'with visual explanation' = 8 of 15 example-based papers (53.3%). Table 3 recount: other textual explanation = 2 (Shen 2019, K. Yan 2019). Table 1 visual rows stop at perturbation-based Sections 3.1.2.1-3.1.2.4 before Textual explanation 3.2, its textual rows are only 3.2.1-3.2.3, and its example-based rows are only 3.3.1-3.3.3. Omitted-category papers therefore total 7+8+2 = 17, i.e. 17/223 = 7.6%. Frequency does not explain the omissions: Table 1 includes meaningful perturbation (1 Table 2 paper) and influence functions (1 Table 4 paper), both fewer than the omitted groups.",
 "verification_script":s["s2"],
 "verification_stdout":s["o2"],
}
ticket3={
 "violation_type":"table_arithmetic_error",
 "severity":"low",
 "title":"Table 2 lists H. Xu et al. (2019) twice with no distinguishing suffix and one reference entry",
 "headline":"The same author-and-year label appears twice for one brain paper",
 "impact_tier":"minor",
 "claim_ids":["C2"],
 "direction":"weakens",
 "summary":"Table 2 lists 'H. Xu et al. (2019)', brain, MRI twice in consecutive rows, once as trainable attention and once as LRP, with no 2019a/2019b suffix of the kind the paper uses elsewhere for same-author same-year papers. The reference list contains a single Xu, H. et al. (2019) entry. This also sits uneasily with Table 2's caption rule that when multiple visual techniques were applied only the most recent technique was noted, which implies one row per paper. Either the same paper was entered twice, making the unique-paper total 222 rather than the stated 223, or a second distinct paper is missing its suffix and reference; either way the listing is inconsistent, although one row does not change the survey trends.",
 "anchors":[
   anchor("|  | H. Xu et al. (2019) | MRI | Trainable attention |","Table 2, Brain rows (first H. Xu et al. 2019 row)","table"),
   anchor("|  | H. Xu et al. (2019) | MRI | LRP |","Table 2, Brain rows (second H. Xu et al. 2019 row)","table"),
   anchor("multiple visual explanation techniques have been applied, the most recent technique based on Table 1","Table 2 caption, rule for papers using multiple techniques"),
   anchor("Xu, H., Dong, M., Lee, M.-H., O’Hara, N., Asano, E., Jeong, J.-W., 2019. Objective Detection of Eloquent","Reference list, single Xu, H. et al. (2019) entry"),
   anchor("We have discussed 223 papers on eXplainable Artificial Intelligence (XAI) for deep learning in medical","Section 4, Discussion, stated total of discussed papers"),
 ],
 "math_or_logic_trace":"As printed, Tables 2-4 contain 178 + 30 + 15 = 223 entries, matching the stated total only if both Xu rows are counted as separate papers. The two rows share author label, year, anatomical location (Brain) and modality (MRI) and differ only in technique label, there is no 2019a/2019b suffix, and the bibliography has one Xu, H. et al. (2019) entry. Counting that label once gives 222 papers. The three bare 'Wang et al. (2020)' rows were checked separately and are not counted here because the reference list shows three distinct Wang 2020 papers with different modalities.",
 "verification_script":s["s3"],
 "verification_stdout":s["o3"],
}

submission={
 "new_tickets":[ticket1,ticket2,ticket3],
 "checks_performed":[
   "Recounted every entry in Tables 2-4 from the full text: Table 2 visual papers 178, Table 3 textual papers 30 and Table 4 example-based papers 15, totalling 223 entries as printed (technique tallies include CAM 67 and Grad-CAM 54 in Table 2; image captioning 12 and captioning with visual explanation 12 in Table 3; latent-space examples 8 in Table 4).",
   "Recounted Figure 3 against Tables 2-4: anatomy bars Chest 50, Brain 43, Eye 24, Breast 21, Gastrointestinal 20, Multiple 20, Musculoskeletal 11, Skin 10, Cardiovascular 7, Thyroid 5 and Other 12 sum to 223; modality bars X-ray 51, MRI 48, CT 31, Histology 30, Fundus photography 19, Ultrasound 12, Multiple 9, Endoscopy 6, Dermatoscopy 6, OCT 5 and Other 6 sum to 223. The bars themselves match the tables; the combined chest/brain and X-ray/MRI shares (41.7% and 44.4%) are below a majority, giving the first ticket.",
   "Mapped the 223 entries through Table 1's ticks: post hoc papers are about 161 of the classifiable papers versus about 43 model-based, and visual papers (178) plus textual captioning papers are local, so the Discussion's majority-post-hoc and most-local trends (C3) hold in direction even after allowing for the 19 papers in labels with no Table 1 row (multiple instance learning 7, latent-space 8, other textual 2, integrated gradient 1 and generic attention 1); no ticket was opened against the direction of C3.",
   "Checked Figure 2's solid yearly points against the recount (visual 5/17/82, textual 1/6/18 and example-based 0/3/6 for 2017/2018/2019, matching the plotted lines) and read its caption disclosure that the dashed 2020 line is an extrapolation given the situation on October 31, 2020; the extrapolation does not create the visual majority, so no Figure 2 ticket was opened.",
   "Checked Table 1's ticks row by row against the Section 2 definitions and the Section 3 descriptions, including the Deep SHAP asterisk footnote distinguishing Deep SHAP from generic SHAP, the dual global/local ticks for TCAV and triplet networks, the global tick for influence functions alongside the global Wang et al. application described in Section 3.3.2, and the model-based ticks for trainable attention, captioning, triplet networks and prototypes alongside the Discussion's built-in-versus-after-training wording; apart from the wholly missing Section 3.1.3, 3.2.4 and 3.3.4 categories in the second ticket and the single duplicated Xu row in the third ticket, no further framework ticket was opened.",
   "Checked repeated author-year labels across Tables 2-4: the three bare Wang et al. (2020) rows resolve to three distinct bibliography papers, while the identical H. Xu et al. (2019) Brain/MRI rows have one bibliography entry and no a/b suffix (third ticket); also confirmed the stated 223 total appears in Section 4 and the Conclusion and the Appendix search description (SCOPUS query, active-learning screening, colleague discussion and snowballing, with papers included up to October 2020) was read for C2.",
   "Reviewed the deterministic forensics summary (9 checks run, 0 flags across statcheck, GRIM, table arithmetic, sample drift, p-density, retractions, prompt injection, seeded RNG and matrix SEM); those statistical checks have limited applicability to this non-statistical survey, and no replication files were present to audit."
 ]
}
# fix anchor location string that used replace trick - ensure clean
ticket1["anchors"][1]["location"]="Section 4, Discussion, opening sentence — 223 stated total"
out="/tmp/apr-swarm-work/paper_19e58e4ced35/data/papers/10_1016_j_media_2022_102470_0f0e05e273/analysis/pkt_1bc563a2e177_submission.json"
with open(out,"w") as f: json.dump(submission,f,indent=2,ensure_ascii=False)
print("wrote",out)
