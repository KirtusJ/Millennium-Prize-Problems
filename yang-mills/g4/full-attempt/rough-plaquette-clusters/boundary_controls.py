"""Both temporal faces, nonparallel colours and orientation integration on one open Wilson block."""
from math import acosh, exp, pi, sin, sinh, sqrt
from collections import Counter
import json
import numpy as np
from gaussian_controls import Cube, weights


def profile(cube, tau, sigma):
    ell = cube.side
    m = cube.lengths[0]
    lam = 8*sin(pi/(2*ell))**2
    alpha = acosh(1+lam/2)
    coefficient = ell*sinh(alpha)/sinh(m*alpha)
    field = np.zeros((len(cube.edges), 3))
    # beta=1 in the profile. Restoring beta scales the entire classical field by 1/sqrt(beta).
    scale = 2/ell
    for k, (x, direction) in enumerate(cube.edges):
        if direction == 1:
            t = x[0]
            vector = (sinh((m-t)*alpha)*tau + sinh(t*alpha)*sigma)/sinh(m*alpha)
            field[k] = scale*vector*sin(pi*x[2]/ell)*sin(pi*x[3]/ell)
    return field, coefficient


def geometry(cube):
    tau = np.array([1., .31, -.2])
    sigma = np.array([-.77, .43, .28])
    zero = np.zeros(3)
    energies = []
    max_gradient = 0.
    for s, r in ((tau, sigma), (tau, zero), (zero, sigma), (zero, zero)):
        field, coefficient = profile(cube, s, r)
        assert np.max(np.abs(field[cube.forest])) < 1e-15
        curls = cube.curl(field)
        max_gradient = max(max_gradient, float(np.max(np.abs(cube.D.T @ curls))))
        energies.append(.5*np.sum(curls**2))
    observed = energies[1]+energies[2]-energies[0]-energies[3]
    assert abs(observed-coefficient*(tau@sigma)) < 4e-14 and max_gradient < 2e-14
    return dict(ell=cube.side, time_length=cube.lengths[0], k=coefficient, cross_term=float(observed),
                max_free_gradient=max_gradient)


def seam_count(ell, slabs):
    block = Cube(ell)
    whole = Cube(ell, slabs*ell)
    mult = Counter()
    for j in range(slabs):
        for x, i, k in block.faces:
            mult[((x[0]+j*ell, *x[1:]), i, k)] += 1
    seam_times = set(range(ell, slabs*ell, ell))
    count = 0
    for x, i, k in whole.faces:
        duplicate = x[0] in seam_times and 0 not in (i, k)
        assert mult[x,i,k] == 1 + int(duplicate)
        count += int(duplicate)
    assert len(mult) == len(whole.faces)
    return dict(ell=ell, slabs=slabs, distinct_faces=len(whole.faces), duplicated_spatial_faces=count)


def integrate_shared_face():
    cube = Cube(2, 4)
    # Use the relative forest of the entire rectangle once. Every unfixed tangential
    # link on the middle slice is a variable in the final Gaussian integration.
    mid = [i for i,e in enumerate(cube.free) if cube.edges[e][0][0] == 2 and cube.edges[e][1] != 0]
    bulk = [i for i in range(len(cube.free)) if i not in mid]
    indices = np.array(bulk + mid)
    D = cube.D[:, indices]
    seam = np.array([x[0] == 2 and 0 not in (i,j) for x,i,j in cube.faces])
    first = np.array([x[0] < 2 or s for (x,_,_), s in zip(cube.faces, seam)])
    second = np.array([x[0] >= 2 for x,_,_ in cube.faces])
    H = D[first].T@D[first] + D[second].T@D[second] - D[seam].T@D[seam]
    assert np.array_equal(H, D.T@D)
    b = len(bulk)
    A, B, C = H[:b,:b], H[:b,b:], H[b:,b:]
    S = C - B.T@np.linalg.solve(A, B)
    logdet = np.linalg.slogdet
    deterr = abs(logdet(H)[1] - logdet(A)[1] - logdet(S)[1])
    assert deterr < 2e-13 and np.min(np.linalg.eigvalsh(S)) > 0 and mid
    def via_seam(s, r):
        field, k = profile(cube, s, r)
        boundary = field.copy()
        boundary[cube.free] = 0.
        c = cube.curl(boundary)
        g = D[first].T@c[first] + D[second].T@c[second] - D[seam].T@c[seam]
        assert np.allclose(g, D.T@c)
        gb, gs = g[:b], g[b:]
        shift = np.linalg.solve(A, gb)
        gs = gs-B.T@shift
        energy = .5*(np.sum(c*c)-np.sum(gb*shift)-np.sum(gs*np.linalg.solve(S, gs)))
        assert abs(energy - .5*np.sum(cube.curl(field)**2)) < 2e-14
        return energy
    axis, zero = np.array([1.,0.,0.]), np.zeros(3)
    response = via_seam(axis,zero)+via_seam(zero,axis)-via_seam(axis,axis)-via_seam(zero,zero)
    _, k = profile(cube, axis, axis)
    assert abs(response-k) < 2e-14
    return dict(free_seam_links=len(mid), one_colour_bulk_dimension=b,
                mixed_log_ratio=float(response), determinant_identity_error=float(deterr))


def quadrature():
    cube = Cube(2)
    count = 512
    seed = 187519
    rng = np.random.default_rng(seed)
    q = len(cube.free)
    noise = rng.normal(size=(q, count*3))
    normals = np.linalg.solve(cube.cholesky.T, noise).reshape((q, count, 3)).transpose(1, 0, 2)
    axis = np.array([0., 0., 1.])
    zero = np.zeros(3)
    points, weights_legendre = np.polynomial.legendre.leggauss(8)
    _, k = profile(cube, axis, axis)
    model_avg = float(np.sum(.5*weights_legendre*np.exp(k*points)))
    assert abs(model_avg-sinh(k)/k) < 2e-15
    rows = []
    for beta in (32, 128, 512):
        def ratio_to_maxwell(s, r):
            field, _ = profile(cube, s, r)
            return float(np.mean(weights(cube, normals, beta, field/sqrt(beta))))
        empty = ratio_to_maxwell(zero, zero)
        bottom = ratio_to_maxwell(axis, zero)
        # Every single top partition is identical after constant gauge rotation.
        top = ratio_to_maxwell(zero, axis)
        def mixed(z):
            vector = np.array([sqrt(max(0., 1-z*z)), 0., z])
            return exp(k*z)*ratio_to_maxwell(axis, vector)*empty/(bottom*top)
        avg = sum(.5*w*mixed(z) for z,w in zip(points, weights_legendre))
        rows.append(dict(beta=beta, aligned=mixed(1.), perpendicular=mixed(0.),
                         anti_aligned=mixed(-1.), orientation_average=float(avg)))
    limit = sqrt(2)*pi/sinh(sqrt(2)*pi)
    return dict(ell=2, shape="sin(pi x2/ell) sin(pi x3/ell)", samples=count, seed=seed,
                polar_nodes=8, orientation_average_gaussian=model_avg, gaussian_aligned=exp(k),
                growing_block_limit_k=limit, growing_block_orientation_excess=sinh(limit)/limit-1,
                readings=rows)


if __name__ == "__main__":
    boxes = [(2, 2), (3, 3), (4, 4), (2, 4), (2, 6), (3, 6)]
    print(json.dumps(dict(geometry=[geometry(Cube(n, t)) for n,t in boxes],
                          seams=[seam_count(2, j) for j in (2, 3)],
                          integrated_face=integrate_shared_face(), pilot=quadrature()), indent=2))
