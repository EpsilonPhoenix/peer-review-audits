# Table 2 (Section 5.1.1): flat vs hierarchical MABO and #windows.
# Row 1: flat 0.659 at 387, hierarchical 0.676 at 395.
# Row 2: flat 0.673 at 597, hierarchical 0.719 at 625.
# Table 3 (Section 5.1.2): best similarity combo C+T+S+F 0.676 at 395 boxes;
# runner-up C+S+F 0.674 at 401 boxes. Colours HSV and rgI both 0.693
# (HSV 463 boxes, rgI 362 boxes).
flat1_mabo, flat1_win = 0.659, 387
hier1_mabo, hier1_win = 0.676, 395
flat2_mabo, flat2_win = 0.673, 597
hier2_mabo, hier2_win = 0.719, 625

print(f"Table 2 row 1: hierarchical-flat MABO {hier1_mabo-flat1_mabo:+.3f} "
      f"with {hier1_win-flat1_win:+d} windows "
      f"({(hier1_win-flat1_win)/flat1_win*100:.1f}% more)")
print(f"Table 2 row 2: hierarchical-flat MABO {hier2_mabo-flat2_mabo:+.3f} "
      f"with {hier2_win-flat2_win:+d} windows "
      f"({(hier2_win-flat2_win)/flat2_win*100:.1f}% more)")
print(f"Adding a 2nd hierarchical variant: MABO {hier2_mabo-hier1_mabo:+.3f} "
      f"for {hier2_win-hier1_win:+d} windows; adding finer flat thresholds: "
      f"MABO {flat2_mabo-flat1_mabo:+.3f} for {flat2_win-flat1_win:+d} windows")

best_mabo, best_box = 0.676, 395   # C+T+S+F, Table 3
runner_mabo, runner_box = 0.674, 401  # C+S+F, Table 3
print(f"Table 3 best vs runner-up similarity combo: MABO "
      f"{best_mabo-runner_mabo:+.3f} ({best_box-runner_box:+d} boxes)")
print(f"Table 3 colour tie: HSV 0.693 at 463 boxes vs rgI 0.693 at 362 boxes, "
      f"MABO diff {0.693-0.693:+.3f} for {463-362:+d} boxes")
print("No per-class spread/standard error is reported alongside Tables 2-4 "
      "in Section 5.1 (values are given to 3 decimal places), so "
      "differences of 0.002-0.017 are presented without any uncertainty")
