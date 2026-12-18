import json, pathlib
ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_0ff1191da19b/data/papers/10_1080_01900692_2018_1498103_730cbf3638")

script1 = r'''definitions = [
    "The study is to proceed on the basis of the conjecture that every aspect of learning or any other feature of intelligence can in principle be so precisely described that a machine can be made to simulate it.",
    "the study of how to make computers do things which, at the moment, people do better.",
    "AI may be organized into four categories: Systems that think like humans. Systems that act like humans. Systems that think rationally. Systems that act rationally.",
    "a system that could learn, replicate, and possibly exceed human-level performance in the full breadth of cognitive and intellectual abilities.",
    "programs that are able to learn, adapt, be creative and solve problems.",
    "The exhibition of intelligence by a machine. An AI system is capable of undertaking high-level operations; AI can perform near, at, or beyond the abilities of a human. This concept is further divided into weak and strong AI.",
]
legg = "the ability to interact, learn, adopt, and resort to information from experiences, as well as to deal with uncertainty"
def countdefs(terms):
    return sum(1 for d in definitions if any(t in d.lower() for t in terms))
print(f"definitions={len(definitions)}")
print(f"exact_perception={countdefs(['perception'])}/6")
print(f"exact_understand_stem={countdefs(['understand'])}/6")
print(f"perception_proxy_any={countdefs(['perceiv','sens','input','interact','information','experience','environment','receiv'])}/6")
print(f"understanding_proxy_any={countdefs(['think','cognitiv','intellect','reason','understand'])}/6")
print(f"learn_stem={countdefs(['learn'])}/6")
print(f"legg_separate_sentence_perception_proxies={[t for t in ['interact','information','experience'] if t in legg]}")
'''

script2 = r'''rows = {
    "Virtual Agents": "Computer-based system that interacts with the user by means of speech analytics, computer vision, written data input but may also include real-time universal translation and natural language processing systems and affective computing. Software that can perform tasks for humans. Sub-areas are chatbots and avatars.",
    "Intelligent Digital Assistants": "Software based on speech analytics. Providing an intuitive interface between a user and a system/device to search for information or complete simple tasks.",
    "Speech Analytics": "Software for intelligent recognition and processing of language. Understand or respond to natural language. Translate from spoken to written language or from one to another natural language. May include real-time universal translation and natural language processing systems.",
}
for phrase in ["speech analytics", "real-time universal translation", "natural language processing", "software"]:
    hits = [name for name, text in rows.items() if phrase in text.lower()]
    print(f"{phrase}: {hits} ({len(hits)}/3 descriptions, labels excluded)")
virtual_use = "A chatbot for helping refugees that seek asylum to fill out and search documents"
ida_use = "IDA-Amelia to help residents locate information and complete applications forms using speech analytics and affective computing"
print(f"virtual_use_form_or_search_task={('fill' in virtual_use) or ('search' in virtual_use)}")
print(f"ida_use_complete_forms_using_speech={('complete applications forms' in ida_use) and ('speech analytics' in ida_use)}")
'''

def cmd(script):
    return "python3 - << 'PY'\n" + script + "PY"

def a(quote, location, kind):
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": None}

