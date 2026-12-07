# 06 Functional parity matrix (P3-11)

This artifact is the matrix the migration is graded against, one behaviour at a time. For every behaviour of the two options this plan touches it states what the Rust port must do with it — preserve it, change it or retire it — which catalogue rule defines it, which recorded case proves the disposition, what the comparison compares, and the basis of that claim.

It is a join, not a measurement. The rule identifiers are `blueprint/understand/07-business-rules-catalog.md`'s, the option records are the register's, the case identifiers are the ones committed under `rust/ifcap-po-inquiry/tests/golden/ifcap/`, and every verdict it quotes is one `rust/ifcap-po-inquiry/REPORT.md` already records. It states no requirement (`05-functional-requirements.md` states them), decides no design, sequences nothing, estimates nothing, prices nothing and accepts nothing.

## Purpose and scope

The unit of account is one row: one behaviour, one disposition, one identifier, one case. A behaviour here is one of three things, and each row says which fixes it — a decision of the IFCAP M code, which artifact 07 catalogues as a `BR-<NAMESPACE>-<NNN>` rule; a rule of the port's own session model, which the source contract fixes and which no IFCAP routine decides; or the option record's own handling of the flag that selects the delivery-order variant.

The population is bounded by the two options this plan touches. OPTION `1901` `PRCH DISPLAY PO` is the ported option, and every rule artifact 07 catalogues for the exercised closure of `EN3^PRCHRPT` gets a row for it — all `52` of them, the `42` in the `PRCH` namespace and the `10` in `PRCF`. OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` is Increment 1, and it gets a row for each rule its variant changes, plus the rule whose arm its screen makes unreachable. Section 4 carries the seven behaviours outside the catalogue, and sections 5 and 6 roll the whole set up and say what the evidence covers.

Out of scope, stated so that no reader takes a row for something larger. No row states a requirement, because `05-functional-requirements.md` owns the requirement set and this document pairs each of its identifiers with the case that judges it. No row is a plan for later IFCAP work: the rules of the rest of IFCAP that artifact 07 records without detailing, at `blueprint/understand/07-business-rules-catalog.md:263-287`, get no row, because no requirement of this migration covers them. No row is an acceptance, and none is a claim that the port is correct beyond the case it names.

## Sources read

Each source below was opened in this checkout while this artifact was written, at the line or row named.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The business-rules catalogue | `blueprint/understand/07-business-rules-catalog.md` | the identifiers `BR-PRCH-001` to `-042` at `blueprint/understand/07-business-rules-catalog.md:86-149` and `BR-PRCF-001` to `-010` at `:160-169`, the identifier scheme at `:56`, the port's per-rule coverage at `:200-227` and the rules no case reaches at `:233-258` | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | the port rules at `rust/ifcap-po-inquiry/SPEC.md:1051-1060`, the unexercised-branch rule at `:1119`, the branch inventory at `:1141-1252`, the coverage tally at `:1127-1131`, the scope statement at `:1266-1275`, the exit input at `:1277`, the parity corpus at `:1281-1299`, the corpus verdicts at `:1453-1471`, the source corrections and interface departures at `:1499-1536`, the acceptance record at `:4084-4086`, and the delivery-order gate record at `:4100-4199` | VERIFIED |
| The recorded verdicts | `rust/ifcap-po-inquiry/REPORT.md` | the five `- Verdict: PASS` lines at `rust/ifcap-po-inquiry/REPORT.md:2083`, `:2090`, `:2097`, `:2104` and `:2111`, the store check at `:2076`, the corpus class counts at `:2139-2144` and the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `:2146` | VERIFIED |
| The verdict vocabulary | `rust/ifcap-po-inquiry/tests/equivalence.rs` | `MATCH`, `MISMATCH`, `BOUNDARY` and `QUARANTINED` at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-626`, the class labels at `:639-644`, `VERDICT_COLUMNS` at `:647`, and the `NOT COMPARED` reasons at `:629-636` | VERIFIED |
| The five captures | `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01` to `GC-05` | the case identifiers `GC-01`, `GC-02`, `GC-03`, `GC-04` and `GC-05`, each a folder of seven capture files | VERIFIED |
| The corpus manifest | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` | the case identifiers and the final class of each of the `231` cases, counted here from the `class` column: `200` `CP`, `13` `IN`, `13` `BOUNDARY` and `5` `CR` | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `1901` at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` and OPTION `10270` at `:81148-81153`, with the exit action at `:81151` and the entry action at `:81152` | VERIFIED |
| The IFCAP source | `Packages/IFCAP/Routines/PRCHRPT.m`, `PRCHPAT.m`, `PRCHDP1.m`, `PRCHDP2.m` | the default screen at `Packages/IFCAP/Routines/PRCHRPT.m:9`, the `PRCHPC` and `PRCHDELV` screens at `:10-11`, the entries and the display loop at `:70-75`, the index selection and the station screen at `Packages/IFCAP/Routines/PRCHPAT.m:80-83`, the heading labels at `Packages/IFCAP/Routines/PRCHDP1.m:14-15`, the `BUYER`/`AGENT` label at `PRCHDP1.m:57`, and the `S`-order suppression at `Packages/IFCAP/Routines/PRCHDP2.m:45` | VERIFIED |
| The data dictionary | `Packages/VA FileMan/Globals/DD.zwr` | file 442's cross-reference list at `Packages/VA FileMan/Globals/DD.zwr:514205-514231`, the node-23 definition at `:514835-514842` and 442,48 TYPE OF ORDER at `:514968` | VERIFIED |
| The census and the plan's classification | `blueprint/understand/data/options.csv`, `blueprint/tools/plan/tiers.csv`, `blueprint/tools/plan/work.csv` | the census rows at `blueprint/understand/data/options.csv:95` and `:838`, the `T1` classification at `blueprint/tools/plan/tiers.csv:69` and `:489`, and work package `WP-IFCAP-PRCH` at `blueprint/tools/plan/work.csv:630` | VERIFIED |
| The session model | `rust/ifcap-po-inquiry/src/inquiry.rs`, `rust/ifcap-po-inquiry/src/golden.rs` | the unexercised-branch doc rule at `rust/ifcap-po-inquiry/src/inquiry.rs:13-20`, `inquire`'s immutable store at `:156`, `STUB_CONTEXT` at `:117`, the index comment at `:715-716`, `EXIT_INPUT` at `rust/ifcap-po-inquiry/src/golden.rs:89` and `validate_context` at `:516` | VERIFIED |
| The requirement set | `blueprint/plan/05-functional-requirements.md` | the identifiers `FR-1901-01` to `FR-10270-05` and `FR-CLASS-01` to `FR-CLASS-06` at `blueprint/plan/05-functional-requirements.md:100-113`, the form at `:78-84` and the three output elements at `:125-133` | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171-181` and the verdict table at `:195-202` | VERIFIED |
| The functional specification of the two options | `blueprint/understand/04-current-state-functional-specification.md` | the option entries at `blueprint/understand/04-current-state-functional-specification.md:1310` and `:1329`, and the access marker rule that makes both options `Writing` | VERIFIED |

## How produced

| Step | Method | Result | Tag |
|---|---|---|---|
| The rules read once each, from the catalogue | artifact 07's `PRCH` and `PRCF` tables read row by row, then its two coverage tables for each rule's marking | one row per identifier: `52` for OPTION `1901` and the variant's `6` in section 3, with no identifier skipped and none invented | VERIFIED |
| The disposition derived from the coverage marking, not chosen | a rule artifact 07 records as exercised and implemented becomes `preserve`; a rule it records as not exercised, not implemented becomes `retire`, which is the carry-over rule of `rust/ifcap-po-inquiry/SPEC.md:1119` | `26` `preserve` and `26` `retire` rows for OPTION `1901`; a rule that was neither is a defect and none was found | VERIFIED |
| Each row joined to its case from the catalogue's coverage column | the branch and `exercised by GC-0N` text of `blueprint/understand/07-business-rules-catalog.md:200-227`, never inferred from a routine's name | the case column of section 2.1, and the corpus widening stated in section 2.3 | VERIFIED |
| The variant's rows written from the gate record | the four `DO-` branch rows at `rust/ifcap-po-inquiry/SPEC.md:4138-4143`, the six gate checks at `:4123-4128` and the decision at `:4130` | the six rows of section 3, every one a planned case with the absence that stops it named | VERIFIED |
| The roll-up counted from the table as written | the rows of sections 2, 3 and 4 counted by disposition and by option, with the arithmetic on the line | section 5, which states each total once and reconciles it with the row IDs | VERIFIED |

## Assumptions

- The tags mean what artifact 05 fixes: `VERIFIED` is a behaviour fixed by a line of the tree read here, `INFERRED` is a disposition whose evidence is a verdict `REPORT.md` records, and `NOT VERIFIED` is a row no evidence in this tree can demonstrate (`blueprint/plan/05-functional-requirements.md:117-121`). — VERIFIED
- This document did not run the test suite: the package-wide gate is the boundary integration step's run, so every row whose proof is a recorded verdict is `INFERRED` rather than presented as this document's own measurement. — VERIFIED
- The `52` catalogued rules are the whole rule population for the two options, because artifact 07 bounds its catalogue to the exercised closure of `EN3^PRCHRPT` — five routines and `455` lines of M — and records the rest of IFCAP as not detailed (`blueprint/understand/07-business-rules-catalog.md:52`). — VERIFIED
- OPTION `10270`'s rows are written even though no case can prove any of them, because a planned row states what a port must do and the absence that stops it is a fact about the tree rather than a reason to leave the row unwritten. — VERIFIED
- The five captures are the whole recorded evidence for OPTION `1901`'s input classes; the corpus adds cases inside the same implemented branches and adds no branch of its own (`rust/ifcap-po-inquiry/SPEC.md:1283`). — VERIFIED
- A row names the case that judges the behaviour, not the function that implements it: where a behaviour's proof is a unit test rather than a capture, the row says so in its evidence column and is not counted as recorded evidence. — VERIFIED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level `PRCHRPT.m` and `PRCHPAT.m` were written for. The node-23 piece-11 field the screen reads does exist — field `442,48` `TYPE OF ORDER`, stored `^23;11` at `Packages/VA FileMan/Globals/DD.zwr:514968` — and the cross-reference's absence is what makes every `preserve` row of section 3 `NOT VERIFIED` and leaves the variant's input classes unbuildable (`rust/ifcap-po-inquiry/SPEC.md:4130`). — NOT VERIFIED
- Whether the process exit of the recording command completes the record in progress, which is the single `\n` every capture ends with: the port implements the rule and all five captures agree with it, and O-10 at `rust/ifcap-po-inquiry/SPEC.md:1551` records the question as the team's. The row that rests on it is `INFERRED` for that reason. — NOT VERIFIED
- Whether a later increment takes up the print, reprint and amendment entries of the same routines — `BR-PRCH-007`, `-008` and `-009`. None is ported, no case reaches one, and each is retired here; porting one would add a row rather than change a row below. — VERIFIED
- Which corpus state is current: `rust/ifcap-po-inquiry/REPORT.md:2146` records `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, an earlier count table in the same report records the pre-recording state, and `blueprint/plan/CASE.md:203` states the difference as two records of different rounds. This matrix reads the tree as it stands and tags its corpus-backed rows `INFERRED`. — INFERRED

