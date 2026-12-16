# Paper: Munn et al., section "To examine how research is conducted on a certain topic"
# In-text citation for the Tricco rapid-review exemplar is 30.
# Reference-list entries hardcoded below:
refs = {
    30: "Davy C, Harfield S, McArthur A, Munn Z, Brown A. Access to primary health care services for indigenous peoples: a framework synthesis. Int J Equity Health. 2016;15(1):163.",
    43: "Tricco AC, Antony J, Zarin W, et al. A scoping review of rapid review methods. BMC Med. 2015;13:224.",
}
cited_number = 30
description_author = "Tricco"
description_topic = "rapid review methods"
ref30 = refs[cited_number]
ref43 = refs[43]
print(f"In-text citation number: {cited_number}")
print(f"Reference {cited_number}: {ref30}")
print(f"Does reference {cited_number} match Tricco rapid-review description? {(description_author in ref30) and (description_topic in ref30)}")
print(f"Reference 43: {ref43}")
print(f"Does reference 43 match Tricco rapid-review description? {(description_author in ref43) and (description_topic in ref43)}")
print("Conclusion: citation 30 points to the wrong reference; the described Tricco rapid-review paper is reference 43.")
