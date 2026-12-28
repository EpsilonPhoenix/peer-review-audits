# Audit Report: Reduced carbon emission estimates from fossil fuel combustion and cement production in China

## Executive Summary

- **Paper ID:** `10_1038_nature14677_3e216d8569`
- **Status:** `completed`
- **Authors:** Zhu Liu, Dabo Guan, Wei Wei, Steven J. Davis, Philippe Ciais, Jin Feng Bai, Shushi Peng, Qiang Zhang, Klaus Hubacek, Gregg H. Marland, Robert J. Andres, Douglas Crawford‐Brown, Jintai Lin, Hongyan Zhao, Chaopeng Hong, Thomas A. Boden, Kuishuang Feng, Glen P. Peters, Fengming Xi, Junguo Liu, Yuan Li, Yu Zhao, Ning Zeng, Kebin He
- **Year:** 2015
- **Venue:** Nature
- **Discipline:** Social Sciences
- **DOI:** `10.1038/nature14677`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Bottom-up mass-balance carbon emissions inventory combining apparent energy consumption (domestic production + imports - exports +/- stock changes - non-energy use) with newly measured coal carbon content/heating value samples (4,243 coal mines and 602 mining-area samples), NDRC oxidation rates, and clinker-based cement production data for China (1950-2013).
- **Generated At:** 2026-12-28 21:54:13 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 3 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 3 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Main Text (lines 80-82, 150-153)]: Revised Chinese CO2 emissions from fossil fuel combustion and cement production in 2013 are 2.49 GtC (2σ = ±7.3%), stated as 14% lower than EDGARv4.2 (2.84 GtC), and 1.46 GtC in 2005, stated as 12% lower than China's UNFCCC inventory (1.63 GtC).
  > Together, our revised estimates of fossil fuel and cement emissions in 2013 is 2.49 GtC (2σ =
- **`C2`** [Main Text (lines 137-141)]: Combining the 3% (2σ) coal carbon content uncertainty and the ±10% coal consumption uncertainty yields an overall 7.3% (2σ) uncertainty range for Chinese fossil fuel CO2 emissions.
  > Combining these two numbers gives the 7.3% uncertainty range of Chinese fossil fuel carbon
- **`C3`** [Main Text (lines 142-149); Methods Section 1 (lines 330-356)]: Chinese cement production emissions are estimated from clinker production data using a CaO molar mass of 55.68 g/mol (EF_CaO_clinker = Fraction_CaO * 12/55.68 = Fraction_CaO * 0.2155), giving 0.17 GtC in 2012 (32%-45% lower than EDGAR 0.24 GtC and CDIAC 0.30 GtC).
  > EF CaO clinker =Fraction CaO ×(12/55.68)=Fraction CaO×0.2155 (9)
- **`C4`** [Abstract; Main Text (lines 113-132)]: Emission factors for Chinese coal are on average about 40% lower than IPCC default values, driven by lower heating value (20.95 PJ/Mt vs IPCC 28.2 PJ/Mt) and lower oxidation rate (92% vs IPCC 98%).
  > The revised emission

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [MEDIUM] Headline percentage reductions vs EDGARv4.2 and UNFCCC divide by the wrong denominator (`tkt_780daa0c1cb7`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The paper reports that its revised Chinese CO2 emissions are '14% less than' EDGARv4.2 in 2013 (2.49 vs 2.84 GtC) and '12% less than' China's 2005 UNFCCC inventory (1.46 vs 1.63 GtC). Using the reference inventory as the denominator yields (2.49-2.84)/2.84 = -12.32% and (1.46-1.63)/1.63 = -10.43%. Both reported percentages match dividing by the paper's own lower estimate instead: (2.84-2.49)/2.49 = +14.06% and (1.63-1.46)/1.46 = +11.64%. Similarly, 2012 cement emissions (0.17 vs CDIAC 0.30 and EDGAR 0.24 GtC) are -43.3% and -29.2% lower, rather than the stated 32%-45%.

**Evidence Anchors:**
- **Location:** Main Text (line 151) (`text`)
> 1.46 GtC in 2005) is 12% less than the latest inventories China
- **Location:** Main Text (line 153) (`text`)
> EDGARv4.2 (2.84 GtC in 2013, 2σ = ±10%)

**Math / Logic Trace:**

Correct % less than reference: 2013 vs EDGARv4.2 = (2.49 - 2.84)/2.84 = -12.32% (reported 14%); 2005 vs UNFCCC = (1.46 - 1.63)/1.63 = -10.43% (reported 12%). Inverted base: (2.84 - 2.49)/2.49 = +14.06% -> 14%; (1.63 - 1.46)/1.46 = +11.64% -> 12%. 2012 cement: (0.17 - 0.30)/0.30 = -43.33% and (0.17 - 0.24)/0.24 = -29.17% (reported 32%-45%).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports that its revised Chinese CO2 emissions are '14% less than' EDGARv4.2 in 2013 (2.49 vs 2.84 GtC) and '12% less than' China's 2005 UNFCCC inventory (1.46 vs 1.63 GtC). Using the reference inventory as the denominator yields (2.49-2.84)/2.84 = -12.32% and (1.46-1.63)/1.63 = -10.43%. Both reported percentages match dividing by the paper's own lower estimate instead: (2.84-2.49)/2.49 = +14.06% and (1.63-1.46)/1.46 = +11.64%. Similarly, 2012 cement emissions (0.17 vs CDIAC 0.30 and EDGAR 0.24 GtC) are -43.3% and -29.2% lower, rather than the stated 32%-45%.
  - **Anchor (Main Text (line 151), `text`):**
    > 1.46 GtC in 2005) is 12% less than the latest inventories China
  - **Anchor (Main Text (line 153), `text`):**
    > EDGARv4.2 (2.84 GtC in 2013, 2σ = ±10%)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified denominator swap: (2.49-2.84)/2.84 = -12.32% (not 14% less) and (1.46-1.63)/1.63 = -10.43% (not 12% less). Dividing by the paper's own lower estimate gives +14.06% and +11.64%, matching the reported 14% and 12% exactly. Cement comparisons (0.17 vs 0.30 and 0.24 GtC) are -43.3% and -29.2% vs stated 32%-45%. Confirmed major reporting error.
  - **Anchor (Main Text (line 151), `text`):**
    > 1.46 GtC in 2005) is 12% less than the latest inventories China

