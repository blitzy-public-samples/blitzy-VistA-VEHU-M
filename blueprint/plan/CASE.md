# Plan case record: CASE.md (BC-01)

This is the run record of case **BC-01**: the case in which the Blueprint set for this repository — the eight Step 2 understanding artifacts, the 24 Step 3 planning artifacts, the three run records, eight measurement scripts and one new section of `rust/ifcap-po-inquiry/SPEC.md` — is produced, and in which Increment 1 (`PRCH DISPLAY DELIVERY ORDER`, OPTION 10270) is resolved against the request's own delivery-order gate. It is a run record, not one of the 24 artifacts: it grades no artifact's content and adds no artifact to the set. Rule 1 fixes the artifact IDs and names exactly as the request gives them, and this record alters none: the eight Step 2 items are the rows at `blueprint/understand/STATUS.md:7` and the 24 Part 1 items are the ledger in `blueprint/plan/STATUS.md`, each with the ID, the file and the name the request gives it. None is dropped, merged, renamed or added here.

It carries the six parts a later run needs: what was verified about the base, the case's scope and exclusions, the Step 2 artifacts it rests on, what "preserves behaviour byte for byte" means, the rules that govern a degraded delivery, and how to restore the standard. It is one of the three run records, and the two it points at were created before it: `blueprint/plan/DEGRADATION-LOG.md` at `d056fbd7e` and `blueprint/plan/STATUS.md` at `a93daa633`, while this record landed at `98f15be3d` together with the work-package partition, `blueprint/tools/plan/measure_work.py` and `blueprint/tools/plan/work.csv` — AAP 0.8.1's step 3 has the three records created in one commit, and the three landed in three, in that order. It points to `blueprint/plan/STATUS.md` for every item's state and to `blueprint/plan/DEGRADATION-LOG.md` for every degraded item's cause and restore step, and it deliberately restates neither: the ledger and the log are updated as the work lands, so a copy kept here would go stale while they stayed right. After its first commit this file changes only to correct an error.

## Purpose and scope

Three purposes and nothing else. It fixes the standard the case is measured against, so a later run inherits a base commit, a toolchain and an evidence chain rather than a summary. It states the case's own rules for a degraded delivery, so a gap can be told from a designed departure. And it states how to restore the standard, so a later run resumes from a procedure instead of rediscovering what was lost.

Its unit is the case: one base commit, one evidence chain, one set of rules. It is not a ledger and not a log. What each of the 24 Part 1 artifacts, the eight measurement scripts and Increment 1 is in is answered once, in `blueprint/plan/STATUS.md`; what each degraded item lost, why, and what restores it is answered once, in `blueprint/plan/DEGRADATION-LOG.md`; the eight Step 2 artifacts' states are answered once, in `blueprint/understand/STATUS.md`. This file names those files' rows and entry IDs and copies none of their outcomes.

Outside it: the content of any artifact, the state of any row, and any change to `Packages/`, `frontend/**`, `rust/ifcap-po-inquiry/src/**` or `rust/ifcap-po-inquiry/tests/**`, none of which this case modifies. It also records no acceptance. `rust/ifcap-po-inquiry/REPORT.md` carries the acceptance record, which reads "Not accepted" [rust/ifcap-po-inquiry/REPORT.md:2698], and that verdict stands until the team records one at `runPlaybook.md` phase 12, in a deliberate act this record neither performs nor anticipates.

## Sources read

Every source below was read in this checkout while this file was written; the sections named are the ones the record leans on, and a source it does not name supplied nothing to it.

