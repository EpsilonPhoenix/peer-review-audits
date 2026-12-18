import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_04af916d2f43/data/papers/10_1038_s41586_023_06406_9_8f22e9358a")
def script_and_stdout(name):
    p = root/"analysis"/name
    code = p.read_text(encoding="utf-8")
    out = subprocess.check_output(["python3", str(p)], text=True).rstrip("\n")
    return code, out

def anchor(q, loc):
    return {"exact_quote": q, "location": loc, "source_kind": "text", "file_path": "parsed/paper.md"}

tickets = []

s1,o1 = script_and_stdout("check_t1.py")
tickets.append({
 "violation_type":"identification_flaw","severity":"high",
 "title":"Causal improvement claimed from observational protected-area reviews with no counterfactual estimate",
 "headline":"The paper says including local values improves outcomes, but the cited studies mainly show associations in observational reviews, not proven cause and effect.",
 "impact_tier":"major","claim_ids":["C3"],"direction":"weakens",
 "summary":"On page 5 the paper states that integrating local values makes decision-making deliver more just and sustainable outcomes, that studies have established community involvement improves management effectiveness (citing a compilation of more than 8,000 assessments, reference 50), and that recognising local values enhances win-wins (references 51 and 52). The cited evidence is observational: reference 51 is an associational meta-analysis (171 studies of 165 areas, reported as 'more likely'/'tended'), reference 50 is a descriptive compilation of management-effectiveness assessments across mixed tools, and reference 52 is a narrative systematic review that kept only 169 of 3,100 records and only studies reporting both social and ecological outcomes and a link between them. Better-funded, better-governed areas can both involve communities and score better (and successful areas may attract involvement), so confounding and reverse causation are not ruled out. The paragraph gives no effect size, uncertainty interval or counterfactual comparison for integrating values, yet uses causal verbs ('delivers', 'improves', 'enhances', 'established'). The defensible claim is association, not established improvement.",
 "anchors":[
   anchor("decision-making delivers more just and sustainable outcomes, especially when these values have been traditionally marginalized12,46.","Section 'Engaging diverse values improves decision outcomes', p.5"),
   anchor("Studies have established that community involvement improves","Section 'Engaging diverse values improves decision outcomes', p.5"),
   anchor("local empowerment and recognition of local values, especially for Indigenous communities, enhances win–wins between ecological and social","Section 'Engaging diverse values improves decision outcomes', p.5")],
 "math_or_logic_trace":"1) Design check: ref 51 abstract reports associations ('more likely to report', 'tended to be more effective'), not an experiment or quasi-experiment on values integration. 2) Ref 50 compiles >8,000 assessments analysed for >4,000 sites across diverse methodologies; no randomised assignment of community involvement. 3) Ref 52 retained 169/3,100 = 5.45% and required empirical evidence on well-being, conservation effectiveness AND their link, so the sample is conditioned on a reported link. 4) Unadjusted rates are 33/59 = 55.9% positive-both under local control vs 16/102 = 15.7% under external control (difference 40.2 points, odds ratio 6.82) - an association that funding, governance quality, threat level, region and reverse causality could produce. 5) The paper paragraph reports 0 causal effect estimates for values integration. Causal verbs therefore exceed the identification in the cited designs.",
 "verification_script":s1,"verification_stdout":o1,"related_flag_ids":[]})

s2,o2 = script_and_stdout("check_t2.py")
tickets.append({
 "violation_type":"citation_misrepresentation","severity":"high",
 "title":"Win-win wording omits the mixed, trade-off and complex outcomes dominant in the cited reviews",
 "headline":"Even the cited reviews often found mixed or harmful outcomes, which the paper's win-win wording leaves out.",
 "impact_tier":"major","claim_ids":["C3"],"direction":"weakens",
 "summary":"The page-5 paragraph presents references 50-52 as settled win-win evidence. Their own results are much more mixed. In reference 52 (Dawson et al.), only 49 of 169 cases (29.0%) were positive for both well-being and conservation overall; even under local control 26 of 59 cases (44.1%) were not positive-both. Trade-offs occurred in 29 cases and complex outcomes (some groups/species gaining, others losing) in about 30.8% - together 81 of 169 cases (47.9%) that are neither clean win-wins nor clean losses. Reference 51 likewise begins from frequent negative social impacts of protected areas and notes strict protection may be needed in some circumstances. Reference 50 reports about 40% of surveyed areas with major deficiencies (over 1,600 of over 4,000 sites) and lists community benefit programs among the weakest aspects, yet is cited for 'community involvement improves management effectiveness'. Omitting this heterogeneity turns contested, context-dependent associations into an apparently general win-win finding.",
 "anchors":[
   anchor("outcomes of protected areas (demonstrated in a meta-analysis of 171","Section 'Engaging diverse values improves decision outcomes', p.5"),
   anchor("peer-reviewed studies51 and a systematic review of 169 publications52,","Section 'Engaging diverse values improves decision outcomes', p.5"),
   anchor("management effectiveness (based on an analysis of more than 8,000","Section 'Engaging diverse values improves decision outcomes', p.5")],
 "math_or_logic_trace":"Dawson et al. counts hardcoded in the script: positive-both 49/169 = 29.0%; locally controlled not positive-both 26/59 = 44.1%; trade-offs 29/169; complex 52/169 = 30.8%; trade-off+complex = 81/169 = 47.9%. Leverington et al.: 40% of >4,000 sites = >1,600 with major deficiencies and 14% = >560 with significant deficiencies, with community benefit programs among the weakest areas. A claim that local recognition 'enhances win-wins' and involvement 'improves' effectiveness, stated without these base rates, misrepresents the balance of the cited reviews even though the local-control subgroup association (55.9% vs 15.7%) is real as an association.",
 "verification_script":s2,"verification_stdout":o2,"related_flag_ids":[]})

