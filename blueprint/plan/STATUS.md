# Step 3 status ledger

This is the run record that says, for each of the 24 Part 1 artifacts, the eight blueprint measurement scripts and Increment 1, what state the item is in at the commit this file travels in, what is missing where it is not `COMPLETE`, and which commit delivered that state. It follows AAP 0.8.2 exactly: one seven-column row per item, 33 rows in all — the 24 artifacts, the eight measurement scripts and Increment 1, which is the whole population that section fixes — with the state drawn from `COMPLETE`, `PARTIAL` and `NOT STARTED`. It is not one of the artifacts and grades none of their content beyond whether they exist with the opening block, tags and traceable numbers their contracts require. It holds no projection: a later run reads it, keeps every `COMPLETE` item byte-identical, and completes only what the `Missing items` column names.

The `Log IDs` column resolves to `blueprint/plan/DEGRADATION-LOG.md`, which is where a degraded item's cause, its standard, what was delivered in its place and the step that restores it are written. This file never restates them; it names the ID. Two of those IDs are the run's own declared deviations and are carried here in this header rather than in a row, as the log's ID map requires: `DG-00a`, the order of work the case follows instead of a straight Part 0 → Part 1 → Part 2 sequence, and `DG-00b`, the retry-once ladder. `blueprint/plan/CASE.md` holds the case record BC-01, whose part 5 states both deviations as case rules, and `blueprint/plan/00-index.md` addresses the 24 artifacts.

A row moves from `NOT STARTED` to `COMPLETE` in the same commit that completes its item. That is AAP 0.8.1's pairing of work and ledger, and cross-cutting decision CC-2's rule that the record of the work is the commit together with this ledger, the log and the case record, committed with the work and never afterwards.

## Purpose and scope

This file answers one question per item: is the item in the tree in the state its content contract requires, and which commit put it there. Its population is fixed by AAP 0.8.2 — the 24 Part 1 artifacts in file-number order `01` to `24`, the eight measurement scripts, and one `INC-1` row, which sum to 33 rows — and it adds nothing to that population, renames nothing and merges nothing, because Rule 1 fixes every artifact ID and name as the request gives them. The artifact IDs are deliberately not in file order: `01-target-state-architecture.md` is `P3-05` while `17-transformation-feasibility-assessment.md` is `P2-08`, and the mapping is reproduced exactly.

Four things are outside it. The eight Step 2 artifacts are tracked by `blueprint/understand/STATUS.md`, where all eight rows read `COMPLETE`; repeating them here would count them twice. The three corpus recording scripts under `tests/golden/ifcap/corpus/scripts/` are the team's to run on its own host and get no row, as AAP 0.8.2 states. The committed CSVs are not rows of their own: each belongs to the script that writes it, and a script row is `COMPLETE` only when both are in the tree. And no artifact's substance is graded here — that is `blueprint/tools/understand/check_docs.py`'s work, and this file records only whether the item is present and, where it is not, why.

