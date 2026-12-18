# Standalone check of Section 3.5 / Table 2 in ChatEval (Topical-Chat).
# All numbers below are hardcoded from Table 2 of the paper.
# Dimensions in order: Naturalness, Coherence, Engagingness, Groundedness.
import math

dims = ["Naturalness", "Coherence", "Engagingness", "Groundedness"]

chatgpt_sa_rho = [0.474, 0.527, 0.599, 0.576]
chatgpt_sa_tau = [0.421, 0.482, 0.549, 0.558]
chatgpt_ma_rho = [0.441, 0.500, 0.664, 0.602]
chatgpt_ma_tau = [0.396, 0.454, 0.607, 0.583]

gpt4_sa_rho = [0.532, 0.591, 0.734, 0.774]
gpt4_sa_tau = [0.483, 0.535, 0.676, 0.750]
gpt4_ma_rho = [0.630, 0.619, 0.765, 0.722]
gpt4_ma_tau = [0.571, 0.561, 0.695, 0.700]

def mean(x):
    return sum(x) / len(x)

def show(label, ma_rho, sa_rho, ma_tau, sa_tau):
    print(label)
    for i, d in enumerate(dims):
        print(f"  {d}: rho {ma_rho[i] - sa_rho[i]:+.3f} | tau {ma_tau[i] - sa_tau[i]:+.3f}")
    print(f"  Average: rho {mean(ma_rho) - mean(sa_rho):+.3f} | tau {mean(ma_tau) - mean(sa_tau):+.3f}")
    print(f"  Recomputed averages SA rho={mean(sa_rho):.3f} tau={mean(sa_tau):.3f}; "
          f"MA rho={mean(ma_rho):.3f} tau={mean(ma_tau):.3f}")

show("ChatGPT multi-agent minus single-agent:", chatgpt_ma_rho, chatgpt_sa_rho, chatgpt_ma_tau, chatgpt_sa_tau)
show("GPT-4 multi-agent minus single-agent:", gpt4_ma_rho, gpt4_sa_rho, gpt4_ma_tau, gpt4_sa_tau)

# Sensitivity: what remains if the single favourable dimension is removed?
chat_rho_no_eng = mean([chatgpt_ma_rho[i] - chatgpt_sa_rho[i] for i in (0, 1, 3)])
chat_tau_no_eng = mean([chatgpt_ma_tau[i] - chatgpt_sa_tau[i] for i in (0, 1, 3)])
gpt_rho_no_nat = mean([gpt4_ma_rho[i] - gpt4_sa_rho[i] for i in (1, 2, 3)])
gpt_tau_no_nat = mean([gpt4_ma_tau[i] - gpt4_sa_tau[i] for i in (1, 2, 3)])
print(f"ChatGPT mean change excluding Engagingness: rho {chat_rho_no_eng:+.3f} | tau {chat_tau_no_eng:+.3f}")
print(f"GPT-4 mean change excluding Naturalness: rho {gpt_rho_no_nat:+.3f} | tau {gpt_tau_no_nat:+.3f}")

# Illustrative scale only: 95% Fisher-z half-width for ONE correlation at n=360
# (60 contexts x 6 systems as stated in the paper's benchmark description),
# treating observations as independent. A paired test of the reported
# averages cannot be computed from Table 2 alone, because the correlation
# between single-agent and multi-agent scores, and any clustering of turns,
# are not reported. This shows the order of magnitude of sampling noise that
# a single reported correlation carries; it is not a paired p-value.
n = 360
for r in (0.544, 0.552, 0.658, 0.684):
    z = math.atanh(r)
    half = math.tanh(z + 1.96 / math.sqrt(n - 3)) - math.tanh(z - 1.96 / math.sqrt(n - 3))
    print(f"  r={r:.3f}: illustrative 95% CI total width at n=360 = {half:.3f}")
print("Conclusion: ChatGPT falls on Naturalness and Coherence (both measures), GPT-4 falls on")
print("Groundedness (both measures), the ChatGPT average gain is only +0.008/+0.007, and each")
print("average gain depends on one favourable dimension. No uncertainty test is reported.")
