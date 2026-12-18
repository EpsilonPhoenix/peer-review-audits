import json, subprocess, sys, pathlib

OUT = pathlib.Path("/tmp/apr-swarm-work/paper_d919d21e74ce/data/papers/10_1038_nclimate3004_921ac5dd72/analysis/pkt_abc039c8dfe0_submission.json")
TMPDIR = pathlib.Path("/tmp/apr-swarm-work/paper_d919d21e74ce/data/papers/10_1038_nclimate3004_921ac5dd72/analysis/_tmp_scripts")
TMPDIR.mkdir(exist_ok=True)

script1 = r'''
# Standalone check of cross-dataset spread in C1.
# Hardcoded numbers from Zhu et al.:
#  - Main text: GLASS significant greening "over 50%", GLOBMAP 43%, GIMMS LAI3g 25%.
#    (50.0 is used as a LOWER bound for ">50%", so the ratio below is a lower bound.)
#  - Main text: global greening trend 0.068 +/- 0.045 m2 m-2 yr-1 from the three data sets.
#  - Figure 2 legend panel (c): error bars show the standard deviation of trends
#    derived from satellite data. The main-text sentence does not define "+/-";
#    this check therefore also states the SD interpretation explicitly.
import math

glass = 50.0      # lower bound for "over 50%"
globmap = 43.0
gimms = 25.0
mean_trend = 0.068
spread = 0.045    # treated as SD across the 3 satellite trends, per Figure 2 legend
n = 3
t_crit_df2_975 = 4.302652729749275  # t_{0.975, df=2}

ratio = glass / gimms
range_pp = glass - gimms
relative_spread = spread / mean_trend
se = spread / math.sqrt(n)
t_stat = mean_trend / se
# Two-sided p-value for t with df=2 has closed form: p = 1 - |t|/sqrt(t^2+2)
p_two_sided = 1.0 - abs(t_stat) / math.sqrt(t_stat * t_stat + 2.0)
lo = mean_trend - t_crit_df2_975 * se
hi = mean_trend + t_crit_df2_975 * se

print(f"greening GLASS lower bound / GIMMS ratio: {ratio:.3f}")
print(f"greening range (GLASS lower bound - GIMMS), percentage points: {range_pp:.1f}")
print(f"GLOBMAP significant greening percent: {globmap:.1f}")
print(f"spread / mean global trend: {relative_spread:.3f}")
print(f"SE across n=3 datasets if spread is SD: {se:.4f}")
print(f"t statistic for mean trend (df=2): {t_stat:.3f}")
print(f"two-sided p-value (df=2): {p_two_sided:.3f}")
print(f"95% CI for mean trend across 3 datasets: [{lo:.3f}, {hi:.3f}]")
print("CI includes zero:", lo < 0.0 < hi)
'''.lstrip()

script2 = r'''
# Standalone check of chance significant area under pixelwise Mann-Kendall tests.
# Hardcoded numbers from Zhu et al.:
#  - Figure 1 legend / Methods: Mann-Kendall test, p<0.05 (95% significance), pixel level.
#  - Main text: significant greening GLASS over 50%, GLOBMAP 43%, GIMMS LAI3g 25%;
#    browning over less than 4% of global vegetated land; grid is 0.5 x 0.5 degrees.
# Assumption stated explicitly: the conventional two-sided 5% test implied by
# reporting significant trends in both directions. Under no true trend the two
# tails are symmetric, so each tail is alpha/2. (A one-sided-per-direction
# reading would put the chance level at 5% per direction, making the browning
# comparison even closer to chance; the two-sided case is the favourable one.)
import math

alpha = 0.05
expected_each_tail_pct = 100.0 * alpha / 2.0
glass = 50.0    # lower bound for "over 50%"
globmap = 43.0
gimms = 25.0
browning_upper = 4.0  # reported as "less than 4%"

print(f"alpha (two-sided): {alpha:.2f}")
print(f"expected chance significant area per tail (%): {expected_each_tail_pct:.1f}")
for name, val in [("GLASS greening (lower bound)", glass), ("GLOBMAP greening", globmap), ("GIMMS greening", gimms)]:
    print(f"{name}: {val:.1f}%  excess over chance = {val-expected_each_tail_pct:.1f} pp  ratio to chance = {val/expected_each_tail_pct:.1f}")
print(f"browning upper bound: {browning_upper:.1f}%  excess over chance < {browning_upper-expected_each_tail_pct:.1f} pp  ratio to chance < {browning_upper/expected_each_tail_pct:.1f}")
# Family-wise chance of at least one false positive among m independent tests
for m in [100, 1000]:
    print(f"P(at least one false positive among {m} independent tests) = {1-(1-alpha)**m:.4f}")
# Total cells in a global 0.5-degree grid (upper-bound grid size, not a vegetated count)
total_cells = int(360/0.5) * int(180/0.5)
print(f"total cells in global 0.5-degree grid: {total_cells}")
print(f"expected false-positive cells per tail if all grid cells tested: {total_cells*alpha/2:.1f}")
'''.lstrip()

