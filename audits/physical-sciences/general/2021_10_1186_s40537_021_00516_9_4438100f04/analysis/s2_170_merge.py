# Table 2 rows [163] and [170] as printed in the paper (Article column).
title_163 = "Missing network data a comparison of different imputation methods"
title_170_cell = "Missing network data a comparison of different imputation methods Neighborhoodaware autoencoder for missing value imputation"
print("title_163 in title_170_cell:", title_163 in title_170_cell)
remainder = title_170_cell[len(title_163):]
print("remainder after removing the [163] title:", repr(remainder))
print("remainder is the distinct [170] title (Neighborhood-aware autoencoder...):", "Neighborhoodaware autoencoder" in remainder)
