#!/usr/bin/env python3
"""Exact finite control, without sampling or Wilson data access."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path


def expect(weights, values):
    return sum((w * v for w, v in zip(weights, values)), F(0))


def mm(a, b):
    return [
        [sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def density_vertices(pi, cap):
    """Intersect a plane with the box by exhausting its one-free-coordinate edges.

    Positive pi makes every vertex have at least d-1 active box constraints.
    This enumeration does not use the threshold characterization.
    """
    vertices = set()
    for free in range(len(pi)):
        fixed = [i for i in range(len(pi)) if i != free]
        for values in product((F(0), cap), repeat=len(fixed)):
            density = [F(0)] * len(pi)
            for i, value in zip(fixed, values):
                density[i] = value
            density[free] = (1 - expect(pi, density)) / pi[free]
            if 0 <= density[free] <= cap:
                vertices.add(tuple(density))
    return sorted(vertices)


def run(plan_path):
    plan_bytes = plan_path.read_bytes()
    plan = json.loads(plan_bytes)
    assert plan['n_values'] == [2, 4, 8, 16, 32]
    assert plan['state_values'] == [-1, 0, 1]
    assert plan['lambda'] == '1/2'
    assert plan['density_cap'] == '3/2'
    lam, cap = F(plan['lambda']), F(plan['density_cap'])
    q = [F(x) for x in plan['state_values']]
    rows = []
    for n in plan['n_values']:
        pi = [F(1, 2 * n * n), 1 - F(1, n * n), F(1, 2 * n * n)]
        projection = [pi[:] for _ in pi]
        transition = [
            [lam * (i == j) + (1 - lam) * pi[j] for j in range(3)]
            for i in range(3)
        ]
        assert all(x > 0 for row in transition for x in row)
        assert all(sum(row) == 1 for row in transition)
        assert [sum(pi[i] * transition[i][j] for i in range(3))
                for j in range(3)] == pi
        assert all(pi[i] * transition[i][j] == pi[j] * transition[j][i]
                   for i, j in product(range(3), repeat=2))
        assert mm(projection, projection) == projection
        square = mm(transition, transition)
        assert square == [
            [lam * lam * (i == j) + (1 - lam * lam) * pi[j]
             for j in range(3)] for i in range(3)
        ]

        triples = [
            (s, left, right, pi[s] * transition[s][left] * transition[s][right])
            for s, left, right in product(range(3), repeat=3)
        ]
        assert len(triples) == 27
        assert sum(t[3] for t in triples) == 1
        assert [sum(w for _, _, right, w in triples if right == j)
                for j in range(3)] == pi
        conditional = [
            sum(w * q[right] for ss, _, right, w in triples if ss == s)
            / sum(w for ss, _, _, w in triples if ss == s)
            for s in range(3)
        ]
        assert conditional == [lam * x for x in q]
        mean_left = sum(w * q[left] for _, left, _, w in triples)
        mean_right = sum(w * q[right] for _, _, right, w in triples)
        assert mean_left == mean_right == 0
        covariance = sum(w * q[left] * q[right]
                         for _, left, right, w in triples) - mean_left * mean_right
        assert covariance == expect(pi, [x * x for x in conditional])
        assert covariance == lam * lam / (n * n)
        kappa = lam / n
        phi = [(x - mean_right) / kappa for x in conditional]
        assert phi == [n * x for x in q]
        h = expect(pi, [x * x for x in phi])
        l1 = expect(pi, [abs(x) for x in phi])
        fourth = expect(pi, [x ** 4 for x in phi])
        assert (h, l1, fourth) == (F(1), F(1, n), F(n * n))

        vertices = density_vertices(pi, cap)
        assert vertices
        responses = [expect(pi, [l * x for l, x in zip(d, phi)])
                     for d in vertices]
        optimum = max(responses)
        assert optimum == -min(responses)
        assert all(expect(pi, d) == 1 and all(0 <= x <= cap for x in d)
                   for d in vertices)
        assert all(x * x <= (cap - 1) * h for x in responses)
        dual_values = [c + cap * expect(pi, [max(x - c, F(0)) for x in phi])
                       for c in sorted(set(phi))]
        fill = (1 - cap * pi[2]) / pi[1]
        candidate = [F(0), fill, cap]
        candidate_response = expect(pi, [l * x for l, x in zip(candidate, phi)])
        assert expect(pi, candidate) == 1
        assert all(0 <= x <= cap for x in candidate)
        assert optimum == min(dual_values) == candidate_response == F(3, 4 * n)
        assert fill == 1 + F(1, 4 * (n * n - 1))

        unfilled_mass = expect(pi, [F(0), F(0), cap])
        assert unfilled_mass != 1
        rare_only_cap = 1 / pi[2]
        assert expect(pi, [F(0), F(0), rare_only_cap]) == 1
        assert rare_only_cap > cap
        rows.append({
            'n': n,
            'pi': list(map(str, pi)),
            'min_transition_entry': str(min(x for row in transition for x in row)),
            'transfer_eigenvalues': ['1', '1/2', '1/2'],
            'centered_transfer_norm': '1/2',
            'assigned_time_per_step': '1',
            'unit_step_logarithmic_gap': 'log(2)',
            'enumerated_joint_outcomes': len(triples),
            'conditional_mean': list(map(str, conditional)),
            'reflected_covariance': str(covariance),
            'kappa': str(kappa),
            'normalized_variance': str(h),
            'normalized_L1': str(l1),
            'normalized_fourth_moment': str(fourth),
            'density_polytope_vertices': [list(map(str, d)) for d in vertices],
            'vertex_maximum_response': str(optimum),
            'threshold_dual_minimum': str(min(dual_values)),
            'zero_atom_fill': str(fill),
            'unfilled_threshold_mass': str(unfilled_mass),
            'normalized_rare_only_density_cap': str(rare_only_cap),
            'negative_controls_rejected': ['missing_atom_fill', 'missing_fixed_cap'],
            'status': 'pass',
        })

    pi_sharp = [1 / cap, 1 - 1 / cap]
    density_sharp = [cap, F(0)]
    phi_sharp = [x - 1 for x in density_sharp]
    assert expect(pi_sharp, density_sharp) == 1
    assert expect(pi_sharp, phi_sharp) == 0
    h_sharp = expect(pi_sharp, [x * x for x in phi_sharp])
    response_sharp = expect(pi_sharp, [l * x for l, x in zip(density_sharp, phi_sharp)])
    assert response_sharp * response_sharp == (cap - 1) * h_sharp
    assert response_sharp * response_sharp > (cap - 1) / 2 * h_sharp

    return {
        'schema': 'director-a4-exact-control-result-v1',
        'status': 'pass',
        'arithmetic': 'Python fractions.Fraction; no tolerance, fitting or sampling',
        'plan_sha256': hashlib.sha256(plan_bytes).hexdigest(),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'executed_at_utc': datetime.now(timezone.utc).isoformat(),
        'scope': plan['scope'],
        'runs': rows,
        'sharp_bound': {
            'pi': list(map(str, pi_sharp)),
            'density': list(map(str, density_sharp)),
            'phi': list(map(str, phi_sharp)),
            'H': str(h_sharp),
            'response': str(response_sharp),
            'response_squared': str(response_sharp * response_sharp),
            'correct_bound': str((cap - 1) * h_sharp),
            'incorrect_half_coefficient_bound': str((cap - 1) / 2 * h_sharp),
            'negative_control_rejected': 'coefficient_divided_by_two',
            'status': 'pass',
        },
        'limitations': [
            'Finite table checks algebra; the stated n-to-infinity conclusion uses the analytic formulas.',
            'Stationary reversible triple, not a finite thermal circle or Wilson discretization.',
            'No production-array access, random simulation, external proof build or independent external review.',
        ],
    }


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled; do not run this check with -O.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--plan', type=Path, default=Path(__file__).with_name('plan.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit('Refusing to overwrite an existing result; preserve each execution receipt.')
    try:
        result = run(args.plan)
    except Exception as error:
        args.output.write_text(json.dumps({
            'status': 'failed', 'error_type': type(error).__name__, 'error': str(error),
            'plan_sha256': hashlib.sha256(args.plan.read_bytes()).hexdigest(),
            'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'executed_at_utc': datetime.now(timezone.utc).isoformat(),
        }, indent=2) + '\n')
        raise
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'cases': len(result['runs']),
                      'output': str(args.output), 'plan_sha256': result['plan_sha256'],
                      'script_sha256': result['script_sha256']}))