## Missing

- `blueprint/plan/07-requirements-traceability-matrix.md`, `blueprint/plan/16-master-test-strategy.md` and `blueprint/plan/23-validation-and-acceptance-framework.md` are present in this tree at those paths, each delivered after this artifact was written. This document names them as the owners of what follows from its rows (section 6), quotes no row of theirs, and takes nothing else from them.
- The evidence OPTION `10270` would need does not exist and is not created here: no `tests/delivery.rs`, no fixture under `tests/fixtures/ifcap-delivery/`, no case under `tests/golden/ifcap/delivery/` and no `delivery/` reader (`rust/ifcap-po-inquiry/SPEC.md:4180`). Section 3 states each row's tag as a consequence rather than filling the gap.
- Nothing else is missing. Every path cited below was opened and every line number resolves to a non-empty line; no row rests on a file that was listed but not read.

## 1 The matrix: row form, dispositions and verdicts

### 1.1 The row form

One row carries the behaviour in one line, the identifier that defines it, the disposition, the case that proves it and the evidence form compared, and no row carries two behaviours. A row for a rule of the catalogue names the rule by its `BR-` identifier; a row for a behaviour outside the catalogue says what fixes it instead and cites the line. A row states one disposition and never a range of them: a rule with two arms whose arms differ gets one row per arm, and the arm is named in the behaviour.

### 1.2 The three dispositions, defined once

| Disposition | The definition this document uses | What fixes it in this tree | Tag |
|---|---|---|---|
| `preserve` | the Rust output must equal the original's for the input class: the same transcript bytes, the same return value, the same unchanged store | a rule artifact 07 records as exercised and implemented (`blueprint/understand/07-business-rules-catalog.md:200-227`), and the case that exercises it | VERIFIED |
| `change` | a documented, source-justified departure from the original's behaviour, stated in `rust/ifcap-po-inquiry/SPEC.md`'s "Source corrections and interface departures" (`:1499-1536`) | that section's own line for the departure, cited in the row, and not a preference of this document | VERIFIED |
| `retire` | the original's behaviour is not reproduced, because no case exercises it and the branch is not implemented: the session ends after the last prompt written and invents no output | the unexercised-branch rule at `rust/ifcap-po-inquiry/SPEC.md:1119` and the not-exercised marking at `blueprint/understand/07-business-rules-catalog.md:233-258` | VERIFIED |

