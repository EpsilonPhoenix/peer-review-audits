import json, pathlib, subprocess, sys
ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_c0caa3b4ca14/data/papers/10_48550_arxiv_1310_1531_48941dccd7")
lines = (ROOT/"parsed/paper.md").read_text(encoding="utf-8").splitlines()
def q(n):
    s=lines[n-1]; assert s==s.strip(), (n,repr(s)); return s
def A(n,loc,kind): return {"exact_quote":q(n),"location":loc,"source_kind":kind,"file_path":"parsed/paper.md"}
def run(script):
    r=subprocess.run([sys.executable,"-c",script],capture_output=True,text=True)
    print(r.stdout); assert r.returncode==0, r.stderr
    return r.stdout.strip()

script1 = r'''# Standalone check of Table 1 (Section 4.2): adding labelled target data (ST) minus source-only (S).
# Values hardcoded from Table 1 in the paper. S = trained only on source, ST = trained on source plus target.
data = {
    # classifier, feature, shift: (S-only accuracy, ST accuracy)
    ("Logistic Regression", "DeCAF6", "Amazon->Webcam"): (48.58, 75.30),
    ("Logistic Regression", "DeCAF7", "Amazon->Webcam"): (53.56, 76.32),
    ("SVM", "DeCAF6", "Amazon->Webcam"): (52.22, 80.66),
    ("SVM", "DeCAF7", "Amazon->Webcam"): (53.90, 79.12),
    ("Logistic Regression", "DeCAF6", "Dslr->Webcam"): (88.77, 92.88),
    ("Logistic Regression", "DeCAF7", "Dslr->Webcam"): (87.38, 91.91),
    ("SVM", "DeCAF6", "Dslr->Webcam"): (91.48, 94.79),
    ("SVM", "DeCAF7", "Dslr->Webcam"): (89.15, 92.96),
}
for (clf, feat, shift), (s_only, st) in data.items():
    print(f"{clf} {feat} {shift}: ST minus S = {st - s_only:.2f} percentage points")
print("Dslr->Webcam DeCAF gains range from the four lines above.")
print("Amazon->Webcam DeCAF gains range from the first four lines above.")
'''

script2 = r'''# Standalone check of the Chopra et al. (2013) comparison in Table 1 (Section 4.2).
# Chopra values are printed once, with no spread, in the DeCAF6 column: 58.85 (Amazon->Webcam), 78.21 (Dslr->Webcam).
chopra = {"Amazon->Webcam": 58.85, "Dslr->Webcam": 78.21}
decaf6 = {
    "Amazon->Webcam": {"Logistic Reg. (S)": 48.58, "SVM (S)": 52.22, "Logistic Reg. (T)": 72.56,
                       "SVM (T)": 78.26, "Logistic Reg. (ST)": 75.30, "SVM (ST)": 80.66,
                       "Daume III (2007)": 82.14, "Hoffman et al. (2013)": 80.06, "Gong et al. (2012)": 75.21},
    "Dslr->Webcam": {"Logistic Reg. (S)": 88.77, "SVM (S)": 91.48, "Logistic Reg. (T)": 72.56,
                     "SVM (T)": 78.26, "Logistic Reg. (ST)": 92.88, "SVM (ST)": 94.79,
                     "Daume III (2007)": 91.25, "Hoffman et al. (2013)": 93.25, "Gong et al. (2012)": 88.40},
}
for shift in ["Amazon->Webcam", "Dslr->Webcam"]:
    print(f"{shift}: Chopra et al. (2013) = {chopra[shift]:.2f}")
    for row, val in decaf6[shift].items():
        print(f"  DeCAF6 {row} minus Chopra = {val - chopra[shift]:+.2f} percentage points")
'''

script3 = r'''# Standalone margin check for Table 1 (Section 4.2). The paper never defines what the printed +/- spreads mean.
import math
pairs = [
    ("Amazon->Webcam Daume DeCAF6 minus plain SVM(ST) DeCAF6", 82.14, 1.9, 80.66, 2.3),
    ("Amazon->Webcam Hoffman DeCAF6 minus plain SVM(ST) DeCAF6", 80.06, 2.7, 80.66, 2.3),
    ("Dslr->Webcam SVM(T) DeCAF6 minus Chopra (no spread printed)", 78.26, 2.6, 78.21, None),
    ("Dslr->Webcam SVM(ST) DeCAF6 minus SVM(S) DeCAF6", 94.79, 1.2, 91.48, 1.5),
]
for label, m1, s1, m2, s2 in pairs:
    print(f"{label}: {m1 - m2:+.2f} percentage points")
    if s2 is not None:
        se_if_sd = math.sqrt(s1**2/5 + s2**2/5)
        se_if_se = math.sqrt(s1**2 + s2**2)
        print(f"  unpaired SE if +/- is a standard deviation over 5 splits = {se_if_sd:.2f}; margin/SE = {(m1-m2)/se_if_sd:.2f}")
        print(f"  unpaired SE if +/- is already a standard error = {se_if_se:.2f}; margin/SE = {(m1-m2)/se_if_se:.2f}")
    else:
        print("  second value has no printed spread, so no uncertainty for the difference can be formed")
print("The paper prints averages over 5 splits, not split-by-split results, so a paired comparison cannot be reconstructed.")
'''

