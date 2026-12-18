# Standalone check of the statement that TorchVision NMS is faster than Fast NMS.
# Values copied directly from the paper's YOLO v3 NMS comparison table.
fast_fps, fast_ms = 71.9, 13.9
torch_fps, torch_ms = 69.0, 14.5
cluster_fps, cluster_ms = 65.4, 15.3
print(f"Fast NMS:       {fast_fps} FPS, {fast_ms} ms")
print(f"TorchVision:    {torch_fps} FPS, {torch_ms} ms")
print(f"Cluster-NMS:    {cluster_fps} FPS, {cluster_ms} ms")
print(f"Fast minus TorchVision = {fast_fps-torch_fps:+.1f} FPS, {fast_ms-torch_ms:+.1f} ms")
print(f"TorchVision minus Cluster-NMS = {torch_fps-cluster_fps:+.1f} FPS, {torch_ms-cluster_ms:+.1f} ms")
print("TorchVision is faster than Cluster-NMS, but slower than Fast NMS in this table.")