submission = {
  "challenged_responses": [
    {
      "ticket_id": "tkt_0cbc1146b92e",
      "decision": "DEFENDED",
      "rationale": "Defended in narrowed form. I accept the meta-reviewer's gloss point for one word: thinking/cognitive/intellectual wording in two of the six Table 1 definitions can support an understanding gloss, and Table 2 is not coded against the four competencies, so any whole-article impact claim was overstated. The new standalone count answers the perception half differently. Even widening the search beyond the exact word to input, interaction, information, experience and sensing terms, 0 of 6 Table 1 definitions contain a perception counterpart, while understanding proxies appear in 2 of 6 and the learn stem in 3 of 6. The interact/information/experience wording the meta-review relies on sits in the separate preceding Legg and Hutter definition of intelligence (new anchor below), not in any of the six AI definitions presented in Table 1. The authors' own bridging summary likewise characterises the source material through thinking, learning and problem-solving (new anchor), with no perception, input or sensing term, and no sentence maps which competency came from which definition. The traceability defect therefore stands for perception and for the unmapped derivation as presented, with its scope narrowed as conceded.",
      "anchors": [
        a("Legg and Hutter (2007); Legg & Hutter (2006) develop an integrated definition of",
          "AI applications in the public sector section, paragraph introducing the separate Legg and Hutter definition of intelligence before Table 1", "text"),
        a("All above-mentioned definitions address the characteristics of machine-based systems and human-like intelligent",
          "AI applications in the public sector section, paragraph summarising the definitions immediately before the integrative definition", "text"),
        a("special feature is the replication of human thinking and learning as well as problem-solving capabilities intended to",
          "AI applications in the public sector section, paragraph summarising the definitions immediately before the integrative definition", "text"),
        a("programs that are able to learn, adapt, be creative and solve problems.",
          "Table 1, Rosa et al. (2016) definition row", "table"),
      ],
      "verification_command": {
        "command": cmd(script1),
        "working_subdir": "analysis",
        "expected_exit_code": 0,
        "observed_summary": "definitions=6; exact_perception=0/6; exact_understand_stem=0/6; perception_proxy_any=0/6; understanding_proxy_any=2/6; learn_stem=3/6; legg_separate_sentence_perception_proxies=['interact', 'information', 'experience']"
      }
    },
    {
      "ticket_id": "tkt_5ff3afbf483f",
      "decision": "DEFENDED",
      "rationale": "Defended in narrowed form. I accept that the three rows headline different end-functions, that the paper does not count individual tools by area, and that interdependencies are acknowledged, so the original phrasing about double-counting tools was too strong. What survives on new evidence is the absence of any rule for assigning a speech-based form-filling assistant within the ten-category count the Discussion itself reports (new anchor below). Excluding the row labels, as the meta-review asks, the new count still finds speech analytics defining the Virtual Agents and Intelligent Digital Assistants descriptions (2 of 3), and real-time universal translation plus natural language processing defining Virtual Agents and Speech Analytics (2 of 3 each). Speech Analytics also adds a responding function, to understand or respond to natural language (new anchor), which is an assistant behaviour and not merely back-end technology. The use cases blur the boundary concretely: a refugee chatbot helping users fill out and search documents sits under Virtual Agents (new anchor), while IDA-Amelia, helping residents locate information and complete application forms using speech analytics, sits under Intelligent Digital Assistants (new anchors). Same kind of speech-based form assistance, two categories, and Table 2 states no primary-function rule to place it in one rather than the other. Distinctness of the category count is therefore still weakened, even though tool double-counting was overstated.",
      "anchors": [
        a("Understand or respond to natural language",
          "Table 2, Speech Analytics row, AI Value Creation and Functional Proposition column", "table"),
        a("A chatbot for helping refugees that seek asylum to fill",
          "Table 2, Virtual Agents row, Public Sector Use Cases column", "table"),
        a("IDA-Amelia to help residents locate information and",
          "Table 2, Intelligent Digital Assistants row, Public Sector Use Cases column", "table"),
        a("complete applications forms using speech analytics",
          "Table 2, Intelligent Digital Assistants row, Public Sector Use Cases column, IDA-Amelia example", "table"),
        a("formation of 10 superordinate categories of AI applications is",
          "Discussion and conclusion, paragraph on the formation of the application categories", "text"),
      ],
      "verification_command": {
        "command": cmd(script2),
        "working_subdir": "analysis",
        "expected_exit_code": 0,
        "observed_summary": "speech analytics: ['Virtual Agents', 'Intelligent Digital Assistants'] (2/3 descriptions, labels excluded); real-time universal translation: ['Virtual Agents', 'Speech Analytics'] (2/3 descriptions, labels excluded); natural language processing: ['Virtual Agents', 'Speech Analytics'] (2/3 descriptions, labels excluded); software: ['Virtual Agents', 'Intelligent Digital Assistants', 'Speech Analytics'] (3/3 descriptions, labels excluded); virtual_use_form_or_search_task=True; ida_use_complete_forms_using_speech=True"
      }
    }
  ],
  "meta_ticket_decisions": []
}

out = ROOT / "analysis/pkt_68b29f94c09c_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"WROTE {out}")
