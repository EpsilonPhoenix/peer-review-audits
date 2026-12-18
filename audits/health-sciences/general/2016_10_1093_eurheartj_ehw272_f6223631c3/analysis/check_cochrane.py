# Numbers quoted in Section 6.1.2 of the guideline for the 2013 Cochrane
# primary-prevention review (Taylor et al., ref 200 in the guideline):
#   all-cause mortality 14%, CVD events 27%, fatal/non-fatal coronary
#   events 27%, stroke 22%, "19 studies".
# Source abstract values (Taylor et al. 2013, PMID 23440795):
#   18 randomised trials (19 trial arms; 56,934 participants)
#   combined fatal+non-fatal CVD: RR 0.75
#   combined fatal+non-fatal CHD: RR 0.73
#   combined fatal+non-fatal stroke: RR 0.78
paper_cvd_reduction_pct = 27.0
paper_chd_reduction_pct = 27.0
paper_stroke_reduction_pct = 22.0
paper_studies = 19

source_cvd_rr = 0.75
source_chd_rr = 0.73
source_stroke_rr = 0.78
source_trials = 18
source_arms = 19

source_cvd_reduction_pct = (1 - source_cvd_rr) * 100
source_chd_reduction_pct = (1 - source_chd_rr) * 100
source_stroke_reduction_pct = (1 - source_stroke_rr) * 100

print(f"Paper CVD reduction: {paper_cvd_reduction_pct:.1f}%")
print(f"Source CVD reduction (RR {source_cvd_rr}): {source_cvd_reduction_pct:.1f}%")
print(f"CVD overstatement: {paper_cvd_reduction_pct - source_cvd_reduction_pct:.1f} percentage points")
print(f"Paper CHD reduction: {paper_chd_reduction_pct:.1f}%")
print(f"Source CHD reduction (RR {source_chd_rr}): {source_chd_reduction_pct:.1f}%")
print(f"Paper stroke reduction: {paper_stroke_reduction_pct:.1f}%")
print(f"Source stroke reduction (RR {source_stroke_rr}): {source_stroke_reduction_pct:.1f}%")
print(f"Paper studies: {paper_studies}; source trials: {source_trials} ({source_arms} arms)")
print(f"CVD matches CHD in paper but not in source: {paper_cvd_reduction_pct == paper_chd_reduction_pct and source_cvd_reduction_pct != source_chd_reduction_pct}")
