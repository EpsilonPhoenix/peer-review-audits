# Transcribed directly from Table 4 (Iris) and Table 5 (ID fan) in the paper.
# Lower RMSE is better. Each table reports one RMSE per method per missing rate.
table4_iris = [(5, 0.6693, 0.6486), (10, 0.2382, 0.2860), (15, 0.1932, 0.2578)]  # (rate, KNN, RF)
table5_idfan = [(5, 0.2099, 0.0549), (10, 0.1581, 0.0416), (15, 0.1487, 0.0654)]

wins = {"KNN": 0, "RF": 0}
for table_name, rows in [("Table4_Iris", table4_iris), ("Table5_IDfan", table5_idfan)]:
    for rate, knn, rf in rows:
        winner = "KNN" if knn < rf else "RF"
        wins[winner] += 1
        advantage_pct = abs(knn - rf) / max(knn, rf) * 100.0
        print(f"{table_name} rate={rate}% winner={winner} abs_gap={abs(knn-rf):.4f} winner_advantage_vs_loser={advantage_pct:.2f}%")

print(f"wins_out_of_6_cells={wins}")
# Paper states both datasets contain 150 instances; Iris simulates missing values
# on two variables (sepal length and petal width), so expected masked entries
# at a Bernoulli rate p are 150 * 2 * p.
for rate in [5, 10, 15]:
    expected_masked_iris_pooled = 150 * 2 * rate / 100.0
    print(f"Iris rate={rate}% expected_masked_entries_pooled_2_columns={expected_masked_iris_pooled:.1f}")
print(f"reported_RMSE_values_total_from_tables=12")
