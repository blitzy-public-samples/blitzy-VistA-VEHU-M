# 23 Validation and acceptance framework (P5-05)

This artifact states how the migration's evidence is produced, reviewed and turned into a recorded acceptance decision. It is the only file in the set that owns that decision: the criteria the decision applies are `blueprint/plan/08-acceptance-criteria.md`'s (P4-09), the way each piece of evidence is produced and graded is `blueprint/plan/16-master-test-strategy.md`'s (P4-10), and which of the producers is the customer is `blueprint/plan/22-customer-responsibilities.md`'s (P5-04). This file joins the three and states the act that closes them.

Acceptance is a **recorded, deliberate act**. It is taken by a named reviewer, against a named criterion, on evidence a reader can open, and it exists only once it has been written into the crate's acceptance record. It is never inferred from a green check, from a passing suite, from a plan, from a report or from the absence of a complaint. A plan that is complete is a plan; a suite that passes is evidence; neither is an acceptance.

The record today states the opposite of an acceptance, and nothing in this artifact changes it. The crate's acceptance record opens at `rust/ifcap-po-inquiry/SPEC.md:4084` and its verdict reads `Not accepted.` at `rust/ifcap-po-inquiry/SPEC.md:4086`; the crate's report carries the same verdict at `rust/ifcap-po-inquiry/REPORT.md:2698`; and the three fields the record has to carry — the date, the image digest and the snapshot id — are empty at `rust/ifcap-po-inquiry/SPEC.md:4094-4096`. What follows is the framework that fills that record, not a filling of it.

## Purpose and scope

Six questions, each answered in one section, and nothing else.

| Section | The question it answers | Tag |
|---|---|---|
| 1 | What evidence must exist before an acceptance can be considered, where does each item live, and who produces it? | VERIFIED |
| 2 | What is the acceptance process, in the order it is performed, and what does acceptance not consist of? | VERIFIED |
| 3 | How is each verdict the harness can produce handled at the moment of acceptance? | VERIFIED |
| 4 | What can, and what cannot, be accepted from the run that produced this plan? | VERIFIED |
| 5 | When does a review open, how long does a reviewer have to record a decision, and what can the decision be? | VERIFIED |
| 6 | What happens to a rejected item or to a condition attached to an acceptance? | VERIFIED |
| 7 | Which parts of validation are the customer's, and what happens when the customer's part is missing? | VERIFIED |

Three boundaries keep this file from growing into its siblings. It **states the criteria of nothing**: an acceptance criterion is a row of artifact 08, keyed `AC-INC-1-<NN>` for the increment and `AC-WP-IFCAP-<family>` for a work package (`blueprint/plan/08-acceptance-criteria.md:100`), and this file cites those IDs without restating or extending them. It **produces no evidence**: the five capture verdicts, the corpus line, the digest list and the offline gate are the harness's and the team's, and section 1 names where each one lives instead of re-deriving it. It **measures no quantity**: the repository totals are `blueprint/tools/plan/scope.csv`'s, the tier and work-package quantities are `tiers.csv`'s and `work.csv`'s, and the document gate's own result is `blueprint/tools/understand/check_docs-report.csv`'s, so a re-run of the script that owns each corrects every citation at once (CC-4).

It is also silent on four things by design. It sets **no calendar date and no elapsed-time window**, because the plan carries none: a review window opens on a milestone of `blueprint/plan/14-transformation-roadmap.md:220`, never on a date. It states **no price, discount or term** — those are `blueprint/plan/24-pricing.md`'s and this file contains no commercial figure. It **names no reviewer**, because nobody answers while the plan runs: the reviewer is a role here and a name the customer supplies, which is `blueprint/plan/22-customer-responsibilities.md:87`'s `P-04`. And it **takes no decision**: every state this file records is a state another file already reported, and each is cited rather than judged.

## Sources read

Each source was opened in this checkout while the artifact was written, at the line, row or cell named.

