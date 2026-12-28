# Audit Report: Drought Sensitivity of the Amazon Rainforest

## Executive Summary

- **Paper ID:** `10_1126_science_1164033_c70e5317fe`
- **Status:** `completed`
- **Authors:** Oliver Lawrence Phillips, Luiz E. O. C. Aragão, Simon L. Lewis, Joshua B. Fisher, Jon Lloyd, Gabriela López‐González, Yadvinder Singh Malhi, Abel Lorenzo Monteagudo, Julie Peacock, Carlos Alberto Quesada, Geertje M. F. van der Heijden, Samuel Soares de Almeida, Iêda Leão do Amaral, Luzmila Arroyo, Gerardo A. Aymard C., Timothy R. Baker, Olaf S. Bánki, Lilian Blanc, Damien Bonal, Paulo Monteiro Brando, Jérôme Chave, Átila Cristina Alves de Oliveira, Nallaret Dávila Cardozo, Claudia I. Czimczik, Ted R. Feldpausch, Maria Aparecida Freitas, Emanuel U. Gloor, Níro Higuchi, Eliana M. Jimenez, Gareth Lloyd, Patrick Meir, Casimiro Mendoza, A. Morel, David Alan Neill, Daniel Curtis Nepstad, S. Patiño, María Cristina Peñuela Mora, Adriana Prieto, Fredy Ramírez, Michael Schwarz, Javier Silva, Marcos Silveira, Anne Sota Thomas, Hans ter Steege, Juliana Stropp, Rodolfo Vásquez, Przemyslaw Zelazowski, Esteban Álvarez Dávila, Sandy J. Andelman, Ana C. Andrade, Kuo‐Jung Chao, Terry Lee Erwin, Anthony Di Fiore, Eurídice N. Honorio Coronado, Helen C. Keeling, Tim J. Killeen, Susan G. W. Laurance, Antonio Peña Cruz, Nigel C. A. Pitman, Percy Núñez Vargas, Hirma Ramírez‐Angulo, Agustín Rudas, Rafael Salamão, Natalino Silva, John Terborgh, Armando Torres‐Lezama
- **Year:** 2009
- **Venue:** Science
- **Discipline:** Physical Sciences
- **DOI:** `10.1126/science.1164033`
- **Paper Type:** `empirical_observational`
- **Identification Strategy:** Long-term natural experiment / before-after observational analysis of 136 permanent RAINFOR forest monitoring plots across Amazonia during the 2005 drought, with bootstrapped confidence intervals and within-plot pre/post comparisons
- **Generated At:** 2026-12-28 21:50:06 UTC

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
| Flags by Severity | high: 1 |

### Extracted Load-Bearing Claims

- **`C1`** [Main Text, p. 1345]: Before 2005, Amazonian permanent plots gained aboveground dry-weight biomass at 0.89 Mg ha^-1 yr^-1 (95% CI: 0.65, 1.12), with 76% of plots (93 of 123) gaining biomass.
  > Before 2005, plots recorded a long-term net increase in aboveground (dry-weight) biomass, weighted by sampling effort, of 0.89 Mg ha−1 year−1 (bootstrapped 95% confidence intervals: 0.65, 1.12).
- **`C2`** [Main Text, p. 1345]: During the 2005 drought interval (mean 1.97 yr, n=55), net biomass change fell to -0.71 (-1.93, +0.30) Mg ha^-1 yr^-1, and only 51% of plots (28 of 55) gained biomass (P < 0.01 vs pre-2005, Mann-Whitney U test). For droughted plots (n=38, mean 1.96 yr), net change was -1.62 (-3.16, -0.54) Mg ha^-1 yr^-1.
  > Before 2005, 76% of plots (93 of 123) gained biomass, but during the 2005 inter-val only 51% did so (28 of 55); this difference is highly significant (P < 0.01, Mann-Whitney U test).
- **`C3`** [Main Text, p. 1345-1346]: In within-plot paired comparisons (n=43), biomass change relative to pre-2005 averaged -1.50 (-3.01, -0.44) Mg ha^-1 yr^-1 overall, declining by 2.39 (1.12 to 3.97) Mg ha^-1 yr^-1 in 28 droughted plots while continuing to gain +0.76 (-0.78, +2.00) Mg ha^-1 yr^-1 in 15 non-droughted plots.
  > Among the 28 plots with longer and more severe water deficits than normal during 2005, the rate of aboveground woody biomass accumulation declined by 2.39 (1.12 to 3.97) Mg ha−1 year−1, whereas by contrast the 15 non-droughted plots continued to gain [difference = +0.76 (–0.78, +2.00) Mg ha−1 year−1].
- **`C4`** [Abstract; Main Text, p. 1346]: Forest subjected to a 100-mm increase in maximum water deficit lost 5.3 (3.0, 8.1) Mg C ha^-1 over the average 1.97-year drought census interval relative to pre-2005 conditions, scaling to a total biomass carbon impact of -1.21 Pg C (-2.01, -0.57) by plot scaling or -1.60 Pg C (-2.63, -0.83) by TRMM rainfall scaling over ~3.3e8 ha.
  > The drought had a total biomass carbon impact of 1.2 to 1.6 petagrams (1.2 × 1015 to 1.6 × 1015 grams).
- **`C5`** [Main Text, p. 1346]: In 25 drier-than-average plots with dead trees identified, mean wood density of trees dying during 2006 fell 5% from 0.60 to 0.57 g cm^-3 (P = 0.02).
  > In 25 drier-than-average plots with dead trees identified, trees recorded as dead in 2006 were 5% lighter than in previous censuses [mean wood density of dead trees fell from 0.60 to 0.57 g cm−3 (P = 0.02) (20)].

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_caebcec6131a` | `sample_drift` | `HIGH` | sec:800_bourke_street_docklands_vic_3008_australia_2 | max_N=55 | min_analysis_N=38 (-17, -30.9%) | Unexplained sample size drop from 55 (sec:800_bourke_street_docklands_vic_3008_australia_2) to 38 (sec:800_bourke_street_docklands_vic_3008_australia_2): drop of 17 observations (30.9%) with no nearby exclusion/attrition explanation. (`n = 55 (sec:800_bourke_street_docklands_vic_3008_australia_2) -> n = 38 (sec:800_bourke_street_docklands_vic_3008_australia_2)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