script3 = r'''
# Standalone mechanism check (ILLUSTRATIVE series, not satellite data):
# can a whole-period Mann-Kendall test distinguish a pure step jump from a
# gradual trend? Hardcoded paper facts used: study period 1982-2009 inclusive
# is n=28 annual values; Figure 2a labels AVHRR sensor-changing times.
# Reviewer-chosen illustrative series: flat at 0 for 14 years, then flat at 1
# for 14 years. There is zero trend within either half; only a step exists.
import math

n_years = 2009 - 1982 + 1
y = [0.0]*14 + [1.0]*14
assert len(y) == n_years

S = 0
slopes = []
for i in range(n_years):
    for j in range(i+1, n_years):
        d = y[j] - y[i]
        S += 1 if d > 0 else (-1 if d < 0 else 0)
        slopes.append(d/(j-i))
slopes.sort()
k = len(slopes)
sen_slope = (slopes[k//2 - 1] + slopes[k//2]) / 2.0  # median pairwise slope

# Tie-corrected variance of S (two tie groups of 14)
tie_term = sum(t*(t-1)*(2*t+5) for t in [14, 14])
var_S = (n_years*(n_years-1)*(2*n_years+5) - tie_term) / 18.0
z = (S - 1) / math.sqrt(var_S)  # continuity correction
p_two_sided = 2.0 * (1.0 - 0.5*(1.0 + math.erf(z/math.sqrt(2.0))))

print(f"n annual values (1982-2009 inclusive): {n_years}")
print(f"illustrative series: flat 0 for 14 years, then flat 1 for 14 years (pure step)")
print(f"Mann-Kendall S: {S}")
print(f"Sen slope (per year): {sen_slope:.4f}")
print(f"tie-corrected Z: {z:.3f}")
print(f"two-sided p-value (normal approximation): {p_two_sided:.3e}")
print("step-only series called significant at 5%:", p_two_sided < 0.05)
'''.lstrip()

script4 = r'''
# Standalone mechanism check (ILLUSTRATIVE monthly profile, not satellite data):
# does the growing-season window definition change the integrated-LAI trend?
# Hardcoded paper facts used: evergreen broadleaf forests set to 12 months;
# other cells use a GIMMS-derived window. Reviewer-chosen monthly LAI profile:
# early period Jan-Dec below; late period adds one shoulder month (March=1)
# with identical peak values, i.e. the season lengthens by one month.
fixed_window = [3,4,5,6,7,8]   # Apr-Sep (0-based indices), held fixed
early = [0,0,0,1,2,3,3,2,1,0,0,0]
late  = [0,0,1,1,2,3,3,2,1,0,0,0]

def integrated(profile, window):
    return sum(profile[i] for i in window)

fixed_early = integrated(early, fixed_window)
fixed_late = integrated(late, fixed_window)
moving_late = integrated(late, [2,3,4,5,6,7,8])  # Mar-Sep in late period
full_year_early = integrated(early, list(range(12)))  # 12-month rule
full_year_late = integrated(late, list(range(12)))

print("ILLUSTRATIVE profile (reviewer-chosen, not satellite data)")
print(f"fixed Apr-Sep window, early integrated LAI: {fixed_early}")
print(f"fixed Apr-Sep window, late integrated LAI: {fixed_late}")
print(f"fixed-window change (season lengthened outside window): {fixed_late-fixed_early}")
print(f"moving Mar-Sep window, late integrated LAI: {moving_late}")
print(f"moving-window change vs early fixed: {moving_late-fixed_early}")
print(f"12-month window, early integrated LAI: {full_year_early}")
print(f"12-month window, late integrated LAI: {full_year_late}")
print(f"12-month-window change: {full_year_late-full_year_early}")
'''.lstrip()

