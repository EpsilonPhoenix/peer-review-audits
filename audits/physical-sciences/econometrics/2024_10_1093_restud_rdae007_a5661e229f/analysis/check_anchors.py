text=open("parsed/paper.md",encoding="utf-8").read()
candidates=[
# Prop3 sign typo
"weight (−1/2). Thus, larger long-run effects make the coefficient smaller.",
"= (YB2 −YA2) −1",
"2(YB1 −YA1) −1",
"2(YB3 −YA3).18",
"τ static = τA2 + 1",
"(YA2 −YA1) −(YB2 −YB1)",
# Prop6
"Proposition 6 (Imputation representation for all unbiased estimators).",
"For every treated observation, estimate expected untreated potential outcomes",
"using data from the untreated observations only.",
"τA4 −τB4 would be identified (by (YA4 −YB4) −(YA1 −YB1)), even though neither τA4 nor τB4 is identified.",
"We assume throughout that τw = w′",
"Applying any weights to the imputed causal effects yields the efficient estimator for the corresponding",
]
for c in candidates:
    print(c in text, repr(c))