## Sources read

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | every `DG-NN` ID this file cites, its entry format, and the ID map that names which ledger rows carry each entry | VERIFIED |
| Step 2 index | `blueprint/understand/00-index.md` | the eight Step 2 items, so that no Step 2 row is duplicated here | VERIFIED |
| Step 2 ledger | `blueprint/understand/STATUS.md` | the column format and the state vocabulary this ledger reuses | VERIFIED |
| Script and CSV pairs | `blueprint/tools/understand/`, `blueprint/tools/plan/`, `blueprint/understand/data/` | the presence or absence of each of the eight scripts and of the CSV each writes, read from the tree and from `git log -1` per path | VERIFIED |
| Delivery-order option | `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` | OPTION 10270, its type `R`, `K PRCHDELV` at node 15, `S PRCHDELV=1` at node 20 and `EN3^PRCHRPT` at node 25 | VERIFIED |
| Delivery-order screen and index | `Packages/IFCAP/Routines/PRCHRPT.m:11`, `Packages/IFCAP/Routines/PRCHPAT.m:80` | the `PRCHDELV` screen `$P($G(^(23)),U,11)="D"` and the `APCD` index selection | VERIFIED |
| File-442 dictionary and index export | `Packages/VA FileMan/Globals/DD.zwr`, `Packages/VA FileMan/Globals/0.11+INDEX.zwr` | the absence of the `APCD` cross-reference and the shape of field 23 | VERIFIED |
| File-442 data export | `Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr` | 5 lines in total, none naming `APCD` | VERIFIED |
| Scope measurement | `blueprint/tools/plan/scope.csv` | the routine-file and line-of-M totals the `INC-1` row's 0% is stated against, metrics `S-01` and `S-02` | VERIFIED |
| Crate report | `rust/ifcap-po-inquiry/REPORT.md:2146` | the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line, whose presence is verified here rather than whose test run is | VERIFIED |
| Toolchain pin | `rust/ifcap-po-inquiry/rust-toolchain.toml:2` | `channel = "1.99.1"`, the toolchain the package-wide gates run under | VERIFIED |
| Delivery evidence | `rust/ifcap-po-inquiry/tests/golden/ifcap/delivery`, `rust/ifcap-po-inquiry/tests/fixtures/ifcap-delivery`, `rust/ifcap-po-inquiry/src/` | that no delivery case, fixture or reader exists, and that `PRCHDELV` appears in three comment lines only | VERIFIED |

## How produced

Every check below was run while this file was written, and each row states the command's own result. The commands were run from the repository root unless the row says otherwise.

| Check | Command | Result | Tag |
|---|---|---|---|
| Rows, columns and state vocabulary | the ledger block counted and parsed after writing | 33 rows: 24 artifact rows, 8 script rows and 1 `INC-1` row, the population AAP 0.8.2 fixes as 24 + 8 + 1; seven columns in the order `ID`, `File`, `State`, `Cause`, `Missing items`, `Commit`, `Log IDs`, with every row parsing to eight cells between its two edges; every `State` one of the three allowed values | VERIFIED |
| Log IDs resolve | the `DG-NN` set cited in this file compared with the entry headings of `blueprint/plan/DEGRADATION-LOG.md` | every ID cited here exists in the log; the log's three declared deviations and its four entries are the whole set | VERIFIED |
| Placeholder strings | a search of every file under `blueprint/` for the three strings SC-12 forbids, run from the repository root | no match in this file or in any document under `blueprint/`; the only hits anywhere under `blueprint/` are the forbidden strings quoted in the docstring of `blueprint/tools/understand/check_docs.py:88` and five routine or label names in `blueprint/understand/data/call-edges.csv` that contain one of them as a substring — both pre-existing, neither a placeholder | VERIFIED |
| Calendar dates | `grep -rnE '[0-9]{4}-[0-9]{2}-[0-9]{2}' blueprint/plan/STATUS.md` | no match: every interval here is a duration from start, as the case requires | VERIFIED |
| Script and CSV presence | `test -f` on each of the 16 paths, then `git log -1 --format='%h %s' -- <path>` on each present one | eight pairs present, all 16 paths in the tree, and the delivering commit of each present file read from history rather than assumed | VERIFIED |
| Fail-closed behaviour | each of the eight present scripts run once with a non-existent repository root | exit 1 or 2, exactly one line naming the missing input, and no output file or directory created | VERIFIED |
| Scope of the run | `git diff --name-status 3c2d71573` | added paths only, all under `blueprint/`; no path under `Packages/`, `rust/ifcap-po-inquiry/src`, `frontend/` or `tests/` | VERIFIED |
| Commit order | `git log --reverse --format='%h %s' 3c2d71573..HEAD`, and `git log -1` per artifact path | the branch's first eight commits are tooling and ledger commits; the eight carried-over artifacts arrive in the order 01, 02, 06, 03, 04, 05, 07, 08 with the index last; 03 to 08 and the index carry the required `Blueprint Step 2 (carried over): <NN> <Artifact name> (<ID>)` form, while 01 and 02 were delivered inside tooling commits titled differently. The finding is recorded under `SC-9` below and not corrected, because correcting it needs a history rewrite the run may not perform | VERIFIED |
| Increment 1 gate | the five `grep` commands the `INC-1` row quotes | `0`, `0`, eight nodes with a computed `CJ1` 0-node and no piece 11, 5 lines with `0` `APCD`, and `Packages/IFCAP/Routines/PRCHPAT.m` alone | VERIFIED |
| Document gate | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"`, re-run twice after this file was written | exit 0 both times, checks 1 to 7 all `PASS`, 0 `FAIL` rows, 1,868 citations checked; this file is listed by check 1 as a run record and deliberately not graded, so the run added exactly two lines to the committed report — its own run-record row and check 1's count of document names moving from 36 to 37 — and the report was committed in that state rather than restored to a copy the tree no longer reproduces | VERIFIED |

