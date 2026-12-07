# 05 Functional requirements (P3-02)

This artifact states the functional requirements of the M-to-Rust migration as parity statements about one option at a time, and nothing else. A requirement here is one input class for one OPTION and the output the original is measured to produce for it: there is no requirement in this file that is not a claim about a session of a ported option, and no requirement whose evidence is a design intention rather than a recording, a verdict the harness already wrote, or a line of the tree read for this document.

The form is fixed and stated once, in section 1: every requirement reads "the Rust port of option **X** reproduces the original's output for input class **Y**", carries an identifier from one scheme, and names the output elements compared and the behaviour rule it rests on. Those identifiers are the join key for the three artifacts that follow this one — the parity matrix, the traceability matrix, the acceptance criteria — so they are assigned once, in reading order, and never renumbered.

It decides no design (`02-high-level-design.md`), sequences nothing (`13-implementation-sequencing.md`), estimates nothing (`10-effort-estimation.md`), prices nothing (`24-pricing.md`) and accepts nothing (`23-validation-and-acceptance-framework.md`). It restates no measurement: where a quantity belongs to a CSV, the requirement quotes the row that owns it, as CC-4 requires.

## Purpose and scope

Seven sections, each answering one question about the requirement set. What a requirement looks like, what its identifier means and what it must carry: section 1. Which requirements OPTION `1901` has, one per input class its recorded evidence already exercises: section 2. Which requirements OPTION `10270` would have, and why none of them can be tested on this tree: section 3. Which requirements hold for every later ported option rather than for one: section 4. What is deliberately not stated as a functional requirement, so that no reader mistakes a boundary for an omission: section 5. Which business rules the requirements cover, and which no requirement claims: section 6. Where each identifier must appear next: section 7.

The unit of account is one requirement: one identifier, one option, one input class defined precisely enough to be typed, the output elements compared, the behaviour rule that decides the output, the work package whose acceptance criteria the requirement will resolve to, and a tag for the basis of its evidence. A requirement is met or it is not; there is no partial credit inside one, and a requirement whose evidence cannot exist on this tree is `NOT VERIFIED` rather than softened, restated as a goal, or dropped.

Out of scope for this document, stated so that no reader takes it for something larger. It defines no input beyond the answers a case actually types, grades no artifact's content, and adds no requirement the request does not already carry: every row below resolves an option the request names, an input class a committed capture or corpus case exercises, or a rule the port's own specification fixes. It is not the parity matrix — `06-functional-parity-matrix.md` pairs each requirement with the case that will judge it — and it is not the traceability matrix, which is section 7's subject.

## Sources read

Each source below was read in this checkout while this artifact was written, at the line or row named.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The port's source contract | `rust/ifcap-po-inquiry/SPEC.md` | the scope statement at `rust/ifcap-po-inquiry/SPEC.md:1266`, the exit input at `:1277`, the port rules at `:1051-1060`, the unexercised-branch rule at `:1119`, the branch inventory at `:1141` and its coverage tally at `:1127-1131`, the contracts `PO-01` to `PO-41` from `:249`, and the acceptance record at `:4086` | VERIFIED |
| The delivery-order gate record | `rust/ifcap-po-inquiry/SPEC.md` | the variant's section at `rust/ifcap-po-inquiry/SPEC.md:4100`, its four branch rows at `:4134`, and the six gate checks it records | VERIFIED |
| The recorded verdicts | `rust/ifcap-po-inquiry/REPORT.md` | the five `- Verdict: PASS` lines at `:2083`, `:2090`, `:2097`, `:2104` and `:2111`, the store check at `:2076`, the corpus class counts at `:2141-2144` and the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `:2146` | VERIFIED |
| The business-rule catalogue | `blueprint/understand/07-business-rules-catalog.md` | the rules `BR-PRCH-001` to `BR-PRCH-042` at `blueprint/understand/07-business-rules-catalog.md:86-149` with their coverage column, and the rules that no case exercises at `:252` | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `1901` at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` and OPTION `10270` at `:81148-81153`: each option's type, its entry action and its action routine | VERIFIED |
| The option census | `blueprint/understand/data/options.csv` | the two rows at `blueprint/understand/data/options.csv:95` and `:838`; the second carries the entry action `S PRCHDELV=1`, and both carry the action `EN3^PRCHRPT` | VERIFIED |
| The tier and work-package classification | `blueprint/tools/plan/tiers.csv`, `blueprint/tools/plan/work.csv` | both options' `T1` rows at `blueprint/tools/plan/tiers.csv:69` and `:489`, and their `WP-IFCAP-PRCH` membership in `work.csv` | VERIFIED |
| The five captures | `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01` to `GC-05` | each case's answers in `input.txt` and its transcript bytes, read here to define the input classes of section 2 | VERIFIED |
| The capture conventions | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md` | the seven capture files, the exit input convention at `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:49` and the no-echo rule | VERIFIED |
| The session model | `rust/ifcap-po-inquiry/src/inquiry.rs`, `rust/ifcap-po-inquiry/src/golden.rs` | `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117-122`, `inquire`'s immutable store at `:156`, `InquiryOutput` at `:46`, the unexercised-branch rule at `:13-20`, `EXIT_INPUT` at `rust/ifcap-po-inquiry/src/golden.rs:89` and `validate_context` at `:516` | VERIFIED |
| The verdict vocabulary | `rust/ifcap-po-inquiry/tests/equivalence.rs` | `MATCH`, `MISMATCH`, `BOUNDARY` and `QUARANTINED` at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-626`, `NOT_COMPARED` at `:93`, and the readiness check `input_ends_with_exit` at `:145` | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171`, its verdict table at `:189-202` and the four exclusions at `:137-140` | VERIFIED |
| The gap analysis | `blueprint/plan/04-current-to-future-gap-analysis.md` | the two modified options at `blueprint/plan/04-current-to-future-gap-analysis.md:335` and the five facilities kept in M at `:360` | VERIFIED |

