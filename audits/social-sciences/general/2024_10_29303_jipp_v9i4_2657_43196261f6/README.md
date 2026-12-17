# Audit Report: Menentukan Populasi dan Sampel: Pendekatan Metodologi Penelitian Kuantitatif dan Kualitatif

## Executive Summary

- **Paper ID:** `10_29303_jipp_v9i4_2657_43196261f6`
- **Status:** `completed`
- **Authors:** Putu Gede Subhaktiyasa
- **Year:** 2024
- **Venue:** Jurnal Ilmiah Profesi Pendidikan
- **Discipline:** Social Sciences
- **DOI:** `10.29303/jipp.v9i4.2657`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Library study (studi pustaka/kajian pustaka) with narrative synthesis of prior literature on populations, sampling techniques and sample-size formulas; no primary data collection, experiment, or causal identification strategy
- **Generated At:** 2026-12-17 23:01:18 UTC

### Models & Submissions

- **`extractor`:** `muse-ember-1.1-max`
- **`reviewer`:** `muse-ember-1.1-max`
- **`meta_reviewer`:** `muse-ember-1.1-max`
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

- **`C1`** [Abstract; HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel; KESIMPULAN]: Quantitative research determines sample size numerically to avoid Type I and Type II errors, whereas qualitative research determines sample size by data saturation rather than a mathematical formula.
  > penelitian menunjukkan bahwa penelitian kuantitatif memerlukan ukuran
sampel numerik untuk menghindari kesalahan penelitian tipe I dan II,
sementara penelitian kualitatif mengandalkan prinsip saturasi data. Temuan
- **`C2`** [HASIL DAN PEMBAHASAN - Pengertian Populasi dalam Penelitian Kuantitatif dan Kualitatif]: Population means different things by paradigm: in quantitative research it is the generalization domain of subjects/objects with specified characteristics, while in qualitative research it is a social situation or deliberately selected cases relevant to deep understanding rather than generalization.
  > Dalam penelitian kuantitatif, populasi
didefinisikan sebagai wilayah generalisasi yang
terdiri dari objek atau subjek dengan karakteristik
tertentu yang akan dipelajari untuk menarik
kesimpulan (Sugiyono, 2013).
- **`C3`** [HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel; Teknik Sampling Probabilitas; Teknik Sampling Non Probabilitas]: Probability sampling (simple random, systematic, stratified random and cluster) gives population elements a chance of selection and supports generalization and statistical validity but requires a complete sampling frame; non-probability sampling (quota, accidental, purposive and snowball) is easier and cheaper but its results cannot be generalized because of selection bias and uneven representation.
  > Teknik sampling dalam kategori probabilitas
termasuk simple random, systematic, stratified
random, dan cluster sampling. Sementara itu,
teknik sampling non-probabilitas meliputi quota,
accidental, purposive sampling, dan snowball
sampling (A. A. G. Agung, 2018; Berndt, 2020;
- **`C4`** [HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equations (1)-(3); KESIMPULAN]: For quantitative sample size, the Slovin formula is simple but criticized for accuracy and validity; Krejcie & Morgan and Isaac & Michael are presented as more comprehensive for large heterogeneous populations, Cochran as more flexible and conservative when population size is unknown, and the inverse square root method for complex multivariate/PLS-SEM models.
  > Rumus Slovin sering digunakan karena
kesederhanaannya, namun terdapat kritik terkait
keakuratan dan validitas hasil yang dihasilkan
(Santoso, 2023).
- **`C5`** [HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (4) Warwick & Linenger; KESIMPULAN]: After computing the minimum sample size, the final sample should be inflated using Warwick & Linenger: Js = n / (0.90 x 0.95), allowing for the estimated proportions of sampled units that can be observed (0.90) and whose data can be processed (0.95), to avoid errors or incompleteness in the data.
  > digunakan pendekatan Warwick & Linenger
(1975) dengan rumus sebagai berikut.
Js=
n
0,90 x 0,95
(4)

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 3)

### [HIGH] Wrong 10% chi-square constant in Equations (1) and (2) (`tkt_31066bf2fc7c`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** Equations (1) Krejcie & Morgan and (2) Isaac & Michael list a chi-square value of 2.076 for a 10% error level. For one degree of freedom the correct 10% critical value is about 2.706, and 2.076 actually matches an error level near 15%. The 1% and 5% values printed nearby are correct, so the error is specific to the 10% option, but it is repeated under both formulas. A reader who chooses the 10% option will compute a materially smaller minimum sample than the formula intends (illustrated in the verification script: 204 rather than 264 people, rounded up, for a population of 10,000 with the paper's P=0.5 and d=0.05). The constant should be corrected to 2.706.

**Evidence Anchors:**
- **Location:** HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (1) Krejcie & Morgan, symbol list (`text`)
> 6,634; 5% = 3,841; 10% = 2,076)
- **Location:** HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (2) Isaac dan Michael, symbol list (`text`)
> 6,634; 5% = 3,841; 10% = 2,076)

