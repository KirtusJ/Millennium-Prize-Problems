# S16: a criterion from partition functions alone

Programs and outputs for the appendix "A criterion from partition functions alone" of the paper, and for one remark at the end of the appendix on calibrations. Each historical test listed in the table fixes its predicates in its docstring, refuses to overwrite its result file, and was rerun in a fresh directory with a byte-identical result. Failed versions are kept.

The docstrings refer to a working note by section and to its numbering. In the paper: G.1 is the lemma on the contraction of oscillation, G.2 and G.3 its two corollaries, G.5 the proposition on two partition functions, G.6 and G.7 the proposition on a chain with a bounded kernel. For compact U(1) with the Villain action (Proposition F.9 of the paper), the programs refer to section 10 and "Proposition G.12"; in the note these are §11, Lemma G.12 and Proposition G.13.

| File | Content |
|---|---|
| `cutlemma.py`, `cutlemma_result.txt` | maximal correlation against `tanh(Δ/4)` on 30,120 finite instances; control and both predicates met. Command: `python3 cutlemma.py OUT` |
| `zratio.py`, `zratio_result.txt` | first version of the test of the proposition on two partition functions; predicate Z1 FAILED (a formula that loses the digits of a small quantity) |
| `zratio_v2.py`, `zratio_v2_result.txt` | second version; Z1 and the diagnosis predicate FAILED (the diagnosis was incomplete) |
| `zratio_v3.py`, `zratio_v3_result.txt` | third version, conclusion tested in polynomial form; all met. Command: `python3 zratio_v3.py OUT ../S14-nonabelian-toy` |
| `twod.py`, `twod_result.txt` | SU(2) Wilson theory in 1+1 dimensions along a refinement; all met. Command: `python3 twod.py OUT` (needs `mpmath` for a control) |
| `twod_bound.py`, `twod_bound_result.txt` | first version of the check of the bound in 1+1 dimensions; A0 FAILED (a lower bound for Bessel ratios had been recalled as the upper one) |
| `twod_bound_v2.py`, `twod_bound_v2_result.txt` | second version: both bounds for the Bessel ratios, the hand values and the comparison with the exact sums; all met. Command: `python3 twod_bound_v2.py OUT` |
| `freeratio.py`, `freeratio_result.txt` | the free field in 3+1 dimensions: the mode inequality and the bound on the thermal sum on ten lattices; all met. Command: `python3 freeratio.py OUT` |
| `villain3.py`, `villain3_log_crashed.txt` | first version of the test for compact U(1) with the Villain action. V5 and V6 FAILED (tolerances without a basis), and the program stopped on a format error before writing a result file; its printed output is kept |
| `villain3_v2.py`, `villain3_v2_log_crashed.txt` | second version. V0 to V7 met; it stopped on a floating overflow in the table V8 before writing a result file; printed output kept |
| `villain3_v3.py`, `villain3_v3_result.txt` | third version (the table in logarithms; predicates unchanged); all met, V7 held. Command: `python3 villain3_v3.py OUT` (numpy only; about four minutes). Run on Windows, where the program writes CRLF line ends; the deposited outputs are normalised to LF, so compare after removing carriage returns |
| `chainrange.py`, `chainrange_log_crashed.txt` | first version of the test of the proposition on effective interactions of every range (Proposition F.10); every predicate met, then it stopped on a format error before writing a result file; its printed output is kept |
| `chainrange_v2.py`, `chainrange_v2_result.txt` | second version (reporting only; predicates and seed unchanged); all met. Command: `python3 chainrange_v2.py OUT` (numpy and mpmath; under a minute). Outputs normalised to LF |
| `chessbound.py`, `chessbound_result.txt` | first version of the large-field bound for SU(2) in 2+1 dimensions (Proposition F.12); K0-K3 met, but its table and its 3+1 expectation used a wrong chessboard exponent (the plaquette lies in a face shared by two blocks) |
| `chessbound_v2.py`, `chessbound_v2_result.txt` | second version with the correct exponent; K0-K3 unchanged and met, E1 held. Command: `python3 chessbound_v2.py OUT` (numpy only) |
| `chain.py`, `chain_result.txt` | first version of the test of the chain bounds; K1 FAILED (an absolute tolerance without a basis) |
| `chain_v2.py`, `chain_v2_result.txt` | second version; all met. Command: `python3 chain_v2.py OUT` |
| `rotor_slc.py`, `rotor_slc_result.txt` | curvature of the logarithm of the ground state of a compact rotor, computed directly; the expectation formally failed because the ground state underflows at the antipode |
| `rotor_slc_v2.py`, `rotor_slc_v2_result.txt` | the same from the exact Riccati identity; control met. Command: `python3 rotor_slc_v2.py OUT` |

Run `python torus_trace_checks.py` for the revised F.7 and F.8 constants. It checks the raw one-plaquette SU(2) trace against Haar commutator moments through degree 16, distinguishes it from the vacuum-normalized trace at coupling one, and encloses the constants using rational arithmetic.

The Lean file for the algebraic steps is `../S7-lean/PartitionRatio.lean`.

## Outward bounds for the compact Villain example

The revised Proposition F.9 gives a lower bound of $2.236/L$ at $\gamma=2\pi$, $t=2L$ and every $N\ge96$. Run `python villain3_neutral_bounds.py`. The certificate uses charge neutrality and a separate photon bound on the first momentum shell. It reuses the elementary exponential enclosures below. The derivation and multiplicity argument appear in the paper.

At $\gamma=2\pi$, $t=2L$ and $N\ge96$, the earlier square-shell bound gives $Z(t)^2/Z(2t)<21/20$ and a fixed-box gap greater than $1.84/L$. Run `python villain3_bounds.py` from this directory. It uses rational arithmetic, outward Taylor enclosures and the integer-charge tail. The decimal display in the original version 3 remains in its archived output. Its former coarse majorant is approximately 0.11170354, which by itself supports a gap lower bound of 1.44095/L when rounded downward.

The earlier [verification record](villain3_verification.json) includes the scalar compiler checks, their rejected controls and the rational result. [S7 replay](../S7-lean/REPLAY.md) gives a portable Lake project and a shared-cache invocation.
