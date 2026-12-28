# Verify Tabela 1 (table_5) sums and percentages in Franco, Lima & Giovanella (2021)
# Period counts
periods = [("2000-2005", 5, 7.2), ("2006-2010", 13, 18.8), ("2011-2015", 24, 34.8), ("2016-2019", 27, 39.2)]
ptot = sum(n for _, n, _ in periods)
print(f"Period total: {ptot} (reported 69), pct sum: {sum(p for _,_,p in periods):.1f}")
for lbl, n, rep in periods:
    print(f"  {lbl}: {n}/{ptot} = {n/ptot*100:.2f}% vs rep {rep}%")

# Author institution counts (reported total = 88)
auth_regions = [34, 23, 11, 10, 7, 3]
auth_top3 = [("Australia", 32, 36.4), ("USA", 15, 17.0), ("Canada", 8, 9.1)]
print(f"\nAuthor regions sum: {sum(auth_regions)} (reported 88)")
for lbl, n, rep in auth_top3:
    print(f"  {lbl}: {n}/88 = {n/88*100:.2f}% vs rep {rep}%")

# Field of research counts (reported total = 72)
field_regions = [("Oceania", 29, 40.3), ("N.America", 15, 20.8), ("Europe", 5, 6.9),
                 ("Africa", 8, 11.1), ("Asia", 7, 9.7), ("S/C America", 4, 5.6), ("Intl", 4, 5.6)]
field_top3 = [("Australia", 27, 38.0), ("USA", 9, 12.7), ("Canada", 6, 8.4)]
ftot = sum(n for _, n, _ in field_regions)
print(f"\nField regions sum: {ftot} (reported 72), pct sum: {sum(p for _,_,p in field_regions):.1f}")
for lbl, n, rep in field_regions:
    print(f"  {lbl}: {n}/72 = {n/72*100:.2f}% vs rep {rep}%")
print("Top-3 countries under 'Por campo de pesquisa' (divided by 72 vs 71):")
for lbl, n, rep in field_top3:
    print(f"  {lbl}: n/72={n/72*100:.2f}%, n/71={n/71*100:.2f}% vs reported {rep}%")

# Category counts
cats = [23, 25, 21]
print(f"\nCategory sum: {sum(cats)} (reported 69)")
