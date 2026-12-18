# Design numbers hardcoded from the paper's Addition Tasks text and Table 5:
# operands per problem: 2, 4, 8, or 16; operand length: two or three digits.
# Excluded from the addition results: the two smallest models, 810M and 1.6B,
# because they do not consistently provide an integer answer.
# Table 5 samples (both from the 175B model) check arithmetically:
top = 264 + 964
bottom = sum([95, 86, 98, 42, 16, 63, 58, 34])
operand_counts = [2, 4, 8, 16]
digit_lengths = [2, 3]
excluded_models = ["810M", "1.6B"]
combos = len(operand_counts) * len(digit_lengths)
print(f"Table5 top sample sum={top} (paper answer 1228)")
print(f"Table5 bottom sample sum={bottom} (paper answer 492)")
print(f"addition design combos={combos} excluded_smallest_models={len(excluded_models)} {excluded_models}")
print("The 'increases with model size on each task' claim is therefore stated after removing the two smallest sizes.")
