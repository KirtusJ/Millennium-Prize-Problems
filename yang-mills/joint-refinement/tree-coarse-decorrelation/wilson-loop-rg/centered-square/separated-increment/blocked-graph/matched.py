"""Matched finite-torus diagnostic for the flowed-minus-blocked Wilson-loop response."""
from pathlib import Path
import argparse
import json
import os
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import wilson_pilot as original
from wilson_pilot import ym

BURN, SAMPLES, STRIDE = 96, 12, 6
PLANES = ((1, 2), (2, 3), (3, 1))


def square_from_lines(lines, i, j, side):
    x, y = lines[i], lines[j]
    return original.orient(x, ym.sh(y, i, side), y, ym.sh(x, j, side))


def lines_of(U, side):
    return {i: original.straight(U[i], i, side) for i in (1, 2, 3)}


def conditional_square(lines, integrated, i, j, side):
    x, y = lines[i], lines[j]
    xi, yi = integrated[i], integrated[j]
    right, top = ym.sh(y, i, side), ym.sh(x, j, side)
    orient = original.orient
    return (orient(xi, right, y, top) + orient(x, ym.sh(yi, i, side), y, top)
            + orient(x, right, yi, top) + orient(x, right, y, ym.sh(xi, j, side))) / 4


def blocked_flow(U, side, spacing):
    """Block spatial links before spatial flow. Include every base by shifting the graph."""
    if side % spacing or any(n % spacing for n in U.shape[2:5]):
        raise ValueError("The square and each spatial period must be divisible by the block length.")
    coarse_side = side // spacing
    edges = lines_of(U, spacing)
    result = {plane: np.empty(U.shape[1:-1]) for plane in PLANES}
    for offset in np.ndindex(spacing, spacing, spacing):
        selection = (slice(None), *(slice(i, None, spacing) for i in offset))
        # Spatial flow uses directions 1, 2, 3 only.
        coarse = np.empty((4, *edges[1][selection].shape))
        coarse[0] = 0
        coarse[0, ..., 0] = 1
        for i in (1, 2, 3):
            coarse[i] = edges[i][selection]
        flowed = ym.flow(coarse, [coarse_side**2 / 16], 1/32)[2]
        lines = lines_of(flowed, coarse_side)
        for plane in PLANES:
            result[plane][selection] = square_from_lines(lines, *plane, coarse_side)
    return result


def observe(U, side, beta):
    thin = lines_of(U, side)
    averaged = {i: original.straight(original.mean_link(ym.staple(U, i, range(4)), beta), i, side)
                for i in (1, 2, 3)}
    flowed = lines_of(ym.flow(U, [side**2/16], 1/32)[2], side)
    blocked = blocked_flow(U, side, side) if side != 1 else None
    rows = []
    for plane in PLANES:
        q = square_from_lines(thin, *plane, side)
        hit = conditional_square(thin, averaged, *plane, side)
        f = square_from_lines(flowed, *plane, side)
        b = f if blocked is None else blocked[plane]
        assert max(np.max(np.abs(f)),np.max(np.abs(b))) < 1 + 2e-12
        inc = original.sym_shift(q, side) - original.sym_shift(q, 2*side)
        hit_inc = original.sym_shift(hit, side) - original.sym_shift(hit, 2*side)
        odd = (np.roll(hit, -side, 0) - np.roll(hit, side, 0))/2
        assert max(abs(inc.mean()), abs(hit_inc.mean()), abs(odd.mean())) < 2e-14
        fmix = ((f-1)*hit_inc).mean()
        bmix = ((b-1)*hit_inc).mean()
        diffmix = ((f-b)*hit_inc).mean()
        assert abs(fmix-bmix-diffmix) < 2e-14
        rows.append(dict(thin=q.mean(), thin_hit=hit.mean(), flow=f.mean(), blocked=b.mean(),
                         flow_sq=(f*f).mean(), blocked_error_sq=np.mean((f-b)**2),
                         mixed_raw=np.mean((f-1)*inc), mixed_hit=fmix,
                         mixed_blocked_hit=bmix, mixed_difference_hit=diffmix,
                         thin_drop_hit=np.mean((q-1)*hit_inc), reflection_odd=np.mean((f-1)*odd)))
    return {key: float(np.mean([r[key] for r in rows])) for key in rows[0]}


def stream(side, period, start, measurement=observe):
    if side not in (1, 2) or period not in (5*side, 6*side) or start not in ("cold", "hot"):
        raise ValueError("Choose m=1 or 2, spatial period 5m or 6m, and cold or hot.")
    beta = original.COUPLINGS[5*side]
    seed = 520000 + 1000*side + 10*period + (start == "hot")
    rng = np.random.default_rng(seed)
    shape = (2*period, period, period, period)
    if start == "cold":
        U = np.zeros((4, *shape, 4))
        U[..., 0] = 1
    else:
        U = rng.normal(size=(4, *shape, 4))
        U /= np.linalg.norm(U, axis=-1, keepdims=True)
    masks = original.update_masks(shape)
    readings = []
    for step in range(1, BURN + STRIDE*SAMPLES + 1):
        ym.sweep(U, beta, rng, masks, 0)
        if step > BURN and (step-BURN) % STRIDE == 0:
            readings.append(dict(sweep=step, plaquette=float(ym.mean_plaq(U)), **measurement(U, side, beta)))
    return dict(side=side, spatial_period=period, time_period=2*period, beta=beta, start=start,
                seed=seed, burn=BURN, stride=STRIDE, readings=readings)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("side", type=int)
    parser.add_argument("period", type=int)
    parser.add_argument("start", choices=("cold", "hot"))
    args = parser.parse_args()
    print(json.dumps(stream(args.side, args.period, args.start), indent=2))
