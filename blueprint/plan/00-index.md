# Step 3 — Plan your project: index

This is the index of the 24 Step 3 artifacts of case BC-01 and of the three run records that carry the case's state, and it is the last file of the set to be created, though not the branch's last commit — `DG-10` records where it sits in that series: every artifact below is in the tree, committed, and answers a question of its own rather than a part of this one. The set plans an M-to-Rust migration of the IFCAP slice of this VistA export at the standard the case sets — the Rust port reproduces the original's output byte for byte for the same inputs and store, on recordings of the original that are never edited and never replaced by Rust output. The artifacts are listed once, in file-number order, with the identifier each carries in the Agent Action Plan and the one decision it makes; the run records follow them and are not artifacts.

## Purpose and scope

This file answers one question for a reader who has just opened the folder: which document answers which question, under which identifier, and where the run's state is written. It is an address list and holds no decision of its own — it estimates nothing, sequences nothing, prices nothing, accepts nothing and grades no artifact's content. The set it addresses is 32 artifacts — the eight Step 2 artifacts under `blueprint/understand/` and the 24 here — plus the two `00-index.md` files: 34 documents in all, the set `blueprint/tools/understand/check_docs.py` names and grades. The eight Step 2 artifacts are carried over rather than continued, because no earlier Understand run produced any of them, and their state is recorded in `blueprint/understand/STATUS.md` with the reason "No Understand run: written in this run".

## Sources read

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The 24 artifacts' own openings | `blueprint/plan/01-target-state-architecture.md` to `blueprint/plan/24-pricing.md` | each artifact's title, the identifier its heading carries and the question it answers, read from its first eight lines rather than from a summary of them | VERIFIED |
| The state ledger | `blueprint/plan/STATUS.md` | the state vocabulary, the states of the 24 artifacts, the eight scripts and Increment 1, the acceptance-criteria table, and the toolchain's presence on this host | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | the log's append-only form, its entries `DG-00a` to `DG-10` and its closing line | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | its six-part structure, the sixth part being how a later run restores the standard | VERIFIED |
| Step 2 index | `blueprint/understand/00-index.md` | the form an index takes in this set: one table of the artifacts, then how to read them | VERIFIED |
| Document checker | `blueprint/tools/understand/check_docs.py` | the name list check 1 grades this file against, and the checker's rule that an index carries no opening block of its own | VERIFIED |
| Increment 1 gate | `blueprint/plan/STATUS.md` (`INC-1` row), `blueprint/plan/DEGRADATION-LOG.md` (`DG-01`, `DG-03`) | the one definition absent from the export — the file-442 `APCD` cross-reference — which alone holds Increment 1 at `NOT STARTED` | VERIFIED |

## How produced

The checks below were run while this file was written, from the repository root, and each row states the check's own result. No count here is copied from another document.

| Check | What was run | Result | Tag |
|---|---|---|---|
| Link resolution | a `test -f` on each of the 30 links this file carries, each link resolved from this file's own folder | all 30 resolve, to 27 distinct files: the 24 artifacts and the 3 run records | VERIFIED |
| Artifact rows | the artifact table parsed after writing | 24 rows in file-number order 01 to 24, and every identifier equal to the one the artifact's own heading carries | VERIFIED |
| Run-record rows | the same parse | 3 rows — `STATUS.md`, `DEGRADATION-LOG.md` and `CASE.md` — listed apart from the 24 and numbered with none of them | VERIFIED |
| Counts | the counts table recounted from the two document folders and the two tool folders | 8, 24, 3, 8, 32, 2 and 9 as tabulated below, each equal to what the folders hold | VERIFIED |
| Document gate | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"` | exit 0, checks 1 to 7 `PASS`, and no `FAIL` row naming this file | VERIFIED |
| Prohibitions | a search of this file for the three placeholder strings SC-12 forbids, and for the calendar-date form | no match for either | VERIFIED |

## Assumptions and open questions