Any row this document could not classify would be a defect rather than a `change`. Exactly two rows are `change`, both in section 4, and each cites the line of `rust/ifcap-po-inquiry/SPEC.md:1499-1536` that states the departure. A `retire` row is not deferred work: it is a decision that the branch is not implemented, and `rust/ifcap-po-inquiry/SPEC.md:1274` states the same thing from the scope statement's side.

### 1.3 The verdict vocabulary, quoted

The five verdicts are the crate's, defined at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647`, and this document adds none.

| Verdict | What decides it, as the harness writes it | A case without a usable recording | Tag |
|---|---|---|---|
| `MATCH` | the recorded transcript equals the Rust transcript byte for byte, with no normalisation applied to close a gap | not possible: such a case is `NOT COMPARED` | VERIFIED |
| `MISMATCH` | they differ; the first differing line is reported and the recording is never edited to agree | `NOT COMPARED` | VERIFIED |
| `BOUNDARY` | the case's class is `BOUNDARY`: it halts at a not-implemented branch, which is its expected outcome, and it stays outside equivalence | stays `BOUNDARY`, which is its corpus meaning | VERIFIED |
| `QUARANTINED` | the run summary marks a case that is otherwise usable; the verdict carries its review work and is not a pass | `NOT COMPARED` | VERIFIED |
| `NOT COMPARED` | no usable recording, or an integrity check fails: the default, and never a pass | always | VERIFIED |

The precedence that orders the five, and the statement that a `BOUNDARY` class wins over every integrity rule, are at `rust/ifcap-po-inquiry/SPEC.md:1465`. One consequence shapes every row below: a `BOUNDARY` case is not a failed `preserve` row, it is a case whose expected outcome is the retirement mechanism itself, and a case with no recording is not evidence that a disposition holds.

## 2 OPTION `1901` `PRCH DISPLAY PO`

The ported option: type `R`, no entry action, action `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`), classified `T1` at `blueprint/tools/plan/tiers.csv:69` and carried by work package `WP-IFCAP-PRCH`. Its `52` rows are the whole catalogue, and the two tables below divide them by the one thing that decides a disposition: whether a case reaches the rule.

### 2.1 The rules a case reaches: `preserve`

| Row | Option | Behaviour | Rule | Disposition | Recorded case(s) | Evidence form | Tag |
|---|---|---|---|---|---|---|---|
| PM-1901-01 | `1901` `PRCH DISPLAY PO` | the entry sets the site request string to `SP`, so no fiscal-year or quarter prompt is written | `BR-PRCH-001` | `preserve` | `GC-01` to `GC-05` | transcript bytes: the session moves from the station prompt to `P.O./REQ.NO.: ` with no date prompt between | INFERRED |
| PM-1901-02 | `1901` `PRCH DISPLAY PO` | the order lookup offers only orders whose method of processing is below 10 or equal to 25 | `BR-PRCH-002` | `preserve` | `GC-01` to `GC-05` | transcript bytes: the found order of `GC-01`, `GC-02` and `GC-05`, and the exhausted search of `GC-03` and `GC-04` | INFERRED |
| PM-1901-03 | `1901` `PRCH DISPLAY PO` | the order prompt is the literal `P.O./REQ.NO.: `, passed to the lookup as its prompt text | `BR-PRCH-005` | `preserve` | `GC-01` to `GC-05` | transcript bytes: the prompt bytes at each iteration | INFERRED |
| PM-1901-04 | `1901` `PRCH DISPLAY PO` | a selected order whose method of processing is 8 makes page one label the record a requisition | `BR-PRCH-006` | `preserve` | `GC-01` to `GC-05` | transcript bytes: the heading label of the displayed order | INFERRED |
| PM-1901-05 | `1901` `PRCH DISPLAY PO` | an order whose supply status order is below 10 is announced with a bell and ` >>> Status makes this record non-specifiable here.` before the display runs in full | `BR-PRCH-010` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the warning line, or its absence when the status does not fire it | INFERRED |
| PM-1901-06 | `1901` `PRCH DISPLAY PO` | after a display the session kills its own locals and returns to the order prompt, so one session serves any number of orders | `BR-PRCH-011` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the re-issued `P.O./REQ.NO.: ` after the second pause | INFERRED |
| PM-1901-07 | `1901` `PRCH DISPLAY PO` | the lookup's index is `C` when neither `PRCHPC` nor `PRCHDELV` is defined | `BR-PRCH-021`, the `C` arm | `preserve` | `GC-01` to `GC-05` | transcript bytes: the found order and the exhausted search that follow the same prompt | INFERRED |
| PM-1901-08 | `1901` `PRCH DISPLAY PO` | the lookup offers only orders whose station part equals the site, with any further screen the caller passes appended to that test | `BR-PRCH-022` | `preserve` | `GC-01` to `GC-05` | transcript bytes | INFERRED |
| PM-1901-09 | `1901` `PRCH DISPLAY PO` | a selection sets the selected IEN in both `PRCHPO` and `DA` and sets `X` to the order's supply status name, with a status order of `0` replaced by the empty string | `BR-PRCH-023` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the status name beside the heading | INFERRED |
| PM-1901-10 | `1901` `PRCH DISPLAY PO` | the station a display is printed for is the part of the order number before its hyphen | `BR-PRCH-024` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the site-dependent rows of page one | INFERRED |
| PM-1901-11 | `1901` `PRCH DISPLAY PO` | the facility whose site parameters supply the ship-to and address rows is the substation at node 23 piece 7 when that field is set, and the order number's station part otherwise | `BR-PRCH-025` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the address rows | INFERRED |
| PM-1901-12 | `1901` `PRCH DISPLAY PO` | the ship-to address is the site's receiving location unless the order's method of processing is 4 or field 5.3 names a direct-delivery patient | `BR-PRCH-026` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes | INFERRED |
| PM-1901-13 | `1901` `PRCH DISPLAY PO` | a direct-delivery order takes its ship-to address from the patient address of file 440.2, with the first piece replaced by the first 21 characters of the patient name | `BR-PRCH-027` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes | INFERRED |
| PM-1901-14 | `1901` `PRCH DISPLAY PO` | the record's heading follows 442,48 TYPE OF ORDER: `P` and `S` as `PC ORDER: `, `D` as `DELIVER ORDER: `, a requisition flag as `REQUISITION: `, anything else as `PURCHASE ORDER: ` | `BR-PRCH-028` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the heading line | INFERRED |
| PM-1901-15 | `1901` `PRCH DISPLAY PO` | the status name beside the heading is cut to its first 34 characters and printed only when the order's status entry is above zero | `BR-PRCH-029` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes | INFERRED |
| PM-1901-16 | `1901` `PRCH DISPLAY PO` | a vendor whose name is `SIMPLIFIED` is shown under the free-text vendor name of 442 field 64 when that field is set | `BR-PRCH-030` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the vendor rows | INFERRED |
| PM-1901-17 | `1901` `PRCH DISPLAY PO` | the name beside the order's type row is labelled `BUYER` when node 23 piece 11 carries a value and `AGENT` when it does not | `BR-PRCH-033` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the label and the name that follows it | INFERRED |
| PM-1901-18 | `1901` `PRCH DISPLAY PO` | the number printed against an item is piece 1 of the item's zero node, the line-item number, and not the item's IEN | `BR-PRCH-035` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the item number column | INFERRED |
| PM-1901-19 | `1901` `PRCH DISPLAY PO` | the estimated shipping and handling line is written only when the order's field 13 is above zero | `BR-PRCH-036` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the line, or its absence | INFERRED |
| PM-1901-20 | `1901` `PRCH DISPLAY PO` | for an order whose node 23 piece 11 is `S` the item number, quantity, unit and cost columns are suppressed and only the description is printed; every other type prints the full row | `BR-PRCH-040`, the arm other than `S`; the `S` arm is retired in section 3 | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the full item row | INFERRED |
| PM-1901-21 | `1901` `PRCH DISPLAY PO` | the FMS line number is printed only for an item whose subaccount has a node 22 entry and whose order holds no value at node 23 piece 8 | `BR-PRCH-041` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the FMS line column | INFERRED |
| PM-1901-22 | `1901` `PRCH DISPLAY PO` | a description line holding the pipe character followed by ` IN ` sets a flag that changes the word-wrap separator for the whole item | `BR-PRCH-042` | `preserve` | `GC-01`, `GC-02`, `GC-05` | transcript bytes: the wrapped description | INFERRED |
| PM-1901-23 | `1901` `PRCH DISPLAY PO` | the site context is built only for a signed-on user: a `DUZ` that is not a positive number leaves `%` at zero and the routine quits without a station | `BR-PRCF-001` | `preserve` | `GC-01` to `GC-05` | transcript bytes: no session ends for want of an identity | INFERRED |
| PM-1901-24 | `1901` `PRCH DISPLAY PO` | the default station is the one flagged primary in the `AC` index of file 411, and the lowest station IEN when none is flagged; the port reports it as the fixed constant `500` of the recorded context | `BR-PRCF-004` | `preserve` | `GC-01` to `GC-05` | transcript bytes: `Select STATION NUMBER ('^' TO EXIT): 500// ` and the echo `      CAMP MASTER` | INFERRED |
| PM-1901-25 | `1901` `PRCH DISPLAY PO` | the fiscal year and quarter are derived from today's date, October to December belonging to the next fiscal year's first quarter, and the value reaches no output on this path | `BR-PRCF-005` | `preserve` | `GC-01` to `GC-05` | transcript bytes: no bytes, and that absence is the compared result | INFERRED |
| PM-1901-26 | `1901` `PRCH DISPLAY PO` | the station prompt offers only entries whose IEN is below `1000000`, so a substation with a larger number is not selectable as a station | `BR-PRCF-006` | `preserve` | `GC-01` to `GC-05` | transcript bytes: the accepted default at the station prompt | INFERRED |

