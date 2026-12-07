# 07 Requirements traceability matrix (P3-12)

Every requirement the migration states resolves here to the work package that delivers it, the backlog item that carries it, the test that proves it and the acceptance criterion that closes it. Nothing in this file is originated: the requirement identifier is [05 Functional requirements](05-functional-requirements.md)'s, the work package is `blueprint/tools/plan/work.csv`'s, the backlog item is [09 Engineering backlog](09-engineering-backlog.md)'s, the test is [16 Master test strategy](16-master-test-strategy.md)'s and the criterion is [08 Acceptance criteria](08-acceptance-criteria.md)'s. CC-4 gives each identifier one owner, and this artifact is the join between them: it creates none, renames none and regrades none.

Twenty-one rows carry the twenty-one identifiers `blueprint/plan/05-functional-requirements.md:100-113` assigns, and the coverage check of section 3 is run in both directions rather than asserted. Two chains are shown whole — OPTION `1901`, the option the build has delivered, and OPTION `10270`, the increment the request's own gate closed — so that a reviewer can follow a requirement from its statement to the evidence that settles it, and see where a chain ends at a gate record rather than at a test result.

## Purpose and scope

Seven sections, each answering one question. What a row is and which artifact owns each of its cells: section 1. The matrix itself, one row per requirement, in the three families artifact 05 assigns: section 2. Whether the identifier set here is the identifier set there, compared in both directions with the counts stated: section 3. Increment 1's chain, from the requirement to the gate criterion that closes it: section 4. OPTION `1901`'s chain, from the requirement to the five verdicts and the corpus line: section 5. What sits on the other side of the join — a work package, a test or a criterion with no requirement — and the decision taken for each: section 6. The rule that keeps the join from drifting: section 7.

The unit of account is one row: one requirement identifier, one work package, one backlog item, one test, one acceptance criterion and one tag. Every cell must resolve to an identifier that exists in the artifact named above it, and where a cell cannot resolve the row says so rather than carrying a plausible-looking string. A requirement is traced or it is not; there is no partial credit inside a row.

Out of scope, stated so that no reader mistakes this file for something larger. It states no requirement: artifact 05 owns the set, and a row here that named an identifier artifact 05 does not hold would be a defect of this file rather than an addition to the set. It classifies no work: the package is artifact 11's `PACKAGE` row, and the package quantities are read from `blueprint/tools/plan/work.csv` rather than restated. It authors no test: artifact 16 owns the layers, the commands and the verdict vocabulary, and this file names the test each requirement is proved by. It sets no pass bar: artifact 08 owns each criterion's clauses and state. It estimates no effort, prices nothing and fixes no date, and it grades no sibling artifact's content.

## Sources read