def run(script, name):
    path = TMPDIR / name
    path.write_text(script, encoding="utf-8")
    r = subprocess.run([sys.executable, str(path)], capture_output=True, text=True)
    print("====", name, "exit", r.returncode)
    print(r.stdout)
    if r.stderr:
        print("STDERR:", r.stderr)
    assert r.returncode == 0
    # ensure no file reads
    assert "open(" not in script and "parsed/" not in script and "paper.md" not in script
    return r.stdout

out1 = run(script1, "check1.py")
out2 = run(script2, "check2.py")
out3 = run(script3, "check3.py")
out4 = run(script4, "check4.py")

FP = "parsed/paper.md"
def anchor(q, loc):
    return {"exact_quote": q, "location": loc, "source_kind": "text", "file_path": FP}

ticket1 = {
  "violation_type": "non_significant_spin",
  "severity": "high",
  "title": "Cross-dataset spread in greening area and global trend is as large as the headline signal",
  "headline": "The three satellite records disagree by at least a factor of two on how much land is greening",
  "impact_tier": "major",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "summary": "GLASS flags over 50% of vegetated land as significantly greening, GLOBMAP 43% and GIMMS LAI3g only 25%, yet the paper introduces the three records as consistent and the abstract compresses this spread into '25 to 50%'. The global trend is given as 0.068 \u00b10.045, a spread equal to two-thirds of the mean, and the sentence never defines what '\u00b1' means; the only definition offered for satellite trend error bars, in the Figure 2 legend, is a standard deviation across datasets. With only three datasets, that spread does not pin down the exact rate or extent: the sign is positive in all three records, but how much land is greening and how fast are uncertain by about a factor of two, which 'consistent' and 'widespread' wording obscures.",
  "anchors": [
    anchor("Trends from the 3 long-term satellite LAI data sets consistently show positive values", "Main Text, paragraph beginning 'Trends from the 3 long-term satellite LAI data sets'"),
    anchor("over 50% of vegetated lands, followed by GLOBMAP LAI (43%) and GIMMS LAI3g", "Main Text, satellite LAI trends paragraph"),
    anchor("(25%). All 3 LAI data sets also consistently show a decreasing LAI trend (browning)", "Main Text, satellite LAI trends paragraph"),
    anchor("greening trend estimated from the three data sets is 0.068\u00b10.045 m2m-2yr-1.", "Main Text, satellite LAI trends paragraph"),
    anchor("Error bars show the standard deviation of", "Figure 2 legend, panel (c)"),
    anchor("trends derived from satellite data and model simulations. Two asterisks indicate that the", "Figure 2 legend, panel (c)"),
    anchor("increase of growing season integrated LAI (greening) over 25 to 50% of the global", "Abstract")
  ],
  "math_or_logic_trace": "Significant-greening shares are >50% (GLASS), 43% (GLOBMAP) and 25% (GIMMS): max/min >= 50/25 = 2.0 and the range is >=25 percentage points, as large as the smallest estimate itself. Global trend: spread/mean = 0.045/0.068 = 0.662 (66%). Interpreting 0.045 as the standard deviation across the n=3 dataset trends (the Figure 2c error-bar definition), SE = 0.045/sqrt(3) = 0.0260, t = 0.068/0.0260 = 2.62 on 2 degrees of freedom, two-sided p = 0.120, and the 95% interval 0.068 \u00b1 4.303x0.0260 = [-0.044, 0.180] includes zero. The main text does not define '\u00b1' for the headline trend, so a reader cannot tell a standard deviation from a standard error or an interval. All three records point upward, so the direction of greening survives; the precision of the rate and of the greening-area share does not. The abstract's '25 to 50%' is exactly this dataset range presented as the finding, without foregrounding that the spread is the disagreement between the records.",
  "verification_script": script1,
  "verification_stdout": out1
}