### 2.2 The rules no case reaches: `retire`

Every row below is a rule artifact 07 records as not exercised and not implemented (`blueprint/understand/07-business-rules-catalog.md:233-258`). No capture, recording or case reaches its branch, so no comparison exists for it and the disposition follows from `rust/ifcap-po-inquiry/SPEC.md:1119` rather than from a judgement: a session that reaches one of these branches ends after the last prompt it wrote and invents no output. The case column says `none` for that reason, and the evidence column states what the compared result would be, which is the absence of any bytes the branch would have written.

| Row | Option | Behaviour | Rule | Disposition | Recorded case(s) | Evidence form | Tag |
|---|---|---|---|---|---|---|---|
| PM-1901-27 | `1901` `PRCH DISPLAY PO` | when `PRCHPC` is defined the lookup offers only orders whose method of processing is 25, replacing the default screen | `BR-PRCH-003` | `retire` | none | no transcript for the branch; the session would end after the last prompt written | VERIFIED |
| PM-1901-28 | `1901` `PRCH DISPLAY PO` | when `PRCHDELV` is defined the lookup offers only orders whose node 23 piece 11 is `D`, replacing the default screen | `BR-PRCH-004` | `retire` | none | no transcript for the branch; the variant that sets the flag has its own row, `PM-10270-01` | VERIFIED |
| PM-1901-29 | `1901` `PRCH DISPLAY PO` | the reprint entry `EN0` refuses an order whose supply status order is below 10 unless `PRCHPC` is defined, writing a bell, ` ??  Incorrect Status for this option` and re-prompting | `BR-PRCH-007` | `retire` | none | no transcript for the branch; no case enters `EN0` | VERIFIED |
| PM-1901-30 | `1901` `PRCH DISPLAY PO` | the fiscal-year reprint `EN1` asks for confirmation before reprinting an order whose status order is not 10, 28 or 33 | `BR-PRCH-008` | `retire` | none | no transcript for the branch; no case enters `EN1` | VERIFIED |
| PM-1901-31 | `1901` `PRCH DISPLAY PO` | the amendment reprint `EN2` accepts only an amendment number that exists at the order's node 6 `B` index and answers a `?` with the numbers that do exist | `BR-PRCH-009` | `retire` | none | no transcript for the branch; no case enters `EN2` | VERIFIED |
| PM-1901-32 | `1901` `PRCH DISPLAY PO` | a queued task that runs with no signed-on user takes `DUZ` `.5`, the POSTMASTER entry, as its user before it prints | `BR-PRCH-012` | `retire` | none | no transcript for the branch; no case runs the queued entry | VERIFIED |
| PM-1901-33 | `1901` `PRCH DISPLAY PO` | creating a new order proceeds only when a station is defined, a user is signed on, the caller supplies an order type and that type exists in the method-of-processing file | `BR-PRCH-013` | `retire` | none | no transcript for the branch; no case enters the create path | VERIFIED |
| PM-1901-34 | `1901` `PRCH DISPLAY PO` | the caller's supply status is forced to a number, so only a numeric status narrows the new-order search | `BR-PRCH-014` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-35 | `1901` `PRCH DISPLAY PO` | the new-order lookup offers only cost centres that belong to the station and whose supply status piece equals the caller's status | `BR-PRCH-015` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-36 | `1901` `PRCH DISPLAY PO` | a six-character alphanumeric answer is accepted as a common numbering series only when the series, or its two-character stem, exists in the numbering-series file | `BR-PRCH-016` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-37 | `1901` `PRCH DISPLAY PO` | the composed order number `station-series` is refused when the `B` index already holds it | `BR-PRCH-017` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-38 | `1901` `PRCH DISPLAY PO` | a new order records its method of processing in node 0 piece 2, its creating user with the creation moment in node 12 pieces 4 and 5, and files itself under the method in the `F` index | `BR-PRCH-018` | `retire` | none | no transcript for the branch, and no store write: the port has no write path (`rust/ifcap-po-inquiry/SPEC.md:1272`) | VERIFIED |
| PM-1901-39 | `1901` `PRCH DISPLAY PO` | the next-number counter of a common numbering series is locked for `DILOCKTM` seconds, and a caller who cannot take the lock is told the series is being edited | `BR-PRCH-019` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-40 | `1901` `PRCH DISPLAY PO` | the counter is advanced only up to the series' upper bound; past it the lock is released and a message names the series | `BR-PRCH-020` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-41 | `1901` `PRCH DISPLAY PO` | the EDI block is written only for a vendor marked as an EDI vendor when 442 field 116 is not `n`, naming the emergency order type when one is recorded and marking the order ` DO NOT MAIL` | `BR-PRCH-031` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-42 | `1901` `PRCH DISPLAY PO` | the prosthetics block is written only when 442 field 65 INTERFACE PACKAGE PREFIX is `RMPR` | `BR-PRCH-032` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-43 | `1901` `PRCH DISPLAY PO` | an answer containing `^` at the halt prompt abandons the remainder of the display and passes to the delivery and receipt stage | `BR-PRCH-034` | `retire` | none: `GC-01`, `GC-02` and `GC-05` answer that prompt with a return, and no case answers `^` | no transcript for the branch; the session would end after the last prompt written | VERIFIED |
| PM-1901-44 | `1901` `PRCH DISPLAY PO` | administrative certifications are printed only when the order holds a node 15, and the word-processing scratch globals are killed once printed | `BR-PRCH-037` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-45 | `1901` `PRCH DISPLAY PO` | a 2237 reference number is printed only for the entries that exist in the 2237 file, so a reference the file does not contain prints nothing | `BR-PRCH-038` | `retire` | none | no transcript for the branch | VERIFIED |
| PM-1901-46 | `1901` `PRCH DISPLAY PO` | when five more lines would pass the page length, the item page asks `ENTER '^' TO HALT: ` and reprints its column header before continuing | `BR-PRCH-039` | `retire` | none: no capture shows a paging pause after the first, which is what `rust/ifcap-po-inquiry/SPEC.md:1508` records | no transcript for the branch; the session would end after the last prompt written | VERIFIED |
| PM-1901-47 | `1901` `PRCH DISPLAY PO` | with no site parameter header the routine writes `SITE PARAMETERS HAVE NOT YET BEEN ESTABLISHED, NO FURTHER PROCESSING CAN OCCUR` and quits | `BR-PRCF-002` | `retire` | none | no transcript for the branch, because the stub fixes the snapshot's site file | VERIFIED |
| PM-1901-48 | `1901` `PRCH DISPLAY PO` | a site parameter header whose entry count is below one writes `NO ENTRIES FOUND IN SITE PARAMETER FILE` and quits | `BR-PRCF-003` | `retire` | none | no transcript for the branch, for the same reason | VERIFIED |
| PM-1901-49 | `1901` `PRCH DISPLAY PO` | a fiscal quarter answer is accepted only when it is one of `1` to `4`, and anything else writes `Enter a number between 1 and 4 ONLY.` and repeats the prompt | `BR-PRCF-007` | `retire` | none | no transcript for the branch, which the request string `SP` makes unreachable | VERIFIED |
| PM-1901-50 | `1901` `PRCH DISPLAY PO` | the station's parameter record is copied into `PRC("PARAM")` once the station is chosen, and that copy is what the print entries test before they run | `BR-PRCF-008` | `retire` | none | no transcript for the branch; its only reader is the `EN0` entry of `PM-1901-29` | VERIFIED |
| PM-1901-51 | `1901` `PRCH DISPLAY PO` | a user with no entry in the NEW PERSON file is refused with `YOU ARE NOT IN THE 'NEW PERSON' FILE.  CONTACT YOUR SITE MANAGER` | `BR-PRCF-009` | `retire` | none | no transcript for the branch; the recorded context holds a user that exists | VERIFIED |
| PM-1901-52 | `1901` `PRCH DISPLAY PO` | the input transform for PRIMARY STATION asks first whether to replace the station already flagged primary and then whether to make this station primary, clearing the previous flag before setting the new one | `BR-PRCF-010` | `retire` | none | no transcript for the branch, and no store write: a FileMan edit is not a session of the display | VERIFIED |