Each source below was opened in this checkout while this artifact was written, at the line or row named.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The requirement set | `blueprint/plan/05-functional-requirements.md` | the identifier scheme and the complete 21-identifier set at `blueprint/plan/05-functional-requirements.md:100-113`, the ten OPTION `1901` rows at `:152-163`, the five OPTION `10270` rows at `:179-183`, the six class-wide rows at `:197-202`, the eight boundaries at `:212-219`, and the traceability obligation at `:241` | VERIFIED |
| The work-package partition | `blueprint/tools/plan/work.csv` | the `OPTION` rows for the two options at `blueprint/tools/plan/work.csv:69` and `:489`, the `WP-IFCAP-PRCH` `PACKAGE` row at `:630`, the `18` `PACKAGE` rows at `:621-638` and the `TOTAL` row at `:639` | VERIFIED |
| The work breakdown | `blueprint/plan/11-work-breakdown-structure.md` | the package table at `blueprint/plan/11-work-breakdown-structure.md:138-158`, the `WP-IFCAP-PRCH` row at `:149`, the criterion key at `:160`, and the one-epic-per-package assignment at `:222` | VERIFIED |
| The backlog | `blueprint/plan/09-engineering-backlog.md` | the three units and their identifiers at `blueprint/plan/09-engineering-backlog.md:84-92`, the story population at `:104-113`, the hygiene rule at `:172`, the epic spine at `:196-216`, the increment's tasks at `:269`, `:277` and `:287`, the build tasks at `:297-301`, the security stories at `:314-327`, the increment's register row at `:421`, the ported option's register row at `:422` and its five tasks at `:621-625` | VERIFIED |
| The acceptance criteria | `blueprint/plan/08-acceptance-criteria.md` | the increment's six criteria at `blueprint/plan/08-acceptance-criteria.md:98-105`, the `18` package criteria at `:159-176` with `AC-WP-IFCAP-PRCH` at `:168`, the crate-level criteria at `:188-205` and the document-set criteria at `:215-221` | VERIFIED |
| The test strategy | `blueprint/plan/16-master-test-strategy.md` | the parity layer at `blueprint/plan/16-master-test-strategy.md:87-94`, its fail-closed list at `:105-119`, the integration layer and the own-target rule at `:121-136`, the verdict handling at `:185-201`, the suite's four targets at `:205-213` and the serial command at `:215` | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171-181`, the two invariants at `:191`, the verdict table at `:195-202` and the degradation ladder at `:212-232` | VERIFIED |
| The run records | `blueprint/plan/STATUS.md`, `blueprint/plan/DEGRADATION-LOG.md` | this artifact's ledger row at `blueprint/plan/STATUS.md:76`, the increment's at `:102`, `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137-158` with its restore step at `:158`, and `DG-03` at `:173-184` | VERIFIED |
| The two option records | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `1901` at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` and OPTION `10270` at `:81148-81153`: each option's type, its entry action and its action routine | VERIFIED |
| The variant's screen and index | `Packages/IFCAP/Routines/PRCHRPT.m`, `Packages/IFCAP/Routines/PRCHPAT.m` | the `PRCHDELV` screen `$P($G(^(23)),U,11)="D"` at `Packages/IFCAP/Routines/PRCHRPT.m:11` in place of the default screen at `:9`, and the `APCD` arm at `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |
| The file-442 dictionary | `Packages/VA FileMan/Globals/DD.zwr` | the `27` cross-reference definitions at `Packages/VA FileMan/Globals/DD.zwr:514205-514231`, none of them `APCD`, the eight nodes at `:514835-514842` that define field 23, a computed `CJ1` single-value field, and the field `442,48` `TYPE OF ORDER` declaring its storage location `^23;11` at `Packages/VA FileMan/Globals/DD.zwr:514968`, indexed by `APC` at `:514216` on `$P($G(^PRC(442,DA,23)),U,11)` at `:514971` | VERIFIED |
| The file-442 data export | `Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr` | five lines at `Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr:1-5`, none naming `APCD` | VERIFIED |
| The recorded verdicts | `rust/ifcap-po-inquiry/REPORT.md` | the five `- Verdict: PASS` lines at `rust/ifcap-po-inquiry/REPORT.md:2083-2111`, the corpus class counts at `:2141-2144` and the single `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `:2146` | VERIFIED |
| The gate record | `rust/ifcap-po-inquiry/SPEC.md` | the "Delivery order variant" section at `rust/ifcap-po-inquiry/SPEC.md:4100`, its decision at `:4130` and its four branch rows at `:4134-4143` | VERIFIED |

## How produced

The joins were made in one direction at a time and each was checked against the artifact that owns it, rather than written from a reading of prose. Every command below ran from the repository root while this artifact was written.

| Step | Method | Result | Tag |
|---|---|---|---|
| The identifier set read once | the `FR-` identifiers of `blueprint/plan/05-functional-requirements.md` extracted with a pattern match and sorted, then the same extraction run over this file | `21` identifiers in artifact 05 and `21` here, and the two sets compared as sets rather than as lists | VERIFIED |
| The comparison made in both directions | `comm -23` of the document set against `05`'s set, and `comm -13` of the same pair, over the two sets sorted into scratch files outside the checkout | both outputs empty: no identifier here is absent there, and none there is absent here (section 3.2 states the counts) | VERIFIED |
| Every work package resolved | each value in the work-package column matched against a `PACKAGE` row of `blueprint/tools/plan/work.csv`, whose `row_kind` column carries `18` such rows at `blueprint/tools/plan/work.csv:621-638` | every cell is a `PACKAGE` row; both options' `OPTION` rows are in `WP-IFCAP-PRCH` at `:69` and `:489`, and the one package the matrix names is the one its rows carry | VERIFIED |
| Every backlog item resolved | each value in the backlog column searched as an exact string in `blueprint/plan/09-engineering-backlog.md` | `INC-1` at `blueprint/plan/09-engineering-backlog.md:421`, `ST-PRCH-1901` at `:422`, its five tasks at `:621-625`, the gate task at `:277`, the entry condition at `:287`, and the four security stories at `:322-325`; every cell's identifier occurs in that file | VERIFIED |
| Every test resolved | each test named in the test column searched in `blueprint/plan/16-master-test-strategy.md`, and the command that runs it read from `:215` | the parity run, the `BOUNDARY` and `MATCHED` rules, `validate_context`, `db_before_equals_after` and the `S5` to `S9` searches all appear there, and one command runs the parity layer: `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` | VERIFIED |
| Every criterion resolved | each value in the criterion column searched in `blueprint/plan/08-acceptance-criteria.md` | `AC-WP-IFCAP-PRCH` at `blueprint/plan/08-acceptance-criteria.md:168` and `AC-INC-1-01` to `AC-INC-1-06` at `:100-105`; every cell's identifier occurs in that file | VERIFIED |
| The increment's gate re-run here | the five gate commands of section 4.2, run from the repository root | `0`, `0`, eight nodes at `Packages/VA FileMan/Globals/DD.zwr:514835-514842` defining field 23, a computed `CJ1` single-value field, with the field the screen reads present as `442,48` `TYPE OF ORDER`, declaring `^23;11` at `Packages/VA FileMan/Globals/DD.zwr:514968`, `5` lines of data with `0` naming `APCD`, and `Packages/IFCAP/Routines/PRCHPAT.m` alone | VERIFIED |
| The gate record's existence checked | `grep -c '^## Delivery order variant$' rust/ifcap-po-inquiry/SPEC.md`, then the section read | `1`, at `rust/ifcap-po-inquiry/SPEC.md:4100`; the section states the five results, marks the increment `NOT STARTED`, names `APCD` and gives a measured size of zero, which is `AC-INC-1-05`'s pass bar | VERIFIED |
| Prohibitions checked | searches of this file for the three placeholder strings SC-12 forbids, for a calendar-date pattern, for a currency amount and for a credential value | no placeholder string, no calendar date, no currency amount or term, and no credential or secret value anywhere | VERIFIED |
| The document gate run | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"`, with an absolute repository root | exit 0 with no `FAIL` row naming this file, and the report states how many citations check 3 examined | VERIFIED |
| The scope of the change | `git diff --name-status 3c2d71573` | the `55` added paths are all under `blueprint/` — this artifact, its ledger row in `STATUS.md` and the document checker's report among them — plus the one modified `rust/ifcap-po-inquiry/SPEC.md`, and nothing is added or changed under `Packages/`, `frontend/`, `rust/ifcap-po-inquiry/src/` or `rust/ifcap-po-inquiry/tests/` | VERIFIED |

## Assumptions

