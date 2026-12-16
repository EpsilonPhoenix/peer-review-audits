# Standalone check of the CLIP robustness example in the Technology Robustness
# section of "On the Opportunities and Risks of Foundation Models".
# Paper claim: "both CLIP and a standard ResNet50 obtain 76% accuracy on ImageNet,
# but CLIP achieves 6% higher accuracy on ImageNetV2 and 35% higher accuracy on
# ImageNet Sketch".
# Cited source: Radford et al., CLIP paper, Figure 13 (right-hand table and caption).
# That comparison is the best zero-shot CLIP model, ViT-L/14@336px, versus ResNet-101
# (a model with the same ImageNet validation performance), NOT a ResNet50 comparison:
#   ImageNet:       ResNet-101 76.2, CLIP ViT-L/14@336px 76.2, difference 0.0 points
#   ImageNetV2:     ResNet-101 64.3, CLIP ViT-L/14@336px 70.1, difference +5.8 points
#   ImageNet Sketch: ResNet-101 25.2, CLIP ViT-L/14@336px 60.2, difference +35.0 points
resnet101_imagenet = 76.2
clip_vitl_imagenet = 76.2
resnet101_imagenetv2 = 64.3
clip_vitl_imagenetv2 = 70.1
resnet101_sketch = 25.2
clip_vitl_sketch = 60.2

paper_claimed_v2_gain_percent = 6
paper_claimed_sketch_gain_percent = 35
paper_named_comparator = "ResNet50"
source_named_comparator = "ResNet-101"
source_named_clip_model = "ViT-L/14@336px"
paper_named_clip_model = "CLIP (unspecified variant)"

source_v2_gain = round(clip_vitl_imagenetv2 - resnet101_imagenetv2, 1)
source_sketch_gain = round(clip_vitl_sketch - resnet101_sketch, 1)
source_imagenet_difference = round(clip_vitl_imagenet - resnet101_imagenet, 1)

print(f"source_imagenet_difference_points={source_imagenet_difference}")
print(f"source_imagenetv2_gain_points={source_v2_gain}")
print(f"source_sketch_gain_points={source_sketch_gain}")
print(f"paper_claimed_gains_percent_v2={paper_claimed_v2_gain_percent} sketch={paper_claimed_sketch_gain_percent}")
print(f"paper_named_comparator={paper_named_comparator!r} source_named_comparator={source_named_comparator!r}")
print(f"paper_named_clip_model={paper_named_clip_model!r} source_named_clip_model={source_named_clip_model!r}")
print("result: the paper's rounded 6 and 35 gains match the ViT-L/14@336px vs ResNet-101 table, not a ResNet50 comparison")

assert source_imagenet_difference == 0.0
assert source_v2_gain == 5.8
assert source_sketch_gain == 35.0
assert round(source_v2_gain) == paper_claimed_v2_gain_percent
assert round(source_sketch_gain) == paper_claimed_sketch_gain_percent
assert paper_named_comparator != source_named_comparator