### 2.3 The recorded evidence behind section 2.1

Five things about the evidence, stated once rather than repeated in twenty-six rows.

The five captures are the primary evidence and each one's verdict is `PASS` with no normalisation rule: `GC-01` at `rust/ifcap-po-inquiry/REPORT.md:2083`, `GC-02` at `:2090`, `GC-03` at `:2097`, `GC-04` at `:2104` and `GC-05` at `:2111`. The `- Verdict: PASS` line is the whole of what a capture proves, and this document did not re-run the suite that wrote it.

The corpus widens the same branches over generated data and adds none. Its `231` cases carry the final classes `200` `CP`, `13` `IN`, `13` `BOUNDARY` and `5` `CR`, counted at `rust/ifcap-po-inquiry/REPORT.md:2141-2144`, and the in-scope count reads `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` at `:2146`. The five `CR` cases are the `GC` sequences replayed on world B (`rust/ifcap-po-inquiry/SPEC.md:1297`), so `CR-01`, `CR-02`, `CR-03`, `CR-04` and `CR-05` are the same input classes as `GC-01` to `GC-05` on a second store, and the `200` `CP` cases, `CP-001` to `CP-200`, exercise the display rules of section 2.1 — the page-one and item-page rows `PM-1901-10` to `PM-1901-22` among them — across generated orders, quantities, amounts and descriptions (`rust/ifcap-po-inquiry/SPEC.md:1295`). Every `preserve` row above therefore has recorded evidence in both worlds; the rows cite the capture, and the corpus is the widening stated here rather than repeated per row.

The `13` `BOUNDARY` cases are the retirement mechanism's own evidence, and they halt at thirteen different not-implemented branches: each case's `expected_branch` in `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` names its own, from `PO-09.b2` in `CE-26` to `PO-25.b1` in `CE-25`, and `CE-04`, `CE-06` and `CE-08` were moved from `IN` to `BOUNDARY` for halting at `PO-09.b11` (`rust/ifcap-po-inquiry/SPEC.md:1495`). Two of the thirteen land on branches this matrix retires by name: `CE-25` halts at the halt prompt's `^` answer, which is `PM-1901-43`, and `CE-22` halts at the station prompt's `^`, which `PM-SESS-04` records as unimplemented. `BOUNDARY` is the expected outcome rather than a failure, and those cases prove that a `retire` row's session ends after the last prompt written; they do not make a retired branch implemented.

Two boundaries on the table. No row claims a rule's behaviour beyond the arm the capture reaches: `PM-1901-07` covers the `C` arm of `BR-PRCH-021` and the `APCS`, `APCP` and `APCD` arms are retired for this option, and `PM-1901-20` covers the arm other than `S` while its `S` arm is retired in section 3. And no row claims the port correct: the acceptance record still reads `Not accepted.` at `rust/ifcap-po-inquiry/SPEC.md:4084-4086`, and acceptance is a separate, deliberate act.

## 3 OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`

