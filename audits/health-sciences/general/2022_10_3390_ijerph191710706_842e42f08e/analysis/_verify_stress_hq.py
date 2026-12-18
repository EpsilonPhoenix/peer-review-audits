# Section 3.7 high-quality stress studies [43,44,57] and their Table A1 / Section 3.3 values:
# Gosnell et al. [57]: 8.3% severe or extremely severe stress
# Hammen et al. [43]: 76% moderate or greater stress
# Fimian et al. [44]: 87.1% moderately-to-very stressful
# Section 3.7 reports the median of these three studies as 67.0%.
values = [8.3, 76.0, 87.1]
sorted_values = sorted(values)
median_value = sorted_values[len(values) // 2]
print("sorted values for studies [43,44,57]:", sorted_values)
print(f"median of the three cited studies: {median_value:.1f}%")
print("median reported in Section 3.7: 67.0%")
print(f"difference: {median_value - 67.0:.1f} percentage points")
print(f"reported median matches computed median: {median_value == 67.0}")
print("The 67% figure in Section 3.3 belongs to Proctor et al. [45], which is not one of [43,44,57].")