| Source | Path and section | What it supplied | Tag |
|---|---|---|---|
| Crate specification | `rust/ifcap-po-inquiry/SPEC.md:1266` | the scope statement: OPTION 1901, the five cases, `worldvista/vehu:202609`, and the read-only, no-write-path claim | VERIFIED |
| Crate specification | `rust/ifcap-po-inquiry/SPEC.md:1277` | the exit input `^`, at the order prompt and at the station prompt | VERIFIED |
| Crate specification | `rust/ifcap-po-inquiry/SPEC.md:1281` | the parity corpus: 231 cases, the classes, the recording scripts, the offline gate | VERIFIED |
| Crate specification | `rust/ifcap-po-inquiry/SPEC.md:1303` | world A as the 13 fixtures of `rust/ifcap-po-inquiry/tests/fixtures/ifcap/`, 29,874 nodes | VERIFIED |
| Crate specification | `rust/ifcap-po-inquiry/SPEC.md:53` | the "Workflow selection" row that rejects OPTION 10270 as outside the purchase-order slice | VERIFIED |
| Crate report | `rust/ifcap-po-inquiry/REPORT.md:2083` | the five Part 2 verdict lines, `Verdict: PASS` for GC-01 to GC-05 | VERIFIED |
| Crate report | `rust/ifcap-po-inquiry/REPORT.md:2146` | `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, unique in the file | VERIFIED |
| Crate report | `rust/ifcap-po-inquiry/REPORT.md:2698` | the acceptance record, "Not accepted" | VERIFIED |
| Verdict vocabulary | `rust/ifcap-po-inquiry/tests/equivalence.rs:621` | the five verdict constants and the four class labels the ledger vocabulary uses | VERIFIED |
| Verdict vocabulary | `rust/ifcap-po-inquiry/tests/equivalence.rs:93` | `NOT_COMPARED` as a constant, and the reasons a case carries it | VERIFIED |
| Capture conventions | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:18` | Part A: the seven files of a capture, `meta.txt`, `context`, readiness and verdicts | VERIFIED |
| Capture conventions | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | Part B: the capture procedure the team runs on its Docker host | VERIFIED |
| Capture conventions | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:386` | Part C: the parity corpus, its classes and its three recording scripts | VERIFIED |
| Correlation | `rust/ifcap-po-inquiry/src/inquiry.rs:46` | `InquiryOutput`, the transcript and the entry point's returned value | VERIFIED |
| Fixed context | `rust/ifcap-po-inquiry/src/inquiry.rs:117` | `STUB_CONTEXT`: `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` | VERIFIED |
| Context validation | `rust/ifcap-po-inquiry/src/golden.rs:516` | `validate_context`, which rejects a capture whose recorded context differs key by key | VERIFIED |
| Exit input | `rust/ifcap-po-inquiry/src/golden.rs:89` | `golden::EXIT_INPUT`, the one copy the reader uses | VERIFIED |
| Store readers | `rust/ifcap-po-inquiry/src/store.rs:198` | `Store::from_zwr`, the only ZWR parser | VERIFIED |
| Store readers | `rust/ifcap-po-inquiry/src/store.rs:345` | `store::load_fixtures`, the only way world A is loaded | VERIFIED |
| Corpus model | `rust/ifcap-po-inquiry/src/corpus.rs:391` | `corpus::world_b`, world A plus the corpus data lines | VERIFIED |
| Plan ledger | `blueprint/plan/STATUS.md` | the 33 rows this record points at for every item's state, and the `SC-1` to `SC-14` record | VERIFIED |
| Degradation log | `blueprint/plan/DEGRADATION-LOG.md:87` | the ID map: the three declared deviations and the entries `DG-01` onwards | VERIFIED |
| Step 2 ledger | `blueprint/understand/STATUS.md:7` | the eight Step 2 rows, their IDs and their commit column | VERIFIED |
| Scope measurement | `blueprint/tools/plan/scope.csv:2` | `S-01` to `S-12`, the routine, line-of-M and package totals the plan's numbers rest on | VERIFIED |
| Gate: option | `Packages/Kernel/Globals/19+OPTION.zwr:81148` | OPTION 10270, type `R`, `K PRCHDELV` at node 15, `S PRCHDELV=1` at node 20, `EN3^PRCHRPT` at node 25 | VERIFIED |
| Gate: ported option | `Packages/Kernel/Globals/19+OPTION.zwr:14687` | OPTION 1901 `PRCH DISPLAY PO`, type `R`, action `EN3^PRCHRPT` | VERIFIED |
| Gate: screen | `Packages/IFCAP/Routines/PRCHRPT.m:11` | the `PRCHDELV` lookup screen `$P($G(^(23)),U,11)="D"` | VERIFIED |
| Gate: index | `Packages/IFCAP/Routines/PRCHPAT.m:80` | the index selection that names `APCD` when `PRCHDELV` is set | VERIFIED |
| Gate: dictionary | `Packages/VA FileMan/Globals/DD.zwr:514205` | file 442's cross-reference list, AB to ST, with no `APCD`, `APCS` or `APCP` | VERIFIED |
| Gate: field | `Packages/VA FileMan/Globals/DD.zwr` | `^DD(442,23,0)` as `LAST DIGIT OF FISCAL YEAR^CJ1`, the computed single-value field 23, while node 23's piece 11 is the field the variant's screen tests, `442,48` `TYPE OF ORDER`, at `^23;11` (`Packages/VA FileMan/Globals/DD.zwr:514968`) | VERIFIED |
| Gate: index export | `Packages/VA FileMan/Globals/0.11+INDEX.zwr` | no `APCD` index definition | VERIFIED |
| Gate: data export | `Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr` | five lines in total, none naming `APCD` | VERIFIED |
| Export registry | `Packages.csv` | the non-empty package rows the totals reconcile against | VERIFIED |
| Effort basis | `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md:195` | the delivered tree's test inventory, 209 tests as lib 169, bridge 20, corpus 8, equivalence 12 | VERIFIED |

## How produced

Written once in this run, from three kinds of evidence: the checkout read at HEAD, the commands below run while writing, and the AAP's own statements where a figure is a design decision rather than a measurement. Where a statement came from the AAP or from a Project Guide rather than from a command run here, it is tagged `INFERRED` and the source is named on its row.

| Check | Command | Result | Tag |
|---|---|---|---|
| The record holds its six parts, in order, with Part 6 executable | the headings of this file, read back after writing | six top-level Part headings in the order the case requires, each carrying its number and name, and Part 6 written as numbered steps a later run can run | VERIFIED |
| Every citation opens | each `path:line` and `path:start-end` in this file opened at its line | each lands on a non-empty line: the specification's two sections, the report's verdict line and acceptance record, the verdict constants, and the option, routine and dictionary lines the gate rests on | VERIFIED |
| The crate's equivalence target passes here | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` | exit 0, `12 passed; 0 failed`, GC-01 to GC-05 `PASS`, and the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line printed | VERIFIED |
| That run moves no committed byte | `sha256sum rust/ifcap-po-inquiry/REPORT.md` before and after, then `git status --porcelain` | the same digest before and after, `50a06700…d8e4`, and no output from `git status` | VERIFIED |
| The corpus is committed as the plan assumes | the case-folder count and the manifest line count, from the crate root | 231 case folders and a 232-line manifest, a header plus 231 cases | VERIFIED |
| The Increment 1 gate closes on this tree | the five gate commands, run from the repository root | `0`, `0`, a five-line data export with `0` `APCD`, `PRCHPAT.m` alone naming it at line 80, and field 23 computed as a `CJ1` single-value field while node 23's piece 11 is field `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` | VERIFIED |
| The run's changes stay inside the permitted paths | `git diff --name-status 3c2d71573` | 58 added paths, every one under `blueprint/`, plus one modified file, `rust/ifcap-po-inquiry/SPEC.md`; no path under `Packages/`, `frontend/`, `rust/ifcap-po-inquiry/src/` or `rust/ifcap-po-inquiry/tests/`; `55` of the `58` named by an AAP 0.3 in-scope pattern and the three `README.md` carriers `blueprint/understand/data/README.md`, `blueprint/tools/plan/README.md` and `blueprint/tools/understand/README.md` outside it, and `DG-08` is the entry that records the restatement | VERIFIED |
| No placeholder string, no calendar date, no currency amount, no credential value | text searches of this file | no match for the three forbidden placeholder strings and no date pattern; no currency amount, discount or term appears, because the two rate inputs are named as unset wherever the plan states them; and no credential or secret value appears anywhere — the paths, option IENs and dictionary keys this file names are locations, and no value stands beside one | VERIFIED |