**Math / Logic Trace:**

For one degree of freedom the critical value is chi2.ppf(1-alpha, 1): alpha=0.01 gives 6.634897 (paper 6.634, correct), alpha=0.05 gives 3.841459 (paper 3.841, correct), alpha=0.10 gives 2.705543, not the paper's 2.076. The paper value implies alpha = chi2.sf(2.076, 1) = 0.149632, i.e. about 15%. Plugging the two constants into Equation (1) with an illustrative N=10000, P=0.5, d=0.05 gives n=203.3978 (204 rounded up) with 2.076 versus n=263.4529 (264 rounded up) with 2.705543, a 22.80% shortfall; for large N the ratio approaches 2.076/2.705543 = 0.767313.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** Equations (1) Krejcie & Morgan and (2) Isaac & Michael list a chi-square value of 2.076 for a 10% error level. For one degree of freedom the correct 10% critical value is about 2.706, and 2.076 actually matches an error level near 15%. The 1% and 5% values printed nearby are correct, so the error is specific to the 10% option, but it is repeated under both formulas. A reader who chooses the 10% option will compute a materially smaller minimum sample than the formula intends (illustrated in the verification script: 204 rather than 264 people, rounded up, for a population of 10,000 with the paper's P=0.5 and d=0.05). The constant should be corrected to 2.706.
  - **Anchor (HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (1) Krejcie & Morgan, symbol list, `text`):**
    > 6,634; 5% = 3,841; 10% = 2,076)
  - **Anchor (HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (2) Isaac dan Michael, symbol list, `text`):**
    > 6,634; 5% = 3,841; 10% = 2,076)
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently recomputed: for one degree of freedom the correct chi-square critical values are 6.634897 at 1%, 3.841459 at 5%, and 2.705543 at 10%. The paper's 6.634 and 3.841 match, confirming one degree of freedom is intended, but its 10% value of 2.076 does not; 2.076 implies an error level of about 0.1496 (roughly 15%), not 10%. With the paper's own P=0.5 and d=0.05 and an illustrative population of 10,000, using 2.076 gives 203.3978 (204 rounded up) versus 263.4529 (264 rounded up) with the correct constant, a 22.80% shortfall. The wrong value is repeated under both Equation (1) and Equation (2), and no discussion text, footnote, appendix, table note, or replication file redefines the degrees of freedom or relabels the 10% level. The constant should be 2.706.
  - **Anchor (HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (1) Krejcie & Morgan, symbol list, `text`):**
    > 6,634; 5% = 3,841; 10% = 2,076)
  - **Anchor (HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (2) Isaac dan Michael, symbol list, `text`):**
    > 6,634; 5% = 3,841; 10% = 2,076)

### [HIGH] Conclusion reverses the paper's saturation statement for qualitative research (`tkt_f464dceebf9a`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The abstract says qualitative research relies on the data-saturation principle, and the body repeats that qualitative sample size is not governed by a fixed mathematical formula but grows until no new information appears. The conclusion, however, reads (in translation) 'whereas in qualitative research [sample size] is not determined based on the data saturation principle,' which negates the paper's central contrast with quantitative research. As printed, a reader citing the conclusion would report the reverse of the guidance given everywhere else in the paper. The stray negation needs to be removed or the sentence rewritten so the conclusion matches the abstract and body.

**Evidence Anchors:**
- **Location:** Abstract (`text`)
> sementara penelitian kualitatif mengandalkan prinsip saturasi data. Temuan
- **Location:** KESIMPULAN (`text`)
> Sedangkan pada penelitian kualitatif tidak
- **Location:** KESIMPULAN (`text`)
> ditentukan berdasarkan prinsip saturasi data.

**Math / Logic Trace:**

