# Exact structural controls and reproduction

The saved verifier completed **164 exact predicates, zero unexpected failures, and 11 rejected false variants**. A fresh root execution of the same saved program reproduced every output field except its completion timestamp. This is a same-backend algebraic replay, not an independent implementation, theorem-prover certificate, empirical replication, or Wilson simulation.

## What was checked

All matrices have dimension at most three. The verifier uses SymPy rational arithmetic, symbolic polynomial identities, exact nullspaces and principal minors; it uses no random draws or floating-point tolerance. It verifies the projection and positive-contraction hypotheses before checking a proposed conclusion. Kernel compatibility is checked before evaluating a pseudoinverse quadratic form.

The main noncommuting model is

$$
C=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
D=\frac1{455}\begin{pmatrix}64&86\\86&144\end{pmatrix},
\qquad h=e_1,\quad L=I,\quad v=y=(1,1).
$$

Its inverse is

$$
D^{-1}=\begin{pmatrix}36&-43/2\\-43/2&16\end{pmatrix}.
$$

Here $r=h-y=(0,-1)$, $\rho=0$, $a=3$, $d=4$, while
$\|y+(I-C)r\|_{D,*}=6$. The original constant $a+d=7$ works for every test vector. The combined constant $6$ is optimal and is attained by $w=D^{-1}h$. The false constants $3$ (discarding the fine residual) and $5$ (replacing the norm sum by the square root of the sum of squares) fail on an explicit exact witness.

| False variant | Why it fails |
|---|---|
| Omit the fine residual | $C$ need not contract the inverse-energy norm. |
| Replace $a+d$ by $\sqrt{a^2+d^2}$ | The two inverse-energy vectors can have a positive cross term. |
| Ignore a kernel component in a pseudoinverse | The claimed pairing estimate then omits a nonzero zero-energy direction. |
| Promote one retained source's bound to all sources | A second retained direction can have a much larger inverse cost. |
| Infer positive coercivity at $\rho=1$ | The proved left factor vanishes. |
| Treat a squared coarse residual as its norm | The factor $1-\rho$ is then incorrect. |
| Treat a squared dual norm as its norm | Norm and squared-norm units do not match. |
| Replace fine energy-dual norm by ordinary norm, at two exact parameter values | The ordinary fine norm can be small while its inverse-energy norm is large. |
| Omit the physical-time normalization factor | The inverse norms of $D$ and $D/\tau$ differ by $\tau^{-1/2}$. |
| Promote a retained compression bound to the full energy bound | Fine components can reduce total energy. |

The two parameter values in the fine-norm row account for two false controls, giving eleven in total. The compressed-gap control uses $\varepsilon=1/16$ in INTERFACE.md:
$CDC=17C/32$, while the optimal full constant squared is $17/2$.

A separate nonlinear trial selector is bounded on the entire retained unit circle using a symbolic polynomial bound. Its few displayed rational unit vectors illustrate the selector; the all-source claim there is justified by the uniform polynomial estimate, not by those few evaluations. Two rational clock examples distinguish a closing fine-step deficit from a fixed physical lag.

The predicate plan was written before the bounded execution. This is an internal computation plan for known algebraic claims and counterexamples, not a prospective statistical experiment. The original plan and results are preserved exactly. Private acquisition paths in the plan are descriptive provenance; the verifier does not open them.

## Reproduction

The public inputs are [the verifier](checks/residual-interface-checks.py) and [its predicate plan](checks/residual-interface-predicates.json). The observed runtime used Python 3 and **SymPy 1.14.0**. From the repository root, run the verifier with an unused output path:

    python3 -B yang-mills/joint-refinement/poisson-source-interface/checks/residual-interface-checks.py --out /tmp/a4-interface-checks-new.json

The verifier checks the exact plan hash before computation, refuses to overwrite an existing result, and retains unexpected predicate failures in a nonzero-status result. Its gates use explicit branches rather than Python assertions. An existing-output refusal was separately observed with exit status 2 and an unchanged original result hash.

The [original results](checks/residual-interface-results.json) contain the matrices, test vectors, strict violation margins, valid-trial data, and every predicate. The [replay comparison](checks/replay-comparison.json) records the original and fresh-result hashes and all-field comparison. The original result has SHA-256
**c91265caedbe41a8ce4677fdde0576be68b70434a7000279d93aa8522b62e008**;
the verifier has SHA-256
**df6003547cd3dadaaf492919c2368d163942ebd4c973eccb97749e17281c3076**.

These checks isolate the logical implications of the interface. They do not produce a Wilson trial family, estimate its vacuum distribution, control its fine residual uniformly, establish a continuum limit, or alter the completed Wilson pilot.