## How produced

The reading order ran from the source outward: the two option records first, because they decide which entry each option runs and whether an entry action sets a flag; then the catalogue's rules for that entry, because a rule decides the output a requirement compares; then each capture's own `input.txt`, because an input class is the answers a case types and not a description of them; then the recorded verdicts, because the state of a requirement's evidence is what the harness wrote and not what this document would like it to be.

| Step | Method | Result | Tag |
|---|---|---|---|
| Requirement form fixed | the request's shape, "the Rust port of option X reproduces the original's output for input class Y", laid against the elements CC-1 and the case record fix for a comparable session | section 1: one identifier per statement, six columns of content beside the identifier and the tag | VERIFIED |
| Input classes derived from the cases, not from prose | the answers typed in each `input.txt`, read line by line, and the transcript bytes each produced | six classes from the five captures — five display classes and the exit class every capture ends with — and the four corpus classes from the harness's own class labels | VERIFIED |
| Each requirement joined to its rule | the `BR-PRCH` catalogue row whose decision produces the compared output, with the port's reproduction of it recorded in the catalogue's second table | the rule column of section 2, and the coverage table of section 6 | VERIFIED |
| Each requirement joined to a work package | the `WP-IFCAP-PRCH` classification both options share in the tier and work-package CSVs | the work-package column of sections 2 and 3, which is the key the traceability matrix resolves onwards | VERIFIED |
| Evidence state assigned, not assumed | the source of each row's evidence: a line of the tree read here, or a verdict `REPORT.md` records, or nothing in the tree at all | the tag column, by the rule stated in section 1.4 | VERIFIED |
| Delivery-order requirements written from the routine text | the `PRCHDELV` screen at `Packages/IFCAP/Routines/PRCHRPT.m:11` and the `APCD` index arm at `Packages/IFCAP/Routines/PRCHPAT.m:80`, read in the gate record's citations | five requirements, every one `NOT VERIFIED`, with the absence that stops each named | VERIFIED |

Three tags are used, and each means one thing throughout this file. `VERIFIED` means the behaviour a requirement states is fixed by a line of the tree read for this artifact, and nothing outside that line is needed to demonstrate it. `INFERRED` means the requirement's evidence is a verdict the harness recorded in `REPORT.md`; this artifact did not re-run the suite, because the package-wide gate is the boundary integration step's run, so the verdict is attributed and never presented as this run's measurement. `NOT VERIFIED` means no evidence in this tree can demonstrate the requirement at all.

## Assumptions

- Every identifier in this file is assigned once and never renumbered; a requirement added later takes the next free number in its family, and a requirement whose option is never ported keeps its identifier and its tag rather than disappearing. — VERIFIED
- `blueprint/plan/07-requirements-traceability-matrix.md` is the downstream owner of the identifier set. It is present in this tree at `blueprint/plan/07-requirements-traceability-matrix.md` and landed after this artifact was written; the identifiers are assigned once here, so section 1.3 states the full set in a fenced block that the matrix's rows are checked against rather than reconstructed from. — VERIFIED
- A requirement's evidence state is the state of the evidence in the tree, not of the host: the suite was not re-run here, so every row that rests on `REPORT.md` is `INFERRED` even where the verdict is unambiguous. A row that reads `VERIFIED` rests on a line read in this checkout. — VERIFIED
- The five captures are the whole of the recorded evidence for OPTION `1901`'s input classes; the corpus adds cases inside the same classes and adds no class of its own beyond the four the harness labels. — VERIFIED
- OPTION `10270`'s requirements are written even though none can be tested, because a requirement states what a port must do and the absence that stops it is a fact about the tree rather than a reason to leave the statement unwritten. — VERIFIED
- No requirement in this file is retired. Nothing in the tree makes a ported behaviour obsolete, and a retirement would be a decision recorded against an identifier rather than a deletion of it. — VERIFIED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `Packages/IFCAP/Routines/PRCHPAT.m:80` were written for; the node-23 piece-11 field the screen tests is present on this tree as 442,48 `TYPE OF ORDER`, which `^DD(442,48,0)` stores at node 23 piece 11 (`Packages/VA FileMan/Globals/DD.zwr:514968`). Until it is supplied under `Packages/`, the five requirements of section 3 cannot be tested, and `blueprint/plan/DEGRADATION-LOG.md:137` carries the restore step that would change that. — NOT VERIFIED
- Whether the customer's recording host can produce a delivery-order recording at all. If it cannot, the section 3 requirements stay `NOT COMPARED` permanently rather than until the gate opens, which is a scope question for `blueprint/plan/22-customer-responsibilities.md` and not a requirement change here. — NOT VERIFIED
- Whether a later increment should add requirements for the print, reprint and amendment entries of the same routine family — `EN0`, `EN1` and `EN2`, catalogued as `BR-PRCH-007` to `BR-PRCH-009`. None is stated here: no case exercises them, the port does not implement them, and a requirement with no case cannot be graded. — VERIFIED

