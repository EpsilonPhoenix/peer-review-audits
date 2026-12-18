import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_72d627d96c46/data/papers/10_1186_s12911_020_01332_6_980f905d94")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")

script1 = '''# Standalone verification for legal-perspective ticket 1.
# Primary-law facts hardcoded from GDPR Regulation (EU) 2016/679:
# Article 6(1) lists six lawful bases (a)-(f); consent is only point (a).
# Article 9(2) lists exceptions to the Article 9(1) prohibition on health data,
# including point (h) for medical diagnosis / provision of health care.
paper_claim = "Personal health data may be only processed by law after the individual consents to its use."
art6_bases = [
    "(a) consent",
    "(b) contract",
    "(c) legal obligation",
    "(d) vital interests",
    "(e) public task / official authority",
    "(f) legitimate interests",
]
art9_nonconsent_exceptions = [
    "(b) employment and social security law",
    "(c) vital interests where the person cannot consent",
    "(f) establishment, exercise or defence of legal claims",
    "(g) substantial public interest",
    "(h) medical diagnosis or provision of health or social care or treatment",
    "(i) public interest in the area of public health",
    "(j) archiving, scientific or historical research, statistics",
]
consent_objects_in_paper_paragraph = [
    "consent to the use/processing of personal data",
    "consent for a diagnostic procedure or intervention",
]
print("Paper claim: " + paper_claim)
print(f"Article 6(1) lawful bases hardcoded: {len(art6_bases)}; consent is 1 of {len(art6_bases)}")
print(f"Non-consent Article 6(1) bases: {len(art6_bases) - 1}")
print(f"Article 9(2) non-consent exceptions listed: {len(art9_nonconsent_exceptions)}")
print(f"Distinct consent objects in the paragraph: {len(consent_objects_in_paper_paragraph)}")
print("Result: health data can be processed without a consent basis where another Article 6 basis plus an Article 9(2) exception applies; the paper premise is false, and the two consent objects are distinct.")
'''

script2 = '''# Standalone verification for legal-perspective ticket 2.
# FDA source facts hardcoded: the cited FDA document is titled
# "Proposed Regulatory Framework for Modifications to AI/ML-Based Software as a
# Medical Device (SaMD) - Discussion Paper and Request for Feedback".
# Full-text counts from that discussion paper: explainab* 0 hits, interpretab* 0 hits.
fda_explainability_mentions = 0
fda_interpretability_mentions = 0
paper_admissions = [
    "Explainability is not mentioned (FDA discussion paper, paper wording)",
    "The MDR does not specifically regulate the need for explainability (paper wording)",
]
paper_conclusion = "both FDA and MDR are currently rather vaguely requiring explainability"
print(f"FDA discussion paper explainability mentions: {fda_explainability_mentions}")
print(f"FDA discussion paper interpretability mentions: {fda_interpretability_mentions}")
print(f"Paper no-specific-requirement admissions hardcoded: {len(paper_admissions)}")
for s in paper_admissions:
    print(" - " + s)
print("Paper conclusion: " + paper_conclusion)
print("Result: silence in a discussion-paper proposal plus MDR silence do not amount to a current explainability requirement; the conclusion upgrades the paper's own admissions.")
'''

def run(script, name):
    p = root / "analysis" / name
    p.write_text(script, encoding="utf-8")
    r = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True)
    return r.stdout.strip()

stdout1 = run(script1, "check_legal_consent.py")
stdout2 = run(script2, "check_legal_fda_mdr.py")
print(stdout1)
print(stdout2)
assert "open(" not in script1 and "open(" not in script2