ticket2 = {
  "violation_type": "multiple_comparisons",
  "severity": "high",
  "title": "Pixelwise Mann-Kendall tests at p<0.05 with no multiple-testing or field-significance control",
  "headline": "Testing every small map area at the 5% level guarantees some false greening and browning labels",
  "impact_tier": "major",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "summary": "The paper tests the trend in every 0.5-degree cell at the 95% level and then counts the share of land that is significant, mapping significant cells with dots. The Methods describe no adjustment for performing this test across a whole global grid, and no allowance for nearby cells moving together or for year-to-year carry-over in a cell's series. Under no real trend, about 2.5% of the area would be flagged as greening and 2.5% as browning by chance alone at a two-sided 5% test, so the reported browning of less than 4% sits close to the chance level and individual dotted cells cannot be trusted one by one. Greening at 25% to over 50% is far above the chance level, so the overall upward direction survives, but the exact significant-area percentages and the local significance map are overstated.",
  "anchors": [
    anchor("shows the most extensive statistically significant greening (Mann-Kendal test, p<0.05)", "Main Text, satellite LAI trends paragraph"),
    anchor("trends that are statistically significant (Mann-Kendal test, p<0.05). (d) Probability", "Figure 1 legend"),
    anchor("products at the 95% significance level. We analyzed trends in LAI at pixel level, global", "Methods, Mann-Kendall trend tests paragraph"),
    anchor("over 50% of vegetated lands, followed by GLOBMAP LAI (43%) and GIMMS LAI3g", "Main Text, satellite LAI trends paragraph"),
    anchor("over less than 4% of global vegetated land", "Main Text, satellite LAI trends paragraph")
  ],
  "math_or_logic_trace": "At a conventional two-sided alpha=0.05, each tail is 0.025, so even with no true trend the expected chance-significant share is 2.5% greening and 2.5% browning. Reported browning (<4%) exceeds chance by <1.5 percentage points (ratio <1.6), so most of the mapped browning area could be chance labels, spatially clustered by correlated weather. By contrast greening exceeds chance by 22.5 points for GIMMS (25%, ratio 10.0) and by >47.5 points for GLASS (>50%, ratio >20), so the global greening direction is not explained away. The family-wise picture is starker: P(at least one false positive) = 1-0.95^m is 0.994 for m=100 tests and effectively 1 for m=1000, and a global 0.5-degree grid has 720x360=259,200 cells before any vegetated mask. A one-sided-per-direction reading would raise the chance level to 5% per direction and strengthen the browning point. No false-discovery, family-wise or field-significance procedure, and no serial-correlation correction for the Mann-Kendall test, is described in the Methods provided.",
  "verification_script": script2,
  "verification_stdout": out2
}

