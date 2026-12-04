# micro_quotes notes (4 December 2026)
Tools: tools/qcheck.py (quote fragments vs jw.txt/assess.txt, normalised), tools/xref.py (part references, hypothesis lists). Run: python3 -I <tool>.
Control: JW [35] Osterwalder-Schrader, Axioms for Euclidean Green's functions, CMP 31 (1973) 83-112 and 42 (1975) 281-305; [36] Osterwalder-Seiler, Gauge theories on the lattice, Ann. Phys. 110 (1978) 440-471 (jw.txt 692-694).
Quotes: all fragments in double quotes attributed to JW or the assessment found verbatim (only case change: "Establish" -> "establish", assess 646). Intro block quote = jw 277-280 with [45, 35] replaced in brackets.
Not checkable: sec-gap.tex:77 quotation attributed to FS82 (not in either source).
Findings:
F1 E2 used in proof of t:rel(v) (sec-construction 109-111) but lists say E1, E4-E8 only and "E2 ... not used in any proof" (sec-givens 200, sec-construction 3, sec-intro 76, sec-gap 127). Patch written.
F2 E6: assess 1339-1342 defines E with a second condition (for all e, a two-point limit of the shifted trace along a chosen subsequence n_k); paper keeps only dim=1; "Borel" is the paper's word. Paper statement is implied, qualification dropped.
F3 E9: Maxwell convergence is for "averaged n-point stress tensor correlations", "dim g independent free Maxwell fields", and "holds for the mixed theory along a particular scaling sequence" (assess 586-594); paper drops averaged, independent, mixed.
F4 E3: Theorem 7.2 is "for ... any selected subsequential infinite-volume limit" and g_W is not proved independent of it (assess 574-577); paper drops this.
F5 Standing: "independent comparison of the public statement": assess 686-690 says the original public Comparator target omitted connections to the lattice construction and the review relies on the assessors' combined target. OS verification is for the centred trace "in the selected component" (assess 822-823, 779); paper omits the phase.
F6 E4: source says "allowed test function" (defined at assess 288 for finite volume) and "probability measure"; paper writes C_c^infty(R^{4k}_ne), Borel, nu-integrable. Not verified equal.
F7 E8: Theta = Theta^* is an inference (source: stress tensor fixed by conjugation, assess 473; subtraction (14)). Glossary assess 1520, 1577 show r^8 log(1/r) (first power) against log^2 in (16)/(17); not examined.
F8 sec-givens.tex:129 "cluster property (E4)" is the Osterwalder-Schrader axiom label and collides with the paper's E4.
F9 E7 omits items 2 (regularity, adjoints) and 6 (faithfulness) of Theorem 6.1; omission only.
Consistent: section attributions (JW 3, 4, 5, 6, footnote 2; assess 6.1, 6.2, 7.1, 7.2, 7.4, 7.5, glossary selected/axioms/fullSupport/characterContinuity/mixture/phaseMeasure); eq (7) constant and lim-sup structure; 2 b_0 = 11C/(24 pi^2); (19); (16) with e_0 and r/2; J isometric into, vacuum to vacuum, not onto; proper orthochronous (assess 1647); all 27 part references resolve to existing parts.
Not checked: paper.txt page-level table numbering, Appendix C beyond tab:checks row, t:crit part letters.