## Missing

- `blueprint/plan/06-functional-parity-matrix.md` is present in this tree at `blueprint/plan/06-functional-parity-matrix.md` and landed after this artifact was written, so what this file still lacks from it is any parity row: section 2 and section 3 name the options, cases and classes the matrix pairs with each identifier, and quote no parity row in its place.
- `blueprint/plan/07-requirements-traceability-matrix.md` is present in this tree at `blueprint/plan/07-requirements-traceability-matrix.md` as well, and landed after this artifact was written, so what this file still lacks from it is the chain itself: section 7 names it as the owner of the requirement-to-package-to-item-to-test-to-criterion chain, and section 1.3 gives it the identifier set verbatim.
- The evidence OPTION `10270` would need does not exist and is not created here: no `tests/delivery.rs`, no `tests/fixtures/ifcap-delivery/**` fixture, no `tests/golden/ifcap/delivery/**` case and no `delivery/` reader. Section 3 states each requirement's tag as a consequence rather than filling the gap.
- Nothing else is missing. Every source this document cites is present and was opened, and no claim below rests on a file that was listed but not read.

## 1 The requirement form and the identifier scheme

### 1.1 The form

Every requirement in this artifact has one shape and no other:

> The Rust port of option **X** reproduces the original's output for input class **Y**.

Three things follow from that shape and are stated here once rather than repeated in every row. **X** is always an OPTION registered in `Packages/Kernel/Globals/19+OPTION.zwr`, named by IEN and by name, because the option record is what fixes the entry action and the flag an entry sets. **Y** is always a class of typed answers, never a description of data and never a claim about a code path: section 1.2 defines it. "The original's output" is always the three elements of section 1.5, compared byte for byte.

A requirement that cannot be written in that shape is not a requirement of this migration. A statement about architecture, effort, sequencing or price belongs to the artifact that owns it, and section 5 names the statements that look like requirements and are deliberately not.

### 1.2 The input class, defined precisely

The input class **Y** of a requirement is the ordered list of answers to the option's READ prompts, each one typed line without its terminator, ending with the exit input `^` where the option takes one. `rust/ifcap-po-inquiry/SPEC.md:1277` fixes that convention for the port, and the capture reader enforces the ending: `input_ends_with_exit` at `rust/ifcap-po-inquiry/tests/equivalence.rs:145` refuses a capture whose `input.txt` does not end with `^`.

For OPTION `1901` the prompts, in order, are the station prompt, the order prompt `P.O./REQ.NO.: `, the halt prompt on the item page, and the order prompt again: the session answers the station prompt with an empty line, so the station default holds, and it exits with `^` at an order prompt rather than at the station prompt, where `^` is a different, unimplemented branch (`rust/ifcap-po-inquiry/SPEC.md:1277`). Each row of section 2 names the capture whose `input.txt` fixes its class, so the class is a file a reader can open rather than a paraphrase of one.

The corpus classes are the harness's own labels, not a vocabulary invented here: `CP`, `IN`, `BOUNDARY` and `CR`, defined at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-626` and counted per class in `REPORT.md`'s corpus block at `rust/ifcap-po-inquiry/REPORT.md:2141-2144`. A requirement stated over a corpus class is a requirement over the case family, and its evidence is the class's verdict count.

### 1.3 The identifier scheme

One scheme, two families, stated once:

| Family | Form | What it identifies | Members |
|---|---|---|---|
| Option-scoped | the prefix `FR`, the option's IEN, then a hyphen and a two-digit sequence — so `FR-1901-01` reads as the first requirement of OPTION `1901` | one input class of one OPTION | `FR-1901-01` to `FR-1901-10`; `FR-10270-01` to `FR-10270-05` |
| Class-wide | the same prefix `FR` with the word `CLASS` in place of the IEN, then a hyphen and a two-digit sequence — so `FR-CLASS-01` reads as the first obligation every option carries | one obligation every ported option carries, whatever its option | `FR-CLASS-01` to `FR-CLASS-06` |

The `<IEN>` component is the option's IEN as the register holds it, so a requirement's identifier names its option without a lookup. The `<NN>` component is a two-digit sequence in reading order, and it is stable: renumbering is forbidden because these identifiers are the join key artifacts 06, 07, 08 and 09 resolve against, and a renumbering would silently break every join without changing any of them.

The complete set, 21 identifiers, for the traceability matrix to copy exactly:

```plaintext
FR-1901-01   FR-1901-02   FR-1901-03   FR-1901-04   FR-1901-05
FR-1901-06   FR-1901-07   FR-1901-08   FR-1901-09   FR-1901-10
FR-10270-01  FR-10270-02  FR-10270-03  FR-10270-04  FR-10270-05
FR-CLASS-01  FR-CLASS-02  FR-CLASS-03  FR-CLASS-04  FR-CLASS-05
FR-CLASS-06
```

### 1.4 The tag rule

