# Plan degradation log (BC-01)

`blueprint/plan/DEGRADATION-LOG.md` is the append-only record of every item this run could not deliver at the standard case BC-01 sets: the plan for a MUMPS-to-Rust migration that preserves behaviour byte for byte, plus the first 5% increment of that build. It is a run record, not one of the 24 Part 1 artifacts. Nothing here is an artifact of the plan; no artifact is renamed, merged or added by it; and nothing here replaces an artifact's content. A reader arrives at this file from `blueprint/plan/STATUS.md`, whose `Log IDs` column cites the entries below, and from each affected artifact, which names its entry beside its opening assumptions and open questions.

The file grows in one direction only. An entry is appended in the same commit as the degraded work it records and before the next item starts, and an existing entry is never rewritten to look better — a wrong entry is corrected by a later entry that says so. Each entry is a subsection holding a two-column table with the same eight fields in the same order, so a reader, the document checker and the acceptance criterion SC-12 can each find every field without reading prose.

## Purpose and scope

Three purposes, and nothing else. It states what was not delivered, in terms a later run can act on. It states why, quoting the command and the result that decided it rather than describing the cause in prose. And it states the restore step — the command or procurement step that puts the item back on the standard — so a later run resumes from this file instead of rediscovering the gap.

Its unit of account is the degraded item: one entry per thing this run could not deliver at the standard, whether that thing is an artifact, a script, a committed CSV, a test criterion, a recording or a version record. It does not restate what was delivered — `blueprint/plan/STATUS.md` holds the state of every artifact, script and increment, `blueprint/plan/CASE.md` holds the case record, and `blueprint/plan/00-index.md` addresses the 24 artifacts — and it does not rank, estimate or schedule the restore work.

Three declared deviations open the file, `DG-00a` to `DG-00c`. They are not failures: they are the run's own departures from the straight sequence, from the retry discipline and from the rollback rule, declared before any artifact existed so that a reader can tell a designed departure from a lost item. The entries after them, `DG-01` onwards, record what this run genuinely degraded.

## Sources read