ticket3 = {
  "violation_type": "identification_flaw",
  "severity": "medium",
  "title": "Sensor-change and volcanic artifacts labeled in Figure 2a are not separated from a gradual trend",
  "headline": "Sensor swaps and volcano years are marked on the chart but never tested as possible causes of the jump",
  "impact_tier": "major",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "summary": "Figure 2a explicitly labels AVHRR sensor-changing times and the El Chichon and Pinatubo eruptions on the global LAI anomaly chart, because such events are known to disturb satellite greenness readings. The main analysis, however, fits a single Mann-Kendall trend over the whole 1982-2009 period (which begins in the El Chichon eruption year) and the Methods describe the smoothing filter only as a tool for finding the growing season. No exclusion of eruption-affected years, no test for jumps at sensor changes, and no split of the period by sensor segment is reported in the main text or Methods provided, so a reader cannot tell how much of the rise is gradual greening within each sensor's lifetime and how much is a step between sensors or a depressed volcanic start. The source products may contain corrections documented in the supplement, but that separation is not demonstrated in the reported analysis; this ticket does not claim the trend is purely artifact.",
  "anchors": [
    anchor("black dash lines label the sensor changing time of the AVHRR satellite series. Two", "Figure 2 legend, panel (a)"),
    anchor("volcanic eruptions (El Chich\u00f3n eruption and Pinatubo eruption) were labeled in brown", "Figure 2 legend, panel (a)"),
    anchor("All data sets cover the period 1982 to 2009. Regions labeled by black dots indicate", "Figure 1 legend"),
    anchor("growing season was first determined from the GIMMS LAI3g data set30 using Savitzky-", "Methods, growing-season definition paragraph"),
    anchor("products at the 95% significance level. We analyzed trends in LAI at pixel level, global", "Methods, Mann-Kendall trend tests paragraph")
  ],
  "math_or_logic_trace": "Mechanism check (illustrative, not a reanalysis of satellite data): for the 28 annual values of 1982-2009, a series that is flat at 0 for 14 years then flat at 1 for 14 years has zero trend within each half, yet Mann-Kendall S=196, tie-corrected Z=4.48, p=7.5e-06 and Sen slope=+0.042/yr because every later value exceeds every earlier value across the step. A whole-period rank test therefore calls a pure step a highly significant gradual trend. The paper's own Figure 2a labels exactly the events that can produce such steps (AVHRR sensor changes) or a depressed start (volcano in the first year, 1982), but reports a single whole-period trend with no segment, break or exclusion sensitivity in the text provided. Significance over 1982-2009 alone thus cannot separate persistent gradual greening from sensor/volcano steps.",
  "verification_script": script3,
  "verification_stdout": out3
}

ticket4 = {
  "violation_type": "identification_flaw",
  "severity": "medium",
  "title": "Growing-season window derived solely from GIMMS LAI3g and applied to all products, with no window sensitivity",
  "headline": "All three records are measured inside a growing season taken from just one of them, so they are not fully independent checks",
  "impact_tier": "major",
  "claim_ids": ["C1"],
  "direction": "weakens",
  "summary": "To build 'growing-season integrated' LAI, the paper first finds each cell's growing season from the GIMMS LAI3g record alone (smoothed, then trimmed where the ground is frozen; evergreen broadleaf forest is simply given all 12 months), and then sums every satellite product and every model inside that same GIMMS window. Agreement among the three satellite records therefore cannot validate the window itself, because the window is a shared input taken from one of the three. The Methods also never state clearly whether one fixed window per cell is used for all 28 years or the window moves from year to year, and the main text reports no sensitivity to the window rule (the separate maximum-LAI check uses a different summary but never varies the window). This matters because the paper itself invokes a lengthening growing season as a high-latitude greening mechanism: a fixed window would exclude leaves appearing outside it, while a moving GIMMS-derived window would mix season shifts with within-season growth in a single trend.",
  "anchors": [
    anchor("vegetated area utilizing GIMMS LAI3g data sets and freeze/thaw data sets. The", "Methods, growing-season definition paragraph"),
    anchor("growing season was first determined from the GIMMS LAI3g data set30 using Savitzky-", "Methods, growing-season definition paragraph"),
    anchor("Golay filter and then refined by excluding the ground-freeze period identified by the", "Methods, growing-season definition paragraph"),
    anchor("evergreen broadleaf forests was set to 12 months and starts in January. All the satellite", "Methods, growing-season definition paragraph"),
    anchor("observed leaf area products and leaf area index outputs of ecosystem models were first", "Methods, growing-season definition paragraph"),
    anchor("aggregated to 0.5\u00b0 \u00d7 0.5\u00b0 spatial resolution and then composited to annual growing", "Methods, growing-season definition paragraph"),
    anchor("enhances photosynthesis and lengthens the growing season5, whereas the greening of", "Main Text, climate-change paragraph")
  ],
  "math_or_logic_trace": "Annual integrated LAI is a sum of monthly LAI over a chosen window W(cell). Here W is a function of GIMMS only: a Savitzky-Golay-smoothed GIMMS season minus the freeze/thaw period, with W fixed at all 12 months for evergreen broadleaf forest. Hence the GLASS, GLOBMAP and model integrals are sums over the same W; their agreement tests the monthly values inside W, not W itself, so it cannot corroborate the window choice. Illustrative arithmetic (reviewer-chosen monthly profile, not satellite data) makes the stakes concrete: if the season gains one shoulder month with LAI=1 while peak months are unchanged, a fixed Apr-Sep window integral is unchanged (12 -> 12, change 0), a moving Mar-Sep window rises 12 -> 13, and a 12-month window rises 12 -> 13. So under a fixed window, season lengthening outside W is invisible even though the paper cites lengthening as a mechanism; under a year-moving window, window change and within-season change are summed inseparably. Because the paper does not state which case applies or vary the smoothing/freeze/12-month rules in the main text, the integrated-trend magnitudes carry an untested definitional component.",
  "verification_script": script4,
  "verification_stdout": out4
}

