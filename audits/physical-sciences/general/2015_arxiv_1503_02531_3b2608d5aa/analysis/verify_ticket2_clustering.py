# Numbers stated in the paper: 15,000 JFT labels; 61 specialists;
# 300 classes per specialist.
total_labels = 15000
specialists = 61
classes_each = 300
slots = specialists * classes_each
print(f"specialist-class slots: {specialists} x {classes_each} = {slots}")
print(f"total labels: {total_labels}")
print(f"excess of slots over labels: {slots - total_labels}")
print(f"average classes per group if 15,000 labels were partitioned into {specialists} disjoint groups: {total_labels / specialists:.2f}")
print("A disjoint partition cannot have 61 groups of 300 distinct classes from 15,000 labels, because that would need 18,300 distinct labels.")