Every source below was read directly in the checkout at HEAD, and every command quoted in this file was re-run while writing it, so each figure is measured here rather than copied from another document. The two code files are read in full rather than quoted second-hand; the dictionary and data exports are read at the keys named, because `DD.zwr` alone is far larger than the read that a targeted grep needs.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| Delivery-order option | `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` | OPTION 10270 `PRCH DISPLAY DELIVERY ORDER`, type `R`, with `K PRCHDELV` at node 15, `S PRCHDELV=1` at node 20 and `EN3^PRCHRPT` at node 25 | VERIFIED |
| Delivery-order screen | `Packages/IFCAP/Routines/PRCHRPT.m:11` | the `PRCHDELV` screen `$P($G(^(23)),U,11)="D"` that replaces `PRCHP("S")` | VERIFIED |
| Delivery-order index | `Packages/IFCAP/Routines/PRCHPAT.m:80` | the index selection that chooses `APCD` when `PRCHDELV` is set, `APCS` or `APCP` when `PRCHPC` is, and `C` otherwise | VERIFIED |
| File-442 dictionary | `Packages/VA FileMan/Globals/DD.zwr:514205-514231` | twenty-seven cross-reference definitions — AB, AC, AD, AE, AF, AG, AH, AI, AJ, AM, AM1, APC, B, C, D, E, F, G, H, I, J, K, L, M, MAPP, MCH, ST — and the absence of `APCD`, `APCS` and `APCP` | VERIFIED |
| Field 23 definition | `Packages/VA FileMan/Globals/DD.zwr` | the eight nodes of `^DD(442,23)`, whose 0-node is `LAST DIGIT OF FISCAL YEAR^CJ1` — a computed single-value field carrying no piece 11 | VERIFIED |
| New-style index export | `Packages/VA FileMan/Globals/0.11+INDEX.zwr` | no `APCD` index definition | VERIFIED |
| File-442 data export | `Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr` | five lines, no `APCD` node | VERIFIED |
| IFCAP routines naming `APCD` | `Packages/IFCAP/Routines/PRCHPAT.m` | the single file in `Packages/IFCAP` in which the name appears, at line 80 | VERIFIED |
| The crate's baseline | `rust/ifcap-po-inquiry/` | the test counts, the five GC verdicts and the corpus verdict, re-run while writing this file | VERIFIED |
| The corpus verdict line | `rust/ifcap-po-inquiry/REPORT.md:2146` | `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, unique in the file | VERIFIED |
| Recorded evidence | `rust/ifcap-po-inquiry/tests/golden/ifcap/` | five capture sets for OPTION 1901 and a 231-case corpus; no capture, case or folder for OPTION 10270 | VERIFIED |
| Step 2 index | `blueprint/understand/00-index.md` | the eight Step 2 artifacts, their IDs and the carry-over reason | VERIFIED |
| Step 2 ledger | `blueprint/understand/STATUS.md` | that all eight Step 2 rows are `COMPLETE`, and that this file holds the `DG` entries a row cites | VERIFIED |
| Version record | `blueprint/understand/01-application-inventory.md:399` | the YottaDB release recorded as `NOT VERIFIED`, with the reason at `blueprint/understand/01-application-inventory.md:402` | VERIFIED |
| Document checker | `blueprint/tools/understand/check_docs.py` | its seven checks, and that it names the four run records without grading them | VERIFIED |
| Checker report | `blueprint/tools/understand/check_docs-report.csv` | seven `PASS` summary rows, zero `FAIL` rows | VERIFIED |

## How produced

The file was written once, in this run, from three kinds of evidence: the checkout read at HEAD `fe4e021bb`, whose tree carries the eight committed Step 2 artifacts and no `blueprint/plan/` folder; the gate commands below, re-run one at a time while writing; and the crate's own baseline, re-run before the file was written so that no entry claims a degradation a broken environment would explain.

| Statement checked before any entry was written | Command | Result | Tag |
|---|---|---|---|
| The checkout is at the base commit's descendant and the tree was clean when the run started | `git log --oneline -1 3c2d71573` and `git status --porcelain` | `3c2d71573 Merge pull request #5`, an ancestor of HEAD; no output from `git status` | VERIFIED |
| A 231-case corpus is committed | `ls -d tests/golden/ifcap/corpus/CP-* tests/golden/ifcap/corpus/CE-* tests/golden/ifcap/corpus/CR-* \| wc -l` | `231`, and `manifest.tsv` holds 232 lines: a header plus 231 cases | VERIFIED |
| The corpus verdict reads as the plan assumes | `grep -c '^MATCHED 213 OF 213 IN-SCOPE CORPUS CASES$' rust/ifcap-po-inquiry/REPORT.md` | `1` | VERIFIED |
| The crate's baseline passes | `cargo test --offline --locked --no-fail-fast -- --test-threads=1` | exit 0: 169 library, 20 `tests/bridge.rs`, 8 `tests/corpus.rs`, 12 `tests/equivalence.rs` — 209 passed, none failed; GC-01 to GC-05 `PASS`; the `MATCHED` line printed | VERIFIED |
| The static gates pass | `cargo clippy --offline --locked --all-targets`, `cargo fmt --check`, `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items` | exit 0 for each | VERIFIED |
| The report the baseline writes is unchanged | `sha256sum rust/ifcap-po-inquiry/REPORT.md` | `50a067009ff7af80efd98ec7ae8906956ae72267e6f4c21c05c47cc7e4b4d8e4` before and after every run above | VERIFIED |
| The document gate passes | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"` | exit 0, 0 `FAIL` rows, seven `PASS` summaries; a re-run reproduces the committed `check_docs-report.csv` byte for byte | VERIFIED |

Two facts about that table matter to a later run. First, the pinned toolchain is present on this host — `rustc 1.99.1`, `cargo 1.99.1`, a C linker and `python3` — so the four baseline statements above are measured here and are not inherited from another document. No entry below records a missing toolchain, because none is missing. Second, the checker takes an absolute repository root: invoked as `check_docs.py .` it mis-resolves every full-path citation and returns exit 1 with 58 `FAIL` rows in check 3, none of which describes the documents; invoked with an absolute root it returns exit 0 and reproduces the committed report byte for byte. That invocation error is a usage trap, not a degradation, and it wrote nothing that survived — the committed report was restored with `git checkout -- blueprint/tools/understand/check_docs-report.csv`.

## Assumptions

- The base commit `3c2d71573` is the standard every entry is measured against, and the crate at that commit is the state a restore step returns to. — VERIFIED
- An item is degraded only where this run, or the tree it read, cannot deliver what the AAP and the request require of it. A designed exclusion of the request — a data migration, a hosting move, a new user interface, a Docker command, a recording run — is not a degradation and gets no entry; where such an exclusion leaves a claim unproven, the claim is tagged `NOT VERIFIED` and the entry that covers it says so. — VERIFIED
- The `DG` IDs below are the ones `blueprint/plan/STATUS.md` cites in its `Log IDs` column and the ones each affected artifact names beside its opening assumptions and open questions. Rule 1 requires the ledger and the log to agree, so the ID map after the entry format is the table a reviewer checks them against; a record that cites an ID for a different item is the defect, not this file. — INFERRED
- An entry that would need a parity invariant relaxed to be delivered is not an entry at all: the item becomes `NOT STARTED` instead. This file contains no such relaxation. — VERIFIED
- Where a number appears in this file it appears with the command that produced it, on the same row; no figure here is carried from an earlier artifact. — VERIFIED

