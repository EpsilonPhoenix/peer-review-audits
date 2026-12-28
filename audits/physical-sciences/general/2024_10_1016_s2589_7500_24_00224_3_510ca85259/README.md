# Audit Report: Tackling algorithmic bias and promoting transparency in health datasets: the STANDING Together consensus recommendations

## Executive Summary

- **Paper ID:** `10_1016_s2589_7500_24_00224_3_510ca85259`
- **Status:** `completed`
- **Authors:** Joseph Edward Alderman, Joanne Palmer, Elinor Laws, Melissa D. McCradden, Johan Ordish, Marzyeh Ghassemi, Stephen R Pfohl, Negar Rostamzadeh, Heather J. Cole-Lewis, Ben Glocker, Melanie Calvert, Tom Joseph Pollard, Jaspret Gill, Jacqui Gath, Ade Adebajo, Jude Beng, Cheuk Wing Leung, Stephanie Kuku, Lesley-Anne Farmer, Rubeta N Matin, Bilal Akhter Mateen, Francis McKay, Katherine A. Heller, Alan Karthikesalingam, Darren E. Treanor, Maxine E. Mackintosh, Lauren Oakden‐Rayner, R V Pearson, Arjun Kumar Manrai, Puja R Myles, Judit Kumuthini, Zoher Kapacee, Neil James Sebire, Lama H. Nazer, Jarrel C. Y. Seah, Ashley Akbari, Lewis E. Berman, Judy Wawira Gichoya, Lorenzo Righetto, Diana S. Samuel, William Wasswa, Maria Charalambides, Anmol Arora, Sameer Pujari, Charlotte Summers, Elizabeth Sapey, Wilkinson S, Vishal Thakker, Alastair Keith Denniston, Xiaoxuan Liu
- **Year:** 2024
- **Venue:** The Lancet Digital Health
- **Discipline:** Physical Sciences
- **DOI:** `10.1016/s2589-7500(24)00224-3`
- **PMCID:** `PMC11668905`
- **Paper Type:** `other`
- **Identification Strategy:** Modified electronic Delphi consensus study (3 online rounds + 1 in-person consensus meeting), public consultation, advisory group, and semi-structured interviews
- **Generated At:** 2026-12-28 21:54:56 UTC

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

- **`C1`** [Abstract, Methods (sec:cesec60), Consensus process (sec:cesec130–sec:cesec140)]: The STANDING Together initiative reached 58 countries overall (>350 representatives), with 194 Delphi participants from 25 countries completing Round 1, 106 completing Round 2, 71 completing Round 3, and 26 attending the in-person consensus meeting.
  > 194 participants completed the first round of the Delphi study, 106 completed the second round, and 71 completed the third round (see appendix pp 3–5 for information about Delphi survey participants).
- **`C2`** [Abstract, Methods (sec:cesec30, sec:cesec50), Consensus process (sec:cesec130)]: From 30 initial candidate items plus 1 late-emerging Round 3 item and 1 item added at the consensus meeting (32 total candidate items voted on), 3 items were removed at the consensus meeting, yielding 29 final recommendations (18 for Documentation, 11 for Use).
  > Three items were removed and one item was added.
- **`C3`** [Consensus process (sec:cesec130)]: Averaged across the three online Delphi rounds, respondents comprised 30.5% computer/data scientists, 20.5% health-care professionals, 15.6% members of the public, 7.5% policy/regulation/law experts, and 25.9% other roles.
  > Averaged across all three online Delphi study survey rounds, 30·5% of participants were computer or data scientists, 20·5% were health-care professionals, 15·6% were members of the public, 7·5% were experts in policy, regulation, or law, and 25·9% worked in other roles (appendix p 7).

## Deterministic Forensics

| Flag ID | Check | Severity | Location | Reported | Computed | Match / Message |
| --- | --- | --- | --- | --- | --- | --- |
| `flg_a0202f4d6244` | `sample_drift` | `HIGH` | sec:cesec50 | max_N=194 | min_analysis_N=12 (-182, -93.8%) | Unexplained sample size drop from 194 (sec:cesec130) to 12 (sec:cesec50): drop of 182 observations (93.8%) with no nearby exclusion/attrition explanation. (`194 participants (sec:cesec130) -> n=12 (sec:cesec50)`) |

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 0)

No withdrawn tickets.
