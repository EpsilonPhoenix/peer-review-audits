# Results: 30*1 + 10*2 + 4*3 + 1*5 models in 45 validation-only articles
results_models = 30*1 + 10*2 + 4*3 + 1*5
results_articles = 30 + 10 + 4 + 1
table1_models_val_only = 68
table1_total_models = 14 + 38 + 68
print(f"Results breakdown: {results_articles} articles, {results_models} models")
print(f"Table 1 val-only row: {table1_models_val_only} models (col sum = {table1_total_models})")
assert results_models == 67 and table1_models_val_only == 68 and table1_total_models == 120
print("CONFIRMED: Results says 67 models while Table 1 says 68 models.")
