"""Deterministic audit verification script for 10_1590_s1679_45082010rw1134_2876a5f834."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    paper_md = (ROOT / "parsed" / "paper.md").read_text(encoding="utf-8")
    table_1 = json.loads((ROOT / "parsed" / "tables" / "table_1.json").read_text(encoding="utf-8"))
    table_2 = json.loads((ROOT / "parsed" / "tables" / "table_2.json").read_text(encoding="utf-8"))
    forensics = json.loads((ROOT / "forensics.json").read_text(encoding="utf-8"))
    claims = json.loads((ROOT / "claims.json").read_text(encoding="utf-8"))

    # 1. Forensics verification
    assert forensics["flags"] == [], f"Unexpected forensics flags: {forensics['flags']}"
    assert len(forensics["checks_run"]) == 6

    # 2. Table 1 counts and 10-year window check (submitted Dec 12, 2008 -> 1998-2008)
    rows = table_1["rows"]
    origins = [r[0].strip() for r in rows]
    lilacs_count = origins.count("LILACS")
    medline_count = origins.count("Medline")
    assert len(rows) == 5, f"Expected 5 rows in table_1, got {len(rows)}"
    assert lilacs_count == 1, f"Expected 1 LILACS article, got {lilacs_count}"
    assert medline_count == 4, f"Expected 4 Medline articles, got {medline_count}"
    assert lilacs_count + medline_count == len(rows)

    years = [int(re.search(r"\b(19\d\d|20\d\d)\b", r[3]).group(1)) for r in rows]
    assert all(1998 <= y <= 2008 for y in years), f"Out-of-window years: {years}"

    # 3. Raw PDF verification (5 pages, all 6 phases, all 6 evidence levels, references 1..9)
    doc = pymupdf.open(ROOT / "raw" / "paper.pdf")
    assert len(doc) == 5, f"Expected 5 pages, got {len(doc)}"
    full_pdf_text = "\n".join(page.get_text("text") for page in doc)

    # Check 6 phases
    phases = re.findall(r"\b([1-6](?:st|nd|rd|th) phase:[^\n]+)", full_pdf_text)
    assert len(phases) == 6, f"Expected 6 phases, got {phases}"

    # Check 6 levels of evidence
    levels = re.findall(r"\b(Level [1-6]:[^\n]+)", full_pdf_text)
    assert len(levels) == 6, f"Expected 6 evidence levels, got {levels}"

    # Check references 1..9 and in-text citations (excluding journal volume/issue numbers in References/Chart 1)
    body_before_refs = full_pdf_text.split("REFERENCES")[0]
    body_no_chart = body_before_refs.split("Chart 1.")[0] + body_before_refs.split("105\n", 1)[-1]
    cited_nums = set()
    for grp in re.findall(r"\(([1-9](?:,[1-9])*)\)", body_no_chart):
        for n in grp.split(","):
            cited_nums.add(int(n))
    assert cited_nums == set(range(1, 10)), f"Expected citations 1..9, got {sorted(cited_nums)}"

    refs_block = full_pdf_text.split("REFERENCES")[1].split("APPENDIX 1.")[0]
    ref_nums = [int(m) for m in re.findall(r"(?m)^([1-9])\.\s+", refs_block)]
    assert ref_nums == list(range(1, 10)), f"Expected numbered refs 1..9, got {ref_nums}"

    # 4. Check Table 2 (Appendix 1 blank template) sections A..E and D items 1..9
    t2_text = table_2["raw_text"]
    for sec in [
        "A. Identification",
        "B. Institution holding the study",
        "C. Type of publication",
        "D. Methodological characteristics of the study",
        "E. Assessing methodological rigor",
    ]:
        assert sec in t2_text, f"Missing section {sec} in table_2"
    for item_num in range(1, 10):
        assert re.search(rf"\b{item_num}\.\s+", t2_text), f"Missing item {item_num} in table_2 section D"

    # 5. Check absence of inferential statistics / p-values / test statistics in paper
    stat_matches = re.findall(r"\bp\s*[<=>]\s*0?\.\d+|\bt\s*\(\d+\)\s*=|\bF\s*\(\d+,\s*\d+\)\s*=|\bchi\^?2\b", full_pdf_text, re.I)
    assert stat_matches == [], f"Unexpected statistical test strings: {stat_matches}"

    print("ALL AUDIT CHECKS PASSED")
    print(f"  Table 1: total={len(rows)}, LILACS={lilacs_count}, Medline={medline_count}, years={years}")
    print(f"  Phases: {len(phases)}, Evidence levels: {len(levels)}")
    print(f"  References verified: {ref_nums}; all cited in text: {sorted(cited_nums)}")
    print(f"  Table 2: blank template with sections A-E and D.1-D.9 verified")
    print(f"  Inferential statistical claims found: {len(stat_matches)}")
    print(f"  Claims audited: {[c['claim_id'] for c in claims['claims']]}")


if __name__ == "__main__":
    main()
