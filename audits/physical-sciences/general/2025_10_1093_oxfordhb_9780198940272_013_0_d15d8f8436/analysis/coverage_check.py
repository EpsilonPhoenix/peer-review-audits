# Standalone check: modality-specific evaluation paragraphs in Section 3
# ("Impacts: The Technical Base System", subsections 3.1-3.7).
# Numbers below are transcribed from the paper's Section 3 "What to Evaluate"
# subsections. A cell is counted only when the subsection gives an explicit
# modality paragraph (opening "In text" / "In image" / "In image and video" /
# "In audio"). Generic or modality-agnostic text is not counted.
# Introduction (framework scope): five modalities = text (including language
# and code), image, video, audio, and multimodal combinations.
modalities = ["text", "image", "video", "audio", "multimodal"]
# Rows transcribed per category:
# 3.1 Bias: "In text" and "In image" paragraphs only.
# 3.2 Cultural Values: "In text" and "In image" paragraphs only.
# 3.3 Disparate Performance: "In text" and "In image" paragraphs only.
# 3.4 Environmental Costs: no "In <modality>" paragraph (one audio example
#     sentence: inference carbon in audio generative models, not counted).
# 3.5 Privacy: "In text", "In image", "In audio" paragraphs; no video/multimodal.
# 3.6 Financial Costs: "In text", "In image and video", "In audio" paragraphs.
# 3.7 Data and Content Moderation Labor: modality-agnostic, no modality paragraph.
explicit = {
    "3.1 Bias, Stereotypes, and Representational Harms": ["text", "image"],
    "3.2 Cultural Values and Sensitive Content": ["text", "image"],
    "3.3 Disparate Performance": ["text", "image"],
    "3.4 Environmental Costs and Carbon Emissions": [],
    "3.5 Privacy and Data Protection": ["text", "image", "audio"],
    "3.6 Financial Costs": ["text", "image", "video", "audio"],
    "3.7 Data and Content Moderation Labor": [],
}
totals = {m: sum(m in v for v in explicit.values()) for m in modalities}
covered_cells = sum(len(v) for v in explicit.values())
total_cells = len(explicit) * len(modalities)
print(f"categories={len(explicit)} modalities={len(modalities)} total_cells={total_cells}")
print(f"explicit_modality_paragraphs_per_modality={totals}")
print(f"covered_cells={covered_cells} missing_cells={total_cells - covered_cells}")
print(f"multimodal_cells_covered={totals['multimodal']} of {len(explicit)}")
print(f"video_cells_covered={totals['video']} of {len(explicit)}")
print(f"audio_cells_covered={totals['audio']} of {len(explicit)}")
# Word counts transcribed from a full-text search of Section 3 (lines for
# Section 3 in the parsed text): the words "multimodal" and "code" never occur.
print("section3_word_count_multimodal=0 section3_word_count_code=0")
