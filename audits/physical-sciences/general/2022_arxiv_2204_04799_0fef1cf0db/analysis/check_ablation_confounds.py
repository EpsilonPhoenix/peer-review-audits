# Hardcoded from paper: Lg=5, Le=20; Split ImageNet-R has 10 tasks; D=768.
Lg, Le, T, D = 5, 20, 10, 768
g_single_rows = 1 * Lg
e_single_rows_stored = 1 * Le * T
g_ml_rows = 2 * Lg
e_ml_rows_stored = 3 * Le * T
print(f"G_single_stored_rows={g_single_rows} params={g_single_rows*D}")
print(f"E_single_stored_rows={e_single_rows_stored} params={e_single_rows_stored*D}")
print(f"E_single_over_G_single_stored_ratio={e_single_rows_stored/g_single_rows:.1f}")
print(f"E_over_G_length_per_task_ratio={Le/Lg:.1f}")
print(f"G_ML_stored_rows={g_ml_rows} params={g_ml_rows*D}")
print(f"E_ML_stored_rows={e_ml_rows_stored} params={e_ml_rows_stored*D}")
print(f"combined_single_stored_rows={g_single_rows+e_single_rows_stored}")
print(f"combined_ML_stored_rows={g_ml_rows+e_ml_rows_stored}")
print(f"combined_ML_over_combined_single_ratio={(g_ml_rows+e_ml_rows_stored)/(g_single_rows+e_single_rows_stored):.2f}")