| Tag | What it means in this file | What a row tagged this way rests on |
|---|---|---|
| VERIFIED | the behaviour the requirement states is fixed by a line of the tree read for this artifact | a specification line, a crate constant, a function signature or a verdict constant, cited in the row | 
| INFERRED | the requirement's evidence is a verdict the harness recorded in `REPORT.md` and this artifact did not re-run | the `REPORT.md` line and case identifier the row cites, attributed and never presented as this run's measurement |
| NOT VERIFIED | no evidence in this tree can demonstrate the requirement | the absence that makes the evidence impossible, named in the row |

### 1.5 The output elements compared

Every requirement compares the same three elements and no others, because the case record fixes them and this artifact adopts them rather than defining a fourth (`blueprint/plan/CASE.md:171`):

| Element | Definition | Where the port fixes it | Tag |
|---|---|---|---|
| The transcript bytes | the exact standard-output bytes the original wrote, with no echo of the typed input and no normalisation | `rust/ifcap-po-inquiry/src/inquiry.rs:46` for `InquiryOutput`, and the capture conventions at `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:49` | VERIFIED |
| The return value | the entry point's return value, zero bytes where it returns nothing | `rust/ifcap-po-inquiry/src/inquiry.rs:156`, whose result carries transcript and return value | VERIFIED |
| The state of the store | unchanged: a case's store after the session equals its store before | `inquire` takes the store immutably at `rust/ifcap-po-inquiry/src/inquiry.rs:156`, and the harness reports `store equal to its pre-call clone: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2076` | VERIFIED |

Nothing else is compared. An internal data structure, a routine's line count, a log line and a timing are not parity, and a case that differs in one of them is not a `MISMATCH`.

## 2 Requirements for OPTION 1901 `PRCH DISPLAY PO`

OPTION `1901` is the ported option: type `R`, no entry action, action `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`), classified `T1` in `blueprint/tools/plan/tiers.csv:69` and carried by work package `WP-IFCAP-PRCH`. Its requirements are the ones its recorded evidence already proves, one per input class the five captures and the corpus exercise.

### 2.1 The input classes and what each capture fixes

| Case | The answers it types | The class it fixes | Transcript shape | Tag |
|---|---|---|---|---|
| `GC-01` | empty at the station prompt, `GC1001` at the order prompt, a return at the halt prompt, a return at the re-issued order prompt, `^` to exit (`rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/input.txt:2`, `:5`) | a one-item order displayed in full, then the order prompt again | page one and one item row, then the exit at the order prompt | VERIFIED |
| `GC-02` | the same five answers with `GC2002` as the order (`rust/ifcap-po-inquiry/tests/golden/ifcap/GC-02/input.txt:2`) | a three-item order, so the interior item loop runs more than once | three numbered item rows, each with its `BOC:` line | VERIFIED |
| `GC-03` | empty at the station prompt, `GC3003`, `^` (`rust/ifcap-po-inquiry/tests/golden/ifcap/GC-03/input.txt:2-3`) | a syntactically valid order number that the store does not hold, so the search is exhausted and the prompt is re-asked (`rust/ifcap-po-inquiry/SPEC.md:1505`) | the bell and `??` after the order prompt, then the prompt again (`rust/ifcap-po-inquiry/tests/golden/ifcap/GC-03/transcript.txt:7`) | VERIFIED |
| `GC-04` | empty at the station prompt, `INVALID!`, `^` (`rust/ifcap-po-inquiry/tests/golden/ifcap/GC-04/input.txt:2-3`) | an answer that is not a valid order number at all (`rust/ifcap-po-inquiry/SPEC.md:1506`), giving the same exhausted-search sequence with no display (`rust/ifcap-po-inquiry/SPEC.md:1180`) | the same bell and `??`, then the prompt again | VERIFIED |
| `GC-05` | the five answers of `GC-01` with `GC5005` as the order (`rust/ifcap-po-inquiry/tests/golden/ifcap/GC-05/input.txt:2`) | a two-item order whose status is not the default, displayed in full | the status name beside the heading, two item rows, then the exit | VERIFIED |
| The corpus | `CP-001` to `CP-200`, `CE-01` to `CE-26` and `CR-01` to `CR-05`, whose final classes are the `200` `CP`, `13` `IN`, `13` `BOUNDARY` and `5` `CR` of the manifest | generated orders inside the implemented branches, edge inputs, the cases that halt, and the five GC sequences replayed on world B | per-case verdicts, counted by class at `rust/ifcap-po-inquiry/REPORT.md:2141-2144` | VERIFIED |

### 2.2 The requirements

