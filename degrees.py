"""Independent signed-distance counts for two or three collinear sites."""

from itertools import product

import sympy as s


def centered_axis(sites, masses):
    x = s.Symbol("x")
    d = s.prod((x - a) ** 2 for a in sites)
    count = 0
    for signs in product((1, -1), repeat=len(sites)):
        f = x - sum(e * m / (x - a) ** 2 for a, m, e in zip(sites, masses, signs))
        p = s.Poly(s.cancel(f * d), x)
        assert all(p(a) for a in sites) and p.is_sqf
        assert s.gcd(p, p.diff() - s.Poly(3 * d, x)).degree() == 0
        count += p.degree()
    return count


def two(sites, masses):
    a, b = sites
    m, n = masses
    axis = centered_axis(sites, masses)
    if a == 0:
        return axis
    t = s.Rational(b, b - a)
    u = s.Symbol("u")
    # A vanishing height would require compatible signed axial distances.
    p = s.Poly(u**3 - m / t, u)
    for sign in (-1, 1):
        q = s.Poly(((u + sign * (b - a)) ** 3 - n / (1 - t)), u)
        assert s.gcd(p, q).degree() == 0
    return axis + 2 * 3**2


def norm3(a, b, c):
    # Product of (1-X-Y-Z) for X^3=a, Y^3=b, Z^3=c.
    x = s.Symbol("x")
    u = (1 - x) ** 3
    h = s.Poly((u - b - c) ** 3 - 27 * u * b * c, x, domain="EX")
    h = h.rem(s.Poly(x**3 - a, x, domain="EX"))
    d, e, f = [s.cancel(h.nth(i)) for i in range(3)]
    return s.cancel(d**3 + a * e**3 + a**2 * f**3 - 3 * a * d * e * f)


def three(sites, masses):
    axis = centered_axis(sites, masses)
    t = s.Symbol("t")
    a, b, c = sites
    v = (c * t + a * (1 - t)) / (a - b)
    weights = (1 - t - v, v, t)
    coeff = [1 / s.prod(s.Integer(i - j) for j in sites if j != i) for i in sites]
    cubes = [k**3 * (m / w) ** 2 for k, m, w in zip(coeff, masses, weights)]
    num, den = map(lambda q: s.Poly(q, t), s.fraction(norm3(*cubes)))
    assert num.is_sqf and s.gcd(num, den).degree() == 0
    assert s.gcd(num, s.Poly(s.prod(weights), t)).degree() == 0
    print("axis", axis, "off-axis parameter degree", num.degree())
    return axis + 2 * num.degree()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for sites in ((-1, 1), (0, 1), (-2, 1, 4), (-2, 0, 4)):
        n = len(sites)
        count = (two if n == 2 else three)(sites, (3, 5, 7)[:n])
        expected = 2 ** (n - 2) * (9 * n**2 - n + 4 - 18 * (0 in sites))
        print(sites, count, expected)
        assert count == expected