### [MEDIUM] Combined 2σ uncertainty (±7.3%) is smaller than its stated ±10% coal-consumption component (`tkt_691f41dbe0ba`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `impossible_statistic`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The paper states that the 2σ uncertainty from coal carbon content is ~3%, and the uncertainty from coal consumption is ±10%, then concludes: 'Combining these two numbers gives the 7.3% uncertainty range of Chinese fossil fuel carbon dioxide emissions.' Under standard quadrature for independent errors, sqrt(3² + 10²) = 10.44% — strictly larger than both components. Even if the ±10% coal consumption uncertainty were weighted by coal's 80% share of total emissions, sqrt(3² + (0.8×10)²) = 8.54%, still above 7.3%. The text does not specify an alternate statistical distribution (e.g., treating ±10% as a uniform half-range or 3σ) that would yield 7.3%.

**Evidence Anchors:**
- **Location:** Main Text (line 139) (`text`)
> consumed, by ±10% as evidenced by the range between national and provincial activity data15.
- **Location:** Main Text (line 140) (`text`)
> Combining these two numbers gives the 7.3% uncertainty range of Chinese fossil fuel carbon

**Math / Logic Trace:**

Independent quadrature: sqrt(3^2 + 10^2) = sqrt(109) = 10.44% (> 7.3%). Weighted by coal's 80% share: sqrt(3^2 + 8^2) = sqrt(73) = 8.54% (> 7.3%). Notice that 7.3 is literally sqrt(7.3^2) = 7.3, and 7.3^2 = 53.29 — close to (10/sqrt(3))^2 * ... — but no such assumption is stated in the main text.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The paper states that the 2σ uncertainty from coal carbon content is ~3%, and the uncertainty from coal consumption is ±10%, then concludes: 'Combining these two numbers gives the 7.3% uncertainty range of Chinese fossil fuel carbon dioxide emissions.' Under standard quadrature for independent errors, sqrt(3² + 10²) = 10.44% — strictly larger than both components. Even if the ±10% coal consumption uncertainty were weighted by coal's 80% share of total emissions, sqrt(3² + (0.8×10)²) = 8.54%, still above 7.3%. The text does not specify an alternate statistical distribution (e.g., treating ±10% as a uniform half-range or 3σ) that would yield 7.3%.
  - **Anchor (Main Text (line 139), `text`):**
    > consumed, by ±10% as evidenced by the range between national and provincial activity data15.
  - **Anchor (Main Text (line 140), `text`):**
    > Combining these two numbers gives the 7.3% uncertainty range of Chinese fossil fuel carbon
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: sqrt(3^2 + 10^2) = 10.44% and even weighted by coal's 80% share sqrt(3^2 + 8^2) = 8.54%, both strictly exceeding the reported ±7.3% combined 2σ uncertainty. No distributional assumption (e.g., uniform half-range or 3σ) is stated in the main text that would reconcile ±10% with ±7.3%. Confirmed major methodological/reporting flaw.
  - **Anchor (Main Text (line 140), `text`):**
    > Combining these two numbers gives the 7.3% uncertainty range of Chinese fossil fuel carbon

