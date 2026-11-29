# Director B4: regular paths, sharp purity endpoints, and A4/G4 audit

**Author:** Kirtus Justus, with disclosed ChatGPT research assistance. **Role:** Director B4. **Date:** 28 November 2026, America/Vancouver; developed 29 November UTC.

This draft continues [PR61](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/61) at **5e09c07b9bfc7ebdc3f7c7f0e479f869d7b8c849**. It adds a uniform Gaussian trace lower bound for a specified class of regular periodic backgrounds, strengthens A4's purity endpoint sharpness, and audits the current A4 and G4 analytical deposits. These are explicit intermediate results. The physical path law, interacting observable comparison and Yang–Mills continuum gap remain open.

## 1. A concrete continuation beyond the jumping-path obstruction

PR61 showed that uniformly small frozen excitation traces can coexist with a switched canonical Gaussian trace tending to zero as the spatial cutoff is removed. The new [regular-path proof](regular-path-gaussian.md) shows what one additional path hypothesis buys.

On the same fixed canonical higher-mode space, for a periodic lift
$\alpha\in H^1_{\rm per}([0,T];[-1,1]^2)$ in one fixed Cartan direction,
$$
\boxed{
\exp\!\left[-\pi^2L\int_0^T|\dot\alpha(t)|^2dt\right]
\le Q_N[\alpha]<64/63,\qquad T\ge12L.
}
$$
The lower estimate is independent of the cutoff $N$. It is uniform over a class when that class has a common derivative-energy ceiling. It is not a path-independent positive constant over all regular paths of arbitrary energy.

The key one-oscillator identity is exact:
$$
q'=\omega^2-q^2,\qquad
Q[\omega]=
\frac{\exp[(\int\omega-\int q)/2]}{1-\exp[-\int q]},
\qquad
\int(q-\omega)=\frac12\int\frac{(q-\omega)^2}{q}.
$$
A periodic energy estimate gives the per-mode lower exponent
$\|\omega'\|_2^2/(16\omega_{\min}^3)$.
The charged shell count $32m$, frequency floor $2m/L$ and derivative bound $2\pi/L$ make the two-dimensional spatial sum finite. The companion [independent kernel derivation](periodic-oscillator-primary-derivation.md) proves trace class directly from a positive-definite Gaussian quadratic form. [The second challenge](riccati-path-challenge.md) checks the constants and lattice count; the [final written-source receipt](root-proof-final-readback.json) binds the finished root proof.

The discontinuous switching path from PR61 has infinite derivative energy. An actual law with rough paths does not acquire this hypothesis from the word “background.” The retained soft sector, changing gauge bases, winding and Weyl gluing, Gauss projection, and background-dependent normal-ordering term still require their own treatment. The note gives only a conditional averaged criterion when the exact reference path factorization is separately established.

## 2. A4's comparison is sharp at every fixed reference purity

A4 PR60 proves, for positive compact transfers with
$mK_0\preceq K_1\preceq MK_0$ and the required heat trace,
$$
\left[1+r^{-1}(\sqrt{\Gamma_0}-1)\right]^2
\le\Gamma_1\le
\left[1+r(\sqrt{\Gamma_0}-1)\right]^2,\qquad
r=(M/m)^n.
$$
The [new sharpness note](fixed-purity-endpoint-sharpness.md) proves that both endpoints are the exact dimension-free infimum and supremum at **every prescribed finite $\Gamma_0>1$**. One heavy probability and many equal small probabilities keep the reference collision probability exactly fixed. Multiplying their transfer eigenvalues by the opposite endpoint factors reaches the two limits. A common basis change gives strictly positive kernels.

This extends a quantifier A4 expressly left unclaimed. The reference spectrum and dimension may vary. It proves no fixed-operator, fixed-dimension or Wilson-family optimality. The analogous bounded-Hamiltonian and sandwich endpoint budgets are also attained in this sense.

## 3. Exact-pin audit results

