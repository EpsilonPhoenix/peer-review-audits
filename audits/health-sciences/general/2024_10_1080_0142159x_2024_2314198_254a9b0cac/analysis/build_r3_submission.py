import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
paper = (root / "parsed" / "paper.md").read_text(encoding="utf-8")

def anchor(quote, location, kind="text"):
    assert quote in paper, f"anchor not found: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind}

ethics_cmd = (
    'python3 -c "primary_groups=[42,18,8,15,4]; '
    "print('primary partition sum:', sum(primary_groups)); "
    "print('primary ethics:', 4); "
    "print('secondary needed to reach addressed count:', 14-4); "
    "print('4 primary + 10 secondary =', 4+10)\""
)
ethics_obs = (
    "primary partition sum: 87; primary ethics: 4; "
    "secondary needed to reach addressed count: 10; 4 primary + 10 secondary = 14"
)

facets_cmd = (
    'python3 -c "articles=191; attitudes=51; samr_not=100; '
    "applicable=articles-samr_not; eligible=articles-attitudes; "
    "lo=max(0, applicable-attitudes); hi=min(applicable, eligible); "
    "print(f'articles={articles} knowledge/attitudes={attitudes} SAMR did-not-apply={samr_not}'); "
    "print(f'SAMR applicable overall={applicable} ({applicable/articles*100:.1f}%)'); "
    "print(f'authors-scoped pool after removing attitudes proxy={eligible}'); "
    "print(f'SAMR-applicable within scoped pool bounded by marginals: {lo} to {hi} ({lo/eligible*100:.1f}% to {hi/eligible*100:.1f}%)'); "
    "print('no scoped cross-tab or joint all-six count is given in the text')\""
)
facets_obs = (
    "articles=191 knowledge/attitudes=51 SAMR did-not-apply=100; "
    "SAMR applicable overall=91 (47.6%); "
    "authors-scoped pool after removing attitudes proxy=140; "
    "SAMR-applicable within scoped pool bounded by marginals: 40 to 91 (28.6% to 65.0%); "
    "no scoped cross-tab or joint all-six count is given in the text"
)

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_a64c117d50dd",
            "decision": "WITHDRAWN",
            "rationale": (
                "Withdrawn: the Meta-Reviewer's anchors genuinely invalidate the R1 claim as framed as a major, "
                "irreconcilable arithmetic contradiction. The overview sentence that R1 truncated explicitly categorizes "
                "the 87 perspectives by primary content, with ethics considerations as the primary category at n=4, and the "
                "next sentence states that some publications had secondary content in an additional category, referring "
                "readers to Supplementary Table 3. Appendix 2 then uses the broader verb 'addressed' for its count of "
                "fourteen, not the primary-category wording. The two numbers are therefore reconcilable as 4 primary plus "
                "10 secondary ethics papers (4/87=4.6% primary; 14/87=16.1% addressed), and the R1 statements that the paper "
                "never explains the distinction and that a reader cannot tell primary from addressed are incorrect. The "
                "fourteen are not enumerated in the Appendix paragraph itself, but that residual transparency point does not "
                "sustain the major 4-versus-14 error claim, so the ticket is withdrawn on the basis of the invalidating "
                "'primary content' and 'secondary content' anchors."
            ),
            "anchors": [
                anchor(
                    "primary content—general arguments for the importance of",
                    "Results - Overview of perspectives publications included in the review",
                ),
                anchor(
                    "ethics considerations (n 1⁄4 4).",
                    "Results - Overview of perspectives publications included in the review",
                ),
                anchor(
                    "Some publications had secondary content in an additional",
                    "Results - Overview of perspectives publications included in the review",
                ),
                anchor(
                    "Fourteen perspectives addressed ethics considerations and",
                    "Appendix 2 - Ethics considerations for AI education",
                    kind="appendix",
                ),
            ],
            "verification_command": {
                "command": ethics_cmd,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": ethics_obs,
            },
        },
        {
            "ticket_id": "tkt_0ac3e9a3d6a2",
            "decision": "DEFENDED",
            "rationale": (
                "Defended only in narrowed form, with new evidence answering the Meta-Reviewer's denominator challenge. "
                "I concede that R1's 91/278 (32.7%) framing and 'contradiction' wording used the wrong denominator: FACETS is "
                "proposed prospectively for future studies and, in the authors' words, is for authors of works regarding any "
                "AI use-case or broader innovation, while perspective pieces and attitudes surveys are excluded. A retrospective "
                "'did not apply' judgment is not by itself proof that a future eligible study could not report SAMR. The narrowed "
                "ticket survives on two new grounds that the Meta-Reviewer did not answer. First, even granting the authors' own "
                "scoped pool, the published marginals cannot verify the retrospective sentence that the elements 'are commonly "
                "present in the literature, but they are typically reported in isolation, not cohesively in a single publication': "
                "removing the 51 knowledge/attitudes articles (A109-A159, the attitudes block the authors exclude) leaves a scoped "
                "pool of at most 140 of the 191 articles, and with only 91 SAMR-applicable articles overall (191-100) the "
                "SAMR-applicable share inside that scoped pool is bounded by the marginals at 40 to 91 papers (28.6% to 65.0%). "
                "The paper gives no scoped SAMR cross-tab and no joint all-six-together count, so 'commonly present yet isolated' "
                "remains under-quantified even on the authors' denominator, not merely on all 278 included publications. Second, "
                "the SAMR category set itself omits the outcome the charting most often needed: Appendix 1's charting form lists "
                "SAMR categorization only as '(substitution, augmentation, modification, redefinition)', with no did-not-apply "
                "option, although the Results needed that category for 100 of 191 articles (52.4%), and Figure 4 likewise lists "
                "only the four levels. A prospective author with an eligible use-case whose SAMR level does not apply is therefore "
                "given no FACETS instruction. The ticket is thus defended as an under-quantified 'commonly present' claim plus a "
                "missing not-applicable category in the framework, not as the R1 arithmetic contradiction."
            ),
            "anchors": [
                anchor(
                    "review reveals that these elements are commonly present in",
                    "Discussion - FACETS framework proposal (Figure 4)",
                ),
                anchor(
                    "cohesively in a single publication.",
                    "Discussion - FACETS framework proposal (Figure 4)",
                ),
                anchor(
                    "authors of works published regarding any AI use-case or",
                    "Discussion - FACETS framework proposal (Figure 4)",
                ),
                anchor(
                    "investigated knowledge or attitudes about AI in medicine",
                    "Results - Articles and innovations included in the review",
                ),
                anchor(
                    "of articles (100, 52.4%) the SAMR framework did not apply",
                    "Results - Articles and innovations included in the review",
                ),
                anchor(
                    "(substitution,",
                    "Appendix 1 - Stage 4: Charting the data",
                    kind="appendix",
                ),
            ],
            "verification_command": {
                "command": facets_cmd,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": facets_obs,
            },
        },
    ],
    "meta_ticket_decisions": [],
}

out = root / "analysis" / "pkt_85dc7133c22c_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("wrote", out)
