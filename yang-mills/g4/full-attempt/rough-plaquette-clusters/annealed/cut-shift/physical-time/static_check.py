"""SU(2) Haar class quadrature for the one-link character and Fisher bounds."""
import json
import numpy as np
from singlet_checks import bessel


def check():
    theta = np.pi * np.arange(1, 257) / 257
    haar = 2 * np.sin(theta)**2 / 257
    rows = []
    for beta in (0.01, 0.25, 2.3, 4):
        s = 6 * beta
        weights = haar * np.exp(s*(np.cos(theta)-1))
        weights /= sum(weights)
        fisher = float(weights @ (s*np.sin(theta))**2)
        assert abs(fisher - 3*s*(weights @ np.cos(theta))) < 1e-11
        for d in (1, 2, 3, 4):
            moment = float(weights @ (np.sin((d+1)*theta)/((d+1)*np.sin(theta))))
            exact = bessel(d+1,s)/bessel(1,s)
            ceiling = np.sqrt(3*s/(3*s+d*(d+2)))
            assert abs(exact-moment) < 1e-12 and 0 <= moment <= ceiling
            if d==2:
                assert moment <= s/(4+s)
            rows.append([beta, d, moment, float(ceiling)])
    return dict(samples=rows)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
