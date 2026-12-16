# Table 4 in the paper (JFT test set): specialists covering the correct class,
# number of test examples, delta in top-1 correct, relative accuracy change (%).
rows = [
    (1, 141993, 1421, 3.4),
    (2, 67161, 1572, 7.4),
    (3, 38801, 1124, 8.8),
    (4, 26298, 835, 10.5),
    (5, 16474, 561, 11.1),
    (6, 10682, 362, 11.3),
    (7, 7376, 232, 12.8),
    (8, 4703, 182, 13.6),
    (9, 4706, 208, 16.6),
    ("10 or more", 9082, 324, 14.1),
]
print("Implied baseline accuracy before specialists, by group:")
accs = []
for cover, n, delta, rel in rows:
    baseline_correct = delta / (rel / 100.0)
    acc = baseline_correct / n * 100.0
    accs.append(acc)
    print(f"cover={cover}: baseline_correct~{baseline_correct:.1f}, baseline_accuracy~{acc:.2f}%")
print(f"baseline accuracy range: {min(accs):.2f}% to {max(accs):.2f}% (spread {max(accs)-min(accs):.2f} percentage points)")
print("relative change at 9 covering specialists: 16.6%")
print("relative change at 10 or more covering specialists: 14.1%")
print(f"change from 9 to 10-or-more: {14.1 - 16.6:.1f} percentage points")
