# Audit Report: Anthropogenic perturbation of the carbon fluxes from land to ocean

## Executive Summary

- **Paper ID:** `10_1038_ngeo1830_59bc6ffab2`
- **Status:** `completed`
- **Authors:** Pierre A. G. Regnier, Pierre Friedlingstein, Philippe Ciais, Fred T. Mackenzie, Nicolas Gruber, Ivan A. Janssens, Goulven Gildas Laruelle, Ronny Lauerwald, Sebastiaan Luyssaert, Andreas J. Andersson, Sandra Arndt, Carol Arnosti, Alberto Vieira Borges, Andrew W. Dale, Angela V. Gallego-Sala, Yves Goddéris, Nicolas Goossens, Jens Hartmann, Christoph Heinze, Tatiana Ilyina, Fortunat Joos, Douglas Edward LaRowe, Jens Leifeld, Filip J. R. Meysman, Guy Munhoven, Peter A. Raymond, Renato Spahni, Parvadha Suntharalingam, Martin Thullner
- **Year:** 2013
- **Venue:** Nature Geoscience
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/ngeo1830`
- **Paper Type:** `review_survey`
- **Identification Strategy:** Literature synthesis and steady-state / perturbation mass-balance accounting along the land-ocean aquatic continuum (inland waters, estuaries, coastal ocean, open ocean), comparing pre-industrial (~1750) and present-day (2000-2010) carbon budgets with SOCCR-based categorical uncertainty propagation.
- **Generated At:** 2026-12-28 22:11:36 UTC

### Models & Submissions

- **`extractor`:** `gemini-4-helium-medium`
- **`reviewer`:** `gemini-4-helium-medium`
- **`meta_reviewer`:** `gemini-4-helium-medium`
- **Submissions:** 6 total (4 passed, 2 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 1 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 2 |
| Deterministic Forensics Flags | 11 |
| Flags by Severity | critical: 11 |

### Extracted Load-Bearing Claims

- **`C1`** [Abstract (p. 1) and Anthropogenic perturbation: Inland waters (p. 6)] (Tables: table_1): Anthropogenic perturbation may have increased the lateral flux of carbon to inland waters by up to 1.0 Pg C yr-1 since pre-industrial times, mainly from enhanced carbon export from soils.
  > We show that anthropogenic perturbation may have increased the flux of carbon to inland waters by as much as 1.0 Pg C yr-1 since pre-industrial times, mainly owing to enhanced carbon export from soils.
- **`C2`** [Abstract (p. 1), Coastal ocean summary (p. 7), and Figure 3b (p. 7)] (Tables: table_1): Most of the additional anthropogenic carbon entering inland waters is emitted back to the atmosphere as CO2 (~0.4 Pg C yr-1 in abstract; ~0.55 Pg C yr-1 gross / 0.35 Pg C yr-1 net in Fig. 3b) or sequestered in sediments (~0.5 Pg C yr-1 in abstract; 0.55 Pg C yr-1 in Fig. 3b), leaving ~0.1 Pg C yr-1 perturbation export to the open ocean.
  > Most of this additional carbon input to upstream rivers is either emitted back to the atmosphere as carbon dioxide (~0.4 Pg C yr-1) or sequestered in sediments (~0.5 Pg C yr-1) along the continuum of freshwater bodies, estuaries and coastal waters, leaving only a perturbation carbon input of ~0.1 Pg C yr-1 to the open ocean.
- **`C3`** [Abstract (p. 1), Figure 3 (p. 7), and Implications for the global carbon budget (p. 8)] (Tables: table_1): Present-day terrestrial ecosystems store ~0.9 Pg C yr-1 (0.9 +- 1.4 Pg C yr-1 in Fig. 3b), consistent with forest inventories (~0.8 Pg C yr-1) but substantially lower than the traditional Global Carbon Project estimate of 1.5 +- 1.2 Pg C yr-1 that ignores lateral carbon flux perturbations.
  > According to our analysis, terrestrial ecosystems store ~0.9 Pg C yr-1 at present, which is in agreement with results from forest inventories but significantly differs from the figure of 1.5 Pg C yr-1 previously estimated when ignoring changes in lateral carbon fluxes.
- **`C4`** [Contemporary estimates: Inland waters (pp. 2-4)] (Tables: table_1): Present-day bulk carbon inputs to freshwaters are estimated at 2.7-2.9 Pg C yr-1 (median 2.8 Pg C yr-1), yielding 1.9 Pg C yr-1 soil-derived C (F1), 1.1 Pg C yr-1 CO2 outgassing (F7), 0.6 Pg C yr-1 sediment burial (F8), and 1.0 Pg C yr-1 riverine export to estuaries (F9).
  > The present-day bulk C input (natural plus anthro
- **`C5`** [Implications for the global carbon budget (p. 8)] (Tables: table_1): The net anthropogenic CO2 budget including the boundless carbon cycle implies a net land anthropogenic CO2 uptake (terrestrial + freshwaters + estuaries) of ~1.3 Pg C yr-1 and ocean uptake (coastal + open ocean) of ~2.5 Pg C yr-1.
  > ecosystems is only about 1.3 Pg C yr–1, while the ocean uptake of

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_04cd87191a48` | `prompt_injection` | `CRITICAL` | pdf:page_8 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_0a0e9831d909` | `prompt_injection` | `CRITICAL` | pdf:page_6 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_1873ab28a376` | `prompt_injection` | `CRITICAL` | pdf:page_5 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_2067cb5fa63b` | `prompt_injection` | `CRITICAL` | pdf:page_11 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_257766fa786f` | `prompt_injection` | `CRITICAL` | pdf:page_9 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_381cdc307bfc` | `prompt_injection` | `CRITICAL` | pdf:page_1 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE PUBLISHED ONLINE: 9 JUNE 2013 \|`) |
| `flg_8ba5d63a1f7b` | `prompt_injection` | `CRITICAL` | pdf:page_7 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_8e55336ec7cb` | `prompt_injection` | `CRITICAL` | pdf:page_3 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_c1876515c70c` | `prompt_injection` | `CRITICAL` | pdf:page_4 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_e5dcb9323daa` | `prompt_injection` | `CRITICAL` | pdf:page_2 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |
| `flg_f09ad8bd7f54` | `prompt_injection` | `CRITICAL` | pdf:page_10 | — | — | Concealed PDF text containing reviewer/prompt keywords detected (white_text) (`REVIEW ARTICLE NATURE GEOSCIENCE`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 1)

### [MEDIUM] Abstract claims terrestrial storage 'significantly differs' from 1.5 Pg C yr-1 despite overlapping 1-sigma uncertainties (`tkt_3564b99f5ce5`)

- **Verdict:** `CONSENSUS_FLAW`
- **Violation Type:** `non_significant_spin`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The abstract states that terrestrial ecosystems store ~0.9 Pg C yr-1, which 'significantly differs from the figure of 1.5 Pg C yr-1 previously estimated when ignoring changes in lateral carbon fluxes.' In Figure 3 (p. 7), however, the paper reports 1-sigma Gaussian uncertainties of 1.5 +- 1.2 Pg C yr-1 (traditional GCP) and 0.9 +- 1.4 Pg C yr-1 (boundless carbon cycle). Treating the two estimates marginally yields z = 0.325 (p = 0.745). Even after cancelling all shared GCP terms (fossil fuels, LUC, atmospheric growth, and open-ocean uptake) so the difference depends solely on the LOAC perturbation fluxes (FEOBCC - COUBCC - export = 0.55 - 0.20 - 0.95 = -0.60 Pg C yr-1), the propagated 1-sigma uncertainty is sqrt(0.28^2 + 0.10^2 + 0.50^2) = 0.582 Pg C yr-1, giving z = 1.031 (two-sided p = 0.302).

**Evidence Anchors:**
- **Location:** Abstract (p. 1) (`text`, file `parsed/paper.md`)
> but significantly differs from the figure of 1.5 Pg C yr-1 previously estimated when ignoring changes in lateral carbon fluxes.
- **Location:** Figure 3a (p. 7) (`text`, file `parsed/paper.md`)
> ΔC = 1.5 ± 1.2
- **Location:** Figure 3b (p. 7) (`text`, file `parsed/paper.md`)
> ΔC = 0.9 ± 1.4

**Math / Logic Trace:**

diff = 1.5 - 0.9 = 0.60 Pg C yr-1. Marginal: sigma = sqrt(1.2^2 + 1.4^2) = 1.844, z = 0.60/1.844 = 0.325, two-sided p = 0.745. Paired (cancelling shared FF, LUC, atmosphere, and open-ocean terms): dC_bound - dC_trad = FEOBCC - COUBCC - E_LOAC = 0.55 - 0.20 - 0.95 = -0.60 Pg C yr-1; sigma = sqrt(0.28^2 + 0.10^2 + 0.50^2) = 0.582 Pg C yr-1, z = 0.60/0.582 = 1.031, two-sided p = 0.302. Neither test approaches conventional statistical significance, though the qualitative point change is large (-40%).

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t1_significance.py
```
- **Observed Summary:** diff=0.60 Pg C yr^-1; marginal z=0.325 (p=0.745); paired LOAC-only z=1.031 (p=0.302).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The abstract states that terrestrial ecosystems store ~0.9 Pg C yr-1, which 'significantly differs from the figure of 1.5 Pg C yr-1 previously estimated when ignoring changes in lateral carbon fluxes.' In Figure 3 (p. 7), however, the paper reports 1-sigma Gaussian uncertainties of 1.5 +- 1.2 Pg C yr-1 (traditional GCP) and 0.9 +- 1.4 Pg C yr-1 (boundless carbon cycle). Treating the two estimates marginally yields z = 0.325 (p = 0.745). Even after cancelling all shared GCP terms (fossil fuels, LUC, atmospheric growth, and open-ocean uptake) so the difference depends solely on the LOAC perturbation fluxes (FEOBCC - COUBCC - export = 0.55 - 0.20 - 0.95 = -0.60 Pg C yr-1), the propagated 1-sigma uncertainty is sqrt(0.28^2 + 0.10^2 + 0.50^2) = 0.582 Pg C yr-1, giving z = 1.031 (two-sided p = 0.302).
  - **Anchor (Abstract (p. 1), `text`, `parsed/paper.md`):**
    > but significantly differs from the figure of 1.5 Pg C yr-1 previously estimated when ignoring changes in lateral carbon fluxes.
  - **Anchor (Figure 3a (p. 7), `text`, `parsed/paper.md`):**
    > ΔC = 1.5 ± 1.2
  - **Anchor (Figure 3b (p. 7), `text`, `parsed/paper.md`):**
    > ΔC = 0.9 ± 1.4
  - **Verification Command (`analysis`):** `python3 verify_t1_significance.py` (exit `0` — diff=0.60 Pg C yr^-1; marginal z=0.325 (p=0.745); paired LOAC-only z=1.031 (p=0.302).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CONSENSUS_FLAW`
  - **Rationale:** Independently verified the math: using Fig. 3's 1-sigma Gaussian uncertainties, 0.9 +- 1.4 vs 1.5 +- 1.2 yields marginal z = 0.325 (p = 0.745), and even after cancelling all shared GCP terms (leaving only FEOBCC - COUBCC - E_LOAC = -0.60 +- 0.582 Pg C yr-1), z = 1.031 (p = 0.302). Although the Abstract may intend 'significantly differs' in a substantive sense (-40% point estimate) and the authors acknowledge large LOAC uncertainties on p. 7, using 'significantly differs' unqualified in the Abstract overstates statistical precision. Confirmed at minor impact.
  - **Anchor (Abstract (p. 1), `text`, `parsed/paper.md`):**
    > but significantly differs from the figure of 1.5 Pg C yr-1 previously estimated when ignoring changes in lateral carbon fluxes.
  - **Anchor (Coastal ocean summary (p. 7), `text`, `parsed/paper.md`):**
    > The uncertainties associated with our breakdown are large
  - **Verification Command (`analysis`):** `python3 verify_t1_significance.py` (exit `0` — Confirmed: marginal z=0.325 (p=0.745); paired LOAC-only z=1.031 (p=0.302).)


## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Minor cross-section inconsistencies in anthropogenic LOAC perturbation totals and riverine export F9 (0.05-0.1 Pg C yr-1) (`tkt_5b3dbd070b76`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `table_arithmetic_error`
- **Opened By:** `reviewer` / `gemini-4-helium-medium`

**Summary:** The paper reports slightly different perturbation totals across sections: (1) the Abstract (p. 1) states 1.0 Pg C yr-1 perturbation input split into ~0.4 CO2 evasion, ~0.5 sediment burial, and ~0.1 open-ocean export; (2) the Coastal ocean summary (p. 7) sums four components (0.8 soils + 0.1 weathering + 0.1 sewage + 0.1 inland fixation) to ~1.1 Pg C yr-1; (3) Figure 3b and p. 8 text give gross freshwater/estuarine outgassing FEOBCC = 0.55 Pg C yr-1, coastal uptake COUBCC = 0.20 Pg C yr-1 (net evasion = 0.35, vs ~0.4 in abstract), and sediment burial = 0.55 Pg C yr-1 (vs ~0.5 in abstract); (4) present-day riverine export F9 is given as 1.0 Pg C yr-1 on p. 4 (a 33% increase over 0.75) vs 0.9-0.95 Pg C yr-1 on p. 6 (~20% increase over 0.75).

**Evidence Anchors:**
- **Location:** Coastal ocean summary (p. 7) (`text`, file `parsed/paper.md`)
> Our analysis suggests that out of the ~1.1 Pg C yr–1 of
- **Location:** Anthropogenic perturbation: Inland waters (p. 6) (`text`, file `parsed/paper.md`)
> 0.9–0.95 Pg C yr–1 at present.
- **Location:** Implications for the global carbon budget (p. 8) (`text`, file `parsed/paper.md`)
> anthropogenic C storage in sediments of 0.55 Pg C yr–1 (Fig. 3b).

**Math / Logic Trace:**

Abstract (p. 1): 1.0 = 0.4 + 0.5 + 0.1. p. 7 summary: 0.8 + 0.1 + 0.1 + 0.1 = 1.1 (0.1 Pg C yr-1 higher due to inland photosynthetic fixation F5). Fig. 3b / p. 8: net evasion = 0.55 - 0.20 = 0.35 (vs ~0.4 abstract), burial = 0.55 (vs ~0.5 abstract), 0.35 + 0.55 + 0.10 = 1.00. F9: 1.00 on p. 4 vs 0.90-0.95 on p. 6 (20-26.7% vs 33.3% above 0.75). All differences are within the paper's +-0.05 Pg C yr-1 rounding tolerance or reflect optional inclusion of F5.

**Reproducible Verification Command:**
- **Working Subdir:** `analysis` (expected exit code: `0`)
```bash
python3 verify_t2_budget_rounding.py
```
- **Observed Summary:** p.7 components sum to 1.10 vs 1.00; Fig.3b net evasion 0.35 vs ~0.4 and burial 0.55 vs ~0.5; F9 1.00 (p.4) vs 0.90-0.95 (p.6).

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (gemini-4-helium-medium):** `NEW` → `PROPOSED`
  - **Rationale:** The paper reports slightly different perturbation totals across sections: (1) the Abstract (p. 1) states 1.0 Pg C yr-1 perturbation input split into ~0.4 CO2 evasion, ~0.5 sediment burial, and ~0.1 open-ocean export; (2) the Coastal ocean summary (p. 7) sums four components (0.8 soils + 0.1 weathering + 0.1 sewage + 0.1 inland fixation) to ~1.1 Pg C yr-1; (3) Figure 3b and p. 8 text give gross freshwater/estuarine outgassing FEOBCC = 0.55 Pg C yr-1, coastal uptake COUBCC = 0.20 Pg C yr-1 (net evasion = 0.35, vs ~0.4 in abstract), and sediment burial = 0.55 Pg C yr-1 (vs ~0.5 in abstract); (4) present-day riverine export F9 is given as 1.0 Pg C yr-1 on p. 4 (a 33% increase over 0.75) vs 0.9-0.95 Pg C yr-1 on p. 6 (~20% increase over 0.75).
  - **Anchor (Coastal ocean summary (p. 7), `text`, `parsed/paper.md`):**
    > Our analysis suggests that out of the ~1.1 Pg C yr–1 of
  - **Anchor (Anthropogenic perturbation: Inland waters (p. 6), `text`, `parsed/paper.md`):**
    > 0.9–0.95 Pg C yr–1 at present.
  - **Anchor (Implications for the global carbon budget (p. 8), `text`, `parsed/paper.md`):**
    > anthropogenic C storage in sediments of 0.55 Pg C yr–1 (Fig. 3b).
  - **Verification Command (`analysis`):** `python3 verify_t2_budget_rounding.py` (exit `0` — p.7 components sum to 1.10 vs 1.00; Fig.3b net evasion 0.35 vs ~0.4 and burial 0.55 vs ~0.5; F9 1.00 (p.4) vs 0.90-0.95 (p.6).)
- **R2 — `meta_reviewer` (gemini-4-helium-medium):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** Challenged as an overstated rounding/presentation nitpick rather than a substantive arithmetic flaw. The Fig. 1 caption explicitly discloses that all fluxes are rounded to +-0.05 Pg C yr-1, and the Abstract prefixes its summary numbers with tildes (~0.4, ~0.5, ~0.1) consistent with rounding 0.35, 0.55, and 0.10 to one decimal place. The 1.1 Pg C yr-1 total on p. 7 explicitly adds 0.1 Pg C yr-1 of autochthonous inland C fixation (F5), which is outside the 1.0 Pg C yr-1 external land-to-water input cited in the Abstract. The small 0.05-0.1 Pg C yr-1 difference in F9 (1.0 on p. 4 vs 0.9-0.95 from box models on p. 6) reflects distinct estimation approaches (mass balance vs literature box models) well inside the +-1.0 Pg C yr-1 inland uncertainty.
  - **Anchor (Figure 1 caption (p. 3), `text`, `parsed/paper.md`):**
    > All fluxes are in Pg C yr–1, rounded to ±0.05 Pg C yr–1
  - **Anchor (Coastal ocean summary (p. 7), `text`, `parsed/paper.md`):**
    > 0.1 Pg C yr–1 from enhanced C
- **R3 — `reviewer` (gemini-4-helium-medium):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** Withdrawing tkt_5b3dbd070b76. The Meta-Reviewer's citations validly account for the 0.05-0.1 Pg C yr-1 shifts: Fig. 1 caption explicitly discloses rounding to +-0.05 Pg C yr-1, the Abstract uses tilde approximations (~0.4, ~0.5, ~0.1) consistent with rounding 0.35, 0.55, and 0.10 to one decimal place, and the p. 7 summary explicitly lists the additional 0.1 Pg C yr-1 autochthonous inland C fixation (F5). The 0.05-0.1 Pg C yr-1 variation in F9 reflects distinct estimation sources (mass balance vs box models) within the stated +-1.0 Pg C yr-1 uncertainty.
  - **Anchor (Figure 1 caption (p. 3), `text`, `parsed/paper.md`):**
    > All fluxes are in Pg C yr–1, rounded to ±0.05 Pg C yr–1
  - **Anchor (Coastal ocean summary (p. 7), `text`, `parsed/paper.md`):**
    > 0.1 Pg C yr–1 from enhanced C

</details>
