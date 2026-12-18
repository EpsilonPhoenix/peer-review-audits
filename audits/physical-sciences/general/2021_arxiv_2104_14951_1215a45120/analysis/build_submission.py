import json, subprocess, sys
from pathlib import Path

root = Path.cwd()
script = (root / "analysis" / "verify_table2.py").read_text()
stdout = subprocess.run([sys.executable, str(root / "analysis" / "verify_table2.py")],
                        capture_output=True, text=True, check=True).stdout.strip()

ticket = {
    "violation_type": "other",
    "severity": "high",
    "title": "Claimed wins on DIV2K general super-resolution are contradicted by Table 2 for PSNR and SSIM",
    "summary": (
        "The General SR text says SRDiff achieves better quantitative results than the previous methods for most "
        "evaluation metrics (PSNR, SSIM and LR-PSNR) with comparable LPIPS. Table 2 does not support that wording. "
        "Higher PSNR and SSIM mean closer to the high-resolution reference, and on both measures SRDiff (PSNR 27.41, "
        "SSIM 0.79) trails RRDB (29.44, 0.84) by 2.03 dB and 0.05 and EDSR (28.98, 0.83) by 1.57 dB and 0.04, "
        "ranking third of seven methods on each. SRDiff is indeed first overall on LR-PSNR (55.21, narrowly above "
        "EDSR at 54.89) and on diversity sigma (6.09), and it does lead SRFlow, ESRGAN and RankSRGAN on PSNR/SSIM, "
        "but that is a lead over the generative/probabilistic baselines only, not over the previous methods in the "
        "table as a whole. The LPIPS part is also overstated: lower is better, and SRDiff's 0.136 is worse than "
        "SRFlow (0.120), ESRGAN (0.124) and RankSRGAN (0.128), i.e. worse than every other generative method shown "
        "and 13.3% higher (worse) than the best LPIPS value. As written, only one of the three named metrics "
        "(LR-PSNR) is actually best overall."
    ),
    "headline": "The paper's own DIV2K table contradicts its claim of beating earlier methods on most scores",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "SRDiff achieves better quantitative results than the previous methods for most evaluation metrics (PSNR, SSIM and LR-PSNR) and comparable LPIPS, which reveals the effectiveness and great potential of our method.",
            "location": "Experiments > Performance > General SR",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "| RRDB | 29.44 | 0.84 | 0.253 | 49.20 | 0.00 |",
            "location": "Table 2: Results for 4x SR of general images on DIV2K",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "| EDSR | 28.98 | 0.83 | 0.270 | 54.89 | 0.00 |",
            "location": "Table 2: Results for 4x SR of general images on DIV2K",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "| SRDiff | 27.41 | 0.79 | 0.136 | 55.21 | 6.09 |",
            "location": "Table 2: Results for 4x SR of general images on DIV2K",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "| SRFlow | 27.09 | 0.76 | 0.120 | 49.96 | 5.14 |",
            "location": "Table 2: Results for 4x SR of general images on DIV2K",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
    ],
    "math_or_logic_trace": (
        "Table 2, direction arrows in header: PSNR up, SSIM up, LPIPS down, LR-PSNR up, sigma up. "
        "PSNR ranking: RRDB 29.44 > EDSR 28.98 > SRDiff 27.41 > SRFlow 27.09 > Bicubic 26.70 > RankSRGAN 26.55 > ESRGAN 26.22, so SRDiff is 3rd, not better than the previous methods; gaps to RRDB/EDSR are 29.44-27.41=2.03 dB and 28.98-27.41=1.57 dB. "
        "SSIM ranking: RRDB 0.84 > EDSR 0.83 > SRDiff 0.79, gaps 0.05 and 0.04, again 3rd. "
        "LR-PSNR ranking: SRDiff 55.21 > EDSR 54.89, so SRDiff is 1st on this one named metric. "
        "Hence among the three named metrics (PSNR, SSIM, LR-PSNR) SRDiff is best overall on only 1 of 3, contradicting 'better ... for most evaluation metrics (PSNR, SSIM and LR-PSNR)'. "
        "LPIPS (lower better): SRFlow 0.120 < ESRGAN 0.124 < RankSRGAN 0.128 < SRDiff 0.136, so SRDiff ranks 4th of 7 and is worse than all generative baselines; (0.136-0.120)/0.120=13.3% worse than the best value, making the unqualified 'comparable LPIPS' misleading. "
        "The defensible narrower claim is: best PSNR/SSIM among the stochastic/generative rows (SRFlow, ESRGAN, RankSRGAN) and best LR-PSNR/sigma overall."
    ),
    "verification_script": script,
    "verification_stdout": stdout,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the General SR section, Experimental Settings, and Table 2 in parsed/paper.md and cross-checked every Table 2 value against parsed/tables/table_2.json; values agree.",
        "Triaged forensics.json (9 checks run, 0 flags): no deterministic table-arithmetic, GRIM, or statcheck flags affect Table 2; the issue found is a text-versus-table claim mismatch, not arithmetic in the table cells themselves.",
        "Recomputed per-metric rankings and margins for all seven Table 2 methods (PSNR, SSIM, LPIPS with lower-better direction, LR-PSNR, sigma): SRDiff ranks 3rd on PSNR, 3rd on SSIM, 4th on LPIPS, 1st on LR-PSNR and 1st on sigma.",
        "Verified each metric named in claim C2 individually: PSNR and SSIM are exceeded by both RRDB and EDSR by 1.57-2.03 dB / 0.04-0.05; only LR-PSNR is best overall.",
        "Checked the LPIPS sub-claim: SRDiff 0.136 is higher (worse) than SRFlow 0.120, ESRGAN 0.124 and RankSRGAN 0.128.",
        "Ran a standalone Python verification script with Table 2 numbers hardcoded (no local file reads) confirming all rankings and gaps above.",
        "Checked the DIV2K evaluation protocol text (800 DIV2K + 2650 Flickr2K training images, 100 DIV2K validation images, official pretrained baselines except RRDB retrained with L1) and found no within-paper evidence that the table cells themselves are miscomputed; the flaw is confined to how the General SR conclusion describes them.",
    ],
}

out = root / "analysis" / "pkt_94177d272f80_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out}")
print(stdout)
