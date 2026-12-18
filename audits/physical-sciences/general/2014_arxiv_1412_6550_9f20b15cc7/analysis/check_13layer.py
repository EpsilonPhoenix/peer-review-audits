# Standalone check: stated depth-experiment design vs the 13-layer claim.
# Text: networks have 3, 5, 7 or 9 convolutional layers, followed by a fully-connected
# layer and a softmax layer (2 further layers). Architecture table headers are
# 5, 7, 9 and 11 layers. The text also claims HT trains 13-layer networks at 30M.
conv_layers_in_design = [3, 5, 7, 9]
extra_layers_fc_softmax = 2
total_layers_in_design = [c + extra_layers_fc_softmax for c in conv_layers_in_design]
claimed_ht_layers_at_30m = 13
print(f"conv layers in stated design: {conv_layers_in_design}")
print(f"total layers (conv + fc + softmax): {total_layers_in_design}")
print(f"maximum total layers in design: {max(total_layers_in_design)}")
print(f"claimed HT layers at 30M: {claimed_ht_layers_at_30m}")
print(f"excess of claim over design maximum: {claimed_ht_layers_at_30m - max(total_layers_in_design)} layers")