s3,o3 = script_and_stdout("check_t3.py")
tickets.append({
 "violation_type":"identification_flaw","severity":"high",
 "title":"Power-asymmetry mechanism asserted from selected qualitative cases with no denominator or comparison",
 "headline":"Claims that unequal power blocks good decisions come from selected conflict cases, with no comparison showing what happens without those power gaps.",
 "impact_tier":"major","claim_ids":["C4"],"direction":"weakens",
 "summary":"On page 6 the paper moves from contextual case analysis (Supplementary Information Section B nos. 16-18; protected areas, payment for ecosystem services, mining and dams) to the conclusion that studies across all continents 'have revealed' power asymmetries have important consequences, that disregarding smallholders' values in certification compromises benefits (reference 58, a palm-oil smallholder study), and that ignoring local values leaves mistrust and conflict (references 59-60). No denominator is given: the paper does not report how many cases were examined, how power was measured or coded, or any cases with power asymmetry but good outcomes, inclusive processes that failed, or comparable cases without asymmetry. Reference 60 is by design about conflicts in marine protected areas, so selecting on conflict inflates the apparent mechanism. In Methods, of the four supplementary reviews behind this paragraph (nos. 15-18), none is a comprehensive structured review: no. 15 is semi-structured expert-based, nos. 16-17 are combinations, and no. 18 is invited contributions. Selected failure cases can illustrate a plausible mechanism; they cannot establish it as the blocking cause.",
 "anchors":[
   anchor("Further evidence from contextual analysis of case studies (Supplementary Information Section B, nos. 16, 17 and 18) in protected areas,","Section 'Engaging diverse values improves decision outcomes', p.6"),
   anchor("have revealed that power asymmetries resulting in imbalanced representation of values in decisions have important consequences for","Section 'Engaging diverse values improves decision outcomes', p.6"),
   anchor("programs to not account for the barriers these stakeholders face, compromising the intended positive social and environmental benefits58","Section 'Engaging diverse values improves decision outcomes', p.6"),
   anchor("nos. 8, 18); and (5) combinations of the above (Supplementary Information Section B, nos. 1, 2, 12, 13, 16, 17, 20, 21, 26, 28). A diversity of","Methods, p.11")],
 "math_or_logic_trace":"Evidence audit hardcoded in the script: 4 case types named (protected areas, PES, mining, dams); protocols 15-18 = semi-structured(15), combination(16), combination(17), invited contributions(18), so comprehensive structured = 0/4 and invited = 1/4. Denominator reported = None; comparison cases counted in the paragraph = 0 (no 2x2 of asymmetry x outcome). Ref 60 is conflict-selected by title/design. Without variation in the proposed cause and without success/failure comparisons, 'revealed' causal mechanism language is an identification claim the case synthesis as reported cannot support; funding, tenure, enforcement and baseline conflict are uncontrolled alternative explanations.",
 "verification_script":s3,"verification_stdout":o3,"related_flag_ids":[]})

