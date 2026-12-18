# Values hardcoded from the runtime table "3D detector runtime"
# (32 proposals, 1024 segmentation points, 512 box-estimation points).
v1_components = [60, 18, 10]
v2_components = [60, 88, 19]
v1_total = sum(v1_components)
v2_total = sum(v2_components)
print("v1 components sum ms =", v1_total)
print("v2 components sum ms =", v2_total)
print("v1 frames per second =", round(1000 / v1_total, 2))
print("v2 frames per second =", round(1000 / v2_total, 2))
print("implied ms per frame at 5 fps =", round(1000 / 5, 2))
print("gap between 5 fps budget and v2 total ms =", round(1000 / 5 - v2_total, 2))
