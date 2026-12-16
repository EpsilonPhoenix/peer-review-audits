# Standalone check of the two descriptions of Figure 4(a) in the paper.
# Figure 4 caption: aggregate of 3 workers, majority vote.
# Annotation Performance Analysis text: union of workers, and 5 workers match most experts.
caption_workers = 3
text_workers = 5
caption_rule = "majority vote"
text_rule = "union"

print(f"Caption: {caption_workers} workers, {caption_rule}")
print(f"Text: {text_workers} workers, {text_rule}")
print(f"Worker counts match: {caption_workers == text_workers}")
print(f"Aggregation rules match: {caption_rule == text_rule}")
