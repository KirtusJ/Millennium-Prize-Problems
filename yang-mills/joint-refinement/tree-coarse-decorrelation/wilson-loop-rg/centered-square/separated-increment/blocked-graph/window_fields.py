"""Replay the even-mesh Wilson streams for the first two physical bridge windows.

The unconditional lag combinations estimate products of conditional means by reflection.
No independently resampled half-slab or rigorous statistical enclosure is used here.
"""
import argparse
import json
import numpy as np

import matched
from matched import original, ym


def windows(U, side, beta):
    assert side == 2
    thin = matched.lines_of(U, side)
    hit_lines = {i: original.straight(original.mean_link(ym.staple(U, i, range(4)), beta), i, side)
                 for i in (1, 2, 3)}
    flowed = matched.lines_of(ym.flow(U, [side**2/16], 1/32)[2], side)
    results = []
    for plane in matched.PLANES:
        q = matched.square_from_lines(thin, *plane, side)
        f = matched.square_from_lines(flowed, *plane, side)
        hit = matched.conditional_square(thin, hit_lines, *plane, side)
        h = [original.sym_shift(hit, j*side) for j in (1, 2, 3, 4)]
        mix = [float(np.mean((f-1)*(h[i]-h[i+1]))) for i in range(3)]
        first_window = np.mean((f-1)*(h[0]-2*h[1]+h[2]))
        second_window = np.mean((f-1)*(h[1]-2*h[2]+h[3]))
        assert abs(first_window+second_window+mix[2]-mix[0]) < 2e-14
        # Fixed centering constants add a nonnegative square to the population covariance.
        # They were chosen after looking at the original short streams.
        cff = np.mean((f-0.82)*(original.sym_shift(f, side)-0.82))
        cqq = np.mean((q-0.46)*(h[0]-0.46))
        results.append(dict(window_one=first_window, window_two=second_window, tail_mixed=mix[2],
                            single_mixed=mix[0], near_flow_offset=cff, near_thin_offset=cqq))
    return {k: float(np.mean([r[k] for r in results])) for k in results[0]}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("period", type=int, choices=(10, 12))
    parser.add_argument("start", choices=("cold", "hot"))
    args = parser.parse_args()
    print(json.dumps(matched.stream(2, args.period, args.start, measurement=windows), indent=2))
