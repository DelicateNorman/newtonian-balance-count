"""Separate Arb contraction and signature check for the supplied example."""

import json
from pathlib import Path
from fractions import Fraction
from flint import arb, ctx

ctx.prec = 192


def number(text):
    u = Fraction(text)
    return arb(u.numerator) / u.denominator


def evaluate(x, y):
    g, h, a, b, c = x, y, arb(1), arb(0), arb(1)
    for u, v, m in sites:
        p, q = x - u, y - v
        r = (p * p + q * q).sqrt()
        g -= m * p / r**3
        h -= m * q / r**3
        a += m * (2 * p * p - q * q) / r**5
        b += 3 * m * p * q / r**5
        c += m * (2 * q * q - p * p) / r**5
    return g, h, a, b, c


def check(i, pt, kind):
    x, y, r = map(number, pt)
    g, h, a, b, c = evaluate(x, y)
    d = a * c - b * b
    assert not d.contains(0)
    L, M, N = c / d, -b / d, a / d
    _, _, A, B, C = evaluate(x + arb(0, r), y + arb(0, r))
    # The center inverse times the gradient defines a fixed-point map.
    rows = (
        abs(1 - L * A - M * B) + abs(L * B + M * C),
        abs(M * A + N * B) + abs(1 - M * B - N * C),
    )
    assert all(v < arb("0.1") for v in rows)
    assert abs(L * g + M * h) < r / 10 and abs(M * g + N * h) < r / 10
    interval_det = A * C - B * B
    if kind == "minimum":
        assert A > 0 and interval_det > 0
    else:
        assert interval_det < 0
    print(i, kind, "det", interval_det.str(9))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    import flint

    print("python-flint", flint.__version__)
    data = json.loads(Path("example.json").read_text())
    sites = [tuple(map(number, p)) for p in data["sites"]]
    assert len(sites) == 4 and len(data["balls"]) == 6
    for i, p in enumerate(data["balls"]):
        check(i + 1, p, "minimum")
    check(7, ["-0.534724956493248828", "0", "1e-8"], "saddle")

    data = json.loads(Path("two-rings.json").read_text())
    sites = [tuple(map(number, p)) for p in data["sites"]]
    assert len(sites) == 9 and len(data["balls"]) == 16
    for i, p in enumerate(data["balls"]):
        check(i + 1, p, "minimum")
