"""Read all four complete runs; print one binary lag estimate per start."""
from pathlib import Path
import json
import numpy as np


def binary_stat(counts):
    p = counts[1].sum()/counts.sum()
    return p, 1-counts[0, 1]/(counts.sum()*p*(1-p))


def main():
    base = Path(__file__).resolve().parent
    for n in (5, 10):
        for start in ("cold", "hot"):
            rows = [json.loads(line) for line in (base/f"pilot-{n}-{start}.jsonl").read_text().splitlines()]
            assert [row["batch"] for row in rows] == list(range(8))
            assert all(row["n"] == n and row["start"] == start and row["k"] == row["r"] == n//5
                       for row in rows)
            counts = np.array([row["counts"] for row in rows])
            assert np.all(counts.sum(axis=(1, 2)) == 8*n)
            assert np.all(counts[:, 0, 1] == counts[:, 1, 0])
            p, corr = binary_stat(counts.sum(axis=0))
            first = binary_stat(counts[:4].sum(axis=0))[1]
            last = binary_stat(counts[4:].sum(axis=0))[1]
            plaq = np.mean([row["plaq"] for row in rows])
            print(f"{n:2} {start:4} {plaq:.5f} {p:.4f} {corr:+.4f} {first:+.4f} {last:+.4f}")


if __name__ == "__main__":
    main()
