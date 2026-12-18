# Standalone check of Section 3.5 / Table 2 in ChatEval (Topical-Chat).
# All numbers below are hardcoded from Table 2 of the paper.
# The Table 2 caption instructs: ChatGPT settings should be compared with
# G-EVAL-3.5, and GPT-4 settings should be compared with G-EVAL-4.
# Dimensions in order: Naturalness, Coherence, Engagingness, Groundedness.
dims = ["Naturalness", "Coherence", "Engagingness", "Groundedness"]

geval35_rho = [0.539, 0.544, 0.691, 0.567]
geval35_tau = [0.532, 0.519, 0.660, 0.586]
geval4_rho = [0.565, 0.605, 0.631, 0.551]
geval4_tau = [0.549, 0.594, 0.627, 0.531]

chatgpt_sa_rho = [0.474, 0.527, 0.599, 0.576]
chatgpt_sa_tau = [0.421, 0.482, 0.549, 0.558]
chatgpt_ma_rho = [0.441, 0.500, 0.664, 0.602]
chatgpt_ma_tau = [0.396, 0.454, 0.607, 0.583]

gpt4_ma_rho = [0.630, 0.619, 0.765, 0.722]
gpt4_ma_tau = [0.571, 0.561, 0.695, 0.700]

def mean(x):
    return sum(x) / len(x)

def show(label, a_rho, b_rho, a_tau, b_tau, a_avg_rho, b_avg_rho, a_avg_tau, b_avg_tau):
    print(label)
    for i, d in enumerate(dims):
        print(f"  {d}: rho {a_rho[i] - b_rho[i]:+.3f} | tau {a_tau[i] - b_tau[i]:+.3f}")
    # Average line uses the Average column printed in Table 2 (dimension
    # means recomputed from the rounded cells can differ by 0.001).
    print(f"  Average (Table 2 Average column): rho {a_avg_rho - b_avg_rho:+.3f} | tau {a_avg_tau - b_avg_tau:+.3f}")

# Matched comparison the caption prescribes for the ChatGPT backbone.
show("ChatGPT multi-agent minus G-EVAL-3.5:", chatgpt_ma_rho, geval35_rho, chatgpt_ma_tau, geval35_tau,
     0.552, 0.585, 0.510, 0.574)
show("ChatGPT single-agent minus G-EVAL-3.5:", chatgpt_sa_rho, geval35_rho, chatgpt_sa_tau, geval35_tau,
     0.544, 0.585, 0.503, 0.574)
# Contrast with the GPT-4 comparison that Section 3.5 text highlights.
show("GPT-4 multi-agent minus G-EVAL-4:", gpt4_ma_rho, geval4_rho, gpt4_ma_tau, geval4_tau,
     0.684, 0.588, 0.632, 0.575)

print(f"ChatGPT MA relative to G-EVAL-3.5 average: rho {(0.552/0.585-1)*100:+.1f}% | "
      f"tau {(0.510/0.574-1)*100:+.1f}%")
print("Conclusion: ChatGPT multi-agent trails G-EVAL-3.5 on the average for both measures,")
print("on 3 of 4 rho dimensions and on all 4 tau dimensions, even though it beats its own")
print("single-agent ChatGPT version slightly. The GPT-4 average gain (+0.096/+0.057) does hold.")