## Assumptions and open questions

- The base commit `3c2d71573` is the standard this case is measured against, and the crate as it stands at that commit is the state a restore step returns to. — VERIFIED
- The package-wide gates — the full test suite, clippy, `cargo fmt --check`, the documentation build and the final re-run — ran on this tree, and their results are recorded at `blueprint/plan/STATUS.md:110-120` and in the rows below. The team owes their re-execution over the combined tree, and that re-execution is the one thing this record leaves outstanding rather than any of the runs themselves. The pinned toolchain is present on this host, which is why they are runnable here and not blocked. — VERIFIED
- A criterion reads `NOT RUN` until the command it names has run and its output has been recorded; no artifact, summary or later document upgrades one in the meantime. — VERIFIED
- A designed exclusion of the request — a data migration, a hosting move, a new user interface, a Docker command, a recording run — is a scope decision, not a degradation, and gets no entry in the log. — VERIFIED
- Where this record names a file's state it names the row that holds it; where it names a degraded item it names the entry that holds it. Neither outcome is restated here, so neither can disagree with the file that owns it. — VERIFIED
- The ladder's level names in Part 5 are the AAP's own vocabulary for a degraded delivery, and this record assigns no state to any ledger row: every row's state is read in `blueprint/plan/STATUS.md`. — VERIFIED
- Whether the file-442 `APCD` cross-reference exists at the patch level `PRCHRPT.m:11` and `PRCHPAT.m:80` were written for; the node-23 piece-11 field those routines screen on is present on this tree, as `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`. Until that cross-reference is supplied, Increment 1 cannot be built and its evidence cannot be produced; the gate result in Part 1 is the measurement of that absence on this tree, and `DG-01` is its entry. — NOT VERIFIED
- Which YottaDB release the recording image carries. No release string exists anywhere in the checkout, so the version is recorded as unnamed, and `DG-04` is its entry. — NOT VERIFIED
- Whether the customer's recording host can produce a delivery-order recording at all, which is the difference between a restoration that the team performs and one that becomes a scope change. `DG-03` is its entry and the risk register carries it. — NOT VERIFIED

## Part 1 — The base commit and what was verified about it

The case's base commit is `3c2d7157` ("Merge pull request #5"). At the time this record was written the working tree was clean — `git status --porcelain` printed nothing — so every statement below was measured against a checkout carrying no uncommitted change. Each row states the command, the result it produced, and a tag: `VERIFIED` where a command run in this checkout produced the result, `INFERRED` where a figure comes from the AAP or a Project Guide and was not measured here, and `NOT VERIFIED` where nothing in this checkout settles it.

