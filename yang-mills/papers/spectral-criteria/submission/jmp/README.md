# Journal of Mathematical Physics submission package

**Final editorial revision, pending the author’s submission declarations.** The article, cover letter and supplementary PDF identify Kirtus Justus as an independent researcher in Port Coquitlam, British Columbia, Canada. The correspondence address is [kirtusjustus@gmail.com](mailto:kirtusjustus@gmail.com). This edition derives from the [29 November manuscript at `477e02d9`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/477e02d97aaadb9a205952c48172173787eb2f30/yang-mills/papers/spectral-criteria).

| File | Use |
|---|---|
| [Manuscript PDF](manuscript.pdf) | Primary article PDF. Add the author’s conflict-of-interest statement to §10 before submission. |
| [Cover letter](cover-letter.pdf) · [editable text](cover-letter.txt) | One-page letter for the editors. The text can also be pasted into the submission form. |
| [SI.pdf](SI.pdf) · [editable source](SI.tex) | Separate supplementary PDF for initial submission. It links the reviewable programs, data, proofs and checks at the same revision cited in the manuscript. |
| [Manuscript LaTeX](manuscript-source.zip) · [changes from the preprint](manuscript.patch) | The ZIP contains the complete editable journal manuscript. The patch shows exactly how its `main.tex` differs from the 29 November reading copy. |
| [Figure and table descriptions](alt-text.txt) | AIP requests this separate text file at revision. It covers the three figures and ten tables, using the journal copy’s numbering. |

## At submission

- **Conflict of interest.** AIP requires a manuscript statement for every article. Kirtus Justus has supplied his independent status and correspondence details. A conflict-of-interest declaration has yet to be supplied. Insert the author’s own statement in §10 before uploading. [AIP author instructions](https://pubs.aip.org/pages/author-instructions/)
- **Funding and support.** Include any applicable grant, financial support or in-kind support in the manuscript acknowledgments and portal. Funding status has not been attested.
- **Authorship and exclusivity.** The author makes the final attestations on the accuracy of his contributions, approval of the version being sent, and exclusive consideration by JMP. The letter identifies the [25 November Zenodo preprint](https://doi.org/10.5281/zenodo.24520818). The portal name fields are **Kirtus** (given) and **Justus** (family).

Section 10 attributes conceptualization and project administration to Kirtus Justus based on his direction of the research and manuscript revisions. It identifies the AI tools, research tasks and model versions that the available records support, and states where version-level attribution ends. Appendix C and Supplement S16 specify the formal and exact-arithmetic checks.

## Proof and data boundaries

The manuscript distinguishes the Wilson estimate at positive lattice lag, its fixed-spatial-lattice vacuum limit and the union bound at the stated shrinking radii. The short-time mixing estimate, matched-time comparison, and positive margin in the weighted budget remain open. Appendix C describes the scope of the formal statements. The revised Villain numerical enclosure has a separate exact-arithmetic check. The simulations are reported at the tested parameters.

Section 10 and SI.pdf state the limits on the available data. The time carry-over result file is absent. The local-quotient stream readings can be regenerated statistically from the seeds. S6 contains the matched-coupling methods and summaries and omits the raw calibration sample archive. [Pinned research supplement](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/6b112443df4433d1e4f45a205c34c5106bd21ae2/yang-mills/papers/spectral-criteria/supplement)

## Building the files

Extract `manuscript-source.zip` to an empty directory, then run `tectonic main.tex` there. The other inputs are `preamble.tex` and `comparison.tex`. The patch applies with `git -c core.autocrlf=false apply` in a clean copy of the three baseline source files. After inserting the author’s declarations in the extracted `main.tex`, refresh the patch, archive and compiled manuscript together. For the supplement, run `tectonic SI.tex` in a scratch directory containing the supplied source. The PDFs were compiled with Tectonic 0.17.0.

The compiled manuscript has 66 pages. The cover letter and supplement are one page each. Applying the patch to the pinned sources reproduces the archived LaTeX byte for byte. All 94 cross-reference labels resolve, the three figure and ten table descriptions match the compiled numbering, and the supplementary PDF links to all 17 collections at the cited revision.

AIP requests a single compiled manuscript PDF and a separate supplementary PDF at initial submission. Its research-use AI policy calls for the tool, version, maker, task and rationale. The corresponding author supplies the contribution and conflict declarations. [Author instructions](https://pubs.aip.org/pages/author-instructions/) · [AI policy](https://publishing.aip.org/resources/researchers/policies-and-ethics/ai-policy/) · [Authorship responsibilities](https://publishing.aip.org/resources/researchers/policies-and-ethics/authors/)
