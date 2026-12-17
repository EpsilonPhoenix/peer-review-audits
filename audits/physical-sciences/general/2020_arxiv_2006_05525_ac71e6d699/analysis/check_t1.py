
# Standalone check for Ticket 1. Numbers/headers are transcribed from the
# CIFAR10 table (Table 5) and CIFAR100 table (Table 6) in the survey.
headers = ["Methods", "Knowledge", "Teacher (baseline)", "Student (baseline)", "Accuracies"]
efficiency_terms = ["parameter", "flop", "latency", "memory", "energy", "throughput", "model size", "inference time", "training time"]
efficiency_columns = [h for h in headers if any(t in h.lower() for t in efficiency_terms)]
print(f"efficiency_columns={len(efficiency_columns)}/{len(headers)} headers={headers}")

# Rows where teacher and student have the identical architecture name.
# Format: (dataset, method, teacher_arch, teacher_baseline_pct, student_arch, student_baseline_pct, distilled_pct)
same_architecture_rows = [
    ("CIFAR10", "DML", "ResNet32", 92.47, "ResNet32", 92.47, 92.68),
    ("CIFAR10", "ACNs", "ResNet14", 90.66, "ResNet14", 90.66, 92.09),
    ("CIFAR10", "ACNs", "VGG11", 91.25, "VGG11", 91.25, 92.65),
    ("CIFAR10", "ACNs", "AlexNet", 73.24, "AlexNet", 73.24, 78.57),
    ("CIFAR100", "ACNs", "ResNet14", 66.88, "ResNet14", 66.88, 68.40),
    ("CIFAR100", "ACNs", "VGG11", 67.38, "VGG11", 67.38, 70.11),
    ("CIFAR100", "ACNs", "AlexNet", 39.45, "AlexNet", 39.45, 46.27),
]
for dataset, method, tarch, tbase, sarch, sbase, distilled in same_architecture_rows:
    print(f"{dataset} {method}: teacher={tarch} ({tbase:.2f}%) student={sarch} ({sbase:.2f}%) baseline_difference={sbase-tbase:.2f} distilled={distilled:.2f}% same_architecture={tarch == sarch}")

total_data_rows = 29 + 44  # 29 method rows in CIFAR10 table + 44 in CIFAR100 table, excluding section/header rows
print(f"same_architecture_rows_counted={len(same_architecture_rows)}")
print(f"total_data_rows_cifar10_plus_cifar100={total_data_rows}")
print(f"same_architecture_share={len(same_architecture_rows)}/{total_data_rows}={len(same_architecture_rows)/total_data_rows:.3f}")
