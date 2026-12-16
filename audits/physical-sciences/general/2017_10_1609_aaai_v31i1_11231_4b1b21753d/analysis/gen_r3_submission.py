import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
code = (root / "analysis" / "r3_singlecrop_check.py").read_text(encoding="utf-8").strip()
command = "python3 - << 'PY'\n" + code + "\nPY"

rationale = (
    "DEFENDED on a narrowed, caption-level ground. The meta-review concedes the numbers and mainly "
    "repeats hedges already acknowledged in R1 (abstract thin margin, model-size dependence); agreement "
    "on those hedges does not settle whether Figures 22-24 present a rounding-unit gap as a settled "
    "directional win. Granting the meta-reviewer's scope restriction arguendo and discarding Tables 3-4 "
    "crop settings gives a cleaner test available only from Table 2: for top-1, Inception-ResNet-v1 is "
    "worse than Inception-v3 (21.3% vs 21.2%) while Inception-ResNet-v2 is better than Inception-v4 "
    "(19.9% vs 20.0%), a one-win/one-loss split; top-5 favours the residual pair twice, but every one of "
    "the four scoped gaps is exactly the 0.1-point reporting step. Figures 22, 23 and 24 nevertheless "
    "announce 'slightly better' outcomes metric by metric without disclosing that step. The new enumeration "
    "shows why 'slightly' understates the resolution problem: rounding to one decimal makes any reported "
    "0.1 gap compatible with a true gap approaching 0.00 points and up to just under 0.20 points (interval "
    "width 0.20), and on the approx. 48,300-image non-blacklisted subset a one-image count difference "
    "astride the 21.25% boundary (10,263 vs 10,264 images; 21.2484% vs 21.2505%) already prints as 21.2% "
    "vs 21.3%. Single-run variability therefore need not even be invoked. Tables 3-4 are secondary "
    "protocol-sensitivity evidence, not training-run conflation: the authors state they reran the "
    "multi-crop evaluations on the complete 50,000-image set, and at 12 crops the v1/v3 pair ties exactly "
    "(19.8%/4.6% both). The defended claim is thus only that caption-level final-accuracy wording outruns "
    "reporting resolution and is top-1 sign-split even in the scoped setting; the paper's hedged abstract "
    "and training-speed message are not disputed."
)

def anchor(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_6c364603b73c",
            "decision": "DEFENDED",
            "rationale": rationale,
            "anchors": [
                anchor("Inception-v3 [15]\n21.2%\n5.6%", "Table 2, Inception-v3 row (single-crop, non-blacklisted subset)", "table"),
                anchor("Inception-ResNet-v1\n21.3%\n5.5%", "Table 2, Inception-ResNet-v1 row (single-crop, non-blacklisted subset)", "table"),
                anchor("Inception-v4\n20.0%\n5.0%", "Table 2, Inception-v4 row (single-crop, non-blacklisted subset)", "table"),
                anchor("Inception-ResNet-v2\n19.9%\n4.9%", "Table 2, Inception-ResNet-v2 row (single-crop, non-blacklisted subset)", "table"),
                anchor("much faster and reached slightly better final recall on the validation set.", "Figure 22 caption (top-5, Inception-ResNet-v1 vs Inception-v3)", "text"),
                anchor("reached slightly better final accuracy than the\ntraditional Inception-v4.", "Figure 23 caption (top-1, Inception-ResNet-v2 vs Inception-v4)", "text"),
                anchor("faster and reached slightly better final recall on the validation set.", "Figure 24 caption (top-5, Inception-ResNet-v2 vs Inception-v4)", "text"),
                anchor("on the complete validation set consisting of\n50000 images.", "Section 5, rerun of multi-crop results on complete validation set", "text"),
                anchor("Inception-v3 [15]\n12\n19.8%\n4.6%", "Table 3, Inception-v3 row (12 crops, all 50000 images)", "table"),
                anchor("Inception-ResNet-v1\n12\n19.8%\n4.6%", "Table 3, Inception-ResNet-v1 row (12 crops, all 50000 images)", "table"),
            ],
            "verification_command": {
                "command": command,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": (
                    "Ran the embedded standalone script (exit 0). Table 2-only scoped gaps: top-1 +0.1 pp "
                    "(ResNet-v1 worse) and -0.1 pp (ResNet-v2 better), top-5 -0.1/-0.1 pp; all magnitudes "
                    "exactly 0.1 pp. Rounding intervals for a reported 0.1 gap are approx. (0.00, 0.20) pp and "
                    "(-0.20, 0.00) pp, width 0.20 pp. One-image illustration on approx. 48,300 images: "
                    "10263/48300=21.2484% rounds to 21.2% and 10264/48300=21.2505% rounds to 21.3% "
                    "(difference 0.0021 pp = 1 image); 0.1 pp = 48.3 images."
                ),
            },
        }
    ],
    "meta_ticket_decisions": [],
}

out = root / "analysis" / "pkt_5ad61c1fd5ce_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n", encoding="utf-8")
print(out)
