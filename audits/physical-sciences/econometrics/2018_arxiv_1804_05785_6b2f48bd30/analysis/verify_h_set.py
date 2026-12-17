# Standalone check of the Online Appendix Step-2 cohort set h^ell.
# Numbers hardcoded from the paper: no-never-treated case, cohorts {1,2,3,4}
# (the HRS cohorts E_i in {1,2,3,4}), max(E_i)=4, estimation window
# t=0,...,max(E_i)-1 = 0,...,3, Step-1 interactions only for e != max(E_i)
# (control cohort excluded) and cohort 0 excluded.
support = [1, 2, 3, 4]
max_e = 4
last_t = max_e - 1  # 3

for ell in [-3, -2, 0, 1]:
    # Appendix Step 2 as written: h^ell = {e : 1-ell <= e <= max(E_i)-1-ell}
    appendix_h = [e for e in support if 1 - ell <= e <= max_e - 1 - ell]
    # Identified cohorts in Step 1: e != max_e, e != 0, and the cell
    # t = e+ell lies in the estimation window 0..last_t.
    correct_h = [e for e in support
                 if e != max_e and e != 0 and 0 <= e + ell <= last_t]
    print(f"ell={ell} appendix_h={appendix_h} correct_identified={correct_h} "
          f"match={appendix_h == correct_h}")
