# Navier–Stokes: adversarial claim review and certified regularity

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada, directs the research and holds responsibility for its claims.
Derivations, programs, Lean proofs and checks: **Claude (Anthropic)**, model Claude Opus 5.6. 22 December 2026.

**The Navier–Stokes problem is not solved here, and none of Clay's statements (A)–(D) is decided.** This folder contains a review of the two 2026 breakdown claims, a proof of global regularity for explicit data at explicit viscosities, and Lean proofs of the estimates behind it. It continues the [opening disposition](../opening-review.md), the [pressure-estimate record](../pressure-flux/README.md) and the [Z4 disposition](../z4/DISPOSITION.md).

| Datum | ν | R = 1/ν | Located earlier threshold |
|---|---|---|---|
| Taylor–Green | 3/32, 5/64 | 10.67, 12.80 | R ≤ 2.8 |
| Kida–Murakami | 1/4, 3/16 | 4.00, 5.33 | R ≤ 0.61 |

The results hold at these single values and in an explicit neighbourhood of each datum. The earlier results hold for every R below the threshold.

| Folder | Content |
|---|---|
| `acr/` | The review in six stages |
| `note/` | Mathematical note with full proofs, PDF and source |
| `lean/` | Lean 4.33.1 project, build log and failing controls |
| `verifier/` | Directed-rounding verifier, tables of accepted runs, failed runs, exact cross-check |
| `simulation/` | Spectral simulation and its output |
| `humboldt/` | Error recursion as a Humboldt program, with inputs and a control |
| `splendida/` | Algebraic steps as Splendida claims, with evidence and false variants |

## Reproduce

Run from this folder.

```sh
# Lean
(cd lean && lake exe cache get && lake build)

# verifier: N  nu-numerator  log2(nu-denominator)  -log2(h)  datum(0 Taylor-Green, 1 Kida-Murakami)  output
gcc -O2 -march=native -fopenmp -frounding-math -fno-fast-math -ffp-contract=off -o cert verifier/cert.c -lm
./cert 20 1 2 5 1 km_1_4.txt
./cert 16 3 5 5 0 tg_3_32.txt
cmp km_1_4.txt verifier/tables/KidaMurakami_1_4.txt

# exact cross-check of one step (rational arithmetic)
python3 verifier/check_exact.py verifier/exact_check_input_N6_step10.txt 6 3 5 5 12 7

# Humboldt and Splendida
humboldt run humboldt/recursion.txt humboldt/TaylorGreen_3_32.in
splendida-order check splendida/young_quartic.spo1 splendida/young_quartic_hand.spe1
```

The verifier needs AVX2 and FMA. It refuses to overwrite an output file. The error column E in `verifier/tables/` starts from distance 0. The recursions in Lean and Humboldt start from the distance δ of each table (2⁻²⁴, 2⁻³¹, 2⁻¹⁴ and 2⁻¹⁷), so their final bounds are larger. `MANIFEST.sha256` lists every file.
