# Cross-table audit: Table 5 vs Table 3 (Places row) and H3D vs Pet duplication
table3_places = {"VOC07": 68.5, "MIT": 69.3, "H3D": 68.0, "UIUC": 88.8, "Pet": 49.9, "Flower": 82.4, "Oxf.": 70.0, "Scul.": 44.2}
table5_places = {"VOC07": 68.5, "MIT": 69.3, "H3D": 49.9, "UIUC": 88.8, "Pet": 49.9, "Flower": 82.4, "Oxf.": 70.0, "Scul.": 44.2}
table5_sun = {"VOC07": 57.8, "MIT": 62.6, "H3D": 45.0, "UIUC": 86.3, "Pet": 45.0, "Flower": 75.9, "Oxf.": 64.5, "Scul.": 39.2}

for k in table3_places:
    if table3_places[k] != table5_places[k]:
        print(f"MISMATCH Places {k}: Table3={table3_places[k]} vs Table5={table5_places[k]} (diff={table5_places[k]-table3_places[k]:.1f})")
print(f"Table5 SUN: H3D={table5_sun['H3D']} == Pet={table5_sun['Pet']} ({table5_sun['H3D']==table5_sun['Pet']})")
print(f"Table5 Places: H3D={table5_places['H3D']} == Pet={table5_places['Pet']} ({table5_places['H3D']==table5_places['Pet']})")
