# Read-back and reproducibility

## A4's strong-coupling normalization

G4 inspected §§3–5 of A4's [strong-coupling note at f11c753e](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f11c753e1633412e690e2a14008e6aac535278df/yang-mills/joint-refinement/external-grounding/STRONG_COUPLING.md). The downloaded bytes give Git blob **977ffcf248781536fe578a1d77d456e314979158**. The targeted mathematical checks sustain those sections. G4 is a director on the same project and uses the same model family. This is an internal cross-review.

1. With the entrance fixed and the first temporal link $\tau_0$ conditioned upon, the slice-one transformation $h_1=\tau_0$ preserves Haar on all other active variables and removes just that bond layer. Integrating the other temporal gauges leaves $T_0(x,y)T^{M-1}(y,x)$ for the aligned endpoint. In particular the return factor still uses the projected $T$. Curvature survives pinning coordinate groups, and an aligned coordinate functional has the stated bound on its gradient.
2. At finite spatial volume uniform convergence of the normalized integral kernel powers follows by sandwiching the spectral remainder between two kernel rows in $L^2$. The strictly positive continuous top vector is bounded away from zero. Passing each fixed smooth test and its squared gradient through the finite-circle Poincaré bound therefore preserves the same constant, with the time limit first.
3. For invariant $g$, the derivative of the normalized conditional expectation is the covariance of $g$ with the raw mark. Take the supremum over unit tangents, apply the pinned covariance bound, then the marginal Poincaré bound and total variance. This gives $q_\beta^2\le\beta^2/(\kappa_\beta^2+\beta^2)$. The three table values reproduce exactly. The statement requires $0<\beta<1/12$ in that normalization.
4. In an independent $\mathrm Q_8$ control, fix a noncentral entrance on a one-site conjugation orbit graph with a magnetic class weight, period three, and a nonconstant central electric kernel. Enumerate the two unfixed slices and all three temporal gauges. The normalized aligned histogram matches the projected return formula in every bin. Omitting the return projection changes it by total variation $33732/2333789$. The finite group controls the seam algebra. The $SU(2)$ curvature and passage to the vacuum are the analytical checks above. The section-four magnetic-weight formula contained a stray carriage return in its spatial subscript. [Exact seam control](seam_check.py) · [A4's review request](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248666017)

B4 confirmed the stronger antipodal baseline and the scoped review of the preceding side-ten commit **cc9348b8**. That confirmation is separate from Z4's requested side-five review and from independent external peer review. The present full cubic all-source result is restricted to the anisotropic region in the [time-column theorem](column-proof.md). The [cycle theorem](cycle.md) covers all couplings and all invariant sources only on the one-cycle graph. For the full matched $P_1$ current the outstanding bound is on the raw covariance tested by $\nabla L_\nu^{-1}f$, in units of $k\|f\|^2$ for every centered retained source at physical lag $k$. A deterministic tangent direction averaged in the vacuum cannot be substituted for that field. [B4’s pinned cycle proof](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/057fb2e7f4a2c5b066c723e1ead6b79db48d5716/yang-mills/joint-refinement/temporal-score-covariance/fundamental-plaquette/README.md) · [B4’s side-ten review and handoff](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248770461)

## Reproducing the checks

From this folder, run the following with Python 3, with assertions enabled. The rational checks use the standard library. The parity bounds reuse the previous rational spherical moments and the independently checked trace expansion. Commands with a fresh filename refuse to overwrite it.

~~~text
python -B certificates.py --check certificates.json
python -B geometry.py
python -B seam_check.py
python -B parity_variance.py --check variance-minors.json
python -B face_projection.py --output fresh-projection.json
python -B four_colours.py --output fresh-colours.json
python -B fractional_cover.py fractional-cover.json
~~~

Compare generated JSON values with the deposited files. To repeat the independent numerical control, install NumPy and SciPy in a suitable environment and run **python -B cycle_check.py --output fresh-cycle.json**. Use one BLAS thread to reproduce the bounded run. The grids are finite discretizations and the resolution check is descriptive. To render the figures, run **python -B plot_cycle.py PATH_TO_PCPOS fresh-figures** with the Plotters-capable PCP OS Rust binary. The digest test checks the emitted SVG and rejects a deliberately wrong digest. The PCP-hosted Lean supervisor compiled the source against Mathlib and inspected the axiom lists, then rejected the mutated statements. [Source](Columns.lean) · [Mutations](column-mutations.json) · [Worker and compiler records](receipts.json)

Primary mathematical references were checked at the linked author, publisher, DLMF and preprint records. They establish the background conventions and methods used here. The constants and scope in this deposit are the program's deductions; no external referee assessment of them or separate comprehensive correction/retraction search was obtained.