| Source | Path and line | What it supplied | Tag |
|---|---|---|---|
| The verdict vocabulary | `rust/ifcap-po-inquiry/tests/equivalence.rs:621` | `MATCH`, `MISMATCH`, `BOUNDARY` and `QUARANTINED` at `:621-624`, `VERDICT_COLUMNS` at `:647`, and `NOT_COMPARED` at `:93` — the five verdicts section 3 handles | VERIFIED |
| The run-failure order and the single report writer | `rust/ifcap-po-inquiry/tests/equivalence.rs` | `run_failures` at `rust/ifcap-po-inquiry/tests/equivalence.rs:1531` and the one writer of the report, `equivalence_report`, at `:1937` | VERIFIED |
| The recorded verdicts | `rust/ifcap-po-inquiry/REPORT.md` | the five `- Verdict: PASS` lines at `rust/ifcap-po-inquiry/REPORT.md:2083`, `:2090`, `:2097`, `:2104` and `:2111`; the recording-run line at `:2137`; the per-case table header at `:2148`; the single corpus line at `:2146`; the acceptance record at `:2698` | VERIFIED |
| The crate's acceptance record | `rust/ifcap-po-inquiry/SPEC.md` | the heading at `rust/ifcap-po-inquiry/SPEC.md:4084`, the verdict `Not accepted.` at `:4086`, the three empty fields at `:4094-4096`, and the Increment 1 gate record at `:4100` | VERIFIED |
| The Step 3 ledger | `blueprint/plan/STATUS.md` | the `P5-05` row at `blueprint/plan/STATUS.md:92`, the `INC-1` row at `:102`, the criteria run status at `:110-123`, and the resume rule at `:136` | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | the ID map at `blueprint/plan/DEGRADATION-LOG.md:87-93`, `DG-00c` at `:124`, `DG-01` at `:137` and `DG-03` at `:173` | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | the rule that a criterion reads `NOT RUN` until its command has run at `blueprint/plan/CASE.md:75`, and the record at `:241` that the pinned toolchain was expected absent and was present | VERIFIED |
| The criteria | `blueprint/plan/08-acceptance-criteria.md` | that acceptance is this artifact's act at `blueprint/plan/08-acceptance-criteria.md:7`, the increment's six criteria at `:100-105`, and the work-package criteria from `:159` | VERIFIED |
| The test strategy | `blueprint/plan/16-master-test-strategy.md` | that it accepts nothing and that acceptance is the recorded act here at `blueprint/plan/16-master-test-strategy.md:5`; the four layers, the front door and the fail-closed list it states | VERIFIED |
| The backlog's identifier forms | `blueprint/plan/09-engineering-backlog.md` | epic `WP-IFCAP-<family>`, story `ST-<family>-<IEN>`, `INC-1`, security story `SEC-NN` and task `<story>-T<letter>` at `blueprint/plan/09-engineering-backlog.md:91`, and the four migrated-code findings at `:228-231` | VERIFIED |
| The four limits | `blueprint/plan/20-engineering-outcome-specification.md` | the table of `LM-1` to `LM-4` at `blueprint/plan/20-engineering-outcome-specification.md:125` | VERIFIED |
| The customer's obligations | `blueprint/plan/22-customer-responsibilities.md` | `P-01` to `P-07` from `blueprint/plan/22-customer-responsibilities.md:87`, and which of them are met on this tree | VERIFIED |
| The milestones | `blueprint/plan/14-transformation-roadmap.md` | the milestone set at `blueprint/plan/14-transformation-roadmap.md:220`, `M-01` verified and `M-02` inferred, `M-09` stated as readiness and never as acceptance at `:238` | VERIFIED |
| The repository totals | `blueprint/tools/plan/scope.csv` | `S-01` `39621` routine files at `blueprint/tools/plan/scope.csv:2` and `S-02` `4192997` lines of M at `:3`, against which the increment's zero size is stated | VERIFIED |
| The tier and work-package quantities | `blueprint/tools/plan/tiers.csv`, `blueprint/tools/plan/work.csv` | the `TOTAL` row at `blueprint/tools/plan/tiers.csv:636` and the `TOTAL` row at `blueprint/tools/plan/work.csv:639` reading `packages=18 unassigned=0` | VERIFIED |
| The document gate | `blueprint/tools/understand/check_docs.py`, `blueprint/tools/understand/check_docs-report.csv` | the check names at `blueprint/tools/understand/check_docs.py:190` and the seven `SUMMARY` rows the checker writes, one per check, in `blueprint/tools/understand/check_docs-report.csv` | VERIFIED |
| The fixed session identity | `rust/ifcap-po-inquiry/src/inquiry.rs`, `rust/ifcap-po-inquiry/src/golden.rs` | `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117`, `validate_context` at `rust/ifcap-po-inquiry/src/golden.rs:516` and the exit input at `:89` — what CC-1 puts behind every evidence item's session | VERIFIED |

## How produced

Every command below ran in this checkout from `rust/ifcap-po-inquiry/` with `RUSTUP_AUTO_INSTALL=0` set, unless its row names the repository root. The pinned toolchain is present on this host — `rustc 1.99.1` and `cargo 1.99.1` — so the rows that need it state a measured result rather than a quote.

| Step | Method | Result | Tag |
|---|---|---|---|
| The criteria read, not restated | `blueprint/plan/08-acceptance-criteria.md` read at its increment section and its work-package table | the six increment criteria `AC-INC-1-01` to `AC-INC-1-06` and the work-package criterion key `AC-WP-IFCAP-<family>`, which sections 1, 2 and 4 cite by ID | VERIFIED |
| The verdict vocabulary read at source | `rust/ifcap-po-inquiry/tests/equivalence.rs` lines `621` to `647` opened | the four corpus verdicts, `NOT_COMPARED`, the four class labels and the five `VERDICT_COLUMNS`, which section 3 quotes | VERIFIED |
| The whole suite, serially | `cargo test --offline --locked --no-fail-fast -- --test-threads=1` | exit status `0`: `169` library tests, `20` in `tests/bridge.rs`, `8` in `tests/corpus.rs` and `12` in `tests/equivalence.rs`, `209` passed and `0` failed | VERIFIED |
| The parity verdicts and the corpus line | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` | exit status `0`, `12` passed; `GC-01 PASS` to `GC-05 PASS`, then `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` | VERIFIED |
| The report is not rewritten by a run | `sha256sum REPORT.md` before and after every run above | `50a067009ff7af80efd98ec7ae8906956ae72267e6f4c21c05c47cc7e4b4d8e4` on both sides, so the runs rewrote the committed report byte for byte | VERIFIED |
| The static gates | `cargo clippy --offline --locked --all-targets`, `cargo fmt --check` and `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items` | exit status `0` for each | VERIFIED |
| The recording's integrity, as a reader sees it | the case-folder count, the line count of `SHA256SUMS`, the two identity tokens of `run-summary.txt` and the line count of `manifest.tsv`, from the crate root | `231` case folders, `465` digest lines, `runs=IDENTICAL` and `exports=IDENTICAL` each present once, and a `232`-line manifest — a header plus `231` cases | VERIFIED |
| The single quarantined case | `grep -c QUARANTINED tests/golden/ifcap/corpus/run-summary.txt` | `1`, the case section 3 hands to the review work it carries | VERIFIED |
| The gate record exists | `grep -n 'Delivery order variant' rust/ifcap-po-inquiry/SPEC.md`, from the repository root | one match, at `rust/ifcap-po-inquiry/SPEC.md:4100`, which is the destination `DG-01` assigns | VERIFIED |
| The document gate runs | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"`, from the repository root | exit status `0`; checks 1 to 7 `PASS` with `0` `FAIL` rows, and this file's own row is rewritten by the run that grades it | VERIFIED |
| Prohibitions checked | searches of this file for the three placeholder strings, the calendar-date pattern, a currency amount and a credential value | no match for any of them; section 5's windows carry no date and no month name, and no reviewer is named | VERIFIED |

