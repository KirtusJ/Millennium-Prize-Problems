# 3. Strawman

These arguments circulate for or against regularity. They are set aside here so that they carry no weight in the findings.

| Argument | Why it carries no weight |
|---|---|
| "The simulation stays smooth, so the solution is smooth." | A finite resolution cannot exclude a singularity below it. Only the runs with a proved error bound are used, and only for their own datum and viscosity. |
| "The simulation grows quickly, so it blows up." | Growth at fixed resolution is compatible with regularity. No run here is offered as evidence of blow-up. |
| "Lean accepted it, so the problem is solved." | Lean checks the stated theorem. The unforced endpoints have a hypothesis, and the package contains no instance of it. |
| "Lean accepted it, but the prose differs, so the result is wrong." | The mismatch concerns the explanation. The endpoint has to be judged by its own statement and by the kernel. |
| "A force is cheating." | (C) and (D) allow a smooth force explicitly. |
| "The forced result settles the unforced question." | It leaves (A) and (B) untouched. |
| "Every Galerkin truncation is globally regular, so the limit is." | The enstrophy bound for a truncation depends on the truncation. Uniformity is the entire difficulty. |
| "Energy is bounded, so nothing can blow up." | R3 exhibits a scalar pair with bounded energy and unbounded enstrophy that satisfies both standard relations. |
| "Certified cases accumulate towards (B)." | The neighbourhoods have no uniform lower bound, and the cost grows without bound as ν decreases. |