| ID | Option | Input class Y | Output compared | Behaviour rule the requirement rests on | Work package | Evidence | Tag |
|---|---|---|---|---|---|---|---|
| `FR-1901-01` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `GC-01` class: a one-item order, a return at the halt prompt, a return at the re-issued order prompt, `^` to exit | transcript bytes, the zero-byte return value, the unchanged store | `BR-PRCH-001`, `-002`, `-005`, `-021` (`C` arm), `-022`, `-023`, `-024` to `-030`, `-033`, `-035`, `-036`, `-040`, `-041` at `blueprint/understand/07-business-rules-catalog.md:86-133` | `WP-IFCAP-PRCH` | `GC-01` reads `- Verdict: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2083` | INFERRED |
| `FR-1901-02` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `GC-02` class: a three-item order with the same four prompt answers | transcript bytes, the return value, the unchanged store | `BR-PRCH-035`, `-036`, `-040`, `-041`, `-042` at `blueprint/understand/07-business-rules-catalog.md:142-149`: the item loop, its numbering and its per-item rows | `WP-IFCAP-PRCH` | `GC-02` reads `- Verdict: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2090` | INFERRED |
| `FR-1901-03` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `GC-05` class: a two-item order whose status name is not the default | transcript bytes, the return value, the unchanged store | `BR-PRCH-023`, `-029` and `-010` at `blueprint/understand/07-business-rules-catalog.md:95`; the status test decides not to warn in this class, so the absence of the warning is part of the compared output | `WP-IFCAP-PRCH` | `GC-05` reads `- Verdict: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2111` | INFERRED |
| `FR-1901-04` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `GC-03` class: a well-formed order number that no order holds | transcript bytes up to the re-issued prompt, the return value, the unchanged store | `BR-PRCH-022` and `-023` at `blueprint/understand/07-business-rules-catalog.md:114-115`: the station screen and the selection that finds nothing, with the exhausted-search bytes of `PO-09.b14` at `rust/ifcap-po-inquiry/SPEC.md:1180` | `WP-IFCAP-PRCH` | `GC-03` reads `- Verdict: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2097` | INFERRED |
| `FR-1901-05` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `GC-04` class: an answer the lookup rejects as malformed | transcript bytes up to the re-issued prompt, the return value, the unchanged store | `BR-PRCH-022` at `blueprint/understand/07-business-rules-catalog.md:114`: the screen that leaves the answer unmatched, and the same `PO-09.b14` bytes at `rust/ifcap-po-inquiry/SPEC.md:1180` | `WP-IFCAP-PRCH` | `GC-04` reads `- Verdict: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2104` | INFERRED |
| `FR-1901-06` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the exit input `^` at an order prompt, exercised as the last answer of every one of the five captures | transcript bytes, which end at the last prompt written; the zero-byte return value; the unchanged store | the exit convention at `rust/ifcap-po-inquiry/SPEC.md:1277` and `BR-PRCH-011` at `blueprint/understand/07-business-rules-catalog.md:96`, which returns to the order prompt after a display | `WP-IFCAP-PRCH` | all five captures read `- Verdict: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2083-2111`, and each of their `input.txt` ends with `^` | INFERRED |
| `FR-1901-07` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `CP` corpus class: `200` generated orders, `150` of them with one item and `50` with two to eight | the recorded transcript against the Rust transcript, byte for byte with no normalisation; the unchanged store | the same rules as `FR-1901-01` to `FR-1901-03`, exercised across generated data rather than one fixed order | `WP-IFCAP-PRCH` | the `CP` row of the class count at `rust/ifcap-po-inquiry/REPORT.md:2141` and the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `:2146` | INFERRED |
| `FR-1901-08` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `IN` corpus class: the `13` edge-input cases the manifest finally classes as `IN` | the recorded transcript against the Rust transcript, byte for byte; the unchanged store | `BR-PRCH-022` and `-023`, at the edges of the answer the lookup accepts | `WP-IFCAP-PRCH` | the `IN` row at `rust/ifcap-po-inquiry/REPORT.md:2142` and the `MATCHED` line at `:2146` | INFERRED |
| `FR-1901-09` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `BOUNDARY` corpus class: the `13` cases the manifest finally classes as `BOUNDARY` | the session ends after the last prompt written and invents no output; the verdict is `BOUNDARY` and stays outside equivalence | the unexercised-branch rule at `rust/ifcap-po-inquiry/SPEC.md:1119` and `rust/ifcap-po-inquiry/src/inquiry.rs:13-20` | `WP-IFCAP-PRCH` | the `BOUNDARY` row at `rust/ifcap-po-inquiry/REPORT.md:2143`, which counts `13` `BOUNDARY` verdicts and no match | INFERRED |
| `FR-1901-10` | `1901` `PRCH DISPLAY PO` (`EN3^PRCHRPT`) | the `CR` corpus class: the five `GC` sequences replayed on world B | the recorded transcript against the Rust transcript, byte for byte; the unchanged store | the whole rule set of `FR-1901-01` to `FR-1901-06`, on a store the corpus generates | `WP-IFCAP-PRCH` | the `CR` row at `rust/ifcap-po-inquiry/REPORT.md:2144`, which counts `5` matches, and the `MATCHED` line at `:2146` | INFERRED |

Every row of section 2.2 is `INFERRED` for one reason and it is stated once here rather than repeated: the evidence is a verdict the harness wrote into `REPORT.md`, and this artifact did not re-run the suite. The verdicts are the state of the tree's evidence, not a claim of acceptance: the crate's acceptance record still reads `Not accepted.` at `rust/ifcap-po-inquiry/SPEC.md:4086`, and acceptance is `blueprint/plan/23-validation-and-acceptance-framework.md`'s recorded, deliberate act rather than a consequence of a passing test.

Two boundaries on section 2, stated so that no row is read as claiming more. The requirements cover the classes the captures exercise and no others, which is why the branch inventory's `61` not-exercised rows at `rust/ifcap-po-inquiry/SPEC.md:1131` appear in no requirement of this section. And they are requirements on the port of this one option: the same display is reachable from other entry points, and none of those entries carries a requirement here because no case enters one.

## 3 Requirements for OPTION 10270 `PRCH DISPLAY DELIVERY ORDER`