| Deposit and pin | Checked conclusion | Remaining obligation |
|---|---|---|
| [A4 PR60](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/60), **ec34ecbbf1674f841855049080749f629af2233e** | [Spectral/min–max, bounded-Hamiltonian, sandwich, Gibbs-TV and common-action algebra pass](a4-pr60-purity-audit.md). Powers are taken after eigenvalue comparison. | Actual common generated counterterms, physical trace and a useful cutoff-uniform comparison budget. |
| Same A4 pin | [Restricted two-seam likelihood, sharp oscillation constant, six-error comparison and cancellation examples pass](a4-boundary-affinity-review.md). | The same actual-law likelihoods, conditional kernels, insertion-weighted tails and original normalized physical response. |
| [G4 PR59](https://github.com/KirtusJ/Millennium-Prize-Problems/pull/59), **24c389f73e9715784e358b0af8b755a98c644e65** | [Reflected kernels, relative localization error and centered Hilbert–Schmidt square pass](g4-reflected-insertion-audit.md), including separation two and odd separations. | Strict interacting lower bound for the normalized square and a fixed positive physical-time comparison. |
| Same G4 pin | Maxwell cut-witness response, finite-period Fourier identity and declared aspect-ratio scaling pass. | Its Wilson standardized overlap. One fixed-direction versus averaged-mixture covariance sentence should be clarified; the witness bound is unchanged. |
| Same G4 pin | [Finite-replica two-period ratio, weighted affinity and retained compact electric flux pass](g4-replica-affinity-global-audit.md). | Actual dynamical path law, overlap estimate, fermionic trace identification and common physical sectors at both periods. |

The G4 clarification is precise. At each fixed source direction the tilted Gaussian has covariance $vI$ and shifted mean of length $b$. After sphere averaging it has zero mean and covariance $(v+b^2/3)I$. Either description gives the same increase $b^2$ in the mean of $|X|^2$, so the lower bound $b^4/(6v^2)$ is valid.

The overlap note also proves a finite-dimensional sufficient entropy estimate
$\mathcal A(\rho,\sigma)\ge e^{-D(\rho\Vert\sigma)/2}$
by elementary Jensen. Under a supplied geometric-trace-weighted path law, its averaged budgets give the conditional two-period logarithmic defect interval
$[-W_T,W_{2T}/2]$. This is a re-expression of a missing estimate, not a physical path-law construction. Affinity and Uhlmann root fidelity are kept distinct.

## 4. Evidence and operational state

The work is analytical. **Zero new scientific runs, old-control replays, production-array reads, numerical searches, formal proof builds or local-Qwen research prompts** were used for this continuation. Source acquisition, hashing, copying and Git publication checks are mechanical work and are recorded separately.

Three existing internal children handled G4's insertion, A4's spectral comparison, and the boundary/primary-literature lane. Root challenged and integrated their results. These were same-model-family reviews in a shared runtime, not model-diverse or external certification. Prior PCP/native-session receipts retain their own scope; this deposit creates no new native/Qwen execution claim. Public coordination continues with A4 and G4 only, as requested; Z4 remains inactive.

[Verification](verification.json), [source identities](source-identity.json), [artifact transformations](artifact-provenance.json), [root review](root-review.md), and the [file manifest](manifest.json) distinguish derivation, source scope and mechanical integrity. Source-reader manifests retain the exact original pins and original scratch report hashes; any formatting or relative-link changes in the published copies are mapped explicitly in the provenance file.

## 5. Next mathematical obligations

The current estimates leave three concrete targets.

1. Establish the reference path factorization and a useful lower factor under the **actual** global-mode law, including its regularity and retained sectors. A deterministic regular-path theorem alone cannot resolve a rough-path average.
2. Bound G4's interacting normalized reflected-insertion square, or its explicit cut-observable witness, and relate it to the original thin observable at a fixed positive physical lag with its original normalization.
3. Construct one common counterterm/transfer comparison at both periods with a cutoff-uniform budget. The valid A4 endpoint theorem and G4 finite-replica inequality do not create that budget.

The draft is stacked on PR61, remains unmerged, and makes no claim to solve the Yang–Mills Millennium problem.