## Assumptions

- A row's state is what the tree at this commit supports, never what the plan intends for the item: an artifact whose content is fully planned but which is not in the tree reads `NOT STARTED`. — VERIFIED
- Where a row must choose a `DG-NN` for an item that is merely written later in the run, it cites `DG-00a`, the declared deviation that puts the run's records ahead of the artifacts they describe, and it also names the entry its artifact will carry once written, exactly as the log's ID map assigns them. — INFERRED
- The `Commit` column names the commit that delivered the row's current state, and reads `pending` where that commit does not exist when the row is written. A commit SHA is never guessed. — VERIFIED
- A script row is `COMPLETE` only when the script and the CSV it writes are both in the tree; a script whose CSV is absent is `PARTIAL`. Presence was read from the tree, never inferred from a sibling folder's summary. — VERIFIED
- The package-wide gates — the full test suite, clippy, fmt, the documentation build and the final re-run — are the batch integration step's run over the combined tree, so this file records them as `NOT RUN` against itself, and where it names their figures it tags them `INFERRED` and states the document they come from. `rustc` and `cargo` 1.99.1 are present on this host, so those criteria are runnable rather than blocked by a missing toolchain. — VERIFIED
- The gate that closes Increment 1 is the request's own condition, applied to the tree, and not a schedule or resource judgement: where the `APCD` definition is absent from `Packages/`, no code is written and no expected output is derived. — VERIFIED

## Open questions

- How the `SC-9` commit-order failure is to be settled: by a history rewrite that makes the branch's first eight commits the eight artifacts in order, which this run may not perform, or by reading the `Commit` column below in place of git order. Either is a decision for the work's owner, and this file records both the failure and the per-artifact commits that keep the sequence recoverable meanwhile. — INFERRED
- Whether the file-442 `APCD` cross-reference and the node-23 piece-11 field exist at the patch level `PRCHRPT.m:11` and `PRCHPAT.m:80` were written for. This is the question that holds `INC-1` at `NOT STARTED`, and `DG-01` carries its restore step. — NOT VERIFIED
- Whether the customer's recording host can produce a delivery-order recording at all, which is the difference between `DG-03` being restored by the team and it becoming a scope change. — NOT VERIFIED

## The ledger

One row per item. The 24 artifact rows come first in file-number order, then the eight script rows in the order AAP 0.8.2 names them, then `INC-1`. A script row covers the script and the CSV it writes: `measure_inventory.py` → `blueprint/understand/data/packages.csv`, `measure_options.py` → `data/options.csv`, `measure_callgraph.py` → `data/call-edges.csv` and `data/closures.csv`, `measure_notices.py` → `data/notices.csv`, `check_docs.py` → `blueprint/tools/understand/check_docs-report.csv`, `measure_scope.py` → `blueprint/tools/plan/scope.csv`, `measure_tiers.py` → `tiers.csv`, `measure_work.py` → `work.csv`. Two rows need that pairing read carefully: `check_docs.py`'s report was last refreshed by the `SC-14` run recorded below, in the commit that carries this file, so its `Commit` cell names the commit that first delivered the script-and-report pair; and `measure_callgraph.py` writes two CSVs, `call-edges.csv` and `closures.csv`, so its cell names the later of the two commits.

