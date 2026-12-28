# Standalone arithmetic check for Brien et al. (2010), Implementation Science 5:2
# Numbers embedded verbatim from Abstract and Results
print("Initial DB hits: Abstract=10102 vs Results=10218 (diff=", 10218 - 10102, ")")
print("Round 1 + Round 2: 821 + 121 =", 821 + 121, "; + 280 =", 821 + 121 + 280, "(Results text states: 1221, diff=+1)")
print("Abstract additional: 121 + 280 =", 121 + 280, "(Abstract states: 401); 821 + 401 =", 821 + 401)
topics = 194 + 144 + 815 + 69
print("Topic areas sum:", topics, "(matches 1222, contradicts Results' 1221)")
methods_sub = 19 + 38 + 149 + 141 + 122 + 346
print("Methodology subcategories sum:", methods_sub, "(reported: 815)")
qi_sub = 168 + 148 + 30
print("Quality indicator subcategories sum:", qi_sub, "(reported: 346)")
levels = 328 + 443 + 159 + 167 + 22 + 125
print("Levels of reporting sum:", levels, "(excess over 1222:", levels - 1222, ", matches '22 spanned two or more levels')")
