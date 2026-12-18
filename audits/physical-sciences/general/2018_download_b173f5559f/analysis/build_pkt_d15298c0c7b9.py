import json, subprocess, sys

ROOT = "/tmp/apr-swarm-work/paper_98bfc78fad9b/data/papers/download_b173f5559f"
paper = open(f"{ROOT}/parsed/paper.md", encoding="utf-8").read()

def anchor(quote, location):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": "text"}

script_tb = '''import math
# Numbers hardcoded from Guo et al. main text (compound 3):
# Abstract: TB = 80 K (headline value, no sweep rate stated there)
# Main text hysteresis discussion (Fig. 3): at 25 Oe/s a coercive field of
#   63 Oe is measured at 80 K and loops are completely closed at higher T
# Main text hysteresis discussion (Fig. 3): at 200 Oe/s hysteresis is
#   revealed from 2 K up to 85 K
# Main text: field-cooled / zero-field-cooled susceptibilities diverged at 78 K
# Main text dynamic properties: the temperature at which tau = 100 s is 66 K
tb_headline = 80          # K, quoted in title/abstract
open_at_fast_sweep = 85   # K, hysteresis still open at 200 Oe/s
fczfc_divergence = 78     # K
tau100_temperature = 66   # K

print("headline TB (slow sweep, 25 Oe/s) =", tb_headline, "K")
print("hysteresis still open at fast sweep (200 Oe/s) up to =", open_at_fast_sweep, "K")
print("fast-sweep value minus headline TB =", open_at_fast_sweep - tb_headline, "K")
print("FC/ZFC divergence =", fczfc_divergence, "K; headline minus FC/ZFC =", tb_headline - fczfc_divergence, "K")
print("tau = 100 s temperature =", tau100_temperature, "K; headline minus tau100 =", tb_headline - tau100_temperature, "K")
print("spread across the paper's own criteria =", max(open_at_fast_sweep, tb_headline, fczfc_divergence, tau100_temperature) - min(open_at_fast_sweep, tb_headline, fczfc_divergence, tau100_temperature), "K")

# Supporting check: relaxation times from the paper's own combined fit
# (tau0 = 4.2e-12 s, Ueff = 1541 cm-1, C = 3.1e-8, n = 3.0, tauQTM = 2.5e4 s;
# 1 cm-1 = 1.438776877 K) are finite and strongly temperature-dependent
# across 66-85 K, so any hysteresis-based blocking temperature is
# necessarily a statement about the measurement timescale/sweep rate.
Ueff, tau0, C, n, tauQTM = 1541.0, 4.2e-12, 3.1e-8, 3.0, 2.5e4
Uk = Ueff * 1.438776877
def tau(T):
    return 1.0 / ((1.0 / tau0) * math.exp(-Uk / T) + C * T ** n + 1.0 / tauQTM)
for T in (66, 78, 80, 85):
    print(f"fit tau at {T} K = {tau(T):.4g} s")
'''

script_ac = '''import math
# Numbers hardcoded from Guo et al. main text (compound 3, Fig. 2):
# Fig. 2 caption: A.C. frequencies nu = 0.1 to 1488 Hz, 82 K to 138 K in 2 K steps
# Main text: well-defined chi'' maxima only up to 130 K, yet Cole-Cole plots
#   are derived over 82 to 138 K in 2 K intervals
# Combined relaxation fit (main text): tau0 = 4.2e-12 s, Ueff = 1541 cm-1,
#   C = 3.1e-8 s-1 K-n, n = 3.0, tauQTM = 2.5e4 s; 1 cm-1 = 1.438776877 K
tau0, Ueff, C, n, tauQTM = 4.2e-12, 1541.0, 3.1e-8, 3.0, 2.5e4
Uk = Ueff * 1.438776877
f_min, f_max = 0.1, 1488.0
def tau(T):
    return 1.0 / ((1.0 / tau0) * math.exp(-Uk / T) + C * T ** n + 1.0 / tauQTM)
outside = []
for T in range(82, 139, 2):
    f_peak = 1.0 / (2.0 * math.pi * tau(T))
    if f_peak < f_min or f_peak > f_max:
        outside.append((T, f_peak))
for T, f_peak in outside:
    print(f"{T} K: fitted peak frequency {f_peak:.4g} Hz is outside the measured 0.1-1488 Hz window")
print(f"{len(outside)} of 29 isotherms (82-138 K in 2 K steps) have fitted peaks outside the measured window")
for T in (82, 130, 138):
    print(f"T = {T} K: tau = {tau(T):.4g} s, peak frequency = {1.0/(2.0*math.pi*tau(T)):.4g} Hz")
'''

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.rstrip("\n")

