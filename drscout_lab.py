"""Census kiem chung cac tuyen bo trong abstract Dr. Scout (arXiv:2612.42089).

Abstract tuyen bo: greedy Dr. Scout hon Dr. Free trung binh 2,0 diem
exact-match tren 4 backbone chung; verifier cong them trung binh 2,4
diem tren 6 backbone. Abstract khong in diem tuyet doi, ten benchmark,
n, ten backbone, gain tung backbone, ti le cau multi-hop, CI/seed, hay
chi phi tinh toan cua scouting/verifier.

Lab nay khong chay he goc; no tinh chinh xac bang Fraction nhung gi cac
con so tren cho phep va khong cho phep ket luan. Thu vien chuan thuan.
"""

from fractions import Fraction

GREEDY_GAIN = Fraction(20, 10)      # 2,0 diem EM, trung binh 4 backbone
VERIFIER_GAIN = Fraction(24, 10)    # 2,4 diem, trung binh 6 backbone
N_SHARED = 4
N_VERIFIER = 6
Z_95 = Fraction(196, 100)           # 1,96


def mean_gain(gains):
    """Trung binh gain (diem) cua mot danh sach gain tung backbone."""
    gains = [Fraction(g) for g in gains]
    return sum(gains) / len(gains)


def worst_backbone_compatible(total_mean, n, others):
    """Gain cua backbone con lai de trung binh dung total_mean."""
    return total_mean * n - sum(Fraction(g) for g in others)


def sign_test_p(n_wins, n):
    """p mot phia cua sign test khi n_wins/n backbone thang (hoa bo qua)."""
    from math import comb

    num = sum(comb(n, k) for k in range(n_wins, n + 1))
    return Fraction(num, 2 ** n)


def verifier_mean_on_shared(extra_gain_each):
    """Neu 2 backbone ngoai tap chung moi cai gain g tu verifier,
    trung binh verifier tren 4 backbone chung phai la bao nhieu de
    trung binh 6 backbone dung 2,4."""
    total = VERIFIER_GAIN * N_VERIFIER
    return (total - 2 * Fraction(extra_gain_each)) / N_SHARED


def multihop_gain(overall, share, rest_gain):
    """Gain multi-hop suy ra tu gain tong the, ti le cau multi-hop va
    gain cua phan con lai: overall = share*g_mh + (1-share)*g_rest."""
    share = Fraction(share)
    return (Fraction(overall) - (1 - share) * Fraction(rest_gain)) / share


def error_reduction(baseline_em, gain=GREEDY_GAIN):
    """Ti le loi EM bi cat khi tang gain diem tu baseline b:
    gain / (100 - b)."""
    return Fraction(gain) / (100 - Fraction(baseline_em))


def rounding_interval(value):
    """Khoang lam tron mot chu so thap phan: [v-0,05, v+0,05)."""
    v = Fraction(value)
    return v - Fraction(5, 100), v + Fraction(5, 100)


def gain_ratio_range():
    """Ti le gain verifier/greedy duoi lam tron mot chu so thap phan."""
    g_lo, g_hi = rounding_interval(GREEDY_GAIN)
    v_lo, v_hi = rounding_interval(VERIFIER_GAIN)
    return v_lo / g_hi, v_hi / g_lo


def mcnemar_n(delta_points, discordant_share):
    """n cap (cau hoi) xap xi de tach chenh delta diem khoi 0 o z=1,96
    theo McNemar: n = z^2 * d / delta^2, delta dang ti le, d la ti le
    cau discordant (mot ben dung mot ben sai)."""
    delta = Fraction(delta_points) / 100
    return Z_95 ** 2 * Fraction(discordant_share) / delta ** 2


def verifier_cost_multiplier(revisit_share, extra_passes=1):
    """He so chi phi suy luan neu verifier cho lam lai revisit_share
    so cau, moi cau them extra_passes luot tim kiem tuong duong."""
    return 1 + Fraction(revisit_share) * extra_passes


def gain_per_cost(gain, revisit_share, extra_passes=1):
    """Diem gain tren moi 100% chi phi tang them."""
    extra = verifier_cost_multiplier(revisit_share, extra_passes) - 1
    return Fraction(gain) / extra
