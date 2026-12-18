# Standalone check: counts behind the proposed FACETS reporting framework.
# Discussion (Figure 4): FACETS = form, use case, context, education focus,
# technology, SAMR; the text says these elements are commonly present.
# Results for the 191 articles/innovations: SAMR did not apply in 100;
# AI was a general concept without computation in 65.
# The Discussion also states FACETS cannot be applied to perspective pieces.
articles = 191
total_included = 278
perspectives = 87
samr_did_not_apply = 100
ai_general_concept = 65

samr_applicable = articles - samr_did_not_apply
ai_form_specific = articles - ai_general_concept

print(f"SAMR did not apply: {samr_did_not_apply}/{articles} = {samr_did_not_apply / articles * 100:.1f}% of articles")
print(f"SAMR applicable: {samr_applicable}/{articles} = {samr_applicable / articles * 100:.1f}% of articles, {samr_applicable / total_included * 100:.1f}% of all 278 included publications")
print(f"AI treated as a general concept without computation: {ai_general_concept}/{articles} = {ai_general_concept / articles * 100:.1f}% of articles")
print(f"Articles with a specific AI form: {ai_form_specific}/{articles} = {ai_form_specific / articles * 100:.1f}%")
print(f"Perspective pieces excluded from FACETS by the authors: {perspectives}/{total_included} = {perspectives / total_included * 100:.1f}% of all included publications")
