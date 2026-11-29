"""Positive SU(2) class-kernel quadrature on one fundamental Wilson cycle.

The eigenvector is computed with its magnetic weight. Score derivatives hold that
tail fixed. All numerical outputs are diagnostics; the proofs use inequalities.
"""

import argparse
import json
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh


def flux_norm(probability, raw, step):
    root = np.sqrt(probability)
    scale = step / 2 * np.sqrt(raw) / root
    n = len(root)
    cut = int(np.searchsorted(probability.cumsum() - probability / 2, 0.5))

    def prefix(x):
        return np.cumsum(x) - x / 2

    def suffix(x):
        return prefix(x[::-1])[::-1]

    def gram(x):
        v = root * (x - np.dot(root, x) * root)
        transported = scale * np.r_[prefix(v[:cut]), -suffix(v[cut:])]
        dual = scale * transported
        v = root * np.r_[suffix(dual[:cut]), -prefix(dual[cut:])]
        return v - np.dot(root, v) * root

    op = LinearOperator((n, n), matvec=gram, dtype=float)
    return float(
        eigsh(op, k=1, which="LA", v0=np.cos(np.arange(n)), return_eigenvectors=False, tol=1e-11)[0]
    )


class Cycle:
    def __init__(self, n, b):
        self.b = b
        self.step = np.pi / n
        self.theta = (np.arange(n) + 0.5) * self.step
        self.weights = 2 * np.sin(self.theta) ** 2 / n
        self.magnetic = np.exp(b * (np.cos(self.theta) - 1))
        self.base = self.kernel(self.theta, b)
        h = np.ones(n)
        for iteration in range(200):
            y = self.magnetic * h
            for _ in range(4):
                y = self.base @ y
            y /= y.max()
            if np.max(np.abs(np.log(y / h))) < 3e-13:
                break
            h = y
        else:
            raise RuntimeError("Positive Perron iteration did not converge")
        self.h = y
        self.iterations = iteration + 1

    def kernel(self, angles, b):
        # The axes of the endpoint quaternions are uniform on S^2. Their dot
        # is uniform on [-1,1]. Each unnormalized convolution is scaled by e^-b.
        angles = np.arccos(np.clip(np.cos(angles), -1, 1))
        z = 2 * b * np.sin(angles)[:, None] * np.sin(self.theta)
        quotient = np.ones_like(z)
        np.divide(-np.expm1(-z), z, out=quotient, where=z != 0)
        return self.weights * np.exp(b * (np.cos(angles[:, None] - self.theta) - 1)) * quotient

    def log_transfer(self, b, angles):
        tail = self.magnetic * self.h
        k = self.base if b == self.b else self.kernel(self.theta, b)
        for _ in range(3):
            tail = k @ tail
        return np.log(self.kernel(angles, b) @ tail) + 4 * (b - self.b)

    def measure(self):
        b = self.b
        fine = 8 * len(self.theta)
        step = np.pi / fine
        theta = (np.arange(fine) + 0.5) * step
        angles = np.r_[theta, np.pi]
        ref = self.log_transfer(b, angles)
        eps = 0.002 / np.sqrt(1 + b)
        # X_i+eps*v_i has common length sqrt(1+eps²/4), and the
        # product holonomy angle advances by 4 atan(eps/2).
        b2 = b * np.sqrt(1 + eps**2 / 4)
        shift = 4 * np.arctan(eps / 2)
        raw = (
            self.log_transfer(b2, angles + shift) + self.log_transfer(b2, angles - shift) - 2 * ref
        ) / eps**2
        dx = 2 * eps
        curvature = (
            self.log_transfer(b, angles + dx) + self.log_transfer(b, angles - dx) - 2 * ref
        ) / dx**2
        db = b * 1e-5
        alignment = (self.log_transfer(b + db, angles) - self.log_transfer(b - db, angles)) / (
            2 * db
        )
        fisher = 4 * curvature + b * alignment / 4
        assert np.min(raw) > 0
        discrepancy = float(np.max(np.abs(raw - fisher)) / (1 + b * b))
        assert discrepancy < 5e-5
        probability = np.sin(theta) ** 2 * np.exp(
            b * (np.cos(theta) - 1) + 2 * (ref[:-1] - ref[:-1].max())
        )
        probability /= probability.sum()
        # Source coordinates are multiplied by sqrt(p). On centered sources
        # either cumulative half gives the inverse flux; use the smaller tail.
        source_norm = flux_norm(probability, raw[:-1], step)
        fisher_mean = float(np.mean(raw[:-1]) / b)
        assert 0 < fisher_mean < 1 + 1e-6 and source_norm < 71 * b / np.sqrt(max(1, b))
        return dict(
            kernel_points=len(self.theta),
            flux_points=fine,
            iterations=self.iterations,
            b=b,
            raw_antipode_over_b2=float(raw[-1] / b**2),
            unweighted_integral_over_pi_b=fisher_mean,
            source_normalized_top=source_norm,
            fisher_discrepancy=discrepancy,
        )


def run():
    output = []
    for b in (3.493705679, 8, 16, 32, 64, 128):
        rows = [Cycle(n, b).measure() for n in (128, 256)]
        for key, tol in (
            ("raw_antipode_over_b2", 1e-5),
            ("source_normalized_top", 0.006),
            ("unweighted_integral_over_pi_b", 0.06),
        ):
            assert abs(rows[0][key] - rows[1][key]) < tol, (b, key, rows)
        output.extend(rows)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    path = parser.parse_args().output
    data = run()
    print(json.dumps(data, indent=2))
    if path is not None:
        with path.open("x", encoding="utf8", newline="\n") as out:
            out.write(json.dumps(data, indent=2) + "\n")