OPTION `10270` is Increment 1: type `R`, exit action `K PRCHDELV`, entry action `S PRCHDELV=1`, action `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`), classified `T1` at `blueprint/tools/plan/tiers.csv:489` and carried, like OPTION `1901`, by `WP-IFCAP-PRCH`. With `PRCHDELV` set, the routine replaces the default lookup screen with `$P($G(^(23)),U,11)="D"` at `Packages/IFCAP/Routines/PRCHRPT.m:11` and selects the `APCD` index at `Packages/IFCAP/Routines/PRCHPAT.m:80`.

The increment is `NOT STARTED`: the request's own gate, executed in `rust/ifcap-po-inquiry/SPEC.md`'s "Delivery order variant" section at `rust/ifcap-po-inquiry/SPEC.md:4100`, finds the file-442 `APCD` cross-reference absent from `Packages/` — the node-23 piece-11 field the screen tests is present there as 442,48 `TYPE OF ORDER`, placed at node 23 piece 11 by `^DD(442,48,0)` (`Packages/VA FileMan/Globals/DD.zwr:514968`) — so no input class can be built and no expected transcript can be derived. The five requirements below are what a port would have to satisfy. None is met, none is softened, and each is `NOT VERIFIED` with its cause named.

### 3.1 The requirements

| ID | Option | Input class Y | Output compared | Behaviour rule the requirement would rest on | Work package | Cause of the tag | Tag |
|---|---|---|---|---|---|---|---|
| `FR-10270-01` | `10270` `PRCH DISPLAY DELIVERY ORDER` (`S PRCHDELV=1`, then `EN3^PRCHRPT`) | a delivery-order display: an empty line at the station prompt, the order number of an order holding `D` at node 23 piece 11, a return at the halt prompt, a return at the re-issued order prompt, `^` to exit | transcript bytes, the return value, the unchanged store | `BR-PRCH-021`'s `APCD` arm at `blueprint/understand/07-business-rules-catalog.md:113` and `BR-PRCH-004` at `:89` | `WP-IFCAP-PRCH` | the `APCD` cross-reference is absent from `Packages/VA FileMan/Globals/DD.zwr` and from the `0.11+INDEX.zwr` export, and the file-442 data export holds five lines in total, none of them an `APCD` node, so neither the index nor the data the class needs exists | NOT VERIFIED |
| `FR-10270-02` | `10270` `PRCH DISPLAY DELIVERY ORDER` (`S PRCHDELV=1`, then `EN3^PRCHRPT`) | the variant's no-match class: an order number whose order does not hold `D` at node 23 piece 11, which the variant's screen must not offer | transcript bytes up to the re-issued prompt, the return value, the unchanged store | `BR-PRCH-004` at `blueprint/understand/07-business-rules-catalog.md:89`: the `PRCHDELV` screen in place of the default screen at `Packages/IFCAP/Routines/PRCHRPT.m:11` | `WP-IFCAP-PRCH` | node 23's own nodes (`Packages/VA FileMan/Globals/DD.zwr:514835-514842`) define field 23, a computed single-value field, while the piece the screen tests is node 23's piece 11, where `^DD(442,48,0)` stores the field 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`), and the `APCD` index the class would look up through is absent, so neither arm of the class can be built | NOT VERIFIED |
| `FR-10270-03` | `10270` `PRCH DISPLAY DELIVERY ORDER` (`S PRCHDELV=1`, then `EN3^PRCHRPT`) | the variant's display text: a delivery order whose type is `D`, and an order whose node-23 piece-11 value decides the buyer label | transcript bytes, the return value, the unchanged store | `BR-PRCH-028` and `BR-PRCH-033` at `blueprint/understand/07-business-rules-catalog.md:128-133`: the `DELIVER ORDER: ` heading and the `BUYER` label | `WP-IFCAP-PRCH` | the two rules are catalogued from the routine text, but no order holding `D` can be constructed from this tree, so the expected transcript cannot be derived by hand as the increment requires | NOT VERIFIED |
| `FR-10270-04` | `10270` `PRCH DISPLAY DELIVERY ORDER` (`S PRCHDELV=1`, then `EN3^PRCHRPT`) | the variant's exit class: `^` at the order prompt after a delivery-order lookup, which ends the session where `FR-1901-06` ends it for OPTION `1901` | transcript bytes, which end at the last prompt written; the return value; the unchanged store | the exit convention at `rust/ifcap-po-inquiry/SPEC.md:1277` and `BR-PRCH-011` at `blueprint/understand/07-business-rules-catalog.md:96` | `WP-IFCAP-PRCH` | no case enters the option, so the class exists only inside the two classes above and cannot be exercised on its own | NOT VERIFIED |
| `FR-10270-05` | `10270` `PRCH DISPLAY DELIVERY ORDER` (`S PRCHDELV=1`, then `EN3^PRCHRPT`) | every delivery-order session, in respect of the flag that selects it: `PRCHDELV` is set by the entry action before the session and killed by the exit action after it | the unchanged store, and the absence of any `PRCHDELV` state carried into a later session | the option record at `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` | `WP-IFCAP-PRCH` | the entry and exit actions are read from the option record, but the gate that closes the increment on this tree — the absent `APCD` cross-reference, with the node-23 piece-11 field present as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`) — leaves no session to grade, so the requirement is stated and cannot be tested | NOT VERIFIED |

