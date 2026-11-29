"""Rational enclosures for the SU(2) time-column comparison and the vacuum trial."""

from fractions import Fraction as F
from functools import lru_cache
from math import factorial
import argparse
import json
from pathlib import Path

BETA = F(3493705679, 10**9)


def exp_upper(x):
    """Taylor sum plus an upper geometric series for the positive remainder."""
    assert 0 <= x < 26
    terms = [F(1)]
    for j in range(1, 26):
        terms.append(terms[-1] * x / j)
    return sum(terms) + terms[-1] * x / 26 / (1 - x / 27)


@lru_cache(None)
def bessel(n):
    term = (BETA / 2) ** n / factorial(n)
    total = term
    for j in range(1, 25):
        term *= (BETA / 2) ** 2 / (j * (j + n))
        total += term
    ratio = (BETA / 2) ** 2 / (25 * (25 + n))
    return total, total + term * ratio / (1 - ratio)


def character_ratio(ell):
    lo, hi = bessel(ell + 1)
    base_lo, base_hi = bessel(1)
    return lo / base_hi, hi / base_lo


def round_up(x, digits=7):
    scale = 10**digits
    return F(-((-x * scale).__floor__()), scale)


def round_down(x, digits=7):
    return -round_up(-x, digits)


def deviation(m):
    # Project the first eight character multipliers onto an outward rational grid.
    # Bound all remaining terms by the common consecutive Bessel-ratio estimate.
    known = sum((l + 1) ** 2 * round_up(character_ratio(l)[1], 12) ** m for l in range(1, 9))
    x = (BETA / (BETA + F(3, 2))) ** m
    tail = 100 * x**9 / (1 - F(121, 100) * x)
    assert F(121, 100) * x < 1
    return round_up(known + tail)


def series_sum(m, theta, z):
    assert theta * z**m < 1
    return sum(z**j for j in range(m)) / (1 - theta * z**m)


def matched_column(m, s, z):
    d = deviation(m)
    ratio = round_up(exp_upper(8 * (m - 1) * s) * (1 + d) / (1 - d))
    theta = round_up((ratio - 1) / (ratio + 1))
    q = round_up(12 * s * (series_sum(m, theta, z) + series_sum(m, theta, 1 / z) - 1))
    q0 = round_up(12 * s * (2 * m / (1 - theta) - 1))
    assert 0 < q0 <= q < 1
    u = round_up(exp_upper(8 * s) * ratio)
    v = round_up(u * ratio)
    return dict(
        m=m,
        spatial=str(s),
        time_factor=str(z),
        kernel_deviation=str(d),
        kernel_ratio_cap=str(ratio),
        block_tv_cap=str(theta),
        weighted_influence_cap=str(q),
        influence_cap=str(q0),
        slice_poincare_cap=str(round_up(v / (3 * (1 - q0)))),
        raw_score_over_b_cap=str(round_up(u * character_ratio(1)[1] / (1 - q0))),
    )


def matched_trial():
    m = 6
    s = F(1, 14000)
    d = deviation(m)
    response = (8 * (m - 1) + 8 * d) / (1 - d)
    assert response < 55
    density_osc = 156 * (8 + 2 * 55) * s
    tail_osc = 156 * (8 + 55) * s
    slope = (4 + BETA * 63) * s
    eigen = F(37961852, 623575)
    assert eigen < F(781, 100) ** 2
    assert 156 < F(25, 2) ** 2
    a_cap = (exp_upper(density_osc / 2) * F(781, 100) + F(25, 2) * slope) ** 2
    i_cap = exp_upper(tail_osc) * BETA * character_ratio(1)[1]
    r = round_up(a_cap + 2 * i_cap)
    energy = round_down(F(623575, 25165824) / exp_upper(density_osc), 10)
    gain = round_down((256 - r) * energy / 128**2, 10)
    assert r < 243 and F(1, 155) < energy and F(1, 200000) < gain
    return dict(
        spatial_max=str(s),
        tail_oscillation_per_s=str(round_up(response)),
        generator_over_energy_cap=str(round_up(a_cap)),
        raw_score_over_energy_cap=str(round_up(i_cap)),
        charged_ratio_cap=str(r),
        energy_floor=str(energy),
        charged_gain_floor=str(gain),
    )


def general():
    # m = ceil(3(1+b)); x <= exp(-3) < 1/20 independently of spatial volume.
    assert sum(F(3**j, factorial(j)) for j in range(10)) > 20
    x = F(1, 20)
    assert (1 + x) / (1 - x) ** 3 - 1 < F(1, 4)
    assert exp_upper(F(1, 8)) < F(8, 7)
    ratio = F(8, 7) * F(5, 3)
    assert ratio < 2
    theta = F(1, 3)
    assert (ratio - 1) / (ratio + 1) < theta
    q0 = F(12, 64) * 2 / (1 - theta)
    weighted = F(12, 64) * 2 * F(8, 7) / (1 - theta * F(8, 7))
    assert weighted < 1 and q0 == F(9, 16)
    assert F(32, 7) / (3 * (1 - q0)) < 4
    assert F(16, 7) / (1 - q0) < 6
    return dict(
        influence_cap=str(q0),
        weighted_cap=str(weighted),
        tilt_radius="1/(64m)",
        time_factor="1+1/(8m)",
        elliptic_poincare_cap=4,
        raw_score_over_b_cap=6,
    )


def run():
    low, high = character_ratio(1)
    second, second_hi = character_ratio(2)
    # Independent modified-Bessel recurrence I1 - I3 = (4/b) I2.
    assert second <= 1 - 4 * low / BETA and 1 - 4 * high / BETA <= second_hi
    obstruction = {}
    for name, r in (("trace", low), ("squared_trace", second)):
        obstruction[name] = dict(
            same_time_floor=str(round_down(12 * r)),
            all_times_floor=str(round_down(12 * r * (1 + r) / (1 - r))),
        )
    return dict(
        temporal=str(BETA),
        fundamental_ratio_interval=[str(round_down(low)), str(round_up(high))],
        electric_physical_edge_interval=[str(round_down(low**4)), str(round_up(high**4))],
        universal=general(),
        matched_temporal=[
            matched_column(7, F(1, 500), F(119, 100)),
            matched_column(6, F(1, 250), F(109, 100)),
            matched_column(6, F(1, 200), F(201, 200)),
        ],
        trial=matched_trial(),
        matched_isotropic_obstruction=obstruction,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    result = run()
    if (path := parser.parse_args().check) is not None:
        if json.loads(path.read_text(encoding="utf8")) != result:
            raise ValueError("Certificate replay changed")
    print(json.dumps(result, indent=2))