The abstract asserts that qualitative research relies on ('mengandalkan') the saturation principle. The conclusion sentence joins 'pada penelitian kualitatif tidak' with 'ditentukan berdasarkan prinsip saturasi data' to assert that qualitative sample size is NOT ('tidak') determined based on the saturation principle. The hardcoded-sentence verification script returns abstract_relies_on_saturation=True, conclusion_not_determined_by_saturation=True, and direct_contradiction=True: the conclusion as printed is the negation of the abstract/body claim that anchors the paper's quantitative-versus-qualitative contrast.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract says qualitative research relies on the data-saturation principle, and the body repeats that qualitative sample size is not governed by a fixed mathematical formula but grows until no new information appears. The conclusion, however, reads (in translation) 'whereas in qualitative research [sample size] is not determined based on the data saturation principle,' which negates the paper's central contrast with quantitative research. As printed, a reader citing the conclusion would report the reverse of the guidance given everywhere else in the paper. The stray negation needs to be removed or the sentence rewritten so the conclusion matches the abstract and body.
  - **Anchor (Abstract, `text`):**
    > sementara penelitian kualitatif mengandalkan prinsip saturasi data. Temuan
  - **Anchor (KESIMPULAN, `text`):**
    > Sedangkan pada penelitian kualitatif tidak
  - **Anchor (KESIMPULAN, `text`):**
    > ditentukan berdasarkan prinsip saturasi data.
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The abstract states that qualitative research relies on the data saturation principle, and the body repeats that qualitative sample size is not governed by a fixed mathematical formula but is based on the saturation principle, with data collection continuing until no new information emerges. The conclusion, however, reads 'Sedangkan pada penelitian kualitatif tidak ditentukan berdasarkan prinsip saturasi data' (whereas in qualitative research it is not determined based on the data saturation principle). The word 'tidak' (not) directly negates the abstract and body. The following conclusion sentences move on to formulas and contain no qualification that repairs this negation, and there is no footnote or appendix doing so either. As printed, the conclusion reverses the paper's central quantitative-versus-qualitative contrast and must be corrected.
  - **Anchor (Abstract, `text`):**
    > sementara penelitian kualitatif mengandalkan prinsip saturasi data. Temuan
  - **Anchor (HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, `text`):**
    > tidak diatur oleh rumus matematis tertentu
  - **Anchor (KESIMPULAN, `text`):**
    > Sedangkan pada penelitian kualitatif tidak
  - **Anchor (KESIMPULAN, `text`):**
    > ditentukan berdasarkan prinsip saturasi data.

### [MEDIUM] Probability sampling defined as equal chance, contradicting disproportionate stratified sampling (`tkt_f5cfe20c5d11`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `other`
- **Opened By:** `reviewer` / `muse-ember-1.1-max`

**Summary:** The sampling section defines probability sampling as a method in which every population element has the same chance of being selected. Later, the paper correctly presents disproportionate stratified random sampling as a probability technique in which the researcher deliberately gives more emphasis to particular strata. When strata of different sizes are emphasised differently, members of different strata have different known selection probabilities, so equal chance is not a defining requirement of probability sampling; a known, non-zero chance is. The definition should be corrected so readers do not misclassify unequal-probability probability designs as non-probability sampling.

**Evidence Anchors:**
- **Location:** HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel (`text`)
> Teknik sampling probabilitas adalah metode di
- **Location:** HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel (`text`)
> peluang yang sama untuk dipilih. Teknik ini
- **Location:** HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling (`text`)
> disproportionate stratified sampling, jumlah
- **Location:** HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling (`text`)
> memberikan penekanan lebih pada strata tertentu

**Math / Logic Trace:**

The paper defines probability sampling by equal selection chances, yet describes disproportionate stratified sampling (listed as a probability technique) as giving more emphasis to particular strata. A minimal counterexample consistent with that description: stratum A with N=900 sampled at n=90 has inclusion probability 90/900=0.10, while stratum B with N=100 sampled at n=90 has inclusion probability 90/100=0.90. Selection is random within each stratum, so the design is probability sampling, but the chances are unequal (all_probabilities_equal=False in the script). Equal probability is therefore sufficient in simple random sampling but not necessary for probability sampling in general.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (muse-ember-1.1-max):** `NEW` → `PROPOSED`
  - **Rationale:** The sampling section defines probability sampling as a method in which every population element has the same chance of being selected. Later, the paper correctly presents disproportionate stratified random sampling as a probability technique in which the researcher deliberately gives more emphasis to particular strata. When strata of different sizes are emphasised differently, members of different strata have different known selection probabilities, so equal chance is not a defining requirement of probability sampling; a known, non-zero chance is. The definition should be corrected so readers do not misclassify unequal-probability probability designs as non-probability sampling.
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel, `text`):**
    > Teknik sampling probabilitas adalah metode di
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel, `text`):**
    > peluang yang sama untuk dipilih. Teknik ini
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling, `text`):**
    > disproportionate stratified sampling, jumlah
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling, `text`):**
    > memberikan penekanan lebih pada strata tertentu
- **R2 — `meta_reviewer` (muse-ember-1.1-max):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** The paper defines probability sampling in general as a method in which every population element has the same chance of being selected. Later, under probability techniques, it describes disproportionate stratified random sampling, in which the number sampled from each stratum is set by the researcher, usually to give more emphasis to particular strata. A non-proportional allocation necessarily gives members of differently emphasised strata different selection chances: for example, 90 sampled from a stratum of 900 gives a chance of 0.10, while 90 sampled from a stratum of 100 gives 0.90, even though selection within each stratum is random. Equal chance is therefore required for simple random sampling (correctly described separately in the paper) but is not required for probability sampling in general; a known, non-zero chance is. No passage qualifies the general definition or states the known-chance requirement, so the definition as printed is contradicted by the paper's own disproportionate stratified sampling description.
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel, `text`):**
    > Teknik sampling probabilitas adalah metode di
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel, `text`):**
    > peluang yang sama untuk dipilih. Teknik ini
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling, `text`):**
    > disproportionate stratified sampling, jumlah
  - **Anchor (HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling, `text`):**
    > memberikan penekanan lebih pada strata tertentu


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
