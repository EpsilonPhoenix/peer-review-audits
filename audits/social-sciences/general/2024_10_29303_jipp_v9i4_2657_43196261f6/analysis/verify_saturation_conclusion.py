# Sentences hardcoded from the paper (Abstract and KESIMPULAN/Conclusion).
abstract_sentence = "sementara penelitian kualitatif mengandalkan prinsip saturasi data"
conclusion_sentence = "Sedangkan pada penelitian kualitatif tidak ditentukan berdasarkan prinsip saturasi data"

abstract_relies_on_saturation = "mengandalkan prinsip saturasi" in abstract_sentence
conclusion_not_determined_by_saturation = "tidak ditentukan berdasarkan prinsip saturasi" in conclusion_sentence

print(f"abstract_relies_on_saturation={abstract_relies_on_saturation}")
print(f"conclusion_not_determined_by_saturation={conclusion_not_determined_by_saturation}")
print(f"direct_contradiction={abstract_relies_on_saturation and conclusion_not_determined_by_saturation}")