Increment 1: type `R`, exit action `K PRCHDELV`, entry action `S PRCHDELV=1`, action `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`), classified `T1` at `blueprint/tools/plan/tiers.csv:489` and carried, like OPTION `1901`, by `WP-IFCAP-PRCH`.

### 3.1 What the variant changes, and what it leaves alone

| Element | Value | Source | Tag |
|---|---|---|---|
| The flag | set to `1` before the option's action runs and killed by the exit action | `Packages/Kernel/Globals/19+OPTION.zwr:81151-81152` | VERIFIED |
| The lookup screen | with `PRCHDELV` set, `S PRCHP("S")="$P($G(^(23)),U,11)=""D"""` replaces the default screen at `Packages/IFCAP/Routines/PRCHRPT.m:9` | `Packages/IFCAP/Routines/PRCHRPT.m:11` | VERIFIED |
| The lookup index | the `PRCHDELV` arm of the index selection takes `APCD` in place of `C` | `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |
| The display | unchanged: the same `EN3^PRCHRPT` entry, the same page-one and item-page routines | `rust/ifcap-po-inquiry/SPEC.md:4115` | VERIFIED |

The variant is one screen and one index on the display path the port already implements, which is why its rows below are six and not fifty-two: the other `46` rules keep the disposition section 2 gives them, because the variant replaces neither the display, nor the prompt, nor the status rules, nor the site context. The six that need their own row are the ones whose arm the variant changes or rules out, and where a rule differs only in one arm the row names the arm.

### 3.2 The variant's rows

Every `preserve` row here is a planned case: a case that would prove it is named and does not exist, because no recording of the option can be made on this tree. The reason is the same for all four and is stated once in section 3.3.

| Row | Option | Behaviour | Rule | Disposition | Recorded case(s) | Evidence form | Tag |
|---|---|---|---|---|---|---|---|
| PM-10270-01 | `10270` `PRCH DISPLAY DELIVERY ORDER` | with `PRCHDELV` set the lookup offers only orders whose node 23 piece 11 is `D`, in place of the default screen | `BR-PRCH-004` | `preserve` | planned: `DO-02`, the case that would show the screen admitting a delivery order and refusing an order that is not one; not recorded | planned transcript bytes, return value, unchanged store | NOT VERIFIED |
| PM-10270-02 | `10270` `PRCH DISPLAY DELIVERY ORDER` | the lookup's index is `APCD` when `PRCHDELV` is defined, in place of `C` | `BR-PRCH-021`, the `APCD` arm | `preserve` | planned: `DO-03`, the case that would look an order up through the delivery-order index; not recorded | planned transcript bytes, return value, unchanged store | NOT VERIFIED |
| PM-10270-03 | `10270` `PRCH DISPLAY DELIVERY ORDER` | the heading of a delivery order, whose node 23 piece 11 is `D`, reads `DELIVER ORDER: ` | `BR-PRCH-028`, the `D` arm | `preserve` | planned: `DO-01`, the full display of a delivery order; not recorded | planned transcript bytes | NOT VERIFIED |
| PM-10270-04 | `10270` `PRCH DISPLAY DELIVERY ORDER` | the name beside the order's type row is labelled `BUYER` when node 23 piece 11 carries a value, which every order the variant admits does | `BR-PRCH-033` | `preserve` | planned: `DO-01` and `DO-02`; not recorded | planned transcript bytes: the label and the name after it | NOT VERIFIED |
| PM-10270-05 | `10270` `PRCH DISPLAY DELIVERY ORDER` | the item row's suppression for an order whose node 23 piece 11 is `S` cannot arise in a delivery session, because the variant's screen admits only `D` | `BR-PRCH-040`, the `S` arm | `retire` | none, and none is possible for this option | no transcript for the arm; were it reached, the session would end after the last prompt written | INFERRED |
| PM-10270-06 | `10270` `PRCH DISPLAY DELIVERY ORDER` | the `PRCHPC` arm of the index selection and the `PRCHPC` screen never apply, because the option's entry action sets `PRCHDELV` and no `PRCHPC` | `BR-PRCH-003` | `retire` | none | no transcript for the arm | VERIFIED |

Two of the six are not `NOT VERIFIED`, and the difference is what each rests on. `PM-10270-05` is an inference from two lines read here — the screen at `Packages/IFCAP/Routines/PRCHRPT.m:11` admits only `D`, and the suppression fires only for `S` at `Packages/IFCAP/Routines/PRCHDP2.m:45` — so nothing about it depends on the missing definition. `PM-10270-06` rests on the option record alone at `Packages/Kernel/Globals/19+OPTION.zwr:81151-81152`.

### 3.3 Why no case can be recorded

The gate does not pass on this tree, and the record is `rust/ifcap-po-inquiry/SPEC.md`'s "Delivery order variant" section. Its six checks are repeatable by a reader, and none of them finds the `APCD` cross-reference the variant needs.

| Check | Result | Consequence for the rows above | Tag |
|---|---|---|---|
| `APCD` among file 442's cross-reference definitions in `Packages/VA FileMan/Globals/DD.zwr` | `0`: the list at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` runs `AB` to `ST` and holds no `APCD` | `PM-10270-02` cannot be built, because the index it selects does not exist | VERIFIED |
| `APCD` in the new-style index export `Packages/VA FileMan/Globals/0.11+INDEX.zwr` | `0` | the same | VERIFIED |
| the field at node 23 piece 11 in `Packages/VA FileMan/Globals/DD.zwr` | eight nodes at `:514835-514842` whose zero node is `LAST DIGIT OF FISCAL YEAR`, type `CJ1`, a computed single-value field; piece 11 of node 23 is where field `442,48` `TYPE OF ORDER` is stored, `^DD(442,48,0)="TYPE OF ORDER^S^D:DELIVERY ORDER;P:DETAILED PURCHASE CARD ORDER;S:SIMPLIFED PURCHASE CARD ORDER;^23;11^Q"` at `Packages/VA FileMan/Globals/DD.zwr:514968`, with the `APC` index on that field at `Packages/VA FileMan/Globals/DD.zwr:514216` and its MUMPS cross-reference keyed on `$P($G(^PRC(442,DA,23)),U,11)` at `Packages/VA FileMan/Globals/DD.zwr:514971` | `PM-10270-01`'s field is defined; the row stays planned because a case that would record it cannot be made, which is the recording `DG-03` records as missing | VERIFIED |
| `APCD` in the file-442 data export | `0` of the export's five lines | no order in the export was indexed by the variant's index | VERIFIED |
| where the name occurs in `Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` alone, at the line of `PM-10270-02` | the index is named by the routine and defined nowhere in the export | VERIFIED |

The screen is a different matter from the index and the two must not be confused: 442,48 TYPE OF ORDER exists, with the stored value set `D:DELIVERY ORDER;` at `Packages/VA FileMan/Globals/DD.zwr:514968`, so the screen's field is established while the index is not (`blueprint/understand/07-business-rules-catalog.md:194`). That is why `PM-10270-01` and `PM-10270-02` are separate rows with separate causes, and why neither can be proven by reading a single definition.