## Assumptions

- Acceptance is an act and not a state of the evidence: the same evidence can be reviewed twice and accepted once, and no run of any command moves an item into acceptance. The unit it acts on is an item with a criterion — the increment `INC-1`, a work package `WP-IFCAP-<family>` behind its `AC-WP-IFCAP-<family>` criterion, or the document set behind `SC-9`, `SC-12` and `SC-14` — and an item with no criterion has nothing to accept against. — VERIFIED
- An evidence item must be openable by a reviewer without running anything, which is why section 1's form column admits only a commit, a report line, a CSV row, a capture folder or a checker row, and why the chain has one front door (CC-4): `rust/ifcap-po-inquiry/src/golden.rs` is the only reader of a capture or corpus file and `rust/ifcap-po-inquiry/tests/equivalence.rs:1937` is the only writer of the report, so an item that reached a reviewer by another reader is not evidence about the port. — VERIFIED
- No acceptance evidence may rest on a caller-supplied identity (CC-1): every session behind an evidence item ran under `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117`, and a capture whose recorded context differs is refused by `rust/ifcap-po-inquiry/src/golden.rs:516` rather than compared. — VERIFIED
- The audit trail an acceptance relies on is the commit plus the three run records (CC-2): an acceptance with no ledger row in `blueprint/plan/STATUS.md` and no entry in `blueprint/plan/DEGRADATION-LOG.md` is not recorded, whatever the reviewer intended. — VERIFIED
- The package-wide gates — the `209`-test suite, clippy, the format check and the documentation build — were run on this host, and the ledger records `SC-1`, `SC-10` and `SC-11` `RUN` with their results at `blueprint/plan/STATUS.md:110`, `:119` and `:120`; the toolchain is present here, so those criteria are runnable rather than blocked. What remains outstanding, owed by the team, is `SC-11`'s re-execution of the same set over the combined tree — the tree the whole delivery's changes have been merged onto — which is the clause `SC-11` itself carries, and the runs made on this tree alone while this plan was written are stated in "How produced" and rest no acceptance on their own. — VERIFIED
- Where an upstream item is `PARTIAL` or `NOT STARTED`, every claim here that rests on it is tagged `NOT VERIFIED` and names the missing item, and the item is listed under Missing. — VERIFIED
- This artifact is annotated by three log entries, named here so that a designed departure is not mistaken for a lost item: `DG-00a`, the run's order of work; `DG-00c`, the rollback rule declared and unexplored, which section 6 states for the acceptance record's sake; and `DG-03`, the absent recording of OPTION `10270` (`blueprint/plan/DEGRADATION-LOG.md:124`, `:173`). None relaxes a parity invariant. — VERIFIED

## Open questions

- Whether the two reviewers `P-04` requires are named before the first window of section 5 opens. Until they are, an acceptance cannot be taken by anyone: the decision is theirs to record and no one else may take it. — NOT VERIFIED
- Whether the customer accepts the plan's scope and its four exclusions, which is `P-05`'s decision (b): until that answer arrives, the acceptance process is stated and unexercised for the delivery as a whole. — NOT VERIFIED
- Whether the file-442 `APCD` cross-reference is supplied so that `DG-01`'s gate can be re-run, the node-23 piece-11 field the screen reads being present already as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`), which decides whether Increment 1 ever has a build to accept at all. — NOT VERIFIED
- Whether the customer's recording host can produce a recording of OPTION `10270`'s display, which `DG-03` records as absent and which decides whether any delivery case ever leaves `NOT COMPARED`. — NOT VERIFIED
- Whether a recording made on a new YottaDB release supersedes the committed captures without a second comparison against the old release. The check the plan fixes is a re-record under the committed procedure before any parity claim rests on the new release, and `DG-04` records that the current release cannot be named from this tree. — NOT VERIFIED

## 1 Required evidence

An evidence item is a thing a reviewer can open without running anything. Each row below names the criterion or test that produced it, the file or line it lives in, who produces it, the form it takes, and the state it is in on this tree. A row whose state is `NOT VERIFIED` is an item the acceptance cannot do without and does not yet have.

### 1.1 The items

