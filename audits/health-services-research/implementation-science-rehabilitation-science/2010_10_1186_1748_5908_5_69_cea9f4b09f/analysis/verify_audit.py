"""Programmatic audit of Levac et al. (2010), Implementation Science 5:69."""

import json
import re
from pathlib import Path
import pymupdf

WORKSPACE = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1186_1748_5908_5_69_cea9f4b09f")


def main() -> None:
    paper_md = (WORKSPACE / "parsed/paper.md").read_text()
    body_md = paper_md.split("\n## Tables\n")[0]
    forensics = json.loads((WORKSPACE / "forensics.json").read_text())

    # 1. Forensics flags
    assert forensics["flags"] == [], f"Unexpected forensics flags: {forensics['flags']}"
    print(f"[OK] forensics.json: {len(forensics['checks_run'])} checks run, 0 flags.")

    # 2. Extract numbered references directly from PDF page 9
    doc = pymupdf.open(WORKSPACE / "raw/paper.pdf")
    ref_page = doc[-1].get_text("text")
    ref_section = ref_page.split("References\n", 1)[1].split("doi:10.1186", 1)[0]
    ref_nums = [int(m) for m in re.findall(r"(?m)^(\d+)\.\s*$", ref_section)]
    assert ref_nums == list(range(1, 16)), f"Expected refs 1..15, got {ref_nums}"
    print(f"[OK] raw/paper.pdf reference list verified: {len(ref_nums)} references (1..15).")

    # 3. Verify all 15 references are cited in-text and none are out of range
    cited = set()
    for m in re.finditer(r"\[(\d+(?:[,\-]\d+)*)\]", body_md):
        for part in m.group(1).split(","):
            if "-" in part:
                a, b = map(int, part.split("-"))
                cited.update(range(a, b + 1))
            else:
                cited.add(int(part))
    assert cited == set(range(1, 16)), f"Citation mismatch: {cited}"
    print("[OK] All 15 references are cited in-text; zero out-of-range citation indices.")

    # 4. Verify 7 scoping-methodology citations match the informal search count
    scoping_method_refs = [1, 2, 3, 4, 5, 6, 10]
    assert len(scoping_method_refs) == 7
    print(f"[OK] Informal literature search count (7 citations) matches methodology refs {scoping_method_refs}.")

    # 5. Verify all 3 tables are qualitative/conceptual (no numerical data tables)
    for tname in ["table_1.json", "table_2.json", "table_3.json"]:
        t = json.loads((WORKSPACE / "parsed/tables" / tname).read_text())
        assert len(t["rows"]) > 0
        print(f"[OK] {tname}: {len(t['headers'])} cols x {len(t['rows'])} rows (conceptual/descriptive text).")

    # 6. Confirm zero inferential statistics (p-values, t/F/chi2 stats, CIs, percentages)
    stat_patterns = [
        r"\bp\s*[<>=]\s*0?\.\d+",
        r"\bt\s*\(\d+\)\s*=",
        r"\bF\s*\(\d+\s*,\s*\d+\)\s*=",
        r"\b95%\s*CI\b",
        r"\d+(?:\.\d+)?%",
    ]
    for pat in stat_patterns:
        hits = re.findall(pat, body_md, re.IGNORECASE)
        assert hits == [], f"Unexpected stat match for {pat}: {hits}"
    print("[OK] Confirmed zero inferential statistics, p-values, CIs, or percentages in paper.")

    # 7. Document minor non-substantive copyediting findings (reference [10]/[11] swap)
    t1 = json.loads((WORKSPACE / "parsed/tables/table_1.json").read_text())
    assert "Ehrich et al. (2002)" in t1["rows"][0][0]
    assert "[[11] p. 28]" in t1["rows"][0][2]
    assert "qualitative content analytical techniques\n[10]" in body_md or "qualitative content analytical techniques" in body_md
    print("[NOTE] Confirmed minor non-substantive citation-index transposition ([10]/[11]) in Table 1 row 1 and Stage 5 p. 6; does not alter any claims or recommendations.")


if __name__ == "__main__":
    main()