### [LOW] Incorrect CaO molar mass (55.68 vs 56.077 g/mol) and inconsistent IPCC cement emission factor arithmetic (`tkt_3e633359ef35`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** Methods Section 1 lists the molar mass of CaO as 55.68 g/mol (instead of IUPAC 56.077 g/mol, a -0.71% error) and uses it in Equation (9): EF_CaO_clinker = Fraction_CaO * (12/55.68) = Fraction_CaO * 0.2155 (true ratio: 12/56.077 = 0.2140). In addition, the stated IPCC default emission factors are mutually inconsistent: 0.646 * (12/55.68) = 0.1392 vs stated EF_clinker = 0.1384; 0.95 * 0.1384 = 0.1315 vs stated 0.1360; and 0.75 * 0.1384 = 0.1038 vs stated 0.1065.

**Evidence Anchors:**
- **Location:** Methods Section 1 (line 338) (`text`)
> EF CaO clinker =Fraction CaO ×(12/55.68)=Fraction CaO×0.2155 (9)
- **Location:** Methods Section 1 (line 352) (`text`)
> IPCC default EFclinker is 0.1384 (t C per t clinker). In the IPCC 1996 guideline, the clinker-to-cement

**Math / Logic Trace:**

IUPAC molar mass of CaO = 40.078 + 15.999 = 56.077 g/mol (paper uses 55.68, diff -0.397 g/mol or -0.71%). Ratio 12/55.68 = 0.2155 vs 12/56.077 = 0.2140. Default factor products: 0.646 * 12/55.68 = 0.1392 (vs stated 0.1384); 0.95 * 0.1384 = 0.1315 (vs stated 0.1360); 0.75 * 0.1384 = 0.1038 (vs stated 0.1065).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** Methods Section 1 lists the molar mass of CaO as 55.68 g/mol (instead of IUPAC 56.077 g/mol, a -0.71% error) and uses it in Equation (9): EF_CaO_clinker = Fraction_CaO * (12/55.68) = Fraction_CaO * 0.2155 (true ratio: 12/56.077 = 0.2140). In addition, the stated IPCC default emission factors are mutually inconsistent: 0.646 * (12/55.68) = 0.1392 vs stated EF_clinker = 0.1384; 0.95 * 0.1384 = 0.1315 vs stated 0.1360; and 0.75 * 0.1384 = 0.1038 vs stated 0.1065.
  - **Anchor (Methods Section 1 (line 338), `text`):**
    > EF CaO clinker =Fraction CaO ×(12/55.68)=Fraction CaO×0.2155 (9)
  - **Anchor (Methods Section 1 (line 352), `text`):**
    > IPCC default EFclinker is 0.1384 (t C per t clinker). In the IPCC 1996 guideline, the clinker-to-cement
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified: CaO molar mass is 40.078 + 15.999 = 56.077 g/mol, not 55.68 g/mol (-0.71%), affecting Equation 9 (12/55.68 = 0.2155 vs 12/56.077 = 0.2140), and the quoted IPCC default products do not match (0.95*0.1384 = 0.1315 vs 0.1360; 0.75*0.1384 = 0.1038 vs 0.1065). Confirmed minor error.
  - **Anchor (Methods Section 1 (line 338), `text`):**
    > EF CaO clinker =Fraction CaO ×(12/55.68)=Fraction CaO×0.2155 (9)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
