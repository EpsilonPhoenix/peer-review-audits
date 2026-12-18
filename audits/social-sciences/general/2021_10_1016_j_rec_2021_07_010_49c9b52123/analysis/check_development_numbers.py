"""Standalone check of PRISMA 2020 development-process numbers (C3-C5).

Numbers hardcoded from the Spanish PRISMA 2020 statement:
- DESARROLLO DE PRISMA 2020: 60 documents; survey 110 of 220; meeting 21 members;
  initial draft + five revisions; April 2020 feedback 15 of 22 invited.
- Introduccion: >60,000 Scopus citations (Aug 2020); almost 200 endorsing journals/orgs.
- Discusion (ref 65): 31 proposed interventions, 11 evaluated.
Cross-checks hardcoded from cited sources:
- BMJ 2021;372:n71 original: same numbers; 26 authors, 5 did not attend meeting -> 21.
- Page et al. J Clin Epidemiol 2021 (ref 34): 60 documents, 220 invited, 110 respondents,
  21-member meeting, 15 reviewers, six drafts.
- Page et al. J Clin Epidemiol 2020 mapping (ref 37): 60 sources included.
- Blanco et al. BMJ Open 2019 (ref 65): 31 interventions (11 evaluated);
  86 of 90 evaluations observational.
"""
survey_rate = 110 / 220
feedback_rate = 15 / 22
evaluated_share = 11 / 31
unevaluated = 31 - 11
meeting_from_authors = 26 - 5  # 26 BMJ authors; 5 named as not attending
draft_versions = 1 + 5  # initial draft + five revisions
blanco_observational_share = 86 / 90

print(f"survey response: 110/220 = {survey_rate:.4f} ({survey_rate*100:.1f}%)")
print(f"April 2020 feedback: 15/22 = {feedback_rate:.4f} ({feedback_rate*100:.1f}%)")
print(f"evaluated interventions: 11/31 = {evaluated_share:.4f} ({evaluated_share*100:.1f}%); unevaluated = {unevaluated}")
print(f"meeting attendees from authorship footnote: 26 - 5 = {meeting_from_authors}")
print(f"draft versions: 1 initial + 5 revisions = {draft_versions} (matches 'six drafts' in ref 34)")
print(f"Blanco observational evaluations: 86/90 = {blanco_observational_share:.4f} ({blanco_observational_share*100:.1f}%)")
print(f"60-document checks: statement = 60, mapping paper (ref 37) = 60, updating paper (ref 34) = 60")

assert survey_rate == 0.5
assert meeting_from_authors == 21
assert draft_versions == 6
assert unevaluated == 20
print("All scoped development numbers are internally and externally consistent.")
