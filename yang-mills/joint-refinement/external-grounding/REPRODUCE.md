# Evidence and reproduction

This package contains mathematical arguments, a source inventory, review
receipts, and a deterministic numerical audit. It contains no new Wilson
ensemble. The completed pilot stays at [PR41 commit
`f04617f`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/f04617fc041a9cdbccc7a30022acbd7e3ac789d4/yang-mills/joint-refinement/gauge-score-calibration).

## Portable numerical replay

The recorded environment is Python 3.12.14 with mpmath 1.3.0. From this
directory, choose two output paths that do not yet exist and run:

```sh
python checks/replay_sampler_integrals.py \
  --output /tmp/a4-sampler-integrals-fresh.json \
  --receipt /tmp/a4-sampler-integrals-fresh-receipt.json
```

The program reads only its retained JSON reference, evaluates the fixed
one-dimensional integrals, and writes fresh outputs. It refuses to
overwrite an existing output or receipt. It does not read production
arrays, generate random numbers, make network requests, or run a Markov
chain. The reference path can be changed explicitly with `--reference`.

The replay retains the original eight tilts, 80-digit working precision,
and `1e-60` tolerance. It checks Haar/Bessel normalization, first and
second moments, the conditional one-link Ward identity, and the
accepted mass of the Gamma rejection law where the executed sampler
uses that branch. The recorded run passed all 37 predicates and
reproduced every serialized scientific row of the original audit.

This is reproduction with the same formulas and mpmath backend. It is
not independent validation, interval arithmetic, a proof of floating-point
sampler correctness, or evidence of finite-chain stationarity. Changes in
mpmath or numerical integration may alter the smallest serialized errors;
the current program deliberately reports such a difference rather than
silently relaxing its comparison.

## Original audit and source integrity

`checks/sampler_analytic_checks.py` and
`checks/sampler-analytic-checks.json` are byte-for-byte copies of the
first audit's executed program and output. The original program uses
historical private workspace paths and exclusive output creation; it is
retained as provenance, not as the portable entry point.

That original audit also compared nine executed source/configuration
files with their locked archive copies and expected hashes. All nine
matched. The portable replay omits that private-path check and says so
in its receipt. It does not count those nine comparisons as additional
numerical identities.

`file-manifest.json` inventories the public files with byte counts and
SHA-256 hashes. Its own hash is supplied by the Git commit rather than
a recursive self-entry. `verification.json` distinguishes the original
audit, the portable replay, the manuscript reviews, and the unchanged
pilot. The manuscripts' exact hashes and editorial amendments are
recorded in `review.json`.

## Mathematical and source review

Read `STRONG_COUPLING.md` as an ordinary written proof for review. The
37 numerical checks are about the one-link sampler laws; they are not
tests of that transfer bound and do not certify the continuum theory.
The curvature, alignment, time-circle limit, and variance contraction
steps are separately recorded in the same-party review.

`sources.json` gives original URLs, available hashes, reading coverage,
and access limitations. The papers themselves are not republished.
The external Lean submission is pinned, but this session did not build
its full dependency graph. The reviewed public declarations and their
Git blob identities do not replace that missing audit.

The adverse Wilson Ward diagnostic remains exactly the one in PR41.
The one wording correction in `STATISTICS.md` concerns the attribution
of IID selection inflation; it changes no estimator or retained output.
