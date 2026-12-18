# Standalone mechanism check (ILLUSTRATIVE monthly profile, not satellite data):
# does the growing-season window definition change the integrated-LAI trend?
# Hardcoded paper facts used: evergreen broadleaf forests set to 12 months;
# other cells use a GIMMS-derived window. Reviewer-chosen monthly LAI profile:
# early period Jan-Dec below; late period adds one shoulder month (March=1)
# with identical peak values, i.e. the season lengthens by one month.
fixed_window = [3,4,5,6,7,8]   # Apr-Sep (0-based indices), held fixed
early = [0,0,0,1,2,3,3,2,1,0,0,0]
late  = [0,0,1,1,2,3,3,2,1,0,0,0]

def integrated(profile, window):
    return sum(profile[i] for i in window)

fixed_early = integrated(early, fixed_window)
fixed_late = integrated(late, fixed_window)
moving_late = integrated(late, [2,3,4,5,6,7,8])  # Mar-Sep in late period
full_year_early = integrated(early, list(range(12)))  # 12-month rule
full_year_late = integrated(late, list(range(12)))

print("ILLUSTRATIVE profile (reviewer-chosen, not satellite data)")
print(f"fixed Apr-Sep window, early integrated LAI: {fixed_early}")
print(f"fixed Apr-Sep window, late integrated LAI: {fixed_late}")
print(f"fixed-window change (season lengthened outside window): {fixed_late-fixed_early}")
print(f"moving Mar-Sep window, late integrated LAI: {moving_late}")
print(f"moving-window change vs early fixed: {moving_late-fixed_early}")
print(f"12-month window, early integrated LAI: {full_year_early}")
print(f"12-month window, late integrated LAI: {full_year_late}")
print(f"12-month-window change: {full_year_late-full_year_early}")
