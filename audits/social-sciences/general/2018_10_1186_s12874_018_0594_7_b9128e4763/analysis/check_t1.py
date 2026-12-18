# Table 2 in the paper: articles giving two justifications by journal are BMJ 2, BJHP 8, SHI 5.
# Row totals: one=42, two (Table 2)=15, three=1, four=2; justifying articles total=60.
# Results text says "fourteen studies (25%) provided two distinct justifications".
one = 42
two_text = 14
two_table_rows = 2 + 8 + 5
three = 1
four = 2
print(f"Table 2 two-justification rows sum: 2+8+5 = {two_table_rows}")
print(f"Articles using text number fourteen: 42+14+1+2 = {one + two_text + three + four} (reported total is 60)")
print(f"Articles using Table 2 number 15: 42+15+1+2 = {one + two_table_rows + three + four}")
print(f"14/60*100 = {14/60*100:.1f}% ; 15/60*100 = {15/60*100:.1f}% ; 25% of 60 = {0.25*60:.0f}")
print(f"Total justifications using fourteen: 42*1+14*2+1*3+2*4 = {42*1 + two_text*2 + three*3 + four*4} (Table 3 total is 83)")
print(f"Total justifications using 15: 42*1+15*2+1*3+2*4 = {42*1 + two_table_rows*2 + three*3 + four*4}")
