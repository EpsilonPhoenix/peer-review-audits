# Audit Report: AI models collapse when trained on recursively generated data

## Executive Summary

- **Paper ID:** `10_1038_s41586_024_07566_y_1bd0f3e403`
- **Status:** `completed`
- **Authors:** Ilia Shumailov, Zakhar Shumaylov, Yiren Zhao, Nicolas Papernot, Ross Anderson, Yarin Gal
- **Year:** 2024
- **Venue:** Nature
- **Discipline:** Physical Sciences
- **DOI:** `10.1038/s41586-024-07566-y`
- **PMCID:** `PMC11269175`
- **arXiv ID:** `2305.17493`
- **Paper Type:** `empirical_experimental`
- **Identification Strategy:** Controlled computational experiment: iterative fine-tuning chain of OPT-125m on wikitext2 and self-generated continuations (five-way beam search, five independent runs/seeds, two data-retention regimes), supported by theoretical analysis (Markov-chain absorption argument for discrete distributions and a Gaussian recursion theorem, Theorem 3.1).
- **Generated At:** 2026-12-17 19:34:19 UTC

### Models & Submissions

- **`extractor`:** `deepseek-v4.1-flash-max`
- **`reviewer`:** `deepseek-v4.1-flash-max`
- **`meta_reviewer`:** `deepseek-v4.1-flash-max`
- **Submissions:** 4 total (4 passed, 0 failed)

### Verdict & Forensics Counts

| Metric | Count |
| --- | ---: |
| Confirmed Flaws (`CONSENSUS_FLAW`) | 0 |
| Human Adjudication Needed (`DEADLOCKED`) | 0 |
| Withdrawn (`WITHDRAWN`) | 1 |
| Total Tickets | 1 |
| Deterministic Forensics Flags | 0 |

### Extracted Load-Bearing Claims

- **`C1`** [Section 'Model collapse in language models' — 'Five epochs, no original training data' experiment and Fig. 1b (parsed/paper.md line 213)]: Sequentially fine-tuning OPT-125m on model-generated wikitext2 data with no original data retained (five epochs) still lets the model adapt to the task but degrades performance, with the paper reporting a loss of 20 to 28 perplexity points, whereas the model fine-tuned on real wikitext2 data obtains 34 mean perplexity versus a 115 zero-shot baseline (Fig. 1b).
  > We find that training with generated data allows us to adapt to the underlying task, losing some performance, from 20 to 28 perplexity points.
- **`C2`** [Section 'Model collapse in language models' — 'Ten epochs, 10% of original training data preserved' experiment and Fig. 1c (parsed/paper.md line 213)]: Preserving a random 10% of the original training data at each generation (ten epochs) allows better fine-tuning and leads to only minor degradation of performance across generations (Fig. 1c).
  > We find that preservation of the original data allows for better model fine-tuning and leads to only minor degradation of performance.
- **`C3`** [Section 'Theoretical intuition' — 'Multidimensional Gaussian', Theorem 3.1 (Gaussian model collapse) (parsed/paper.md lines 162-202)]: Theorem 3.1 (Gaussian model collapse): when each generation is fit recursively using unbiased sample mean and variance estimators with fixed sample size, the expected squared Wasserstein-2 distance between the nth-generation Gaussian approximation and the original distribution D0 diverges to infinity while the covariance Sigma_n converges almost surely to 0 as n goes to infinity (late-stage collapse to zero variance).
  > In words, this implies that not only does the nth generation approximation diverge arbitrarily far from the original one but it also collapses to be zero variance as the number of generations increases, with probability 1.
- **`C4`** [Section 'Theoretical intuition' — 'Discrete distributions with exact approximation' (parsed/paper.md lines 96-154)]: For discrete distributions with exact functional approximation (F(p)=p), sampling/statistical error alone causes low-probability tails to disappear and the support to shrink, and the Markov chain converges with probability 1 to an absorbing delta-function state; both early model collapse (tail loss) and late model collapse (single mode) must arise in this setting.
  > On the basis of the discussion above, we see how both early model collapse, in which only the low-probability events get cut off, and late stage model collapse, in which the process begins to collapse into a single mode, must arise in the case of discrete distributions with perfect functional approximation.