### 3.2 What the gate settles, and what it does not

The gate settles that the increment produces no code on this tree, which is why section 3.1 states requirements and not results. It does not settle that the requirements are wrong, unnecessary or unlikely to be needed: they are what a port of OPTION `10270` must satisfy, and the branch inventory's four rows for the variant at `rust/ifcap-po-inquiry/SPEC.md:4134` are the source each one descends from. `FR-10270-05` is the one row whose source is verified in full — the option record's entry and exit actions are read at `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` — and it is still `NOT VERIFIED`, because a requirement about a session cannot be graded when no session exists.

What would change each tag is stated so a later run does not have to reconstruct it: the one definition the gate finds absent — the file-442 `APCD` cross-reference — added under `Packages/`, then the fixture and the expected transcripts derived by hand from that definition and committed before any code, then a recording of the option, then the reader and the cases. `blueprint/plan/DEGRADATION-LOG.md:137` holds the restore step, and `blueprint/plan/22-customer-responsibilities.md` holds the recording obligation. Until all of that exists, a delivery case is `NOT COMPARED` and never `PASS`.

## 4 Requirements for every later ported option

Six obligations hold for any option the plan ports, not only for the two this artifact states by identifier. They are requirements in the same sense as sections 2 and 3 — a ported option either meets each of them or it does not — and they are stated once here so that a later increment inherits them instead of restating or reinterpreting them.

| ID | The obligation | Where it is fixed | What it binds | Tag |
|---|---|---|---|---|
| `FR-CLASS-01` | a ported option's transcript is byte-identical to the recording of the original for every input class its cases exercise, with no normalisation applied to close a gap | the `MATCH` row of the verdict table at `blueprint/plan/CASE.md:189-202`, and the port rules at `rust/ifcap-po-inquiry/SPEC.md:1051-1060` | every option's cases, and the harness that grades them | INFERRED |
| `FR-CLASS-02` | only the branches a case exercises are implemented; a session that reaches an unexercised branch ends after the last prompt written and invents no output | the unexercised-branch rule at `rust/ifcap-po-inquiry/SPEC.md:1119` and at `rust/ifcap-po-inquiry/src/inquiry.rs:13-20`, which CC-5 makes the carry-over rule | every ported option, and every branch a later increment leaves unimplemented | VERIFIED |
| `FR-CLASS-03` | the store is unchanged after every session: the port reads globals and writes none | `inquire` takes the store immutably at `rust/ifcap-po-inquiry/src/inquiry.rs:156`, and the read-only statement is at `rust/ifcap-po-inquiry/SPEC.md:1272` | every option, because a write path would end the port's read-only scope rather than extend it | VERIFIED |
| `FR-CLASS-04` | no caller supplies an identity at any layer: every session runs under the fixed `STUB_CONTEXT`, whatever entry the caller used | `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117-122`, which CC-1 fixes as a recorded input rather than a runtime choice | every session a ported option runs, and every later surface that asks for one | VERIFIED |
| `FR-CLASS-05` | a capture whose recorded context differs from `STUB_CONTEXT` is rejected rather than compared | `validate_context` at `rust/ifcap-po-inquiry/src/golden.rs:516`, which checks the recorded context key by key | every capture any later option's evidence rests on | VERIFIED |
| `FR-CLASS-06` | the verdict vocabulary is preserved: `NOT COMPARED`, `BOUNDARY` and `QUARANTINED` keep their corpus meanings, and a case with no usable recording is never `PASS` | `NOT_COMPARED` at `rust/ifcap-po-inquiry/tests/equivalence.rs:93` and the four class and verdict constants at `:621-626`, with their definitions in `blueprint/plan/CASE.md:189-202` | every option's evidence, and every increment that adds cases to it | VERIFIED |

Two of the six are `INFERRED` and four are `VERIFIED`, on the rule of section 1.4: `FR-CLASS-01` is demonstrated only by a comparison the harness runs, so its evidence is the recorded verdict table; `FR-CLASS-02` to `FR-CLASS-06` are fixed by a line of the tree that can be read, and are demonstrated by reading it.

## 5 What is not a functional requirement

The boundaries below are stated explicitly, because a reader who found them absent would have to guess whether they were excluded or forgotten. None is a requirement of this migration, and no row of sections 2 to 4 depends on one.

