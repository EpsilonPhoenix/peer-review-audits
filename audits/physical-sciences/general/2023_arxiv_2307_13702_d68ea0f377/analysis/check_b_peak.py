# Counts hardcoded from the paper's Standard Tasks text:
# 8 tasks in total; 13B changes its answer more often than 175B on 7/8 tasks;
# 13B is the most faithful on 6/8 tasks (all but AQuA and LogiQA), i.e. more
# faithful than smaller models on those 6 tasks.
tasks = 8
peak_at_13b = 6
exceptions = 2
more_change_13b_than_175b = 7
print(f"tasks={tasks} peak_at_13B={peak_at_13b} exceptions={exceptions}")
print(f"13B most-faithful share={peak_at_13b/tasks:.3f}")
print(f"13B changes answer more than 175B: {more_change_13b_than_175b}/{tasks} = {more_change_13b_than_175b/tasks:.3f}")
print("For the 6 peak tasks the full-range pattern rises to 13B then falls to 175B (inverted-U), not a monotonic worsening over the full sweep.")