- The descriptions below come from the artifacts' own openings and from the ledger, never from a plan summary of them, so a description that disagrees with its artifact is a defect in this file. — VERIFIED
- Links are written from the file that carries them — a bare file name for a sibling in this folder, `../understand/` for one under `blueprint/understand/` — which is the form the sibling artifacts use; every one is checked to resolve, as the `How produced` table records. — VERIFIED
- The counts are the set's own and every document that states them states them identically; a differing count anywhere in the set is a defect. — VERIFIED
- Open question, not this file's to close: whether the file-442 `APCD` cross-reference exists at the patch level the delivery-order path was written for, the node-23 piece-11 field the variant screens on being present here as field `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`. Until it is supplied, Increment 1 stays `NOT STARTED` and `DG-01` carries the restore step. — NOT VERIFIED

## How to read this set

- Every artifact opens with a heading carrying its number and its identifier, then purpose and scope, sources read, how produced, assumptions and open questions. The one exception is an index: this file and `blueprint/understand/00-index.md` are lists of links with no opening block of their own.
- Every factual statement carries a tag in the `Tag` column of the table it sits in, or beside the sentence where no table holds it. `VERIFIED` means read from the tree or from a command run while writing; `INFERRED` means it follows from stated evidence that was not itself re-measured; `NOT VERIFIED` means it rests on something absent from the tree, named where it is claimed.
- Every figure of four digits or more either appears in a committed measurement CSV, sits in a table row that names the CSV holding it, or carries its derivation or a tag on the same line. No artifact re-measures a quantity another owns: `blueprint/tools/understand/` produces the five Step 2 CSVs under `blueprint/understand/data/`, and `blueprint/tools/plan/` produces `scope.csv`, `tiers.csv` and `work.csv`, so a re-run of one script corrects every document that cites it. The ninth CSV, the checker's report `blueprint/tools/understand/check_docs-report.csv`, is a data artefact in the same sense, and every cell of all nine is written as it stands — repository text unchanged, derived cells carrying their measured numbers — so import them with a CSV reader or a loader rather than opening them in a spreadsheet that evaluates formulas; `blueprint/understand/data/README.md`, `blueprint/tools/plan/README.md` and `blueprint/tools/understand/README.md` state that beside the files.
- Every `routine.m:line` and `path:line` citation opens to a non-empty line of the file it names, which is check 3 of the document checker.
- Links between artifacts are relative to the file that carries them and name the artifact by its number and its title.
- The review table — one row per artifact and per build increment, with its Status and Reviewer columns — lives in the Agent Action Plan's Blueprint Plan Review and is deliberately not reproduced here. This index addresses the set; it does not review it.

## The 24 Step 3 artifacts

