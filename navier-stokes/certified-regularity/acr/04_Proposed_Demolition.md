# 4. Proposed demolition

Each attack states what would break the claim, the test that was made and the outcome.

## Attacks on E1 (breakdown with force)

| # | Attack | Test | Outcome |
|---|---|---|---|
| 1 | The endpoint hides a hypothesis or an unproved step | Endpoint statements read; 816 files (429,279 lines) scanned with comments removed for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern` and kernel bypasses | none found |
| 2 | The solution class is so strict that non-existence is cheap | Compared with Fefferman's text: closed half-line smoothness, equation for t ≥ 0, bounded energy, periodic pressure per the erratum | no such defect found |
| 3 | Only the authors have built it | Public third-party reports of full builds and of acceptance by a second kernel, here and in the [opening disposition](../../opening-review.md) | attack fails on reported evidence; not repeated here |
| 4 | The prose and the formal proof differ | Reported by arXiv:2610.08144; followed through the source in the [pressure-estimate record](../../pressure-flux/README.md) | stands against the prose; it does not reach the endpoint |

## Attacks on E2 (breakdown without force)

| # | Attack | Test | Outcome |
|---|---|---|---|
| 5 | The Lean package proves blow-up outright | All public endpoints read | **refuted reading**: every endpoint carries a hypothesis (a profile, a certificate or a cell-system condition). The package states that it contains no data |
| 6 | The hypothesis is satisfied | Search of the repository at the current public commit | **open**: the certificate and the interval computation are not public. The published hash fixes the file but cannot be evaluated |
| 7 | The package was verified as published | Its README | **open**: a patch of 20 November was applied and the patched package was not rebuilt when published |
| 8 | Profile ⇒ blow-up has a gap | Sections 2, 4 and 5 read in full; recursion (4.14), bound (4.15), projection formula, contraction constants and cutoff estimate recomputed | no gap found in these parts |
| 9 | Certificate ⇒ profile has a gap | Section 7 read in full; (7.27) rederived from (7.55) and (7.59); self-map property of the fixed-point set rechecked | no gap found in this part |
| 10 | The stated constants are inconsistent | Recomputed from (7.15), (7.21), (7.25), (7.27), (B.22) with w\* = 39/50: c₀ ≥ 81.6498, c₂ ≥ 129.099, c_L ≥ 98.316, M < 0.016942, ε < 0.0074815 | agree with the printed bounds |
| 11 | The profile violates Leray's lower bound | Proposition on scalar rates: ‖∇W‖₂ ≥ 3.81 for ν = 1; the paper reports order 10⁴ | survives; the test is weak |
| 12 | The published figures contradict one another | Peak vorticity from the two level fractions: 50/0.30 and 85/0.51 both give 167. This needs \|∇W\| ≥ 118, which the plotted envelope permits only for \|y\| ≲ 48; the vortices in Figure 3 sit at radius about 47 | consistent within reading accuracy; the test is weak |
| 13 | The formal definitions make breakdown trivial | Lean controls on the verbatim definitions: a nonzero periodic datum has a global solution for every ν | attack fails |
| 14 | The torus statement overlooks pressures that are not periodic | Lean control: the zero datum has the solutions u = t c for every constant vector c in this class, so uniqueness fails there. The package treats such pressures explicitly | attack fails; the difficulty is real and is addressed |

A quantitative consequence of attack 10: a valid certificate must have a residual of L² norm below 4.5 × 10⁻⁴ over one period, for a field whose gradient has norm of order 10⁴.

## Attacks on R1 (certified regularity)

| # | Attack | Test | Outcome |
|---|---|---|---|
| 15 | The residual bound is wrong | One step recomputed in rational arithmetic by separate code | bound 5.42281856766079e-6, exact 5.42281856761707e-6 |
| 16 | The growth rate is underestimated | λ evaluated with 60 digits | bound 2.96338, value 2.96001 |
| 17 | The verifier accepts a wrong trajectory | One Taylor coefficient changed by a factor 1 + 10⁻³ | detected; bound 5.43522e-6, exact 5.43301e-6 |
| 18 | The verifier accepts everything | Runs with too few modes | three runs failed their own criterion and are kept |
| 19 | The equations are coded wrongly | Independent simulation with another formulation and integrator | six digits agree for both data |
| 20 | The first version was unsound | Self-review before the production runs | **succeeded**: components on coordinate planes were not forced to vanish, and one rounding term was missing at the end of a step. Both were corrected before any result was recorded |
| 21 | The error recursion is misevaluated | Lean kernel, a Humboldt program and 40-digit arithmetic | agree; a control with one residual multiplied by 5000 is rejected |
| 22 | The result is not new | Literature search | the method is known (Chernyshenko, Constantin, Robinson and Titi; Morosi and Pizzocchero). The located thresholds for these two data are lower. The search does not prove priority |
| 23 | The comparison with earlier thresholds is unfair | Prior results cover all R below a threshold; the present ones cover isolated values of R | **stands**; the statements are worded accordingly |

## Attacks on R2 and R3

| # | Attack | Test | Outcome |
|---|---|---|---|
| 24 | R2 yields global regularity for all data | The hypothesis is smallness of the critical norm | **stands**: R2 is a small-data result |
| 25 | R3 is a statement about the equations | The extremal pair is scalar | **stands**: no flow is constructed. R3 limits a class of arguments |
| 26 | The algebraic steps rely on one proof assistant | Five steps submitted to Splendida, with false variants | four proved by its search, one by a supplied certificate; false variants refuted by explicit points |
