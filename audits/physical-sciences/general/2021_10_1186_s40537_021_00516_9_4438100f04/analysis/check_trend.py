# Transcribed directly from Table 4 (Iris) and Table 5 (ID fan) in the paper.
# Lower RMSE is better. Rates are 5%, 10%, 15% missing.
table4_iris = {"KNN": [0.6693, 0.2382, 0.1932], "RF": [0.6486, 0.2860, 0.2578]}
table5_idfan = {"KNN": [0.2099, 0.1581, 0.1487], "RF": [0.0549, 0.0416, 0.0654]}
rates = [5, 10, 15]

def pct_change(old, new):
    return (new - old) / old * 100.0

for table_name, table in [("Table4_Iris", table4_iris), ("Table5_IDfan", table5_idfan)]:
    for method, values in table.items():
        print(
            f"{table_name} {method}: "
            f"5to10={pct_change(values[0], values[1]):.2f}% "
            f"10to15={pct_change(values[1], values[2]):.2f}% "
            f"5to15={pct_change(values[0], values[2]):.2f}%"
        )
print(f"rates_percent={rates}")