- Artifact 05 owns each identifier and the state of its evidence, and this artifact carries both rather than re-deriving either; a row's tag is the tag artifact 05 gives that requirement, so the two files cannot report one requirement in two states. — VERIFIED
- A requirement is proved by the chain's end even where the criterion that closes it is a package criterion whose state is `NOT RUN` for the whole population: `AC-WP-IFCAP-PRCH` covers `193` options of which one is ported, and the option's own clauses of it are met by the five recorded verdicts (`blueprint/plan/08-acceptance-criteria.md:168`). — VERIFIED
- Where several requirements resolve to one backlog item, that is one story establishing several of the port's standing rules rather than a missing decomposition: `ST-PRCH-1901` is the record of what the delivered port took and "the model for the `529` ported stories that follow" (`blueprint/plan/09-engineering-backlog.md:617`). — INFERRED
- A work package carries no requirement here because no option in it is ported, and artifact 05 states a requirement only for an input class a committed capture or corpus case exercises; the absence is a property of the population and not of this join. — VERIFIED
- Increment 1's chain ends at the gate criterion and not at a test result, because the request's own gate closed the build before any code existed; a chain made to end at a delivery test would need a test the tree does not hold. — VERIFIED
- No artifact raises another's state, so a criterion reading `NOT RUN` in artifact 08 stays `NOT RUN` here until the command it names has run and its output is recorded. — VERIFIED
- This artifact is annotated by two log entries and neither relaxes a parity invariant: `DG-01` (`blueprint/plan/DEGRADATION-LOG.md:137-158`), which fixes the increment's chain at the gate criterion, and `DG-03` at `:173-184`, which is why no delivery case can be `MATCH`. — VERIFIED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `PRCHPAT.m:80` were written for; the node-23 piece-11 field the classes read is present on this tree as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`). Until it is supplied under `Packages/`, the five OPTION `10270` requirements stay `NOT VERIFIED` and `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` is the only route that changes them. — NOT VERIFIED
- Whether the customer's recording host can produce a delivery-order recording at all, which decides whether the increment's chain could ever end at a compared case rather than at the gate record; `DG-03` is its entry. — NOT VERIFIED
- Which tag a later run sets if it re-runs the parity target in its own lane: `FR-1901-01` to `FR-1901-10` would then read `VERIFIED` there while reading `INFERRED` here, a difference of basis rather than of state, because artifact 16 records that run in its own section rather than in this one. — INFERRED

## Missing

- The increment's delivery evidence: no `tests/delivery.rs`, no `tests/fixtures/ifcap-delivery/**`, no `tests/golden/ifcap/delivery/**` and no `inquire_delivery` exist, so section 4's chain ends at the gate criterion. This is `DG-01`'s subject and not a gap in the join.
- One temporal difference, stated rather than papered over: the section `AC-INC-1-05` tests landed after artifact 08 was written, in `7f767c9b3`, and that artifact's row now records the criterion met against it at `blueprint/plan/08-acceptance-criteria.md:104`, as does this matrix. The increment itself stays `NOT STARTED` in both, because the gate closed it on the absent `APCD` cross-reference, so what reads as a difference is the date the criterion became satisfiable and not two states of it.
- Nothing else. All seven dependency artifacts named in this file's inputs are in the tree and were read at the line or row cited, so no row of the matrix rests on an artifact this run could not open.

## 1 The row form and the five owners

### 1.1 The columns, and who owns each one

A row exists to make one join checkable, so each column has exactly one owning artifact and this file never writes a value the owner does not already hold.

| Column | Owner, and where the value is fixed | What a cell must resolve to | Tag |
|---|---|---|---|
| Requirement ID | `blueprint/plan/05-functional-requirements.md:94-113`, the one identifier scheme the set uses | one of the `21` identifiers artifact 05 assigns, spelled exactly as `:107-113` gives it | VERIFIED |
| The requirement, in one line | `blueprint/plan/05-functional-requirements.md:152-163`, `:179-183` and `:197-202` | a compression of that artifact's own row, in its own terms: the option, the input class and the output compared | VERIFIED |
| Work package (P4-01) | `blueprint/tools/plan/work.csv`, a `PACKAGE` row at `blueprint/tools/plan/work.csv:621-638` | a `WP-IFCAP-<family>` identifier that exists as a `PACKAGE` row | VERIFIED |
| Backlog item (P4-02) | `blueprint/plan/09-engineering-backlog.md`, a story or task identifier from `:84-92` | an `INC-1`, `ST-<family>-<IEN>`, `SEC-NN` or `<story>-T<letter>` identifier that occurs in that file | VERIFIED |
| Test (P4-10) | `blueprint/plan/16-master-test-strategy.md`, a layer, a target or a named check from `:87-136` and `:185-201` | a test or check that occurs in that file, with the command that runs it | VERIFIED |
| Acceptance criterion (P4-09) | `blueprint/plan/08-acceptance-criteria.md`, an `AC-<key>` identifier from `:98-105` or `:159-176` | an `AC-` identifier that occurs in that file | VERIFIED |
| Tag | the state of the requirement's evidence, carried from artifact 05 under the rule of section 1.2 | `VERIFIED`, `INFERRED` or `NOT VERIFIED` | VERIFIED |

### 1.2 The tag rule

Three tags, each meaning one thing throughout this file, on the rule artifact 05 states at `blueprint/plan/05-functional-requirements.md:115-121`.

| Tag | What it means in this file | What a row tagged this way rests on | Tag |
|---|---|---|---|
| VERIFIED | the requirement's evidence is fixed by lines read in this checkout, and every item of its chain exists in the tree | a specification line, a crate constant, a routine line or a verdict constant, cited in the row or in the chain that presents it | VERIFIED |
| INFERRED | the requirement's evidence is a verdict a recorded run wrote, and this artifact did not re-run that run | the `REPORT.md` line, the artifact that recorded the run, or artifact 05's own tag, cited and attributed rather than presented as this run's measurement | VERIFIED |
| NOT VERIFIED | the requirement's chain ends at evidence the tree does not hold | the absence that makes the evidence impossible, named in the row | VERIFIED |

Two consequences follow and are worth stating once. A row's tag is not raised by this file's own reading of the identifiers: every identifier in a `NOT VERIFIED` row may well resolve, and it does, while the requirement it names still has no evidence. And a row whose evidence a sibling artifact recorded keeps `INFERRED`, because the alternative would be to present another lane's run as this artifact's measurement — which is the one thing the tag vocabulary exists to prevent.