## Open questions

- Whether the file-442 `APCD` cross-reference and the node-23 piece-11 field exist at the patch level `PRCHRPT.m:11` and `PRCHPAT.m:80` were written for. This is the open question that closes Increment 1, and `DG-01` states it. — NOT VERIFIED
- Which YottaDB release the recording image carries. No release string exists anywhere in the checkout, so `DG-04` records the version as unnameable and names the check that reads it. — NOT VERIFIED
- Whether the customer's recording host can produce a delivery-order recording at all, which is the difference between `DG-03` being restored by the team and it becoming a scope change. `blueprint/plan/18-risk-register.md` carries it as a risk. — NOT VERIFIED

## Entry format

Every entry below is a subsection whose identifier opens the heading, followed by one two-column table with these eight rows in this order. Nothing is omitted and no row is left to inference: a row with nothing to state says so.

| Field | What it holds |
|---|---|
| ID | `DG-00a` to `DG-00c` for the three declared deviations, then `DG-01`, `DG-02`, … for each degraded item, in the order the items were met |
| Where | the artifact, script, step or test criterion that degraded, named by the path a later run opens |
| Trigger | the command and its result on one line — for a failure, the error as it printed; for a declared deviation, the decision and the instruction it departs from |
| Standard | the requirement and the AAP or Rule section that was not met |
| Done instead | what this run delivered in its place, and what a reader should read it as |
| Not delivered, and the claims it affects | the missing item, then the artifacts, rows or criteria whose claims rest on it |
| Parity impact | `None`, or the invariant at risk named from the six the ladder may never relax: byte-for-byte output, M as the source of truth, no Rust output as an expected value, the corpus meaning of `NOT COMPARED`/`BOUNDARY`/`QUARANTINED`, fail-closed readers, and unchanged tests, captures and verdicts |
| Restore step | the command or procurement step that puts the item back on the standard, and where its result is written, so a later run executes it rather than reinventing it |

## The ID map a reviewer checks `STATUS.md` against

| ID | Item | Records that carry this ID |
|---|---|---|
| DG-00a | order of work against a straight Part 0 → Part 1 → Part 2 sequence | `CASE.md` part 5; `STATUS.md` header |
| DG-00b | the retry-once ladder | `CASE.md` part 5; `STATUS.md` header |
| DG-00c | the Increment 1 rollback rule, declared and unexplored | `CASE.md` part 5; `15-migration-strategy.md` (P4-07); `23-validation-and-acceptance-framework.md` (P5-05) |
| DG-01 | Increment 1 `NOT STARTED`: the delivery-order gate closes it | `STATUS.md` row `INC-1`; `07-requirements-traceability-matrix.md` (P3-12); `08-acceptance-criteria.md` (P4-09); `09-engineering-backlog.md` (P4-02); `13-implementation-sequencing.md` (P4-05); `16-master-test-strategy.md` (P4-10); `20-engineering-outcome-specification.md` (P5-02); `SPEC.md` "Delivery order variant"; `14-transformation-roadmap.md` (P4-06) |
| DG-02 | effort calibration rests on one data point | `STATUS.md` row `P4-04`; `10-effort-estimation.md` (P4-04); `17-transformation-feasibility-assessment.md` (P2-08); `18-risk-register.md` (P2-10); `24-pricing.md` (P5-06); `14-transformation-roadmap.md` (P4-06) |
| DG-03 | no recording of OPTION 10270 exists | `STATUS.md` row `INC-1`; `08-acceptance-criteria.md` (P4-09); `16-master-test-strategy.md` (P4-10); `23-validation-and-acceptance-framework.md` (P5-05); `14-transformation-roadmap.md` (P4-06) |
| DG-04 | the YottaDB release behind the recordings cannot be named | `STATUS.md` rows `P1-01` and `P5-04`; `blueprint/understand/01-application-inventory.md` (P1-01); `22-customer-responsibilities.md` (P5-04); `18-risk-register.md` (P2-10); `14-transformation-roadmap.md` (P4-06) |

An artifact that rests on a `PARTIAL` or `NOT STARTED` upstream names the entry here beside its assumptions and tags each affected claim `NOT VERIFIED`, which is what makes the ledger, the log and the artifact agree without copying the same text three times.


## DG-00a — The order of work departs from a straight Part 0 → Part 1 → Part 2 sequence

