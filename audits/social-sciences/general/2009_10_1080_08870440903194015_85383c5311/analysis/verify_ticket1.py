# Study 2 Results text for Figure 2: Behavioural saturation after 15 interviews,
# Normative after 14, Control after 13 with one further Control belief at interview 14.
# Study 2 General Discussion: Behavioural after 15, Normative after 13, Control after 14,
# claiming 1 missed shared belief out of 35.
results_stop = {"Behavioural": 15, "Normative": 14, "Control": 13}
discussion_stop = {"Behavioural": 15, "Normative": 13, "Control": 14}
# Interview at which each construct reached its final total in the Results text:
# Behavioural reached 14 total by interview 12, Normative reached 9 by interview 11,
# Control reached 12 only at interview 14.
final_total_reached = {"Behavioural": 12, "Normative": 11, "Control": 14}
total_shared = 35

def missed(stops):
    return sum(1 for name, stop in stops.items() if final_total_reached[name] > stop)

print(f"Results stops: {results_stop}")
print(f"Discussion stops: {discussion_stop}")
earliest_normative = final_total_reached["Normative"] + 3
print(f"Normative last new at interview {final_total_reached['Normative']}; earliest saturation under 10+3 rule = {earliest_normative}")
print(f"Discussion Normative stop = {discussion_stop['Normative']} (no-new interviews after 11: {discussion_stop['Normative'] - final_total_reached['Normative']})")
m_results = missed(results_stop)
m_discussion = missed(discussion_stop)
print(f"Missed under Results stops: {m_results} of {total_shared} = {m_results/total_shared*100:.3f}%")
print(f"Missed under Discussion stops: {m_discussion} of {total_shared} = {m_discussion/total_shared*100:.3f}%")
print("Conclusion: Discussion transposes Normative (14->13) and Control (13->14); its own stops imply 0 missed, not 1.")