## 2 The matrix

Twenty-one rows, in the three families artifact 05 assigns: the ten requirements of the ported option, the five of the increment, and the six obligations every later ported option inherits. One command runs every test in sections 2.1 and 2.3: `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1`, which `blueprint/plan/16-master-test-strategy.md:215` states as the serial suite command and whose per-case verdicts are written into `REPORT.md` by its single writer.

### 2.1 OPTION `1901` `PRCH DISPLAY PO` — ten requirements

OPTION `1901` is type `R` with action `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`) and sits in `WP-IFCAP-PRCH` at `blueprint/tools/plan/work.csv:69`. Its backlog item is `ST-PRCH-1901`, the story artifact 09 records as the completed `T1` template at `blueprint/plan/09-engineering-backlog.md:621-625`; its criterion is `AC-WP-IFCAP-PRCH` at `blueprint/plan/08-acceptance-criteria.md:168`.

| ID | The requirement, in one line | Work package | Backlog item | Test | Acceptance criterion | Tag |
|---|---|---|---|---|---|---|
| `FR-1901-01` | OPTION `1901` reproduces the original for the `GC-01` class: a one-item order, a return at the halt prompt, a return at the re-issued prompt, `^` to exit | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 2 verdict for `GC-01` (16 §2.1) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-02` | the `GC-02` class: a three-item order with the same four prompt answers, so the item loop runs more than once | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 2 verdict for `GC-02` (16 §2.1) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-03` | the `GC-05` class: a two-item order whose status name is not the default | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 2 verdict for `GC-05` (16 §2.1) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-04` | the `GC-03` class: a well-formed order number no order holds, so the search is exhausted and the prompt re-asked | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 2 verdict for `GC-03` (16 §2.1) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-05` | the `GC-04` class: an answer the lookup rejects as malformed | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 2 verdict for `GC-04` (16 §2.1) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-06` | the exit input `^` at an order prompt, as the last answer of every one of the five captures | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `input_ends_with_exit` on every case (16 §2.1) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-07` | the `CP` corpus class: `200` generated orders, `150` with one item and `50` with two to eight | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 3 corpus block, `CP` row (16 §4) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-08` | the `IN` corpus class: the `13` edge-input cases the manifest finally classes as `IN` | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 3 corpus block, `IN` row (16 §4) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-09` | the `BOUNDARY` corpus class: the `13` cases that halt at a not-implemented branch, the session ending after the last prompt written and inventing no output | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | the `BOUNDARY` verdict and its precedence (16 §4) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-1901-10` | the `CR` corpus class: the five `GC` sequences replayed on world B | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `tests/equivalence.rs`, part 3 corpus block, `CR` row (16 §4) | `AC-WP-IFCAP-PRCH` | INFERRED |

All ten read `INFERRED` for one reason, stated once rather than ten times: their evidence is a verdict the harness wrote into `REPORT.md`, and this artifact did not re-run the suite. The verdicts are `blueprint/plan/16-master-test-strategy.md`'s and `blueprint/plan/08-acceptance-criteria.md`'s own recorded runs, attributed in section 5.2.

### 2.2 OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` — five requirements

