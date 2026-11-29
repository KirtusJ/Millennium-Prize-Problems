# Errata

## 28 November 2026: section 4 spatial-weight typesetting

G4 reported this typesetting defect in
[issue 1 comment 7248744128](https://github.com/KirtusJ/Millennium-Prize-Problems/issues/1#issuecomment-7248744128).
The historical manuscript is
[`STRONG_COUPLING.md` at `f11c753e1633412e690e2a14008e6aac535278df`](https://github.com/KirtusJ/Millennium-Prize-Problems/blob/f11c753e1633412e690e2a14008e6aac535278df/yang-mills/joint-refinement/external-grounding/STRONG_COUPLING.md).

In section 4's displayed definition of \(W\), replace the single literal
carriage-return byte `0D` at zero-based byte offset **5871** with the two
ASCII bytes `5C 72` (backslash followed by `r`). This restores the TeX fragment
`{\rm spatial}`. The location in the historical file is LF-delimited line
155, byte column 36. All bytes before and after that one replacement are
unchanged; the file length increases by one byte.

| Version | Bytes | SHA-256 |
|---|---:|---|
| Historical manuscript at the pinned commit | 10,003 | `e139f5e86fd11aedb663bfe65129d50a45a097ee4e55ae42a3b4298ae69a7f34` |
| Corrected manuscript | 10,004 | `c48dd46e60f1870b26ead07a601245e39ace3d0ea37581d992957a18d9ea31b3` |

This is a typesetting-only correction. It changes no mathematical statement,
hypothesis, normalization, estimate, algorithm, sample, or numerical result.
The correction does not extend the scope of any review.

`review.json` and `verification.json` remain byte-for-byte historical records
of the package at `f11c753e1633412e690e2a14008e6aac535278df`. Their manuscript
references and recorded exact hashes have not been revised to claim review
or verification of the corrected manuscript. This erratum supplies the
postpublication byte correction; `file-manifest.json` identifies the current
package bytes, including this erratum.

The byte comparison checks the exact replacement and unchanged remainder.
The updated manifest hashes match the package files. All package Markdown
files contain no C0 controls other than LF after this correction. These are
publication-integrity checks; no scientific calculation or sampling was
repeated.
