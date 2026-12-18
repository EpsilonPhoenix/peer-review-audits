# Experimental text in the paper: K was tried starting at K=1 and stopped at K=5;
# the best accurate value, K=4, was then used for the experiment.
# Tables 4 and 5 report only a single KNN column (at the chosen K), with no
# K=1, 2, 3, 4, 5 results shown for either dataset or missing rate.
k_candidates_tried = [1, 2, 3, 4, 5]
k_chosen_in_paper = 4
knn_columns_in_Table4 = 1
knn_columns_in_Table5 = 1
k_specific_rmse_values_reported_in_tables = 0  # no per-K breakdown in Tables 4-5

print(f"k_candidates_tried={k_candidates_tried}")
print(f"k_chosen={k_chosen_in_paper}")
print(f"chosen_K_in_candidates={k_chosen_in_paper in k_candidates_tried}")
print(f"knn_result_columns_Table4={knn_columns_in_Table4} Table5={knn_columns_in_Table5}")
print(f"per_K_RMSE_values_shown_for_K1_to_K5={k_specific_rmse_values_reported_in_tables}")
print(f"datasets_and_rates_where_separate_tuning_data_is_described=none_stated")
