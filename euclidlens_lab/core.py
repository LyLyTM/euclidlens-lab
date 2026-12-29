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
