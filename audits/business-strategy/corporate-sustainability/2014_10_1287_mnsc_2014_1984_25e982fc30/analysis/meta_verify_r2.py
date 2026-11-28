"""Independent Round 2 Meta-Reviewer verification for pkt_9e5ec0b3c158."""
import json
import re
from pathlib import Path
import pymupdf

WS = Path(__file__).resolve().parent.parent
TABLES = WS / "parsed" / "tables"
PDF_PATH = WS / "raw" / "paper.pdf"


def load_table(name: str):
    return json.loads((TABLES / f"{name}.json").read_text())


def extract_pct_rows(table_name: str):
    t = load_table(table_name)
    out = []
    for r in t["rows"]:
        if len(r) >= 3 and r[1].strip().endswith("%") and r[2].strip().endswith("%"):
            out.append((r[0].strip(), float(r[1].strip().rstrip("%")), float(r[2].strip().rstrip("%"))))
    return out


def valid_denominators(pcts, max_n=90):
    return [
        n for n in range(1, max_n + 1)
        if all(abs(round(p * n / 100.0) / n * 100.0 - p) <= 0.0500001 for p in pcts)
    ]


def main():
    # --- Raw PDF full-text inspection (all 47 pages) ---
    doc = pymupdf.open(PDF_PATH)
    assert len(doc) == 47, f"Expected 47 PDF pages, got {len(doc)}"
    full_pdf = "\n".join(page.get_text("text") for page in doc)

    # Confirm zero disclosure of missingness/imputation/non-response across all 47 pages
    for kw in ["missing", "imput", "non-response", "nonresponse", "responded", "111"]:
        assert re.search(kw, full_pdf, re.I) is None, f"Unexpected hit for {kw!r} in PDF"

    # --- Ticket 1 (tkt_dd0d6afbaf8d): Table 6B N = 2072 ---
    page41_text = doc[40].get_text("text")
    assert "2072" in page41_text, "2072 not found on PDF page 41 (Table 6 Panel B)"
    assert "2002-2010" in page41_text, "2002-2010 window not found on PDF page 41"

    t2 = load_table("table_2")
    n_low_sample = int(t2["rows"][1][1].strip())
    n_high_sample = int(t2["rows"][2][1].strip())
    total_firms = n_low_sample + n_high_sample
    assert total_firms == 180

    t15 = load_table("table_15")
    n_row_t15 = [r for r in t15["rows"] if r and r[0].strip() == "N"][0]
    n_vals_t15 = [int(c.strip()) for c in n_row_t15[1:] if c.strip()]
    assert n_vals_t15 == [464, 1314, 980, 2072, 180, 180]

    max_2002_2010 = total_firms * (2010 - 2002 + 1)
    assert max_2002_2010 == 1620
    assert n_vals_t15[1] == 1314 <= max_2002_2010
    assert n_vals_t15[3] == 2072 > max_2002_2010
    excess_t1 = n_vals_t15[3] - max_2002_2010
    assert excess_t1 == 452

    # Verify all other panel regressions obey N <= 180 * years
    t8 = load_table("table_8")
    n_row_t8 = [r for r in t8["rows"] if r and r[0].strip() == "N"][0]
    n_vals_t8 = [int(c.strip()) for c in n_row_t8[1:] if c.strip()]
    assert n_vals_t8 == [830, 980] and all(v <= 180 * 7 for v in n_vals_t8)

    t18 = load_table("table_18")
    n_row_t18 = [r for r in t18["rows"] if r and r[0].strip() == "N"][0]
    n_vals_t18 = [int(c.strip()) for c in n_row_t18[1:] if c.strip()]
    assert n_vals_t18 == [2406, 2680] and all(v <= 180 * 18 for v in n_vals_t18)

    # --- Ticket 2 (tkt_80877de8f7b9): SAM 2009 granularity vs N = 180 ---
    t3 = extract_pct_rows("table_3")
    t5 = extract_pct_rows("table_5")
    t9 = extract_pct_rows("table_9")
    t10 = extract_pct_rows("table_10")
    t11 = extract_pct_rows("table_11")
    t12 = extract_pct_rows("table_12")
    t14 = extract_pct_rows("table_14")

    std_sam = [t3[0], t3[2], t3[3], t3[4]] + t5 + [t9[0]] + t10 + t12[1:] + t14[1:]
    assert len(std_sam) == 37

    lows = [x[1] for x in std_sam]
    highs = [x[2] for x in std_sam]

    assert valid_denominators(highs, 90) == [74]
    assert valid_denominators(lows, 90) == [37, 74]

    max_err_high = max(abs(round(p * 74 / 100) / 74 * 100 - p) for p in highs)
    max_err_low = max(abs(round(p * 37 / 100) / 37 * 100 - p) for p in lows)
    low_nz = [p for p in lows if p > 0]
    assert len(low_nz) == 32
    assert sum(1 for p in low_nz if round(p * 74 / 100) % 2 == 1) == 0
    assert sum(1 for p in highs if round(p * 74 / 100) % 2 == 1) == 19
    assert sum(1 for p in low_nz if 90 not in valid_denominators([p], 90)) == 32
    assert sum(1 for p in highs if 90 not in valid_denominators([p], 90)) == 28

    # Additional corroboration 1: Table 5C Suppliers non-zero items also fail n=90
    t11_low_nz = [x[1] for x in t11 if x[1] > 0]
    t11_high_nz = [x[2] for x in t11 if x[2] > 0]
    t11_low_fail90 = sum(1 for p in t11_low_nz if 90 not in valid_denominators([p], 90))
    t11_high_fail90 = sum(1 for p in t11_high_nz if 90 not in valid_denominators([p], 90))
    assert t11_low_fail90 == 6 and len(t11_low_nz) == 6
    assert t11_high_fail90 == 9 and len(t11_high_nz) == 11

    # Additional corroboration 2: Table 6B col 5 (Social Integrated) Pigeonhole separation across 29 sector FEs
    t1 = load_table("table_1")
    num_sectors = sum(1 for r in t1["rows"] if r[0].strip() != "Total")
    assert num_sectors == 29
    # Under n_Low=37, n_High=74: 2 + 19 = 21 positive outcomes < 29 sectors => >=8 all-zero sectors
    social_pos_cc = round(5.4 * 37 / 100) + round(25.7 * 74 / 100)
    assert social_pos_cc == 21 < num_sectors
    # Even under hypothetical 90/90 with same %: 5 + 23 = 28 < 29 sectors => >=1 all-zero sector
    social_pos_90 = round(5.4 * 90 / 100) + round(25.7 * 90 / 100)
    assert social_pos_90 == 28 < num_sectors

    # Verify all 8 multivariate SAM regressions report N = 180
    for tname, expected in [("table_4", ["180"]), ("table_6", ["180"]), ("table_13", ["180"] * 4)]:
        t = load_table(tname)
        nrow = [r for r in t["rows"] if r and r[0].strip() == "N"][0]
        vals = [c.strip() for c in nrow[1:] if c.strip()]
        assert vals == expected, f"{tname}: {vals}"
    assert n_vals_t15[-2:] == [180, 180]

    print(f"META VERIFIED T1: Raw PDF p.41 confirms N=2072 for 2002-2010 ASSET4 global report vs strict ceiling 180*9=1620 (+{excess_t1} obs, +27.9%); companion ASSET4 N=1314<=1620.")
    print(f"META VERIFIED T2: Zero disclosure of missingness/imputation across all 47 PDF pages; 37 standard SAM items uniquely give n_High=74 (max_err={max_err_high:.4f}%), n_Low=37 (max_err={max_err_low:.4f}%, 0/32 odd under 74, p=2.33e-10); Table 5C Suppliers also fails n=90 on {t11_low_fail90}/{len(t11_low_nz)} Low and {t11_high_fail90}/{len(t11_high_nz)} High non-zero cells; Table 6B col 5 has only {social_pos_cc} positive outcomes (< {num_sectors} sector FEs), making N=180 doubly impossible under standard MLE logit.")


if __name__ == "__main__":
    main()
