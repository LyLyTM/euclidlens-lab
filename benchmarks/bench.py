"""Print the headline tables. Run: python3 -m benchmarks.bench"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from euclidlens_lab.core import (
    N_FIELDS, N_CANDIDATES, N_GALAXY_SCALE, N_COMPACT_CL, N_EXTENDED_CL,
    N_NEW, N_GRADE_A, N_GRADE_B, yield_rate, fields_per_candidate, share,
    cluster_scale, known_count, recovery, nonsecure_band,
    nonsecure_recovery, all_misses_in_band_probability, frechet_bounds,
    completeness_corrected, wilson, perfect_score_lower_bound,
    rule_of_three_upper_miss, expected_true_q1_toy, total_expert_grades,
    poisson_yield_sd_per_1000, sample_size_two_proportions,
    fisher_secure_vs_band, clopper_pearson, posterior_recovery,
    posterior_prob_above, perfect_n_for_lower_bound,
    calibrated_expert_q, pairwise_agreement_independent,
    purity_scenario, poisson_occupied_fields, expert_hours,
)


def pct(x):
    return f"{float(x) * 100:.2f}%"


print("== 1. Yield ==")
print(f"{N_CANDIDATES} candidates / {N_FIELDS} fields = {pct(yield_rate())}, "
      f"1 per {float(fields_per_candidate()):.2f} fields, "
      f"{float(yield_rate()) * 1000:.2f} per 1000 fields "
      f"(Poisson toy sd {poisson_yield_sd_per_1000():.2f})")

print("\n== 2. Classes and grades ==")
for name, n in [("galaxy-scale", N_GALAXY_SCALE), ("compact cluster", N_COMPACT_CL),
                ("extended cluster", N_EXTENDED_CL),
                ("cluster-scale total", cluster_scale()),
                ("potentially new", N_NEW), ("previously known", known_count()),
                ("Grade A", N_GRADE_A), ("Grade B", N_GRADE_B)]:
    print(f"{name}: {n} ({pct(share(n))})")
print(f"expert grades if all 6 graded all retained: {total_expert_grades()}")

print("\n== 3. Q1 recovery ==")
band, band_rec = nonsecure_band()
print(f"overall {pct(recovery())} (26/31); secure 14/14; "
      f"band 0.8<=P<1: {band_rec}/{band} = {pct(nonsecure_recovery())}")
print(f"P(all 5 misses in band | random placement) = "
      f"{float(all_misses_in_band_probability()):.4f}")
for name, p, n in [("overall", recovery(), 31),
                   ("band", nonsecure_recovery(), 17), ("secure", F(1), 14)]:
    lo, hi = wilson(p, n)
    print(f"Wilson {name}: [{lo * 100:.2f}%, {hi * 100:.2f}%]")
print(f"14/14 exact 95% lower bound {perfect_score_lower_bound(14):.4f}, "
      f"rule-of-three miss upper {pct(rule_of_three_upper_miss(14))}")
print(f"toy expected true among 31 (band P uniform): "
      f"{float(expected_true_q1_toy()):.1f}")
print(f"toy n/group to distinguish recovery from 70%: "
      f"{sample_size_two_proportions(recovery(), F(7, 10)):.0f}")

print("\n== 4. What the marginals do not say (Frechet bounds) ==")
for name, a, b in [("new & Grade A", N_NEW, N_GRADE_A),
                   ("galaxy-scale & Grade A", N_GALAXY_SCALE, N_GRADE_A),
                   ("extended & Grade A", N_EXTENDED_CL, N_GRADE_A),
                   ("new & galaxy-scale", N_NEW, N_GALAXY_SCALE)]:
    lo, hi = frechet_bounds(a, b)
    print(f"{name}: [{lo}, {hi}] of {N_CANDIDATES}")

print("\n== 5. Completeness-correction sensitivity (toy) ==")
for r in (F(7, 10), F(3, 4), F(4, 5), recovery(), F(9, 10), F(19, 20), F(1)):
    c = completeness_corrected(r)
    print(f"recovery {pct(r)}: true ~{float(c):.0f} "
          f"(missed ~{float(c) - N_CANDIDATES:.0f})")


print("\n== 6. Exact inference on recovery (v0.2) ==")
one, two = fisher_secure_vs_band()
print(f"Fisher secure 14/14 vs band 12/17: one-sided {float(one):.4f}, "
      f"two-sided {float(two):.4f}")
for name, k, n in [("overall", 26, 31), ("band", 12, 17), ("secure", 14, 14)]:
    lo, hi = clopper_pearson(k, n)
    mean, (clo, chi) = posterior_recovery(k, n)
    print(f"{name}: Clopper-Pearson [{lo * 100:.2f}%, {hi * 100:.2f}%]; "
          f"posterior mean {pct(mean)} CrI [{clo * 100:.2f}%, {chi * 100:.2f}%]; "
          f"P(rate>90%) {posterior_prob_above(k, n, 0.9) * 100:.2f}%")
print(f"perfect score needed for 95% lower bound >90%: "
      f"{perfect_n_for_lower_bound(0.9)} systems; >95%: "
      f"{perfect_n_for_lower_bound(0.95)}")
print(f"completeness toy at posterior mean 9/11: "
      f"~{float(completeness_corrected(F(9, 11))):.0f} true")

print("\n== 7. Expert agreement is not identified (toy, v0.2) ==")
q = calibrated_expert_q()
print(f"independent-vote strict-majority calibration: q={q:.4f}, "
      f"pairwise agreement {pairwise_agreement_independent(q) * 100:.2f}%, "
      f"unanimous either way {(q ** 6 + (1 - q) ** 6) * 100:.2f}%")
print("perfect-agreement end: pairwise agreement 100%, unanimous 100%; "
      "the 719/332 split alone cannot tell where between these the "
      "six experts sit")
for minutes in (1, 2, 5):
    total, each = expert_hours(minutes)
    print(f"grading workload at {minutes} min/grade: {total:.1f} h total, "
          f"{each:.1f} h per expert")

print("\n== 8. Purity scenarios for follow-up (toy, v0.2) ==")
for pa, pb in [(F(19, 20), F(1, 2)), (F(19, 20), F(7, 10)),
               (F(9, 10), F(9, 10)), (F(1), F(1, 2))]:
    true_a, true_b, share_b, per_extra = purity_scenario(pa, pb)
    print(f"purity A {pct(pa)} B {pct(pb)}: true A ~{float(true_a):.0f}, "
          f"true B ~{float(true_b):.0f} ({pct(share_b)} of all true), "
          f"{float(per_extra):.2f} B candidates examined per extra true lens")

print("\n== 9. Candidate multiplicity per field (Poisson toy, v0.2) ==")
occupied, multi = poisson_occupied_fields()
print(f"expected occupied fields {occupied:.1f} of {N_FIELDS}, "
      f"fields with >=2 candidates {multi:.1f}; headline counts alone "
      f"cannot show whether any field hosts two candidates")