| # | Artifact | ID | What it decides |
|---|---|---|---|
| 01 | [01 Target state architecture](01-target-state-architecture.md) | P3-05 | Where a ported family's code lives, what runs in M and what in Rust for each option class, which single component owns each shared behaviour, and what never leaves M. |
| 02 | [02 High-level design](02-high-level-design.md) | P3-06 | Each component's single responsibility and its prohibition, the trace from an option's entry to the shared pieces it reuses, and the parity check applied to it. |
| 03 | [03 Target integration architecture](03-target-integration-architecture.md) | P3-09 | Which side serves each interface that touches migrated code while both sides exist, the condition that ends that coexistence, and what each future contract may never change. |
| 04 | [04 Current-to-future gap analysis](04-current-to-future-gap-analysis.md) | P3-04 | The retain, modify, add or retire verdict for every package row, and for each security finding in migrated code its remediation and the test that proves it. |
| 05 | [05 Functional requirements](05-functional-requirements.md) | P3-02 | The requirement identifiers: one input class for one option, with the two compared output elements and the rule it rests on — the join key for artifacts 06, 07 and 08. |
| 06 | [06 Functional parity matrix](06-functional-parity-matrix.md) | P3-11 | Whether the port preserves, changes or retires each behaviour, the rule that defines it, and the recorded case and verdict that prove the disposition. |
| 07 | [07 Requirements traceability matrix](07-requirements-traceability-matrix.md) | P3-12 | Each requirement resolved to its work package, backlog item, test and acceptance criterion, checked in both directions, with two chains shown whole. |
| 08 | [08 Acceptance criteria](08-acceptance-criteria.md) | P4-09 | The criteria a customer applies, Increment 1's first: one command or observation per criterion with its pass bar, and what follows one that fails. |
| 09 | [09 Engineering backlog](09-engineering-backlog.md) | P4-02 | The epics, stories and tasks at the granularity a developer picks up — one epic per work package, one story per option, Increment 1 first — stating no effort, price or date. |
| 10 | [10 Effort estimation](10-effort-estimation.md) | P4-04 | Effort in hours, low, base and high per work package, from the per-line rate derived at the one measured calibration point, with how weak that calibration is declared. |
| 11 | [11 Work breakdown structure](11-work-breakdown-structure.md) | P4-01 | The work packages the whole plan and price are stated in: the rule that placed every classified option in exactly one package, proved from the committed partition. |
| 12 | [12 Work dependency matrix](12-work-dependency-matrix.md) | P4-03 | Every routine-to-routine dependency that crosses two work packages, the direction it imposes on the port, and each dependency deliberately not carried. |
| 13 | [13 Implementation sequencing](13-implementation-sequencing.md) | P4-05 | The order the work is done in: the numbered sequence, the parallel streams and the resource limiting each, the critical path, and what follows the IFCAP slice. |
| 14 | [14 Transformation roadmap](14-transformation-roadmap.md) | P4-06 | The phases, each with its prerequisite, its duration counted from the start and the exit evidence that closes it — with no calendar date anywhere in it. |
| 15 | [15 Migration strategy](15-migration-strategy.md) | P4-07 | How authority for an option moves from M to Rust: the switch-over rule on accepted parity, what a rollback reverts and the waves — code only, no data converted. |
| 16 | [16 Master test strategy](16-master-test-strategy.md) | P4-10 | How evidence is produced, graded and reported for the whole programme: the four validation layers, who records the captures, the verdicts and which ones fail a run. |
| 17 | [17 Transformation feasibility assessment](17-transformation-feasibility-assessment.md) | P2-08 | Whether IFCAP's M code is portable at this case's standard, tier by tier on the one working port, and whether the export is eligible under the Blueprint's size band. |
| 18 | [18 Risk register](18-risk-register.md) | P2-10 | The risks and assumptions that could stop the migration or devalue a delivered increment, each with a stated severity criterion, a mitigation naming its implementing artifact and an owner type. |
| 19 | [19 Defined scope of delivery](19-defined-scope-of-delivery.md) | P5-01 | What a customer buys and what the purchase excludes: the delivered items, where delivery stops, each exclusion's effect on the claims the delivery can make, and its dependencies. |
| 20 | [20 Engineering outcome specification](20-engineering-outcome-specification.md) | P5-02 | The outcome standard: the four measurable limits with their procedure and value, Increment 1's values recorded as not measured, and the rule binding later options to the same limits. |
| 21 | [21 Delivery timeline](21-delivery-timeline.md) | P5-03 | The phases as a milestone chain, each milestone with its prerequisite, its duration from the start and the evidence a customer accepts at it — no calendar date. |
| 22 | [22 Customer responsibilities](22-customer-responsibilities.md) | P5-04 | What the delivery depends on the customer for — access, environment, reviewers, decisions, security review, recording capacity — including the one in-image database release upgrade and its re-record check. |
| 23 | [23 Validation and acceptance framework](23-validation-and-acceptance-framework.md) | P5-05 | How evidence becomes a recorded, deliberate acceptance decision: the evidence required, the reviewers and windows, and the remediation a failed criterion triggers. |
| 24 | [24 Pricing](24-pricing.md) | P5-06 | The two commercial options, stated by formula in effort and usage units with both rates named and left unset, carrying the draft-approval notice and no money figure. |

The identifiers deliberately do not follow the file numbers: `01` carries `P3-05` while `17` carries `P2-08`, and the mapping above is the one the Agent Action Plan fixes and every artifact's own heading reproduces.

## The three run records