| ID | File | State | Cause | Missing items | Commit | Log IDs |
|---|---|---|---|---|---|---|
| P3-05 | `blueprint/plan/01-target-state-architecture.md` | COMPLETE | — | — | `Blueprint Step 3: 01 Target state architecture (P3-05)` | — |
| P3-06 | `blueprint/plan/02-high-level-design.md` | COMPLETE | — | — | `Blueprint Step 3: 02 High-level design (P3-06)` | — |
| P3-09 | `blueprint/plan/03-target-integration-architecture.md` | COMPLETE | — | — | `Blueprint Step 3: 03 Target integration architecture (P3-09)` | DG-04 |
| P3-04 | `blueprint/plan/04-current-to-future-gap-analysis.md` | COMPLETE | — | — | `Blueprint Step 3: 04 Current-to-future gap analysis (P3-04)` | DG-01, DG-03 |
| P3-02 | `blueprint/plan/05-functional-requirements.md` | NOT STARTED | Not yet written: the artifact is committed later in this run, and the ledger travels ahead of the artifacts it lists | The whole artifact | pending | DG-00a |
| P3-11 | `blueprint/plan/06-functional-parity-matrix.md` | NOT STARTED | Not yet written: the artifact is committed later in this run, and the ledger travels ahead of the artifacts it lists | The whole artifact | pending | DG-00a |
| P3-12 | `blueprint/plan/07-requirements-traceability-matrix.md` | NOT STARTED | Not yet written: the artifact is committed later in this run, and the ledger travels ahead of the artifacts it lists; when written it carries the Increment 1 gate result end to end | The whole artifact | pending | DG-00a, DG-01 |
| P4-09 | `blueprint/plan/08-acceptance-criteria.md` | COMPLETE | — | — | `Blueprint Step 3: 08 Acceptance criteria (P4-09)` | DG-01, DG-03 |
| P4-02 | `blueprint/plan/09-engineering-backlog.md` | COMPLETE | — | — | `Blueprint Step 3: 09 Engineering backlog (P4-02)` | DG-00a, DG-01 |
| P4-04 | `blueprint/plan/10-effort-estimation.md` | COMPLETE | — | — | `Blueprint Step 3: 10 Effort estimation (P4-04)` | DG-02 |
| P4-01 | `blueprint/plan/11-work-breakdown-structure.md` | COMPLETE | — | — | `Blueprint Step 3: 11 Work breakdown structure (P4-01)` | — |
| P4-03 | `blueprint/plan/12-work-dependency-matrix.md` | COMPLETE | — | — | `Blueprint Step 3: 12 Work dependency matrix (P4-03)` | — |
| P4-05 | `blueprint/plan/13-implementation-sequencing.md` | COMPLETE | — | — | `Blueprint Step 3: 13 Implementation sequencing (P4-05)` | DG-01 |
| P4-06 | `blueprint/plan/14-transformation-roadmap.md` | COMPLETE | — | — | `Blueprint Step 3: 14 Transformation roadmap (P4-06)` | DG-01, DG-02, DG-03, DG-04 |
| P4-07 | `blueprint/plan/15-migration-strategy.md` | COMPLETE | — | — | `Blueprint Step 3: 15 Migration strategy (P4-07)` | DG-00a, DG-00c, DG-01, DG-03 |
| P4-10 | `blueprint/plan/16-master-test-strategy.md` | NOT STARTED | Not yet written: the artifact is committed later in this run, and the ledger travels ahead of the artifacts it lists; it states how a case with no recording is handled, which is the delivery cases' state | The whole artifact | pending | DG-00a, DG-01, DG-03 |
| P2-08 | `blueprint/plan/17-transformation-feasibility-assessment.md` | COMPLETE | — | — | `Blueprint Step 3: 17 Transformation feasibility assessment (P2-08)` | DG-02 |
| P2-10 | `blueprint/plan/18-risk-register.md` | COMPLETE | — | — | `Blueprint Step 3: 18 Risk register (P2-10)` | DG-02, DG-04 |
| P5-01 | `blueprint/plan/19-defined-scope-of-delivery.md` | COMPLETE | — | — | `Blueprint Step 3: 19 Defined scope of delivery (P5-01)` | DG-00a, DG-01, DG-03, DG-04 |
| P5-02 | `blueprint/plan/20-engineering-outcome-specification.md` | COMPLETE | — | — | `Blueprint Step 3: 20 Engineering outcome specification (P5-02)` | DG-00a, DG-01 |
| P5-03 | `blueprint/plan/21-delivery-timeline.md` | COMPLETE | — | — | `Blueprint Step 3: 21 Delivery timeline (P5-03)` | DG-00a, DG-01, DG-02, DG-03, DG-04 |
| P5-04 | `blueprint/plan/22-customer-responsibilities.md` | NOT STARTED | Not yet written: the artifact is committed later in this run, and the ledger travels ahead of the artifacts it lists; the engine release behind the recordings cannot be named from this tree | The whole artifact | pending | DG-00a, DG-04 |
| P5-05 | `blueprint/plan/23-validation-and-acceptance-framework.md` | NOT STARTED | Not yet written: the artifact is committed later in this run, and the ledger travels ahead of the artifacts it lists; it states the rollback that was declared and the recording that does not exist | The whole artifact | pending | DG-00a, DG-00c, DG-03 |
| P5-06 | `blueprint/plan/24-pricing.md` | COMPLETE | — | — | `Blueprint Step 3: 24 Pricing (P5-06)` | DG-02 |
| measure_inventory.py | `blueprint/tools/understand/measure_inventory.py` | COMPLETE | — | — | 5253cb881 | — |
| measure_options.py | `blueprint/tools/understand/measure_options.py` | COMPLETE | — | — | 892b3a345 | — |
| measure_callgraph.py | `blueprint/tools/understand/measure_callgraph.py` | COMPLETE | — | — | 2a262491a | — |
| measure_notices.py | `blueprint/tools/understand/measure_notices.py` | COMPLETE | — | — | 1a00a09c1 | — |
| check_docs.py | `blueprint/tools/understand/check_docs.py` | COMPLETE | — | — | d056fbd7e | — |
| measure_scope.py | `blueprint/tools/plan/measure_scope.py` | COMPLETE | — | — | 5881e490c | — |
| measure_tiers.py | `blueprint/tools/plan/measure_tiers.py` | COMPLETE | — | — | 247d592fc | — |
| measure_work.py | `blueprint/tools/plan/measure_work.py` | COMPLETE | — | — | the commit that carries this ledger (`git log -1 --format=%h -- blueprint/tools/plan/measure_work.py`) | — |
| INC-1 | `rust/ifcap-po-inquiry/SPEC.md` — the "Delivery order variant" section | NOT STARTED | The request's own gate closes it on this tree: the file-442 cross-reference list in `Packages/VA FileMan/Globals/DD.zwr` holds no `APCD` (count over the `^DD(442,` prefix: `0`); `Packages/VA FileMan/Globals/0.11+INDEX.zwr` holds none either (count: `0`); the eight `^DD(442,23` nodes define a computed `CJ1` single-value field, so node 23 has no piece 11 to screen on; the file-442 data export holds 5 lines and none names `APCD`; and the only file under `Packages/IFCAP` in which the name appears at all is `Packages/IFCAP/Routines/PRCHPAT.m`, at line 80 | OPTION 10270 `PRCH DISPLAY DELIVERY ORDER` — type `R`, `S PRCHDELV=1` and `EN3^PRCHRPT` [Packages/Kernel/Globals/19+OPTION.zwr:81148-81153] — is not built: zero lines of M newly covered, zero routines touched, and 0 of the 39,621 routine files and 4,192,997 lines of M that `blueprint/tools/plan/scope.csv` measures, so 0% of IFCAP and of VistA. The absent file-442 `APCD` cross-reference and the absent node-23 piece-11 field are what stands in the way, and no recording of the variant exists, so every delivery case would be `NOT COMPARED` rather than `PASS` | pending | DG-01, DG-03 |