| ID | Evidence item | Criterion or test that produced it | Where it lives | Producer | Form | State on this tree | Tag |
|---|---|---|---|---|---|---|---|
| `EV-01` | The five capture verdicts | `SC-1`, the run of `tests/equivalence.rs` | `rust/ifcap-po-inquiry/REPORT.md:2083`, `:2090`, `:2097`, `:2104`, `:2111` | Blitzy engineering, through the harness | `REPORT.md` line | five `- Verdict: PASS` lines, re-observed by a run of the target made on this tree | VERIFIED |
| `EV-02` | The corpus match line | `SC-1`, the same run | `rust/ifcap-po-inquiry/REPORT.md:2146` | Blitzy engineering, through the harness | `REPORT.md` line, unique in the file | printed by a run made on this tree, and the committed copy holds exactly one such line | VERIFIED |
| `EV-03` | The per-case verdicts behind that line | `SC-1`, the same run | the table from `rust/ifcap-po-inquiry/REPORT.md:2148` | Blitzy engineering, through the harness | `REPORT.md` table | present for every case, each with its class and its first differing line | VERIFIED |
| `EV-04` | The recording run the corpus is judged against | `SC-1`, read from the recording's own `run-summary.txt` | `rust/ifcap-po-inquiry/REPORT.md:2137` | the recording team, read by the harness | `REPORT.md` line carrying the image digest, the snapshot id, the context, `exports=IDENTICAL` and `runs=IDENTICAL` | present | VERIFIED |
| `EV-05` | The digest list over every recorded file | the capture reader's digest check, `sha256_hex` | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/SHA256SUMS` | the recording team | capture folder file | present, `465` lines, counted here | VERIFIED |
| `EV-06` | The two-run identity of the recording | the committed recording procedure | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/run-summary.txt` | the recording team | capture folder file | `runs=IDENTICAL` and `exports=IDENTICAL`, each present once | VERIFIED |
| `EV-07` | The disposition of the one quarantined case | the harness's run summary | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/run-summary.txt` | the recording team, graded by the harness | capture folder file | one case marked `QUARANTINED`, which section 3 hands to review work | VERIFIED |
| `EV-08` | The offline gate | `SC-1`, the target `tests/corpus.rs` | `cargo test --offline --locked --test corpus` | Blitzy engineering | test result | `8` tests pass with no container, no Docker command and no recording script | VERIFIED |
| `EV-09` | The repository totals the increment's size is stated against | `SC-14` check 5, and the increment's size criterion | `blueprint/tools/plan/scope.csv:2-3` | Blitzy engineering | CSV row | `S-01` `39621` routine files and `S-02` `4192997` lines of M, as measured | VERIFIED |
| `EV-10` | The tier and work-package quantities an acceptance of a package is judged against | the three plan measurements | `blueprint/tools/plan/tiers.csv:636` and `blueprint/tools/plan/work.csv:639` | Blitzy engineering | CSV row | the two `TOTAL` rows, `619` type R options over `18` packages with none unassigned | VERIFIED |
| `EV-11` | The document check | `SC-14` | `blueprint/tools/understand/check_docs-report.csv`, which closes with one `SUMMARY` row per check | Blitzy engineering | checker report row | seven `SUMMARY` rows, each `PASS`, and no `FAIL` row anywhere in the report | VERIFIED |
| `EV-12` | The Increment 1 gate record | `AC-INC-1-01` to `AC-INC-1-05` | `rust/ifcap-po-inquiry/SPEC.md:4100`, `blueprint/plan/DEGRADATION-LOG.md:137` and `blueprint/plan/STATUS.md:102` | Blitzy engineering | document section, log entry and ledger row | the section exists; the ledger row reads `NOT STARTED` with `DG-01` and `DG-03` | VERIFIED |
| `EV-13` | The static gates | `SC-10` | the runs of clippy, the format check and the documentation build made on this tree | Blitzy engineering | command exit status | exit `0` for each, with the criterion's own run being the package-wide gates' over the combined tree | VERIFIED |
| `EV-14` | The acceptance record itself | section 2, step 5 | `rust/ifcap-po-inquiry/SPEC.md:4084`, with the verdict at `:4086` and the three fields at `:4094-4096` | the named reviewer | document line | `Not accepted.`, and the three fields empty | VERIFIED |
| `EV-15` | The customer's own evidence: named reviewers, the scope decision, the security review and the recording capacity | `P-04`, `P-05`, `P-06` and `P-07` | `blueprint/plan/22-customer-responsibilities.md:87` | the customer | a named reviewer and a recorded decision | not yet produced: no name, no answer, no review and no recording for the increment | NOT VERIFIED |

### 1.2 What does not count as evidence

Five things are refused, and each is refused for the same reason: it cannot be opened by a reviewer and checked against the original.

| Refused | Why it is not an evidence item | Tag |
|---|---|---|
| A green check on its own | The criterion is a row of artifact 08 and a verdict is a row of the report; a suite that exits `0` is the sum of them, not a substitute for them, and it says nothing about a case that was not recorded | VERIFIED |
| A plan, this one included | A plan states what will be done; the acceptance record states what was done. A complete plan is the input to a review, never its outcome | VERIFIED |
| A figure tagged `INFERRED` or `NOT VERIFIED` | A tag is a statement about the strength of a claim, not a substitute for the measurement the criterion names | VERIFIED |
| An expected value derived from the port, or a recording edited to match one | Two invariants fix this: no Rust output ever becomes an expected value, and no port is derived from a recording. An item that crosses either proves nothing about the original | VERIFIED |
| A run made on a single tree, standing alone | A run on one tree is corroboration; the criterion's run is the package-wide gates' over the combined tree, so `SC-1`, `SC-10` and `SC-11` read `RUN` at `blueprint/plan/STATUS.md:110`, `:119` and `:120` with the results the runs made on this tree recorded, and what stands outstanding is `SC-11`'s combined-tree re-execution, the clause that criterion itself carries | VERIFIED |

### 1.3 One front door for the whole chain

The evidence chain has exactly one front door, and an item that reached a reviewer through another one is not evidence about the port (CC-4). Every capture and corpus file is opened by `rust/ifcap-po-inquiry/src/golden.rs` and by nothing else: its `validate_context` refuses a capture whose recorded context differs from `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/golden.rs:516`, its `EXIT_INPUT` at `:89` is the one copy of the exit input the reader uses, and its `sha256_hex` is the digest a listing is checked with. Every line of the report is written by `equivalence_report` at `rust/ifcap-po-inquiry/tests/equivalence.rs:1937`, so `EV-01` to `EV-04` come from one writer and not from four. A reviewer who wants a verdict reads the report; a reviewer who wants to know whether the report may be trusted reads the reader. Neither re-implements the other.

