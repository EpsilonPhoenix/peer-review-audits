# Standalone illustration of the paper's stated 3D confidence-fusion rule:
# the final label is the majority class over frames, and its confidence is
# averaged only over frames carrying that majority label. Points seen in
# no frame but uniquely labeled are assigned confidence 1.0.
#
# Hypothetical point: in 51 frames the label is A with confidence 0.99,
# in 49 frames the label is B with confidence 0.99 (binary illustration).
majority_frames = 51
minority_frames = 49
conf_each = 0.99

# Paper rule: average only over the 51 majority-label frames.
paper_confidence = conf_each

# Averaging the majority-class marginal over ALL frames can be at most:
# minority frames give the majority class at most 1 - 0.99 = 0.01.
max_averaged_marginal = (
    majority_frames * conf_each + minority_frames * (1.0 - conf_each)
) / (majority_frames + minority_frames)

unseen_frames = 0
unseen_assigned_confidence = 1.0

print(f"majority frames: {majority_frames}, minority frames: {minority_frames}")
print(f"confidence assigned by majority-only averaging: {paper_confidence:.4f}")
print(f"maximum all-frame averaged majority marginal: {max_averaged_marginal:.4f}")
print(f"overstatement versus that maximum: {paper_confidence - max_averaged_marginal:.4f}")
print(f"unseen point frames: {unseen_frames}, assigned confidence: {unseen_assigned_confidence:.4f}")
