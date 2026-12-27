"""Rational transfer enclosures. Independent check by sampling harmonic polynomials."""

from fractions import Fraction as F
from math import cos, sin, sqrt, pi, fsum


def series(ell, k, r, N):
    assert ell >= 1 and k >= 0 and 0 < r < 1
    v = F(4 * ell * ell - 1, 4)
    coeff = [F(1)]
    partial = prefix = F(1)
    for j in range(1, N + 1):
        c = v * partial / (j * (j + k))
        coeff.append(c)
        prefix += c
        partial += prefix
    value = sum(c * r ** (2 * j + k) for j, c in enumerate(coeff))
    ratio = (2 + v / (N + 1) ** 2) * r**2
    assert ratio < 1, "uncertified tail"
    return value, value + coeff[-1] * r ** (2 * N + k) * ratio / (1 - ratio)


def trans(ell, k, N=90):
    a, b = series(ell, k, F(1, 4), N)
    c, d = series(ell, k, F(1, 2), N)
    return a / d, b / c


def rigorous():
    count = 0
    worst = F(1)
    for m in range(2, 13):
        for k in range(25):
            a, b = trans(m - 1, k)
            c, d = trans(m + 1, k)
            assert 0 < c <= d < a <= b < F(1, 2) ** k
            worst = min(worst, a - d)
            assert max(b - a, d - c) < F(1, 10**25)
            count += 1
            if (m, k) in [(2, 0), (2, 4), (6, 8), (12, 24)]:
                print("m k transfers gap", m, k, float(a), float(c), float(a - d))
    print(
        "strict transfer pairs", count, "minimum gap above", float(worst * F(999, 1000))
    )
    try:
        series(11, 0, F(9, 10), 2)
    except AssertionError as e:
        assert str(e) == "uncertified tail"
    else:
        raise AssertionError("bad tail accepted")
    print("rejected unsupported cutoff")


def sampled(m, r, N=512):
    # A sum of four regular solid harmonics: degrees m through m+3.
    rows = []
    for j in range(N):
        angle = 2 * pi * j / N
        den = 1 + r * r - 2 * r * cos(angle)
        R = (1 - r * r) / den
        Z = 2 * r * sin(angle) / den
        p = 1 + Z + Z**2 + Z**3
        C = (1 + 3 * Z) / (2 * (m + 1))
        p -= R**2 * C
        V = R**m * p
        vr = m * V / R - 2 * C * R ** (m + 1)
        A = sqrt(R) * (vr + m * V / R) / (m * m - m)
        B = sqrt(R) * (vr - m * V / R) / (m * m + m)
        rows.append((angle, A, B))
    for k in range(8):
        for col in (1, 2):
            yield fsum(cos(k * x[0]) * x[col] for x in rows) / N
            yield fsum(sin(k * x[0]) * x[col] for x in rows) / N


def independent():
    count = 0
    errors = []
    bad = []
    for m in [2, 3, 5, 8]:
        for j, (a, b) in enumerate(zip(sampled(m, 0.5), sampled(m, 0.25))):
            k = j // 4
            ell = m - 1 if (j % 4) < 2 else m + 1
            T = float(trans(ell, k)[0])
            errors.append(abs(a * T - b) / (1 + abs(b)))
            bad.append(abs(a * float(trans(2 * m - ell, k)[0]) - b) / (1 + abs(b)))
            count += 1
    print(
        "harmonic projections",
        count,
        "worst scaled discrepancy",
        max(errors),
        "swapped channels",
        max(bad),
    )
    assert max(errors) < 1e-10 and max(bad) > 0.05


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    rigorous()
    independent()
