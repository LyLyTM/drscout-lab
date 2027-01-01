"""In 6 bang census cho abstract Dr. Scout (arXiv:2612.42089)."""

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


def pct(fr, digits=2):
    return f"{float(fr) * 100:.{digits}f}%"


def main():
    print("Bang 1: mean +2,0 tren 4 backbone che backbone te den dau")
    for gains in [(8, 0, 0, 0), (11, -1, -1, -1), (5, 5, -1, -1), (2, 2, 2, 2)]:
        print(f"  gains={gains} mean={float(mean_gain(gains)):.1f}")
    print(f"  3 backbone +5 moi cai -> backbone con lai "
          f"{float(worst_backbone_compatible(GREEDY_GAIN, 4, [5, 5, 5])):.1f}")

    print("Bang 2: sign test theo so backbone thang")
    for wins, n in [(4, 4), (3, 4), (6, 6), (5, 6)]:
        p = sign_test_p(wins, n)
        print(f"  {wins}/{n} thang: p mot phia = {p} = {float(p):.4f}")

    print("Bang 3: verifier +2,4 tren 6 backbone, suy ve 4 backbone chung")
    for g in (-2.4, 0, 2.4, 4.8, 7.2):
        m = verifier_mean_on_shared(Fraction(str(g)))
        print(f"  2 backbone ngoai gain {g:+.1f} moi cai -> "
              f"mean 4 chung = {float(m):+.2f}")
    lo, hi = gain_ratio_range()
    print(f"  ti le 2,4/2,0 danh nghia 1,20; duoi lam tron "
          f"[{float(lo):.3f}; {float(hi):.3f})")
    print(f"  khoang lam tron 2,0: [{float(rounding_interval(GREEDY_GAIN)[0])}; "
          f"{float(rounding_interval(GREEDY_GAIN)[1])}), 2,4: "
          f"[{float(rounding_interval(VERIFIER_GAIN)[0])}; "
          f"{float(rounding_interval(VERIFIER_GAIN)[1])})")

    print("Bang 4: gain tap trung multi-hop, ti le cau khong in")
    for share in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
        for rest in (0, -1):
            g = multihop_gain(GREEDY_GAIN, share, rest)
            print(f"  multi-hop {pct(share, 0)} cau, phan con lai {rest:+d} "
                  f"-> gain multi-hop {float(g):+.2f} diem")

    print("Bang 5: +2,0 diem khong neo baseline EM")
    for b in (20, 40, 50, 60, 80, 90):
        print(f"  baseline EM {b} -> {b + 2}: cat {pct(error_reduction(b))} "
              f"loi con lai; verifier +2,4 cat "
              f"{pct(error_reduction(b, VERIFIER_GAIN))}")

    print("Bang 6: n cau can de tach gain khoi 0 (McNemar, z=1,96) "
          "va chi phi verifier")
    for delta in (GREEDY_GAIN, VERIFIER_GAIN):
        for d in (Fraction(5, 100), Fraction(10, 100), Fraction(20, 100)):
            print(f"  delta {float(delta):.1f} diem, discordant {pct(d, 0)}: "
                  f"n ~ {float(mcnemar_n(delta, d)):.0f} cau/backbone")
    for r in (Fraction(1, 4), Fraction(1, 2), Fraction(1, 1)):
        print(f"  verifier lam lai {pct(r, 0)} cau: chi phi x"
              f"{float(verifier_cost_multiplier(r)):.2f}, "
              f"{float(gain_per_cost(VERIFIER_GAIN, r)):.2f} diem/100% "
              f"chi phi tang them")


if __name__ == "__main__":
    main()
