"""Certify disjoint strict Newtonian minima using rational balls (no dependencies)."""

import json
from fractions import Fraction as F
from math import floor, isqrt
from pathlib import Path
from sys import argv


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read_case(text):
    def unique(items):
        require(len(dict(items)) == len(items), "repeated key")
        return dict(items)

    return json.loads(text, object_pairs_hook=unique)


def parse(rows):
    require(type(rows) is list, "expected list")
    for row in rows:
        require(type(row) is list and len(row) == 3, "expected triples")
        require(all(type(t) is str for t in row), "write rationals as strings")
        yield tuple(map(F, row))


def validate(case):
    require(type(case) is dict and set(case) == {"sites", "balls"}, "fields")
    sites = list(parse(case["sites"]))
    balls = list(parse(case["balls"]))
    n = len(sites)
    require(n >= 2 and len({p[:2] for p in sites}) == n, "distinct sites")
    require(all(m > 0 for x, y, m in sites), "mass")
    require(balls, "no balls")
    scale = 10**35
    for i, (x, y, r) in enumerate(balls):
        require(r > 0, "radius")
        for a, b, h in balls[:i]:
            require((a - x) ** 2 + (b - y) ** 2 > (h + r) ** 2, "overlap")
        gx, gy = x, y
        A, B, C = F(1), F(0), F(1)
        error = variation = F(0)
        for a, b, m in sites:
            dx, dy = x - a, y - b
            s = dx * dx + dy * dy
            lo = F(isqrt(floor(s * scale**2)), scale)
            hi = lo + F(1, scale)
            require(lo > r, "ball near pole")
            small = m / (s * hi)
            large = m / (s * lo)
            gx -= small * dx
            gy -= small * dy
            error += (large - small) * hi
            A += 3 * small * dx * dx / s - large
            B += 3 * small * dx * dy / s
            C += 3 * small * dy * dy / s - large
            variation += 12 * m * r / (lo - r) ** 4
        shift = (abs(gx) + abs(gy) + error) / r + variation
        A -= shift
        C -= shift
        require(A > 0 and A * C > B * B, "insufficient curvature or accuracy")
    return n, len(balls)


if __name__ == "__main__":
    name = argv[1] if len(argv) == 2 else "example.json"
    require(len(argv) <= 2, "usage: python3 minima.py [certificate.json]")
    n, p = validate(read_case(Path(name).read_text()))
    print(n, "sites, at least", p, "distinct nondegenerate minima")
    print("Generic maximum at least", 2 * p + n - 1)
    print("Exceeds 5n-5" if p >= 2 * n - 1 else "Does not certify a violation")