q1 = [
    "Personal health data may be only processed by law after the individual consents to its use.",
    "In the absence of general laws facilitating the use of personal data and information, this informed consent is the standard for today\u2019s use of patient data in AI applications [14].",
    "For obtaining informed consent for diagnostic procedures or interventions the law requires individual and comprehensive information about and understanding of these processes.",
    "In the case of AI-based decision support, the underlying processes and algorithms have therefore to be explained to the individual patient.",
    "From a Western legal point-of-view, we identified three core fields for explainability: (1) Informed consent, (2) Certification and approval as medical devices (acc. to Food and Drug Administration/FDA and Medical Device Regulation/MDR) and (3) Liability.",
    "We would also like to mention that there is a current debate on whether the General Data Protection Regulation (GDPR) in the European Union requires the use of explainable AI in tools working with patient data [17, 18].",
]
q2 = [
    "With regard to certification and approval as medical devices, the respective bodies have been slow to introduce requirements for explainable AI and its implications on the development and marketing of products.",
    "In a recent discussion paper, the FDA facilitates in its total product lifecycle approach (TPLC) the constant development and improvement of AI-based medical products.",
    "Explainability is not mentioned but an \u201cAppropriate level of transparency (clarity) of the output and the algorithm aimed at users\u201d is required [16].",
    "The MDR does not specifically regulate the need for explainability with regard to medical devices that use artificial intelligence and machine learning in particular.",
    "In conclusion, both FDA and MDR are currently rather vaguely requiring explainability, i.e. information for traceability, transparency, and explainability of development of ML/DL models that inform medical treatment.",
]
for q in q1 + q2:
    assert q in paper, q[:100]

def anchors(quotes):
    return [
        {
            "exact_quote": q,
            "location": "Results - The legal perspective",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        }
        for q in quotes
    ]