ticket1 = {
    "violation_type": "other",
    "severity": "high",
    "title": "Blocking temperature depends on sweep rate and criterion, but is quoted as a single 80 K value",
    "headline": "The headline blocking temperature changes with how fast the field is swept, so quoting 80 K on its own is misleading.",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": (
        "The paper defines the blocking temperature as the highest temperature at which magnetic hysteresis "
        "(the lag between increasing and decreasing field) can still be seen, and explicitly says this depends "
        "on how fast the field is swept. It then reports hysteresis still open at 85 K when the field is swept "
        "at the faster rate, yet designates 80 K as the blocking temperature based on the slower sweep, and "
        "quotes that single 80 K value in the title and abstract without the sweep rate. Two other yardsticks "
        "in the same text give different temperatures again: the field-cooled and zero-field-cooled signals "
        "diverge at 78 K, and the temperature at which the magnetization takes 100 seconds to relax is 66 K. "
        "The compound does show hysteresis above 77 K under the stated fast-sweep conditions, so the qualitative "
        "result stands, but the precise headline number 80 K is a property of the chosen measurement speed and "
        "criterion, not of the material alone, and it is not directly comparable with other materials' values "
        "unless the same protocol is used."
    ),
    "anchors": [
        anchor("magnetic blocking temperature, TB, one description of which refers the maximum temperature at",
               "Main Text, introduction (definition of TB)"),
        anchor("which it is possible to observe hysteresis in the field-dependence of the magnetization, subject to",
               "Main Text, introduction (definition of TB)"),
        anchor("the field sweep rate. The blocking temperature provides a means of comparing different SMMs",
               "Main Text, introduction (definition of TB)"),
        anchor("= 80 K for this cation overcomes an essential barrier towards the development of nanomagnet",
               "Abstract"),
        anchor("using a relatively fast field sweep rate of 200 Oe s\u20131 revealed M(H) hysteresis from 2 K up to 85",
               "Main Text, hysteresis discussion (Fig. 3)"),
        anchor("At 80 K and 25 Oe s\u20131, a coercive field of 63",
               "Main Text, hysteresis discussion (Fig. 3D)"),
        anchor("Oe was measured (Fig. 3D), and the loops were completely closed at higher temperatures.",
               "Main Text, hysteresis discussion (Fig. 3D)"),
        anchor("diverged at 78 K (fig. S51). By analogy with the development of high-TC superconductors, we",
               "Main Text, hysteresis discussion"),
        anchor("50-second time period at 77 K, increasing to approximately 500 minutes at 15 K. The temperature",
               "Main Text, dynamic magnetic properties (Fig. 2)"),
        anchor("= 100 s is 66 K.", "Main Text, dynamic magnetic properties (Fig. 2)"),
    ],
    "math_or_logic_trace": (
        "Paper's own definition: TB = maximum temperature at which hysteresis is observable, subject to sweep rate. "
        "Under that definition the reported open loop at 85 K (200 Oe/s, Fig. 3B, coercive field 210 Oe) implies "
        "TB(200 Oe/s) >= 85 K, whereas the designated TB = 80 K comes from the slower 25 Oe/s protocol "
        "(63 Oe coercive field at 80 K, closed above). Difference = 85 - 80 = 5 K from sweep rate alone. "
        "Same text, different operational criteria: FC/ZFC divergence at 78 K (80 - 78 = 2 K below headline) and "
        "tau = 100 s at 66 K (80 - 66 = 14 K below headline); overall spread across criteria = 85 - 66 = 19 K. "
        "The verification script recomputes these differences and shows from the paper's own relaxation fit that "
        "tau is finite and falls steeply across 66-85 K (about 104 s at 66 K to about 0.88 s at 85 K), so a "
        "hysteresis-closure temperature must move with sweep rate/timescale. The title/abstract value of 80 K omits "
        "the 25 Oe/s condition that defines it in the text."
    ),
    "verification_script": script_tb,
    "verification_stdout": run(script_tb),
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Hottest-temperature relaxation times are extracted where the response peak lies outside the measured frequency window",
    "headline": "Some of the highest-temperature measurements lie outside the frequency range that was actually measured, so those points are extrapolations.",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": (
        "For compound 3 the alternating-current magnetic response was measured between 0.1 and 1488 Hz from 82 K "
        "to 138 K, and the paper itself says clear response peaks are only seen up to 130 K. Nevertheless, "
        "Cole-Cole plots (a standard way of extracting the magnetic relaxation time at each temperature) are "
        "reported all the way to 138 K, and those extracted times feed into the combined fit that gives the "
        "energy barrier. Using the paper's own fitted relaxation equation, the peak of the response at 132-138 K "
        "is predicted at roughly 1900-4000 Hz, above the highest measured frequency of 1488 Hz (at 130 K it sits "
        "essentially at the edge of the window, and at 82 K just below the lowest measured frequency). The "
        "relaxation times at those extreme temperatures therefore come from fitting only one side of a peak that "
        "was not actually observed, which makes them much less secure than the mid-range values. This does not "
        "overturn the barrier value, because the temperatures where peaks are genuinely observed (roughly "
        "85-130 K) already follow the same trend, but the extreme points should not be presented on the same "
        "footing as directly observed peaks."
    ),
    "anchors": [
        anchor("isotherms show well-defined maxima up to 130 K (Fig. 2). The",
               "Main Text, dynamic magnetic properties (Fig. 2)"),
        anchor("range 82 to 138 K in intervals of 2 K, with each plot adopting a parabolic shape (figs S26-S28,).",
               "Main Text, dynamic magnetic properties (Fig. 2)"),
        anchor("= 0.1 to 1488", "Fig. 2 caption, panel A"),
        anchor("Hz from 82 K (green trace) to 138 K (purple trace) in 2 K intervals. Solid lines represent fits to the",
               "Fig. 2 caption, panel A"),
        anchor("excellent fit (R2 = 0.99958) of the data was obtained with",
               "Main Text, dynamic magnetic properties (Fig. 2B)"),
        anchor("Ueff = 1,541(11)", "Main Text, dynamic magnetic properties (Fig. 2B)"),
    ],
    "math_or_logic_trace": (
        "Measured window (Fig. 2 caption): 0.1-1488 Hz at 82-138 K in 2 K steps (29 isotherms). "
        "For a single relaxation time tau the out-of-phase response peaks at nu_peak = 1/(2*pi*tau). "
        "Inserting the paper's combined-fit parameters (tau0 = 4.2e-12 s, Ueff = 1541 cm-1 = 2217 K, "
        "C = 3.1e-8, n = 3.0, tauQTM = 2.5e4 s) into tau(T)^-1 = tau0^-1 exp(-Ueff/kBT) + C T^n + tauQTM^-1 "
        "gives nu_peak = 0.0713 Hz at 82 K (below 0.1 Hz), 1485 Hz at 130 K (at the edge), and "
        "1923, 2470, 3151 and 3991 Hz at 132, 134, 136 and 138 K (all above 1488 Hz). "
        "The script lists 5 of 29 isotherms outside the window. "
        "This matches the text's own statement that well-defined maxima are only seen up to 130 K and the "
        "visible Figure 2A traces at the highest temperatures still rising at 1488 Hz, yet Cole-Cole extraction "
        "is reported to 138 K. Impact is minor rather than major because the Arrhenius slope over the "
        "genuinely interior range (about 85-130 K) already corresponds to the stated 1541 cm-1 barrier."
    ),
    "verification_script": script_ac,
    "verification_stdout": run(script_ac),
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "checks_performed": [
        "Recomputed the barrier comparison for compound 3: (1541 - 1277)/1277 = 20.7%, consistent with the stated approximately 20% (claim C2).",
        "Evaluated the paper's combined Orbach+Raman+quantum-tunnelling fit (tau0 = 4.2(6)x10-12 s, Ueff = 1541(11) cm-1, C = 3.1(1)x10-8, n = 3.0(1), tauQTM = 2.5(2)x10^4 s) across 2-138 K: it predicts tau = 100 s at about 66.6 K (paper: 66 K), and decay-to-near-zero windows of about 4.4 tau at both 77 K (50 s stated; fit tau about 11.3 s) and 15 K (500 minutes stated; fit tau about 115 minutes), so those statements are internally consistent.",
        "Checked A.C. peak frequencies implied by the combined fit against the measured 0.1-1488 Hz window in Fig. 2: peaks at 132-138 K lie above the window and the 82 K peak just below it (ticket 2); peaks over roughly 85-130 K are interior and already support the stated barrier slope.",
        "Checked every hysteresis number in the Fig. 3 discussion: open loop to 85 K at 200 Oe/s (210 Oe coercive), 63 Oe at 80 K and 25 Oe/s, and the 77 K sweep series (5802 Oe at 700 Oe/s down to 191 Oe at 25 Oe/s) is proportional to sweep rate (Hc/rate about 7.6-8.4 s across the series), confirming the stated approximate halving with halving rate; the spread of blocking criteria (85 K fast-sweep, 80 K slow-sweep, 78 K FC/ZFC, 66 K tau=100 s) is ticket 1.",
        "Checked precursor controls 1-2 as stated in the main text (claim C4): compound 1 barrier 241(7) cm-1 with tunnelling time 5.0(1)x10-3 s versus 2.5(2)x10^4 s for compound 3 is a ratio of 5.0x10^6, i.e. 6.7 orders of magnitude, consistent with the stated some seven orders; compound 2 barrier 7(1) cm-1 and waist-restricted loops with no coercivity at 2 K for both precursors are qualitatively consistent with the much weaker relaxation, and no arithmetic inconsistency was found in the main-text precursor numbers. The underlying supplementary fits (figs S13-S23) are not present in the workspace, so those fits could not be independently reconstructed.",
        "Checked D.C. susceptibility scale: free-ion chiT for Dy3+ (6H15/2, g = 4/3) is about 14.17 cm3 K mol-1 versus 13.75 measured at 300 K for compound 3, a plausible few-percent difference; no inconsistency.",
        "Triaged forensics.json: zero deterministic flags (statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem), and no tables were extracted in the workspace (parsed tables empty, no replication files), so the audit is restricted to numbers and Figures 1-4 in the main text; supplementary tables S5-S10 and raw data were not available to reconstruct fit residuals or uncertainties (e.g. Ueff = 1541(11) cm-1 covariance), and no ticket was opened on those unverifiable items.",
        "Inspected Figures 2 and 3 directly: Fig. 2A highest-temperature traces are still rising at the 1488 Hz edge (no observed peak), and Fig. 3B/D show small but non-zero loop openings at 80-85 K consistent with the reported coercive fields of tens to hundreds of oersted.",
    ],
}

out = f"{ROOT}/analysis/pkt_d15298c0c7b9_submission.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("wrote", out)
for t in submission["new_tickets"]:
    print("---", t["title"])
    print(t["verification_stdout"])