- **`C5`** [Section 'Model collapse in language models' — 'Ablation: Repetitions' (parsed/paper.md lines 226-231)]: A repetition ablation that adds a repeating penalty of 2.0 to discourage repeated phrases does not prevent model collapse: the models produce lower-scoring continuations, consequent models perform even worse, and for the LLM experiments perplexity doubles compared with the original, leaving models as susceptible to collapse, if not more.
  > In particular, enforcing this for the LLM experiments causes the perplexity to double compared with the original. Models remain as susceptible to model collapse, if not more.

## Deterministic Forensics

No deterministic forensic flags recorded.

## Confirmed Flaws (`CONSENSUS_FLAW` — 0)

No confirmed flaws (`CONSENSUS_FLAW`).

## Human Adjudication Needed (`DEADLOCKED` — 0)

No deadlocked tickets requiring human adjudication.

## Withdrawn Appendix (`WITHDRAWN` — 1)

Preserved for precision auditing, false-positive analysis, and prompt tuning.

<details>
<summary>Expand 1 withdrawn ticket(s)</summary>

### [LOW] Discrete-distribution derivation states the probability of losing a state as 1 - q instead of (1 - q)^M (`tkt_16e7d3011d35`)

- **Verdict:** `WITHDRAWN`
- **Violation Type:** `math_derivation_error`
- **Opened By:** `reviewer` / `deepseek-v4.1-flash-max`

**Summary:** In the 'Discrete distributions with exact approximation' subsection of 'Theoretical intuition', the paper considers a sample of size M from a discrete distribution and a state with probability q, and states that 'the probability of losing information (that is, sampling no data at some generation) is equal to 1 - q'. When M independent samples are drawn, the probability that none of them equals the state is (1 - q)^M, not 1 - q. The two agree only when M = 1. For example, under the paper's own condition q <= 1/M, taking M = 100 and q = 0.01 gives a loss probability of 0.99^100 = 0.366, whereas the paper's 1 - q = 0.99 overstates it by a factor of about 2.7; with M = 10 and q = 0.05 the exact value is 0.95^10 = 0.599 rather than 0.95. The qualitative conclusion that low-probability states can be lost and that the chain eventually absorbs at a delta function is unaffected, because (1 - q)^M remains strictly positive for 0 < q < 1 and finite M. This is a localized mathematical error in the theoretical exposition, not a flaw in the main empirical or qualitative claims.

**Evidence Anchors:**
- **Location:** Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (definition of the sample size M) (`text`)
> Denoting the sample size as M, if we consider state i with probability
- **Location:** Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (claim that the information-loss probability equals 1 - q) (`text`)
> Considering more generally some state i with probability q, using standard conditional probability, we can show that the probability of losing information (that is, sampling no data at some generation) is equal to 1 − q

**Math / Logic Trace:**

Let M be the sample size defined in the same paragraph and let a discrete state i have probability q = p(i) in (0, 1). A generation's dataset consists of M independent draws X_1, ..., X_M from p. The event described in the paper as 'losing information ... sampling no data at some generation' is {X_1 != i, ..., X_M != i}, whose probability by independence is P = (1 - q)^M. The paper asserts P = 1 - q. The identity (1 - q)^M = 1 - q holds for 0 < q < 1 if and only if M = 1; for every M >= 2, (1 - q)^M < 1 - q strictly (e.g., M = 100, q = 0.01: 0.99^100 = 0.366032 vs 0.99; M = 10, q = 0.05: 0.95^10 = 0.598737 vs 0.95). Thus the paper overstates the single-generation probability of losing a state whenever M >= 2, and the paper's own regime q <= 1/M implies M >= 2 for non-trivial q. The qualitative absorption conclusion still follows: (1 - q)^M > 0 for all 0 < q < 1 and finite M, and the empirical frequency p_n(i) is a bounded martingale, so the chain still reaches a delta function with probability 1; hence the impact is minor and localized to the stated formula.

