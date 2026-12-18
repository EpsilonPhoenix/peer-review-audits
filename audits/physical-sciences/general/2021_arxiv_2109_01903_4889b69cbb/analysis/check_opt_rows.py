# Ticket 2 verification: "optimal alpha" rows in the across-models summary table.
# Row = (IN, IN-V2, IN-R, IN-Sketch, ObjectNet, IN-A, reported Avg shifts, reported Avg ref+shifts),
# hardcoded exactly as printed for the WiSE-FT (opt. alpha) row of each model.
opt_rows = {
    "CLIP ViT-B/16":       (82.6, 73.2, 80.1, 54.1, 57.7, 54.6, 63.5, 72.3),
    "CLIP ViT-L/14@336px": (87.1, 79.5, 90.3, 65.0, 72.1, 81.0, 77.4, 81.9),
    "ALIGN":               (88.3, 80.4, 93.3, 71.1, 68.6, 81.0, 78.4, 82.8),
    "JFT ViT-H":           (85.4, 77.8, 89.3, 64.5, 66.0, 66.6, 72.5, 78.6),
    "BASIC-M":             (86.2, 78.6, 91.1, 68.8, 78.0, 71.4, 77.4, 81.4),
    "BASIC-L":             (87.9, 82.1, 96.0, 76.5, 84.9, 86.5, 85.0, 86.2),
}
print("Recomputed from the five shift columns vs reported averages:")
for name, r in opt_rows.items():
    mean_shifts = sum(r[1:6]) / 5
    combined_from_reported = (r[0] + r[6]) / 2
    print(f"  {name}: mean of 5 shifts {mean_shifts:.2f} vs reported {r[6]:.1f} (diff {mean_shifts-r[6]:+.2f}); "
          f"(IN+reported Avg shifts)/2 {combined_from_reported:.2f} vs reported {r[7]:.1f} (diff {combined_from_reported-r[7]:+.2f})")
# The same CLIP ViT-L optimal row is printed in the ensembling-with-independent-models table
# with identical component columns but different averages:
clip_opt_components = (87.1, 79.5, 90.3, 65.0, 72.1, 81.0)
summary_table_avgs = (77.4, 81.9)   # across-models summary table
ensembling_table_avgs = (77.6, 82.3)  # ensembling table
print(f"CLIP optimal row mean of components: {sum(clip_opt_components[1:])/5:.2f}")
print(f"Summary-table averages {summary_table_avgs} vs ensembling-table averages {ensembling_table_avgs}: "
      f"shifts differ by {ensembling_table_avgs[0]-summary_table_avgs[0]:+.1f}, combined by {ensembling_table_avgs[1]-summary_table_avgs[1]:+.1f}")
# Best attainable single-alpha averages for CLIP ViT-L end-to-end from its alpha sweep
# (alpha = 0.00, 0.05, ..., 1.00): Avg shifts column and Avg ref+shifts column, hardcoded.
avg_shifts_sweep = [73.3,74.6,75.5,76.2,76.7,77.1,77.3,77.4,77.3,77.2,76.9,76.5,76.0,75.5,74.9,74.1,73.3,72.3,71.2,69.9,68.6]
avg_combined_sweep = [74.9,76.7,78.0,79.1,80.0,80.7,81.2,81.6,81.8,81.9,81.8,81.8,81.5,81.3,81.0,80.5,80.1,79.5,79.0,78.2,77.4]
print(f"Max attainable Avg shifts over the sweep: {max(avg_shifts_sweep):.1f} at alpha={max(range(21), key=lambda i: avg_shifts_sweep[i])*0.05:.2f}")
print(f"Max attainable Avg ref+shifts over the sweep: {max(avg_combined_sweep):.1f} at alpha={max(range(21), key=lambda i: avg_combined_sweep[i])*0.05:.2f}")
print("Ensembling-table optimal averages (77.6, 82.3) exceed both single-alpha maxima.")
