# Verification script for citation support check (paper: Peters et al., Systematic Reviews 2021)
# Claim (Section "Guidance to improve the quality of reporting of scoping reviews"):
#   "numbers doubling between 2014 and 2017 [2]."
# Cited reference [2] in the paper:
#   "Tricco AC, Lillie E, Zarin W, et al. A scoping review on the conduct and reporting of scoping reviews.
#    BMC Med Res Methodol. 2016;16:15. doi: 10.1186/s12874-016-0116-4."

claim_text = "numbers doubling between 2014 and 2017 [2]"
cited_ref = {
    "id": 2,
    "title": "A scoping review on the conduct and reporting of scoping reviews",
    "journal": "BMC Med Res Methodol",
    "year_published": 2016,
    "volume_issue_pages": "2016;16:15",
}
# Facts from the cited source (Tricco et al. 2016) as stated in its own abstract/publication record:
# - Published: 09 February 2016
# - Scope of included scoping reviews: "disseminated between 1999 and 2014"
cited_source_publication_date = "2016-02-09"
cited_source_data_coverage_end_year = 2014

# Claimed trend window from the paper under audit
claimed_trend_start_year = 2014
claimed_trend_end_year = 2017

print("Claim:", claim_text)
print("Cited ref:", cited_ref)
print("Cited source publication date:", cited_source_publication_date)
print("Cited source data coverage end year:", cited_source_data_coverage_end_year)
print("Claimed trend window:", claimed_trend_start_year, "-", claimed_trend_end_year)

# Check 1: can a 2016 publication provide evidence for a trend ending in 2017?
impossible_by_publication_date = claimed_trend_end_year > cited_ref["year_published"]
print("\nCheck 1: claimed trend end year > cited ref publication year?",
      claimed_trend_end_year, ">", cited_ref["year_published"], "=>", impossible_by_publication_date)

# Check 2: does the cited source's data coverage include 2017?
coverage_includes_claim_end = claimed_trend_end_year <= cited_source_data_coverage_end_year
print("Check 2: cited source data coverage includes claimed end year?",
      claimed_trend_end_year, "<=", cited_source_data_coverage_end_year, "=>", coverage_includes_claim_end)

# Check 3: does the cited source's data coverage include the full claimed window?
coverage_includes_window = (claimed_trend_start_year >= 1999 and claimed_trend_end_year <= cited_source_data_coverage_end_year)
print("Check 3: cited source covers full claimed window 2014-2017? =>", coverage_includes_window)

if impossible_by_publication_date and not coverage_includes_claim_end:
    print("\nRESULT: Citation [2] (published 2016, data up to 2014) cannot support the claim 'doubling between 2014 and 2017'.")
    print("This is a temporal/citation mismatch.")
else:
    print("\nRESULT: No temporal mismatch detected.")
