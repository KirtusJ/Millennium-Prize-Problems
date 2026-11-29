#!/usr/bin/env python3
"""Portable replay of the 37 retained deterministic sampler-integral checks.

No RNG, Markov transition, production array, network access, or private path is
used. The original audit's nine source/archive hash checks are not repeated.
Numerical integration at high precision is not interval arithmetic or proof.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform

import mpmath as mp

TILTS = ('0', '1', '1.999', '2', '2.001', '3.5', '8', '24')
mp.mp.dps = 80
TOLERANCE = mp.mpf('1e-60')


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def calculate():
    rows = []
    for text in TILTS:
        a = mp.mpf(text)
        direct = [2/mp.pi * mp.quad(lambda theta: mp.exp(a*mp.cos(theta)) *
                  mp.sin(theta)**2 * mp.cos(theta)**power, [0, mp.pi/2, mp.pi])
                  for power in range(3)]
        z = 1 if not a else 2*mp.besseli(1, a)/a
        mean = 0 if not a else mp.besseli(2, a)/mp.besseli(1, a)
        second = mp.mpf(1)/4 if not a else 1-3*mean/a
        checks = [
            ('normalized_haar_partition', abs(direct[0]/z-1)),
            ('mean_scalar', abs(direct[1]/direct[0]-mean)),
            ('second_scalar_moment', abs(direct[2]/direct[0]-second)),
            ('conditional_link_ward', abs(a*(1-direct[2]/direct[0])/3-direct[1]/direct[0]))]
        if a >= 2:
            mass = mp.quad(lambda x: a**mp.mpf('1.5') / mp.gamma(mp.mpf('1.5')) *
                           mp.sqrt(x)*mp.exp(-a*x)*mp.sqrt(1-x/2), [0, 1, 2])
            target_mass = (a**mp.mpf('1.5') * mp.exp(-a) /
                           (mp.gamma(mp.mpf('1.5'))*mp.sqrt(2))) * mp.pi*z/2
            checks.append(('kp_accepted_mass', abs(mass/target_mass-1)))
        rows.append({'tilt': text, 'direct_partition': mp.nstr(direct[0], 60),
                     'mean': mp.nstr(mean, 60), 'vector_component_second_moment':
                     mp.nstr((1-second)/3, 60),
                     'checks': [{'name': name, 'absolute_or_relative_error': mp.nstr(error, 12),
                                 'passed': bool(error < TOLERANCE)} for name,error in checks]})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--reference', type=Path,
                        default=Path(__file__).with_name('sampler-analytic-checks.json'))
    args = parser.parse_args()
    if args.output.exists() or args.receipt.exists():
        raise FileExistsError('Choose fresh output and receipt paths; historical files are immutable.')
    if args.output.resolve() == args.receipt.resolve():
        raise ValueError('Output and receipt must be different paths.')
    reference = json.loads(args.reference.read_bytes())
    rows = calculate()
    count = sum(len(row['checks']) for row in rows)
    passed = all(c['passed'] for row in rows for c in row['checks'])
    identical = rows == reference['tilts']
    result = {
        'scope': __doc__, 'precision_decimal_digits': mp.mp.dps,
        'fixed_tolerance': str(TOLERANCE), 'tilts': rows,
        'deterministic_check_count': count, 'passed': passed,
        'scientific_rows_identical_to_retained_audit': identical,
        'private_source_hash_checks_repeated': False,
    }
    with args.output.open('x') as f:
        json.dump(result, f, indent=2)
        f.write('\n')
    receipt = {
        'schema': 'a4-portable-integral-replay-v1',
        'python_version': platform.python_version(), 'mpmath_version': mp.__version__,
        'program_sha256': sha256(Path(__file__)),
        'reference_sha256': sha256(args.reference), 'output_sha256': sha256(args.output),
        'deterministic_check_count': count, 'passed': passed,
        'scientific_rows_identical_to_retained_audit': identical,
        'new_empirical_samples': 0, 'production_arrays_read': 0,
        'source_provenance_checks_repeated': 0,
        'limits': ['Same formulas and same mpmath backend; reproducibility, not independent validation.',
                   'Not interval arithmetic and not a finite-chain stationarity certificate.'],
    }
    with args.receipt.open('x') as f:
        json.dump(receipt, f, indent=2)
        f.write('\n')
    print(json.dumps(receipt, sort_keys=True))
    if not (passed and identical and count == 37):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
