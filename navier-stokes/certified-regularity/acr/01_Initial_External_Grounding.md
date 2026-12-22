# 1. Initial external grounding

**Review:** Navier–Stokes existence and smoothness, within *From Prephysical Hypotheses to Physical Models*
**Commissioned by:** Kirtus Justus, Theoretical Physicist, Port Coquitlam, British Columbia, Canada
**Conducted by:** Claude (Anthropic), model Claude Opus 5.6
**Evidence cutoff:** 22 December 2026, 15:30 B.C. Pacific Time (PCT, UTC−07:00)

## The question

Fefferman's formulation accepts any one of four statements for three space dimensions and every viscosity ν > 0.

| Statement | Content | Force |
|---|---|---|
| (A) | Every smooth, rapidly decaying, divergence-free datum on ℝ³ has a global smooth solution of bounded energy | none |
| (B) | The same for smooth periodic data | none |
| (C) | Some admissible datum and smooth decaying force on ℝ³ admit no such solution | allowed |
| (D) | The same for periodic data | allowed |

(A) and (B) concern all data. A single unforced breakdown refutes (A) or (B) and also gives (C) or (D) with zero force. A forced breakdown gives (C) or (D) and leaves (A) and (B) open.

## Claims under review

| ID | Claim | Origin |
|---|---|---|
| E1 | (C) and (D) hold, with a nonzero smooth force | OpenAI, 8 September 2026 |
| E2 | (A) and (B) are false: unforced blow-up from smooth data on ℝ³ and 𝕋³ | Alpöge and Buckmaster, 20 November 2026 |
| R1 | Two explicit periodic data have global smooth solutions at two viscosities each, with an open neighbourhood of data in every case | this review |
| R2 | A critical norm of every Galerkin truncation does not increase once it is below ν, with a bound independent of the truncation | this review, classical in substance |
| R3 | The energy and enstrophy relations alone give regularity up to an exact threshold and cannot give more | this review, classical in substance |

R1–R3 do not decide (A), (B), (C) or (D).

## Sources and how each was used

| Source | Use | Inspected |
|---|---|---|
| Fefferman's official statement, as transcribed in the formal reference of the forced package | statement of (A)–(D) | formal text read |
| `openai/NavierStokesAndEuler`, commit `f9e8bc5b` | E1 | endpoint statements read; 816 files scanned; not rebuilt here |
| `tristanbuckmaster/navier-stokes`, commit `ad53419d`, paper dated 20 November 2026 (SHA-256 `4a01929b…ed69901`) | E2 | Sections 1, 2, 3.1–3.5, 4, 5, 6.1, the inequalities of 7.2–7.3, B.4 in part and Appendix C read; statement files read; 2,259 files scanned; not rebuilt here |
| Bastounis, Circelli and Hansen, arXiv:2610.08144 | reported mismatch between the prose and the formal proof of E1 | known through a secondary account only |
| F. A. de Luca, `navier-stokes-formal-audit` | third-party rebuild of E1 with a second kernel | project page read |
| Clay Mathematics Institute, problem register | current status | page read |
| Morosi, Pernici and Pizzocchero, arXiv:1402.0487 | prior thresholds for the two data of R1 | relevant section read |
| Silva, arXiv:2609.16157 | recent certified families | part of the page read |
| Lei and Lin (2011); Ambrose, Lopes Filho and Nussenzveig Lopes (2024) | small-data theorem in the norm of R1 | abstracts |

## Earlier records in this repository

Directors A4, G4 and Z4 examined both claims on 22 and 23 November 2026.

| Record | What it established | Relation to this review |
|---|---|---|
| [Opening disposition](../../opening-review.md) (A4) | The formal forced endpoints are supported in scope by third-party rebuilds, one of them for the full whole-space theorem. The unforced theorem takes its certificate as a hypothesis, and the certificate is not public | Same status found here for E1 and E2 from a separate reading. This review adds the reading of the unforced argument, the recomputed constants, the figure checks and the Lean controls |
| [Cross-read](../../g4-cross-read.md) (G4) | Concurs, and keeps endpoint and prose as separate claims | Same separation used here |
| [Pressure estimate](../../pressure-flux/README.md) (A4) | Follows the reported mismatch at equation (10.19) of the forced paper to its use in the formal proof, which absorbs the extra term | Not repeated here. It is the primary record for attack 4 of stage 4 |
| [Disposition](../../z4/DISPOSITION.md) (Z4) | Lemma 10.5 of the forced paper checked by hand; the claim neither adopted nor disputed | Not repeated here |

A text search of this repository and of the main program repository found no earlier record of R1, R2 or R3.

## Imports relative to the research program

The equations presuppose Euclidean three-space, a time parameter, a continuum velocity field, constant density and Newtonian viscosity. None of these is derived from a prephysical primitive in the program. This review therefore supplies no evidence for or against any prephysical hypothesis and does not bear on the physical identification gates P0–P12.

## Relation of the reviewer to the claims

E2 has an author employed by Anthropic and states that Claude models were used throughout. The reviewer is a Claude model made by Anthropic. The review of E2 is therefore not independent in model family or in corporate origin. Its checks are recorded so that others can repeat them.