### 1.4 The set an acceptance of the whole cannot do without

Four items, and only the first three exist on this tree. The parity evidence is `EV-01` to `EV-04`; the integrity of the recording it rests on is `EV-05` to `EV-07`; the gate record of the increment that was attempted is `EV-12`; and the customer's own evidence is `EV-15`, which no artifact of this plan can produce. An acceptance that cites the first three and omits the fourth is not an acceptance of a delivery — it is a review of a plan, which is what section 4 says this run can support.

## 2 The acceptance process

Seven steps, in this order, and each has a gate the next step waits on. The steps are performed once per item; the item is the increment, a work package, or the document set.

| Step | Who performs it | What is done | What it produces | The gate before the next step | Tag |
|---|---|---|---|---|---|
| 1 | Blitzy engineering and the recording team | The evidence of section 1 is produced by the commands and procedures the criteria name — the harness run, the recording procedure, the measurement scripts, the document checker | the items `EV-01` to `EV-14` | every item the criterion names exists, and the report is byte-identical to its committed copy after the run | VERIFIED |
| 2 | Blitzy engineering | The evidence is frozen at one commit, and the commit's identity is recorded with the item | a commit, which is the form the reviewer opens | the tree at that commit is the tree the evidence was produced from | VERIFIED |
| 3 | the named reviewer | The evidence is reviewed against the criterion of artifact 08 that the item is judged by — `AC-INC-1-<NN>` for the increment, `AC-WP-IFCAP-<family>` for a work package, `SC-9`, `SC-12` and `SC-14` for the document set | a judgement, recorded in the next step | every criterion row the item owns is met, or the decision cannot be an acceptance | VERIFIED |
| 4 | the named reviewer | Every verdict in the item's evidence is reconciled against section 3's rules, so that no `MISMATCH`, no regression of a `PASS`, and no acceptance resting on `NOT COMPARED` slips through | a reconciled verdict set | section 3's rules admit the set | VERIFIED |
| 5 | the named reviewer | The decision is written into the crate's acceptance record at `rust/ifcap-po-inquiry/SPEC.md:4084`: the verdict at `:4086` is replaced, and the date, image digest and snapshot id fields at `:4094-4096` are filled | a recorded decision, which is the only thing that constitutes acceptance | the record names the reviewer, the item, the decision and the evidence | VERIFIED |
| 6 | Blitzy engineering, in the same commit | The decision's trail is committed: the item's row in `blueprint/plan/STATUS.md` moves to `COMPLETE` with that commit, and any gap the decision relied on has its entry in `blueprint/plan/DEGRADATION-LOG.md` | the ledger row and the log entry, per CC-2 | the commit carries the record, the ledger row and the log entry together | VERIFIED |
| 7 | Blitzy engineering | The accepted item's evidence set is fixed at the accepted commit; a later change to the port, the fixtures, the recordings or the documents reopens the item | a frozen item | a re-opened item is accepted again by a new decision, never by editing the earlier record | VERIFIED |

### 2.1 Acceptance is a recorded, deliberate act

Four statements, and each excludes one way of arriving at an acceptance by accident.

- **It is recorded.** Until step 5 has been performed, the item is not accepted, however complete its evidence. The record's current text is `Not accepted.` at `rust/ifcap-po-inquiry/SPEC.md:4086`, and that line is the state of the crate's delivery today.
- **It is deliberate.** The reviewer's decision is one of section 5's three, taken against a named criterion, and a reviewer may always decline: a set of evidence that admits no decision within the window is recorded as no decision and the item stays unaccepted.
- **It is not inferred.** A green check, a passing suite, a complete plan, a report that reads `PASS` and a quiet review window are all compatible with an unaccepted item, and none of them moves one. The plan, the report and the suite are what a reviewer reads; they are not the reviewer's act.
- **It is not partial.** There is no accepted-in-part state: an item either meets each criterion it owns or it is rejected, and what a rejection may carry instead is a condition, which section 6 makes a criterion in its own right.

### 2.2 Who may take it, and on what

The decision is taken by a reviewer the customer names, in the role `P-04` fixes at `blueprint/plan/22-customer-responsibilities.md:87`, and the security reviewer's sign-off stands beside it for any item that touches the findings in migrated code (`P-06`). Two consequences follow. First, this plan names no reviewer, because nobody answers while it runs, so `EV-15` is `NOT VERIFIED` and no window of section 5 can close until a name exists. Second, the reviewer's authority is bounded by the criterion: a reviewer may accept an item whose criteria are met, refuse one whose criteria are not, and may not accept on a criterion that no artifact states — which is why this file restates none of artifact 08's criteria and cites them by ID instead.

## 3 Verdict handling at acceptance

The five verdicts are the crate's own vocabulary, taken from `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647` and unchanged here: `MATCH`, `MISMATCH`, `BOUNDARY`, `QUARANTINED` at `:621-624`, `VERDICT_COLUMNS` at `:647` and `NOT_COMPARED` at `:93`. Two of them support an acceptance, one blocks it, two are reported, and one never supports it. The capture verdict `PASS` is the sixth value a reviewer meets, and it is part 2's vocabulary rather than the corpus table's.

