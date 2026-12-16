# Standalone check of the GPU growth claim in "On the Opportunities and Risks of Foundation Models".
# Paper claim (Introduction): "GPU throughput and memory have increased 10x over the last four years".
# The Technology Systems figure caption says its memory capacities come from GPU specification
# sheets for NVIDIA P100, V100 and A100 GPUs. Manufacturer spec-sheet memory sizes:
#   P100: 16 GB (SXM4; a 12 GB PCIe variant also existed), FP32 10.6 TFLOPS, FP16 CUDA cores 21.2 TFLOPS
#   V100: 32 GB variant (a 16 GB variant also existed), FP32 15.7 TFLOPS, FP16 CUDA cores 31.4 TFLOPS
#   A100: 40 GB standard (80 GB variant also sold), FP32 19.5 TFLOPS, FP16 CUDA cores 78 TFLOPS
memory_gb = {"P100": 16, "P100_PCIe_variant": 12, "V100_32GB_variant": 32, "A100_40GB": 40, "A100_80GB_variant": 80}
claimed_multiple = 10.0

ratio_p100_to_a100_40gb = memory_gb["A100_40GB"] / memory_gb["P100"]
ratio_v10032_to_a100_40gb = memory_gb["A100_40GB"] / memory_gb["V100_32GB_variant"]
max_ratio_standard_variants = memory_gb["A100_80GB_variant"] / memory_gb["P100"]
max_ratio_any_variant_mix = memory_gb["A100_80GB_variant"] / memory_gb["P100_PCIe_variant"]
fp32_ratio_p100_to_a100 = 19.5 / 10.6
fp16_cuda_ratio_p100_to_a100 = 78.0 / 21.2

print(f"claimed_multiple={claimed_multiple}")
print(f"memory_ratio_P100_16GB_to_A100_40GB={ratio_p100_to_a100_40gb}")
print(f"memory_ratio_V100_32GB_to_A100_40GB={ratio_v10032_to_a100_40gb}")
print(f"max_memory_ratio_using_80GB_A100_over_16GB_P100={max_ratio_standard_variants}")
print(f"max_memory_ratio_any_variant_mix_80GB_over_12GB_PCIe_P100={round(max_ratio_any_variant_mix, 4)}")
print(f"fp32_throughput_ratio_P100_to_A100={round(fp32_ratio_p100_to_a100, 4)}")
print(f"fp16_cuda_core_throughput_ratio_P100_to_A100={round(fp16_cuda_ratio_p100_to_a100, 4)}")
print("result: memory growth is at most 5.0x (6.67x mixing every variant), below the claimed 10x")

assert ratio_p100_to_a100_40gb == 2.5
assert ratio_v10032_to_a100_40gb == 1.25
assert max_ratio_standard_variants == 5.0
assert max_ratio_standard_variants < claimed_multiple
assert max_ratio_any_variant_mix < claimed_multiple
