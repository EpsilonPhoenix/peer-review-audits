# Standalone check of the direction claimed between carbon footprint and GDP.
# The paper text states carbon footprint and GDP are "inversely related".
# Values below (carbon dioxide tonnes per capita per year, GDP per capita in
# constant 2011 international dollars) are transcribed from Figure 3,
# "Key Global Outcome indicators by region" (21 regions), as printed in the paper.
import math

data = [
    ("Andean Latin America", 3.7, 10407),
    ("Caribbean", 4.2, 5855),
    ("Central Africa", 3.9, 2815),
    ("Central Asia", 8.7, 10824),
    ("Central Europe", 8.0, 21738),
    ("Central Latin America", 4.8, 14255),
    ("East Africa", 1.5, 2044),
    ("East Asia", 9.3, 12737),
    ("Eastern Europe", 13.7, 20894),
    ("High-income Asia Pacific", 11.2, 37526),
    ("High-income English-speaking countries", 18.5, 48617),
    ("Melanesia", 1.8, 3930),
    ("Middle East and North Africa", 7.4, 17573),
    ("North Western Europe", 10.1, 45171),
    ("Polynesia and Micronesia", 2.4, 2961),
    ("South Asia", 2.2, 4955),
    ("South Western Europe", 6.7, 33426),
    ("Southeast Asia", 3.6, 9404),
    ("Southern Africa", 8.2, 9967),
    ("Southern Latin America", 6.5, 16238),
    ("Western Africa", 1.6, 3882),
]

def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    vx = sum((x - mx) ** 2 for x in xs)
    vy = sum((y - my) ** 2 for y in ys)
    return cov / math.sqrt(vx * vy)

def ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    result = [0] * len(values)
    for rank, idx in enumerate(order):
        result[idx] = rank
    return result

carbon = [row[1] for row in data]
gdp = [row[2] for row in data]
n = len(data)
r_pearson = pearson(carbon, gdp)
r_spearman = pearson(ranks(carbon), ranks(gdp))
lowest_carbon = min(data, key=lambda row: row[1])
highest_carbon = max(data, key=lambda row: row[1])

print(f"Regions (n): {n}")
print(f"Pearson correlation, carbon footprint vs GDP per capita: {r_pearson:.3f}")
print(f"Spearman rank correlation, carbon footprint vs GDP per capita: {r_spearman:.3f}")
print(f"Lowest carbon footprint: {lowest_carbon[0]} ({lowest_carbon[1]} tonnes, GDP per capita {lowest_carbon[2]})")
print(f"Highest carbon footprint: {highest_carbon[0]} ({highest_carbon[1]} tonnes, GDP per capita {highest_carbon[2]})")