| Field | Content |
|---|---|
| ID | `DG-00a` |
| Where | the whole run: `blueprint/plan/CASE.md`, `blueprint/plan/STATUS.md`, this file, the Part 1 artifact commits, and the Step 4 increment |
| Trigger | Declared, not failed. The run adopts the request's order of work rather than a straight Part 0 → Part 1 → Part 2 sequence: `CASE.md` and the ledger are committed before the artifacts they report on, the seven decision-bearing artifacts (10, 13, 17, 18, 19, 08, 24) are committed before the other seventeen, and the Increment 1 gate is executed before — and, on this tree, instead of — the build it decides. No command failed; the deviation is the profile, not a fallback |
| Standard | Rule 1 orders the run's steps as Step 2 → Step 3 → Step 4 and expects each step's artifacts to follow that sequence, and AAP 0.8.1 fixes a six-step order in which the case record and the ledger open the plan side. The ordering here departs from Rule 1's step order — and from the plainest reading of AAP 0.1.1's "three deliverables in a fixed order" — by putting the records and the seven decision-bearing artifacts ahead of the artifacts they describe |
| Done instead | The order the request's RUN PROFILE fixes: the four baseline statements are run and held with no commit of their own; Part 0's eight artifacts are committed one per artifact in order 01 to 08, carrying the ledger, the four measurement CSVs, the document checker and its report inside artifact 01's commit so the branch's first eight commits are the eight Step 2 artifacts; then `CASE.md` with the ledger and this log; then the seven decision-bearing artifacts; then the gate; then the remaining seventeen in file-number order; then `blueprint/plan/00-index.md`. A stop at any point therefore leaves a decision-ready set rather than a half-built one, which is what the ordering buys and why it is declared here rather than taken silently |
| Not delivered, and the claims it affects | Nothing is undelivered, and no artifact's content depends on the order. The one claim that does depend on it is SC-9's read of `git log --reverse --oneline 3c2d715..HEAD`: the first eight commits must be the eight Step 2 artifacts in order 01 to 08, which holds only because the ledger, the CSVs, the checker and its report travel inside artifact 01's commit instead of a commit of their own |
| Parity impact | `None`. No capture, transcript, verdict, fixture or reader is touched by an ordering decision |
| Restore step | Nothing is to be restored. A later run that wants the straight sequence executes Rule 1's order in one pass — Part 0, then all 24 artifacts in file-number order, then the build — and checks the result with `git log --reverse --oneline 3c2d715..HEAD`, recording the outcome in `blueprint/plan/STATUS.md`. The order in force in this run is the one `CASE.md` part 5 states |

## DG-00b — A failed command is retried once, and a second failure moves down a level

| Field | Content |
|---|---|
| ID | `DG-00b` |
| Where | every command, script and check in the run: the four baseline statements, the eight blueprint scripts, the document checker, and the crate's build, test and static-gate commands |
| Trigger | Declared, not failed. The rule applies to any command that fails; the two whose failure would matter most are `cargo test --offline --locked --no-fail-fast -- --test-threads=1` run from `rust/ifcap-po-inquiry`, and a gate grep that returns a count other than the `0` that decides an increment |
| Standard | AAP 0.8.3 fixes the ladder: the command is retried once as it stands; a second failure moves down to L1 (reduced depth, with what was cut named), L2 (partial, with the missing parts listed in `STATUS.md` and every affected claim tagged `NOT VERIFIED`) or L3 (`NOT STARTED`, with no file written and nothing written to fill the gap — no estimate and no unmeasured count); and the move is logged here |
| Done instead | The ladder is applied as written, and one event of this run shows the discipline working. The document checker was first invoked as `python3 -B blueprint/tools/understand/check_docs.py .`, which returned exit 1 with 58 `FAIL` rows in check 3; the root cause was the relative root and not a document, and the same checker with an absolute root returned exit 0 with zero `FAIL` rows and reproduced the committed `check_docs-report.csv` byte for byte. The failing invocation's report was discarded and the committed one restored, so nothing survives from it. No rung of the ladder was entered, because the command was corrected inside the first attempt; the correction is recorded here so that no document carries a 58-failure claim |
| Not delivered, and the claims it affects | Nothing here. An entry raised under this rule names its own cut in its `Not delivered` field, so a reader meets the cut beside its cause rather than in a general rule. What the rule protects is every artifact's claim that a figure was measured rather than estimated: a failure that reached L2 would tag each affected claim `NOT VERIFIED` in the artifact that carries it, not here |
| Parity impact | `None`, and the rule may not be used to buy one. The ladder has no power over the six invariants: where moving down a level would relax byte-for-byte output, M as the source of truth, the rule that no Rust output becomes an expected value, the corpus meaning of `NOT COMPARED`/`BOUNDARY`/`QUARANTINED`, fail-closed readers, or unchanged tests, captures and verdicts, the item becomes `NOT STARTED` instead and an entry below records it |
| Restore step | For a command that fails twice, the restore step is that command itself run on a host where it can succeed: `cd rust/ifcap-po-inquiry && cargo test --offline --locked --no-fail-fast -- --test-threads=1`, then `cargo clippy --offline --locked --all-targets`, `cargo fmt --check` and `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items`, with the exit codes and counts written into `STATUS.md` against the row the failure moved down, which then returns to `COMPLETE` |

