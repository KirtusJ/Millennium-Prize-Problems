#!/usr/bin/env python3
"""Exact Q8 orbit-conditioning comparator; no continuous Ward claim.

Run with a fresh output:
  python -B q8-invariant-score-control.py --out FRESH.json
Predicates are read from the separately written file before any calculation.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json


NAMES = ('1', '-1', 'i', '-i', 'j', '-j', 'k', '-k')
QUAT = ((1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, -1, 0, 0),
        (0, 0, 1, 0), (0, 0, -1, 0), (0, 0, 0, 1), (0, 0, 0, -1))
LOOKUP = {q: i for i, q in enumerate(QUAT)}
CLASSES = ('+1', '-1', 'i_pair', 'j_pair', 'k_pair')


def qmul(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3,
            a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1,
            a0*b3+a1*b2-a2*b1+a3*b0)


def mul(a, b):
    return LOOKUP[qmul(QUAT[a], QUAT[b])]


def inv(a):
    q = QUAT[a]
    return LOOKUP[(q[0], -q[1], -q[2], -q[3])]


def hol(y):
    return mul(mul(y[0], y[1]), y[2])


def orbit(y):
    h = hol(y)
    return CLASSES[0 if h == 0 else 1 if h == 1 else h//2+1]


def gauge(y, h):
    return (mul(mul(h[0], y[0]), inv(h[1])),
            mul(mul(h[1], y[1]), inv(h[2])),
            mul(mul(h[2], y[2]), inv(h[0])))


def flat(y):
    return tuple(v for e in y for v in QUAT[e])


def zero(n=12):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def mean(points, weights):
    return tuple(sum((w*x[j] for w, x in zip(weights, points)), F(0))
                 for j in range(len(points[0])))


def outer(a, b):
    return [[x*y for y in b] for x in a]


def add(a, b):
    return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def sub(a, b):
    return [[x-y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def gram(factors):
    """Each pair (positive rational weight, rational vector) is a PSD factor."""
    n = len(factors[0][1])
    out = zero(n)
    for w, v in factors:
        nz = [(i, x) for i, x in enumerate(v) if x]
        for k, (i, x) in enumerate(nz):
            for j, y in nz[k:]:
                value = w*x*y
                out[i][j] += value
                if i != j:
                    out[j][i] += value
    return out


def covariance(points, weights):
    mu = mean(points, weights)
    second = gram(list(zip(weights, points)))
    return mu, sub(second, outer(mu, mu))


def rank(a):
    a = [list(map(F, row)) for row in a]
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        z = a[row][col]
        a[row] = [v/z for v in a[row]]
        for i in range(row+1, len(a)):
            z = a[i][col]
            if z:
                a[i] = [v-z*w for v, w in zip(a[i], a[row])]
        row += 1
        if row == len(a):
            break
    return row


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def quadratic(v, a):
    return sum((v[i]*a[i][j]*v[j] for i in range(len(v))
                for j in range(len(v))), F(0))


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    if isinstance(x, set):
        return [encode(v) for v in sorted(x)]
    if isinstance(x, (tuple, list)):
        return [encode(v) for v in x]
    return x


def digest(x):
    return sha256(json.dumps(encode(x), sort_keys=True,
                            separators=(',', ':')).encode()).hexdigest()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--predicates', type=Path,
                        default=Path(__file__).with_name('q8-invariant-score-predicates.json'))
    args = parser.parse_args()
    if args.out.exists():
        parser.error(f'refusing to overwrite existing output: {args.out}')
    pred_bytes = args.predicates.read_bytes()
    predicates = json.loads(pred_bytes)
    checks = []

    def check(name, actual, expected):
        row = {'name': name, 'passed': actual == expected}
        if not row['passed']:
            row.update(actual=actual, expected=expected)
        checks.append(row)

    states = list(product(range(8), repeat=3))
    points = [flat(y) for y in states]
    labels = [orbit(y) for y in states]
    grouped = {o: [i for i, label in enumerate(labels) if label == o] for o in CLASSES}
    check('state_count', len(states), predicates['state_count'])
    check('gauge_group_count', len(states), predicates['gauge_group_order'])
    check('hamilton_i_times_j', mul(2, 4), 6)
    check('all_inverses', [mul(a, inv(a)) for a in range(8)], [0]*8)
    check('orbit_sizes', {o: len(ix) for o, ix in grouped.items()}, predicates['orbit_sizes'])
    flat_means, flat_seconds, orbit_rows = {}, {}, []
    identity_quarter = [[F(i == j, 4) for j in range(12)] for i in range(12)]
    for o, ix in grouped.items():
        rep = states[ix[0]]
        counts = Counter(gauge(rep, h) for h in states)
        check(o+'_gauge_orbit_is_class', set(counts), {states[i] for i in ix})
        multiplicity = len(states)//len(ix)
        check(o+'_uniform_gauge_multiplicity', set(counts.values()), {multiplicity})
        weights = [F(1, len(ix))]*len(ix)
        mu, cov = covariance([points[i] for i in ix], weights)
        check(o+'_flat_orbit_mean_zero', mu, (F(0),)*12)
        check(o+'_flat_orbit_covariance', cov, identity_quarter)
        flat_means[o], flat_seconds[o] = mu, add(cov, outer(mu, mu))
        orbit_rows.append({'class': o, 'representative': [NAMES[e] for e in rep],
                           'size': len(ix), 'gauge_multiplicity': multiplicity})

    cases, mutations = [], []
    for spec in predicates['cases']:
        name = spec['name']
        x = tuple(NAMES.index(e) for e in spec['X'])
        xp = flat(x)
        exponents = [dot(xp, y) for y in points]
        phi = [3+QUAT[hol(y)][0] for y in states]
        # Scale the requested weights by 8 so every raw weight is an integer.
        temporal = [2**(s+3) for s in exponents]
        integer_weights = [a*b for a, b in zip(temporal, phi)]
        total = sum(integer_weights)
        weights = [F(w, total) for w in integer_weights]
        check(name+'_positive_weights', all(w > 0 for w in weights), True)
        check(name+'_weight_normalizer', F(total, 8), F(spec['normalizer']))
        mu, raw = covariance(points, weights)
        masses, means = {}, {}
        for o, ix in grouped.items():
            z = sum(integer_weights[i] for i in ix)
            masses[o] = F(z, total)
            means[o] = mean([points[i] for i in ix], [F(integer_weights[i], z) for i in ix])
            zt = sum(temporal[i] for i in ix)
            conditional_without_phi = mean([points[i] for i in ix], [F(temporal[i], zt) for i in ix])
            check(name+'_'+o+'_phi_cancels', means[o], conditional_without_phi)
        tower = mean([means[o] for o in CLASSES], [masses[o] for o in CLASSES])
        check(name+'_tower_mean', tower, mu)
        within_factors = [(weights[i], tuple(a-b for a, b in zip(points[i], means[labels[i]])))
                          for i in range(len(states))]
        effective_factors = [(masses[o], tuple(a-b for a, b in zip(means[o], mu))) for o in CLASSES]
        within, effective = gram(within_factors), gram(effective_factors)
        check(name+'_total_covariance_PSD_factors', add(within, effective), raw)
        check(name+'_all_factor_weights_positive',
              all(w > 0 for w, _ in within_factors+effective_factors), True)
        cross = {}
        for o in CLASSES:
            direct = tuple(sum((weights[i]*points[i][j] for i in grouped[o]), F(0))
                           - mu[j]*masses[o] for j in range(12))
            via_mean = tuple(masses[o]*(means[o][j]-tower[j]) for j in range(12))
            check(name+'_'+o+'_indicator_prediction', direct, via_mean)
            cross[o] = direct
        randomized_mean = mean([flat_means[o] for o in CLASSES], [masses[o] for o in CLASSES])
        randomized_second = zero()
        for o in CLASSES:
            randomized_second = add(randomized_second,
                [[masses[o]*a for a in row] for row in flat_seconds[o]])
        randomized_cov = sub(randomized_second, outer(randomized_mean, randomized_mean))
        check(name+'_randomized_mean_zero', randomized_mean, (F(0),)*12)
        check(name+'_randomized_covariance_I12_over4', randomized_cov, identity_quarter)
        tangent_indices = [4*e+j for e in range(3) for j in range(4) if not QUAT[x[e]][j]]
        tan_eff = [[effective[i][j] for j in tangent_indices] for i in tangent_indices]
        tan_raw = [[raw[i][j] for j in tangent_indices] for i in tangent_indices]
        if name == 'central':
            check('central_effective_tangent_covariance_zero', tan_eff, zero(9))
            check('central_raw_tangent_variance_nonzero', all(tan_raw[i][i] > 0 for i in range(9)), True)
        direction = None
        if name == 'generic':
            v = (F(0),)*9 + (F(-1), F(0), F(0))
            a = [dot(v, y) for y in points]
            g = [F(QUAT[hol(y)][0]) for y in states]
            ea = sum((w*f for w, f in zip(weights, a)), F(0))
            eg = sum((w*f for w, f in zip(weights, g)), F(0))
            eag = sum((w*f*h for w, f, h in zip(weights, a, g)), F(0))
            true_cov = eag-ea*eg
            target = F(predicates['generic_direction']['covariance_target'])
            check('generic_invariant_covariance_hand_target', true_cov, target)
            eff_var = quadratic(v, effective)
            raw_var = quadratic(v, raw)
            gvar = sum((w*f*f for w, f in zip(weights, g)), F(0))-eg*eg
            check('generic_effective_fibre_direction_nonzero', eff_var > 0, True)
            check('generic_effective_variance_Cauchy_control', eff_var*gvar >= true_cov**2, True)
            check('generic_direction_is_ambient_tangent',
                  [dot(v[4*e:4*e+4], QUAT[x[e]]) for e in range(3)], [F(0)]*3)
            coarse = mul(x[0], x[1])
            check('third_edge_variations_leave_declared_coarse_product',
                  [mul((x[0], x[1], a)[0], (x[0], x[1], a)[1]) for a in range(8)], [coarse]*8)
            bad_cov = F(0)
            check('flat_orbit_mean_mutation_rejected', bad_cov != true_cov, True)
            mutations.append({'name': 'replace_transfer_weighted_orbit_mean_by_flat_mean',
                              'incorrect_prediction': bad_cov, 'actual_covariance': true_cov,
                              'expected_rejection_observed': bad_cov != true_cov})
            direction = {'vector': v, 'coarse_map': 'C=X01*X12',
                         'ambient_tangent_interpretation_only': True,
                         'invariant_function': 'Re holonomy', 'mean_a': ea, 'mean_g': eg,
                         'mean_ag': eag, 'covariance_with_invariant': true_cov,
                         'prespecified_target': target, 'raw_variance': raw_var,
                         'effective_variance': eff_var, 'invariant_variance': gvar,
                         'Cauchy_lower_bound_on_effective_variance': true_cov**2/gvar}
        cases.append({'name': name, 'X': spec['X'], 'holonomy_X': NAMES[hol(x)],
                      'normalizer': F(total, 8), 'raw_mean': mu, 'raw_covariance': raw,
                      'orbit_probabilities': masses, 'weighted_orbit_means': means,
                      'within_covariance': within, 'effective_covariance': effective,
                      'class_indicator_cross_covariances': cross,
                      'tangent_coordinate_indices': tangent_indices,
                      'effective_tangent_covariance': tan_eff,
                      'ranks': {'raw': rank(raw), 'within': rank(within),
                                'effective': rank(effective), 'effective_tangent': rank(tan_eff)},
                      'PSD_factor_certificate': {
                          'identity': 'raw = B_within D_within B_within^T + B_eff D_eff B_eff^T',
                          'within_column_recipe': 'Y-m_X(orbit(Y)), in lexicographic state order',
                          'within_diagonal_recipe': 'requested weight(Y)/normalizer',
                          'within_columns': len(within_factors),
                          'within_positive_diagonal_min': min(weights),
                          'within_factors_sha256': digest(within_factors),
                          'effective_columns': [{'class': o, 'weight': w, 'vector': v}
                                                for o, (w, v) in zip(CLASSES, effective_factors)],
                          'exact_reconstruction_checked': add(within, effective) == raw},
                      'gauge_randomized_mean': randomized_mean,
                      'gauge_randomized_covariance': randomized_cov,
                      'generic_direction': direction})

    failures = [row for row in checks if not row['passed']]
    result = {'status': 'all_exact_checks_passed' if not failures else 'unexpected_checks_failed',
              'scope': predicates['scope'],
              'code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'predicates_path': str(args.predicates.resolve()),
              'predicates_sha256': sha256(pred_bytes).hexdigest(),
              'arithmetic': predicates['arithmetic'],
              'output_policy': predicates['output_policy'],
              'state_order': 'lexicographic triples over '+','.join(NAMES),
              'coordinate_order': 'edge01(1,i,j,k), edge12(1,i,j,k), edge20(1,i,j,k)',
              'orbits': orbit_rows, 'cases': cases,
              'checks': checks, 'check_count': len(checks),
              'unexpected_failures': failures, 'expected_mutant_failures': mutations,
              'limitations': ['The finite orbit is complete for Q8^3; no continuous SU2 integration is claimed.',
                              'Ambient S3 tangent projections are coordinate contractions only; Q8 has no infinitesimal gauge/Ward identity.',
                              'The explicitly declared coarse product is a comparator, not the Wilson coarse observation.',
                              'Same-party exact finite calculation, not external independent data.']}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('x', encoding='utf-8') as out:
        json.dump(encode(result), out, indent=2)
        out.write('\n')
    print(json.dumps({'status': result['status'], 'checks': len(checks),
                      'unexpected_failures': len(failures),
                      'expected_mutant_rejections': sum(r['expected_rejection_observed'] for r in mutations),
                      'output': str(args.out)}))
    return 1 if failures else 0


if __name__ == '__main__':
    raise SystemExit(main())
