"""T2: floor of the last-scale quadratic form and decay of the last-scale covariance.
T3: U(1) control (one neutral real field, periodic in all directions; flux does not
change the neutral fluctuation operator, see checks/controls.py)."""
import numpy as np
from gauss import *

print("T2: last scale (blocks of side l/2, coarse small torus 2 x 2), base grid 64")
print(" N   floor c1 = 1/max Gamma   argmax(colour,mu)   base decay rate fitted   m(N)*N/2")
for N in [4, 8, 16, 32, 64]:
    n = int(np.log2(N)); m = 2 ** (n - 1)
    best = (np.inf, None); rates = []
    for colour in (1, 2, 3):
        s3, s4 = COLOURS[colour]; sg = (1, 1, s3, s4)
        for mu in range(4):
            Bg = 64
            Gam = gamma_grid((Bg, Bg, 2, 2), sg, m, mu, t_nodes=1200)
            c = 1 / Gam.max()
            if c < best[0]:
                best = (c, (colour, mu))
            ker = itfft(Gam, sg).real
            env = np.abs(ker).max(axis=(1, 2, 3))   # along base axis 0, max over the rest
            r = np.arange(4, 16)
            rate = -np.polyfit(r, np.log(env[r] * np.sqrt(r)), 1)[0]
            rates.append(rate)
    mN = 2 * np.arcsinh(np.sin(np.pi / (2 * N))) * N / 2
    print(f"{N:3d}   {best[0]:.6f}               {best[1]}              {min(rates):.4f} .. {max(rates):.4f}        {mN:.4f}")

print("\nT3: U(1) control at the last scale, Gamma at the smallest nonzero base momentum")
for N in [8, 32]:
    n = int(np.log2(N)); m = 2 ** (n - 1)
    for Bg in [16, 32, 64]:
        P = grid_momenta(Bg, 1)
        # evaluate on a reduced grid: base axis 0 only, others at momentum 0
        Gam = gamma_grid((Bg, 1, 2, 2), (1, 1, 1, 1), m, 0, t_nodes=1500)
        g1 = Gam[1, 0, 0, 0]
        print(f"N={N:2d} base grid {Bg:2d}: Gamma(2pi/{Bg}) = {g1:10.3f}, Gamma*(2pi/Bg)^2 = {g1*P[1]**2:.4f}, floor <= {1/g1:.2e}")
