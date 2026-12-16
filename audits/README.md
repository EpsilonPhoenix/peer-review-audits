# Audits Directory Layout

This directory organizes published scientific peer-review audit reports in a deterministic 3-level hierarchy:

```text
audits/
└── <domain>/
    └── <subfield>/
        └── <year>_<paper_id>/
            ├── README.md          # Human-readable Markdown audit report
            ├── report.html        # Standalone HTML5 audit report (zero external CDN dependencies)
            ├── report.json        # Full structured PaperAuditReport JSON
            ├── forensics.json     # Deterministic forensic checks (statcheck, GRIM/GRIMMER, table math, etc.)
            ├── claims.json        # Extracted load-bearing empirical claims (when present)
            └── analysis/          # Lightweight reproducible verification scripts (.py, .R, .do, .jl, .sh, .sql)
```

## Policy & Content Boundaries

- **Included:** Human-verifiable audit reports, verbatim grounded evidence quotes, deterministic forensic outputs, structured claims, and lightweight verification scripts (<= 512 KB) that reproduce arithmetic, statistical, or replication-code checks.
- **Excluded (Never Committed):** Copyrighted full-text PDFs, raw replication datasets (`.dta`, `.rds`, `.rdata`, `.zip`, `.tar.gz`), internal worker submission scratch files (`*_submission.json`), and private chain-of-thought logs.
- **Indexing:** Root [`INDEX.json`](../INDEX.json) and the summary table in [`README.md`](../README.md) are kept synchronized with all published audits.