out1, out2, out3 = run(script1), run(script2), run(script3)
loc = "Section 4.2 Domain adaptation; Table 1"
text_loc = "Section 4.2 Domain adaptation"

t1 = {
 "violation_type":"non_significant_spin","severity":"medium",
 "title":"The Dslr-to-Webcam shift is called largely non-existent, but labelled target data still helps in Table 1",
 "headline":"The 'no shift' claim for Dslr to Webcam goes further than Table 1 shows.",
 "impact_tier":"major","claim_ids":["C2"],"direction":"weakens",
 "summary":("The Table 1 caption says that for Dslr→Webcam the change between domains is largely non-existent with the new features. "
   "Table 1 does show a much smaller remaining gap than for Amazon→Webcam, but it is not zero: adding labelled Webcam examples to the Dslr-trained classifier improves all four combinations of classifier and feature by 3.31 to 4.53 percentage points. "
   "Section 4.2 also never states how many labelled examples from each domain were used for source-only, target-only and combined training, so that gain mixes two things — correcting any remaining domain difference, and simply having extra labelled examples to learn from. "
   "On the printed evidence alone, the safer reading is that the Dslr–Webcam difference is greatly reduced, not shown to be largely gone. The large lead over the older SURF features is not affected."),
 "anchors":[A(n,loc,"table") for n in (551,552,553,554)]+[A(n,text_loc,"text") for n in (450,451,452,453,454,455,456)]+[A(n,loc,"table") for n in (490,495,496,497,502,503,518,523,524,525,528,529)],
 "math_or_logic_trace":("ST minus S from Table 1, Dslr→Webcam: Logistic Regression DeCAF6 92.88-88.77=4.11; Logistic Regression DeCAF7 91.91-87.38=4.53; SVM DeCAF6 94.79-91.48=3.31; SVM DeCAF7 92.96-89.15=3.81. "
   "Amazon→Webcam equivalents are 26.72, 22.76, 28.44 and 25.22 points, so the Dslr shift is much smaller but the four Dslr gains are all positive and larger than the printed spreads of 0.6-2.2 points. "
   "Table 1 reports S=source only, T=target only, ST=source+target (Section 4.2, lines on training in 3 ways), and Section 4.2 gives no labelled-example counts per domain, so ST-S cannot be attributed purely to a domain shift rather than to additional training examples. Hence 'largely non-existent' is not established by the table, though the reduction relative to Amazon→Webcam and to SURF is real (major wording/interpretation issue, main SURF conclusion intact)."),
 "verification_script":script1,"verification_stdout":out1,"related_flag_ids":[]}

t2 = {
 "violation_type":"citation_misrepresentation","severity":"medium",
 "title":"Chopra comparison is presented as a DeCAF6 result without its setup, and the unqualified win fails for source-only training",
 "headline":"The Chopra comparison mixes different setups and overstates the win.",
 "impact_tier":"major","claim_ids":["C2"],"direction":"weakens",
 "summary":("Section 4.2 and the Table 1 caption say the new features dramatically outperform the Chopra et al. (2013) deep method. In Table 1 the single Chopra numbers, 58.85 for Amazon→Webcam and 78.21 for Dslr→Webcam, appear only under the DeCAF6 column with the other columns blank and no margin of error, unlike every other row. "
   "The text introduces this value only as a reported competing result for completeness, while the caption describes the table as changing only the input feature; a reader cannot tell from Section 4.2 what training data, splits or classifier produced the Chopra numbers, or whether they used the same small amount of labelled target data as the combined-training rows. "
   "The unqualified claim is also setup-dependent: with source-only training on Amazon→Webcam, DeCAF6 scores 48.58 and 52.22, below Chopra's 58.85, and on Dslr→Webcam the target-only SVM essentially ties Chopra (78.26 versus 78.21). The large lead holds only for rows that also use labelled target data or the adaptive methods."),
 "anchors":[A(n,text_loc,"text") for n in (457,458,459,460,461,462)]+[A(n,loc,"table") for n in (484,485,486,548,549,550,551,552,553)]+[A(n,loc,"table") for n in (490,492,497,499,511,513)],
 "math_or_logic_trace":("Chopra minus DeCAF6 source-only, Amazon→Webcam: Logistic Regression (S) 58.85-48.58=10.27 points above DeCAF6; SVM (S) 58.85-52.22=6.63 above — i.e. DeCAF6 minus Chopra is -10.27 and -6.63. "
   "Dslr→Webcam target-only SVM DeCAF6 minus Chopra = 78.26-78.21=+0.05. By contrast combined-training DeCAF6 rows exceed Chopra by 16.45 to 23.29 points on Amazon→Webcam and 10.19 to 16.58 on Dslr→Webcam (script output). "
   "The Chopra row has entries only in the two DeCAF6 columns (58.85, 78.21) with blanks elsewhere and no spread, in a table whose text says the adaptive methods were run with each DeCAF feature considered and Chopra is reported for completeness. Section 4.2 states no protocol for the copied Chopra numbers. The comparison therefore cannot support an unqualified dramatic-win claim as presented."),
 "verification_script":script2,"verification_stdout":out2,"related_flag_ids":[]}