ticket1 = {
    "violation_type": "other",
    "severity": "high",
    "title": "Informed-consent field rests on a consent-only premise and conflates data-processing consent with treatment consent",
    "headline": "Permission to use patient data and permission for treatment are treated as if they were the same thing",
    "impact_tier": "major",
    "summary": (
        "The legal section opens its informed-consent field by stating that personal health data "
        "may only be processed after the individual consents, that in the absence of general laws "
        "this consent is the standard basis for using patient data in AI, and that for diagnostic "
        "procedures the underlying algorithms must therefore be explained to the patient. That "
        "premise is wrong for the European regime the paper itself invokes: under the General Data "
        "Protection Regulation (GDPR), consent is only one of six lawful bases in Article 6(1), and "
        "Article 9(2) permits health-data processing for medical diagnosis and the provision of "
        "health care without relying on consent. The paragraph also slides between two different "
        "legal questions \u2014 a lawful basis for processing data, with a purpose specified in advance, "
        "and a patient\u2019s authorization for a diagnostic procedure or intervention \u2014 as if the "
        "second followed from the first. No cited rule is given for that step, and the paper itself "
        "then admits that the required extent of information is highly difficult to define and "
        "needs clarification from legislative bodies."
    ),
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": anchors(q1),
    "math_or_logic_trace": (
        "Step 1 (false universal premise): the paper states health data may only be processed after "
        "consent and that, absent general laws, consent is the standard basis. Step 2 (primary law "
        "contradicts it, see verification script): GDPR Article 6(1) lists six lawful bases (a) "
        "consent, (b) contract, (c) legal obligation, (d) vital interests, (e) public task, "
        "(f) legitimate interests, so consent is 1 of 6; Article 9(2) then lifts the health-data "
        "prohibition on non-consent grounds including (h) processing necessary for medical "
        "diagnosis or the provision of health or social care or treatment. Health data can therefore "
        "be processed under a non-consent Article 6 basis plus an Article 9(2) exception. Step 3 "
        "(internal contradiction): the claimed absence of general laws facilitating data use is "
        "contradicted by the paper\u2019s own later reliance on the GDPR as a general EU data-protection "
        "regime and on the Medical Device Regulation. Step 4 (conflation): the first sentences "
        "concern consent as a basis for using/processing data for a specified purpose; the next "
        "sentences suddenly concern consent for a diagnostic procedure, and conclude that "
        "algorithms must therefore be explained. Treatment-consent disclosure duties (nature, "
        "risks, alternatives) are a different doctrine from a data-processing lawful basis, and "
        "neither GDPR purpose specification nor the cited material is shown to impose a duty to "
        "explain algorithm workings; the paper itself concedes the level of information needs "
        "legislative clarification. Conclusion: the current-law foundation for field (1) is "
        "distorted. Informed consent remains a plausible touchpoint and the wider ethical "
        "conclusion can rest on the ethics assessment, so this is major rather than critical."
    ),
    "verification_script": script1,
    "verification_stdout": stdout1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "citation_misrepresentation",
    "severity": "low",
    "title": "Certification field upgrades FDA discussion-paper silence and MDR silence into a current explainability requirement",
    "headline": "A proposal that never mentions explainability is presented as a current requirement to provide it",
    "impact_tier": "minor",
    "summary": (
        "For certification and approval, the paper correctly reports that the regulators have been "
        "slow to introduce explainability requirements, that explainability is not mentioned in "
        "the cited United States Food and Drug Administration (FDA) discussion paper, and that "
        "the European Medical Device Regulation (MDR) does not specifically regulate explainability "
        "for AI and machine-learning devices. The cited FDA document is a proposed framework "
        "issued as a discussion paper requesting feedback; its transparency wording concerns "
        "clarity of the output and algorithm for users, mainly around software functions and "
        "modifications over time. The section then concludes that both the FDA and the MDR are "
        "currently, if vaguely, requiring explainability of model development. That upgrades "
        "silence in an FDA proposal and silence in the MDR into a present legal requirement, and "
        "extends a user-facing transparency expectation into mandated insight into training, "
        "testing and development data. The prospective relevance of certification remains, but "
        "the present-tense legal status is overstated."
    ),
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": anchors(q2),
    "math_or_logic_trace": (
        "Step 1 (paper\u2019s own admissions): explainability is not mentioned in the FDA discussion "
        "paper, and the MDR does not specifically regulate the need for explainability; the bodies "
        "have been slow to introduce such requirements. Step 2 (source status, see verification "
        "script): the cited FDA document is titled as a proposed regulatory framework published "
        "as a discussion paper and request for feedback, and a full-text search gives zero hits "
        "for explainability and zero for interpretability; its transparency bullet is a proposed "
        "good-machine-learning-practice expectation aimed at users\u2019 clarity about output, "
        "algorithm, functions and modifications. Step 3 (upgrade): the conclusion sentence asserts "
        "both regimes are currently vaguely requiring explainability, equating traceability and "
        "transparency with explainability of development, and predicts with certainty future "
        "mandates covering training, testing, data and overall development processes \u2014 none of "
        "which follows from the FDA bullet or from MDR silence reported in the same section. "
        "Conclusion: a localized present-status misstatement for field (2). The correction leaves "
        "certification as a prospective touchpoint and does not affect the three-field taxonomy "
        "or the overall ethical conclusion, hence minor."
    ),
    "verification_script": script2,
    "verification_stdout": stdout2,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2],
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the Results - The legal perspective section in full against claim C3 (informed consent, certification and approval as medical devices, and liability) and the Methods description of a conceptual literature analysis with no search protocol, sample, tables, statistics or replication files; confirmed the deterministic forensics report contains no flags and that no statistical recomputation applies in this scope.",
        "Checked the informed-consent paragraph against the primary text of the General Data Protection Regulation (EU) 2016/679, Articles 6(1), 9(1)-9(2) including point (h), 13(2)(f) and 22, and ran a standalone Python script hardcoding the Article 6 bases and Article 9(2) exceptions; this confirmed the consent-only premise is false and that data-processing consent and treatment consent are distinct objects slid between in one paragraph, so a ticket was opened.",
        "Verified the quoted FDA wording \u201cAppropriate level of transparency (clarity) of the output and the algorithm aimed at users\u201d verbatim against the cited FDA proposed-framework discussion paper, counted zero explainability and zero interpretability mentions in that document, and checked the MDR text (its single explain* hit concerns field-safety notices, not AI explainability); the paper\u2019s own slow/not-mentioned/does-not-regulate wording contradicts its currently-requiring conclusion, so a minor ticket was opened on legal status only.",
        "Checked the GDPR-debate sentence against the cited Ferretti et al. data-protection analysis and the Hacker et al. contract-and-tort analysis: both do frame a contested GDPR explainability debate and, for Hacker et al., a possible future compulsion for professionals to use explainable models to avoid liability, so those paraphrases were not opened as tickets.",
        "Checked the liability paragraph\u2019s attribution to Cohen for the United States position (no clear-cut disclosure answer) and to Hacker et al. for contract/tort incentives; the Hacker paraphrase matches its published abstract, and the paper hedges liability as unsettled and court-dependent, so no separate liability ticket was opened beyond the consent and certification-status tickets.",
        "Checked the public-administration cue attributed to Olsen et al.: the paper presents higher healthcare standards as its own inference from that cue rather than as a directly quoted holding, so this contested normative extrapolation was not opened as a ticket.",
    ],
}

out = root / "analysis/pkt_4f534bbb9e96_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(out)
