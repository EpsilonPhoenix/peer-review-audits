# Standalone encoding of what each Table 5 ablation actually changes,
# based on the definitions in the "Effectiveness of core designs" text.
# Component changes hardcoded from the paper text (see quotes in the ticket):
# row 1: prompt pool removed AND "uses a single prompt to train sequentially"
#        -> with one prompt there is no pool to select from, so instance-wise
#           prompt selection and learnable keys are also gone.
# row 2: learnable key removed AND "directly uses mean of prompts as keys"
#        -> keys become a derived function of the prompts, so gradients from
#           the key-matching loss flow into prompts instead of separate keys.
# row 3: diversified selection removed; that selection is the training-time
#        task-boundary prior (prompt-frequency table from previous tasks),
#        applied only in the 5-datasets experiments.
# Table 5 accuracies hardcoded: full 81.14; w/o pool 51.96; w/o KV 58.33; w/o diversified 62.26.
full_acc = 81.14
variants = [
    ("w/o prompt pool", 51.96, ["prompt pool", "selection among prompts", "learnable keys"]),
    ("w/o key-value pair", 58.33, ["learnable keys", "key source (now mean of prompts; loss gradient rerouted to prompts)"]),
    ("w/o diversified selection", 62.26, ["diversified selection", "training-time task-boundary prior (only used on 5-datasets)"]),
]
datasets_ablated = ["5-datasets"]
print(f"Datasets with component ablations in Table 5: {datasets_ablated} (1 dataset)")
for name, acc, changed in variants:
    print(f"{name}: acc={acc:.2f}, drop vs full={full_acc - acc:.2f} points; "
          f"components changed together ({len(changed)}): {'; '.join(changed)}")
print("Conclusion: each row switches off more than its label names, and the prompt-pool "
      "and key-value designs (used in every setting) are ablated on 5-datasets only, "
      "so Table 5 cannot isolate single-component effects or support a general claim.")
