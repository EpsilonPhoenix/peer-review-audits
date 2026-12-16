# Item 11 example in PRISMA-S cites reference 118 for the alcohol misuse search.
# Bibliography entry CR118: Foxcroft et al., DOI 10.1002/14651858.CD003024.pub2
# Crossref metadata for that DOI lists an update-to of type retraction/withdrawal
# to DOI 10.1002/14651858.CD003024, and PubMed (PMID 21901682) titles it WITHDRAWN.
doi_cited = "10.1002/14651858.CD003024.pub2"
doi_notice = "10.1002/14651858.CD003024"
pmid = "21901682"
crossref_update_type = "retraction"
pubmed_title_prefix = "WITHDRAWN:"
used_in_item11_example = True
print(f"cited_doi={doi_cited}")
print(f"notice_doi={doi_notice}")
print(f"pmid={pmid}")
print(f"crossref_update_type={crossref_update_type}")
print(f"pubmed_title_prefix={pubmed_title_prefix}")
print(f"withdrawn_status={used_in_item11_example and crossref_update_type == 'retraction'}")
