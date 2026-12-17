# Results text introducing Table 3 cites reference 18 for the TRIPOD+AI for Abstracts statement.
# Reference-list entry 18 in the same paper is hard-coded below.
in_text_use = "TRIPOD+AI for Abstracts statement18 is revised (TRIPOD-LLM for Abstracts)"
ref18 = "Wang, A. et al. GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding."
mentions_tripod_or_abstracts = ("TRIPOD" in ref18) or ("abstract" in ref18.lower())
print(f"in_text_use={in_text_use!r}")
print(f"ref18={ref18!r}")
print(f"ref18_mentions_tripod_or_abstracts={mentions_tripod_or_abstracts}")
print("MISMATCH" if not mentions_tripod_or_abstracts else "MATCH")