Producing the evidence would mean inventing it. The fixture under `tests/fixtures/ifcap-delivery/` would have to carry `APCD` nodes built as the missing definition prescribes, and the expected transcripts would have to be derived by hand from that definition and committed before any code. On this tree neither derivation has a source, and deriving one from the port would make a Rust-side guess the source of truth for the original and an expected value depend on the port — the two things the parity invariants forbid (`rust/ifcap-po-inquiry/SPEC.md:4132`). So the four `preserve` rows stay planned, and the increment is `NOT STARTED` in `blueprint/plan/STATUS.md` with its log entry.

What would change each tag is fixed, so a later run does not have to reconstruct it: add the file-442 `APCD` cross-reference for the patch level the routines were written for under `Packages/` — the node-23 piece-11 field it is added beside is already there, field `442,48` at `Packages/VA FileMan/Globals/DD.zwr:514968` — re-run the gate, derive the fixture and the expected transcripts by hand, record `DO-01` to `DO-03` on the team's host, and then build the increment. `blueprint/plan/DEGRADATION-LOG.md` holds the restore step, and until every step of it exists a delivery case is `NOT COMPARED` and never `PASS`.

## 4 Behaviours outside the catalogue

Artifact 07 catalogues rules of the IFCAP routines, and seven behaviours this matrix has to dispose of are not among them: the identity a session runs under, the fact that the store is only read, the original's own non-business writes, the exit input, the bound on one session's output, the newline the process exit writes, and the delivery option's handling of its flag. Each is a behaviour a case observes or a line of the tree fixes, so each gets a row, and none carries a `BR-` identifier because none is a rule of the M code the catalogue covers. Every row of sections 2 and 3 carries one.

| Row | Option | Behaviour | What fixes it | Disposition | Recorded case(s) | Evidence form | Tag |
|---|---|---|---|---|---|---|---|
| PM-SESS-01 | every ported option | no caller supplies an identity: every session runs under the fixed context `DUZ` `.5`, `IOF` `#`, `IOSL` `60` and `STATION` `500`, and a capture whose recorded context differs anywhere is rejected rather than compared | `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117` and `validate_context` at `rust/ifcap-po-inquiry/src/golden.rs:516` | `preserve` | `GC-01` to `GC-05`, each `meta.txt` recording the same context | transcript bytes; a capture under a different context produces no comparison at all | VERIFIED |
| PM-SESS-02 | every ported option | the store is only read: a session's store after equals its store before | `inquire` takes `&Store` at `rust/ifcap-po-inquiry/src/inquiry.rs:156`, and the read-only statement at `rust/ifcap-po-inquiry/SPEC.md:1272` | `preserve` | `GC-01` to `GC-05`, whose `db-before.zwr` and `db-after.zwr` are byte-identical | store unchanged: `store equal to its pre-call clone: PASS` at `rust/ifcap-po-inquiry/REPORT.md:2076` | INFERRED |
| PM-SESS-03 | every ported option | the original's own non-business writes are not reproduced: the lookup's `^DISV` entry, the device handler's scratch under `^XUTL`, the DEVICE file's open count, and the word-wrap and delivery scratch under `^UTILITY` and `^TMP` | `rust/ifcap-po-inquiry/SPEC.md:1272`, with the `^XUTL` scratch at `:1516` | `change` | none: no capture compares those globals, and the capture export leaves `^XUTL` out of `db-before.zwr` and `db-after.zwr` (`rust/ifcap-po-inquiry/SPEC.md:1516`) | store unchanged; the compared elements are the transcript and the return value only | VERIFIED |
| PM-SESS-04 | every ported option | `^` at an order prompt ends the lookup and then the session after the last prompt written, and at the station prompt `^` is the unimplemented branch `PO-05.b2`, so every case answers the station prompt with an empty line | the exit input at `rust/ifcap-po-inquiry/SPEC.md:1277` and `EXIT_INPUT` at `rust/ifcap-po-inquiry/src/golden.rs:89` | `preserve` | `GC-01` to `GC-05`, each ending `^` | transcript bytes, each ending at the final `P.O./REQ.NO.: `; the zero-byte return value | INFERRED |
| PM-SESS-05 | every ported option | one session's transcript is bounded at `SESSION_OUTPUT_LIMIT`, `1048576` bytes: a session whose output would pass the bound ends after the last prompt written before that write, with no process-exit newline | `rust/ifcap-po-inquiry/SPEC.md:1525`, conflict K15 and open item O-11 | `change` | none: every capture is far below the bound, the five transcripts running from `101` to `1852` bytes (`rust/ifcap-po-inquiry/SPEC.md:1551`) | transcript bytes: unchanged for every session under the bound, and every case is under it | VERIFIED |
| PM-SESS-06 | every ported option | after a normal completion the session appends one line feed when `$X>0`, and a session cut at an exhausted input or an unimplemented branch gets none | the port rule at `rust/ifcap-po-inquiry/SPEC.md:1055` and open item O-10 at `:1551` | `preserve` | `GC-01` to `GC-05` | transcript bytes: the final prompt followed by exactly one line feed | INFERRED |
| PM-SESS-07 | `10270` | the option's entry action sets `PRCHDELV` before the session and its exit action kills it, so no state of the variant carries into a later session | `Packages/Kernel/Globals/19+OPTION.zwr:81151-81152` | `preserve` | planned: `DO-01` to `DO-03`; not recorded | planned: the unchanged store, and the absence of any delivered state in a later session | NOT VERIFIED |

The two `change` rows are the two departures this migration makes from the original's behaviour, and both are documented rather than implied. `PM-SESS-03` is the read-only decision of `rust/ifcap-po-inquiry/SPEC.md:1272`, which names each global the original writes and states that the port does not reproduce them. `PM-SESS-05` is the resource bound of `:1525`, which states the size, the cut, and the requirement that every session under the bound write the same bytes as without it. Nothing else in the matrix departs from the original: every other row either preserves a behaviour a case observes or retires a branch no case reaches.

## 5 The roll-up

Every count below is derived from the rows of sections 2 to 4 and from nothing else. The arithmetic is on the line, so a reader can recount it from the tables.

| Disposition | OPTION `1901` (section 2) | OPTION `10270` (section 3) | Outside the catalogue (section 4) | Total |
|---|---|---|---|---|
| `preserve` | 26 | 4 | 5 | 35 |
| `change` | 0 | 0 | 2 | 2 |
| `retire` | 26 | 2 | 0 | 28 |
| Total | 52 | 6 | 7 | 65 |

The column totals are the row counts themselves: section 2.1 carries `PM-1901-01` to `PM-1901-26`, section 2.2 carries `PM-1901-27` to `PM-1901-52`, section 3.2 carries `PM-10270-01` to `PM-10270-06`, and section 4 carries `PM-SESS-01` to `PM-SESS-07`. The disposition totals follow row by row: `preserve` is 26 + 4 + 5 = 35, `change` is 0 + 0 + 2 = 2, `retire` is 26 + 2 + 0 = 28, and 35 + 2 + 28 = 65, which is the same 52 + 6 + 7.

