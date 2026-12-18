# Standalone check of Table 5 AU values (Results Step 6, Table 5).
# AU % values transcribed from Table 5, clusters 1-16.
au = {1: 91, 2: 90, 3: 97, 4: 96, 5: 97, 6: 73, 7: 85, 8: 97,
      9: 90, 10: 100, 11: 83, 12: 92, 13: 90, 14: 86, 15: 95, 16: 98}

greater_95 = [k for k, v in au.items() if v > 95]
equal_95 = [k for k, v in au.items() if v == 95]
between_90_and_95_inclusive = [k for k, v in au.items() if 90 <= v <= 95]
below_90 = [k for k, v in au.items() if v < 90]

print("AU values:", au)
print("Clusters with AU > 95:", greater_95, "count =", len(greater_95))
print("Clusters with AU = 95:", equal_95)
print("Clusters with AU between 90 and 95 inclusive:", between_90_and_95_inclusive, "count =", len(between_90_and_95_inclusive))
print("Clusters with AU < 90:", below_90, "count =", len(below_90))
print("Cluster 15 AU =", au[15], "so 15 is not > 95")
