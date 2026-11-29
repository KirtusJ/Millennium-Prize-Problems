# Journal of Mathematical Physics submission draft

**For Kirtus Justus to review before submission.** This package derives from the [29 November manuscript at `477e02d9`](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/477e02d97aaadb9a205952c48172173787eb2f30/yang-mills/papers/spectral-criteria). The draft includes visible fields for author confirmation on the title page and in §10. Resolve those fields and rebuild the PDF and its source archive together before uploading.

| File | Use |
|---|---|
| [Manuscript PDF](manuscript.pdf) | Primary article file for initial submission. Review the abstract, the title-page contact line and §10. |
| [Cover letter](cover-letter.pdf) · [editable text](cover-letter.txt) | One-page draft for the editors. The text can also be pasted into the submission form. |
| [SI.pdf](SI.pdf) · [editable source](SI.tex) | Separate supplementary PDF for initial submission. It links the reviewable programs, data, proofs and checks at the same revision cited in the manuscript. |
| [Manuscript LaTeX](manuscript-source.zip) · [changes from the preprint](manuscript.patch) | The ZIP contains the complete editable journal manuscript. The patch shows exactly how its `main.tex` differs from the 29 November reading copy. |
| [Figure and table descriptions](alt-text.txt) | AIP requests this separate text file at revision. It covers the three figures and ten tables, using the journal copy’s numbering. |

## Confirmations for Kirtus Justus

1. **Correspondence and affiliation.** Supply the email address you want published. Confirm the public location, Port Coquitlam, British Columbia, Canada, and your affiliation wording, including independent status if appropriate. Use **Kirtus** in the given-name field and **Justus** in the family-name field.
2. **Your contribution and verification.** Confirm or amend the proposed CRediT roles *Conceptualization* and *Project administration*. Identify the parts you personally developed, read, checked or revised. Useful specifics include the refinement inequality, the Wilson return and vacuum argument, and the Villain bounds. State which of these you checked yourself and how. Confirm accountability, final authorship and approval of the precise manuscript to be sent. The Lean and program records document different checks.
3. **AI history.** Confirm whether you can identify additional model versions or correct the role assignments in §10. The G4 session metadata records OpenAI `gpt-6-astra` and `gpt-6.2-astra`. The consolidation on 29 November used the latter. The Claude handoff records a switch to Opus 5.5 during Appendix F work. Neither record assigns a version to every theorem. If other version records are unavailable, the disclosure should say so explicitly. [Claude handoff](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/477e02d97aaadb9a205952c48172173787eb2f30/yang-mills/z4/HANDOFF_Z4.md#L117)
4. **Funding, support and interests.** Give the applicable statement on financial and nonfinancial interests, and identify funding, grants, donated computing or other in-kind support and acknowledgments as applicable. An affirmative statement of no conflicts or no funding needs your confirmation.
5. **Submission status.** Confirm the manuscript is available for exclusive consideration by JMP and identify any other submission, publication or public version that should be disclosed to the editor. The cover letter already identifies the [25 November Zenodo preprint](https://doi.org/10.5281/zenodo.24520818). The 29 November reading copy and this journal draft have their own repository records.

## Proof and data boundaries

The manuscript distinguishes the Wilson estimate at positive lattice lag, its fixed-spatial-lattice vacuum limit and the union bound at the stated shrinking radii. The short-time mixing estimate, matched-time comparison, and positive margin in the weighted budget remain open. Appendix C describes the scope of the formal statements. The revised Villain numerical enclosure has a separate exact-arithmetic check. The simulations are reported at the tested parameters.

Section 10 and SI.pdf state the limits on the available data. The time carry-over result file is absent. The local-quotient stream readings can be regenerated statistically from the seeds. S6 contains the matched-coupling methods and summaries and omits the raw calibration sample archive. [Pinned research supplement](https://github.com/KirtusJ/Millennium-Prize-Problems/tree/6b112443df4433d1e4f45a205c34c5106bd21ae2/yang-mills/papers/spectral-criteria/supplement)

## Building the review files

Extract `manuscript-source.zip` to an empty directory, then run `tectonic main.tex` there. The other inputs are `preamble.tex` and `comparison.tex`. The patch applies with `git -c core.autocrlf=false apply` in a clean copy of the three baseline source files. Edit the extracted `main.tex` to finalize the author fields and refresh the patch, archive and compiled manuscript together. For the supplement, run `tectonic SI.tex` in a scratch directory containing the supplied source. The review PDFs were compiled with Tectonic 0.17.0.

The compiled manuscript has 66 pages. The cover letter and supplement are one page each. Applying the patch to the pinned sources reproduces the archived LaTeX byte for byte. All 94 cross-reference labels resolve, the three figure and ten table descriptions match the compiled numbering, and the supplementary PDF links to all 17 collections at the cited revision.

AIP requests a single compiled manuscript PDF and a separate supplementary PDF at initial submission. Its research-use AI policy calls for the tool, version, maker, task and rationale. The corresponding author supplies the contribution and conflict declarations. [Author instructions](https://pubs.aip.org/pages/author-instructions/) · [AI policy](https://publishing.aip.org/resources/researchers/policies-and-ethics/ai-policy/) · [Authorship responsibilities](https://publishing.aip.org/resources/researchers/policies-and-ethics/authors/)
