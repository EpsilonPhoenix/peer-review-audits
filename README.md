# Peer-Review Audits

Public, human-verifiable scientific peer-review audit reports organized by domain, subfield, and paper.

## How Audits Are Verified

Every audit published here passes through a multi-stage verification pipeline designed to prioritize **precision over recall**:

1. **Deterministic Forensics (Zero-LLM):** Automated checks for APA statistical reporting inconsistencies (`statcheck`), GRIM/GRIMMER granularity feasibility, regression/summary table arithmetic, cross-section sample-size drift, borderline p-value density, and Crossref Retraction Watch / OpenAlex retracted citations.
2. **3-Agent Stateless Adversarial Review:**
   - **Extractor (R0):** Classifies the paper and extracts load-bearing empirical claims.
   - **Reviewer (R1 / R3):** Audits the paper, tables, forensics, and replication code using workspace-native scripts, opening structured issue tickets.
   - **Adversarial / Meta-Reviewer (R2 / R4):** Cross-examines every ticket against the full text (including Discussion, Limitations, Footnotes, and Appendices) to refute false positives and surface major missed flaws.
3. **Hard Grounding Gates:** Every evidence quote is deterministically checked as a verbatim substring of the parsed manuscript, tables, footnotes, or replication code; anti-sycophancy rules require grounded counter-evidence for challenges and withdrawals.
4. **Transparent Verdict Taxonomy:**
   - `CONSENSUS_FLAW` — Confirmed empirical, statistical, arithmetic, or code/table contradiction surviving adversarial cross-examination.
   - `DEADLOCKED` — Unresolved dispute after R4 requiring human domain adjudication (both sides presented side-by-side).
   - `WITHDRAWN` — Initial ticket refuted during deliberation, preserved in an appendix for precision auditing.

## Directory Layout

Published audits live under a 3-level taxonomy:

```text
audits/<domain>/<subfield>/<year>_<paper_id>/
├── README.md        # Rendered Markdown audit report
├── report.html      # Standalone HTML5 audit report
├── report.json      # Structured PaperAuditReport payload
├── forensics.json   # Deterministic forensic check output
├── claims.json      # Extracted claims & classification (when present)
└── analysis/        # Lightweight reproducible verification scripts (never raw PDFs or datasets)
```

Machine-readable metadata for all published audits is maintained in [`INDEX.json`](INDEX.json). See [`audits/README.md`](audits/README.md) for layout and content rules.

## Published Audits

<!-- APR_INDEX_START -->
| Domain | Subfield | Year | Paper | Confirmed Flaws | Deadlocked | Withdrawn | Flags | Report |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- |
| _No audits published yet._ | — | — | — | 0 | 0 | 0 | 0 | — |
<!-- APR_INDEX_END -->

## License

MIT License — see [`LICENSE`](LICENSE).
