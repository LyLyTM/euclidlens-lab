import os
import sys
import unittest
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from euclidlens_lab.core import (
    N_CANDIDATES, N_FIELDS, N_GALAXY_SCALE, N_COMPACT_CL, N_EXTENDED_CL,
    N_NEW, N_GRADE_A, N_GRADE_B, yield_rate, fields_per_candidate, share,
    cluster_scale, known_count, recovery, nonsecure_band,
    nonsecure_recovery, all_misses_in_band_probability, frechet_bounds,
    completeness_corrected, wilson, perfect_score_lower_bound,
    rule_of_three_upper_miss, expected_true_q1_toy, total_expert_grades,
    poisson_yield_sd_per_1000, sample_size_two_proportions, rounding_check,
    fisher_secure_vs_band, clopper_pearson, posterior_recovery,
    posterior_prob_above, perfect_n_for_lower_bound,
    majority_a_probability, calibrated_expert_q,
    pairwise_agreement_independent, purity_scenario,
    poisson_occupied_fields, expert_hours,
)


class TestCensus(unittest.TestCase):
    def test_classes_sum(self):
        self.assertEqual(N_GALAXY_SCALE + N_COMPACT_CL + N_EXTENDED_CL,
                         N_CANDIDATES)

    def test_grades_sum(self):
        self.assertEqual(N_GRADE_A + N_GRADE_B, N_CANDIDATES)

    def test_cluster_scale(self):
        self.assertEqual(cluster_scale(), 600)
        self.assertEqual(share(cluster_scale()), F(600, 1051))

    def test_yield(self):
        self.assertEqual(yield_rate(), F(1051, 33101))
        self.assertAlmostEqual(float(yield_rate()) * 100, 3.175, places=3)
        self.assertAlmostEqual(float(fields_per_candidate()), 31.49, places=2)

    def test_new_share_rounds_to_abstract(self):
        self.assertEqual(share(N_NEW), F(586, 1051))
        self.assertEqual(round(float(share(N_NEW)) * 100, 1), 55.8)
        self.assertEqual(known_count(), 465)

    def test_grade_shares(self):
        self.assertAlmostEqual(float(share(N_GRADE_A)) * 100, 68.41, places=2)
        self.assertAlmostEqual(float(share(N_GRADE_B)) * 100, 31.59, places=2)
        self.assertEqual(share(N_GRADE_A) + share(N_GRADE_B), 1)


class TestRecovery(unittest.TestCase):
    def test_recovery_rounds_to_abstract(self):
        self.assertEqual(recovery(), F(26, 31))
        self.assertEqual(round(float(recovery()) * 100, 1), 83.9)

    def test_nonsecure_band_by_subtraction(self):
        self.assertEqual(nonsecure_band(), (17, 12))
        self.assertEqual(nonsecure_recovery(), F(12, 17))
        self.assertAlmostEqual(float(nonsecure_recovery()) * 100, 70.59,
                               places=2)

    def test_all_misses_in_band(self):
        p = all_misses_in_band_probability()
        self.assertEqual(p, F(884, 24273))
        self.assertAlmostEqual(float(p), 0.0364, places=4)

    def test_perfect_score_bounds(self):
        self.assertAlmostEqual(perfect_score_lower_bound(14), 0.8074,
                               places=4)
        self.assertEqual(rule_of_three_upper_miss(14), F(3, 14))

    def test_wilson_recovery(self):
        lo, hi = wilson(recovery(), 31)
        self.assertAlmostEqual(lo, 0.6737, places=4)
        self.assertAlmostEqual(hi, 0.9291, places=4)

    def test_wilson_secure(self):
        lo, hi = wilson(1, 14)
        self.assertAlmostEqual(lo, 0.7847, places=4)
        self.assertAlmostEqual(hi, 1.0, places=9)