By the option a row names, the counts are: rows naming `1901` = 52; rows naming `10270` = 6 of section 3 plus `PM-SESS-07` = 7; rows naming every ported option = 6, which are `PM-SESS-01` to `PM-SESS-06`; and 52 + 7 + 6 = 65.

By identifier the matrix is closed. All `52` catalogue identifiers appear at least once — the `42` `BR-PRCH` rules and the `10` `BR-PRCF` rules — and `6` of them carry a second row, rather than a second mention, because the variant has its own row for an arm section 2 disposes of: `BR-PRCH-003`, `BR-PRCH-004`, `BR-PRCH-021`, `BR-PRCH-028`, `BR-PRCH-033` and `BR-PRCH-040`. That makes 52 + 6 = 58 rule-keyed row instances, and with the `7` rows of section 4 the matrix holds `65`. No identifier is invented and none is renumbered. The `26` rules section 2 retires are the catalogue's own not-exercised set, which holds `20` `BR-PRCH` rows and `6` `BR-PRCF` rows, and 20 + 6 = 26; the `26` it preserves are the catalogue's exercised set, which holds `22` `BR-PRCH` rows and `4` `BR-PRCF` rows, and 22 + 4 = 26. The two sets together are the `42` `BR-PRCH` and `10` `BR-PRCF` rules of the catalogue.

Three readings of the total are worth stating, because a reader may come expecting different ones. The matrix is not `65` distinct behaviours of one option: it is `52` catalogued rules, `6` variant rows that revisit five of them and add one retirement, and `7` behaviours of the session model. It is not a completeness claim about IFCAP: those rules cover one option's exercised closure, and artifact 07 records the rest of the package without detailing it (`blueprint/understand/07-business-rules-catalog.md:277`). And it is not a score: the `28` retired rows are not defects, they are the branches no case exercises, and `rust/ifcap-po-inquiry/SPEC.md:1121` is the behaviour that makes each of them safe.

## 6 Coverage statement

Which behaviours the recorded evidence covers, which the plan covers and which nothing covers, with each row counted once.

| Coverage | Rows | Which rows | Why that is the state | Tag |
|---|---|---|---|---|
| Covered by recorded evidence | 30 = 26 + 4 | the `26` `preserve` rows of section 2.1, which cite `GC-01` to `GC-05` and are widened by the corpus, and `PM-SESS-01`, `PM-SESS-02`, `PM-SESS-04` and `PM-SESS-06`, which the same five captures exercise | each row names a case whose verdict `rust/ifcap-po-inquiry/REPORT.md` records, and the corpus replays and widens the same branches | INFERRED |
| Covered only by plan | 5 = 4 + 1 | `PM-10270-01` to `PM-10270-04`, and `PM-SESS-07` | the variant's cases `DO-01` to `DO-03` are named and cannot be recorded, because the file-442 `APCD` cross-reference the variant selects is absent from `Packages/` (section 3.3) | NOT VERIFIED |
| Decided by reading the tree, with no case either way | 30 = 26 + 2 + 2 | the `26` `retire` rows of section 2.2, the `2` `retire` rows of section 3.2, and the `2` `change` rows of section 4 | a retired branch is not implemented, so no session produces bytes for it (`rust/ifcap-po-inquiry/SPEC.md:1119`), and the two departures of section 4 are decisions of the port rather than observations of a case | VERIFIED |

The three coverage classes account for every row: 30 + 5 + 30 = 65, which is the total of section 5. No row is in two classes and no row is in none.

What no class here covers, stated so that a reader does not look for it in this document: the rules of the rest of IFCAP, which artifact 07 records as kinds with their evidence and no detail (`blueprint/understand/07-business-rules-catalog.md:263-287`); the print and sort templates the report options use, which live in FileMan's template files and were not opened; the timeout of a READ, which no capture exercises and which the Rust session does not model, its READ never timing out (`rust/ifcap-po-inquiry/SPEC.md:1089`); and every write path, which the scope statement excludes (`rust/ifcap-po-inquiry/SPEC.md:1273`).

The outstanding items are the ones artifacts 08, 16 and 23 carry, and each names the rows above rather than restating them:

- `blueprint/plan/08-acceptance-criteria.md` carries the criteria a reviewer applies. Its `AC-INC-1-01` to `AC-INC-1-06` at `blueprint/plan/08-acceptance-criteria.md:98-105` are the gate's own measurements and its record, and its `AC-WP-IFCAP-PRCH` at `:168` is the package criterion that the rows of section 2.1 would meet for one option and not for the package.
- `blueprint/plan/16-master-test-strategy.md` carries the wider strategy: who records a capture, how a corpus is extended, and how a `NOT COMPARED`, a `BOUNDARY` and a `QUARANTINED` are handled across options. Its verdict rules must agree with section 1.3, which quotes `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647` and changes nothing.
- `blueprint/plan/23-validation-and-acceptance-framework.md` carries the acceptance process: the evidence a reviewer requires, the review windows and the remediation path. The five planned rows are the ones whose evidence that process would have to obtain first.

## 7 What reads these rows next

Three artifacts resolve from this matrix, and none of them may restate its rows. `blueprint/plan/07-requirements-traceability-matrix.md` joins a requirement of `05-functional-requirements.md` to the rule and the case here: `FR-1901-01` to `FR-1901-06`, for instance, resolve through the rule column to the `preserve` rows of section 2.1, and `FR-10270-01` to `FR-10270-05` resolve to the planned rows of section 3.2. `blueprint/plan/09-engineering-backlog.md` carries the work that would implement a retired branch, should a later increment take one up, and this matrix states none of that work. `blueprint/plan/16-master-test-strategy.md` and `blueprint/plan/23-validation-and-acceptance-framework.md` carry the recording and the acceptance that would move a `NOT VERIFIED` row.

Two rules keep the joins honest, and both are artifact 05's. An identifier that reaches another artifact in a different spelling is a broken join no later document can detect on its own, so the `BR-` identifiers here are artifact 07's own strings, copied and never reconstructed, and the case identifiers are the folder names under `rust/ifcap-po-inquiry/tests/golden/ifcap/`. A row added later takes the next free row ID in its family and a row is never renumbered: `PM-10270-07` would be the next variant row and `PM-SESS-08` the next session row.

The matrix changes for three reasons and no others. A capture or a corpus case added for OPTION `1901` would extend a `preserve` row's evidence and change no disposition. A branch the port implements in a later increment would move a `retire` row to `preserve` with the case that proves it. And the one definition section 3.3 finds absent, the file-442 `APCD` cross-reference, added under `Packages/`, would let the five planned rows of sections 3 and 4 become recorded ones. Until one of those happens, the counts of section 5 and the coverage of section 6 are the state of this tree, and nothing in this document reads a passing verdict as an acceptance.
