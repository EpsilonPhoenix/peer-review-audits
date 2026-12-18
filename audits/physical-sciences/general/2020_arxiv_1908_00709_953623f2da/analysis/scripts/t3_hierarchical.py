# Survey Table 3: Hierarchical-random 96.09% acc, 8 GPU days, 200 GPUs.
# Survey Table 3: Hierarchical-EAS 96.25% acc, 300 GPU days, 200 GPUs.
# Liu et al. (Hierarchical Representations for Efficient Architecture Search, ICLR 2018/arXiv:1711.00436) Table 1:
#  hierarchical random search (200 samples): CIFAR-10 test error 4.04 +/- 0.20
#  hierarchical random search (7000 samples): CIFAR-10 test error 3.91 +/- 0.15
#  hierarchical evolution (7000 samples): CIFAR-10 test error 3.75 +/- 0.12
# Text: computing fitness of one architecture takes 1 hour on a single P100 GPU,
#  using 200 GPUs random search over 200 architectures takes 1 hour wall-clock,
#  evolutionary search over 7000 steps takes 1.5 days wall-clock.
acc_200 = 100 - 4.04
acc_7000 = 100 - 3.91
acc_evolution = 100 - 3.75
cost_200_gpu_days = 200 * 1 / 24
cost_7000_gpu_days = 7000 * 1 / 24
cost_evolution_gpu_days = 200 * 1.5
print(f"Random 200 samples acc = {acc_200:.2f}, cost = 200 GPU-hours = {cost_200_gpu_days:.2f} GPU days (survey cost 8)")
print(f"Random 7000 samples acc = {acc_7000:.2f} (survey accuracy 96.09), cost = 7000 GPU-hours = {cost_7000_gpu_days:.2f} GPU days")
print(f"Evolution acc = {acc_evolution:.2f} (survey 96.25), cost = 200 GPUs x 1.5 days = {cost_evolution_gpu_days:.0f} GPU days (survey 300)")
print(f"Survey cost ratio evolution/random = {300/8:.1f}x, but comparably-sized 7000-sample runs cost ratio = {cost_evolution_gpu_days/cost_7000_gpu_days:.2f}x")
print(f"Survey accuracy gap evolution-random = {96.25-96.09:.2f} pp mixes the 7000-sample accuracy with the 200-sample cost")
