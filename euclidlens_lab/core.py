"""Exact toy models around the headline numbers of arXiv:2612.39596.

Only the abstract was read. Nothing here reproduces the paper's MLLM
search, expert grading or lens modelling; every extra assumption is
labelled a toy scenario. Rates are exact Fractions.
"""
import math
from fractions import Fraction as F

# --- Headline numbers from the abstract -------------------------------
N_FIELDS = 33101          # galaxy cluster fields searched in Euclid DR1
N_CANDIDATES = 1051       # strong lens candidates (gold sample)
N_GALAXY_SCALE = 451      # galaxy-scale (Ga) lenses in cluster fields
N_COMPACT_CL = 429        # compact cluster-scale (cCL)
N_EXTENDED_CL = 171       # extended cluster-scale (eCL)
N_NEW = 586               # potentially new discoveries (55.8%)
N_GRADE_A = 719
N_GRADE_B = 332
N_EXPERTS = 6             # human experts grading independently
N_Q1_HIGH = 31            # Euclid Q1 systems with P_lens >= 0.8 in fields
N_Q1_RECOVERED = 26       # of those, recovered (83.9%)
N_Q1_SECURE = 14          # systems with P_lens = 1, all recovered Grade A


def yield_rate():
    """Candidates per searched field."""
    return F(N_CANDIDATES, N_FIELDS)


def fields_per_candidate():
    return F(N_FIELDS, N_CANDIDATES)


def share(n, total=N_CANDIDATES):
    return F(n, total)


def cluster_scale():
    return N_COMPACT_CL + N_EXTENDED_CL


def known_count():
    return N_CANDIDATES - N_NEW


def recovery():
    return F(N_Q1_RECOVERED, N_Q1_HIGH)


def nonsecure_band():
    """The 0.8 <= P_lens < 1 band: count and recovered count, by
    subtraction, since all 14 secure systems were recovered."""
    return (N_Q1_HIGH - N_Q1_SECURE, N_Q1_RECOVERED - N_Q1_SECURE)


def nonsecure_recovery():
    n, r = nonsecure_band()
    return F(r, n)


def all_misses_in_band_probability():
    """Hypergeometric toy: if the 5 misses were placed at random among
    the 31 systems, P(all 5 land in the 17-system non-secure band)."""
    misses = N_Q1_HIGH - N_Q1_RECOVERED
    band, _ = nonsecure_band()
    return F(math.comb(band, misses), math.comb(N_Q1_HIGH, misses))


def frechet_bounds(a, b, total=N_CANDIDATES):
    """Bounds on |A and B| given only the marginals |A|=a, |B|=b."""
    return (max(0, a + b - total), min(a, b))


def completeness_corrected(recovery_rate=None):
    """Toy: true candidate count if the Q1 recovery rate applied to
    the whole search. The abstract does not claim this; sensitivity
    over recovery_rate is the point."""
    r = recovery() if recovery_rate is None else recovery_rate
    return N_CANDIDATES / r


def wilson(p, n, z=1.959964):
    p = float(p)
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (centre - half, centre + half)


def perfect_score_lower_bound(n, alpha=0.05):
    """Exact one-sided Clopper-Pearson lower bound after n/n successes:
    alpha**(1/n). For 14/14 this is ~0.807, not 1."""
    return alpha ** (1.0 / n)


def rule_of_three_upper_miss(n):
    """95% upper bound on a miss rate after 0 misses in n trials."""
    return F(3, n)


def expected_true_q1_toy():
    """Toy: 14 secure systems are certainly real; if the 17 band
    systems had P_lens uniform on [0.8, 1] (mean 0.9), the expected
    number of true systems among the 31."""
    band, _ = nonsecure_band()
    return N_Q1_SECURE + band * F(9, 10)


def total_expert_grades():
    """Grade A + B counts sum to the candidate count, so the retained
    set graded by the experts is the 1,051 candidates; if each of the
    6 experts graded every retained field, total grades cast."""
    return N_EXPERTS * N_CANDIDATES


def poisson_yield_sd_per_1000():
    """Toy Poisson sd of candidates per 1,000 fields at the observed
    yield (fields treated as independent)."""
    return math.sqrt(N_CANDIDATES) / N_FIELDS * 1000


