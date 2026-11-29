# notes
- control.txt written: 0.272341
- Read STATEMENT.md. Paper derivations by hand: G.14 steps (a)(b)(c), G.15 steps 1-3 all follow on paper; threshold w^2+4w-1<0 <=> w<sqrt5-2 correct.
- Suspect: Cor G.16 needs n=rm even (BZ' only for even n); G.14 hypothesis c-<=k<=c+ vs "positive kernel finite Delta".
- Delegated A1/A2 counterexample search to child/.
- p1_matrix.py v1: FAILED predicate P3/inf: my own implementation error (no absolute tolerance 1e-12 though docstring said so; tau^(m-2)~1e-46 below double roundoff; and D=0 gives 0/0). Not a defect of target. result_p1.txt kept. r1 best 1.000000000000 (equality, mp 0.99999999999999909 <1), sumratio best 0.067.
- report.md written