class TestToyModels(unittest.TestCase):
    def test_frechet_new_grade_a(self):
        self.assertEqual(frechet_bounds(N_NEW, N_GRADE_A), (254, 586))

    def test_frechet_galaxy_grade_a(self):
        self.assertEqual(frechet_bounds(N_GALAXY_SCALE, N_GRADE_A),
                         (119, 451))

    def test_frechet_extended_uninformative(self):
        self.assertEqual(frechet_bounds(N_EXTENDED_CL, N_GRADE_A), (0, 171))

    def test_completeness_corrected(self):
        self.assertEqual(completeness_corrected(), F(1051 * 31, 26))
        self.assertAlmostEqual(float(completeness_corrected()), 1253.12,
                               places=2)
        self.assertEqual(completeness_corrected(F(1)), 1051)

    def test_expected_true_q1_toy(self):
        self.assertEqual(expected_true_q1_toy(), F(293, 10))

    def test_total_expert_grades(self):
        self.assertEqual(total_expert_grades(), 6306)

    def test_poisson_sd(self):
        self.assertAlmostEqual(poisson_yield_sd_per_1000(), 0.979, places=3)

    def test_sample_size(self):
        n = sample_size_two_proportions(recovery(), F(7, 10))
        self.assertAlmostEqual(n, 143.6, delta=1.0)

    def test_rounding_check_all_true(self):
        self.assertTrue(all(rounding_check().values()))

    def test_fields_constant(self):
        self.assertEqual(N_FIELDS, 33101)



class TestV02(unittest.TestCase):
    def test_fisher_exact(self):
        one, two = fisher_secure_vs_band()
        self.assertEqual(one, F(884, 24273))
        self.assertEqual(two, F(130, 2697))
        self.assertAlmostEqual(float(two), 0.0482, places=4)

    def test_clopper_pearson_wider_than_wilson(self):
        lo, hi = clopper_pearson(26, 31)
        wlo, whi = wilson(recovery(), 31)
        self.assertLess(lo, wlo)
        self.assertGreater(hi, whi)
        self.assertAlmostEqual(lo, 0.6627, places=4)
        self.assertAlmostEqual(hi, 0.9455, places=4)

    def test_clopper_pearson_perfect(self):
        lo, hi = clopper_pearson(14, 14)
        self.assertAlmostEqual(lo, 0.7684, places=4)
        self.assertEqual(hi, 1.0)

    def test_posterior_means_exact(self):
        self.assertEqual(posterior_recovery(26, 31)[0], F(9, 11))
        self.assertEqual(posterior_recovery(12, 17)[0], F(13, 19))
        self.assertEqual(posterior_recovery(14, 14)[0], F(15, 16))

    def test_posterior_prob_above(self):
        self.assertAlmostEqual(posterior_prob_above(14, 14, 0.9),
                               1 - 0.9 ** 15, places=9)
        self.assertAlmostEqual(posterior_prob_above(12, 17, 0.9),
                               0.0064, places=4)

    def test_perfect_n_for_lower_bound(self):
        self.assertEqual(perfect_n_for_lower_bound(0.9), 29)
        self.assertEqual(perfect_n_for_lower_bound(0.95), 59)

    def test_expert_agreement_toy(self):
        q = calibrated_expert_q()
        self.assertAlmostEqual(majority_a_probability(q),
                               float(share(N_GRADE_A)), places=9)
        self.assertAlmostEqual(q, 0.6686, places=4)
        self.assertAlmostEqual(pairwise_agreement_independent(q),
                               0.5568, places=4)

    def test_purity_scenario(self):
        true_a, true_b, share_b, per_extra = purity_scenario(F(19, 20), F(1, 2))
        self.assertEqual(true_b, 166)
        self.assertEqual(per_extra, 2)
        self.assertAlmostEqual(float(share_b), 0.1955, places=4)

    def test_poisson_occupied(self):
        occupied, multi = poisson_occupied_fields()
        self.assertAlmostEqual(occupied, 1034.49, places=2)
        self.assertAlmostEqual(multi, 16.34, places=2)

    def test_expert_hours(self):
        total, each = expert_hours(2)
        self.assertAlmostEqual(total, 210.2, places=6)
        self.assertAlmostEqual(each, 35.03, places=2)


if __name__ == "__main__":
    unittest.main()