**Deliberation Transcript (R1–R4):**
- **R1 — `reviewer` (deepseek-v4.1-flash-max):** `NEW` → `PROPOSED`
  - **Rationale:** In the 'Discrete distributions with exact approximation' subsection of 'Theoretical intuition', the paper considers a sample of size M from a discrete distribution and a state with probability q, and states that 'the probability of losing information (that is, sampling no data at some generation) is equal to 1 - q'. When M independent samples are drawn, the probability that none of them equals the state is (1 - q)^M, not 1 - q. The two agree only when M = 1. For example, under the paper's own condition q <= 1/M, taking M = 100 and q = 0.01 gives a loss probability of 0.99^100 = 0.366, whereas the paper's 1 - q = 0.99 overstates it by a factor of about 2.7; with M = 10 and q = 0.05 the exact value is 0.95^10 = 0.599 rather than 0.95. The qualitative conclusion that low-probability states can be lost and that the chain eventually absorbs at a delta function is unaffected, because (1 - q)^M remains strictly positive for 0 < q < 1 and finite M. This is a localized mathematical error in the theoretical exposition, not a flaw in the main empirical or qualitative claims.
  - **Anchor (Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (definition of the sample size M), `text`):**
    > Denoting the sample size as M, if we consider state i with probability
  - **Anchor (Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (claim that the information-loss probability equals 1 - q), `text`):**
    > Considering more generally some state i with probability q, using standard conditional probability, we can show that the probability of losing information (that is, sampling no data at some generation) is equal to 1 − q
