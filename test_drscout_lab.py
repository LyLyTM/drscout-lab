"""Test census Dr. Scout. Chay: python3 -m unittest -v"""

import unittest
from fractions import Fraction

from drscout_lab import (
    GREEDY_GAIN,
    VERIFIER_GAIN,
    error_reduction,
    gain_per_cost,
    gain_ratio_range,
    mcnemar_n,
    mean_gain,
    multihop_gain,
    rounding_interval,
    sign_test_p,
    verifier_cost_multiplier,
    verifier_mean_on_shared,
    worst_backbone_compatible,
)


class TestMeanCheBackbone(unittest.TestCase):
    def test_mot_backbone_ganh_het(self):
        self.assertEqual(mean_gain([8, 0, 0, 0]), GREEDY_GAIN)

    def test_ba_backbone_am_van_mean_duong(self):
        self.assertEqual(mean_gain([11, -1, -1, -1]), GREEDY_GAIN)

    def test_backbone_con_lai(self):
        self.assertEqual(worst_backbone_compatible(GREEDY_GAIN, 4, [5, 5, 5]),
                         Fraction(-7))


class TestSignTest(unittest.TestCase):
    def test_bon_tren_bon_chua_dat_5_phan_tram(self):
        self.assertEqual(sign_test_p(4, 4), Fraction(1, 16))
        self.assertGreater(sign_test_p(4, 4), Fraction(5, 100))

    def test_sau_tren_sau(self):
        self.assertEqual(sign_test_p(6, 6), Fraction(1, 64))

    def test_ba_tren_bon(self):
        self.assertEqual(sign_test_p(3, 4), Fraction(5, 16))


class TestHaiMauSoKhacNhau(unittest.TestCase):
    def test_ngoai_gain_bang_mean(self):
        self.assertEqual(verifier_mean_on_shared(VERIFIER_GAIN), VERIFIER_GAIN)

    def test_ngoai_gain_cao_thi_chung_bang_khong(self):
        self.assertEqual(verifier_mean_on_shared(Fraction(72, 10)), 0)

    def test_ngoai_am_thi_chung_cao(self):
        self.assertEqual(verifier_mean_on_shared(Fraction(-24, 10)),
                         Fraction(48, 10))

    def test_khong_cong_duoc_thanh_44(self):
        # 2,0 tren 4 backbone + 2,4 tren 6 backbone khac nhau khong
        # suy ra +4,4 tren bat ky tap nao.
        self.assertNotEqual(verifier_mean_on_shared(Fraction(72, 10)) + GREEDY_GAIN,
                            Fraction(44, 10))


class TestMultiHop(unittest.TestCase):
    def test_mot_phan_tu_cau(self):
        self.assertEqual(multihop_gain(GREEDY_GAIN, Fraction(1, 4), 0),
                         Fraction(8))

    def test_phan_con_lai_am(self):
        self.assertEqual(multihop_gain(GREEDY_GAIN, Fraction(1, 4), -1),
                         Fraction(11))

    def test_mot_phan_moi_cau(self):
        self.assertEqual(multihop_gain(GREEDY_GAIN, Fraction(1, 10), 0),
                         Fraction(20))


class TestKhongNeoBaseline(unittest.TestCase):
    def test_baseline_50(self):
        self.assertEqual(error_reduction(50), Fraction(4, 100))

    def test_baseline_90_gap_8_baseline_20(self):
        self.assertEqual(error_reduction(90) / error_reduction(20), 8)


class TestLamTronVaN(unittest.TestCase):
    def test_khoang_lam_tron(self):
        self.assertEqual(rounding_interval(GREEDY_GAIN),
                         (Fraction(195, 100), Fraction(205, 100)))

    def test_ti_le_gain(self):
        lo, hi = gain_ratio_range()
        self.assertLess(lo, Fraction(12, 10))
        self.assertGreater(hi, Fraction(12, 10))

    def test_mcnemar_delta_2_diem(self):
        n = mcnemar_n(GREEDY_GAIN, Fraction(10, 100))
        self.assertAlmostEqual(float(n), 960.4, places=1)

    def test_mcnemar_delta_lon_can_n_nho_hon(self):
        self.assertLess(mcnemar_n(VERIFIER_GAIN, Fraction(10, 100)),
                        mcnemar_n(GREEDY_GAIN, Fraction(10, 100)))


class TestChiPhiVerifier(unittest.TestCase):
    def test_lam_lai_mot_nua(self):
        self.assertEqual(verifier_cost_multiplier(Fraction(1, 2)),
                         Fraction(3, 2))

    def test_gain_tren_chi_phi(self):
        self.assertEqual(gain_per_cost(VERIFIER_GAIN, Fraction(1, 2)),
                         Fraction(48, 10))


if __name__ == "__main__":
    unittest.main()