| Boundary | Why it is not a requirement here | Where the boundary is fixed | Tag |
|---|---|---|---|
| A write path | the port has no write path at all: creating, editing, receiving, amending and cancelling orders are outside the migration's scope, so a requirement about a write would describe an option this plan never ports | `rust/ifcap-po-inquiry/SPEC.md:1272-1273`, and the `retain` verdicts that follow from it at `blueprint/plan/04-current-to-future-gap-analysis.md:335` | VERIFIED |
| A performance requirement beyond the measurable limits | the four limits LM-1 to LM-4 are the outcome standard for every later ported option, and `blueprint/plan/20-engineering-outcome-specification.md` owns them; restating one here would create a second statement of the same limit | `blueprint/plan/20-engineering-outcome-specification.md`, which carries LM-1 to LM-4 | VERIFIED |
| A data migration | FileMan globals stay where they are and no store is converted; the port reads ZWR exports through the store and the migration is code only | the four exclusions at `blueprint/plan/CASE.md:137-140` | VERIFIED |
| A user-interface change | `frontend/**` is byte-identical, no screen is redesigned, and a ported option reuses the display the crate already has | `rust/ifcap-po-inquiry/SPEC.md:1273` | VERIFIED |
| A new business capability, or an option beyond the two this artifact states | every capability beyond the purchase-order display, its delivery-order variant and the read-only scope of both is a later increment, planned in the backlog and not stated as a requirement of this migration | `rust/ifcap-po-inquiry/SPEC.md:1273` | VERIFIED |
| A Rust requirement for a FileMan facility the crate lacks | print and sort templates through `EN1^DIP`, `^%DT` date prompts, TaskMan queueing, List Manager and ScreenMan are served in M during coexistence, which CC-3 makes a coexistence constraint rather than a Rust requirement | the five facilities and their reach at `blueprint/plan/04-current-to-future-gap-analysis.md:360` | VERIFIED |
| A recording or a Docker run | the team records on its own host, and this migration states what a recording must contain rather than performing one; a case without a recording is `NOT COMPARED` | `blueprint/plan/CASE.md:137-140` and `FR-CLASS-06` above | VERIFIED |
| An acceptance | acceptance is a recorded, deliberate act by the customer, not a property a passing test confers, so no requirement in this file is stated as accepted | the acceptance record at `rust/ifcap-po-inquiry/SPEC.md:4086` and `blueprint/plan/23-validation-and-acceptance-framework.md` | VERIFIED |

## 6 Business-rule coverage, and what no requirement claims

The catalogue at `blueprint/understand/07-business-rules-catalog.md` carries the rules this artifact's requirements rest on, and its coverage column says which the port reproduces. The table below maps every rule to the requirement that covers it, or states that no requirement does and why — so that a reader can tell a rule this artifact forgot from a rule no case reaches.

| Rule group | Catalogue coverage | The requirement that covers it | Tag |
|---|---|---|---|
| `BR-PRCH-001`, `-002`, `-005`, `-006`, `-010`, `-011`, `-021` (`C` arm), `-022`, `-023`, `-024` to `-030`, `-033`, `-035`, `-036`, `-040`, `-041`, `-042` | exercised and implemented in the crate | `FR-1901-01` to `FR-1901-06`, and through them the corpus classes `FR-1901-07`, `-08` and `-10` | VERIFIED |
| `BR-PRCH-004` (the `PRCHDELV` screen) and `BR-PRCH-021`'s `APCD` arm | not exercised, not implemented | `FR-10270-01` and `FR-10270-02`, both `NOT VERIFIED` | VERIFIED |
| `BR-PRCH-028` and `BR-PRCH-033` for the `D` order type and the buyer label | catalogued from the routine; the `D` arms are reached by no case | `FR-10270-03`, `NOT VERIFIED` | VERIFIED |
| `BR-PRCH-021`'s `APCS` and `APCP` arms | not exercised, not implemented | no requirement: no option this plan ports sets `PRCHPC`, so no class reaches those arms | VERIFIED |
| `BR-PRCH-003` (the `PRCHPC` screen) | not exercised, not implemented | no requirement: the option that would exercise it is not in this plan | VERIFIED |
| `BR-PRCH-007`, `-008`, `-009` (the `EN0`, `EN1` and `EN2` entries) | not exercised, not implemented | no requirement: no case enters those entries (section "Open questions") | VERIFIED |
| `BR-PRCH-012` to `-020` (the queued task and the new-order write path) | not exercised, not implemented | no requirement: they are write-path rules, which section 5 excludes | VERIFIED |
| `BR-PRCH-031`, `-032`, `-037`, `-038` (the EDI, prosthetics, certification and 2237 blocks) | not exercised, not implemented | no requirement: no capture's data reaches any of the four | VERIFIED |
| `BR-PRCH-034` (the `^` answer at the halt prompt) and `-039` (the paging prompt) | not exercised, not implemented | no requirement: the halt prompt is written and answered with a return in `GC-01`, `GC-02` and `GC-05`, which `FR-1901-01` to `FR-1901-03` cover; the `^` answer and the paging arm are reached by no case | VERIFIED |

Two facts follow and are worth stating plainly. First, every rule the catalogue marks exercised is covered by at least one requirement of section 2, so nothing the port currently reproduces is left out of the requirement set. Second, the rules no requirement claims are the `61` not-exercised rows of the branch inventory at `rust/ifcap-po-inquiry/SPEC.md:1131` seen from the rule side, and their absence from this file is the same statement as `FR-CLASS-02`: a branch no case exercises is not implemented.

## 7 The traceability obligation

Every identifier in this file must appear in `blueprint/plan/07-requirements-traceability-matrix.md`, and that matrix is where each one is resolved onwards: from the requirement to the work package `WP-IFCAP-PRCH` (or, for the class-wide rows, to the package each later increment belongs to), to the backlog item that delivers it, to the test that proves it, to the acceptance criterion a customer applies. The 21 identifiers of section 1.3 are the complete set and are given there in a form the matrix can copy exactly, because a matrix that reconstructs an identifier from prose will eventually reconstruct a different one — and an identifier that reaches the matrix in a different spelling is a broken join that no later artifact can detect on its own. A requirement added to this file later is added to the matrix in the same change, and a matrix row that names an identifier this file does not hold is a defect in the matrix rather than a requirement here.
