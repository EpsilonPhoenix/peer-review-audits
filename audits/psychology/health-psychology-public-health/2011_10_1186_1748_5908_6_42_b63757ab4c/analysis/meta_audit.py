"""Independent computational audit of Michie, van Stralen, & West (2011) (Implementation Science 6:42)."""
import json
import math
from pathlib import Path

ROOT = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1186_1748_5908_6_42_b63757ab4c")

def main():
    # 1. Systematic review counts
    db_identified = 1267
    db_included = 8
    expert_identified = 17
    expert_included = 11
    total_included = db_included + expert_included
    assert total_included == 19, f"Expected 19, got {total_included}"

    # Verify reference count for the 19 frameworks: [11, 12, 16, 27-42]
    framework_refs = [11, 12, 16] + list(range(27, 43))
    assert len(framework_refs) == 19, f"Expected 19 framework refs, got {len(framework_refs)}"
    print(f"[PASS] Framework counts: {db_included} + {expert_included} = {total_included}; cited refs = {len(framework_refs)}")

    # 2. Verify Table 1, 2, 3 dimensions and consistency
    t1 = json.loads((ROOT / "parsed/tables/table_1.json").read_text())
    t2 = json.loads((ROOT / "parsed/tables/table_2.json").read_text())
    t3 = json.loads((ROOT / "parsed/tables/table_3.json").read_text())

    # Split Table 1 into Interventions and Policies
    split_idx = next(i for i, r in enumerate(t1["rows"]) if r[0].strip() == "Policies")
    t1_interventions = [r[0].replace("\n", " ").strip() for r in t1["rows"][:split_idx]]
    t1_policies = [r[0].replace("\n", " ").strip() for r in t1["rows"][split_idx + 1:]]
    assert len(t1_interventions) == 9
    assert len(t1_policies) == 7

    t2_interventions = [h.replace("\n", " ").strip() for h in t2["headers"][1:]]
    t2_comb = [r[0].strip() for r in t2["rows"]]
    assert len(t2_interventions) == 9
    assert len(t2_comb) == 6
    assert [s.lower() for s in t1_interventions] == [s.lower() for s in t2_interventions]

    t3_interventions = [h.replace("\n", " ").strip() for h in t3["headers"][1:]]
    t3_policies = [r[0].replace("\n", " ").strip() for r in t3["rows"]]
    assert len(t3_interventions) == 9
    assert len(t3_policies) == 7
    assert [s.lower() for s in t1_interventions] == [s.lower() for s in t3_interventions]
    print(f"[PASS] Tables 1-3 dimensions consistent: {len(t2_comb)} COM-B x {len(t1_interventions)} functions x {len(t1_policies)} policies")

    # 3. Check Discussion partition of 9 intervention functions (5 + 4)
    disc_five = {"education", "persuasion", "incentivisation", "training", "enablement"}
    disc_four = {"coercion", "restriction", "environmental restructuring", "modelling"}
    assert disc_five.isdisjoint(disc_four)
    assert disc_five | disc_four == {s.lower() for s in t1_interventions}
    print("[PASS] Discussion 5+4 partition of 9 intervention functions is exact")

    # 4. Check integer-percentage feasibility for reliability figures
    # Framework coding: 19 frameworks x 16 binary categories = 304 cells (or 19 x 2 = 38)
    # Tobacco strategy: 24 components coded on intervention functions and policy categories
    # Obesity guidance: 21 components coded on intervention functions and policy categories
    reported = [
        ("Framework coding (19 x 16 = 304)", 88, [19, 38, 304]),
        ("Tobacco authors (24 components)", 88, [24, 48, 24 * 16]),
        ("Tobacco DoH lead (24 components)", 85, [24, 48, 24 * 16]),
        ("Tobacco researcher (24 components)", 75, [24, 48, 24 * 16]),
        ("Obesity authors (21 components)", 79, [21, 42, 21 * 16]),
    ]
    for label, pct, denoms in reported:
        feasible = []
        for d in denoms:
            matches = [k for k in range(d + 1) if round(100 * k / d) == pct]
            if matches:
                feasible.append((d, matches))
        print(f"[INFO] {label}: {pct}% -> feasible (denom, k): {feasible}")
        assert any(d > 24 for d, _ in feasible), f"No feasible denominator for {label}"

    # 5. Check chance agreement sensitivity note (informational only; exact formula is in external Additional file 8)
    for avg_tags in [1.5, 2.0, 2.5, 3.0]:
        p = avg_tags / 16.0
        chance_agree = p**2 + (1 - p)**2
        print(f"[INFO] If binary 16-cell matrix with avg {avg_tags:.1f} tags/item (p={p:.3f}): chance raw agreement = {100*chance_agree:.1f}%")

if __name__ == "__main__":
    main()
