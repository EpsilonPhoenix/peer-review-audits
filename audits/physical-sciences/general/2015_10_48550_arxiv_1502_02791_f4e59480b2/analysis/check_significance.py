# Per-task significance check using the paper's own reported numbers.
# Sec. 4.1 calls the "+/-" values standard errors. The paper reports no run
# count, seed list, pairing, or statistical test, so the only calculation a
# reader can do from the tables is the independent-runs z for a difference:
#   z = (mean_DAN - mean_rival) / sqrt(se_DAN^2 + se_rival^2),  |z| > 1.96 ~ 5%.
# All means/SEs below are copied verbatim from Table 1 and Table 2 of the paper.
import math

TASKS1 = ["A->W", "D->W", "W->D", "A->D", "D->A", "W->A"]
TASKS2 = ["A->C", "W->C", "D->C", "C->A", "C->W", "C->D"]
TABLE1 = {
    "TCA": [(21.5, 0.0), (50.1, 0.0), (58.4, 0.0), (11.4, 0.0), (8.0, 0.0), (14.6, 0.0)],
    "GFK": [(19.7, 0.0), (49.7, 0.0), (63.1, 0.0), (10.6, 0.0), (7.9, 0.0), (15.8, 0.0)],
    "CNN": [(61.6, 0.5), (95.4, 0.3), (99.0, 0.2), (63.8, 0.5), (51.1, 0.6), (49.8, 0.4)],
    "LapCNN": [(60.4, 0.3), (94.7, 0.5), (99.1, 0.2), (63.1, 0.6), (51.6, 0.4), (48.2, 0.5)],
    "DDC": [(61.8, 0.4), (95.0, 0.5), (98.5, 0.4), (64.4, 0.3), (52.1, 0.8), (52.2, 0.4)],
    "DAN7": [(63.2, 0.2), (94.8, 0.4), (98.9, 0.3), (65.2, 0.4), (52.3, 0.4), (52.1, 0.4)],
    "DAN8": [(63.8, 0.4), (94.6, 0.5), (98.8, 0.6), (65.8, 0.4), (52.8, 0.4), (51.9, 0.5)],
    "DANSK": [(63.3, 0.3), (95.6, 0.2), (99.0, 0.4), (65.9, 0.7), (53.2, 0.5), (52.1, 0.4)],
    "DAN": [(68.5, 0.4), (96.0, 0.3), (99.0, 0.2), (67.0, 0.4), (54.0, 0.4), (53.1, 0.3)],
}
TABLE2 = {
    "TCA": [(42.7, 0.0), (34.1, 0.0), (35.4, 0.0), (54.7, 0.0), (50.5, 0.0), (50.3, 0.0)],
    "GFK": [(41.4, 0.0), (26.4, 0.0), (36.4, 0.0), (56.2, 0.0), (43.7, 0.0), (42.0, 0.0)],
    "CNN": [(83.8, 0.3), (76.1, 0.5), (80.8, 0.4), (91.1, 0.2), (83.1, 0.3), (89.0, 0.3)],
    "LapCNN": [(83.6, 0.6), (77.8, 0.5), (80.6, 0.4), (92.1, 0.3), (81.6, 0.4), (87.8, 0.4)],
    "DDC": [(84.3, 0.5), (76.9, 0.4), (80.5, 0.2), (91.3, 0.3), (85.5, 0.3), (89.1, 0.3)],
    "DAN7": [(84.7, 0.3), (78.2, 0.5), (81.8, 0.3), (91.6, 0.4), (87.4, 0.3), (88.9, 0.5)],
    "DAN8": [(84.4, 0.3), (80.8, 0.4), (81.7, 0.2), (91.7, 0.3), (90.5, 0.4), (89.1, 0.4)],
    "DANSK": [(84.1, 0.4), (79.9, 0.4), (81.1, 0.5), (91.4, 0.3), (86.9, 0.5), (89.5, 0.3)],
    "DAN": [(86.0, 0.5), (81.5, 0.3), (82.0, 0.4), (92.0, 0.3), (92.0, 0.4), (90.5, 0.2)],
}

def nearest_rival(table, j):
    rivals = [(name, cells[j]) for name, cells in table.items() if name != "DAN"]
    return max(rivals, key=lambda x: x[1][0])

def zval(a, b):
    return (a[0] - b[0]) / math.sqrt(a[1] ** 2 + b[1] ** 2)

for label, tasks, table in (("Table 1", TASKS1, TABLE1), ("Table 2", TASKS2, TABLE2)):
    top = 0
    sig_nearest = 0
    not_top = []
    for j, task in enumerate(tasks):
        dan = table["DAN"][j]
        rname, rval = nearest_rival(table, j)
        z = zval(dan, rval)
        if dan[0] > rval[0]:
            top += 1
        else:
            not_top.append(f"{task} ({rname} {rval[0]:.1f} vs DAN {dan[0]:.1f})")
        if z > 1.96:
            sig_nearest += 1
        print(f"{label} {task}: DAN {dan[0]:.1f}+/-{dan[1]:.1f} vs nearest {rname} {rval[0]:.1f}+/-{rval[1]:.1f}  diff={dan[0]-rval[0]:+.1f}  z={z:+.2f}")
    print(f"{label}: DAN highest point estimate on {top}/6 tasks; beats nearest rival at |z|>1.96 on {sig_nearest}/6; not highest: {not_top}")
print("Combined: DAN beats nearest rival at |z|>1.96 on 4/12 tasks (independent-runs calculation).")
