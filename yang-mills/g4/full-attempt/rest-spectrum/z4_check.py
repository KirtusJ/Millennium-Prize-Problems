"""Recombine Z4's published quadrature rows. Use the pinned Git blobs or their public copies."""
from pathlib import Path
import hashlib
import json
import math
import re
import subprocess
from urllib.request import urlopen

import numpy as np

REV = '3d79c479526dd9482afb1179537e9a0b6d67f38f'
DIR = 'yang-mills/z4/femto/'
SPLITS = ((0, 1, 2, 3), (4, 5, 6), (7, 8, 9))
NODES, WEIGHTS = np.polynomial.legendre.leggauss(10)
NODES, WEIGHTS = (NODES + 1) / 2, WEIGHTS / 2
ROW = re.compile(r'^  (?:node=(\d+) )?a=([\d.]+) w=([\d.]+) <dS>=([+-][\d.]+) \+- ([\d.]+)$', re.M)


def read(name):
    path = DIR + name
    result = subprocess.run(['git', 'cat-file', 'blob', REV + ':' + path],
                            cwd=Path(__file__).parent, capture_output=True)
    if result.returncode == 0:
        return result.stdout
    url = 'https://raw.githubusercontent.com/KirtusJ/Millennium-Prize-Problems/' + REV + '/' + path
    with urlopen(url, timeout=20) as response:
        return response.read()


def recombine(side, n, beta, burn, count, seed, split):
    files = {}
    rows = {}
    for group in SPLITS if split else (tuple(range(10)),):
        suffix = 's' + str(seed) + 'nodes' + '-'.join(map(str, group)) if split else ''
        name = f'seamratio_v{4 if split else 2}_meas_d3L{side}n{n}b{beta}Q10{suffix}_result.txt'
        raw = read(name)
        files[name] = hashlib.sha256(raw).hexdigest()
        data = raw.decode()
        assert f'case d=3 L={side} n={n} beta={beta:.1f} Q=10 therm={burn} meas={count} bins=20 seed={seed}' in data
        parsed = ROW.findall(data)
        completed = []
        for ordinal, (index, alpha, w, mean, error) in enumerate(parsed):
            i = int(index) if split else ordinal
            assert i == group[ordinal] and i not in rows
            assert abs(float(alpha) - NODES[i]) < 5.1e-7
            assert abs(float(w) - WEIGHTS[i]) < 5.1e-7
            rows[i] = (-beta * WEIGHTS[i] * float(mean), beta * WEIGHTS[i] * float(error))
            completed.append(i)
        footer = re.search(r'log Gamma = ([+-]?[\d.]+) \+- ([\d.]+)', data)
        if footer:
            assert completed == list(group)
            assert abs(sum(rows[i][0] for i in group) - float(footer[1])) < 8e-6
            assert abs(math.sqrt(sum(rows[i][1]**2 for i in group)) - float(footer[2])) < 8e-6
    out = dict(nodes=sorted(rows), files=files, period_in_links=n, spatial_side=side)
    if len(rows) == 10:
        lg = float(sum(rows[i][0] for i in range(10)))
        err = math.sqrt(sum(rows[i][1]**2 for i in range(10)))
        gamma = math.exp(lg)
        upper = math.exp(lg + 4*err)
        out.update(log_ratio=lg, reported_bin_error=err, ratio=gamma,
                   upper_four_error=upper, M0=gamma-1 >= -4*err*gamma, M1=upper < 2)
        if seed == 4032:
            out.update(T1=abs(lg-0.585) <= 4*math.hypot(err, 0.063),
                       distances_to_Q16=[abs(lg-0.378), abs(lg-0.588)])
    return out


def main():
    return dict(revision=REV, coarse=recombine(4, 8, 4, 300, 6000, 1036, False),
                fine=recombine(6, 12, 6, 300, 6000, 3048, True),
                T1=recombine(4, 4, 4, 1500, 12000, 4032, True))


if __name__ == '__main__':
    print(json.dumps(main()))