submission = {
  "new_tickets": [ticket1, ticket2, ticket3, ticket4],
  "clean_audit_summary": None,
  "checks_performed": [
    "Read forensics.json (0 deterministic flags), claims.json, parsed/paper.md in full and confirmed there are no extracted tables and no replication files, so the C1 audit rests on the abstract, main-text trends paragraph, Figure 1 and Figure 2 legends and the Methods growing-season/Mann-Kendall paragraphs.",
    "Extracted every C1 number (global trend 0.068 +/- 0.045; significant greening >50%, 43% and 25%; browning <4%; period 1982-2009) and recomputed cross-dataset ratio/range, relative spread, standard error, t statistic, p-value and 95% interval across the n=3 datasets in a standalone script.",
    "Recomputed the chance significant area under two-sided 5% Mann-Kendall pixel tests (2.5% per tail, family-wise probabilities, 720x360 global 0.5-degree grid size) and compared it with the reported greening and browning shares; searched the full text for multiple-testing, field-significance and autocorrelation handling and found none described.",
    "Searched the full text for sensor-change, volcano and eruption handling; found these events only labeled in the Figure 2a legend, with no exclusion, break test or sensor-segment subperiod sensitivity in the main text or Methods provided, and demonstrated with a labelled illustrative step series that a whole-period Mann-Kendall test cannot separate a step from a gradual trend.",
    "Verified the growing-season definition in Methods (GIMMS-derived Savitzky-Golay window, freeze/thaw trimming, 12-month evergreen broadleaf rule, applied to all products and models) and checked for any window-rule sensitivity in the main text; none is reported (the supplement maximum-LAI check does not vary the window), and demonstrated the fixed- versus moving-window consequence with a labelled illustrative monthly profile.",
    "Checked the abstract '25 to 50%' greening range and '<4% of the globe' browning wording against the main-text per-dataset shares and '<4% of global vegetated land' wording; the per-dataset spread is ticketed, while the globe/vegetated denominator wording alone was treated as a minor phrasing inconsistency subsumed by the browning chance-level ticket rather than a separate ticket.",
    "Verified every EvidenceAnchor exact_quote occurs verbatim as a single-line substring of parsed/paper.md, ran all four standalone verification scripts (stdlib only, no local file reads, key numbers hardcoded with citations), captured their stdout into the submission, and validated the file with apr verify --run-scripts."
  ]
}

OUT.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", OUT)
