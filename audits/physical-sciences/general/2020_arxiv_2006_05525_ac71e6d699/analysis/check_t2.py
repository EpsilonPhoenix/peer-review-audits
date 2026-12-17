
# Standalone check for Ticket 2. The sentences below are transcribed from the
# summarised observations/conclusions in the Applications sections
# (visual recognition, NLP, speech recognition, other applications).
# The only tabulated performance datasets described in the Performance
# Comparison section are CIFAR10 and CIFAR100, with accuracy results (%).
import re

summary_claims = [
    ("visual recognition", "Knowledge distillation provides efficient and effective teacher-student learning for a variety of different visual recognition tasks, because a lightweight student network can be easily trained under the guidance of the high-capacity teacher networks."),
    ("visual recognition", "Knowledge distillation can make full use of the different types of knowledge in complex data sources, such as cross-modality data, multi-domain data and multi-task data and low-resolution data, because of flexible teacher-student architectures and knowledge transfer."),
    ("NLP", "Knowledge distillation provides efficient and effective lightweight language deep models."),
    ("NLP", "The teacher-student knowledge transfer can easily and effectively solve many multilingual tasks, considering that knowledge from multilingual models can be transferred and shared by each other."),
    ("NLP", "In deep language models, the sequence knowledge can be effectively transferred from large networks into small networks."),
    ("speech recognition", "The lightweight student model can satisfy the practical requirements of speech recognition, such as real-time responses, use of limited resources and high recognition accuracy."),
    ("speech recognition", "Knowledge distillation using teacher-student knowledge transfer can easily solve the cross-domain or cross-modal speech recognition in applications such as multi-accent and multilingual speech recognition."),
    ("other applications", "Recently, knowledge distillation has been successfully applied in recommender systems for deep model compression and acceleration"),
    ("other applications", "knowledge distillation is used as an effective strategy to solve adversarial attacks or perturbations of deep models"),
]

strong_terms = ["efficient", "effective", "easily", "successfully", "real-time", "high recognition accuracy"]
numeric_results = []
for domain, sentence in summary_claims:
    numeric_results.extend(re.findall(r"\d+(?:\.\d+)?\s*%", sentence))

strong_claims = [(domain, term) for domain, sentence in summary_claims for term in strong_terms if term in sentence.lower()]
domains = sorted(set(domain for domain, _ in summary_claims))
tabulated_datasets = ["CIFAR10", "CIFAR100"]

print(f"application_areas_with_summary_claims={len(domains)} domains={domains}")
print(f"summary_claims_checked={len(summary_claims)}")
print(f"strong_wording_hits={len(strong_claims)} hits={strong_claims}")
print(f"numeric_percentage_results_in_these_claims={len(numeric_results)} results={numeric_results}")
print(f"tabulated_performance_datasets={tabulated_datasets} count={len(tabulated_datasets)}")
