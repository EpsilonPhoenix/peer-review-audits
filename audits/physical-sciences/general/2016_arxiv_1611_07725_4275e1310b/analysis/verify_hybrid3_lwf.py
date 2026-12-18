# Standalone check. Numbers hardcoded from Table tab:details1
# (Average multi-class accuracy on iCIFAR-100) in the paper.
batch_sizes = [2, 5, 10, 20, 50]
hybrid1 = [36.6, 50.9, 59.3, 65.6, 68.2]
hybrid3 = [57.0, 56.7, 58.1, 60.5, 61.5]
lwf_mc = [11.7, 32.6, 44.4, 54.4, 64.5]

# Components coded from the paper's Differential Analysis definitions:
# (stored examples used in representation learning, distillation loss,
#  prototype classification instead of network-output classification)
methods = {
    "hybrid1": (True, True, False),
    "hybrid3": (True, False, False),
    "LwF.MC": (False, True, False),
}
component_names = [
    "stored examples in representation learning",
    "distillation loss",
    "prototype classification",
]

def differing_components(first, second):
    return [
        component_names[i]
        for i in range(3)
        if methods[first][i] != methods[second][i]
    ]

for batch, h1, h3, lwf in zip(batch_sizes, hybrid1, hybrid3, lwf_mc):
    print(
        f"batch={batch}: hybrid3-LwF.MC={h3 - lwf:+.1f} points; "
        f"hybrid1-LwF.MC={h1 - lwf:+.1f} points"
    )

print("hybrid3 vs LwF.MC differing components:", differing_components("hybrid3", "LwF.MC"))
print("hybrid1 vs LwF.MC differing components:", differing_components("hybrid1", "LwF.MC"))
print("Reversal at 50 classes per batch (hybrid3 < LwF.MC):", hybrid3[-1] < lwf_mc[-1])