| Verdict | What decided it | Effect at acceptance | What closes it | Tag |
|---|---|---|---|---|
| `PASS` | A capture case's transcript and returned value equal the capture, after the case's own documented normalisation rules | Supports acceptance, and a `PASS` that becomes a failure blocks it as a regression | Nothing: a regression is closed by a change to the port and a re-run, never by editing the capture | VERIFIED |
| `MATCH` | A corpus case's recorded transcript equals the Rust transcript byte for byte, with no normalisation | Supports acceptance | Nothing: the same rule as `PASS` | VERIFIED |
| `MISMATCH` | Any other comparison of a recorded case, reported with its first differing line | Blocks acceptance, and blocks the whole run that produced it, being the first thing `run_failures` reports at `rust/ifcap-po-inquiry/tests/equivalence.rs:1531` | A correction to the port plus a re-run. It is never closed by editing a recording, a normalisation rule or an expected value | VERIFIED |
| `BOUNDARY` | The case's class is `BOUNDARY`: it halts at a branch the port does not implement, which is the case's designed outcome | Reported outside equivalence and does not block, because a designed halt is the behaviour the case was built to show | Nothing: it stays `BOUNDARY`, which is its corpus meaning | VERIFIED |
| `QUARANTINED` | The recording's own summary marks a case that is otherwise usable | Does not block the delivery as a whole, and does block the option whose evidence it belongs to until the review work attached to it is complete | The review work the case carries, recorded; one case is in this state on this tree (`EV-07`) | VERIFIED |
| `NOT COMPARED` | No usable recording, or an integrity check that failed — `no capture`, `recording run integrity failure` or `integrity failure` | Never supports acceptance, and a case that could only be `NOT COMPARED` cannot carry a parity claim for its option | A usable recording, made under the committed procedure | VERIFIED |

Two rules make the table decidable for a reviewer. **Only `PASS` and `MATCH` may be cited in support of an acceptance**, and only for the cases they name: a `MATCHED` line is a count over the cases the corpus holds, so it widens the parity claim exactly as far as those cases reach and no further. **Only `MISMATCH` and a `PASS` regression fail a criterion**; the other three verdicts are reported states, and a report that carries them fails nothing — which is why `BOUNDARY`, `QUARANTINED` and `NOT COMPARED` can be present in an accepted delivery but can never be counted towards one. That split is the crate's existing behaviour, stated at the same lines, and this framework changes none of it.


## 4 What this run can and cannot accept

This run produces a plan, a gate record and a set of measurements. It builds nothing, records nothing and takes no decision, so the honest answer to "what can be accepted from it" is narrow, and the table says where each item stands rather than leaving a reader to infer it.

