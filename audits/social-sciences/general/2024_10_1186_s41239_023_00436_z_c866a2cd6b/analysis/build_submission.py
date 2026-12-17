import json, subprocess, sys
PY="/home/epsilon/Desktop/auto-peer-review/.venv/bin/python"
def run(path):
    r=subprocess.run([PY,path],capture_output=True,text=True)
    assert r.returncode==0, r.stderr
    return open(path).read(), r.stdout.strip("\n")
s1,o1=run("analysis/verify_t1.py"); s2,o2=run("analysis/verify_t2.py")

def anchor(quote, location):
    return {"exact_quote":quote,"location":location,"source_kind":"text","file_path":None}

ticket1={
 "violation_type":"other",
 "severity":"medium",
 "title":"Reviews not reporting inter-rater checks are counted two incompatible ways (51.5% vs 43.9%)",
 "headline":"The paper gives two different counts for reviews that do not report inter-rater checks: 51.5% in one place and 43.9% in another.",
 "impact_tier":"major",
 "claim_ids":["C3"],
 "direction":"weakens",
 "anchors":[
   anchor("report anything about inter-rater reliability or how screening and coding decisions were","Findings: AIHEd evidence synthesis quality"),
   anchor("noted here, however, that less than half of the reviews in this corpus (43.9%, n = 29) did","Discussion: collaboration and inter-rater agreement paragraph"),
   anchor("not report any inter-rater agreement processes, which, although this is better than what","Discussion: collaboration and inter-rater agreement paragraph"),
 ],
 "summary":"In the quality-assessment findings, 51.5% of the 66 reviews (34 reviews) are said to have not reported anything about inter-rater reliability or how screening and coding decisions were decided. In the Discussion, the same shortcoming is described as affecting less than half of the reviews, 43.9% (n = 29), and this lower figure is used to claim the field is doing better than previous umbrella reviews. Both statements use plain-language descriptions of not reporting inter-rater processes for the same 66 reviews, yet they differ by 5 reviews (7.6 percentage points) and put the share on opposite sides of half. A reader cannot tell which count is correct, and the 'less than half / better than before' claim cannot stand alongside the findings figure. The paper never explains that two different coding questions were used.",
 "math_or_logic_trace":"Same denominator N=66. Findings: 51.5% x 66 = 34 reviews not reporting inter-rater reliability (34/66 = 51.5152%, over half). Discussion: n=29 not reporting inter-rater agreement processes (29/66 = 43.9394% -> 43.9%, less than half). Gap = 34-29 = 5 reviews = 7.58pp. The Discussion additionally draws a comparative conclusion ('less than half... better than previous umbrella reviews') that is false if the Findings figure (over half) is the correct one.",
 "verification_script":s1,
 "verification_stdout":o1,
 "related_flag_ids":[],
}
ticket2={
 "violation_type":"identification_flaw",
 "severity":"medium",
 "title":"Skipping quality appraisal earns full marks for some review types, inflating their scores",
 "headline":"Some review types score a free point for not doing a quality appraisal, so identical behaviour earns different scores depending on review type.",
 "impact_tier":"major",
 "claim_ids":["C3"],
 "direction":"weakens",
 "anchors":[
   anchor("traditional literature, and mapping reviews, see Sutton et al., 2019) and so these were","Method: Data extraction (quality scoring)"),
   anchor("coded as ‘not applicable’ (N/A) in the coding scheme and scored 1.","Method: Data extraction (quality scoring)"),
   anchor("decided between review teams, only 24.2% provided their exact data extraction coding scheme, 45.5% did not undertake any form of quality assessment, and 34.8% did not","Findings: AIHEd evidence synthesis quality"),
   anchor("were predominantly coded as ‘high quality’ or ‘excellent quality’, with far more variability","Findings appendix discussion of quality by review type (Appendix K paragraph)"),
 ],
 "summary":"Under the scoring rules, review types said not to need a quality assessment (for example scoping, mapping and traditional literature reviews) are coded 'not applicable' and awarded the full point, while a systematic review that likewise undertakes no quality assessment scores zero on that item. The same behaviour therefore differs by a whole point out of 10 depending only on review type, which can move a review across quality-band boundaries and mechanically flatters the types granted the free point — the paper itself notes scoping reviews were predominantly coded high or excellent quality. At the same time, the findings count all 30 reviews that undertook no quality assessment (45.5%) as a concerning shortcoming, including reviews the scoring rules simultaneously reward with full marks. The headline average of 6.57 out of 10 and the quality-band percentages pool scores built on different denominators, so comparisons across review types (and the pooled mean) are distorted by an amount that grows with the number of reviews granted the free point.",
 "math_or_logic_trace":"Quality-appraisal item: Yes=1, Partly=0.5, No=0, but N/A=1. Two reviews meeting the other 9 items and undertaking no quality appraisal score 9/10 (systematic type, No=0) versus 10/10 (N/A type, scored 1): a 1.0-point gap for identical behaviour, enough to cross the medium (5-7) to high (7.5-8.5) boundary. Each free point inflates the pooled mean by 1/66 = 0.0152; the 8 scoping reviews alone would add up to 0.12 points if granted it (6.57 -> 6.45 without). The 45.5% 'did not undertake quality assessment' statistic (30/66) mixes reviews penalised with reviews rewarded for the same omission.",
 "verification_script":s2,
 "verification_stdout":o2,
 "related_flag_ids":[],
}
sub={
 "new_tickets":[ticket1,ticket2],
 "clean_audit_summary":None,
 "checks_performed":[
  "GRIM check of every C3 percentage against N=66: aims 92.4% (61), inclusion criteria 77.3% (51), publication years 87.9% (58), exact search string 68.2% (45), some search words only 25.8% (17), one-to-two databases 31.8% (21), no inter-rater report 51.5% (34), exact coding scheme 24.2% (16), no quality assessment 45.5% (30), no limitations reflection 34.8% (23), and 65% critically low to medium (43/66 = 65.2%) — all are the unique counts rounding to the reported values, so no GRIM failures.",
  "GRIM check of the mean quality score 6.57/10: with item scores in 0.5 steps the total must be a multiple of 0.5; the unique feasible total is 433.5 (433.5/66 = 6.568 -> 6.57), so the mean is arithmetically possible.",
  "Joint feasibility of mean 6.57 with 65% scoring critically low to medium (43 reviews at most 7, 23 at least 7.5): feasible (e.g. lower group averaging about 5.8 and upper group about 8.6 sums to 433.5), so no contradiction there.",
  "Bounds check of the mean against reported item marginals: the sum of reported full-pass fractions for the nine described items is 5.86/10 (lower bound) and an optimistic upper bound allowing every remaining item to score partly is about 8.25/10; 6.57 lies inside, so the mean cannot be refuted from the reported percentages. Table 4 and Figure 6 are images that were not extracted as data tables and the supplementary quality appendix is not in the workspace, so the full score distribution could not be re-tabulated.",
  "Cross-checked every inter-rater reliability statement in Findings and Discussion and found the incompatible 51.5% (34 reviews) versus 43.9% (n=29) counts reported as Ticket 1.",
  "Examined the quality scoring rules in Method: Data extraction against the findings narrative and found the not-applicable-equals-full-marks distortion reported as Ticket 2.",
  "Triaged all six deterministic forensics flags: the five table percentage-sum flags concern country, focus, benefit, challenge and gap tables where subset or multiple-mention counting explains sums above or below 100% (outside this packet's quality-claims scope), and the sample-size-drift flag (275 to 12) mixes a count cited from earlier literature with a count of conference papers, not an analysis sample — all dismissed as false positives for this scope.",
  "Confirmed no replication files are present in the workspace, so verification relied on standalone recomputation from the numbers printed in the paper."
 ],
}
open("analysis/pkt_9ed60723bb1d_submission.json","w").write(json.dumps(sub,indent=2,ensure_ascii=False))
print("written")