| Run record | What it holds |
|---|---|
| [STATUS.md](STATUS.md) | The state ledger: one row per artifact, per measurement script and for Increment 1, with the state, the cause of any gap, the items still missing, the commit that delivered that state and the log entry annotating it — plus the acceptance criteria's own run status. |
| [DEGRADATION-LOG.md](DEGRADATION-LOG.md) | The append-only degradation log: the three declared deviations `DG-00a` to `DG-00c` and one entry per degraded item, each with the fields its entry format fixes — where, the trigger, the standard not met, what was delivered instead, what was not delivered and the claims it affects, the parity impact and the restore step — closing with its statement that nothing beyond those entries degraded. |
| [CASE.md](CASE.md) | The case record BC-01 in six parts: the base commit and what was verified about it, the scope and exclusions, the Step 2 artifacts used, the parity reference, the degraded-mode rules as case-specific, and how to restore the standard. |

These are not artifacts. They are not numbered among the 24, carry no `P`-scheme identifier, and no artifact count in this set includes them. They are also the three files that keep the set resumable: a later run reads the ledger for what is done, the log for what it costs to put back what is not, and the case record for the basis it is working against.

## The counts

| Item | Count | Arithmetic shown |
|---|---|---|
| Step 2 artifacts | 8 | `blueprint/understand/01` to `08`, one document each |
| Step 3 artifacts | 24 | `blueprint/plan/01` to `24`, one document each |
| Run records | 3 | `STATUS.md` + `DEGRADATION-LOG.md` + `CASE.md` |
| Scripts | 8 | 5 under `blueprint/tools/understand/` + 3 under `blueprint/tools/plan/` |
| Artifacts | 32 | 8 + 24 |
| Indexes | 2 | `blueprint/understand/00-index.md` + `blueprint/plan/00-index.md` |
| Documents graded | 34 | 32 artifacts + 2 indexes |
| Measurement CSVs | 9 | 5 under `blueprint/understand/data/` + 1 report beside `check_docs.py` + 3 under `blueprint/tools/plan/` |

## The state of the set

Every item's state is written once, in [STATUS.md](STATUS.md): one row per artifact, per measurement script and for Increment 1, and the same is true of the eight Step 2 artifacts in `blueprint/understand/STATUS.md`, where all eight read `COMPLETE`; all eight are carried over for the reason "No Understand run: written in this run", recorded in that ledger below its table and stated at `blueprint/understand/00-index.md:3`. The cause of each degraded item is in [DEGRADATION-LOG.md](DEGRADATION-LOG.md), whose entries state the standard not met, what was delivered instead and the step that restores it; the basis of the case, including what "preserves behaviour byte for byte" means here and how the standard is restored, is [CASE.md](CASE.md). This index points at those three and never restates their outcomes, so it cannot go stale as they are updated.

Two facts a reader must not miss. Increment 1, OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`, is `NOT STARTED`: the file-442 `APCD` cross-reference the variant depends on is absent from `Packages/` — the node-23 piece-11 field it screens on is present as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`) — so no Rust, no fixture and no expected transcript were produced for it, and `DG-01` and `DG-03` carry the reason and the restore step. And three acceptance criteria — `SC-1`, `SC-10` and `SC-11` — read `RUN` in that ledger, with their results at `blueprint/plan/STATUS.md:110`, `:119` and `:120`; they are not held back by a missing toolchain, since `rustc` and `cargo` 1.99.1 are present on this host, and the ledger records the toolchain and the run at `blueprint/plan/STATUS.md:55`. What remains is the combined-tree re-execution `SC-11` requires, which the team owes and which is the clause that criterion itself carries. Every other criterion's state, and the reason for it, is in the same table.

## What this index deliberately leaves out

- **The review.** The one review table, with a row per artifact and per build increment and with its Status and Reviewer columns, is the Agent Action Plan's Blueprint Plan Review. No artifact of this folder is rated, ranked or marked here, and this file carries no Status or Reviewer column of its own.
- **The states.** They live in the ledger and the log, which are updated in the same commit as the work they record; this file would be a second answer to the same question.
- **The quantities.** They live in the nine committed CSVs and in the one artifact that owns each; nothing above restates a measurement, and every link leads to the document that owns the figure a reader came for.
- **Any further artifact.** The set is the 24 artifacts the request names plus the three run records. A 25th artifact here, or a fourth run record, would be a defect rather than an addition.
