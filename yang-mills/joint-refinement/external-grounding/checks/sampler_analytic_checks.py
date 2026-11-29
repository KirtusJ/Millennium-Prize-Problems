#!/usr/bin/env python3
"""Deterministic density/normalization audit; no RNG or Markov transitions.

The fixed formulas are independently integrated at 80 decimal digits. These
numerical cross-checks accompany, and do not replace, the algebraic derivation.
No production array is read, edited, replayed or extended.
"""
from pathlib import Path
import hashlib
import json
import mpmath as mp

HERE = Path(__file__).resolve().parent
READING = HERE.parent
OUTPUT = HERE / 'sampler-analytic-checks.json'
TILTS = ('0', '1', '1.999', '2', '2.001', '3.5', '8', '24')
mp.mp.dps = 80
TOLERANCE = mp.mpf('1e-60')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    if OUTPUT.exists():
        raise FileExistsError('Exclusive output already exists')
    source_index = READING / 'frozen-score-pilot-20261128/source-snapshots/index.json'
    index = json.loads(source_index.read_text())
    provenance = []
    for row in index['files']:
        original = Path(row['original_path'])
        archived = READING / 'frozen-score-pilot-20261128' / row['archived_path']
        left, right = digest(original), digest(archived)
        provenance.append({'original_path': str(original), 'archived_path': str(archived),
                           'expected_sha256': row['sha256'], 'original_sha256': left,
                           'archived_sha256': right,
                           'passed': left == right == row['sha256']})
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
            # X has Gamma(shape=3/2,rate=a). The acceptance rule is sqrt(1-X/2)
            # on [0,2]. This is the exact distribution-level code comparison.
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
    result = {'scope': __doc__, 'precision_decimal_digits': mp.mp.dps,
              'fixed_tolerance': str(TOLERANCE), 'source_index_sha256': digest(source_index),
              'program_sha256': digest(Path(__file__)), 'source_provenance': provenance,
              'tilts': rows, 'deterministic_check_count': sum(len(x['checks']) for x in rows),
              'passed': all(x['passed'] for x in provenance) and
                        all(c['passed'] for row in rows for c in row['checks']),
              'limits': ['Arbitrary precision numerical integration, not interval arithmetic.',
                         'No new random sample, Markov update, or production-data read.',
                         'Target/invariance agreement does not certify finite-chain stationarity.']}
    with OUTPUT.open('x') as f:
        json.dump(result, f, indent=2); f.write('\n')
    print(json.dumps({'path': str(OUTPUT), 'sha256': digest(OUTPUT),
                      'passed': result['passed'], 'checks': result['deterministic_check_count']}))
    if not result['passed']:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
