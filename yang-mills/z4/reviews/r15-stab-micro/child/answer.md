# Answer
- Claim A holds: log((1+E1)^2/(1+E2)) = 2log(1+E1) - log(1+E2); 1+E1 <= e^eps gives the first term <= 2eps, E2>=0 gives log(1+E2)>=0. No upper bound on E2 needed.
- Claim B holds: c*n0 cancels, expression = 2*d1 - d2 <= 2*delta*n0 + 2*delta*n0 = 4*delta*n0; equality at d1=delta*n0, d2=-2*delta*n0.
- Negative E2 breaks A: eps=1, E1=e-1, E2=-0.5 gives 2+ln2 = 2.693147 > 2.
- Tests: see result.txt (200000+ cases each for A and B, 0 violations).
