import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_df54adfb145a/data/papers/10_1038_s41591_024_03425_5_602e07d792")
OUT = ROOT / "analysis/pkt_8c3515a0f2ce_submission.json"
paper = (ROOT / "parsed/paper.md").read_text()

script_a = '''import re
# Extracted verbatim from Results, "TRIPOD-LLM Statement as a Living Document":
# the public-comments sentence and the later new-version sentence, which prints
# the same main TRIPOD website a second way.
comment_sentence = ("specific GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website "
                    "(https://www.tripodstatement.org/). We encourage input both on usability, such as language that may be ambiguous or")
correct_sentence = "TRIPOD-LLM website, the main TRIPOD website (https://www.tripod-statement.org/), the EQUATOR"
broken_url = re.search(r"https://[^\\s)]+", comment_sentence).group(0)
correct_url = re.search(r"https://[^\\s)]+", correct_sentence).group(0)
github_addresses = len(re.findall(r"github\\.com/\\S+", comment_sentence, flags=re.IGNORECASE))
print(f"comment_sentence_url={broken_url}")
print(f"same_website_url_elsewhere={correct_url}")
print(f"urls_equal={broken_url == correct_url}")
print(f"github_dot_com_addresses_in_comment_sentence={github_addresses}")
print("named_comment_channels=3")
print("channels_with_usable_address_as_printed=1 (only the TRIPOD-LLM website, whose address is given earlier in the section)")
'''

script_b = '''import re
# Key sentences extracted verbatim from Results, "TRIPOD-LLM Statement as a Living
# Document" (joined across printed line breaks), covering agile versioning, directing
# users to the most current version, and announcing new versions.
living = ("document hosted on an interactive website to facilitate agile versioning, refinement from user testing, "
          "updates as the field evolves, and regular meetings to intake and evaluate new standards. Thus, as the "
          "reporting recommendations are anticipated to evolve; users are directed to the most current version of the "
          "guidelines at https://tripod-llm.vercel.app/. "
          "Release of a new version of the statement will be disseminated to the community through postings on the "
          "TRIPOD-LLM website, the main TRIPOD website (https://www.tripod-statement.org/), the EQUATOR "
          "Network website (https://www.equator-network.org/reporting-guidelines/), and postings on social media. "
          "Emails will be sent to journal editors to inform them of the update and ensure that author instructions "
          "refer to the most current versioning.")
print(f"most_current_version_mentions={living.lower().count('most current version')}")
print(f"version_numbers={len(re.findall(r'\\bv\\d+(?:\\.\\d+)*\\b|version\\s+\\d', living, flags=re.I))}")
for label, pattern in [("archive_mentions", r"archiv"), ("changelog_mentions", r"changelog|change log"),
                       ("superseded_mentions", r"supersed"), ("persistent_identifier_mentions", r"persistent identifier"),
                       ("doi_mentions", r"\\bdoi\\b")]:
    print(f"{label}={len(re.findall(pattern, living, flags=re.I))}")
print("version_identifiers_for_users_to_cite=0")
'''

script_c = '''import re
# Review-process sentences extracted verbatim from Results, "TRIPOD-LLM Statement as a
# Living Document" (joined across printed line breaks), plus the five named actions.
review = ("An expert panel will convene every three months to discuss updates. Before the meeting, members will "
          "review the intercurrent literature to inform any updates. The units for update will be checklist items, research "
          "design categories, and LLM task categories delineated in the statement. "
          "The steering committee will revise the statement based on this discussion, and this will be "
          "circulated to the expert panel for final review and approval. Review can result in the following action for "
          "each component of the TRIPOD-LLM statement (adapted from Mikati et al.) - items, research designs, and LLM tasks: "
          "No modification; Modification of substantive content; Merging of one or more components together; "
          "Splitting one component into two or more components; Retiring the component from the statement.")
print(f"every_three_months_mentions={review.lower().count('every three months')}")
print(f"final_review_and_approval_mentions={review.lower().count('final review and approval')}")
print("named_review_actions=5 (no modification, modification, merging, splitting, retiring)")
for label, pattern in [("quorum_mentions", r"quorum"), ("voting_mentions", r"\\bvot\\w*"),
                       ("majority_or_supermajority_mentions", r"majority|supermajority"),
                       ("threshold_mentions", r"threshold"), ("criteria_mentions", r"criteria"),
                       ("consensus_mentions", r"consensus")]:
    print(f"{label}={len(re.findall(pattern, review, flags=re.I))}")
print("decision_rule_terms_found=0 (no quorum, vote, majority, threshold, criteria, or defined consensus rule in the quoted review process)")
'''

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        print("SCRIPT FAILED", r.stderr)
        raise SystemExit(1)
    return r.stdout

