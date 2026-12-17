# Standalone check of the supplementary fixed-step schedule versus the main schedule.
# Numbers hardcoded from the paper:
# - Training Details: batch size 256; main lr 0.01 annealed every 100,000 iterations,
#   stopped after 450,000 iterations; base 1000-class top-1 error 42.5% (accuracy 0.575).
# - Supplement overfitting section: lr 0.0125, annealing after 64,000 iterations,
#   stopped after 200,000 iterations, for every reduced dataset size.
# - 1000 classes; Table S1 accuracy at 1300 examples/class = 0.55176.
# The supplement lists only lr/anneal/stopping changes, so batch 256 is carried over.
# Epoch ratios across dataset sizes (1300/n) do not depend on the batch value.
import math

batch = 256
supp_iters = 200000
anneal_supp = 64000
print("n_per_class dataset_size iterations_per_epoch epochs_at_200k anneal_epoch")
for n in [1300, 1000, 750, 500, 250, 100, 50, 25, 10, 5, 2, 1]:
    dataset = n * 1000
    it_per_epoch = dataset / batch
    epochs = supp_iters * batch / dataset
    anneal_epoch = anneal_supp / it_per_epoch
    print(f"{n} {dataset} {it_per_epoch:.2f} {epochs:.2f} {anneal_epoch:.2f}")
print(f"epochs_ratio_1_vs_1300 = {(supp_iters*batch/1000)/(supp_iters*batch/1300000):.1f}")
print(f"supp_iters_divided_by_main_iters = {supp_iters/450000:.4f}")
main_acc = 1 - 0.425
supp_full_acc = 0.55176
print(f"main_1000class_accuracy = {main_acc:.5f}")
print(f"supp_1300_accuracy = {supp_full_acc:.5f}")
print(f"main_minus_supp_full_accuracy = {main_acc-supp_full_acc:.5f}")
# If annealed repeatedly at the stated intervals:
main_final_lr = 0.01 * (0.1 ** math.floor(450000 / 100000))
supp_final_lr = 0.0125 * (0.1 ** math.floor(200000 / 64000))
print(f"main_final_lr_every_100k = {main_final_lr:.8f}")
print(f"supp_final_lr_every_64k = {supp_final_lr:.8f}")
print(f"supp_final_lr_divided_by_main = {supp_final_lr/main_final_lr:.1f}")
main_epochs_full = 450000 * batch / 1281167
print(f"main_epochs_on_1281167_training_images = {main_epochs_full:.2f}")
