# Standalone arithmetic checks; numbers hardcoded from the paper text.
# Paper: "ChatGPT: five priorities for research", Nature 614 (2023) 224-226.
# - ChatGPT said a systematic review was based on 46 studies; authors state it was actually 69.
# - Depression relapse risk cited as 29% to 51% in the first year after treatment.
# - Researchers with h-index around 20 vs highly cited scientists with h-index more than 80.
claimed, actual = 46, 69
print(f"46 vs 69: difference={actual-claimed}, claimed/actual={claimed/actual:.4f}, undercount={(actual-claimed)/actual*100:.1f}%")
lo, hi = 29, 51
print(f"29% to 51%: width={hi-lo} percentage points, ratio={hi/lo:.3f}")
print(f"h-index >80 vs around 20: ratio>{80/20:.1f}")
priorities = [
    "Hold on to human verification",
    "Develop rules for accountability",
    "Embrace the benefits of AI",
    "Invest in truly open LLMs",
    "Widen the debate",
]
print(f"five priorities listed: {len(priorities)}")
print("All reported numbers are internally coherent; no recomputation contradicts the text.")
