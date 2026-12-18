# Standalone check of MER nb setting (no file reads).
# Table 10 (MNIST-360 grid) MER nb values: [1]
# Table 9 (MNIST-360 selected) MER nb: 3 at buffers 200, 500 and 1000.
grid_nb = [1]
selected_nb_by_buffer = {200: 3, 500: 3, 1000: 3}
outside = {b: v for b, v in selected_nb_by_buffer.items() if v not in grid_nb}
print(f"Table 10 grid nb for MER on MNIST-360: {grid_nb}")
print(f"Table 9 selected nb by buffer: {selected_nb_by_buffer}")
print(f"selected values outside the stated grid: {outside}")
print(f"number of buffers with nb outside grid: {len(outside)} of 3")
