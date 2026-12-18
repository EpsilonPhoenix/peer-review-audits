import json, pathlib, subprocess, sys

root = pathlib.Path("/tmp/apr-swarm-work/paper_b17ab07d25c2/data/papers/arxiv_1905_13260_83c4ef61bf")
paper = (root / "parsed/paper.md").read_text()

def script(name):
    p = root / "analysis" / name
    txt = p.read_text()
    assert "open(" not in txt and "read_text" not in txt and "parsed/" not in txt, name
    out = subprocess.check_output([sys.executable, str(p)], text=True)
    return txt, out

s1, o1 = script("verify_s1.py")
s2, o2 = script("verify_s2.py")
s3, o3 = script("verify_s3.py")
s4, o4 = script("verify_s4.py")

def anchor(quote, location, kind="text"):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Headline ImageNet and Celeb gains do not match the tables",
        "headline": "The paper's headline gains do not match the numbers in its own tables.",
        "impact_tier": "major",
        "claim_ids": ["C1", "C2"],
        "direction": "weakens",
        "summary": "The text says that at the final 1000-class step the new method beats EEIL and iCaRL by 18.5 and 26.5 points, and on average over the ten steps by 11.1 and 19.7 points. Table 1 itself gives final scores of 73.2, 52.0 and 44.0, which are gaps of 21.2 and 29.2, not 18.5 and 26.5. The ten-step averages from Table 1 are 84.01 for the new method, 72.18 for EEIL and 63.70 for iCaRL, so the average gaps are 11.83 and 20.31 points, not 11.1 and 19.7. The abstract repeats the 11.1 figure without saying it is an average over steps. On Celeb-10000 the final gap of 22.42 points does match the quoted 22.4, but the average gap is 13.27 points, which rounds to 13.3 rather than the quoted 13.2. Table entries rounded to one decimal cannot explain a 2.7-point final-step mismatch, so the central quantified claims cannot be reproduced from the paper's own tables.",
        "anchors": [
            anchor(r"Regarding the final incremental classifier on all classes, our BiC method outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 18.5% and 26.5% respectively.", "Comparison on Large Datasets"),
            anchor(r"On average over 10 incremental batches, BiC outperforms EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl} by 11.1% and 19.7% respectively.", "Comparison on Large Datasets"),
            anchor("outperforming the state-of-the-art algorithms by 11.1% and 13.2% respectively.", "Abstract"),
            anchor(r"| EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |", "Table 1, EEIL row", "table"),
            anchor(r"| iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |", "Table 1, iCaRL row", "table"),
            anchor(r"| BiC(Ours) | {94.1} | {92.5} | 89.6 | 89.1 | 85.7 | 83.2 | 80.2 | 77.5 | 75.0 | 73.2 |", "Table 1, BiC row", "table"),
            anchor("At the last incremental step, BiC outperforms iCaRL by 22.4%. The average gain over 10 incremental batches is 13.2%.", "Comparison on Large Datasets, Celeb-10000 paragraph"),
            anchor(r"| BiC(Ours) | 95.90 | 96.65 | 96.68 | 96.16 | 95.43 | 94.45 | 93.35 | 91.90 | 90.18 | 87.98 |", "Table 2, BiC row", "table"),
            anchor(r"| iCaRL \cite{rebuffi2016icarl} | 94.31 | 94.26 | 91.09 | 86.88 | 81.06 | 77.45 | 75.29 | 71.34 | 68.78 | 65.56 |", "Table 2, iCaRL row", "table"),
        ],
        "math_or_logic_trace": "Final ImageNet gaps from Table 1: 73.2-52.0=21.2 (claimed 18.5, difference 2.7) and 73.2-44.0=29.2 (claimed 26.5, difference 2.7). Ten-step means from Table 1: BiC 840.1/10=84.01, EEIL 721.8/10=72.18, iCaRL 637.0/10=63.70, giving average gaps 11.83 (claimed 11.1) and 20.31 (claimed 19.7). Celeb: final 87.98-65.56=22.42 (matches 22.4); average gap 93.868-80.602=13.266, i.e. 13.3 to one decimal, not 13.2.",
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "citation_misrepresentation",
        "severity": "high",
        "title": "Rival ImageNet scores read from old charts are treated as exact matched results",
        "headline": "The main ImageNet rivals were not rerun, yet the wins over them are quoted to a tenth of a point.",
        "impact_tier": "major",
        "claim_ids": ["C1", "C5"],
        "direction": "weakens",
        "summary": "Table 1 admits that the LwF, iCaRL and EEIL scores on ImageNet-1000 were estimated from figures in the original papers, rather than measured in reruns under the authors' setup. Nevertheless the text presents gains over EEIL and iCaRL to one decimal place, and the Implementation Details section says the comparison used the same networks, the same number of exemplars and the same class-splitting protocol, without explaining how chart-read values were checked against those conditions, what measurement was read from each chart, what the quoted score (the authors' own runs are described as top-5) means for the rivals, or how large the reading error is. The paper also notes that EEIL used extra picture adjustments that the new method did not, so the procedures were not identical. Consistent with coarse chart reading, 29 of the 30 rival values in Table 1 are exact multiples of 0.5 points, while the new method's own values mostly are not. The size of the ImageNet win therefore cannot be verified to the precision stated, even though the gap is large.",
        "anchors": [
            anchor("Note that the numbers for LwF, iCaRL and EEIL on ImageNet-1000 are estimated from the figures in the original papers.", "Table 1 caption", "table"),
            anchor(r"For a fair comparison with iCaRL \cite{rebuffi2016icarl} and EEIL \cite{Castro_2018_ECCV}, we use the same networks, keep the same number of exemplars and follow the same protocols of splitting classes into incremental batches.", "Implementation Details"),
            anchor("In contrast, BiC only applies random cropping and horizontal flipping.", "Comparison on Large Datasets, paragraph on EEIL data augmentation"),
            anchor(r"\%The Top-5 accuracy is reported.", "Implementation Details, ImageNet-1000 and Celeb-10000 settings"),
            anchor(r"| EEIL \cite{Castro_2018_ECCV} | 95.0 | 95.5 | 86.0 | 77.5 | 71.0 | 68.0 | 62.0 | 59.8 | 55.0 | 52.0 |", "Table 1, EEIL row", "table"),
            anchor(r"| iCaRL \cite{rebuffi2016icarl} | 90.0 | 83.0 | 77.5 | 70.5 | 63.0 | 57.5 | 53.5 | 50.0 | 48.0 | 44.0 |", "Table 1, iCaRL row", "table"),
        ],
        "math_or_logic_trace": "Counting Table 1 rows: LwF 10/10, iCaRL 10/10 and EEIL 9/10 rival values are exact multiples of 0.5 points (29/30 combined), versus 3/10 for the authors' own BiC row. Rounding a chart reading to the nearest 0.5 point leaves up to 0.25 points of uncertainty per value before any axis-reading error, yet final and average gains are quoted to 0.1 points (18.5, 26.5, 11.1, 19.7) with no digitisation method or error bound. The caption source (figures in original papers) contradicts treating these as exact reruns under the stated same-network, same-exemplar, same-protocol conditions, especially since EEIL's extra augmentation is acknowledged to differ.",
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Scaling claim depends on an undefined yardstick and untabulated small-scale scores",
        "headline": "Whether the new method scales more consistently depends on the yardstick, and its small-scale scores are never tabulated.",
        "impact_tier": "minor",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": "The paper says the new method falls only 10.5 and 16.0 points behind a model trained on all data on ImageNet-100 and ImageNet-1000, while EEIL falls 15.1 and 37.2 points and iCaRL falls 31.1 and 45.2 points, and concludes the new method is much more consistent as scale grows. In absolute points that is true: the shortfall grows by 5.5 points for the new method versus 22.1 for EEIL and 14.1 for iCaRL. In relative terms, however, iCaRL's shortfall grows by 45.3 percent, less than the new method's 52.4 percent, and the introduction's own figure caption describes iCaRL as having a similar relative increase of 50 percent. The paper never defines which yardstick its consistency claim uses. In addition, the ImageNet-100 final scores and all-data upper-bound score behind the 10.5, 15.1 and 31.1 figures appear only in a figure, not in Table 1 or Table 2, so the small-scale half of the scaling claim cannot be recomputed from the tabulated data. The 1000-class half is at least internally consistent, because all three quoted shortfalls imply the same 89.2 upper bound when added to the Table 1 final scores.",
        "anchors": [
            anchor("Compared to the upper bound, our BiC method degrades 10.5% and 16.0% on ImageNet-100 and ImageNet-1000 respectively.", "Comparison between Different Scales"),
            anchor(r"However, EEIL \cite{Castro_2018_ECCV} degrades 15.1% and 37.2% and iCaRL \cite{rebuffi2016icarl} degrades 31.1% and 45.2%.", "Comparison between Different Scales"),
            anchor(r"Compared with EEIL \cite{Castro_2018_ECCV} and iCaRL \cite{rebuffi2016icarl}, which have more performance degradation from the small scale to large scale, our BiC method is much more consistent.", "Comparison between Different Scales"),
            anchor("Although iCaRL has similar relative degratation with our method (increase by 50% from ImageNet-100 to ImageNet-1000), it performs poorly across the scales.", "Introduction, degradation figure caption", "footnote"),
            anchor(r"The incremental learning results on Imagenet-100 and ImageNet-1000 are shown in Fig. \ref{figimagenet}.", "Comparison between Different Scales"),
        ],
        "math_or_logic_trace": "Absolute growth of shortfall from 100 to 1000 classes: BiC 16.0-10.5=5.5 points (+52.4% relative), EEIL 37.2-15.1=22.1 (+146.4%), iCaRL 45.2-31.1=14.1 (+45.3%). So the new method is most consistent in absolute points but not in relative growth versus iCaRL. Implied 1000-class upper bound: 73.2+16.0=52.0+37.2=44.0+45.2=89.2 for all three, which checks out; no corresponding ImageNet-100 finals or upper bound are tabulated in Tables 1-2 to check the 100-class values.",
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Balanced validation set and matched exemplar budget cannot be reproduced as described",
        "headline": "As described, the validation sets cannot be balanced and the new method trains on fewer stored examples than rivals.",
        "impact_tier": "minor",
        "claim_ids": ["C1", "C2"],
        "direction": "weakens",
        "summary": "The paper states that the small held-out sets used to fit the two correction numbers are balanced between old and new classes, with the same number of examples per class. Under the only split ratios stated, that cannot happen by a simple proportional split: at the final ImageNet-1000 step there are 900 old classes sharing 20,000 stored examples, so a 9-to-1 split gives about 2.22 held-out examples per old class, whereas holding out 10 percent of the roughly 1,281 training pictures per new class gives about 128.12 per new class, about 58 times as many. On Celeb-10000 the same calculation gives 1.11 held-out examples per old class at the final step versus 5.86 per new class. Balance could instead be achieved by discarding most new-class held-out examples to match the old-class count, but no such rule or resulting count is stated. Separately, the new method reserves 10 percent of stored old examples on ImageNet-1000 and 20 percent on Celeb-10000 for fitting the correction, so it trains its main network on 18,000 and 40,000 stored examples respectively, even though the table captions describe the exemplar amounts as the same. That reserve disadvantages the new method rather than inflating its scores, so this is a minor reproducibility problem, not an explanation of the large gaps.",
        "anchors": [
            anchor(r"Note that $val_{old}$ and $val_{new}$ are balanced.", "Validation Set"),
            anchor("For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.", "Datasets"),
            anchor("We change the split ratio to 4:1 on Celeb-10000, allowing at least one validation image kept per person.", "Datasets"),
            anchor("1000 classes are split into 10 incremental batches. 20,000 samples are stored as exemplars.", "Datasets, ImageNet-1000 paragraph"),
            anchor("includes 1,281,167 images for training and 50,000 images for validation.", "Datasets, ImageNet-1000 paragraph"),
            anchor("there are 293,052 images for training and 141,984 images for validation.", "Datasets, Celeb-10000 paragraph"),
            anchor("50,000 samples are stored as exemplars.", "Datasets, Celeb-10000 paragraph"),
            anchor(r"iCaRL \cite{rebuffi2016icarl}, EEIL \cite{Castro_2018_ECCV} and our BiC method use the same amount of exemplars from the old classes.", "Table 1 caption", "table"),
        ],
        "math_or_logic_trace": "ImageNet final step (900 old classes): held-out per old class = 20000/900*0.10 = 2.22; held-out per new class under a 10% split of new training images = (1281167/1000)*0.10 = 128.12; ratio 57.7, not 1. Stage-1 old exemplars used = 0.9*20000 = 18000. Celeb final step (9000 old classes): held-out per old class = 50000/9000*0.20 = 1.11; per new class = (293052/10000)*0.20 = 5.86; ratio 5.27. Stage-1 old exemplars used = 0.8*50000 = 40000. Balanced per-class held-out sets would require an unstated down-sampling of new-class held-out data to about 2.22 (ImageNet) or 1.11 (Celeb) examples per class.",
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed Table 1 final-step gaps (73.2-52.0 and 73.2-44.0) and ten-step means for BiC, EEIL and iCaRL, and compared them with every final and average gain quoted in the abstract, introduction, large-dataset section and conclusion.",
        "Recomputed Table 2 final-step gap (87.98-65.56) and ten-step means for BiC and iCaRL on Celeb-10000 and compared them with the quoted 22.4 final and 13.2 average gains.",
        "Checked the stated first-steps patterns in Table 1 (new method below EEIL and above iCaRL in the first two increments, EEIL higher at step 2 than step 1) and in Table 2 (first two Celeb gaps below 3 points).",
        "Counted exact multiples of 0.5 points in each Table 1 row to assess the precision implied by chart-estimated rival scores versus the authors' own scores.",
        "Recomputed the ImageNet-100 to ImageNet-1000 scaling shortfalls in both absolute points and relative percent for BiC, EEIL and iCaRL, and checked the implied 1000-class upper bound (89.2) against Table 1 final scores; confirmed no ImageNet-100 finals or upper bound are tabulated.",
        "Recomputed per-class held-out counts and stage-1 exemplar use at the final ImageNet-1000 step (900 old classes, 20000 exemplars, 9:1) and Celeb-10000 step (9000 old classes, 50000 exemplars, 4:1) from the dataset totals in the Datasets section.",
        "Triaged forensics.json: it reports 0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng and matrix_sem, so there were no deterministic flags to confirm or dismiss; all tickets above come from independent recomputation and internal-consistency checks within the assigned large-scale scope.",
        "Ran each standalone verification script (hard-coded table and dataset values only, no local file reads) and captured its stdout for the submission record.",
    ],
}

for t in tickets:
    for a in t["anchors"]:
        assert a["exact_quote"] in paper

out = root / "analysis/pkt_100e5c10b714_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out} with {len(tickets)} tickets")
