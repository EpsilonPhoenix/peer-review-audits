# Standalone verification for legal-perspective ticket 1.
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