- **R2 — `meta_reviewer` (deepseek-v4.1-flash-max):** `PROPOSED` → `CHALLENGED`
  - **Rationale:** CHALLENGED — this ticket misreads a chain-level event as a single-generation event. The paper does not claim that one generation of M draws misses state i with probability 1 - q. It states that 'the probability of losing information (that is, sampling no data at some generation) is equal to 1 − q, implying that the distribution must converge to a delta function positioned at some state, with the probability of ending up at a certain state equal to the probability of sampling said state from the original distribution.' Here 'sampling no data at some generation' is the existential event that there exists a generation n at which none of the M draws equals i — exactly what is needed for the absorption-probability conclusion in the same sentence. In the paper's discrete exact-approximation model (F(p) = p), each generation resamples M iid draws from the current empirical distribution, so the count K_n of state i follows a neutral finite-population resampling (Wright-Fisher) chain: conditionally on p_n(i), K_{n+1} ~ Binomial(M, p_n(i)), and p_n(i) = K_n/M is a bounded martingale. The frequency state space is finite and the chain is absorbed almost surely at a delta state (as the paper argues explicitly), so P(absorbed at state i) = E[lim p_n(i)] = p_0(i) = q by bounded convergence/optional stopping. Hence P(state i is lost at some generation) = 1 - P(absorbed at state i) = 1 - q, exactly as the paper states and independently of M. The ticket's (1 - q)^M is only the probability that none of the M draws in the FIRST generation equals i (immediate loss at generation 1); for every M >= 2 and 0 < q < 1 it is strictly smaller than 1 - q, and it is incompatible with the paper's stated absorption distribution because it would imply P(absorbed at i) = 1 - (1 - q)^M rather than q. An exact rational solution of the absorption equations (verification command) confirms P(fixate at i) = q and P(loss at some generation) = 1 - q for (M, q) = (2, 1/2), (3, 2/5), (5, 1/5) and (10, 1/20): for M = 10, q = 0.05 the eventual loss probability is 0.950000 = 1 - q, whereas (1 - q)^M = 0.598737 is the first-generation miss probability. The ticket's own math_or_logic_trace (bounded martingale, absorption at a delta function) entails 1 - q, so it contradicts the ticket's conclusion. The paper's formula is correct; the ticket is a false positive and no flaw (not even a minor one) exists here.
  - **Anchor (Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (parsed/paper.md line 116), `text`):**
    > Considering more generally some state i with probability q, using standard conditional probability, we can show that the probability of losing information (that is, sampling no data at some generation) is equal to 1 − q, implying that the distribution must converge to a delta function positioned at some state, with the probability of ending up at a certain state equal to the probability of sampling said state from the original distribution.
  - **Anchor (Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (parsed/paper.md line 154), `text`):**
    > This implies that the Markov chain contains at least one absorbing state and therefore, with probability 1, it will converge to one of the absorbing states. This is a well-known fact, of which a proof is provided in the Supplementary Materials. For this chain, the only absorbing states are those corresponding to delta functions.
  - **Verification Command (`analysis`):** `python3 - <<'PY'
from fractions import Fraction
from math import comb

def fixation_prob_from_count(M, k_start):
    n = M - 1
    A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    b = [Fraction(0) for _ in range(n)]
    for k in range(1, M):
        r = k - 1
        A[r][r] = Fraction(1)
        for j in range(M + 1):
            p = Fraction(comb(M, j)) * Fraction(k, M) ** j * Fraction(M - k, M) ** (M - j)
            if j == M:
                b[r] += p
            elif j > 0:
                A[r][j - 1] -= p
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        b[col], b[piv] = b[piv], b[col]
        pv = A[col][col]
        A[col] = [v / pv for v in A[col]]
        b[col] /= pv
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(n)]
                b[r] -= f * b[col]
    return b[k_start - 1]

def fixation_prob(M, q):
    q = Fraction(q)
    total = Fraction(0)
    for k in range(1, M + 1):
        pk = Fraction(comb(M, k)) * q ** k * (1 - q) ** (M - k)
        total += pk * (Fraction(1) if k == M else fixation_prob_from_count(M, k))
    return total

print("Exact neutral resampling (Wright-Fisher) absorption probabilities:")
for M, q in [(2, Fraction(1, 2)), (3, Fraction(2, 5)), (5, Fraction(1, 5)), (10, Fraction(1, 20))]:
    pw = fixation_prob(M, q)
    ploss = 1 - pw
    first_gen = (1 - q) ** M
    print(f"  M={M:2d}, q={str(q):4s}: P(fixate at state i)={float(pw):.6f} (=q), "
          f"P(loss at some generation)={float(ploss):.6f} (=1-q), "
          f"P(no i in first generation)={float(first_gen):.6f} (=(1-q)^M)")
    assert pw == q, "fixation probability must equal q"
    assert ploss == 1 - q, "eventual loss probability must equal 1-q"
    assert first_gen == (1 - q) ** M
    if M > 1:
        assert first_gen < 1 - q, "first-generation loss is strictly smaller than 1-q"

print("Paper's 1-q is the probability of losing state i at some generation;")
print("(1-q)^M is only the first-generation loss probability and does not imply")
print("the paper's stated absorption probability q. Ticket claim refuted.")
PY` (exit `0` — Exact rational absorption computation for (M,q) = (2,1/2), (3,2/5), (5,1/5), (10,1/20): P(fixate at state i) = q and P(loss at some generation) = 1 - q in every case (e.g., 0.950000 = 1 - q vs first-generation (1-q)^M = 0.598737 for M=10, q=0.05); all assertions pass, exit code 0.)
- **R3 — `reviewer` (deepseek-v4.1-flash-max):** `CHALLENGED` → `WITHDRAWN`
  - **Rationale:** WITHDRAWN — the R1 ticket misread the paper's chain-level statement as a single-generation event, and the Meta-Reviewer's cited full sentence (anchor #1, parsed/paper.md line 116) and exact-rational VerificationCommand (re-run below) genuinely invalidate my R1 conclusion. The paper states that 'the probability of losing information (that is, sampling no data at some generation) is equal to 1 − q, implying that the distribution must converge to a delta function positioned at some state, with the probability of ending up at a certain state equal to the probability of sampling said state from the original distribution.' My R1 anchor truncated this sentence after '1 − q' and omitted the clarifying clause, which ties the 1 − q loss probability to the chain-level absorption distribution: the probability of ending up at state i is q, the probability of sampling said state from the original distribution. In the paper's exact-approximation model (F(p) = p), each generation resamples M iid draws from the current empirical distribution, so the count of state i follows a neutral finite-population resampling (Wright-Fisher) chain and the frequency p_n(i) is a bounded martingale on a finite state space; hence P(absorbed at state i) = E[lim p_n(i)] = p_0(i) = q, and P(state i is absent at some generation) = 1 − q, independently of M. The quantity (1 − q)^M I computed in R1 is only the probability that none of the M draws in the first generation equals i; it is not the probability of loss at some generation, and adopting it would imply P(absorbed at i) = 1 − (1 − q)^M rather than q, contradicting the paper's stated absorption distribution. Re-running the Exact rational absorption calculation confirms P(fixate at state i) = q and P(loss at some generation) = 1 − q for (M, q) = (2, 1/2), (3, 2/5), (5, 1/5), and (10, 1/20): for M = 10, q = 1/20 the eventual loss probability is 0.950000 = 1 − q, whereas the first-generation miss probability is 0.598737 = (1 − q)^M. My own R1 checks_performed also recorded that the eventual absorption probability at a state equals its initial probability via the bounded martingale of empirical frequencies, which entails 1 − q and is incompatible with the ticket's (1 − q)^M claim. The paper's formula is correct; the R1 ticket was a false positive and is withdrawn.
  - **Anchor (Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (parsed/paper.md line 116) — full sentence stating the 1 − q loss probability and the matching absorption distribution, `text`):**
    > Considering more generally some state i with probability q, using standard conditional probability, we can show that the probability of losing information (that is, sampling no data at some generation) is equal to 1 − q, implying that the distribution must converge to a delta function positioned at some state, with the probability of ending up at a certain state equal to the probability of sampling said state from the original distribution.
  - **Anchor (Section 'Theoretical intuition', subsection 'Discrete distributions with exact approximation' (parsed/paper.md line 154) — absorption at delta functions with probability 1, `text`):**
    > This implies that the Markov chain contains at least one absorbing state and therefore, with probability 1, it will converge to one of the absorbing states. This is a well-known fact, of which a proof is provided in the Supplementary Materials. For this chain, the only absorbing states are those corresponding to delta functions.
  - **Verification Command (`analysis`):** `python3 - <<'PY'
from fractions import Fraction
from math import comb

def fixation_prob_from_count(M, k_start):
    n = M - 1
    A = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    b = [Fraction(0) for _ in range(n)]
    for k in range(1, M):
        r = k - 1
        A[r][r] = Fraction(1)
        for j in range(M + 1):
            p = Fraction(comb(M, j)) * Fraction(k, M) ** j * Fraction(M - k, M) ** (M - j)
            if j == M:
                b[r] += p
            elif j > 0:
                A[r][j - 1] -= p
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        b[col], b[piv] = b[piv], b[col]
        pv = A[col][col]
        A[col] = [v / pv for v in A[col]]
        b[col] /= pv
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(n)]
                b[r] -= f * b[col]
    return b[k_start - 1]

def fixation_prob(M, q):
    q = Fraction(q)
    total = Fraction(0)
    for k in range(1, M + 1):
        pk = Fraction(comb(M, k)) * q ** k * (1 - q) ** (M - k)
        total += pk * (Fraction(1) if k == M else fixation_prob_from_count(M, k))
    return total

print("Exact neutral resampling (Wright-Fisher) absorption probabilities:")
for M, q in [(2, Fraction(1, 2)), (3, Fraction(2, 5)), (5, Fraction(1, 5)), (10, Fraction(1, 20))]:
    pw = fixation_prob(M, q)
    ploss = 1 - pw
    first_gen = (1 - q) ** M
    print(f"  M={M:2d}, q={str(q):4s}: P(fixate at state i)={float(pw):.6f} (=q), "
          f"P(loss at some generation)={float(ploss):.6f} (=1-q), "
          f"P(no i in first generation)={float(first_gen):.6f} (=(1-q)^M)")
    assert pw == q, "fixation probability must equal q"
    assert ploss == 1 - q, "eventual loss probability must equal 1-q"
    assert first_gen == (1 - q) ** M
    if M > 1:
        assert first_gen < 1 - q, "first-generation loss is strictly smaller than 1-q"

print("Paper's 1-q is the probability of losing state i at some generation;")
print("(1-q)^M is only the first-generation loss probability and does not imply")
print("the paper's stated absorption probability q. Ticket claim refuted.")
PY` (exit `0` — Exact rational Wright-Fisher absorption calculation for (M,q) = (2,1/2), (3,2/5), (5,1/5), (10,1/20): P(fixate at state i) = q and P(loss at some generation) = 1 - q in every case (e.g., M=10, q=1/20: 0.950000 = 1-q vs first-generation miss probability 0.598737 = (1-q)^M); all assertions pass, exit code 0.)

</details>
