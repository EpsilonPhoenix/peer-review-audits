# Audit Report: Does the disturbance hypothesis explain the biomass increase in basin‐wide Amazon forest plot data?

## Executive Summary

- **Paper ID:** `10_1111_j_1365_2486_2009_01891_x_ba50ffe2a7`
- **Status:** `completed`
- **Authors:** Manuel U. Gloor, Oliver Lawrence Phillips, Jon Lloyd, Simon L. Lewis, Yadvinder Singh Malhi, Timothy R. Baker, Gabriela López‐González, J. Peacock, S. ALMEIDA, A. C. ALVES De OLIVEIRA, E. ALVAREZ, Iêda Leão do Amaral, Luzmila Arroyo, G. AYMARD, Olaf S. Bánki, Lilian Blanc, Damien Bonal, Paulo Monteiro Brando, Kuo‐Jung Chao, Jérôme Chave, Nállarett Dávila, Terry Lee Erwin, José Natalino Macedo Silva, Anthony Di Fiore, Ted R. Feldpausch, André Victor Lucci Freitas, Rafael Herrera, Níro Higuchi, E. HONORIO, Eliana M. Jimenez, Timothy J. Killeen, William F. Laurance, Casimiro Mendoza, Abel Lorenzo Monteagudo, Ana C. Andrade, David Alan Neill, Daniel Curtis Nepstad, P. Núñez Vargas, María Cristina Peñuela Mora, Antonio Peña Cruz, Adriana Prieto, Nigel C. A. Pitman, Carlos Alberto Quesada, Rafael P. Salomão, Marcos Silveira, M. SCHWARZ, Juliana Stropp, Fredy Ramírez, Hirma Ramírez, Agustín Rudas, Hans ter Steege, Nadson de Pablo Costa Silva, A. TORRES, John Terborgh, Rodolfo Vásquez, Geertje M. F. van der Heijden
- **Year:** 2009
- **Venue:** Global Change Biology
- **Discipline:** Life Sciences
- **DOI:** `10.1111/j.1365-2486.2009.01891.x`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Disturbance distribution fitting (exponential, Weibull, and mixed exponential-power law via MLE and Stute et al. bootstrap KS tests) combined with a stochastic plot-level biomass balance simulator (1,000 virtual plots over 100 years) parameterized from 135 RAINFOR Amazon forest plots (226.2 ha, 1971-2006) and Nelson et al. (1994) blow-down data.
- **Generated At:** 2026-12-28 22:25:48 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 3 total (3 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 0 |
| Total Tickets | 0 |
| Deterministic Forensics Flags | 1 |
| Flags by Severity | critical: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract; Materials and methods (sec:methods)] (Tables: table_3, table_4): The analysis covers 135 old-growth Amazon forest plots totaling 226.2 ha with mean census interval 3.2 years (SD 2.8 years), censused on average 3.5 times for a mean observation period of 11.3 years.
  > We here analyse a total number of 135 plots with a total área of 226.2 ha for which the mean census interval is 3.2 years (standard deviation 2.8 years).
- **`C2`** [Materials and methods (sec:methods)]: Applying MLE rather than OLS to the Nelson et al. (1994) remote-sensing blow-down dataset yields a power-law exponent of 3.1 (rather than <2 as reported by Fisher et al., 2008).
  > Applying this methodology to the original Nelson et al. (1994) data, we find a power law exponent of 3.1, contrary to the results of Fisher et al. (2008).
- **`C3`** [Table 1] (Tables: table_1): Under the exponential model, 20-, 100-, 200-, and 1000-year return-time mortality losses (West/East) are 12.5/13.6, 19.1/20.9, 22.0/24.1, and 28.8/31.4 t ha^-1 yr^-1; under the mixed exponential-power law model (All Amazon) they are 12.8, 25.4, 43.0, and 96.4 t ha^-1 yr^-1.
  > In both cases, sampling biases turn out to be too small to explain the gains detected by the extended RAINFOR plot network.
- **`C4`** [Abstract; Table 2] (Tables: table_2): Across 481 total plot censuses (303 Eastern, 178 Western), sampling biases under both the exponential and mixed models remain too small to explain observed Amazon biomass gains.
  > This result lends further support to the notion that currently observed biomass gains for intact forests across the Amazon are actually occurring over large scales at the current time, presumably as a response to climate change.

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_9ec89db591cb` | `prompt_injection` | `CRITICAL` | pdf:page_9 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (invisible_render_mode_3, zero_alpha) (`Table 2 Summary of statistical significance of observed mean aboveground biomass gains Census interval (years) Exponential model (0.5-1.5) (1.5-2.5) (2.5-3.5) (`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