## DG-00c — The Increment 1 rollback rule, declared and left unexplored

| Field | Content |
|---|---|
| ID | `DG-00c` |
| Where | Step 4, the increment's own Rust commit; the rule itself is AAP 0.8.5, and the artifacts that state it are `15-migration-strategy.md` (P4-07) and `23-validation-and-acceptance-framework.md` (P5-05) |
| Trigger | Declared, not triggered. The rollback begins on a failing acceptance criterion after the increment's Rust commit is made; the gate closed the increment before any Rust commit existed, so no criterion was ever in a position to fail and the rule was never exercised. `git diff --name-status 3c2d71573 -- rust/ifcap-po-inquiry/src rust/ifcap-po-inquiry/tests` produces no output, which is the state the rule would have restored |
| Standard | AAP 0.8.5: the unit reverted is the separate Rust commit, reverted to the crate's baseline at `3c2d715`; SC-1 is re-run afterwards to confirm the crate is as it was; the fixture and expected-output files are kept only if SC-1 passes with them present; the `SPEC.md` section and the expected outputs are kept when completed, because they are evidence about the source and not about Rust; and the increment is marked `PARTIAL` with an entry here naming the failed criterion |
| Done instead | Nothing was reverted, because nothing was written. The crate stands byte-identical to its baseline, which is the outcome the rule aims at, reached without the rollback rather than by it. The rule's correctness therefore rests on reasoning rather than on a rehearsal, and a later run must not read its presence in the plan as evidence that it has been tested |
| Not delivered, and the claims it affects | An exercised rollback, and with it any evidence that the rule works. The claims that lean on it are the rollback passages of `15-migration-strategy.md` (P4-07) and `23-validation-and-acceptance-framework.md` (P5-05), which state a procedure this run never ran; both describe it as planned rather than as verified |
| Parity impact | `None`. The rule exists to protect these invariants — it keeps a red or half-built tree from being left behind and re-runs the baseline after a revert — and no invariant is relaxed by not reaching it |
| Restore step | No state needs restoring: confirm the baseline with `git diff --name-status 3c2d71573 -- rust/ifcap-po-inquiry/src rust/ifcap-po-inquiry/tests` (no output) and `cargo test --offline --locked --no-fail-fast -- --test-threads=1` (exit 0, 209 passed). A later run that builds an increment and then fails a criterion executes AAP 0.8.5 in order — revert the increment's Rust commit, re-run SC-1, keep or drop the fixture and expected-output files by the result, mark the increment `PARTIAL` — and appends the outcome here as a new entry, leaving this entry as the record that the rule was declared before it was used |

## DG-01 — Increment 1 is `NOT STARTED`: the delivery-order gate closes it

OPTION 10270 `PRCH DISPLAY DELIVERY ORDER` — type `R`, `S PRCHDELV=1` at node 20 and `EN3^PRCHRPT` at node 25 of `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` — is the increment the request's Build section names. With `PRCHDELV` set, the routine replaces the lookup screen with `$P($G(^(23)),U,11)="D"` at `Packages/IFCAP/Routines/PRCHRPT.m:11` and selects the `APCD` index instead of `C` at `Packages/IFCAP/Routines/PRCHPAT.m:80`. Both of the definitions that variant depends on are absent from this tree, and the request orders the gate before any code: where the definition is not in `Packages/`, the run records that and writes no Increment 1 code.

