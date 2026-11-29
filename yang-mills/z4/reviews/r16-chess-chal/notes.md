# notes (challenger)
- control.txt = 0.272341
- Read STATEMENT. Paper-checks so far (by hand): c=3/16 minimises 24c-4.5ln c OK; C constant algebra OK; 15/4 threshold OK; 3+1 beta coefficient 11/(3pi^2) OK (beta0=11/(24pi^2) for SU(2), d(g^-2)/dlnmu=11/(12pi^2), times 4).
- SUSPECT: identity 1+R=(1+R^sm)(1-p_2n)/(1-p_n)^2. With 1+R=Z(2n)/Z(n)^2 and Z^sm=Z(1-p) one gets 1+R^sm=(1+R)(1-p_2n)/(1-p_n)^2, i.e. the factor is INVERTED in the statement (R not defined in the section).
- SUSPECT: torus needs TWO planes (a, a+N/2) for the half-space split; statement says "a lattice plane".
- delegated sub-agent: independent b-table recompute (child/).
- p1 done: r1_reflection.txt: correct theta (inversion of normal links) PSD, wrong theta (no inversion) NOT PSD (min eig/max -0.35). Child (b table) agrees N=170, odd minima exist (369,61) so even-N minima 370,62.
- p3 done (r3_bounds.txt): table N=170 reproduced; C ok (ratio=1 at beta=1); K>15/4 ok; identity inverted under 1+R=Z(2n)/Z(n)^2 (0/1000 stated holds); 3+1 bound min log B4 >=30 for all b0 tested -> claim holds (strongly). p2 running (chessboard).
- p2: 2D cases (2x2 Z4, 4x2 Z3) 0 violations at 3 betas; control (V/2 cubes) violates 40/41 -> test is sensitive. 3D 2x2x2 Z2 pending.
