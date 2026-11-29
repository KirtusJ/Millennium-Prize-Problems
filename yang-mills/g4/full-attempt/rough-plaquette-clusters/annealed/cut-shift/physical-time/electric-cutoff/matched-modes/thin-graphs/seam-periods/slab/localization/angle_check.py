"""Wilson face incidences and one transverse-coordinate response on S^3."""
import json
from math import pi
import numpy as np


def shift(x, axis, amount=1):
    return tuple(q + (amount if i == axis else 0) for i, q in enumerate(x))


def face(base, first, second):
    return frozenset(((base, first), (shift(base, second), first),
                      (base, second), (shift(base, first), second)))


def star(edge):
    base, first = edge
    return {face(x, first, second) for second in range(4) if second != first
            for x in (base, shift(base, second, -1))}


def private_counts(active):
    stars = [star(edge) for edge in active]
    common, = stars[0] & stars[1]
    union = stars[0] | stars[1]
    counts = sorted(sum(e not in active and sum(e in p for p in union) == 1
                        for e in plaquette) for plaquette in union - {common})
    assert len(counts) == 10 and min(counts) >= 1
    return counts


def responses(nodes):
    t, weight = np.polynomial.legendre.leggauss(nodes)
    angles = pi*(1+t)/2
    cosine = np.cos(angles)
    weights = weight * np.sin(angles)**2
    def spherical(kappa):
        factors = weights * np.exp(kappa[..., None]*(cosine-1))
        total = factors.sum(axis=-1)
        return total, (factors*cosine).sum(axis=-1)/total
    rows = []
    for beta in (4, 16, 64, 256):
        radial = np.sqrt(26+10*cosine)
        scaled, slope = spherical(beta*radial)
        weights_x = (weights * np.sin(angles)**2 * scaled
                     * np.exp(beta*(5*(cosine-1)+radial-6)))
        response = np.sum(weights_x*slope/radial) / np.sum(weights_x)
        _, bad = spherical(np.array(beta))
        rows.append([beta, float(response), float(bad)])
    return rows


if __name__ == "__main__":
    origin = (0,)*4
    counts = [private_counts({(origin, 0), other})
              for other in ((origin, 1), (shift(origin, 1), 0))]
    rows = responses(128)
    assert np.max(np.abs(np.array(rows)-responses(192))) < 1e-11
    assert abs(rows[-1][1]-1/6) < 2e-4 and rows[-1][2] > 0.99
    print(json.dumps({"private_edge_counts": counts,
                      "columns": ["beta", "aligned_coordinate", "zero_field_coordinate"],
                      "quadrature": rows}, indent=2))