| Gate check | Command | Result at HEAD | Tag |
|---|---|---|---|
| `APCD` among file 442's cross-references | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0`: the twenty-seven definitions at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` run AB, AC, AD, AE, AF, AG, AH, AI, AJ, AM, AM1, APC, B, C, D, E, F, G, H, I, J, K, L, M, MAPP, MCH, ST, and none of `APCD`, `APCS` or `APCP` is among them | VERIFIED |
| `APCD` in the new-style index export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The field at node 23 piece 11 | `grep '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` | eight nodes, the first of them `^DD(442,23,0)="LAST DIGIT OF FISCAL YEAR^CJ1^^ ; ^S X="""" F I=1:1 Q:+X=X S X=$E($P(^PRC(442,D0,0),""-"",2),I) I +X=X"`, a computed field whose value is taken from `^PRC(442,D0,0)` rather than stored at node 23: the definition holds no piece 11 for the screen to test, and the file-442 export carries no record at all | VERIFIED |
| `APCD` in the file-442 data | `wc -l < "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` and `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` | `5` lines in total, `0` of them naming `APCD` | VERIFIED |
| Where the name appears at all | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` alone, at `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |

| Field | Content |
|---|---|
| ID | `DG-01` |
| Where | Step 4 of the case, and the artifacts it would have produced: `rust/ifcap-po-inquiry/src/inquiry.rs` (`inquire_delivery`), `src/lib.rs`, `src/golden.rs` (a `delivery/` reader), `tests/delivery.rs`, `tests/equivalence.rs` part 4, `tests/fixtures/ifcap-delivery/**`, `tests/golden/ifcap/delivery/**`, `REPORT.md` part 4, `RUNNING.md` and the `Cargo.toml` test target |
| Trigger | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` returns `0` where the variant needs the definition it would select, and the four companion checks in the table above return `0`, eight nodes with no piece 11, `5` lines with `0` `APCD`, and the single hit in `PRCHPAT.m` |
| Standard | The request's Build section and AAP 0.5.3 and 0.7.3: port OPTION 10270 and prepare its parity evidence as option 1901 was proven, with the gate executed first and the increment built when the gate passes; and the acceptance criteria that prove that build, SC-2 to SC-8 and SC-13, whose pass bars assume the case files, the function and the fixture exist |
| Done instead | The gate's own record: this entry, the `NOT STARTED` row for `INC-1` in `blueprint/plan/STATUS.md`, and the same result stated for the source contract in the "Delivery order variant" section of `rust/ifcap-po-inquiry/SPEC.md`, which the case permits as its only crate change and which also records that it supersedes the 10270 rejection at `rust/ifcap-po-inquiry/SPEC.md:53` for this increment only. No Rust file is created, changed or reverted, so the increment's deliverable size is zero lines of M newly covered and zero routines touched, measured rather than projected |
| Not delivered, and the claims it affects | Everything the increment would have produced: `inquire_delivery` and the parameterised screen and index in the existing flow; the hand-derived expected transcripts for DO-01 to DO-03 and the fixture world they would run on; the fail-closed `delivery/` reader; `tests/delivery.rs`; `REPORT.md` part 4; the `RUNNING.md` recording section. SC-2 to SC-8 and SC-13 are `NOT RUN` with this ID. The claims that rest on it are the Increment 1 rows of `08-acceptance-criteria.md` (P4-09), `07-requirements-traceability-matrix.md` (P3-12), `09-engineering-backlog.md` (P4-02), `13-implementation-sequencing.md` (P4-05) and `16-master-test-strategy.md` (P4-10); the LM-1 and LM-3 values of `20-engineering-outcome-specification.md` (P5-02); and the second calibration point `DG-02` records the absence of |
| Parity impact | `None`, and this entry is the case where the gate protects an invariant rather than relaxing one. Building the increment would have required inventing the `APCD` definition in order to write the fixture's nodes and to derive the expected transcripts by hand. Inventing it would have made a Rust-side guess the source of truth for the original, and would have made expected output depend on the port — the second and third of the six invariants. The ladder's prohibition on filling a gap with an estimate is what keeps the increment honest, and no capture, transcript, verdict, reader or test is touched by it |
| Restore step | Obtain the file-442 `APCD` cross-reference and the node-23 piece-11 field at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `Packages/IFCAP/Routines/PRCHPAT.m:80` were written for, and add them under `Packages/` as the dictionary and data export carry the rest of file 442. Then re-run the five gate checks in the table above and require `grep -rl 'APCD' Packages/IFCAP` to name the new definition as well as `PRCHPAT.m`; when they pass, build the increment in the request's order — the fixture and the hand-derived expected outputs first, in their own commit, the Rust changes second — and append a new entry here recording the gate's reversal and the commit SHAs. While the checks return what they return now, the increment stays `NOT STARTED` |

## DG-02 — Effort calibration rests on one data point, not two

| Field | Content |
|---|---|
| ID | `DG-02` |
| Where | `blueprint/plan/10-effort-estimation.md` (P4-04), `blueprint/tools/plan/measure_tiers.py` and its committed `blueprint/tools/plan/tiers.csv`; the artifacts that read them are `24-pricing.md` (P5-06), `17-transformation-feasibility-assessment.md` (P2-08) and `18-risk-register.md` (P2-10) |
| Trigger | The gate result `DG-01` records: `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` returns `0`, so Increment 1 produced no port, no test, no capture and therefore no effort observation to calibrate against |
| Standard | AAP 0.11.2: the calibration is the effort of option 1901 and of Increment 1, taken from the repository history and the four Project Guides — two measured points, the second being the increment the Build section names |
| Done instead | A one-point calibration, stated as such rather than described as two. Option 1901 is a measured data point — five routines, 455 lines of M, a source contract, a read-only port and a corpus proving 213 matching cases — and Increment 1 is not a data point at all. The tier contingencies PI-6 carry the work a second point would otherwise do, every estimate is given as a low/base/high range, and the tier assignment is auditable from `tiers.csv`, so a reader can move a single option between tiers and see the estimate move |
| Not delivered, and the claims it affects | A second calibration point: the increment's own effort, recorded in the units `measure_work.py` writes to `work.csv`. Every extrapolation that a second point would support is missing with it, above all the step from Tier 1 evidence to a Tier 2 or Tier 3 estimate, where a wide error is possible. The claims that rest on it are the effort ranges of `10-effort-estimation.md` (P4-04), the price ranges of `24-pricing.md` (P5-06), the feasibility conclusion per tier in `17-transformation-feasibility-assessment.md` (P2-08), and the misestimate risk in `18-risk-register.md` (P2-10), which carries it because this entry leaves it open |
| Parity impact | `None`. This is an estimation basis, not evidence: no capture, transcript, verdict or reader depends on it, and no parity claim rests on a tier assignment |
| Restore step | When the `APCD` definitions arrive and the increment is built as `DG-01`'s restore step sets out, record its effort in the units `measure_work.py` writes to `blueprint/tools/plan/work.csv`, append it as the second calibration point in `10-effort-estimation.md` (P4-04) with the same low/base/high treatment option 1901 gets, re-run `measure_tiers.py` and `measure_work.py` so `tiers.csv` and `work.csv` stay the single source of the quantities, and re-derive the low/base/high table of `24-pricing.md` (P5-06) from them. A later run that adds neither point has not repaired this entry |

## DG-03 — No recording of OPTION 10270 exists, so every delivery case is `NOT COMPARED`

| Field | Content |
|---|---|
| ID | `DG-03` |
| Where | the evidence chain of AAP 0.9.2, step 3 — a recording of the original: `rust/ifcap-po-inquiry/tests/golden/ifcap/delivery/**` (absent) and `rust/ifcap-po-inquiry/tests/fixtures/ifcap-delivery/**` (absent), which are what SC-2 and SC-3 compare against |
| Trigger | `ls -d tests/golden/ifcap/delivery tests/fixtures/ifcap-delivery` prints `No such file or directory` for both paths, and `grep -rn 'PRCHDELV' src/ --include='*.rs'` returns three comment lines only — `src/inquiry.rs:398`, `src/inquiry.rs:688` and `src/inquiry.rs:715` — so no reader, case or function for the variant exists anywhere in the crate |
| Standard | AAP 0.9.2's evidence chain, in which a recording of the original is what a ported transcript is compared against, and SC-2 and SC-3, whose pass bars are a byte-equal transcript and returned value for DO-01 to DO-03 |
| Done instead | Every delivery case is `NOT COMPARED` by rule, and no `PASS` is claimed for any of them. No recording was made or replayed in this run: the request forbids a Docker command and a recording run, and places recording with the team on its own host. What this run verified about the recordings it does have needs no container and is reported on its own — the five OPTION 1901 capture sets and the 231-case corpus are present, their `SHA256SUMS` cover every file they list, every `meta.txt` carries its required keys, every recorded context equals the stub context, and the readers reject a mutated copy, which the corpus tests exercise |
| Not delivered, and the claims it affects | A recording of OPTION 10270's display, and with it any byte-for-byte parity claim for the increment — which is a second, independent reason the increment cannot be proven even if `DG-01` were repaired by code alone. The claims that rest on it are the delivery rows of `16-master-test-strategy.md` (P4-10), the acceptance process in `23-validation-and-acceptance-framework.md` (P5-05), and the Increment 1 criterion in `08-acceptance-criteria.md` (P4-09), which is the gate result rather than a parity verdict |
| Parity impact | `None`, and the entry states the invariant it preserves rather than trades: a case with no recording is `NOT COMPARED`, never `PASS`. A `MATCHED` corpus case of 213 in-scope cases stays what it is because nothing here touches it, and the `BOUNDARY` and `QUARANTINED` classes keep their corpus meaning |
| Restore step | On the team's recording host, and after the `APCD` definitions of `DG-01` are in place, record the variant under the corpus conventions: `load_corpus.sh`, then `record_corpus.sh` twice per case on a fresh container from the recording snapshot so a two-run identity check is possible, then `check_corpus.sh`, with `SHA256SUMS` published last. Commit the result under `rust/ifcap-po-inquiry/tests/golden/ifcap/delivery/` as `DO-01` to `DO-03`, with `PRCHDELV` set for each session, then re-run `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` and append an entry here recording the verdicts. Until that happens the three cases report `NOT COMPARED` |

## DG-04 — The YottaDB release behind the recordings cannot be named

| Field | Content |
|---|---|
| ID | `DG-04` |
| Where | the version record of `blueprint/understand/01-application-inventory.md` (P1-01), and the customer-owned environment upgrade the project asks for in `blueprint/plan/22-customer-responsibilities.md` (P5-04) |
| Trigger | `grep -rn 'YottaDB r[0-9]' --include='*.md' --include='*.txt' rust/ifcap-po-inquiry` finds no match, and `cat rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/meta.txt` names the image tag, the image digest, the source revision, the snapshot, the entry point and the context, and no release string. Nothing in `Packages/` or `blitzy/documentation/` records one either, where `yottadb` appears only as a command name |
| Standard | AAP 0.3 places two version upgrades in scope for the plan and requires the current version of each with its source, the target version or the rule that chooses it, and the acceptance check that proves parity survives the move; for the second of the two it names "the YottaDB release behind `worldvista/vehu:202609`". Artifact 01 is where the current version is to be recorded and P5-04 where the upgrade is to be named |
| Done instead | The version evidence that does exist: the image tag and digest, the snapshot id and the command line that starts a session, recorded as the component's version evidence; and the release itself marked `NOT VERIFIED` with the reason, at `blueprint/understand/01-application-inventory.md:399` and `blueprint/understand/01-application-inventory.md:402`. P5-04 carries the upgrade as a customer-owned environment change whose target release follows from the customer's choice of recording image, with a re-record of the captures on the new release as the check that must precede any parity claim resting on it. No upgrade is executed in this run, as the request requires: nothing is installed, replaced or pinned differently, and `rust-toolchain.toml` and `Cargo.lock` stay byte-identical |
| Not delivered, and the claims it affects | The current release string, and with it a pinned target release for the upgrade. The claims that rest on it are the YottaDB row of artifact 01's version table (P1-01), the upgrade record of `22-customer-responsibilities.md` (P5-04), and any statement about an engine change in `18-risk-register.md` (P2-10), which can say that a later release is a risk without being able to say which release is current |
| Parity impact | `None` for this run, because no parity claim rests on the release. The captures were made inside the image and are compared byte for byte, so the release is a property of the recording host rather than an input to any verdict; a release change invalidates them only when a re-record on the new release shows different bytes, which is the check P5-04 makes the precondition of any claim |
| Restore step | On the recording host, read the release from a container started from the recording image — `yottadb -version`, or the release string in `/home/vehu/etc/env` — and record it in artifact 01's component table in place of the `NOT VERIFIED` row, and in P5-04 beside the upgrade it authorises, quoting the command and its output as the row's evidence. Then re-run `python3 -B blueprint/tools/understand/check_docs.py "$PWD"` from the repository root so the new figure is graded, and append an entry here recording the release and the check |

## Everything else stands

Beyond the three declared deviations and the four entries above, nothing recorded here degraded, and the evidence that stands is the evidence no entry contradicts: the eight Step 2 artifacts are committed and marked `COMPLETE` in `blueprint/understand/STATUS.md`; the document gate returns exit 0 with zero `FAIL` rows over the eight artifacts and both indexes; the crate's baseline passes at 209 tests with the five GC verdicts `PASS`, the `MATCHED` line unique in `REPORT.md`, and `REPORT.md` byte-identical before and after every run; and the four baseline statements of AAP 0.9.4 are `VERIFIED` on this host, not deferred.

The state of the 24 Part 1 artifacts, the eight measurement scripts and Increment 1 is written once, in `blueprint/plan/STATUS.md`, one row each, and never here. A row that ends `PARTIAL` or `NOT STARTED` carries an entry of its own above the closing line; a row whose `Log IDs` cell names an entry of this file resolves to that entry, and the ID map above is the table to check the two against.

This file grows only by insertion above the line below. A later run that restores one of the items above appends its own entry — the command, its result, and the artifact whose row it changes — rather than editing the existing entry, so that the record of what was degraded and the record of what repaired it can both be read.

No further degradation occurred.
