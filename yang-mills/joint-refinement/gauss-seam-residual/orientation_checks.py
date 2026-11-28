#!/usr/bin/env python3
"""Exact nonsymmetric-mark Z2 seam comparator; refuses existing output.

This standalone control does not import or modify the original seam checker.
Only N=3 and N=4 are enumerated. All arithmetic is rational.
"""

from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def tr(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def tp(a):
    return [list(row) for row in zip(*a)]


def power(a, n):
    assert n >= 0
    result = eye(len(a))
    for _ in range(n):
        result = mm(result, a)
    return result


def kron(a, b):
    return [[a[i][j] * b[s][t]
             for j in range(len(a[0])) for t in range(len(b[0]))]
            for i in range(len(a)) for s in range(len(b))]


def hadamard(a, b):
    return [[x*y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def physical(a):
    return [[sum((a[2*i+s][2*j+t] for s in range(2) for t in range(2)), F(0))/2
             for j in range(2)] for i in range(2)]


def mv(a, v):
    return [sum((x*y for x, y in zip(row, v)), F(0)) for row in a]


def norm2(v):
    return sum((x*x for x in v), F(0))


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def main():
    parser = ArgumentParser()
    parser.add_argument('--out', type=Path,
                        required=True)
    args = parser.parse_args()
    if args.out.exists():
        parser.error(f'refusing to overwrite existing output: {args.out}')

    checks = []

    def check(name, actual, expected):
        if actual != expected:
            raise AssertionError(f'{name}: {actual!r} != {expected!r}')
        checks.append({'name': name, 'passed': True})

    states = [(a, s) for a in (0, 1) for s in (1, -1)]
    state_index = {x: i for i, x in enumerate(states)}
    A = [[F(2, 3), F(1, 3)], [F(1, 3), F(2, 3)]]
    D = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
    Ps = [[F(1, 2)] * 2 for _ in range(2)]
    P = kron(eye(2), Ps)
    U = [[F(states[i] == (states[j][0], -states[j][1]))
          for j in range(4)] for i in range(4)]
    T = kron(A, D)
    M0 = [[F(1), F(-1)], [F(0), F(0)]]
    R0 = [[M0[a][b]/A[a][b] for b, _ in states] for a, _ in states]
    K = hadamard(T, R0)
    S = mm(mm(P, T), P)
    M = mm(mm(P, K), P)
    Mp, Sp = physical(M), physical(S)

    check('marked_kernel', K, kron(M0, D))
    check('projected_marked_operator', M, kron(M0, Ps))
    check('physical_marked_operator', Mp, M0)
    check('physical_unmarked_operator', Sp, A)
    check('Gauss_projector', P, [[(F(i == j)+U[i][j])/2 for j in range(4)] for i in range(4)])
    check('P_commutes_T', mm(P, T), mm(T, P))
    check('P_commutes_K', mm(P, K), mm(K, P))
    check('mark_is_not_symmetric', R0 == tp(R0), False)
    check('M_star_M', mm(tp(Mp), Mp), [[F(1), F(-1)], [F(-1), F(1)]])
    check('M_M_star', mm(Mp, tp(Mp)), [[F(2), F(0)], [F(0), F(0)]])
    check('M_squared', mm(Mp, Mp), Mp)
    check('M_times_unnormalized_physical_vacuum', mv(Mp, [F(1), F(1)]), [F(0), F(0)])
    check('M_star_times_unnormalized_physical_vacuum', mv(tp(Mp), [F(1), F(1)]), [F(1), F(-1)])

    phi = [F(1, 2)] * 4
    norms = {'M_phi_squared': norm2(mv(M, phi)),
             'M_star_phi_squared': norm2(mv(tp(M), phi))}
    check('vacuum_correct_norm', norms['M_phi_squared'], F(0))
    check('vacuum_wrong_adjoint_norm', norms['M_star_phi_squared'], F(1))

    # The pair marks below refer to a central state x0 and a gauge-twisted
    # closing copy gx0. Only the named first/second arguments are exchanged.
    orientations = {
        'central_first_both': {
            'description': 'R0(x0,x1) R0(gx0,x_last)',
            'trace_product': 'M* M', 'left': K, 'right': tp(K),
            'physical_product': mm(tp(Mp), Mp)},
        'central_second_both': {
            'description': 'R0(x1,x0) R0(x_last,gx0)',
            'trace_product': 'M M*', 'left': tp(K), 'right': K,
            'physical_product': mm(Mp, tp(Mp))},
        'only_backward_reversed': {
            'description': 'R0(x0,x1) R0(x_last,gx0)',
            'trace_product': 'M M', 'left': K, 'right': K,
            'physical_product': mm(Mp, Mp)},
    }
    supplied_guesses = {
        (3, 'central_first_both'): F(9, 14),
        (4, 'central_first_both'): F(9, 41),
        (3, 'central_second_both'): F(9, 7),
        (4, 'central_second_both'): F(45, 41),
    }
    guess_results, failed_guesses, rows = [], [], []
    for n in (3, 4):
        row = {'N': n, 'paths_per_twist': 4**n, 'twists': 2, 'orientations': {}}
        phys_den = tr(power(Sp, n))
        for name, spec in orientations.items():
            components = []
            for g in (1, -1):
                denominator = numerator = F(0)
                for xs in product(range(4), repeat=n):
                    a0, s0 = states[xs[0]]
                    gx0 = state_index[(a0, g*s0)]
                    ys = xs[1:] + (gx0,)
                    weight = F(1)
                    for x, y in zip(xs, ys):
                        weight *= T[x][y]
                    if name == 'central_first_both':
                        mark = R0[xs[0]][xs[1]] * R0[gx0][xs[-1]]
                    elif name == 'central_second_both':
                        mark = R0[xs[1]][xs[0]] * R0[xs[-1]][gx0]
                    else:
                        mark = R0[xs[0]][xs[1]] * R0[xs[-1]][gx0]
                    denominator += weight
                    numerator += weight * mark
                Ug = eye(4) if g == 1 else U
                td = tr(mm(power(T, n), Ug))
                tn = tr(mm(mm(mm(spec['left'], power(T, n-2)), spec['right']), Ug))
                check(f'N{n}_{name}_twist{g}_partition', denominator, td)
                check(f'N{n}_{name}_twist{g}_marked_trace', numerator, tn)
                components.append({'gauge_twist': g, 'partition_sum': denominator,
                                   'marked_sum': numerator, 'matrix_partition': td,
                                   'matrix_marked_sum': tn})
            den = sum((c['partition_sum'] for c in components), F(0))/2
            num = sum((c['marked_sum'] for c in components), F(0))/2
            pn = tr(mm(spec['physical_product'], power(Sp, n-2)))
            check(f'N{n}_{name}_physical_partition', den, phys_den)
            check(f'N{n}_{name}_physical_marked_trace', num, pn)
            ratio = num/den
            if name == 'central_first_both':
                algebraic_ratio = F(18, 3**n+1)
            elif name == 'central_second_both':
                algebraic_ratio = F(3**n+9, 3**n+1)
            else:
                algebraic_ratio = F(9, 3**n+1)
            check(f'N{n}_{name}_closed_form', ratio, algebraic_ratio)
            row['orientations'][name] = {
                'pair_marks': spec['description'], 'physical_trace_product': spec['trace_product'],
                'twist_components': components, 'Haar_averaged_partition': den,
                'Haar_averaged_marked_sum': num, 'physical_trace_numerator': pn,
                'physical_trace_denominator': phys_den, 'ratio': ratio}
            if (n, name) in supplied_guesses:
                guess = supplied_guesses[(n, name)]
                gr = {'N': n, 'orientation': name, 'supplied_guess': guess,
                      'computed': ratio, 'matched': guess == ratio}
                guess_results.append(gr)
                if guess != ratio:
                    failed_guesses.append(gr)
        rows.append(row)

    result = {
        'status': 'all_exact_checks_passed',
        'scope': 'Finite Z2 structural orientation comparator, not a Wilson score.',
        'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'output_policy': 'Refuse existing output; exclusive create also protects against races.',
        'arithmetic': 'fractions.Fraction; no floating point or sampling',
        'state_order': states,
        'matrices': {'A': A, 'D': D, 'T': T, 'P': P, 'R0': R0, 'K': K,
                     'S': S, 'M': M, 'physical_M': Mp,
                     'physical_M_star_M': mm(tp(Mp), Mp),
                     'physical_M_M_star': mm(Mp, tp(Mp))},
        'vacuum_norms': norms,
        'periodic_paths': rows,
        'supplied_guess_checks': guess_results,
        'failed_supplied_guesses': failed_guesses,
        'orientation_warning': 'Reversing only the backward mark produces M^2, not M M*. The latter requires the central coordinate to occupy the second argument in both marks.',
        'checks': checks, 'check_count': len(checks)}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    # Do not silently replace an artifact, even if another process races us.
    try:
        with args.out.open('x', encoding='utf-8') as out:
            out.write(json.dumps(encode(result), indent=2) + '\n')
    except FileExistsError:
        parser.error(f'refusing to overwrite existing output: {args.out}')
    print(json.dumps({'status': result['status'], 'checks': len(checks),
                      'code_sha256': result['code_sha256'],
                      'failed_supplied_guesses': len(failed_guesses),
                      'results': str(args.out)}))


if __name__ == '__main__':
    main()