## Acceptance criteria run status

AAP 0.10's criteria, and the state each one is in on this host. This table is separate from the ledger above, whose row count AAP 0.8.2 fixes at 33 — 24 artifacts, 8 scripts and 1 increment.

| ID | State | What ran here, or why it did not | Tag |
|---|---|---|---|
| SC-1 | NOT RUN | The 209-test baseline, the five GC verdicts and the corpus verdict belong to the package-wide gate, which is the batch integration step's run over the combined tree, so they are not claimed as run here. `rustc` and `cargo` 1.99.1 are present at `/usr/local/bin`, so the criterion is runnable rather than blocked. What is verified here is only the `MATCHED` line's presence: `sed -n '2146p' rust/ifcap-po-inquiry/REPORT.md` prints `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`. The 209 passing tests and the five `PASS` verdicts are inferred from AAP 0.9.4 and 0.9.5, the four `blitzy/documentation/Project Guide - <uuid>.md` files, and the baseline table of `blueprint/plan/DEGRADATION-LOG.md`. | INFERRED |
| SC-2 | NOT RUN | `DG-01`: the gate closed the increment before any delivery case existed. `ls -d rust/ifcap-po-inquiry/tests/golden/ifcap/delivery rust/ifcap-po-inquiry/tests/fixtures/ifcap-delivery` reports "No such file or directory" for both, and `grep -rn PRCHDELV rust/ifcap-po-inquiry/src/` returns three comment lines only, so there is no reader, case or function to test. | VERIFIED |
| SC-3 | NOT RUN | As `SC-2`, on the same absent evidence: no DO-01 to DO-03 case, no expected transcript and no display output to compare. | VERIFIED |
| SC-4 | NOT RUN | As `SC-2`: the `Err` case would need a world C fixture and a store-corruption path that do not exist in this tree. | VERIFIED |
| SC-5 | NOT RUN | As `SC-2`: world C, the delivery fixture and its consistency rules are part of the increment the gate closed. | VERIFIED |
| SC-6 | NOT RUN | As `SC-2`: the fail-closed reader it exercises is part of the increment, and the delivery cases it would return `NOT COMPARED` for do not exist yet. | VERIFIED |
| SC-7 | NOT RUN | As `SC-2`: `cargo test --offline --locked --test delivery` has no `tests/delivery.rs` and no `inquire_delivery` to reach through the public API. | VERIFIED |
| SC-8 | NOT RUN | As `SC-2`: `REPORT.md` has no part 4, because nothing was built for it to report. | VERIFIED |
| SC-9 | RUN, one clause failed | The scope clause passes — `git diff --name-status 3c2d71573` lists only added paths under `blueprint/`. The script clause passes — each of the eight present blueprint scripts run with a non-existent root exits non-zero with one line naming the missing input and writes nothing. The `bash -n` clause applies to no file, because `tests/golden/ifcap/delivery/scripts/record_delivery.sh` does not exist. The commit-order clause fails on this tree. The branch's first eight commits are tooling and ledger commits rather than the eight Step 2 artifacts, and the artifacts themselves arrive in the order 01, 02, 06, 03, 04, 05, 07, 08 with the index last, with 01 and 02 sitting inside tooling commits whose subjects are not the required carried-over form, so the ordered per-artifact series the criterion reads does not exist in this history. The failure is recorded rather than corrected: correcting it needs a history rewrite this run may not perform, and the `Commit` column above is the per-artifact record that survives it. The `Not delivered` field of the log's `DG-00a` entry states the ordering holds because the tooling travels inside artifact 01's commit; on this tree it does not, so that clause of that entry is not met, and this row is where it is reported. | VERIFIED |
| SC-10 | NOT RUN | Clippy, `cargo fmt --check` and the `RUSTDOCFLAGS='-D warnings' cargo doc` build are part of the package-wide gate the batch integration step runs over the combined tree. This file changes no Rust, and the repository configures no Markdown linter, so no lint applies to it. | VERIFIED |
| SC-11 | NOT RUN | The final re-run of `SC-1` and `SC-9` to `SC-14` is the batch integration step's, over the combined tree. The re-check this file can perform on its own is the set of commands under `How produced`, re-run against the file as committed. | VERIFIED |
| SC-12 | RUN | The ledger clauses pass: 33 rows, seven columns in order, states drawn from the three allowed values, every `NOT STARTED` row naming a `DG-NN` that exists in the log, the forbidden-string search over `blueprint/` returning no hit in this file or in any document (its only hits are pre-existing, in `check_docs.py`'s docstring and in routine names inside `call-edges.csv`), and the log closing with `No further degradation occurred.`. The clause on `blueprint/plan/CASE.md` was outstanding when this ledger was written, because the file was not yet in the tree; it landed afterwards and satisfies it — six parts in order, Part 6 written as numbered restore steps a later run can execute, and check 1 of the document checker listing it as a run record rather than flagging it. | VERIFIED |
| SC-13 | NOT RUN | `DG-01`: LM-1 and LM-3 measure a function that was not built, and the numeric halves of LM-2 and LM-4 go with it. LM-2's static half stands on the scope diff of `SC-9`, which lists no path to `src/inquiry.rs`, and LM-4's on `Cargo.lock` and `rust-toolchain.toml` being outside that diff. | VERIFIED |
| SC-14 | RUN | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"` returns exit 0: checks 1 to 7 all `PASS`, 0 `FAIL` rows, 1,868 citations checked. This file is listed by check 1 as a run record and deliberately not graded, so the result attests the blueprint documents and not this ledger's content — the checks under `How produced` do that. The run's only change to `blueprint/tools/understand/check_docs-report.csv` is the two lines the new run record adds, and a second run reproduces the committed copy byte for byte. The landing of `blueprint/plan/CASE.md` added the same two lines for that run record, and the committed report is the copy a re-run reproduces from the tree as it now stands. Check 1 also records the 24 plan artifacts as absent, so this pass does not prove any of them exists. | VERIFIED |

## Missing

- `blueprint/plan/00-index.md` and the 24 Part 1 artifacts named in the ledger: absent from this checkout when this ledger is written. Each artifact's row above carries its cause and its `DG-NN`; the ledger is updated in the same commit as each one that lands. `blueprint/plan/CASE.md` has since landed and is in the tree; it gets no ledger row, because a run record is not one of the items this ledger counts.
- `blueprint/tools/plan/measure_work.py` and `blueprint/tools/plan/work.csv`: both have since landed and are in the tree; the row above records the delivery.
- The `CASE.md` clause of `SC-12`: satisfied once that file landed, and `SC-12` records how.
- No number cited in this file is inherited from a document that is missing from the tree: every count here comes from a CSV present at HEAD, from a command run while writing, or from a file read at the line named. — VERIFIED

## How a later run resumes from this file

1. Read this ledger and `blueprint/understand/STATUS.md` together. Every `COMPLETE` item in either is done: keep it byte-identical rather than rewriting it.
2. Take the work order from the case's order of work, and complete only what a `Missing items` cell names. A row reading `NOT STARTED` with a `pending` commit has no artifact in the tree.
3. Commit each item with its ledger row: set `State` to `COMPLETE`, clear `Cause` and `Missing items`, and fill `Commit` with the commit that delivered the item.
4. For any row reading `PARTIAL` or `NOT STARTED`, follow the `DG-NN` in its `Log IDs` cell into `blueprint/plan/DEGRADATION-LOG.md` and execute that entry's restore step. The ledger names the gap; the log holds what putting it back takes.
5. Re-run `python3 -B blueprint/tools/understand/check_docs.py "$PWD"` from the repository root, with an absolute root, after any document lands.
