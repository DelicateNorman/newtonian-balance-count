"""Diagnostic search only. Floating roots are not certificates."""

import numpy as np

rng = np.random.default_rng(331494)
for k in [3, 4, 5, 6]:
    unit = np.exp(2j * np.pi * np.arange(k) / k)
    for two in (False, True):
        n = (2 if two else 1) * k + 1
        cases = 60
        centers = np.zeros((cases, 1, n), complex)
        weights = np.ones((cases, 1, n))
        centers[:, :, 1 : k + 1] = unit
        weights[:, :, 0] = 10 ** rng.uniform(-5, -0.4, (cases, 1))
        if two:
            radius = 10 ** rng.uniform(-1, -0.06, (cases, 1, 1))
            centers[:, :, k + 1 :] = radius * unit * np.exp(1j * np.pi / k)
            weights[:, :, k + 1 :] = 10 ** rng.uniform(-4, 0, (cases, 1, 1))
        else:
            centers[1:, :, 1:] += 0.004 * (
                rng.normal(size=(cases - 1, 1, k))
                + 1j * rng.normal(size=(cases - 1, 1, k))
            )
        z = 10 ** rng.uniform(-2.4, 0.5, (cases, 280)) * np.exp(
            2j * np.pi * rng.random((cases, 280))
        )
        for step in range(39):
            v = z[:, :, None] - centers
            W = weights / abs(v) ** 3
            g = z - (v * W).sum(axis=2)
            p = 1 + W.sum(axis=2) * 0.5
            h = 1.5 * (W * v / v.conjugate()).sum(axis=2)
            det = p * p - abs(h) ** 2
            if step < 38:
                dz = (p * g - h * g.conjugate()) / det
                z -= dz / np.maximum(1, abs(dz) / 0.8)
        counts = []
        for i in range(cases):
            roots = []
            for u in z[i][(abs(g[i]) < 1e-9) & (det[i] > 1e-5)]:
                if all(abs(u - w) > 1e-5 for w in roots):
                    roots.append(u)
            counts.append(len(roots))
            if n == 9 and len(roots) >= 16:
                print(i, centers[i, 0, 5], weights[i, 0, 5], weights[i, 0, 0])
                print([complex(u) for u in roots])
            if len(roots) > 2 * n - 2:
                print("candidate", k, two, i, centers[i], weights[i], roots)
        print(
            k,
            two,
            n,
            "sites; best sampled",
            max(counts),
            "target to exceed",
            2 * n - 2,
            flush=True,
        )
