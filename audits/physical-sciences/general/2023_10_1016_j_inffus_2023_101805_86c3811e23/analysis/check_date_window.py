# Abstract: 410 articles, January 2016-October 2022.
# Appendix A: selected articles January 2016-June 2022; Scopus statistics retrieved June 2022.
abstract_end = (2022, 10)   # October 2022, Abstract
appendix_end = (2022, 6)    # June 2022, Appendix A
start = (2016, 1)

def inclusive_months(start, end):
    return (end[0] - start[0]) * 12 + (end[1] - start[1]) + 1

diff = (abstract_end[0] - appendix_end[0]) * 12 + (abstract_end[1] - appendix_end[1])
print(f"Abstract window Jan2016-Oct2022 inclusive months = {inclusive_months(start, abstract_end)}")
print(f"Appendix window Jan2016-Jun2022 inclusive months = {inclusive_months(start, appendix_end)}")
print(f"Difference in end month (Oct2022 - Jun2022) = {diff} months")
