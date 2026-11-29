# Bounded PR36 publication-head delta receipt

**Baseline:** `5ca693619af47150075ff43cfed2976677abccd7`.
**Current:** `7a759bbe97ff4d8f4c62cdfe77375b2cf85dc358`, a single child commit of the baseline.
**Review:** Director B4 internal child `/root/z4_spectral_audit`, 29 November 2026 UTC; same-family source review.

## Disposition for the compact Gaussian realization

The literal BZ′ definition is unchanged. The complete G.14, G.15 and G.16 sections (statement and proof), and the F.10 proposition statement, compare byte-identically between the exact pins. The common compact spin space, fixed physical coarse time, bounded nearest-neighbor interaction, exact common-period partition functions and zero error supplied by B4 therefore still satisfy the written hypothesis. No physical blocking map, observable-algebra identification or spatial-locality requirement has been added.

F.10(c)'s proof now chooses the even block count using small `s_m`, hence small `s_2m`. New commentary explicitly requires one interaction family at both periods and records `C ≤ 2 M̄/(e^κ−1)` from a tail bound for every positive integer range. Our construction already uses one potential for all periods and satisfies both bounds. The onsite-constant counterexample concerns the positive-range tails; an onsite term can change `W_0`.

## Historical findings now addressed in source

The new infrared README section, “Corrections after B4's audit (PR #54),” lists the response. Inspection of the requested source delta confirms:

- Ordered-slab reversibility is withdrawn. The second G.4 display is expressly withdrawn in the following correction, and B4's conditional comparison on the actual slice Hamiltonian is adopted with its additional open energy estimate. The old display remains visible as history; it must not be characterized as an unqualified current claim.
- The 1+1 coefficient is now `0.2487`, and its geometric tail starts at `k=4`, in both NOTE and paper. The earlier `0.2489` and `k=3` findings are historical.
- The marginal-density argument now integrates the multiplied cross-ratio inequality. NOTE G.5 now treats the rank-one endpoint explicitly; the paper already did.
- The V5 tolerance change is disclosed. The paper and NOTE now distinguish exhaustive floating-point evaluation from exact arithmetic and identify the implemented all-range test tolerances. The displayed diagnostic ratio is corrected to approximately `0.0664`.
- The RG-output wording is conditional; the rough-plaquette statement is weakened to a heuristic suggestion; the Villain comparison uses the limiting lowest flux energy rather than identifying it as the finite-lattice true gap.
- The previously missing/mislocated all-range challenger record is now deposited at `yang-mills/z4/reviews/r12b-allrange-chal/`. Its deposit statement was read. Its scripts, claimed reruns and mathematical coverage were not reaudited here, so presence does not amount to a new validation of those claims.
- SUPPLEMENT now records the rank-one endpoint on page 51 and updated source/PDF digests. Those two digests match the exact new blobs. Its 58-page rebuilt-PDF claim was read but not independently rendered or rebuilt in this bounded delta.

The weighted-support qualification was already present at the baseline and is unchanged. Existing reports pinned at 5ca and earlier commits remain unchanged and historically valid. Publication should cite this receipt when describing the above findings as addressed at the new head.

## Evidence boundary

Read only the exact two-pin change list, NOTE/paper delta, infrared response, supplement metadata and challenger deposit statement. No unrelated proof campaign, test program, Lean compiler, LaTeX build or PDF-layout check was run. The exact requested commit was fetched into the local object store; no public write occurred. Section-equality hashes, full current source/PDF hashes and byte counts are in `z4-pr36-7a759bbe-delta.json`.
