import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_19015b4873f3/data/papers/10_1186_s40537_021_00516_9_4438100f04")
analysis = root / "analysis"

def script_and_stdout(name):
    p = analysis / name
    code = p.read_text(encoding="utf-8")
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True).stdout.strip()
    return code, out

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

s1, o1 = script_and_stdout("check_range.py")
s2, o2 = script_and_stdout("check_trend.py")
s3, o3 = script_and_stdout("check_margins.py")
s4, o4 = script_and_stdout("check_ktuning.py")

tickets = [
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Abstract claims testing up to 20% missing data, but no 20% test appears",
        "headline": "The summary promises tests up to 20% missing data that the results never show",
        "impact_tier": "minor",
        "claim_ids": ["C1", "C5"],
        "direction": "weakens",
        "summary": "The abstract says evaluation used induced missing values at rates from 5% to 20%. The experiment text and both results tables only report 5%, 10% and 15%. There is no 20% row or result anywhere in Tables 4 or 5, so a reader cannot check performance at the highest rate the abstract advertises. This does not change the 5-15% comparisons, but it overstates what was actually tested.",
        "anchors": [
            anchor("data with induced missing values at missingness rate of 5% to 20%.", "Abstract"),
            anchor("missing to 5%, 10% and 15% across all observations.", "Experimental evaluation on machine learning methods"),
            anchor("Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset", "Table 4", "table"),
            anchor("Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset", "Table 5", "table"),
        ],
        "math_or_logic_trace": "Abstract range is 5% to 20%. The tested rows transcribed from Table 4 (Iris) and Table 5 (ID fan) are {5, 10, 15} in both tables, and the experimental text states the same three rates. Max tested = 15%, and 20 is not in the tested set. The standalone script hard-codes the abstract range and the table rates and prints the missing rate as [20].",
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Iris error falls sharply as more values are made missing",
        "headline": "Putting more data missing makes the Iris filling-in look far more accurate, which needs an explanation the paper never gives",
        "impact_tier": "major",
        "claim_ids": ["C2", "C4", "C5"],
        "direction": "weakens",
        "summary": "In Table 4, Iris error (lower is better) drops from 0.6693 at 5% missing to 0.1932 at 15% for the neighbouring-values method, a 71.13% fall, and from 0.6486 to 0.2578 for the random-forest method, a 60.25% fall. In Table 5 the neighbouring-values error also improves by 29.16% as missingness triples, while the random-forest error jumps 57.21% between 10% and 15%. The paper discusses only which method wins inside each row and never explains why harder tasks should look easier. That pattern points to each rate using a different set of hidden values, some easier or harder by chance, so the Iris winner flip between 5% and higher rates cannot safely be read as a real method effect.",
        "anchors": [
            anchor("Table 4 RMSE of KNN and RF imputation at different ratios on the Iris dataset", "Table 4", "table"),
            anchor("Table 5 RMSE of KNN and RF imputation at different ratios on the ID fan dataset", "Table 5", "table"),
            anchor("performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.", "Experimental evaluation on machine learning methods, discussion of Table 4"),
            anchor("missing to 5%, 10% and 15% across all observations. RMSE performance measure was", "Experimental evaluation on machine learning methods"),
        ],
        "math_or_logic_trace": "Percent change = (later - earlier) / earlier * 100, computed from the Table 4 and Table 5 values hard-coded in the script. Iris KNN: 5%->10% -64.41%, 10%->15% -18.89%, 5%->15% -71.13%. Iris RF: -55.91%, -9.86%, -60.25%. ID fan KNN: -24.68%, -5.95%, -29.16%. ID fan RF: -24.23%, +57.21%, +19.13%. Tripling the amount hidden should not systematically make the same filling-in task much easier; the script prints these exact changes so the reader can verify the trend without any paper files.",
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "One result per setting, with no repeat spread, cannot support firm winner or dataset conclusions",
        "headline": "Each winner is called from a single fill-in run, so small or lucky differences can look decisive",
        "impact_tier": "major",
        "claim_ids": ["C2", "C3", "C4"],
        "direction": "weakens",
        "summary": "Tables 4 and 5 give exactly one error score for each method, dataset and missing rate: 12 scores in total, with no repeated runs, spread, or statistical comparison. Both the choice of hidden values and the random-forest method involve randomness, yet no seed or repeated experiments are described. That matters most on Iris at 5%, where the random forest beats the neighbouring-values method by only 0.0207 (3.09%), based on about 15 hidden entries pooled across the two Iris columns at that rate. The authors then generalise to data dependence and no clear overall winner, but from single runs a flip like the Iris 5% one could easily be luck rather than a property of the methods or the data type.",
        "anchors": [
            anchor("150 instances with no missing values.", "Experimental evaluation on machine learning methods"),
            anchor("The missForest ran for three iterations and stopped.", "Experimental evaluation on machine learning methods"),
            anchor("performed better than the RF imputation on the Iris dataset at 10% and 15% missingness ratios. While the RF performed better than the KNN at 5% on the Iris dataset.", "Experimental evaluation on machine learning methods, discussion of Table 4"),
            anchor("that there is no clear indication that favours one method over the other.", "Conclusion and future work"),
        ],
        "math_or_logic_trace": "From the hard-coded Table 4 and Table 5 values, winner advantages (winner error lower than loser, as percent of loser) are: Iris 5% RF by 3.09% (gap 0.0207), Iris 10% KNN by 16.71%, Iris 15% KNN by 25.06%, ID fan 5% RF by 73.84%, 10% RF by 73.69%, 15% RF by 56.02%; tally RF 4 of 6 cells, KNN 2 of 6. Expected hidden Iris entries pooled over 2 columns are 150*2*rate/100 = 15.0 at 5%, 30.0 at 10%, 45.0 at 15%. With only one reported score per method-dataset-rate cell (2*3*2 = 12 values) and no repeat spread, the 3.09% Iris 5% margin has no uncertainty yardstick against which to judge it.",
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "multiple_comparisons",
        "severity": "medium",
        "title": "Neighbour count was picked for best accuracy in the same experiment that judges it",
        "headline": "The neighbouring-values settings were chosen by trying them for accuracy and then kept for the reported contest, with no separate tuning test described",
        "impact_tier": "major",
        "claim_ids": ["C1", "C2", "C5"],
        "direction": "weakens",
        "summary": "The neighbouring-values method was tried with 1 through 5 neighbours, the most accurate value (4 neighbours) was kept, and that chosen setting is the entry reported in Tables 4 and 5. The text does not describe choosing the neighbour count on separate data, and no results for the five tried values are shown for either dataset or rate. As described, the same hidden values used to judge accuracy also appear to have been used to pick this method's setting, giving it an advantage the random-forest method was not given in the same way. This mainly weakens the Iris comparisons where the neighbouring-values method wins at 10% and 15%; it does not explain away the random forest's large wins on the ID fan data.",
        "anchors": [
            anchor("The value of K was chosen based on experimental results starting with K = 1 and stopped at K = 5", "Experimental evaluation on machine learning methods"),
            anchor("used for the experiment which was K = 4. The Euclidean distance measure was used on", "Experimental evaluation on machine learning methods"),
            anchor("RMSE performance measure was then used to help quantify the accuracy of the estimated values compared to the actual", "Experimental evaluation on machine learning methods"),
        ],
        "math_or_logic_trace": "Candidates tried = {1,2,3,4,5}; chosen K = 4, which is in the candidate set. Tables 4 and 5 each show only one neighbouring-values result column (at the chosen K), i.e. 0 per-K error values are reported for K=1..5 for any dataset or rate, and the script prints this count together with the absence of any separately described tuning data. Selecting the best of 5 settings on the judged values and then reporting that setting's score on the same values is a selection bias that the reported tables cannot reveal or correct.",
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Compared the abstract missing-rate range (5% to 20%) with the experimental text and every row of Tables 4 and 5 (5%, 10%, 15%); verified that no 20% result is reported in either table.",
        "Recomputed percent changes in RMSE across 5%, 10% and 15% missing for both methods in Tables 4 and 5 from hard-coded transcribed values (standalone script, no local file reads).",
        "Recomputed the winner and margin in all six dataset-by-rate cells, the win tally (random forest 4 of 6 cells, neighbouring-values 2 of 6), and the expected number of masked Iris entries (150 rows x 2 columns x rate).",
        "Checked the experimental description and Tables 4-5 for repeated runs, a spread or uncertainty measure, a random seed, and separate tuning data for choosing the neighbour count; none is described there.",
        "Confirmed that the paper's row-by-row winner statements match the lower-RMSE entries in Tables 4 and 5 (no row-wise reversal was found), and checked the conclusion wording against those six cells.",
        "Reviewed the deterministic forensics summary (9 checks, 0 flags) and confirmed that no replication code or data files are provided to reproduce Tables 4-5.",
    ],
}

out_path = analysis / "pkt_8ee2aad52e41_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out_path} tickets={len(tickets)}")
for t in tickets:
    print(t["title"])