| Statement checked | Command | Result | Tag |
|---|---|---|---|
| The checkout descends from the named base commit | `git log --oneline -1 3c2d71573` | `3c2d71573 Merge pull request #5` | VERIFIED |
| The tree carried no uncommitted change when this record was written | `git status --porcelain` | no output | VERIFIED |
| A 231-case recorded corpus is committed | `ls -d tests/golden/ifcap/corpus/CP-* tests/golden/ifcap/corpus/CE-* tests/golden/ifcap/corpus/CR-* \| wc -l` and `wc -l < tests/golden/ifcap/corpus/manifest.tsv`, from the crate root | `231`, and `232` lines: a header plus 231 cases | VERIFIED |
| The corpus classes are the four the plan cites | `awk -F'\t' 'NR>1{c[$2]++} END{for(k in c) print k, c[k]}' tests/golden/ifcap/corpus/manifest.tsv` | `CP 200`, `IN 13`, `BOUNDARY 13`, `CR 5`, which sum to the 231 case folders | VERIFIED |
| The corpus verdict line reads as the plan assumes | `grep -n '^MATCHED 213 OF 213 IN-SCOPE CORPUS CASES$' rust/ifcap-po-inquiry/REPORT.md` | one match, at line 2146 | VERIFIED |
| The five captures are committed | `ls -d rust/ifcap-po-inquiry/tests/golden/ifcap/GC-0*`, and the file count of each | `GC-01` to `GC-05`, seven files each: `db-after.zwr`, `db-before.zwr`, `input.txt`, `meta.txt`, `normalisation.txt`, `returned.txt`, `transcript.txt` | VERIFIED |
| The crate's equivalence target passes on this host | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1`, from the crate root | exit 0, `12 passed; 0 failed`; `GC-01 PASS` to `GC-05 PASS`; `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` printed | VERIFIED |
| That run leaves the committed report untouched | `sha256sum rust/ifcap-po-inquiry/REPORT.md` before and after the run, then `git status --porcelain` | the same digest on both sides, `50a067009ff7af80efd98ec7ae8906956ae72267e6f4c21c05c47cc7e4b4d8e4`, and no output from `git status` | VERIFIED |
| The pinned toolchain and a C linker are present | `rustc --version`, `cargo --version`, `cc --version`, and `rust/ifcap-po-inquiry/rust-toolchain.toml:2` | `rustc 1.99.1`, `cargo 1.99.1`, `cc` 15.2.0, and `channel = "1.99.1"` | VERIFIED |
| The crate declares no dependency | `rust/ifcap-po-inquiry/Cargo.toml:20` and the `[dependencies]` table under it | an empty table; the lockfile lists the crate alone | VERIFIED |
| The full suite's 209-test total | `cargo test --offline --locked --no-fail-fast -- --test-threads=1` from the crate root, run and recorded at `blueprint/plan/DEGRADATION-LOG.md:47` and `blueprint/plan/STATUS.md:110`; the combined-tree re-execution of the same suite is owed by the team | exit 0 with `209` passed and none failed: `169` library, `20` `tests/bridge.rs`, `8` `tests/corpus.rs` and `12` `tests/equivalence.rs`, the composition AAP 0.9.5 and the delivered tree's inventory at `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md:195` also state. This record measured the five verdicts and the corpus line itself with the equivalence target, the row above, and reads the whole-suite figures from the run's record | VERIFIED |
| `SC-1`, `SC-10` and `SC-11` | the 209-test suite, `cargo clippy --offline --locked --all-targets`, `cargo fmt --check`, the `RUSTDOCFLAGS='-D warnings'` documentation build and the final re-run, each run on this tree and recorded at `blueprint/plan/STATUS.md:110`, `:119` and `:120` and at `blueprint/plan/DEGRADATION-LOG.md:47` and `:48`; the combined-tree re-execution is owed by the team, which is `SC-11`'s own clause | `RUN` for each of the three: the suite exits 0 with `209` passed and none failed, and the three static gates each exit 0. `SC-11`'s run is the criteria table it sits in, over this tree, and no row here claims the combined-tree pass. What this record measured itself rather than read from the run's record is the equivalence target and the byte-identical report, the two rows above | VERIFIED |
| The Increment 1 gate: the `APCD` cross-reference on file 442 | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0`: the cross-reference list at `Packages/VA FileMan/Globals/DD.zwr:514205` holds AB, AC, AD, AE, AF, AG, AH, AI, AJ, AM, AM1, APC, B, C, D, E, F, G, H, I, J, K, L, M, MAPP, MCH and ST, and no `APCD` | VERIFIED |
| The gate: `APCD` in the new-style index export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The gate: the field at node 23 piece 11 | `grep '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` | eight nodes, the first of them `^DD(442,23,0)="LAST DIGIT OF FISCAL YEAR^CJ1…"`, which define field `23` itself, a computed single-value field; node 23 itself is a storage node shared by other file-442 fields, and its piece 11 — the field the screen tests — is `442,48` `TYPE OF ORDER`, placed at `^23;11` by `^DD(442,48,0)` at `Packages/VA FileMan/Globals/DD.zwr:514968` and indexed by `APC` at `:514216`, whose MUMPS cross-reference keys on `$P($G(^PRC(442,DA,23)),U,11)` at `:514971`, so the screen is establishable and only the `APCD` cross-reference is absent | VERIFIED |
| The gate: `APCD` nodes in the file-442 data export | `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` and `wc -l` on the same file | `0` of `5` lines | VERIFIED |
| The gate: where `APCD` is named at all | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` alone, at line 80 | VERIFIED |
| The repository baseline the plan's numbers rest on | `blueprint/tools/plan/scope.csv:2` to `:12`, read rather than re-measured | `S-01` 39621 routine files, `S-02` 4192997 lines of M, `S-03` 175 `Routines/` folders, `S-04` 205 registered packages, `S-05` 3155 global exports, `S-06` 1640 IFCAP routines, `S-07` 118645 IFCAP lines of M; `Packages.csv` holds the matching 205 non-empty rows | VERIFIED |
| The scope of the run's own changes | `git diff --name-status 3c2d71573` | 58 added paths, every one under `blueprint/`, plus one modified file, `rust/ifcap-po-inquiry/SPEC.md`; no path under `Packages/`, `frontend/`, `rust/ifcap-po-inquiry/src/` or `rust/ifcap-po-inquiry/tests/`; `55` of the `58` named by an AAP 0.3 in-scope pattern and the three `README.md` carriers `blueprint/understand/data/README.md`, `blueprint/tools/plan/README.md` and `blueprint/tools/understand/README.md` outside it, and `DG-08` is the entry that records the restatement | VERIFIED |

Four things about that table bind a later run. First, the gate rows are not a resource judgement: each is the request's own condition applied to the tree, and while they all hold, Increment 1 is resolved as a record rather than built — see Part 5 for how the case names that and Part 6 for what closes it. Second, `rust/ifcap-po-inquiry/REPORT.md` holds, in its Part 1 "Run evidence", the transcript of an earlier bridge-driven run that failed, while its Part 2 verdicts [rust/ifcap-po-inquiry/REPORT.md:2083] and its Part 3 verdict line [rust/ifcap-po-inquiry/REPORT.md:2146] read `PASS` and `MATCHED`. The report is frozen by the AAP's byte-identical set, so this record reports that difference and neither explains nor corrects it; the verdicts the case rests on are Part 2's and Part 3's, and this record re-measured both by running the equivalence target above. Third, no acceptance is claimed anywhere in this case: `rust/ifcap-po-inquiry/REPORT.md:2698` reads "Not accepted", and acceptance is a deliberate act for the team at `runPlaybook.md` phase 12. Fourth, where a criterion does not pass on this tree — the commit order the plan's own criterion reads among them — the ledger's row is where that is recorded and how it stands, and this file neither restates the failure nor claims the criterion met.

### Missing

What this record could not establish, named rather than papered over, and where a later run picks each one up. An item here is a gap in this record's evidence, not a missing artifact: the artifacts' states are read in their ledgers.

- The whole-package gate's combined-tree re-execution. The 209-test total reads `RUN` above, with its figures read from the run's record at `blueprint/plan/DEGRADATION-LOG.md:47`; `SC-1`, `SC-10` and `SC-11` read `RUN` with the combined-tree clause `SC-11` itself carries; and what this record still leaves outstanding is that re-run over the combined tree, which Part 6 states what it takes to make. Nothing in this checkout is the less for it: the equivalence target, which owns the five verdicts and the corpus line, ran here and passed, and it left the committed report byte-identical.
- The built increment behind the gate record. The section of `rust/ifcap-po-inquiry/SPEC.md` that carries the record, titled "Delivery order variant", is in the tree at `rust/ifcap-po-inquiry/SPEC.md:4100`, delivered in `7f767c9b3`, and `blueprint/plan/DEGRADATION-LOG.md` names it on `DG-01`; what this record cannot establish is a ported function, a world C fixture or any delivery case, because the gate closed the increment before one existed.
- `blueprint/tools/plan/work.csv` and `blueprint/tools/plan/measure_work.py` are in the tree, delivered in `98f15be3d`; no part of this record needs them, and `blueprint/plan/STATUS.md` lists them as delivered.

Nothing else is missing from this record. The `CASE.md` clause of `SC-12` was outstanding only while the file was absent: with this file in the tree, `python3 -B blueprint/tools/understand/check_docs.py` invoked with an absolute repository root exits 0 with no `FAIL` row and lists `blueprint/plan/CASE.md` as a run record, deliberately not graded, and `blueprint/plan/STATUS.md` records the clause as satisfied rather than open.

## Part 2 — Scope and exclusions as the request states them

The case's boundary is the request's own two exhaustive lists, which AAP 0.3 reproduces: the paths the work may create or change, and the paths that must stay byte-identical. A path in neither list is out of bounds, and the run stops and reports it rather than editing it.

| Group | In scope, by path | What it holds | Tag |
|---|---|---|---|
| Step 2 understanding | `blueprint/understand/01-` to `08-*.md`, `00-index.md`, `STATUS.md`, `data/*.csv` | the eight artifacts with their index and ledger, and the five measurement CSVs they summarize | VERIFIED |
| Step 2 measurement | `blueprint/tools/understand/measure_inventory.py`, `measure_options.py`, `measure_callgraph.py`, `measure_notices.py`, `check_docs.py`, `check_docs-report.csv` | four measurement scripts, the single document checker for the whole set, and the checker's committed report | VERIFIED |
| Step 3 planning | `blueprint/plan/01-` to `24-*.md`, `00-index.md`, `STATUS.md`, `DEGRADATION-LOG.md`, `CASE.md` | the 24 artifacts, their index, and the three run records this file is one of | VERIFIED |
| Step 3 measurement | `blueprint/tools/plan/measure_scope.py`, `measure_tiers.py`, `measure_work.py`, `scope.csv`, `tiers.csv`, `work.csv` | one measured dimension per script, each output committed beside the script that writes it | VERIFIED |
| Crate specification | `rust/ifcap-po-inquiry/SPEC.md`, one new section | the Increment 1 gate record and the baseline statements, and no other section of the file | VERIFIED |

The four exclusions the request names, with the consequence each has for the work inside the boundary.

| Exclusion | Source | Consequence for in-scope work | Tag |
|---|---|---|---|
| Data migration — FileMan globals stay where they are, with no conversion to another database | request TARGET STATE, "Excluded from the plan and from both prices"; AAP 0.3.1 | the port reads ZWR exports through `store::load_fixtures` [rust/ifcap-po-inquiry/src/store.rs:345] and `Store::from_zwr` [rust/ifcap-po-inquiry/src/store.rs:198] and converts no store; the scope-of-delivery and risk artifacts name the exclusion, and a data-accuracy finding is untouched by a language migration | INFERRED |
| Infrastructure or hosting moves | request TARGET STATE; AAP 0.3.1 | no deployment change is planned for the loopback bridge, the VEHU container or any host; the Docker host appears only as a customer responsibility. A YottaDB release upgrade inside the recording image is the in-scope version record and not a hosting move: the image stays where it is | INFERRED |
| New business capability and UI redesign | request TARGET STATE; AAP 0.3.1 | `frontend/**` stays byte-identical, no screen changes, and no option other than 10270 is ported | VERIFIED |
| Replacement of VistA functions by VA's iFAMS programme | request TARGET STATE; AAP 0.3.1 | IFCAP's disposition under iFAMS is an open question in the customer-responsibilities and risk artifacts; it blocks no artifact and is designed nowhere | INFERRED |

The run-scope exclusions, which are the case's own rules rather than the request's product decisions.

| Run-scope exclusion | Source | How the case observes it | Tag |
|---|---|---|---|
| No Docker command and no recording script | request SYSTEM BOUNDARIES; AAP 0.1.3, 0.3.1 | this case ran none: the equivalence target it ran reads committed captures and commits no evidence, and every recording-dependent claim is tagged `NOT VERIFIED` with its entry in the log | VERIFIED |
| No write to any M global | request SYSTEM BOUNDARIES | the port has no write path [rust/ifcap-po-inquiry/SPEC.md:1266], the blueprint scripts open `Packages/` read-only, and nothing in the run wrote a global | VERIFIED |
| No performance optimisation or refactoring beyond the mapped files | request, "Do not refactor, optimise or modify any other code" | `rust/ifcap-po-inquiry/src/**` and `tests/**` are outside this case's diff, and the measurable limits that would measure a new function are `NOT RUN` with their entry | VERIFIED |
| Any option other than 10270, and every write path in IFCAP | request, "Port no option other than 10270" | later IFCAP increments appear only as plan rows and sequencing, with no code; the ported option 1901 predates this case and is not modified | VERIFIED |
| The paths that must stay byte-identical | AAP 0.3 | `Packages/**`, `Cargo.lock`, `rust-toolchain.toml`, `frontend/**`, `src/mumps.rs`, `src/bridge.rs`, `src/store.rs`, `src/corpus.rs`, `tests/bridge.rs`, `tests/corpus.rs`, the five capture folders, the corpus and state folders, both fixture trees, `rust/ifcap-po-inquiry/scripts/kit/**`, `rust/ifcap-po-inquiry/scripts/demo/**` and `readMeToRun.md` are absent from `git diff --name-status 3c2d71573` | VERIFIED |

## Part 3 — The Step 2 artifacts used and their states

The eight Step 2 artifacts are the evidence base the plan rests on. Their IDs are not in file order — `01-application-inventory.md` is P1-01 while `08-security-and-vulnerability-assessment.md` is P2-04 — and the mismatch is deliberate: the request's Appendix B numbers its artifacts by subject, and the IDs come from the requirement numbering, so `04-current-state-functional-specification.md` is P1-05 and `07-business-rules-catalog.md` is P1-04. Every row below names the ledger line that holds its state; none restates it, so the table cannot disagree with the ledger.

| File | ID | Name as the request gives it | Where its state is recorded | Tag |
|---|---|---|---|---|
| `blueprint/understand/01-application-inventory.md` | P1-01 | Application inventory | `blueprint/understand/STATUS.md:7` | VERIFIED |
| `blueprint/understand/02-codebase-technical-documentation.md` | P1-02 | Codebase technical documentation | `blueprint/understand/STATUS.md:8` | VERIFIED |
| `blueprint/understand/03-current-state-architecture-diagrams.md` | P1-03 | Current-state architecture diagrams | `blueprint/understand/STATUS.md:9` | VERIFIED |
| `blueprint/understand/04-current-state-functional-specification.md` | P1-05 | Current-state functional specification | `blueprint/understand/STATUS.md:10` | VERIFIED |
| `blueprint/understand/05-component-dependency-maps.md` | P1-06 | Component dependency maps | `blueprint/understand/STATUS.md:11` | VERIFIED |
| `blueprint/understand/06-api-and-integration-catalog.md` | P1-08 | API and integration catalog | `blueprint/understand/STATUS.md:12` | VERIFIED |
| `blueprint/understand/07-business-rules-catalog.md` | P1-04 | Business rules catalog | `blueprint/understand/STATUS.md:13` | VERIFIED |
| `blueprint/understand/08-security-and-vulnerability-assessment.md` | P2-04 | Security and vulnerability assessment | `blueprint/understand/STATUS.md:14` | VERIFIED |

One fact shapes everything in Part 1: **there was no earlier Understand run.** `blueprint/` is absent at the base commit, so no Step 2 artifact was delivered before this case and nothing had to be preserved unchanged. All eight were written in this run, and each carries the carry-over reason "No Understand run: written in this run" — in `blueprint/understand/STATUS.md` and in `blueprint/understand/00-index.md`, and the plan's records repeat it wherever they name the set. That is why Part 1's evidence base is the crate and the export rather than an inherited document, and why every plan artifact that cites Step 2 evidence cites an artifact written in this same run. `blueprint/understand/STATUS.md:3` states the same fact from the ledger's side, and the eight rows above are the eight artifacts it covers.

Two of the eight carry declarations the plan then depends on rather than re-derives. Artifact 01 states the seven repository totals `check_docs.py` recount check grades, and the version record for the YottaDB release behind the recordings, which is unnamed and therefore tagged as such; artifact 08 supplies the security findings that the gap analysis and the engineering backlog each carry forward with their finding IDs. Where this record relies on either, it relies on the artifact and says so.

## Part 4 — The parity reference

"Preserves behaviour byte for byte" is a claim about three things and nothing else. Anything outside them — an internal data structure, a routine's line count, a log line — is not parity, and a case that differs there is not a mismatch. The three elements are fixed in the crate's own documents, and this record adopts them rather than defining a fourth.

| Element | Definition | Where it is fixed and checked | Tag |
|---|---|---|---|
| The input class | the ordered answers to the option's READ prompts, each one typed line without its terminator, ending with the exit input `^` where the option takes one | [rust/ifcap-po-inquiry/SPEC.md:1277] for the exit input at both prompts; `input.txt` per case, whose last line must be `^` (`input_ends_with_exit` [rust/ifcap-po-inquiry/tests/equivalence.rs:145]); the capture conventions at [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:49] | VERIFIED |
| The output | the transcript bytes the original wrote, with no echo of the input, plus the entry point's return value | `InquiryOutput`'s transcript and returned value [rust/ifcap-po-inquiry/src/inquiry.rs:46]; `transcript.txt` and `returned.txt` per case [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:66]; the echo rule at [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:200] | VERIFIED |
| The state of the store | unchanged: the inquiry reads an immutable store and writes nothing, so a case's store after the session equals its store before | `inquire` takes `&Store` [rust/ifcap-po-inquiry/src/inquiry.rs:156]; the read-only claim at [rust/ifcap-po-inquiry/SPEC.md:1266], which also names the original's own non-business writes as documented and not reproduced | VERIFIED |

Everything the mechanism needs beyond those three is fixed and recorded rather than left to the runtime: the session context `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` [rust/ifcap-po-inquiry/src/inquiry.rs:117], which `golden::validate_context` checks against every capture's recorded context key by key and rejects on any difference [rust/ifcap-po-inquiry/src/golden.rs:516]; the exit input `^` [rust/ifcap-po-inquiry/src/golden.rs:89]; and the display's device bytes as the team's answer to open item O-01 — the HOME device `$I` `0`, `IOM` `132`, `IOF` `#`, `IOSL` `60` and device `267` `PMT290` — recorded at [rust/ifcap-po-inquiry/SPEC.md:1538] and held in every capture's `meta.txt` `context` and `setup`. No caller supplies an identity at any layer — the context is an input to the port, not a runtime choice — so a capture recorded under a different context is unusable rather than comparable.

The evidence chain, in the order it is produced, and each link in it:

1. **The contract**, derived from the M source and its data dictionary, with a citation for every branch: the specification's contracts, its port rules, its resolution decisions and its open items. Produced by the port, from the source.
2. **The fixture worlds** the work runs on: world A, the 13 fixtures of `rust/ifcap-po-inquiry/tests/fixtures/ifcap/`, 29,874 nodes [rust/ifcap-po-inquiry/SPEC.md:1303], loaded only by `store::load_fixtures` [rust/ifcap-po-inquiry/src/store.rs:345]; and world B, `corpus::world_b` [rust/ifcap-po-inquiry/src/corpus.rs:391], which adds the corpus data lines to world A and changes no world A node. Produced by the port, from repository exports and the capture owner's recorded data, never from expected outputs.
3. **A recording of the original**, made by the team on its own Docker host with `worldvista/vehu:202609`, committed under the five capture folders and the 231-case corpus, with its three recording scripts [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235, README.md:386]. Produced by the original only.
4. **The comparison**, by the only writer of `REPORT.md`. Produced by the harness, over the recording and the Rust transcript.
5. **The verdict**, per case, written into the report's case results and its corpus block.

Two invariants hold across that chain, and no degraded state may relax either: no Rust output ever becomes an expected value, and no port is derived from a recording. A recording is evidence about the original; a transcript the port produces is evidence about the port. The moment either is used as the other, the chain proves nothing.

The verdict vocabulary is the crate's, not this record's, and it is defined at [rust/ifcap-po-inquiry/tests/equivalence.rs:91] for `PASS` and at [rust/ifcap-po-inquiry/tests/equivalence.rs:621] through `:647` for the corpus verdicts, with `NOT_COMPARED`'s own reasons at [rust/ifcap-po-inquiry/tests/equivalence.rs:93].

| Verdict | What decides it | A case without a usable recording | Tag |
|---|---|---|---|
| `PASS` | the case is one of the five GC captures, and its transcript and returned value equal the capture after the case's own documented normalisation rules; the verdict is reported in `REPORT.md` part 2 and a regression fails the run [rust/ifcap-po-inquiry/tests/equivalence.rs:91] | not possible: a capture-less case is `NOT COMPARED` | VERIFIED |
| `MATCH` | the recorded transcript equals the Rust transcript byte for byte, with no normalisation | not possible: such a case is `NOT COMPARED` | VERIFIED |
| `MISMATCH` | any other capture, reported with its first differing line, never patched by editing the recording | `NOT COMPARED` | VERIFIED |
| `BOUNDARY` | the case's class is `BOUNDARY`: it halts at a not-implemented branch, which is its expected outcome, and it stays outside equivalence | stays `BOUNDARY`, its corpus meaning | VERIFIED |
| `QUARANTINED` | the run summary marks a case that is otherwise usable; it is reported with its review work attached and is not a pass | `NOT COMPARED` | VERIFIED |
| `NOT COMPARED` | no usable recording, or an integrity check fails; the default, and never a pass | always | VERIFIED |
Only `MISMATCH` and a `PASS` regression fail a criterion. `BOUNDARY`, `QUARANTINED` and `NOT COMPARED` are reported states with review work attached, and a case with no usable recording is never counted as a pass [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:143]. This record measured the rule as the code implements it: the equivalence target it ran printed all five capture verdicts and the corpus line, and the corpus's 231 folders are present with 200 `CP`, 13 `IN`, 13 `BOUNDARY` and 5 `CR` cases. One difference in the crate's own documents is recorded rather than resolved: `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:405` states that no corpus recording is committed, while the equivalence target reports `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` on this tree, and the report's final count table [rust/ifcap-po-inquiry/REPORT.md:2139] puts the `MATCH` verdict on the `CP` and `IN` rows that make up the 213 [rust/ifcap-po-inquiry/REPORT.md:2141]. The report's earlier count tables [rust/ifcap-po-inquiry/REPORT.md:1386] record the state the README describes, every `CP`, `IN` and `CR` case `NOT COMPARED`, so the two are records of different rounds rather than a contradiction. Both documents are outside this case's change set, so the record states the measurement and leaves which of the two the team regards as current to the team.

What carries over to later options, and what belongs to this repository:

| Part | Status | Where it is carried into the plan | Tag |
|---|---|---|---|
| The method — a source contract, a read-only port over ZWR fixtures, golden captures of the original, a verdict per case | generic, and what every later ported option is held to | the high-level design, the master test strategy and the validation and acceptance framework | INFERRED |
| OPTION 1901's contract set, its five captures `GC-01` to `GC-05`, the 231-case corpus with its classes, and the option-10270 gate result | specific to this repository's evidence, and not transferable to another option without a new recording | the parity matrix and the traceability matrix, each carrying these rows as this option's evidence | VERIFIED |

## Part 5 — The degraded-mode rules as case-specific

The ladder below is the case's rule for a delivery that cannot reach the standard. It descends one level at a time, and the level it stops at is the level the item is delivered at — never a level quietly promised for later. Its level names are the AAP's own vocabulary for a degraded delivery, and this record assigns no state to any ledger row: what any particular item is is read in `blueprint/plan/STATUS.md`, whose `Log IDs` column points into the log for the reason.

| Level | When case BC-01 uses it | What is delivered | What must not be written | Tag |
|---|---|---|---|---|
| Retry | any failed step | nothing new | nothing: the command is retried once as it stands, and a second failure moves down a level and is logged | VERIFIED |
| L1 — reduced depth | the full structure is deliverable but its depth is not | the required structure at inventory level, with the cut named | no figure for the part that was cut | VERIFIED |
| L2 — partial | only verified parts are deliverable | the verified parts, with the missing parts named in the ledger and the log | nothing that would read as complete, and every affected claim tagged `NOT VERIFIED` | VERIFIED |
| L3 — not started | L1 and L2 are both impossible, or the item is Increment 1 | no file, and a ledger row with its cause and its log entry | no placeholder text, no estimate and no unmeasured count standing in for the missing part | VERIFIED |

Six things the ladder may never relax, in this case as in any other:

- byte-for-byte output for the same inputs and store;
- the M source as the source of truth until parity evidence is accepted;
- no Rust output derived from a recording, and no expected output derived from Rust;
- `NOT COMPARED`, `BOUNDARY` and `QUARANTINED` keeping their corpus meaning, with a case that has no recording never a pass;
- loaders and readers failing closed — a missing file, a missing digest list, a hash disagreement or two runs that disagree is an error, never a pass;
- existing tests, captures and verdicts unchanged.

Where the ladder conflicts with parity, parity wins and the item is `NOT STARTED`. That ordering is why the case can record a closed increment without a red or half-built tree: nothing was built, so nothing has to be reverted.

This case's degradations are named by ID here and written in full only in `blueprint/plan/DEGRADATION-LOG.md`, which holds each one's cause, the standard it missed, what was delivered instead, and the step that restores it. The declared deviations open that file: `DG-00a`, the order of work this case follows instead of a straight Part 0 then Part 1 then Part 2 sequence; `DG-00b`, the retry-once ladder stated above; and `DG-00c`, the Increment 1 rollback rule, declared and unexplored because the gate closed the increment before any Rust commit existed. The entries that follow record genuine degradation, and two of them are the ones a reader of this record will meet first:

- **`DG-01` — the closed Increment 1 gate.** The request's own condition decides it: with the `APCD` cross-reference absent from `Packages/` and the node-23 piece-11 field present as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`, the increment produces a gate record and no code. The five commands that establish the absence are in Part 1, and the section of `rust/ifcap-po-inquiry/SPEC.md` that carries the gate record is named in that entry, and `DG-07` is the entry that restates the node-23 half of `DG-01` from the dictionary.
- **`DG-03` — no recording of OPTION 10270 exists**, so every delivery case would be `NOT COMPARED` rather than compared, which is the corpus rule of Part 4 applied to an option with no capture.

The remaining entries, `DG-02` and `DG-04`, cover the effort calibration resting on one measured point and the recording image's YottaDB release being unnameable; both are stated in Part 1's open questions as case facts and are written in full only in the log. The six entries after them are the log's corrections of record, each written in full only there: `DG-05`, the Step 2 commit order, the two prose subjects and the `P1-01` row that asserted a state its tree did not support, which corrects `DG-00a`; `DG-06`, the placeholder scan's five measured `call-edges.csv` cells, declared as an exception; `DG-07`, the correction of `DG-01`'s node-23 reading, which leaves the absent `APCD` cross-reference as the sole gap; `DG-08`, baseline statement 1 recorded from a substituted command and restated on the AAP's own; `DG-09`, the recording snapshot and container-removal rule `DG-03`'s restore step leaves unnamed; and `DG-10`, the Step 3 artifact committed without its ledger row and the index that landed five commits before the end of the series.

One degradation this case's briefing anticipated did **not** occur, and the record says so rather than adopting it: the pinned Rust toolchain and a C linker are present on this host, `rustc 1.99.1`, `cargo 1.99.1` and `cc` 15.2.0 (Part 1), so no entry in the log records a missing toolchain and no criterion is blocked by one. What the case defers is the *combined-tree re-execution* of the package-wide gates, not their run on this tree and not the means to run them, and the deferral is a scope decision with a named owner — the team — rather than a degradation.

## Part 6 — How to restore the standard

This is the part that makes the record useful: the log states what was lost, the ledger states what each item is, and this part states how the two are turned back into a delivery at the standard. The steps are in order, and a step is finished when the command in it has run and its output has been recorded — not when a document says it would pass.

1. **Read the three records together.** `blueprint/understand/STATUS.md` for the eight Step 2 artifacts, `blueprint/plan/STATUS.md` for the 24 artifacts, the eight measurement scripts and Increment 1, and `blueprint/plan/DEGRADATION-LOG.md` for the ID map and the entries. Keep byte-identical everything the ledgers record as delivered, and take the work order from the case's order of work rather than from the file numbering.
2. **Execute the log's restore steps in their ID order.** Each entry's restore step is the command or procurement step that puts its item back on the standard; the order matters because the later ones assume the earlier ones have landed. A step that needs something the customer must supply — a recording, a dictionary definition, an environment change — is a request to the customer, not a substitution to be invented.
3. **Close the Increment 1 gate first, if the customer supplies what it needs.** Obtain the file-442 `APCD` cross-reference for the patch level `PRCHRPT.m:11` and `PRCHPAT.m:80` expect, add it under `Packages/`, and re-run the five gate commands of Part 1; the node-23 piece-11 field the screen reads needs no supplying, because the dictionary already holds it as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`. Only once the `APCD` checks in that list then read as the opposite of their recorded results does the increment become buildable, and only then does the request's Build section apply.
4. **Re-run the standard checks on a host with the pinned toolchain.** `rustc 1.99.1`, `cargo 1.99.1` and a C linker are what the gates need: `SC-1` is `cargo test --offline --locked --no-fail-fast -- --test-threads=1`, requiring 209 passing tests across the four targets, the five capture verdicts reading `PASS`, the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line, and world A's node count equal to the 29,874 in [rust/ifcap-po-inquiry/SPEC.md:1303]; `SC-9` is the script, commit-order and scope check; `SC-10` is clippy, `cargo fmt --check` and the documentation build under `-D warnings`; `SC-11` is the final re-run of all of them on the final tree; `SC-12` reads the ledger, the log and this record for the run's own integrity; and `SC-14` is `python3 -B blueprint/tools/understand/check_docs.py` invoked with an **absolute** repository root, which is the invocation the checker needs to resolve full-path citations, followed by a read of `check_docs-report.csv` for `FAIL` rows.
5. **Check this record's own clause.** `SC-12` requires that `blueprint/plan/CASE.md` holds all six parts with the restore-the-standard part executable; the check runs over this file once it is in the tree, and its result belongs in the ledger's `SC-12` row rather than in this file, so a later run reads it in one place.
6. **Let no document upgrade a `NOT RUN` row.** Part 1's `NOT RUN` rows become `VERIFIED` when the command named beside them has run and its output is recorded, and at no other time. No artifact, summary, status ledger or later report may promote one in the meantime, and a reader who finds a document that does is looking at a defect in that document.
7. **Record acceptance as a deliberate act, or not at all.** The crate's acceptance record reads "Not accepted" [rust/ifcap-po-inquiry/REPORT.md:2698], and it stays that way until the team fills the three fields it leaves for the date, the `image_digest` and the `snapshot_id`. A green test run is evidence toward that act; it is not the act.

A later run that follows those seven steps reaches the same standard this case was measured against, and the files it inherits state what it may keep and what it must still do. Nothing in this record has to be re-derived for it: the base commit, the toolchain, the evidence chain, the verdict vocabulary and the rules for a degraded delivery are all named above, and every outcome behind them is read in the ledger and the log rather than here.

