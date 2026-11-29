"""Exact return-seam control, derived from 2x2 matrix powers.

This review calculation does not import or execute the supplied PR49 scripts.
The input matrix and indexing are the same small control reported in PR49.
"""
from fractions import Fraction as F
import json


TRANSFER = [[3, 1], [1, 2]]


def multiply(left, right):
    return [
        [sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]


def power(exponent):
    result = [[1, 0], [0, 1]]
    for _ in range(exponent):
        result = multiply(result, TRANSFER)
    return result


def exact_cut():
    p = {n: power(n) for n in range(9)}
    partition = sum(p[8][i][i] for i in range(2))
    mean = F(p[8][1][1], partition)
    covariance = F(p[2][1][1] * p[6][1][1], partition) - mean**2

    cross = F(0)
    variance = F(0)
    # Boundaries 1 and 5 divide the periodic chain into four-step arcs.
    for x in range(2):
        for y in range(2):
            probability = F(p[4][x][y] * p[4][y][x], partition)
            at_zero = F(p[3][y][1] * p[1][1][x], p[4][y][x])
            at_two = F(p[1][x][1] * p[3][1][y], p[4][x][y])
            cross += probability * at_zero * at_two
            variance += probability * at_two**2
    cross -= mean**2
    variance -= mean**2

    one = F(0)
    for x in range(2):
        probability = F(p[8][x][x], partition)
        mark = F(p[1][x][1] * p[7][1][x], p[8][x][x])
        one += probability * mark**2
    one -= mean**2

    return {
        "method": "Independent 2x2 exact matrix powers; no enumeration or import of supplied control scripts",
        "transfer": TRANSFER,
        "period": 8,
        "insertions": [0, 2],
        "cut": [1, 5],
        "partition": partition,
        "centered_pair": str(covariance),
        "two_cut_projected_covariance": str(cross),
        "two_cut_projected_variance": str(variance),
        "single_cut_projected_covariance": str(one),
        "two_minus_single": str(cross - one),
        "gaussian_tilt_variance_limit": (3 / 5) ** 1.5 / (3 / 4) ** 3 - 1,
    }


if __name__ == "__main__":
    print(json.dumps(exact_cut(), indent=2))