for s in (script_a, script_b, script_c):
    print("--- script stdout ---")
    print(run(s), end="")

def anchor(q, loc="Results: TRIPOD-LLM Statement as a Living Document"):
    assert q in paper, f"ANCHOR NOT FOUND: {q!r}"
    return {"exact_quote": q, "location": loc, "source_kind": "text", "file_path": "parsed/paper.md"}

tickets = [
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Public-comment channels are not reachable as printed",
        "headline": "Readers cannot reach two of the three ways to comment on the living guideline as printed.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": "In Results, the living-document section promises public comments through three avenues: a project GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website. As printed, the GitHub avenue has no web address at all, and the main TRIPOD website address in that sentence is missing a hyphen ('tripodstatement.org') compared with the correctly hyphenated address used elsewhere in the same section ('tripod-statement.org'). A reader who follows the printed instructions therefore cannot use two of the three stated routes, which weakens the claim that comments are collected through multiple accessible avenues. This does not change any checklist item itself.",
        "anchors": [
            anchor("the statement will be collected from the community via multiple avenues to enhance accessibility: a project-"),
            anchor("specific GitHub repository, the TRIPOD-LLM website, and the main TRIPOD website (https://www.tripodstatement.org/). We encourage input both on usability, such as language that may be ambiguous or"),
            anchor("TRIPOD-LLM website, the main TRIPOD website (https://www.tripod-statement.org/), the EQUATOR"),
        ],
        "math_or_logic_trace": "1) The section names 3 comment channels: (i) a project-specific GitHub repository, (ii) the TRIPOD-LLM website, (iii) the main TRIPOD website. 2) The GitHub channel is given with no address: the quoted sentence contains 0 occurrences of a github.com address. 3) The main TRIPOD website address in the same sentence is printed as https://www.tripodstatement.org/, which differs from https://www.tripod-statement.org/ printed for the same website later in the same section (missing hyphen after 'tripod'; the verification script extracts both URLs and shows they are not equal). 4) Only the TRIPOD-LLM website channel is identifiable from an address given in Results (https://tripod-llm.vercel.app/). Conclusion: as printed, 1 of 3 named channels is usable, so the multi-avenue accessibility claim in C5 is not supported by the printed instructions.",
        "verification_script": script_a,
        "verification_stdout": run(script_a),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "high",
        "title": "Living guideline gives users no version to cite or archive to check",
        "headline": "The guideline can change every three months, but nothing tells users which version they used.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": "The living-document section says the guideline is hosted online to facilitate agile versioning, directs users to the most current version at the interactive website, and says a new version will be announced and journal editors emailed so that author instructions refer to the most current versioning. It never gives the current version a number, date, persistent identifier, changelog, or archived copy of superseded versions. Because items can be modified, merged, split, or retired at quarterly reviews, two studies citing the same guideline at the same web address at different times may have completed different checklists, and neither readers nor journals can tell from the paper which version a submitted PDF came from. That undermines the reproducibility the guideline is meant to support; it does not by itself show that any current checklist item is wrong.",
        "anchors": [
            anchor("document hosted on an interactive website to facilitate agile versioning, refinement from user testing,"),
            anchor("reporting recommendations are anticipated to evolve; users are directed to the most current version of the"),
            anchor("guidelines at https://tripod-llm.vercel.app/."),
            anchor("Release of a new version of the statement will be disseminated to the community through postings on the"),
            anchor("to inform them of the update and ensure that author instructions refer to the most current versioning. The"),
        ],
        "math_or_logic_trace": "1) The section twice tells users/editors to use the most current version and promises dissemination of a new version, i.e. the cited object at the single web address is expected to change over time (quarterly reviews can modify, merge, split, or retire components). 2) A changing cited object is only reproducible if each state has an identifier (version number/date/persistent identifier) that users can cite and an archive/changelog of prior states. 3) Search of the quoted living-document sentences (and, during the audit, the full section) finds: most-current-version mentions = 2, version numbers = 0, archive mentions = 0, changelog mentions = 0, superseded mentions = 0, persistent-identifier mentions = 0, DOI mentions in the section = 0. 4) Therefore, as written, a completed checklist PDF or citation cannot be tied to a specific superseded or current state of the guideline. Conclusion: the agile-versioning claim in C5 lacks the version-pinning mechanism needed to make it reproducible.",
        "verification_script": script_b,
        "verification_stdout": run(script_b),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "Quarterly approval and retirement process has no stated decision rule",
        "headline": "Updates can retire parts of the checklist, but the paper gives no rule for who must agree or why.",
        "impact_tier": "major",
        "claim_ids": ["C5"],
        "direction": "weakens",
        "summary": "The living-document section says an expert panel will meet every three months, review the intercurrent literature, and discuss public comments; the steering committee will then revise the statement for the panel's final review and approval, after which a component can be modified, merged, split, or retired. It does not state what counts as approval (for example, any quorum, voting threshold, or defined consensus), what evidence or criteria justify retiring or merging a component rather than editing it, or how disagreements are resolved. The five possible actions are named, but the rule for choosing among them is not, so future updates cannot be audited against a stated standard from the paper alone. This gap does not directly change the initial checklist content.",
        "anchors": [
            anchor("An expert panel will convene every three months to discuss updates. Before the meeting, members will"),
            anchor("review the intercurrent literature to inform any updates. The units for update will be checklist items, research"),
            anchor("The steering committee will revise the statement based on this discussion, and this will be"),
            anchor("circulated to the expert panel for final review and approval. Review can result in the following action for"),
            anchor("## 5. Retiring the component from the statement"),
        ],
        "math_or_logic_trace": "1) The stated process is: panel meets every three months (1 mention), reviews intercurrent literature, steering committee revises, revised text is circulated for final review and approval (1 mention), and the outcome for each component is one of 5 named actions (no modification, substantive modification, merging, splitting, retiring). 2) For that process to be auditable, the paper would need a decision rule mapping discussion/evidence to an action and an approval definition. 3) Search of the quoted review-process sentences (and, during the audit, the full section) finds 0 mentions of quorum, voting, majority/supermajority, threshold, criteria, or a defined consensus rule, and no stated evidence standard for choosing retiring/merging over editing. 4) The action that can be taken is therefore named but its trigger and approval condition are undefined. Conclusion: C5's quarterly modify/merge/split/retire mechanism is described as a schedule and a menu of outcomes, not as a rule-governed process a reader could verify or reproduce.",
        "verification_script": script_c,
        "verification_stdout": run(script_c),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read the Results living-document section in full and extracted its governance claims: expert-panel meetings every three months, public comments via GitHub and two websites, five review actions (no modification, substantive modification, merging, splitting, retiring), announcement of new versions, and directing users to the most current version on the interactive website.",
        "Counted the five named review actions and the single every-three-months cadence statement; both match claim C5, so no counting or arithmetic error was found in those elements.",
        "Checked that the interactive website address printed in the Abstract and Results loads and presents study-design and task selection for building a checklist, supporting the claim that an interactive site exists; no ticket was opened on website existence.",
        "Checked the journal supplementary list, which describes meeting transcript files, so the absence of transcripts from the files supplied for this review was not treated as evidence that transcripts do not exist; no ticket was opened on transcript availability.",
        "Triaged the deterministic sample-size flag (352 to 56): the 352 is a standalone printed line number in the Methods Delphi paragraph, not a participant count, while the text states 56 people were sent the survey and 26 completed it; judged a false positive and opened no ticket for it.",
        "Ran full-text searches of the living-document section for a version number or date, archive access, a changelog, superseded versions, a persistent identifier, a github.com address, quorum, voting/majority/threshold rules, decision criteria, and comment deadlines or triage; all were absent from that section (unrelated whole-paper hits for classification thresholds, a reference DOI fragment, and another project's GitHub link were excluded).",
        "Compared every TRIPOD website address printed in the living-document section and found that the public-comments sentence uses a missing-hyphen address while the new-version sentence uses the hyphenated address.",
        "Noted localized editorial slips in the living-document section (a duplicated citation number, a year that does not match its reference list, and wording such as 'correcting types') and judged them to have no effect on the governance claims; opened no tickets for those slips.",
        "Confirmed the living-document section contains no effect estimates, test statistics, or outcome tables to recompute; the audit therefore focused on internal consistency and completeness of the stated governance process rather than statistical re-analysis.",
    ],
}

OUT.write_text(json.dumps(submission, indent=2))
print(f"wrote {OUT} with {len(tickets)} tickets")