t3 = {
 "violation_type":"other","severity":"low",
 "title":"Table 1 spreads are never defined, so close results cannot be judged",
 "headline":"Readers cannot tell what the plus-or-minus numbers mean, so close calls cannot be judged.",
 "impact_tier":"minor","claim_ids":["C2"],"direction":"weakens",
 "summary":("Table 1 reports averages over five train/test splits with a plus-or-minus number, but Section 4.2 and the caption never say whether that number is a standard deviation, a standard error, or something else, and the Chopra row has no plus-or-minus number at all. "
   "Several comparisons that colour the conclusions are close: on Amazon→Webcam a plain combined-training classifier on DeCAF6 reaches 80.66, between the adaptive Daume result of 82.14 and the Hoffman result of 80.06; on Dslr→Webcam a target-only DeCAF6 result of 78.26 essentially ties Chopra's 78.21. "
   "Without a definition of the spreads and without the five split-by-split results, readers cannot tell whether these small gaps are larger than ordinary split-to-split variation. The very large gaps over SURF, at least 27.21 points in every row, do not depend on this."),
 "anchors":[A(n,text_loc,"text") for n in (450,451)]+[A(n,loc,"table") for n in (530,531,535,536,525,527,511,513,548,549,550,551,552,553,554)],
 "math_or_logic_trace":("Close margins: Daume DeCAF6 minus plain SVM(ST) DeCAF6 on Amazon→Webcam = 82.14-80.66=+1.48; Hoffman DeCAF6 minus SVM(ST) = 80.06-80.66=-0.60; Dslr→Webcam SVM(T) DeCAF6 minus Chopra = 78.26-78.21=+0.05, and Chopra has no spread. "
   "If the printed spreads were standard deviations over 5 splits, an unpaired standard error for the Daume difference would be sqrt(1.9^2/5+2.3^2/5)=1.34 (margin/SE=1.11); if they were already standard errors it would be sqrt(1.9^2+2.3^2)=2.98 (margin/SE=0.50). Either way the printed material does not define the spread and gives no split-by-split paired differences, so no defensible significance judgement for these small gaps can be reconstructed. Large SURF gaps (minimum DeCAF minus SURF = 27.21 points, SVM(T) Amazon→Webcam) are unaffected, hence minor."),
 "verification_script":script3,"verification_stdout":out3,"related_flag_ids":[]}

sub = {"new_tickets":[t1,t2,t3],
 "checks_performed":[
  "Recomputed ST minus S and T minus S gaps for every classifier/feature/shift in Table 1 from the printed values; Dslr→Webcam DeCAF gains from adding labelled target data are 3.31–4.53 points versus 22.76–28.44 on Amazon→Webcam.",
  "Checked the headline SURF comparison row by row: the smallest DeCAF-minus-SURF gap in any row/shift is 27.21 percentage points (SVM(T), Amazon→Webcam), so the dramatic improvement over SURF is arithmetically supported.",
  "Checked every DeCAF6 row against the Chopra et al. (2013) values 58.85 (Amazon→Webcam) and 78.21 (Dslr→Webcam); source-only DeCAF6 rows fall below Chopra on Amazon→Webcam and the Dslr→Webcam target-only SVM ties it (+0.05).",
  "Checked the target-only rows: Logistic Reg. (T) and SVM (T) are identical for Amazon→Webcam and Dslr→Webcam, which is expected because both shifts share the same Webcam target and target-only training ignores the source, so this was not opened as a flaw.",
  "Compared the adaptive methods (Daume III, Hoffman et al., Gong et al.) on DeCAF against plain SVM(ST) on the same feature: on Dslr→Webcam all six adaptive DeCAF values are below plain SVM(ST) (by 1.51–6.39 points); no ticket was opened on this alone because the paper does not explicitly claim adaptation beats plain training on DeCAF, but it reinforces that combined-training rows drive the Chopra comparison.",
  "Searched Section 4.2 and the Table 1 caption for a definition of the printed plus-or-minus spreads, for per-domain labelled-example counts (S/T/ST training sizes), and for the splits/protocol behind the copied Chopra numbers; none are stated.",
  "Triaged forensics.json (statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem; 0 flags) — no deterministic flag covers these interpretation/comparability issues, and no GRIM-style ticket was opened because the per-split test size is not stated in Section 4.2.",
  "Confirmed no replication files are present in the workspace, so the classifiers could not be re-run; all checks above are recomputations from the printed Table 1 values, embedded as standalone scripts in the tickets."
 ]}
out = ROOT/"analysis/pkt_8754de942623_submission.json"
out.write_text(json.dumps(sub,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print("WROTE",out)