| Item | The criterion it would be judged by | Can this run accept it? | Why | Tag |
|---|---|---|---|---|
| The plan's document set | `SC-9`, `SC-12` and `SC-14` | Reviewable now, and not yet acceptable as a whole | `SC-14` runs: the seven checks pass with `0` `FAIL` rows (`EV-11`). `SC-12` runs: every `PARTIAL` and `NOT STARTED` row names a `DG-NN` that exists, and no placeholder string appears under `blueprint/`. `SC-9` does not pass: its commit-order clause fails, because the branch's first eight commits are six tooling and ledger commits plus artifacts 01 and 02 rather than the eight Step 2 artifacts in order, and the ledger records that failure at `blueprint/plan/STATUS.md:118` rather than correcting it | VERIFIED |
| The document set's completeness | check 1 of the document checker | Yes, the set is complete | check 1's `SUMMARY` reads `examined 38 document names; PASS 38, FAIL 0, SKIP 0`, and the two rows at `blueprint/tools/understand/check_docs-report.csv:2` and `:9` are `PASS` rows for `blueprint/plan/00-index.md` and `blueprint/plan/07-requirements-traceability-matrix.md`, so every name the checker expects is present and readable and none is missing. Completeness is established by that record; accepting the set as a whole still waits on a reviewer and on `SC-9`'s clause in the row above | VERIFIED |
| The untouched crate's baseline | `SC-1`, `SC-10` and `SC-11` | No, not from this run | The ledger records all three `RUN` with their results at `blueprint/plan/STATUS.md:110`, `:119` and `:120`: the toolchain is present here, and the runs of the same commands made on this tree pass (`209` tests, exit `0`, report byte-identical, clippy and the format and documentation builds at exit `0`). What remains outstanding, owed by the team, is `SC-11`'s re-execution of the same set over the combined tree — a final re-run that no run on this tree supplies — and an acceptance of the baseline is a decision no criterion's state records | VERIFIED |
| Increment 1 as a build | `AC-INC-1-01` to `AC-INC-1-06` | No | Nothing was built: `DG-01` closes the increment because the file-442 `APCD` cross-reference is absent from `Packages/`, the node-23 piece-11 field it screens on being present as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`). Its six criteria are the gate result, and five of the six run; the sixth, `AC-INC-1-05`, is the gate record itself, which has since landed at `rust/ifcap-po-inquiry/SPEC.md:4100` (`EV-12`). What cannot be accepted is a build, because none exists | VERIFIED |
| Any parity claim for OPTION `10270` | the parity layer of artifact 16 | No | No recording of the variant exists, which is `DG-03` (`blueprint/plan/DEGRADATION-LOG.md:173`), so every delivery case is `NOT COMPARED` and no case could support the claim even were the code written | VERIFIED |
| The four measurable limits' numeric halves | `LM-1` to `LM-4` at `blueprint/plan/20-engineering-outcome-specification.md:125` | No | Three of the four have no subject on this tree, so their values read `NOT MEASURED` rather than projected; only the static halves hold, and those are checked by `SC-9` and by the byte identity of the two pinned files | VERIFIED |
| The security posture beyond artifact 08's assessed areas | `P-06` | No | The security review that would let a delivery claim anything about the unassessed areas has not been held, and `EV-15` records it as absent. An acceptance is not a security claim | NOT VERIFIED |
| The customer's part of the evidence | `EV-15`, obligations `P-04` to `P-07` | No | No reviewer is named, no scope decision has been given, no security review has been held and no recording capacity has produced a recording for the increment | NOT VERIFIED |

The conclusion the table carries is stated once, plainly: **no parity claim and no increment can be accepted from this run.** What can be reviewed now is the plan and the crate's unchanged baseline, and a review is not an acceptance. The consequence for a later run is small and precise: it reads `EV-01` to `EV-14`, adds `EV-15` when the customer supplies it, opens the window section 5 fixes for the item in question, and records the decision at `rust/ifcap-po-inquiry/SPEC.md:4084` — or leaves the record reading `Not accepted.`, which is what it reads today.

## 5 Review windows

A window is the interval between a milestone being reached and a reviewer recording a decision, and it is stated in working days from the event that opens it, never as a date. The plan carries no calendar for the reason `blueprint/plan/14-transformation-roadmap.md` states: a phase is reached when its evidence exists, and an interval measured from a milestone is reproducible by a reader who has no schedule in front of them.

| Window | Opens when | What is reviewed | The decision it can record | Decision due | If no decision is recorded | Tag |
|---|---|---|---|---|---|---|
| `RW-1` | `M-01` is reached: the delivery-order gate has been executed and its result recorded | the gate record, `EV-12`, against `AC-INC-1-01` to `AC-INC-1-05` | accept, accept-with-conditions, reject | five working days after the window opens | the record stays `Not accepted.`, the item is reported as undecided, and the window reopens only when a reviewer is named | VERIFIED |
| `RW-2` | `M-02` is reached: the baseline is re-confirmed | the crate-level criteria, `EV-01` to `EV-08`, `EV-13` and `EV-14`, against `SC-1`, `SC-10` and `SC-11` | accept, accept-with-conditions, reject | five working days | as `RW-1` | VERIFIED |
| `RW-3` | `M-04` is reached: a recording of the increment exists with its two runs byte-identical and its digest list published | the increment's parity evidence, `EV-05` to `EV-07`, against the increment's criterion | accept, accept-with-conditions, reject | ten working days, because a recording is reviewed case by case | as `RW-1`; every case stays `NOT COMPARED` | VERIFIED |
| `RW-4` | the milestone that closes a work package is reached — `M-05` for `WP-IFCAP-PRCH`, and the corresponding milestone for each later package | that package's evidence against `AC-WP-IFCAP-<family>` | accept, accept-with-conditions, reject | ten working days | as `RW-1` | VERIFIED |
| `RW-5` | `M-09` is reached, which the roadmap states as readiness for acceptance and never as acceptance (`blueprint/plan/14-transformation-roadmap.md:238`) | the whole evidence set, `EV-01` to `EV-15` | accept, accept-with-conditions, reject | ten working days | as `RW-1` | VERIFIED |
| `RW-6` | the window that follows a condition attached under section 6 | the condition's own proof, as the criterion section 6 makes it | accept, accept-with-conditions, reject on the condition alone | five working days | the condition stands unmet and the item it was attached to stays conditional | VERIFIED |
| `RW-7` | a remediation story of section 6 is closed | the same evidence items that failed, re-produced at the new commit | accept, accept-with-conditions, reject | five working days | as `RW-1` | VERIFIED |

Four rules govern every window, and each removes a way of reading silence as consent.

- **A window opens on a milestone and on nothing else.** No window opens because time has passed, because a phase was scheduled, or because a reviewer was expected to be free; a window whose milestone has not been reached has not opened, and the item it would review is unaccepted in the meantime.
- **A window that opens and closes without a decision records no decision.** The item stays as it was, and it is not treated as accepted by default. This is the single most important rule in the section, because the alternative — silence as acceptance — would make every other rule optional.
- **The three decisions are exhaustive.** An item is accepted, accepted with conditions, or rejected. A decision recorded in any other words is not a decision, and a reviewer who wants to say something else says one of the three and attaches it in the record.
- **The decision and its trail are one commit.** The record at `rust/ifcap-po-inquiry/SPEC.md:4084`, the item's row in `blueprint/plan/STATUS.md` and any log entry the decision relied on travel together (CC-2), because an acceptance with no ledger row and no log entry is not recorded.

## 6 Remediation

A rejected item is not the end of it, and a condition is not a softer rejection. Both are routed, and both come back through the same evidence items they failed on.

| What happened | Where it goes | What it becomes | The evidence at re-review | Tag |
|---|---|---|---|---|
| A criterion was not met and the reviewer rejected the item | `blueprint/plan/09-engineering-backlog.md` (P4-02) | a story naming the failing criterion, under the identifier forms that artifact fixes at `blueprint/plan/09-engineering-backlog.md:91` — an intervention on a work package returns as a story of that package's epic, an intervention on the increment returns under `INC-1`, and a finding in migrated code returns under its `SEC-NN` identifier | the same `EV-` items that failed, re-produced at the new commit | VERIFIED |
| A criterion was met and the reviewer attached a condition | the same backlog, and the acceptance record itself | an acceptance criterion with an owner type — the customer obligation `P-NN` from `blueprint/plan/22-customer-responsibilities.md:87` that supplies it — and a proof, which must be one of section 1's `EV-` items | the condition's named proof item, and nothing else | VERIFIED |
| The remediated item returns | window `RW-7` | a re-review of the same item | the same `EV-` items, re-produced | VERIFIED |
| A failure traced to the recording rather than the port | the recording team, under `P-03` and `P-07` | a re-record under the committed procedure, with the digest list published last — never an edit to the recording in the tree | `EV-05` to `EV-07`, re-produced | VERIFIED |

Four moves are refused outright, because each would destroy the evidence chain rather than repair it. A recording, a normalisation rule or an expected value is **never edited to make a case pass**, since the item would then prove only that the edit matched itself. A criterion is **never relaxed** in the course of a re-review: if it was wrong, the correction is a change to artifact 08 recorded as such, and the item is then reviewed against the corrected criterion from the start. A gap is **never closed by a case that has no recording**, because a case with no recording is `NOT COMPARED` and counting it would be counting an absence as evidence. And **nothing is accepted on a promise**: a remediation that has not been performed is a rejection with a story behind it, not a condition, and the record says which of the two it is.

## 7 The customer's part in validation

Four of the seven obligations `blueprint/plan/22-customer-responsibilities.md:87` sets are met on this tree and three are not, and the three that are not are exactly the ones an acceptance is made of. Recording, review and sign-off are the customer's, and this framework can no more produce them than the plan can.

| Obligation | What the customer supplies | What validation loses without it | Tag |
|---|---|---|---|
| `P-03` | a Docker host carrying the recording image, named by tag and digest in each capture's `meta.txt` | no recording can be made, so no case exists to compare and every ported option's parity claim stops at the cases already committed | VERIFIED |
| `P-04` | two named reviewers, one for the acceptance decision and one for the security finding set | no window of section 5 can close, and the record at `rust/ifcap-po-inquiry/SPEC.md:4084` keeps reading `Not accepted.` however complete the evidence | NOT VERIFIED |
| `P-05` | the five decisions, among them the acceptance of this plan's scope and of its four exclusions | the acceptance process is stated and unexercised for the delivery as a whole | NOT VERIFIED |
| `P-06` | the security review of the thirteen findings and of the four remediations planned for migrated code | the findings ship unreviewed, and no acceptance may be read as a security claim about the areas artifact 08 records as unassessed | NOT VERIFIED |
| `P-07` | the recording capacity for the two-run procedure | the increment's cases stay `NOT COMPARED`, and the wave whose exit condition needs them cannot close | NOT VERIFIED |

The rule that joins this section to the rest is one line long: **a missing recording is `NOT COMPARED`, never `PASS`.** It is why the customer's capacity is a validation obligation and not a convenience, why an unrecorded increment cannot be accepted at any evidence standard, and why an acceptance that names a case must have the case's recording behind it. `DG-03` is the live instance: OPTION `10270` has no recording, so its three delivery cases are `NOT COMPARED` and its parity claim is unavailable — the increment's acceptance is the gate record of `EV-12` and nothing more.

## 8 Cross-cutting obligations, the log's annotation and the gaps

Three cross-cutting decisions bind every row above, and each is honoured at a specific line rather than in general terms.

| Decision | What it requires of an acceptance | Where this file honours it | Tag |
|---|---|---|---|
| `CC-1` — identity is never caller-supplied | no evidence item may rest on a session an acceptor chose the identity of | section 1.3: every capture is checked against `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117` by `validate_context` at `rust/ifcap-po-inquiry/src/golden.rs:516`, and a differing context is refused rather than compared | VERIFIED |
| `CC-2` — the audit trail is the commit and the three run records | an acceptance with no ledger row and no log entry is not recorded | section 2, step 6, and section 5's fourth rule: the record, the `STATUS.md` row and the log entry travel in one commit | VERIFIED |
| `CC-4` — one component carries each shared behaviour | the evidence chain has one front door, so an item that arrived another way is not evidence | section 1.3: `rust/ifcap-po-inquiry/src/golden.rs` is the only reader of a capture, and `equivalence_report` at `rust/ifcap-po-inquiry/tests/equivalence.rs:1937` is the only writer of the report | VERIFIED |

The artifact is annotated by three log entries, and each is a designed departure or a lost item rather than a defect of this file.

| Entry | What it records | How it reaches this artifact | Tag |
|---|---|---|---|
| `DG-00a` | the run's order of work against a straight Part 0, Part 1, Part 2 sequence | this file is committed in the run's own order, and its ledger row moves with it; the ordering itself is `blueprint/plan/DEGRADATION-LOG.md:87`'s | VERIFIED |
| `DG-00c` | the Increment 1 rollback rule, declared and left unexplored (`blueprint/plan/DEGRADATION-LOG.md:124`) | a rolled-back increment has no evidence set, so its acceptance record returns to `Not accepted.` and no partial acceptance exists; on this tree nothing was built and therefore nothing was rolled back | VERIFIED |
| `DG-01` | Increment 1 `NOT STARTED` because the gate closes it (`blueprint/plan/DEGRADATION-LOG.md:137`) | section 4: the increment's acceptance is its gate record, and no build can be accepted | VERIFIED |
| `DG-03` | no recording of OPTION `10270` exists (`blueprint/plan/DEGRADATION-LOG.md:173`) | sections 3 and 7: every delivery case is `NOT COMPARED`, and `NOT COMPARED` never supports acceptance | VERIFIED |

## Missing

- `EV-15` — the customer's own evidence. No reviewer is named (`P-04`), no scope decision has been taken (`P-05`), no security review has been held (`P-06`) and no recording capacity has produced a recording for the increment (`P-07`). Every claim here that rests on it is tagged `NOT VERIFIED`, and the windows of section 5 cannot close until it exists.
- `SC-1`, `SC-10` and `SC-11`: the three criteria read `RUN` at `blueprint/plan/STATUS.md:110`, `:119` and `:120` on this tree's own runs, and the one thing outstanding is that same set re-executed over the combined tree, owed by the team, which is the clause `SC-11` itself carries. The runs made on this tree are stated in "How produced" and corroborate the criteria without replacing that re-execution.
- `SC-2` to `SC-8` and `SC-13` — `NOT RUN` because `DG-01` closed the increment before any delivery case, reader or function existed, and `DG-03` leaves every delivery case `NOT COMPARED`.
- `LM-1` to `LM-4`'s numeric halves — `NOT MEASURED`, for the same closed gate; the static halves hold and are checked by `SC-9` and by the byte identity of the two pinned files.

