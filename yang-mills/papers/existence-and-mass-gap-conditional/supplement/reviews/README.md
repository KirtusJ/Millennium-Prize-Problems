# Review records

Reviews of the paper made before its first reading copy, with what each found and what was done. The internal reviewers are instances of the assisting language model (Claude, Anthropic) given the paper text and asked to break it with programs of their own; they share the author's assistant's model family, so their agreement reduces exposure and is **not independent review**. The external review is by a language model of a second developer. No person other than the author has read the paper.

Every program below was rerun by the assisting director in a fresh directory before its report was used. Failed predicates and failed first attempts are kept.

| Review | Target | Outcome | Rerun |
|---|---|---|---|
| `micro_quotes/` | every quotation against the two source texts; statements E1–E9 against the assessment; hypothesis lists | no quotation mismatch; one defect (Theorem B(v) uses E2, the lists said not); six transcriptions made more exact; an axiom-label collision | both helper tools rerun, exit 0, same findings. One finding not upheld: the reviewer read `log` for `log²` in E8 from a text extraction that had moved the exponent to the line above |
| `challenger_forms/` | Section 5: Definition 5.1 to Lemma 5.11 and the summary sentences | no statement or proof broken; two summary sentences false as written (effective masses of unsubtracted correlations; "a mixture that clusters is not a mixture"); several unstated conventions | `forms_check_v2.py` with seeds 20261204 and 7: result files identical to the reviewer's except the recorded command line; 30 predicates hold and 4 attack predicates fail as the reviewer expected. Version 1 (two failures through program defects) kept. `lean/Chk.lean`: exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`; the failed first attempt kept |
| external, YM2-U01 | givens, forms, lattice, construction, gap sections and the supplement's check program | four corrections: the strong-coupling condition for SO(N) in G3; the quantifiers in the list of refutations; the statement of L7 and the proof of Theorem A(iv); predicates P4(b)–(d) of the check program | each checked against its source (the cited paper was fetched and read; the program was read); the mixture check was rewritten as `../checks/ym_gs_mixture_checks_v1.py` |
| external, YM2-U02 | an attempt to break the paper: the definition of a lattice state, the use made of the finite-group theorem, the relation of L4 to L4w, the selected phase | three statements narrowed (a lattice state is a limit of Wilson measures, with the pure-gauge measure as the example of what the bare properties allow; the finite-group theorem covers conjugacy-invariant loop functions in finite boxes and does not bound the full transfer operator; L4 implies L4w and not conversely); one result added, Theorem 7.2(vi): a gap of the mixed Hamiltonian is a gap of every phase | the finite-group paper was fetched and its Theorem 1.1 read; the proof of (vi) was checked step by step and rewritten in the paper's terms. The reviewer's own enumerations were not inspected |
| `challenger_lattice/` | Lemmas 3.1 and 3.2, Section 4, Section 6, Section 7 and the summary sentences, with exact reflection-positivity tests on finite gauge groups and Gaussian chains | no statement or proof broken; wording and summary corrections (hypotheses of Theorem A, rows R2 and R7 of Table 1, the two-sided window, Corollary 6.7, Lemma 7.1(b), L8, the abstract); one sharpening taken into Theorem 6.6 (degenerate vacuum gives a vanishing ratio). Failed predicates kept: NC2 3/12 (a defect of the reviewer's control) and X2b 2/6 (an exploration at negative coupling) | `rp_lattice.py quick` and `gauss_limit.py`: exit 0, result files identical to the reviewer's except the recorded output path. `rp_lattice.py full`: rerun started and not finished when this row was written; NOT_RERUN until a later entry says otherwise |

The external reviews are comments 7426278386 and 7426460132 on pull request 77 of this repository; the replies listing the changes follow them there. They are not copied here.

Paths inside the reviewers' tools and notes are those of the session in which they ran.

## Rerun commands

```bash
python3 challenger_forms/forms_check_v2.py 20261204 /path/to/new/result.txt
python3 challenger_forms/forms_check_v2.py 7 /path/to/new/result.txt
python3 challenger_lattice/rp_lattice.py /path/to/new/rp_quick.json quick
python3 challenger_lattice/rp_lattice.py /path/to/new/rp_full.json full
python3 challenger_lattice/gauss_limit.py /path/to/new/gauss.json
```

`challenger_forms/lean/Chk.lean` is run with `lake env lean` from a Mathlib v4.12.0 project directory.
