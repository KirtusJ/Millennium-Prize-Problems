"""Exact finite-period tests for the conditional bridge telescope and its signed error."""
from fractions import Fraction as Q
import json
import numpy as np


def controls():
    law = np.array([Q(3, 16), Q(1, 2), Q(5, 16)], dtype=object)
    const = np.stack([law] * 3)
    group = np.array([[Q(3, 8), 0, Q(5, 8)], [0, 1, 0], [Q(3, 8), 0, Q(5, 8)]], dtype=object)
    unit = np.eye(3, dtype=int).astype(object)
    def kernel(t):
        return const + Q(1, 2)**t*(group-const) + Q(1, 4)**t*(unit-group)
    obs = [np.array(x, dtype=object) for x in ((-1, 0, 1), (-1, Q(1, 2), 1), (1, 0, -1))]
    def thermal(n):
        half = kernel(n//2)
        trace = np.trace(kernel(n))
        cut = half*half.T / trace
        assert np.sum(cut) == 1 and np.all(cut > 0)
        def mean(a):
            return np.trace(np.diag(a) @ kernel(n)) / trace
        def cov(a, b, t):
            return (np.trace(np.diag(a) @ kernel(t) @ np.diag(b) @ kernel(n-t))/trace
                    - mean(a)*mean(b))
        def bridge(a, t):
            return (kernel(t) @ np.diag(a) @ kernel(n//2-t))/half
        return cov, bridge, cut

    windows = full = negative = 0
    maximum = Q(0)
    # Include periods with T/R a half-integer, as well as the zero-tail midpoint.
    for n, k in ((8, 2), (10, 2), (14, 2), (20, 2), (22, 2), (30, 4), (34, 4)):
        cov, bridge, cut = thermal(n)
        def mixed_window(a, b, j):
            t = j*k//2
            return np.sum(cut*(bridge(a, t+k)-bridge(a, t))*(bridge(b, t+k)-bridge(b, t)))
        for a in obs:
            for b in obs:
                first = cov(a, b, k)-cov(a, b, 2*k)
                if first < 0:
                    negative += 1
                if n % k == 0:
                    twice = sum(mixed_window(a, b, j) for j in range(1, n//k-2))
                    assert twice == 2*first
                    full += 1
                for p in range(1, (n//k-3)//2+1):
                    windows += 1
                    partial = sum(mixed_window(a, b, j) for j in range(1, p+1))
                    tail = cov(a, b, (p+1)*k)-cov(a, b, (p+2)*k)
                    assert first == partial + tail
                    alpha = Q(p**p, (p+1)**(p+1))
                    budget = alpha**2*cov(a, a, k)*cov(b, b, k)
                    assert 0 <= tail**2 <= budget
                    if budget:
                        maximum = max(maximum, tail**2/budget)
    odd_cuts = 0
    for n, k in ((22, 3), (34, 5), (46, 7)):
        cov, bridge, cut = thermal(n)
        shift = k - 2*(k//2)
        assert shift == 1 and n >= 5*k + 2*shift
        for a in obs:
            projected = bridge(a, k-k//2) - bridge(a, 2*k-k//2)
            value = np.sum(cut*projected**2)
            reflected = cov(a, a, k+shift)-2*cov(a, a, 2*k+shift)+cov(a, a, 3*k+shift)
            assert value == reflected and 0 <= value <= cov(a, a, k)
            for b in obs:
                for p in range(1, (n//k-3)//2+1):
                    tail = cov(a, b, (p+1)*k)-cov(a, b, (p+2)*k)
                    alpha = Q(p**p, (p+1)**(p+1))
                    assert tail**2 <= alpha**2*cov(a, a, k)*cov(b, b, k)
            odd_cuts += 1
    assert windows and full and negative and maximum > 0
    return dict(bounded_windows=windows, signed_full_sums=full, negative_mixed_cases=negative, odd_cut_checks=odd_cuts,
                maximum_squared_fraction_of_ceiling=str(maximum))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps(controls(), indent=2))