OPTION `10270` is type `R`, sets `PRCHDELV` at node 20 and calls `EN3^PRCHRPT` at node 25 (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`), and sits in `WP-IFCAP-PRCH` at `blueprint/tools/plan/work.csv:489`. Its backlog item is the story `INC-1` and the gate task `INC-1-T1` (`blueprint/plan/09-engineering-backlog.md:421`, `:277`); its criterion is `AC-INC-1-05` at `blueprint/plan/08-acceptance-criteria.md:104`.

| ID | The requirement, in one line | Work package | Backlog item | Test | Acceptance criterion | Tag |
|---|---|---|---|---|---|---|
| `FR-10270-01` | a delivery-order display: an empty station answer, an order holding `D` at node 23 piece 11, a return at the halt prompt, a return at the re-issued prompt, `^` to exit | `WP-IFCAP-PRCH` | `INC-1`, gate task `INC-1-T1` | none exists: no delivery target, reader or case, by 16's own-target rule (§2.2); the gate checks of §4.2 stand in | `AC-INC-1-05` | NOT VERIFIED |
| `FR-10270-02` | the variant's no-match class: an order that does not hold `D` at node 23 piece 11, which the variant's screen must not offer | `WP-IFCAP-PRCH` | `INC-1`, gate task `INC-1-T1` | none exists, as above: the gate closes on the absent `APCD` cross-reference, while the piece the screen tests is node 23's piece 11, field 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` | `AC-INC-1-05` | NOT VERIFIED |
| `FR-10270-03` | the variant's display text: a delivery order of type `D`, and the node-23 piece-11 value that decides the buyer label | `WP-IFCAP-PRCH` | `INC-1`, gate task `INC-1-T1` | none exists, as above: no order holding `D` can be constructed from this tree | `AC-INC-1-05` | NOT VERIFIED |
| `FR-10270-04` | the variant's exit class: `^` at the order prompt after a delivery-order lookup | `WP-IFCAP-PRCH` | `INC-1`, gate task `INC-1-T1` | none exists, as above: no case enters the option | `AC-INC-1-05` | NOT VERIFIED |
| `FR-10270-05` | every delivery-order session, in respect of the flag that selects it: `PRCHDELV` set before the session and killed after it, with no state carried into a later session | `WP-IFCAP-PRCH` | `INC-1`, gate task `INC-1-T1` | none exists, as above: the gate leaves no session to grade | `AC-INC-1-05` | NOT VERIFIED |

All five read `NOT VERIFIED` because the request's gate closes the increment on this tree, which `blueprint/plan/DEGRADATION-LOG.md:137-158` records as `DG-01`. Their chain still resolves end to end — section 4 shows it — and its end is a criterion the tree can apply, which is the gate record itself.

### 2.3 The class-wide obligations — six requirements

The six hold for any option the plan ports, not only for the two stated above, and artifact 05 fixes them at `blueprint/plan/05-functional-requirements.md:197-202`. Each resolves to `WP-IFCAP-PRCH` because that is the package holding the ported option, the parity harness every port's evidence rests on, the store every fixture loads through and the bridge every demonstration goes through — the same reasoning artifact 09 applies at `blueprint/plan/09-engineering-backlog.md:316` when it assigns all four security stories to that package. Where one binds a later package, the criterion it binds is that package's own `AC-WP-IFCAP-<family>` row.

| ID | The obligation, in one line | Work package | Backlog item | Test | Acceptance criterion | Tag |
|---|---|---|---|---|---|---|
| `FR-CLASS-01` | a ported option's transcript is byte-identical to the recording of the original for every input class its cases exercise, with no normalisation closing a gap | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | the parity run's `MATCH` verdict over every case (16 §2.1, §4) | `AC-WP-IFCAP-PRCH` | INFERRED |
| `FR-CLASS-02` | only the branches a case exercises are implemented; a session reaching an unexercised branch ends after the last prompt written and invents no output | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | the `BOUNDARY` verdict and its class meaning (16 §4) | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `FR-CLASS-03` | the store is unchanged after every session: the port reads globals and writes none | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | `db_before_equals_after` on every case (16 §1), with the `S5` to `S9` read-only searches (16 §2.4) | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `FR-CLASS-04` | no caller supplies an identity at any layer: every session runs under the fixed `STUB_CONTEXT`, whatever entry the caller used | `WP-IFCAP-PRCH` | `SEC-06` | `validate_context` at the capture front door (16 §2.1) | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `FR-CLASS-05` | a capture whose recorded context differs from `STUB_CONTEXT` is rejected rather than compared | `WP-IFCAP-PRCH` | `SEC-11` | the fail-closed row for a differing recorded context (16 §2.1) | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `FR-CLASS-06` | the verdict vocabulary is preserved: `NOT COMPARED`, `BOUNDARY` and `QUARANTINED` keep their corpus meanings, and a case with no usable recording is never `PASS` | `WP-IFCAP-PRCH` | `ST-PRCH-1901` | the verdict precedence and the three `NOT COMPARED` reasons (16 §4) | `AC-WP-IFCAP-PRCH` | VERIFIED |

Two facts about this table are worth stating. Four of the six resolve to one story, and that is the fact that one story establishes several of the port's standing rules rather than a missing decomposition: `ST-PRCH-1901` records what the delivered port took, and artifact 09 calls it "the model for the `529` ported stories that follow" (`blueprint/plan/09-engineering-backlog.md:617`). And the two that resolve to security stories resolve there because the finding touches the same ground: `SEC-06` is the story that keeps the identity a recorded input rather than a runtime choice, and `SEC-11` is the story whose change is confined to the capture reader, where the context check sits.

## 3 Coverage in both directions

### 3.1 The identifier set, copied once

The complete set artifact 05 fixes at `blueprint/plan/05-functional-requirements.md:107-113`, reproduced here as one block so that a reader can compare the two files without reconstructing an identifier from prose:

```plaintext
FR-1901-01   FR-1901-02   FR-1901-03   FR-1901-04   FR-1901-05
FR-1901-06   FR-1901-07   FR-1901-08   FR-1901-09   FR-1901-10
FR-10270-01  FR-10270-02  FR-10270-03  FR-10270-04  FR-10270-05
FR-CLASS-01  FR-CLASS-02  FR-CLASS-03  FR-CLASS-04  FR-CLASS-05
FR-CLASS-06
```

### 3.2 The comparison, and its counts

Each direction was checked separately, so that a missing row and an extra row cannot cancel each other out.

| Direction | What was compared | Count | Result | Tag |
|---|---|---|---|---|
| Artifact 05 to this file | the `10` OPTION `1901` identifiers at `blueprint/plan/05-functional-requirements.md:152-163` | `10` of `10` present here, in section 2.1 | every identifier there has a row here | VERIFIED |
| Artifact 05 to this file | the `5` OPTION `10270` identifiers at `blueprint/plan/05-functional-requirements.md:179-183` | `5` of `5` present here, in section 2.2 | every identifier there has a row here | VERIFIED |
| Artifact 05 to this file | the `6` class-wide identifiers at `blueprint/plan/05-functional-requirements.md:197-202` | `6` of `6` present here, in section 2.3 | every identifier there has a row here | VERIFIED |
| This file to artifact 05 | every `FR-` identifier in this file, matched against artifact 05's set | `21` here, `21` there, and the two sets equal as sets | no row here names an identifier artifact 05 does not hold | VERIFIED |
| Both directions at once | the two sets sorted into scratch files outside the checkout and compared with `comm` in both directions | both outputs empty, over `21` identifiers on each side | the sets are identical, so no requirement floats free and none is invented | VERIFIED |

### 3.3 What a mismatch would mean, and which artifact would change

The remedy is fixed in advance so that a later run does not have to decide it under pressure. A requirement present in artifact 05 and absent here is a defect of this file, and the fix is a row here rather than a deletion there — the identifier set is artifact 05's and this artifact only joins against it. A row here naming an identifier artifact 05 does not hold is a defect of this file too, because this artifact introduces no requirement: the fix is to remove the row, or to raise the identifier in artifact 05 first and copy it here in the same change. A renamed or renumbered identifier is a defect of whichever file moved it, because artifact 05 forbids renumbering on the ground that these identifiers are the join key that artifacts 06, 07, 08 and 09 resolve against (`blueprint/plan/05-functional-requirements.md:103`).

No mismatch was found in either direction on this tree, so nothing in this section is outstanding. Had one been found and not settled, it would be listed under `Missing` above with the artifact that must change, rather than dropped from the matrix.

## 4 Increment 1 end to end — OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`

The increment is the only build item the request names, and its chain is presented whole so that a reviewer can follow it in one place. Its last link is a gate criterion, not a test result: the request orders the gate before any code, and the gate does not pass on this tree.

### 4.1 The chain, link by link

| Link | Identifier, and what it resolves to | Where it is fixed | State on this tree | Tag |
|---|---|---|---|---|
| The requirement | `FR-10270-01` to `FR-10270-05` — five input classes of one option, each naming the output compared | `blueprint/plan/05-functional-requirements.md:179-183` | `NOT VERIFIED`: the `APCD` cross-reference the classes need is absent — the node-23 piece-11 field they test is present as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` — so no class can be built | NOT VERIFIED |
| The work package | `WP-IFCAP-PRCH` — the option's `OPTION` row inside the package's `PACKAGE` row | `blueprint/tools/plan/work.csv:489` and `:630`; `blueprint/plan/11-work-breakdown-structure.md:149` | placed once, in the package that also holds the ported option | VERIFIED |
| The story | `INC-1` — OPTION `10270`, tier `T1`, criterion `AC-INC-1-05` | `blueprint/plan/09-engineering-backlog.md:421`; the identifier rule at `:90` | `NOT STARTED`, as a build | VERIFIED |
| The gate task | `INC-1-T1` — the gate record, the increment's delivered form | `blueprint/plan/09-engineering-backlog.md:277` | delivered: the section exists at `rust/ifcap-po-inquiry/SPEC.md:4100` | VERIFIED |
| The entry condition | `INC-1-T2` — obtain the one missing definition, the file-442 `APCD` cross-reference, at the patch level the routines expect, add it under `Packages/`, re-run the five gate checks | `blueprint/plan/09-engineering-backlog.md:287`; its restore step at `blueprint/plan/DEGRADATION-LOG.md:158` | open: no definition has been supplied | NOT VERIFIED |
| The build tasks | `INC-1-T3` to `INC-1-T7` — fixture world C, the hand-derived expected outputs, the fail-closed reader, the function and the cases | `blueprint/plan/09-engineering-backlog.md:297-301` | not attempted, because nothing after a `NOT STARTED` task starts | NOT VERIFIED |
| The test that runs | the five gate checks of section 4.2 | `blueprint/plan/08-acceptance-criteria.md:100-104` | run from the repository root while this artifact was written | VERIFIED |
| The test that cannot | the delivery target — no `tests/delivery.rs`, no `delivery/` reader and no `DO-01` to `DO-03` case | `blueprint/plan/08-acceptance-criteria.md:189`; the own-target rule and this tree's absence at `blueprint/plan/16-master-test-strategy.md:134`; `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173-184` | absent, so a delivery case would be `NOT COMPARED` rather than `PASS` | NOT VERIFIED |
| The acceptance criterion | `AC-INC-1-05` — the gate record, with `AC-INC-1-01` to `AC-INC-1-04` as its four measurements | `blueprint/plan/08-acceptance-criteria.md:104` | met on this tree: the section exists, marks the increment `NOT STARTED`, names `APCD` and states a measured size of zero | VERIFIED |

The chain resolves at both ends: the requirement is artifact 05's, the criterion is artifact 08's, and every link between them is an identifier those two artifacts already hold. What it does not do is reach a compared case, and that is the gate's decision rather than a gap in the join.

### 4.2 The gate checks, re-run here

Each command was run from the repository root while this artifact was written, and each result is the command's own output.

| Check | Command | Result | Tag |
|---|---|---|---|
| `APCD` among file 442's cross-references | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0`: the definitions at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` run AB, AC, AD, AE, AF, AG, AH, AI, AJ, AM, AM1, APC, B, C, D, E, F, G, H, I, J, K, L, M, MAPP, MCH and ST, and none of `APCD`, `APCS` or `APCP` is among them | VERIFIED |
| `APCD` in the new-style index export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The field at node 23 piece 11 | `grep '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` and `sed -n '514968p' "Packages/VA FileMan/Globals/DD.zwr"` | eight nodes at `Packages/VA FileMan/Globals/DD.zwr:514835-514842`, the first of them `^DD(442,23,0)="LAST DIGIT OF FISCAL YEAR^CJ1…"`: these define field 23, a computed single-value field; node 23 itself is a storage node shared by many fields, and its piece 11 is field 442,48 `TYPE OF ORDER`, whose location piece `^23;11` and value set `D:DELIVERY ORDER;P:DETAILED PURCHASE CARD ORDER;S:SIMPLIFED PURCHASE CARD ORDER` are declared at `Packages/VA FileMan/Globals/DD.zwr:514968`, and which the `APC` index at `:514216` keys on through `$P($G(^PRC(442,DA,23)),U,11)` at `:514971` | VERIFIED |
| `APCD` in the file-442 data | `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` against `wc -l` on the same file | `0` of `5` lines, at `Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr:1-5` | VERIFIED |
| Where the name appears at all | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` alone, at `Packages/IFCAP/Routines/PRCHPAT.m:80`, the `APCD` arm of the index selection | VERIFIED |

Two source facts the checks rest on, read at their lines: the variant's screen is `$P($G(^(23)),U,11)="D"` at `Packages/IFCAP/Routines/PRCHRPT.m:11`, replacing the default screen at `:9`, and the `APCD` arm is reached only when `PRCHDELV` is set, which the option's entry action does at `Packages/Kernel/Globals/19+OPTION.zwr:81152`.

### 4.3 What the chain ends at, and what it does not claim

It ends at `AC-INC-1-05`, the gate record, and that criterion is met on this tree: `grep -c '^## Delivery order variant$' rust/ifcap-po-inquiry/SPEC.md` prints `1`, and the section it finds at `rust/ifcap-po-inquiry/SPEC.md:4100` states the five results, marks the increment `NOT STARTED`, names `APCD` as the cause and gives the increment's size as a measured zero. One difference between records is stated rather than smoothed over: artifact 08 records that criterion as `NOT RUN` at `blueprint/plan/08-acceptance-criteria.md:104`, because the section had not landed at that artifact's commit. The difference is one of time, not of state — the criterion was stated correctly for the tree artifact 08 saw, and it is met on the tree this artifact sees.

Three claims the chain does not make. It does not claim the increment is built: zero routines are touched and zero lines of M are newly covered, which is a measured zero and not a projection. It does not claim parity for the variant: with no recording of it, a delivery case would read `NOT COMPARED`, which is `DG-03`. And it does not treat the gate result as a failure of the plan: the gate is the request's own condition, met before any code existed, and the record is the increment's delivered form.

## 5 OPTION `1901` end to end — the ported option's chain

OPTION `1901` is the option the build has delivered, so its chain is the one that ends at a compared case, and it is the model every later ported option's chain follows.

### 5.1 The chain, link by link

| Link | Identifier, and what it resolves to | Where it is fixed | State on this tree | Tag |
|---|---|---|---|---|
| The requirement | `FR-1901-01` to `FR-1901-10` — ten input classes, five from the captures and five from the corpus classes | `blueprint/plan/05-functional-requirements.md:152-163` | `INFERRED`: the evidence is the recorded verdicts, not a run made here | INFERRED |
| The work package | `WP-IFCAP-PRCH` — the option's `OPTION` row inside the package's `PACKAGE` row | `blueprint/tools/plan/work.csv:69` and `:630`; `blueprint/plan/11-work-breakdown-structure.md:149` | placed once, in the package that also holds the increment | VERIFIED |
| The story | `ST-PRCH-1901` — the completed `T1` template, with its five tasks `Ta` to `Te` | `blueprint/plan/09-engineering-backlog.md:422` and `:621-625` | recorded as what delivery took, and the model for the ported stories that follow | VERIFIED |
| The test | the `equivalence` target — the twelve tests that print the case verdicts and write the report; `SC-1` is the same command over the whole suite | `blueprint/plan/16-master-test-strategy.md:205-213`; the command at `:215` | recorded as passing in the lanes that ran it, and not re-run here | INFERRED |
| The acceptance criterion | `AC-WP-IFCAP-PRCH` — class B, the package holding the ported option | `blueprint/plan/08-acceptance-criteria.md:168` | `NOT RUN` for the package, because one of its `193` options is ported and the other `192` are not; the ported option's own clauses of it are met | VERIFIED |

The criterion's state needs one sentence of care, because it is the point at which a package criterion and a requirement differ in scope. `AC-WP-IFCAP-PRCH` is a criterion on a package, so it reads `NOT RUN` while seventeen of the eighteen packages have no ported option at all and this one has one; the requirement `FR-1901-01` is a claim about one option, and it is satisfied by the option's own verdict. A reviewer who reads the criterion's `NOT RUN` as a failure of `FR-1901-01`'s chain would be reading a package's state as an option's.

### 5.2 The evidence the chain ends at

| Evidence | What it records | Where it is fixed | Tag |
|---|---|---|---|
| The five capture verdicts | `GC-01` at `rust/ifcap-po-inquiry/REPORT.md:2083`, `GC-02` at `:2090`, `GC-03` at `:2097`, `GC-04` at `:2104` and `GC-05` at `:2111`, each reading `- Verdict: PASS` | `rust/ifcap-po-inquiry/REPORT.md:2083-2111` | VERIFIED |
| The corpus counts | `200` `CP`, `13` `IN`, `13` `BOUNDARY` and `5` `CR` cases, the population these requirements are stated over | `rust/ifcap-po-inquiry/REPORT.md:2141-2144` | VERIFIED |
| The corpus verdict line | `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, one line and unique in the report | `rust/ifcap-po-inquiry/REPORT.md:2146` | VERIFIED |
| The store rule | the harness reports the store equal to its pre-call clone, which is the third element every requirement compares | `rust/ifcap-po-inquiry/REPORT.md:2076` | VERIFIED |
| The corpus's own rules | the class vocabulary, the verdict precedence and the three `NOT COMPARED` reasons the corpus rows are graded by | `blueprint/plan/16-master-test-strategy.md:185-201` | VERIFIED |

The chain therefore ends at a compared case, which is the strongest end it can have on this tree, and every one of its links is a file a reviewer can open. What it does not establish is acceptance: `rust/ifcap-po-inquiry/SPEC.md:4086` still reads `Not accepted.`, and no requirement in this file is stated as accepted.

## 6 The orphan check

A join is only as good as what sits on the other side of it, so the three things that can float free are listed here with the decision taken for each: a work package with no requirement, a test with no requirement, and a criterion with no requirement. An empty list is a result, and where the list is not empty the decision is stated rather than the item dropped.

### 6.1 Work packages with no requirement

Seventeen of the `18` `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638` carry no requirement: `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCD`, `WP-IFCAP-PRCE`, `WP-IFCAP-PRCF`, `WP-IFCAP-PRCG`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN`, `WP-IFCAP-PRCO`, `WP-IFCAP-PRCP`, `WP-IFCAP-PRCR`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCT` and `WP-IFCAP-PRCV`. Only `WP-IFCAP-PRCH` holds a requirement, because it holds both options the requirement set names.

The decision: none is assigned a requirement here, and the absence is a property of the population rather than a gap in this join. Artifact 05 states a requirement for one input class of one ported option and for nothing else (`blueprint/plan/05-functional-requirements.md:15` and `:80-84`), and no option in those seventeen packages is ported, so no case exists to state a requirement over. Each package is traced to the epic that carries it and to the criterion that would close it — its `AC-WP-IFCAP-<family>` row at `blueprint/plan/08-acceptance-criteria.md:159-176` — and it gains requirements when artifact 05 states them for the options it ports. Assigning one now would be this artifact inventing a requirement, which section 7 forbids.

### 6.2 Tests with no requirement

| Test or check | What it proves | Why it is not a requirement, and the decision | Tag |
|---|---|---|---|
| `tests/corpus.rs`, its eight tests | the corpus model and its generator: determinism, class conformance, world B's isolation and `corpus_gen --check` | it proves the corpus is what it claims rather than that the port matches it; it stays infrastructure, and `FR-CLASS-01`'s evidence depends on it without being stated over it | VERIFIED |
| `tests/bridge.rs`, `end_to_end_real_captures` | the five captures through the compare endpoint | assigned: it exercises `FR-1901-01` to `FR-1901-06` through the bridge, a second surface on the same requirements rather than a new requirement | VERIFIED |
| `tests/bridge.rs`, `static_paths_exact_match` and the other eighteen | the loopback server's endpoints, its served bytes and its refusals | not a requirement: no ported behaviour is compared, and the served front end is a demonstration surface the four exclusions leave unchanged | VERIFIED |
| `drain_discards_exactly_its_byte_budget` | the session model's output budget | not a requirement: the resource limit is `LM-2`, artifact 20 owns it as an outcome standard, and artifact 05 excludes a performance requirement beyond those limits (`blueprint/plan/05-functional-requirements.md:213`) | VERIFIED |
| the static searches `S1` and `S5` to `S9` | the crate's own safety and read-only audits | not a requirement, and assigned as evidence: they are how `FR-CLASS-03`'s second half is demonstrated (`blueprint/plan/16-master-test-strategy.md:164`) | VERIFIED |
| the seven document checks | that the document set is present and internally consistent | not a requirement: they grade documents rather than ported behaviour, and artifact 08 owns them as its `AC-DOC-` rows at `blueprint/plan/08-acceptance-criteria.md:215-221` | VERIFIED |

### 6.3 Criteria with no requirement

| Criterion | What it decides | Why it is not a requirement, and the decision | Tag |
|---|---|---|---|
| the seventeen `AC-WP-IFCAP-<family>` rows other than `AC-WP-IFCAP-PRCH` | that a package's options reproduce the original byte for byte, or are resolved from the register where no closure exists | they close the packages of section 6.1, which hold no requirement yet; the criterion is the package's and not this artifact's to restate | VERIFIED |
| `AC-INC-1-01` to `AC-INC-1-04` | the four gate measurements | assigned: they are the measurements of `AC-INC-1-05`, which closes the `FR-10270-` chain in section 4.1 | VERIFIED |
| `AC-INC-1-06` | the increment's size: zero lines of M, zero routines, `0` percent of IFCAP and of VistA | not a requirement: it is a scope statement, and [19 Defined scope of delivery](19-defined-scope-of-delivery.md) owns the scope it measures | VERIFIED |
| `SC-1`, `SC-9` to `SC-14` | existing behaviour unchanged, the scripts and commit order, lint and format, the final re-run, the run records, the measurable limits and the document gate | `SC-1` is assigned: it is the command that prints the verdicts `FR-1901-01` to `FR-1901-10` rest on. `SC-9` to `SC-14` are programme and document gates — no ported behaviour is compared — and stay infrastructure, with `SC-13`'s limits the same subject as the `LM-` rows below | VERIFIED |
| `LM-1` to `LM-4` | latency, resources, hostile input and compatibility | not requirements: artifact 20 carries them as the outcome standard for every later ported option, and artifact 05 excludes them from the requirement set by name | VERIFIED |
| `AC-DOC-01` to `AC-DOC-07` | the document set's own integrity | not requirements: no ported behaviour is compared, and artifact 08 owns them | VERIFIED |

### 6.4 The result, stated once

On the requirement side the orphan list is empty: every one of the `21` requirements has a complete chain, from its identifier in artifact 05 through a package, a backlog item, a test and a criterion, and section 3.2 shows the identifier set is identical in both files. On the other side the list is not empty, and each item in it is decided above rather than left out: seventeen work packages have no requirement because no option in them is ported and artifact 05 states requirements only over ported options; one test and one criterion are assigned to a requirement that already exists, `end_to_end_real_captures` to `FR-1901-01` to `FR-1901-06` and `SC-1` to the ten OPTION `1901` requirements; and the remainder are infrastructure, resource limits or document gates, which are named with the artifact that owns each. No item in the three lists is unassigned and unexplained.

## 7 The maintenance rule

The join holds only while one rule is kept, and it is the rule artifact 05 states as this artifact's obligation at `blueprint/plan/05-functional-requirements.md:241` and that AAP 0.6.3 fixes as this file's own review duty.

A change to a requirement identifier in artifact 05 without the matching row here is a defect, and the review of this artifact is what must catch it: the row is added in the same change that changes the identifier, not in a later one. A row here naming an identifier artifact 05 does not hold is a defect of this file, and its remedy is to remove the row or to raise the identifier there first. This artifact never introduces a requirement of its own: it adds no `FR-` identifier, retires none, renumbers none and rewords none, because a requirement that first appeared in a traceability matrix would have no owner and no evidence. And the five other columns follow the same rule in their own artifacts: a package is added to `blueprint/tools/plan/work.csv` and the artifact 11 table together, a story to artifact 09, a test to artifact 16 and a criterion to artifact 08, and this file follows each change in the commit that makes it.

Three consequences are worth stating because a later run will meet them. A requirement whose option is never ported keeps its row and its tag rather than disappearing, so the matrix stays a complete statement of what the migration owes. A requirement whose evidence moves — when the one missing definition, the file-442 `APCD` cross-reference, is supplied and the gate opens — has its tag changed here in the same change that changes it there, and its `FR-10270-` chain then extends past `AC-INC-1-05` to the delivery cases section 4.1 records as absent. And a row whose test or criterion is renamed upstream is corrected here rather than left to disagree, because an identifier that reaches this matrix in a different spelling is a broken join that no later artifact can detect on its own.

