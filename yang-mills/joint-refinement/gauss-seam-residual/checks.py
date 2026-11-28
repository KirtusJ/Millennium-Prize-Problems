#!/usr/bin/env python3
"""Exact finite Z2 Gauss-seam control; no Wilson identification.

Run: python -B checks.py --out FRESH_RESULTS.json
All arithmetic, matrix products and path sums use fractions.Fraction.
The two marked edges straddle the central slice: 0->1 and N-1->g(0).
The second mark must use the gauge-twisted endpoint g(0).
"""

from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import hashlib


def ident(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def mul(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def power(a, n):
    assert n >= 0
    result = ident(len(a))
    for _ in range(n):
        result = mul(result, a)
    return result


def trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def hadamard(a, b):
    return [[x * y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def kron(a, b):
    return [[a[i][j] * b[s][t]
             for j in range(len(a[0])) for t in range(len(b[0]))]
            for i in range(len(a)) for s in range(len(b))]


def physical(a):
    # Compression by e_a=(|a,+>+|a,->)/sqrt(2); coefficients are rational.
    return [[sum((a[2*i+s][2*j+t] for s in range(2) for t in range(2)), F(0))/2
             for j in range(2)] for i in range(2)]


def quadratic(v, a):
    return sum((v[i] * a[i][j] * v[j]
                for i in range(len(v)) for j in range(len(v))), F(0))


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {str(k): encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    return x


def main():
    parser = ArgumentParser()
    parser.add_argument('--out', type=Path,
                        required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(f'Refusing to overwrite {args.out}')
    checks = []

    def check(name, observed, expected):
        if observed != expected:
            raise AssertionError(f'{name}: {observed!r} != {expected!r}')
        checks.append({'name': name, 'passed': True})

    states = [(a, s) for a in (0, 1) for s in (1, -1)]
    index = {x: i for i, x in enumerate(states)}
    A = [[F(2, 3), F(1, 3)], [F(1, 3), F(2, 3)]]
    B = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
    P_s = [[F(1, 2)] * 2 for _ in range(2)]
    Q_s = [[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]]
    T = kron(A, B)
    U = [[F(states[i] == (states[j][0], -states[j][1]))
          for j in range(4)] for i in range(4)]
    P = scale(F(1, 2), add(ident(4), U))
    R = [[F(s * t) for _, t in states] for _, s in states]
    K = hadamard(T, R)
    S = mul(mul(P, T), P)
    M = mul(mul(P, K), P)
    K_bad = hadamard(S, R)
    M_bad = mul(mul(P, K_bad), P)
    zero4 = [[F(0)] * 4 for _ in range(4)]

    check('Gauss_projection', P, kron(ident(2), P_s))
    check('P_squared', mul(P, P), P)
    check('T_symmetric', transpose(T), T)
    check('T_stochastic', [sum(row) for row in T], [F(1)] * 4)
    check('P_commutes_T', mul(P, T), mul(T, P))
    check('P_commutes_marked_kernel', mul(P, K), mul(K, P))
    check('unmarked_physical_transfer', S, kron(A, P_s))
    check('correct_marked_operator', M, scale(F(1, 2), kron(A, P_s)))
    check('naive_uncompressed_marked_kernel', K_bad, kron(A, Q_s))
    check('naive_marked_operator', M_bad, zero4)
    check('physical_S', physical(S), A)
    check('physical_M', physical(M), scale(F(1, 2), A))
    check('simultaneous_gauge_invariance_of_mark',
          [[R[index[(a, -s)]][index[(b, -t)]] for b, t in states] for a, s in states], R)

    phi = [F(1, 2)] * 4
    check('vacuum_normalization', sum(x*x for x in phi), F(1))
    check('vacuum_eigenvalue_one', mul(T, [[x] for x in phi]), [[x] for x in phi])
    vacuum = {}
    for label, kernel, marked in [('correct', T, M), ('naive', S, M_bad)]:
        # Three explicit indices: central x and independent conditional y,z.
        twin = sum((phi[x]**2 * kernel[x][y] * kernel[x][z] * R[x][y] * R[x][z]
                    for x, y, z in product(range(4), repeat=3)), F(0))
        operator_twin = quadratic(phi, mul(transpose(marked), marked))
        check(f'{label}_vacuum_twin_matches_operator', twin, operator_twin)
        check(f'{label}_vacuum_twin_target', twin, F(1, 4) if label == 'correct' else F(0))
        vacuum[label] = {'conditional_branch_enumeration': twin,
                         'marked_operator_squared_norm': operator_twin}

    periodic = []
    for n in (3, 4):
        row = {'N': n, 'paths_per_twist': 4**n, 'twists': 2, 'models': {}}
        for label, kernel, marked in [('correct', T, M), ('naive', S, M_bad)]:
            raw_marked = hadamard(kernel, R)
            twist_rows = []
            for g in (1, -1):
                denominator = F(0)
                numerator = F(0)
                for xs in product(range(4), repeat=n):
                    a0, s0 = states[xs[0]]
                    endpoint = index[(a0, g*s0)]
                    ys = xs[1:] + (endpoint,)
                    weight = F(1)
                    for x, y in zip(xs, ys):
                        weight *= kernel[x][y]
                    denominator += weight
                    # The last mark is inside the seam twist average.
                    numerator += weight * R[xs[0]][xs[1]] * R[xs[-1]][endpoint]
                Ug = ident(4) if g == 1 else U
                trace_den = trace(mul(power(kernel, n), Ug))
                trace_num = trace(mul(mul(mul(raw_marked, power(kernel, n-2)), raw_marked), Ug))
                check(f'{label}_N{n}_twist{g}_denominator', denominator, trace_den)
                check(f'{label}_N{n}_twist{g}_marked_numerator', numerator, trace_num)
                twist_rows.append({'gauge_twist': g, 'partition_sum': denominator,
                                   'marked_path_sum': numerator,
                                   'matrix_partition_trace': trace_den,
                                   'matrix_marked_trace': trace_num})
            den = sum((x['partition_sum'] for x in twist_rows), F(0))/2
            num = sum((x['marked_path_sum'] for x in twist_rows), F(0))/2
            sp, mp = physical(S), physical(marked)
            phys_den = trace(power(sp, n))
            phys_num = trace(mul(mul(transpose(mp), mp), power(sp, n-2)))
            check(f'{label}_N{n}_averaged_denominator_is_physical_trace', den, phys_den)
            check(f'{label}_N{n}_averaged_numerator_is_physical_trace', num, phys_num)
            check(f'{label}_N{n}_ratio', num/den, F(1, 4) if label == 'correct' else F(0))
            row['models'][label] = {'twist_components': twist_rows,
                                    'Haar_averaged_partition': den,
                                    'Haar_averaged_marked_sum': num,
                                    'path_ratio': num/den,
                                    'physical_trace_numerator': phys_num,
                                    'physical_trace_denominator': phys_den,
                                    'physical_trace_ratio': phys_num/phys_den}
        periodic.append(row)

    result = {'status': 'all_exact_checks_passed',
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'scope': 'Finite Z2 structural comparator, not the Wilson score.',
              'state_order': states,
              'arithmetic': 'fractions.Fraction; no floating point or sampling',
              'conventions': {'inner_product': 'Counting orthonormal basis on the four states',
                              'Haar_weight_per_twist': F(1, 2),
                              'mark': 'R((a,s),(b,t))=s*t',
                              'marked_edges': '0->1 and N-1->g(0)',
                              'physical_trace_formula': 'Tr(M* M S^(N-2))/Tr(S^N), on ran(P)',
                              'P_s': 'Projection onto the constant sign vector',
                              'Q_s': 'Projection onto the odd sign vector'},
              'matrices': {'A': A, 'B': B, 'T': T, 'U_flip': U, 'P_s': P_s,
                           'Q_s': Q_s, 'P': P, 'R': R, 'K_correct': K, 'S': S,
                           'M_correct': M, 'K_naive': K_bad, 'M_naive': M_bad,
                           'S_physical': physical(S), 'M_correct_physical': physical(M)},
              'vacuum': vacuum, 'periodic_paths': periodic,
              'checks': checks, 'check_count': len(checks)}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('x', encoding='utf-8') as destination:
        destination.write(json.dumps(encode(result), indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'checks': len(checks),
                      'vacuum_correct': '1/4', 'vacuum_naive': '0',
                      'N3_correct': '1/4', 'N3_naive': '0',
                      'N4_correct': '1/4', 'N4_naive': '0',
                      'results': str(args.out)}))


if __name__ == '__main__':
    main()