s4,o4 = script_and_stdout("check_t4.py")
tickets.append({
 "violation_type":"identification_flaw","severity":"medium",
 "title":"Chilika delisting attributed to a plural-values shift from a single uncontrolled before-and-after case",
 "headline":"Chilika's recovery is treated as proof that a broader values approach worked, but one before-and-after story cannot separate that from other restoration changes.",
 "impact_tier":"minor","claim_ids":["C4"],"direction":"weakens",
 "summary":"The paper's Chilika Lagoon account (pages 2 and 8, used in support of the outcomes/power discussion) says the wetland was delisted in 2001 after a restoration effort shifted decision-making from narrow extractive or strict-conservation framings to a plural-values perspective, and that a specific authority was created to ensure dialogue embracing many values. This is one wetland followed over 20 years (Ramsar 1981 to delisting 2001, with Montreux listing in 1993), with no comparison wetland, no control for other concurrent restoration measures, and no quantified before-and-after ecological or social series in the account - even though the same paragraph names aquaculture and development infrastructure as degradation drivers requiring separate remedies. Temporal succession in a single celebrated case cannot isolate the values/dialogue shift as the cause of delisting. Chilika illustrates the typology; it does not test it.",
 "anchors":[
   anchor("‘delisted’ as an area of concern after a successful restoration effort","Introduction/Chilika discussion, p.2"),
   anchor("shifted decision-making from a narrow focus on extractive activities,","Introduction/Chilika discussion, p.2"),
   anchor("due to ecological degradation from human actions (such as aquaculture, development infrastructure) that also harmed numerous stakeholders, including conservationists, traditional fishers, aquaculturists","Introduction/Chilika discussion, p.2"),
   anchor("Development Authority was created to implement socially legitimate","Section 'values', p.8 (Chilika revisit)")],
 "math_or_logic_trace":"Timeline arithmetic from the paper: 1993-1981 = 12 years, 2001-1993 = 8 years, 2001-1981 = 20 years compressed into one before/after narrative. Concurrent causes named in the same account = 4 (aquaculture, development infrastructure, extractive focus, strict-conservation focus). Comparison wetlands analysed = 0; quantified before/after outcome values reported in the paragraph = 0. With n=1 and multiple simultaneous interventions, the data as presented cannot separate a plural-values shift from hydrological, regulatory, funding or aquaculture-management changes, so causal attribution to values integration is unidentified. Impact is minor because Chilika is illustrative rather than the sole basis for Claim C4.",
 "verification_script":s4,"verification_stdout":o4,"related_flag_ids":[]})

submission = {
 "new_tickets": tickets,
 "checks_performed": [
   "Read the assigned section 'Engaging diverse values improves decision outcomes' (pp.5-6) in full, Figure 3 (policy-cycle diagram) and Figure 4 (pathways diagram) captions, the Chilika passages (pp.2 and 8), Methods evidence-base description (p.11), and references 46 and 50-60 in the bibliography.",
   "Triaged forensics.json: 0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt injection, seeded RNG and matrix-SEM; confirmed there are no conventional inferential tables in this section to recalculate, so audit focused on identification, citation accuracy and selective reporting.",
   "Checked Claim C3 sources: Leverington et al. 2010 abstract (over 8,000 assessments, over 4,000 sites analysed, ~40% major deficiencies, community benefit programs among weakest aspects); Oldekop et al. 2016 abstract (165 protected areas from 171 studies, associational 'more likely'/'tended' language, frequent negative impacts, strict protection caveat); Dawson et al. 2021 full text (169 retained from 3,100 conditional on reporting both outcomes and their link; 55.9% vs 15.7% positive-both association; 29.0% positive-both overall; 17.1% trade-offs; 30.8% complex outcomes). Ran standalone calculations tick1/tick2 scripts reproducing these rates.",
   "Checked Claim C4 sources and protocols: Supplementary Information Section B nos. 15-18 mapped against Methods strategies (15 semi-structured expert-based, 16-17 combinations, 18 invited contributions; 0/4 comprehensive structured); reference titles/scopes for Saadun et al. 2018 (palm-oil certification), Blundo-Canto et al. 2018 (PES livelihoods), Moore et al. 2010 (large-dam controversy) and Canovas-Molina & Garcia-Frapolli 2020 (conflicts in marine protected areas, selected on conflict). Confirmed the paragraph reports no denominator, no power measurement/coding counts and no comparison cases.",
   "Checked the Chilika Lagoon timeline as presented in the paper (Ramsar 1981, Montreux Record 1993, delisting 2001; degradation attributed also to aquaculture and development infrastructure) and computed intervals/comparison counts in tick4 script; confirmed no comparison wetland or quantified before/after series is presented in the account.",
   "Verified every exact_quote anchor character-for-character against parsed/paper.md by line-level inspection before submission, and ran all four standalone verification scripts (stdlib arithmetic only, hardcoded paper/cited-review numbers, no local file reads) capturing their stdout into the submission."
 ]
}
out = root/"analysis"/"pkt_36461380bf3c_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print(f"wrote {out} tickets={len(tickets)}")