def sample_size_two_proportions(p1, p2, z_alpha=1.959964, z_beta=0.841621):
    """Per-group n for 80% power, two-sided 5%, normal approximation."""
    p1, p2 = float(p1), float(p2)
    pbar = (p1 + p2) / 2
    num = (z_alpha * math.sqrt(2 * pbar * (1 - pbar))
           + z_beta * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return num / (p1 - p2) ** 2


def rounding_check():
    """The abstract's rounded percentages vs the exact fractions."""
    return {
        "new_55.8": round(float(share(N_NEW)) * 100, 1) == 55.8,
        "recovery_83.9": round(float(recovery()) * 100, 1) == 83.9,
        "classes_sum": (N_GALAXY_SCALE + N_COMPACT_CL
                        + N_EXTENDED_CL) == N_CANDIDATES,
        "grades_sum": N_GRADE_A + N_GRADE_B == N_CANDIDATES,
    }


# --- v0.2: exact tests, posterior, agreement and purity toys ----------

def fisher_secure_vs_band():
    """Exact Fisher test, secure 14/14 vs band 12/17 recovered.

    Table [[14, 0], [12, 5]] with both margins fixed: the number of
    misses landing in the secure row ranges over 0..5 with
    hypergeometric probabilities. Returns (one-sided p for misses
    concentrated in the band, two-sided p summing tables at most as
    probable as the observed one). Exact Fractions.
    """
    misses = N_Q1_HIGH - N_Q1_RECOVERED
    probs = {}
    for k in range(misses + 1):  # misses in secure row
        if k <= N_Q1_SECURE and misses - k <= N_Q1_HIGH - N_Q1_SECURE:
            probs[k] = F(math.comb(N_Q1_SECURE, k)
                         * math.comb(N_Q1_HIGH - N_Q1_SECURE, misses - k),
                         math.comb(N_Q1_HIGH, misses))
    one_sided = probs[0]
    two_sided = sum(p for p in probs.values() if p <= probs[0])
    return one_sided, two_sided


def _betacf(a, b, x):
    """Continued fraction for the incomplete beta function
    (Numerical Recipes betacf), standard library only."""
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < 1e-300:
        d = 1e-300
    d = 1.0 / d
    h = d
    for m in range(1, 501):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-300:
            d = 1e-300
        c = 1.0 + aa / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-300:
            d = 1e-300
        c = 1.0 + aa / c
        if abs(c) < 1e-300:
            c = 1e-300
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 3e-14:
            break
    return h


def regularized_beta(x, a, b):
    """I_x(a, b), the Beta(a, b) CDF at x."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                  + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def beta_quantile(q, a, b):
    """Beta(a, b) quantile by bisection on regularized_beta."""
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if regularized_beta(mid, a, b) < q:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def clopper_pearson(k, n, alpha=0.05):
    """Exact two-sided Clopper-Pearson interval for k successes in n."""
    lo = 0.0 if k == 0 else beta_quantile(alpha / 2, k, n - k + 1)
    hi = 1.0 if k == n else beta_quantile(1 - alpha / 2, k + 1, n - k)
    return lo, hi


def posterior_recovery(k, n):
    """Uniform-prior posterior for a recovery rate: Beta(k+1, n-k+1).
    Returns (mean as exact Fraction, 95% credible interval)."""
    mean = F(k + 1, n + 2)
    ci = (beta_quantile(0.025, k + 1, n - k + 1),
          beta_quantile(0.975, k + 1, n - k + 1))
    return mean, ci


def posterior_prob_above(k, n, threshold):
    """P(rate > threshold | k/n, uniform prior)."""
    return 1.0 - regularized_beta(threshold, k + 1, n - k + 1)


def perfect_n_for_lower_bound(target, alpha=0.05):
    """Smallest n with alpha**(1/n) >= target: how many consecutive
    recovered secure systems a perfect score needs before its exact
    95% lower bound clears `target`."""
    n = 1
    while alpha ** (1.0 / n) < target:
        n += 1
    return n


def majority_a_probability(q, experts=N_EXPERTS):
    """Toy: each expert independently votes A with probability q and
    the final grade is A iff a strict majority votes A."""
    need = experts // 2 + 1
    return sum(math.comb(experts, j) * q ** j * (1 - q) ** (experts - j)
               for j in range(need, experts + 1))


def calibrated_expert_q():
    """Toy calibration: the independent-vote q whose strict-majority
    A rate equals the observed Grade A share. The abstract gives no
    agreement data, so this q is one end of a range whose other end
    is perfect agreement (q = the share itself, unanimous votes)."""
    target = float(share(N_GRADE_A))
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if majority_a_probability(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def pairwise_agreement_independent(q):
    """Toy: P(two independent experts agree) at vote-A rate q."""
    return q * q + (1 - q) * (1 - q)


def purity_scenario(purity_a, purity_b):
    """Toy follow-up arithmetic. If Grade A/B candidates are truly
    lenses with probabilities purity_a/purity_b (Fractions, not in
    the abstract), returns (expected true in A, expected true in B,
    share of all true lenses sitting in B, candidates examined per
    extra true lens when extending follow-up from A to A+B)."""
    true_a = N_GRADE_A * purity_a
    true_b = N_GRADE_B * purity_b
    share_in_b = true_b / (true_a + true_b)
    per_extra = F(N_GRADE_B) / true_b if true_b else None
    return true_a, true_b, share_in_b, per_extra


def poisson_occupied_fields():
    """Toy: if candidates fell on fields as a Poisson process with
    mean 1051/33101 per field, expected fields hosting >= 1 and
    >= 2 candidates. The gap between 1,051 candidates and occupied
    fields is the multiplicity the headline numbers cannot show."""
    lam = float(yield_rate())
    occupied = N_FIELDS * (1 - math.exp(-lam))
    multi = N_FIELDS * (1 - math.exp(-lam) * (1 + lam))
    return occupied, multi


def expert_hours(minutes_per_grade):
    """Toy workload: total and per-expert hours if all 6 experts
    graded all 1,051 candidates at minutes_per_grade each."""
    total = total_expert_grades() * minutes_per_grade / 60
    return total, total / N_EXPERTS
