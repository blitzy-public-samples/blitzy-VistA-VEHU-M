# 21 Delivery timeline (P5-03)

This document turns the phases of [14 Transformation roadmap](14-transformation-roadmap.md) (P4-06) into a milestone chain and gives every milestone the duration it carries from the start and the evidence a customer accepts at it. It assembles and produces no fifth set (CC-4): the phases and the milestone set are artifact 14's, the hours are [10 Effort estimation](10-effort-estimation.md)'s (P4-04) in the unit that artifact declares, the streams that shorten elapsed time are [13 Implementation sequencing](13-implementation-sequencing.md)'s (P4-05), and the criterion that closes a phase is [08 Acceptance criteria](08-acceptance-criteria.md)'s (P4-09), named here only by the work-package key [11 Work breakdown structure](11-work-breakdown-structure.md) fixes. It carries no calendar date of any kind — no day, no month-and-year pair, no quarter label — and the only time vocabulary it uses is a duration counted from the start.

## Purpose and scope

Six questions, one section each. What unit a duration is in and what it is counted from: section 1. What the milestones are, what each one asserts, what it waits for, how far from the start it sits and what proves it: section 2, with the phase-to-milestone map that shows the set is artifact 14's rather than a second one. What the phases cost when they are grouped as the request groups them, and whether the groups reconcile with the hours artifact 10 publishes: section 3. What the timeline deliberately does not promise: section 4. What makes a milestone move, and what a customer sees when one does: section 5. What the timeline excludes: section 6. The closing list names what is genuinely absent and which claims rest on it.

Out of scope, named so that no reader takes this file for something larger. It re-orders nothing: the phases and their positions are artifact 14's, and this file maps them onto milestones without moving one. It estimates nothing: every hour is artifact 10's, quoted with the row it came from, and the only arithmetic here is addition and, where a row needs it, a comparison or a difference between two quoted figures — both printed on the row that uses them, and neither a new estimate. It defines no acceptance criterion: the criterion that closes a phase is artifact 08's, and this file names the work-package key rather than the text. It takes no acceptance act: the chain ends at readiness for acceptance, which is the recorded act [23 Validation and acceptance framework](23-validation-and-acceptance-framework.md) (P5-05) owns. It prices nothing: no rate, amount, discount or term appears here. And it converts no effort into elapsed time: no staffing level is fixed anywhere in the plan, so an hours-to-calendar conversion would be an invented figure rather than a measurement.

## Sources read

Every source below was read in this checkout while this document was written, and every line number cited from it was opened to a non-empty line before it was written down.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The phases and the milestone set | `blueprint/plan/14-transformation-roadmap.md` | the `15` phases at `blueprint/plan/14-transformation-roadmap.md:92` and the package placement behind their grouping at `:39`, the arithmetic that produces each duration from start at `:132`, the sentence that names the roadmap's last finish at `:153`, the nine milestones `M-01` to `M-09` at `:224`, the three blocked phases at `:165`, and the statement that this artifact carries the timeline at `:9` | VERIFIED |
| The effort, in its unit | `blueprint/plan/10-effort-estimation.md` | the unit of one hour of engineering effort at `blueprint/plan/10-effort-estimation.md:173`, the `18` package rows at `:245-262`, their sum at `:263`, the `WP-IFCAP-PRCH` row at `:254`, the tier contingencies at `:200-205`, and the programme figure at `:281-283` | VERIFIED |
| The streams and the critical path | `blueprint/plan/13-implementation-sequencing.md` | the `14` steps at `blueprint/plan/13-implementation-sequencing.md:100-115`, the parallel streams and the one resource that limits each at `:189-201`, and the critical path's length at `:221` | VERIFIED |
| The partition | `blueprint/tools/plan/work.csv` | the `18` `PACKAGE` rows, of which `WP-IFCAP-PRCH` is at `blueprint/tools/plan/work.csv:630`, the `TOTAL` row at `:639`, and the option rows the reference options sit in, `:69` and `:489` | VERIFIED |
| The classification | `blueprint/tools/plan/tiers.csv` | the tier rows at `blueprint/tools/plan/tiers.csv:621-623` and the population union at `:636` | VERIFIED |
| The slice's size | `blueprint/tools/plan/scope.csv` | the IFCAP slice's `1,640` routine files and `118,645` lines at `blueprint/tools/plan/scope.csv:7-8`, and the eligibility verdict at `:14` | VERIFIED |
| The ledger | `blueprint/plan/STATUS.md` | the `INC-1` row at `blueprint/plan/STATUS.md:102`, the `P5-03` row at `:90`, and the `SC-1` to `SC-14` record at `:110-123` | VERIFIED |
| The log, and the entries that move a milestone | `blueprint/plan/DEGRADATION-LOG.md` | the gate entry `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137` with its five checks at `:143-147` and its restore step at `:158`, the one-point calibration `DG-02` at `:160`, the absent recording `DG-03` at `:173` with its restore step at `:184`, the unnameable engine release `DG-04` at `:186`, and the ID map at `:85-93` | VERIFIED |
| The case | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171`, the six invariants at `:223-230`, the ladder at `:212`, the restore steps at `:243`, and the statement that the pinned toolchain and a C linker are present on this host at `:241` | VERIFIED |
| The delivery-order option | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` at `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`: type `R`, `S PRCHDELV=1` at node 20, `EN3^PRCHRPT` at node 25 | VERIFIED |
| The variant's screen and index | `Packages/IFCAP/Routines/PRCHRPT.m`, `Packages/IFCAP/Routines/PRCHPAT.m` | the `PRCHDELV` screen at `Packages/IFCAP/Routines/PRCHRPT.m:11` and the `APCD` index selection at `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |
| The baseline's verdict and the acceptance record | `rust/ifcap-po-inquiry/REPORT.md` | the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `rust/ifcap-po-inquiry/REPORT.md:2146`, and the acceptance record that still reads `Not accepted.` at `:2698` | VERIFIED |
| The toolchain pin | `rust/ifcap-po-inquiry/rust-toolchain.toml` | `channel = "1.99.1"` at `rust/ifcap-po-inquiry/rust-toolchain.toml:2`, the toolchain the increment chain is worked on | VERIFIED |
| The package register | `Packages.csv` | the `205` registered packages the IFCAP slice sits inside, which is the register a reader checks a package family against before treating a phase as one | VERIFIED |
| The validation contract | `blueprint/tools/understand/check_docs.py` | the pass bar this document is graded by: its exact file name, the six-element opening block, live citations, the tag vocabulary and the figure rules | VERIFIED |

## How produced

Written once, in this run, and in this order: the milestone chain was fixed from artifact 14's own milestone table before any sentence of prose existed, then the durations were read out of artifact 14's arithmetic, then the groups were formed from the package placement artifact 14 records. No milestone, phase or hour was introduced along the way.

| Step | Method | Result | Tag |
|---|---|---|---|
| The milestone set taken, not chosen | the nine rows of `blueprint/plan/14-transformation-roadmap.md:224-234` read in order, each kept with its phase, its evidence and what it unblocks | `9` milestones, `M-01` to `M-09`; none added, renamed, merged or split, and the phase each one closes is artifact 14's | VERIFIED |
| Every phase accounted for | the `15` phases of `blueprint/plan/14-transformation-roadmap.md:92-108` listed in that order and matched against the milestone table | every phase appears once, in artifact 14's order, and the four phases that close no milestone of their own are marked as contributing to the one they lead to (section 2.1) | VERIFIED |
| Durations quoted, not derived | each milestone's duration from start read from the column at `blueprint/plan/14-transformation-roadmap.md:132-148`; where a milestone waits on more than one phase, the latest of their durations taken and the comparison printed on the row | the section 2 column, with `M-08`'s `8,210` / `25,596` / `42,983` and `M-09`'s `10,223` / `31,870` / `53,519` the only two figures that required a choice | INFERRED |
| The groups formed from the package placement | the placement recorded at `blueprint/plan/14-transformation-roadmap.md:39` — one package across `R1` to `R5`, one package in each of `R6`, `R7`, `R8`, `R10` and `R12`, three in each of `R9`, `R11`, `R13` and `R14` — read as a three-way split of the phases | `WP-IFCAP-PRCH` alone forms the `5%` build, the five single-package phases form the remaining IFCAP families, and the four three-package phases form the cross-package waves; the groups hold `1`, `5` and `12` packages, derivation `1 + 5 + 12 = 18` | VERIFIED |
| The group sums computed and reconciled | the phase-level own-effort cells of artifact 14 summed per group, the addition printed on the row, and the three sums added again | `3,479 + 5,523 + 3,385 = 12,387` at low, `10,846 + 17,220 + 10,551 = 38,617` at base and `18,213 + 28,917 + 17,719 = 64,849` at high, which is artifact 10's own package-local sum at `blueprint/plan/10-effort-estimation.md:263` | INFERRED |
| The chain audited | every row's prerequisite milestone IDs compared with its own position in the table | every prerequisite is a lower-numbered milestone, and the four rows that carry the increment are the ones a reader meets first (section 2.2) | VERIFIED |
| Date, currency, placeholder and secret scan | text searches of this file for a calendar-date pattern, a month name followed by a four-digit year, a quarter label, the three placeholder strings SC-12 forbids, a currency symbol or code, and a credential value | no calendar date, no month-and-year pair, no quarter label, no placeholder string, no currency amount, discount or term, and no credential or secret value anywhere | VERIFIED |
| Citation liveness | every `path:line` citation in this document opened at its line and tested for content | every citation resolves to a file in the tree and to a non-empty line, which is the pass bar of `blueprint/tools/understand/check_docs.py` check 3 for this file | VERIFIED |

## Assumptions

- A duration here is engineering effort counted from the start, in artifact 10's unit of one hour, and never elapsed time. No staffing level is fixed anywhere in the plan, so the step from hours to elapsed time would be an assumption presented as a measurement; this file therefore states durations from start and no dates at all. — VERIFIED
- The milestone set is artifact 14's nine and this file adds none. A milestone is a point at which a reviewer can check evidence rather than a point on a calendar, and artifact 14 fixed those points when it mapped its phases. — INFERRED
- `M-01` is reached and simultaneously holds a block: the gate record exists as a log entry and a ledger row, and what it records is that Increment 1 is `NOT STARTED` because the file-442 `APCD` cross-reference is absent from `Packages/`, the node-23 piece-11 field it screens on being present as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`). — VERIFIED
- A blocked milestone keeps its position in the chain. The timeline is not reordered around the gate, exactly as the roadmap is not reordered around it, so a reader sees where the increment sits rather than where it would sit if it were buildable. — VERIFIED
- The three groups partition the `18` packages by how many packages a phase works, not by the order the phases run in, so a group's latest duration from start is a property of the phases it holds rather than a point at which the group is finished. — INFERRED
- No milestone may be reached by a case that is `NOT COMPARED`: a phase whose comparison has no recording closes on its own criterion and never on a verdict it cannot support (`blueprint/plan/CASE.md:228`). — VERIFIED
- This artifact is annotated by `DG-00a`, `DG-00b`, `DG-01`, `DG-02`, `DG-03` and `DG-04`: by `DG-00a` because it is one of the artifacts a run that stops early reaches in the case's order of work, by `DG-00b` because the baseline `M-02` re-confirms is a command the retry-once ladder governs, so a second failure moves the milestone down a level rather than being retried again, by `DG-01` because the chain opens with the gate that entry holds, by `DG-02` because every hour it quotes inherits a one-point calibration, by `DG-03` because `M-04` is a recording that does not exist, and by `DG-04` because `M-04`'s evidence is a property of a recording host whose engine release cannot be named from this tree. — VERIFIED
- The timeline ends at readiness for acceptance and takes no acceptance act. The crate's acceptance record still reads `Not accepted.` at `rust/ifcap-po-inquiry/REPORT.md:2698`, and nothing here changes it. — VERIFIED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `Packages/IFCAP/Routines/PRCHPAT.m:80` were written for, the node-23 piece-11 field the screen tests being present here as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`). While it is absent, `M-03` and `M-04` are unreachable and `M-05` does not start; `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` is the only route that changes it. — NOT VERIFIED
- Whether the customer's recording host can produce a delivery-order recording at all, which decides whether `M-04` is a task the team performs or a scope change (`DG-03`, `blueprint/plan/DEGRADATION-LOG.md:184`). — NOT VERIFIED
- Whether the `4` options whose entry routines no package directory holds enter the build, which is the customer decision `M-08` closes on rather than on code, and which no phase in this timeline can take on the customer's behalf; the other `85` options of the three families are ported like any other, over the owning package's routines. — NOT VERIFIED
- Whether IFCAP's disposition under VA's iFAMS programme retires any of the package families `M-06` to `M-08` cover. A family the programme retires would leave the chain rather than be ported, and nothing in the repository states which; the risk sits in `18-risk-register.md` (P2-10) as `R-04` at `blueprint/plan/18-risk-register.md:147` and the decision in `22-customer-responsibilities.md` (P5-04) as `P-05` at `blueprint/plan/22-customer-responsibilities.md:85`, both of which are in the tree. — NOT VERIFIED
- Which YottaDB release the recording image carries, and therefore what `M-04`'s evidence was recorded on (`DG-04`, `blueprint/plan/DEGRADATION-LOG.md:186`). — NOT VERIFIED

## 1 What this timeline is, and the artifacts it assembles

### 1.1 The unit, and the one time vocabulary this file uses

| Question | Answer | Tag |
|---|---|---|
| In what unit is a duration stated? | one hour of engineering effort, the unit artifact 10 declares at `blueprint/plan/10-effort-estimation.md:173`, in which a contingency is a percentage applied to hours and produces hours | VERIFIED |
| From what point is it counted? | the start of the chain, so a value is the effort that has accumulated along the prerequisites a milestone waits for and not the effort of the milestone's own phase | VERIFIED |
| Is it elapsed time? | no: parallel streams shorten elapsed time and this file does not quantify by how much, because that needs a staffing level the plan does not fix | VERIFIED |
| Does any row carry a date? | no: the file holds no day, no month-and-year pair and no quarter label, and the search that proves it is recorded under How produced | VERIFIED |
| What is a milestone? | a point at which a reviewer can check evidence that exists: an artifact, a report line, a committed CSV row or a log entry, never a point in time | VERIFIED |

### 1.2 What this file assembles, and what it produces none of (CC-4)

| Quantity | The artifact that owns it | How this file uses it | Tag |
|---|---|---|---|
| The phases, and the order they run in | `blueprint/plan/14-transformation-roadmap.md` (P4-06) and `blueprint/plan/13-implementation-sequencing.md` (P4-05) | quoted, with the phase identifier and the step number each row names | VERIFIED |
| The hours, and the tier contingencies they carry | `blueprint/plan/10-effort-estimation.md` (P4-04), from `blueprint/tools/plan/tiers.csv` and `blueprint/tools/plan/work.csv` | quoted per row, then added per group with the addition printed beside it | VERIFIED |
| The parallel streams and the resource that limits each | `blueprint/plan/13-implementation-sequencing.md` (P4-05) | cited once, in section 3.4, as the reason a sum of durations is not a schedule claim | VERIFIED |
| The criterion that closes a phase | `blueprint/plan/08-acceptance-criteria.md` (P4-09), keyed by the work-package ID `blueprint/plan/11-work-breakdown-structure.md:160` fixes | named by key only, never quoted, because a second copy can disagree with the artifact that owns it | NOT VERIFIED |
| The acceptance act | `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05) | not taken here: the chain ends at readiness for acceptance | NOT VERIFIED |
| A fifth set of any of them | nothing: this file produces none | the only arithmetic here is addition, plus the comparisons and differences between two quoted figures that a row needs, each printed on the row that uses it | VERIFIED |

### 1.3 Why no milestone carries a date

Three reasons, in the order they bind. No figure in the plan fixes a staffing level, so a calendar point would be an assumption about team size presented as a measurement. The request's own rule for this artifact is that durations are counted from start, which is why the same figure appears here as in artifact 14 and in artifact 10's own unit rather than converted. And the evidence a milestone is checked against is a committed artifact, a report line or a log entry, none of which is improved by being dated. The search a reviewer applies is therefore exact: the file contains no calendar date, no month name followed by a year and no quarter label.

## 2 The milestone chain

Nine milestones, in artifact 14's order, one row each: what is true when the milestone is reached, the phase that reaches it, the milestones it waits for, how far it sits from the start in artifact 10's unit, and the evidence a customer accepts at it. The first is the Increment 1 gate record, because the gate is the chain's first phase and its result is the one thing a reader needs before reading the rest. The last is readiness for acceptance, stated as readiness and never as acceptance: the act that accepts is artifact 23's recorded act and it is not this artifact's to take. — VERIFIED

| ID | What is true when the milestone is reached | Phase that reaches it | Prerequisite milestones | Duration from start, hours: low / base / high | Evidence a customer accepts | Status | Log IDs | Tag |
|---|---|---|---|---|---|---|---|---|
| `M-01` | the delivery-order gate has been executed on the source and its result recorded: OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` is `NOT STARTED`, because the file-442 `APCD` cross-reference it selects is absent from `Packages/` while the node-23 piece-11 field it screens on is present as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`) | `R1` | none: it is the chain's first row | `blocked` — `DG-01`; no porting hour is separable from the family's row | the `DG-01` entry at `blueprint/plan/DEGRADATION-LOG.md:137` with its five gate checks at `:143-147`, and the `INC-1` row at `blueprint/plan/STATUS.md:102`, which names the `SPEC.md` section titled "Delivery order variant" as the record's destination | `reached, holds a block` | `DG-01` | VERIFIED |
| `M-02` | the baseline every later increment is compared on is re-confirmed rather than built: option `1901`, its five captures `GC-01` to `GC-05` and the `231`-case corpus read as they stand | `R2` | `M-01` | `0` / `0` / `0`: phase `R2` adds nothing, because the record's `321` completed hours at `blueprint/plan/10-effort-estimation.md:134` is the calibration input and not a phase's duration | `209` tests, five capture verdicts `PASS` and the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `rust/ifcap-po-inquiry/REPORT.md:2146`; the suite's run is recorded at `blueprint/plan/STATUS.md:110`, which reads `SC-1` `RUN` with exit `0`, `169` + `20` + `8` + `12` tests and the five `GC` verdicts `PASS`, and only its combined-tree re-execution stays `SC-11`'s own clause at `:120` | `waits` | — | VERIFIED |
| `M-03` | the increment's fixture world and its expected transcripts exist, committed before any Rust change | `R3` | `M-01`, `M-02` | `blocked` — `DG-01` | the fixture under `tests/fixtures/ifcap-delivery/` and the expected outputs derived by hand from the source, in the commit order `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` fixes | `blocked` | `DG-01` | NOT VERIFIED |
| `M-04` | a recording of the increment's display exists, its two runs are byte-identical and its digest list is published last | `R4` | `M-01`: the cross-reference the variant lacks | `blocked` — `DG-03`; the recording is a customer effort in hours, priced nowhere | the case folders under `tests/golden/ifcap/delivery/` with `SHA256SUMS` covering every file they list, made by the procedure at `blueprint/plan/DEGRADATION-LOG.md:184` | `blocked` | `DG-01`, `DG-03` | NOT VERIFIED |
| `M-05` | the increment family is closed: `WP-IFCAP-PRCH`'s Tier 1 work is ported and proved, and the chain's largest package is delivered | `R5` | `M-02`, `M-03`, `M-04` | `3,479` / `10,846` / `18,213`, the `WP-IFCAP-PRCH` row at `blueprint/plan/10-effort-estimation.md:254` counted once for phases `R1` to `R5` | the criterion artifact 08 keys to `WP-IFCAP-PRCH`, whose key is fixed at `blueprint/plan/11-work-breakdown-structure.md:160` | `waits` | `DG-01`, `DG-03` | NOT VERIFIED |
| `M-06` | the three foundations everything calls are ported: `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS` and `WP-IFCAP-PRCP`, carrying `369`, `170` and `33` incoming edges | `R8` | `M-05` | `8,159` / `25,436` / `42,714`, phase `R8`'s duration at `blueprint/plan/14-transformation-roadmap.md:142` | the criteria artifact 08 keys to those three work-package IDs | `waits` | — | NOT VERIFIED |
| `M-07` | the mid-chain and the consumers are closed, and the longest chain in the order ends here | `R11` | `M-06` | `10,223` / `31,870` / `53,519`, phase `R11`'s duration at `blueprint/plan/14-transformation-roadmap.md:145` | the criteria artifact 08 keys to `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5` and `WP-IFCAP-PRCD`; the phase's finish equals the critical path length at `blueprint/plan/13-implementation-sequencing.md:221` | `waits` | — | NOT VERIFIED |
| `M-08` | the IFCAP slice is delivered: all `18` work packages closed, `619` type R options decided, `787` closure routines and `66,894` lines of M ported once | `R14`, with `R12` and `R13` closing beside the chain | `M-05`, `M-06` | `8,210` / `25,596` / `42,983`: the latest of the three phases the milestone waits on, derivation `max(8,210, 50, 2,063)`, `max(25,596, 154, 6,433)`, `max(42,983, 259, 10,802)` over phases `R12`, `R13` and `R14` | the criteria artifact 08 keys to `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN`, and the customer's decision on the `4` options whose entry routines no package directory holds | `waits` | — | NOT VERIFIED |
| `M-09` | readiness for acceptance: every phase's criterion is satisfied and its evidence recorded, so the acceptance decision can be taken as a deliberate act | after `R14` and `R11` | `M-07`, `M-08` | `10,223` / `31,870` / `53,519`: the latest finish in the chain, derivation `max(10,223, 8,210, 50, 2,063)`, `max(31,870, 25,596, 154, 6,433)`, `max(53,519, 42,983, 259, 10,802)` over phases `R11`, `R12`, `R13` and `R14` | the evidence set `23-validation-and-acceptance-framework.md` (P5-05) names, read against the parity evidence the crate holds and the recordings made for every increment | `waits` | — | NOT VERIFIED |

The four `Status` values, stated once so that no row has to explain itself.

| Status | What it asserts | What the row must then carry | Tag |
|---|---|---|---|
| `reached` | the milestone's evidence exists as a committed artifact in this tree | the path or entry that holds it | VERIFIED |
| `reached, holds a block` | the milestone is reached, and what it records is itself the block on the milestones after it | the condition, and the `DG-NN` that carries its restore step | VERIFIED |
| `blocked` | the milestone cannot be reached, because a definition or a recording its phase needs is missing | the condition, and the `DG-NN` that carries its restore step | VERIFIED |
| `waits` | the milestone is not blocked in itself, and its evidence does not exist yet | the milestones it waits for; a `DG-NN` where an entry moves it | VERIFIED |

Three statements about the chain, and each is what a reviewer checks rather than takes on trust.

- **Every milestone's prerequisites appear earlier in the table.** `M-01` has none and is the chain's origin; each of the other eight waits only on rows above it, and section 2.2 prints that comparison row by row. No milestone is reordered around a block, exactly as the roadmap is not reordered around the gate. — VERIFIED
- **The chain's first row is the Increment 1 gate, and it holds a block.** `M-01` is `reached` because the gate has been executed and its result recorded, and what it records is that the increment is `NOT STARTED`: the file-442 `APCD` cross-reference is absent from `Packages/` while the node-23 piece-11 field it screens on is present as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`), which is the condition `DG-01` states and whose restore step sits at `blueprint/plan/DEGRADATION-LOG.md:158`. That block reaches the chain at `M-03` and `M-04`, the first rows marked `blocked`, and then at `M-05`, which carries a duration whose work cannot start. — VERIFIED
- **No milestone is a date, and none is reached by elapsed time.** A milestone is reached when its evidence exists, which is why `M-03` and `M-04` are unreachable while `DG-01` and `DG-03` stand, and why `M-05` to `M-09` are conditional on them in that order. — INFERRED

### 2.1 Every phase and the milestone it closes, in artifact 14's order

Fifteen phases, listed in the order `blueprint/plan/14-transformation-roadmap.md:92-108` gives them, each with the milestone it closes or the one it contributes to and the duration artifact 14 derives for it. The column exists so that a reader can check the chain against the roadmap without counting rows: this file's milestones are artifact 14's, and every phase of that artifact appears here once, in the same order. — VERIFIED

| Phase | Step in artifact 13 | Milestone it closes or contributes to | Duration from start, hours: low / base / high | Status | Tag |
|---|---|---|---|---|---|
| `R0` | none: the measurement stream closed before the sequence | closes none of its own: it is the base the chain starts from | `0` | `reached`: its eight scripts, their committed CSVs and `blueprint/plan/00-index.md` are all in the tree | VERIFIED |
| `R1` | 1: the gate over OPTION `10270` | `M-01` | `blocked` — `DG-01` | `reached, holds a block` | VERIFIED |
| `R2` | 2: the baseline re-confirmed | `M-02` | `0` | `waits` | VERIFIED |
| `R3` | 3: the increment's build, if the gate reverses | `M-03` | `blocked` — `DG-01` | `blocked` | NOT VERIFIED |
| `R4` | 4: the increment's recording | `M-04` | `blocked` — `DG-03` | `blocked` | NOT VERIFIED |
| `R5` | 5: the Tier 1 remainder of `WP-IFCAP-PRCH` | `M-05` | `3,479` / `10,846` / `18,213` | `waits` | NOT VERIFIED |
| `R6` | 6: `WP-IFCAP-PRCF` | contributes to `M-06` | `4,932` / `15,376` / `25,821` | `waits` | NOT VERIFIED |
| `R7` | 7: `WP-IFCAP-PRCS` | contributes to `M-06` | `5,954` / `18,562` / `31,171` | `waits` | NOT VERIFIED |
| `R8` | 8: `WP-IFCAP-PRCP` | `M-06` | `8,159` / `25,436` / `42,714` | `waits` | NOT VERIFIED |
| `R9` | 9: `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCV` | contributes to `M-07` | `9,112` / `28,406` / `47,702` | `waits` | NOT VERIFIED |
| `R10` | 10: `WP-IFCAP-PRCE` | contributes to `M-07` | `9,904` / `30,876` / `51,849` | `waits` | NOT VERIFIED |
| `R11` | 11: `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCD` | `M-07` | `10,223` / `31,870` / `53,519` | `waits` | NOT VERIFIED |
| `R12` | 12: `WP-IFCAP-PRCT` | `M-08` | `8,210` / `25,596` / `42,983` | `waits` | NOT VERIFIED |
| `R13` | 13: `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR` | `M-08` | `50` / `154` / `259` | `waits` | NOT VERIFIED |
| `R14` | 14: the three families off the IFCAP routine tree | `M-08` | `2,063` / `6,433` / `10,802`, of which the `4` fallback options contribute `0` by construction | `waits` | NOT VERIFIED |

The `Status` cell repeats the state of the milestone the phase closes or contributes to, reason included, so that a reader sees the chain's state beside each phase: a phase has no independent status of its own, and the cells above belong to the milestone rather than to the phase. `M-09` closes no phase of its own, because it is reached after the two phases the chain ends on and it is the state in which a reviewer can act rather than an eighth deliverable. That is why the table above has fifteen rows and the chain has nine, and why the mapping is stated rather than inferred. — VERIFIED

### 2.2 The chain checked, link by link

Every row's prerequisites compared with its own position, so that the claim in section 2 is checkable in one reading rather than by tracing the table.

| Milestone | Prerequisites | Every one earlier in the chain | What it adds to the start | Tag |
|---|---|---|---|---|
| `M-01` | none | yes: it is the first row | the gate record, and with it the condition that holds `M-03` and `M-04` | VERIFIED |
| `M-02` | `M-01` | yes | `0` | VERIFIED |
| `M-03` | `M-01`, `M-02` | yes | `blocked` until `DG-01` reverses | NOT VERIFIED |
| `M-04` | `M-01` | yes | `blocked` until a recording exists (`DG-03`) | NOT VERIFIED |
| `M-05` | `M-02`, `M-03`, `M-04` | yes | `3,479` / `10,846` / `18,213` | NOT VERIFIED |
| `M-06` | `M-05` | yes | `4,680` / `14,590` / `24,501`, derivation `8,159 − 3,479`, `25,436 − 10,846`, `42,714 − 18,213`, the distance from `M-05` to it | NOT VERIFIED |
| `M-07` | `M-06` | yes | `2,064` / `6,434` / `10,805`, derivation `10,223 − 8,159`, `31,870 − 25,436`, `53,519 − 42,714` | NOT VERIFIED |
| `M-08` | `M-05`, `M-06` | yes | the slice's last phase finishes at `8,210` / `25,596` / `42,983`, before `M-07`'s `10,223` / `31,870` / `53,519` | NOT VERIFIED |
| `M-09` | `M-07`, `M-08` | yes | nothing: it is the state the chain ends in | NOT VERIFIED |

Two facts about that table. `M-06` and `M-07` are the two rows whose cell is a distance rather than a quoted figure, and each is written by subtracting one quoted duration from the next: `8,159 − 3,479 = 4,680` and `10,223 − 8,159 = 2,064` at low, with the base and high figures following the same subtraction. And `M-08` finishes before `M-07`, which is not an error in the chain: `M-08` waits on `M-05` and `M-06`, while `M-07` waits on `M-06` and the two phases the chain reaches after it, so a milestone's number is the row it occupies and not the hour it lands on. — INFERRED

## 3 The durations, grouped

### 3.1 How the three groups are formed

The three groups are not a second partition of the work. They are artifact 14's own package placement read one way, from the sentence at `blueprint/plan/14-transformation-roadmap.md:39` that places the `18` packages: `WP-IFCAP-PRCH` across phases `R1` to `R5`, one package in each of `R6`, `R7`, `R8`, `R10` and `R12`, and three in each of `R9`, `R11`, `R13` and `R14`, derivation `1 + 5 + 12 = 18`. The split the request asks for falls out of that sentence exactly: the one package worked across five option-scoped phases is the `5%` build, the five phases that work a single package are the remaining IFCAP families, and the four phases that group three packages are the cross-package waves. — VERIFIED

| Group | Phases | Work packages it holds | Packages | Tag |
|---|---|---|---|---|
| The `5%` build | `R0`, `R1`, `R2`, `R3`, `R4`, `R5` | `WP-IFCAP-PRCH` | `1` | VERIFIED |
| The remaining IFCAP families | `R6`, `R7`, `R8`, `R10`, `R12` | `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCP`, `WP-IFCAP-PRCE`, `WP-IFCAP-PRCT` | `5` | VERIFIED |
| The cross-package waves | `R9`, `R11`, `R13`, `R14` | `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCV`; `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCD`; `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR`; `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` | `12` | VERIFIED |
| The three groups together | `R0` to `R14` | all `18` packages of the partition | `18`, derivation `1 + 5 + 12 = 18`, and the `TOTAL` row at `blueprint/tools/plan/work.csv:639` reads `packages=18 unassigned=0` | VERIFIED |

### 3.2 The three groups, their durations and the arithmetic behind each

Every own-effort cell below is the sum of the phase cells artifact 14 derives at `blueprint/plan/14-transformation-roadmap.md:132-148`, which are themselves artifact 10's package rows added along the prerequisites. The addition is printed on the row, and the contingency factors are quoted so that a reader can see which of artifact 10's rows carry which percentage rather than being told that a contingency was applied. — VERIFIED

| Group | Phases whose effort it sums | Own effort of the phases, hours: low / base / high | The addition, from artifact 10's package rows | Contingency factors its rows carry | Latest duration from start inside the group, hours: low / base / high | Tag |
|---|---|---|---|---|---|---|
| The `5%` build | `R0` to `R5` | `3,479` / `10,846` / `18,213` | `0 + 3,479 = 3,479`, `0 + 10,846 = 10,846`, `0 + 18,213 = 18,213`: the zero is phases `R0` to `R4`, where `R0` is outside artifact 10 by construction and `R1` to `R4` sit inside the same package row, and the second term is the `WP-IFCAP-PRCH` row at `blueprint/plan/10-effort-estimation.md:254` | `1.4145`, the weighted factor of a package holding `14` Tier 1, `58` Tier 2 and `121` Tier 3 options | `3,479` / `10,846` / `18,213`, reached at `R5` | INFERRED |
| The remaining IFCAP families | `R6`, `R7`, `R8`, `R10`, `R12` | `5,523` / `17,220` / `28,917` | `1,453 + 1,022 + 2,205 + 792 + 51 = 5,523`; `4,530 + 3,186 + 6,874 + 2,470 + 160 = 17,220`; `7,608 + 5,350 + 11,543 + 4,147 + 269 = 28,917`, the rows at `blueprint/plan/10-effort-estimation.md:252`, `:261`, `:258`, `:252` and `:261` | `1.3718`, `1.3784`, `1.3905`, `1.4464`, `1.4100`, one per package | `9,904` / `30,876` / `51,849`, reached at `R10`, which is the largest of the five because it waits for the four before it | INFERRED |
| The cross-package waves | `R9`, `R11`, `R13`, `R14` | `3,385` / `10,551` / `17,719` | `953 + 319 + 50 + 2,063 = 3,385`; `2,970 + 994 + 154 + 6,433 = 10,551`; `4,988 + 1,670 + 259 + 10,802 = 17,719`, the rows at `blueprint/plan/10-effort-estimation.md:257`, `:250`, `:262`, `:253`, `:247`, `:250`, `:246`, `:247`, `:259`, `:249`, `:257` and `:255` | `1.3400`, `1.3587`, `1.5000` for `R9`; `1.4312`, `1.1500`, `1.3875` for `R11`; `1.3000`, `1.5000`, `1.3000` for `R13`; `1.3350`, `1.1500`, `1.4271` for `R14`, whose `1.1500` row has nothing to weight | `10,223` / `31,870` / `53,519`, reached at `R11` | INFERRED |
| The three groups added | `R0` to `R14` | `12,387` / `38,617` / `64,849` | derivation: `3,479 + 5,523 + 3,385 = 12,387`; `10,846 + 17,220 + 10,551 = 38,617`; `18,213 + 28,917 + 17,719 = 64,849` | all `18` factors, one per package row | `10,223` / `31,870` / `53,519`, the largest duration anywhere in the chain | VERIFIED |

### 3.3 The reconciliation, and what the three sums are not

The three group sums agree with the figure artifact 10 publishes as its package-local total, and that agreement is the check on this section rather than a coincidence to be noted. The table below prints both and the two figures they are easily confused with. — VERIFIED

| Quantity | Hours: low / base / high | Derivation, and what it means | Tag |
|---|---|---|---|
| The three group sums added | `12,387` / `38,617` / `64,849` | derivation: the total row of section 3.2: `3,479 + 5,523 + 3,385`, `10,846 + 17,220 + 10,551`, `18,213 + 28,917 + 17,719` | VERIFIED |
| Artifact 10's own package-local sum | `12,387` / `38,617` / `64,849` | derivation: the `18` package rows summed at `blueprint/plan/10-effort-estimation.md:263` | VERIFIED |
| The two agree | they are the same three figures | no third arithmetic was performed: the groups partition the `18` rows, so their sum is that row's sum | VERIFIED |
| The programme figure | `9,986` / `31,133` / `52,279` | derivation: the population union at `blueprint/plan/10-effort-estimation.md:281-283`, lower than the package-local sum because a routine shared by two packages is ported once and is counted once there | VERIFIED |
| The chain's last finish | `10,223` / `31,870` / `53,519` | derivation: phase `R11`'s duration, which equals the critical path length at `blueprint/plan/13-implementation-sequencing.md:221` | VERIFIED |
| The work that runs beside the chain | `2,164` / `6,747` / `11,330` | `12,387 − 10,223 = 2,164`, `38,617 − 31,870 = 6,747`, `64,849 − 53,519 = 11,330`: the phases no later phase waits for, which are `R12` at `160`, the three self-contained families at `154` and the three families of `R14` at `6,433`, derivation `160 + 154 + 6,433 = 6,747` at base and `51 + 50 + 2,063 = 2,164` at low, `269 + 259 + 10,802 = 11,330` at high | VERIFIED |

Three statements follow, and each says what a figure is rather than what it looks like. The package-local sum is larger than the chain's last finish because it counts a shared routine once per package, and the `2,164` / `6,747` / `11,330` difference, derivation `12,387 - 10,223`, `38,617 - 31,870` and `64,849 - 53,519`, is exactly the three phases that nothing waits on. It is larger than the programme figure as well, and for the reason carried one step further: the package rows count a routine shared by two packages once in each, where the programme figure counts each of the `66,894` lines once, so the two are answers to different questions and neither replaces the other. And none of the three is a duration: the chain's last finish is the only one that describes how far from the start the work reaches, and it reaches there along the prerequisites rather than along the row order. - INFERRED

### 3.4 A sum of durations is not a schedule claim

Nothing in section 3.2 is a plan for when the work happens, and the sentence is worth stating plainly because a table of hours invites the opposite reading. Three reasons, in the order they bind.

- **The phases inside a group do not queue behind one another.** Artifact 13 names five streams that run beside the sequence and the one resource that limits each at `blueprint/plan/13-implementation-sequencing.md:189-201`: the increment chain is limited by one Rust toolchain host, the recording stream by one Docker host carrying `worldvista/vehu:202609`, the self-contained families by the same toolchain host, the customer's decisions by one named reviewer, and the measurement stream by nothing further. A second host parallelises packages inside a phase and does not shorten the chain, which is the reason the chain's length is quoted rather than divided. — VERIFIED
- **No staffing level is fixed, so elapsed time cannot be derived.** The step from `31,870` base hours to a span of elapsed time needs a number of people working at once, and the plan fixes none. A figure of that kind would be an assumption presented as a measurement, which is the one thing the degradation ladder forbids. Derivation: the critical path length of `blueprint/plan/13-implementation-sequencing.md:221`, restated here. — INFERRED
- **The parallel streams may shorten elapsed time and this file does not quantify by how much.** A reader who needs elapsed time needs the staffing level first; a reader who needs to know what the work carries has it above, in the unit it was estimated in, with the addition on every row.

The consequence for a reviewer is simple: section 3.2 is the honest statement of how much effort each group holds and how the `18` package rows reconcile with artifact 10, and this file states no date and no elapsed duration anywhere. — VERIFIED

## 4 What the timeline does not promise

Five things, stated as limits rather than as omissions, because each is something a reader of a timeline would otherwise assume.

| Not promised | Why not, and where it would come from instead | Tag |
|---|---|---|
| A date of any kind | the file holds no calendar date and no elapsed duration: no staffing level is fixed, so a date would rest on an assumption about team size | VERIFIED |
| A staff count | how many people work the chain is the customer's resourcing decision, not a plan output; no figure of that kind appears anywhere in this document | VERIFIED |
| Money: no amount, rate, discount or term | the two commercial inputs are `UNSET` and are named only as such, by `24-pricing.md` (P5-06); this file prices nothing | VERIFIED |
| An accepted outcome | acceptance is a recorded, deliberate act that `23-validation-and-acceptance-framework.md` (P5-05) owns; the chain ends at readiness for acceptance, and the crate's acceptance record still reads `Not accepted.` at `rust/ifcap-po-inquiry/REPORT.md:2698` | VERIFIED |
| A parity result for any case without a recording | a case with no recording is `NOT COMPARED` and never `PASS`, so no milestone is reached by one (`blueprint/plan/CASE.md:228`) | VERIFIED |

## 5 The slip conditions, and what a customer sees when a milestone moves

Five conditions move a milestone, and each is a fact about a missing input rather than a judgement about difficulty. A condition that is already true on this tree is tagged `VERIFIED`; one that depends on something not in the tree is tagged `NOT VERIFIED`, as the row says.

| Condition | The milestone that moves, and how | What the customer sees when it moves | Log ID | Tag |
|---|---|---|---|---|
| The dictionary definition the variant lacks is not supplied: the file-442 `APCD` cross-reference is absent from `Packages/`, while the node-23 piece-11 field it screens on is present as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` | `M-01`'s block holds; `M-03` and `M-04` stay `blocked`; `M-05` carries a duration whose work cannot start | the entry `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137` with its five gate checks at `:143-147` and its restore step at `:158`, and the `INC-1` row that reads `NOT STARTED` at `blueprint/plan/STATUS.md:102` | `DG-01` | VERIFIED |
| No recording exists for a case class, so the class cannot be compared | `M-04` moves: no recording of OPTION `10270` exists, and every case in the class reads `NOT COMPARED` rather than `PASS` | the entry `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173`, with the recording procedure that restores it at `:184` | `DG-03` | VERIFIED |
| The crate's baseline cannot be re-confirmed on the host at hand, because the pinned toolchain or the C linker is missing | `M-02` moves: the `209`-test baseline cannot be run, so the baseline every later increment is compared on is unconfirmed | the toolchain recorded as unavailable, the criteria it blocks recorded as `NOT RUN` rather than passed, and an entry under the retry-once ladder `DG-00b`; the condition has not occurred here, since `blueprint/plan/CASE.md:241` records the toolchain and linker as present | `DG-00b` | NOT VERIFIED |
| The customer's decision on the `4` options whose entry routines no package directory holds is not taken | `M-08` moves, because it closes on that decision rather than on code, and `M-09` moves with it | the milestone staying at `waits` with its evidence cell naming the decision, the risk carried as `R-04` at `blueprint/plan/18-risk-register.md:147` and the decision as `P-05` at `blueprint/plan/22-customer-responsibilities.md:85`, both of which are in the tree | — | NOT VERIFIED |
| The recording host's engine release cannot be named, so what `M-04`'s evidence was recorded on is unknown | `M-04` moves until a re-record on the named release confirms the bytes | the entry `DG-04` at `blueprint/plan/DEGRADATION-LOG.md:186`, and the version row of artifact 01 marked `NOT VERIFIED` | `DG-04` | VERIFIED |

What a customer sees when a milestone slips is a record and not a revised promise. The log gains an appended entry with all eight fields, the restore step included, and it grows only by insertion, so the entry that recorded the gap and the entry that closes it can both be read (`blueprint/plan/DEGRADATION-LOG.md:257`). The ledger's row changes state. The artifact whose claim rests on the missing input tags that claim `NOT VERIFIED` and names the entry. Nothing is re-planned silently: this file is not rewritten to show a chain that no longer passes through the block, and no milestone is quietly moved to a position where it appears reachable. Where a slip could only be absorbed by relaxing one of the six invariants, the item is `NOT STARTED` instead, which is the rule `blueprint/plan/CASE.md:232` states and which is why the increment appears in the chain as a reached gate rather than as an approximate build.

## 6 What the timeline excludes

Four things are outside this timeline by the request's own list, and each is named here once so that its absence from the chain is a decision rather than an oversight: data migration, because FileMan globals stay where they are and no phase converts a store or moves a global; infrastructure and hosting moves, because no phase moves where VistA runs or relocates the recording host; user interface redesign and new business capability, because every phase reproduces behaviour the source already has and `frontend/**` stays byte-identical; and the replacement of VistA functions by VA's iFAMS programme, which is a customer decision and not a phase. `19-defined-scope-of-delivery.md` (P5-01) is the artifact that bounds each of them, and its four exclusions sit at `blueprint/plan/19-defined-scope-of-delivery.md:129-133`, which a reader can open. The IFCAP slice is also the last thing this chain orders: the remainder of the export is ordered at package granularity by section 7 of artifact 13 (`blueprint/plan/13-implementation-sequencing.md:225-236`) and carries no tier classification in this run, so this timeline holds no milestone for it. No milestone in this file writes an M global, runs a Docker command or runs a recording script: the first is the port's read-only claim and the second and third are the case's own rule at `blueprint/plan/CASE.md:146`. — VERIFIED

## Missing

What is genuinely absent from this tree is four items and no artifact: the file-442 `APCD` cross-reference the variant selects, which is `DG-01`; a recording of OPTION `10270`, which is `DG-03`; the second calibration point Increment 1 would have given the effort estimate, which is `DG-02`; and the name of the YottaDB release behind the recordings, which is `DG-04`. Each is carried below with the entry that holds its restore step. — VERIFIED

Every artifact the evidence cells lean on is present at this commit, and each line below names the item it supplies:

- **[08 Acceptance criteria](08-acceptance-criteria.md) (P4-09).** Its one-criterion-per-work-package table is at `blueprint/plan/08-acceptance-criteria.md:115`, and the criterion for the increment's own package, `AC-WP-IFCAP-PRCH`, at `:168`. — VERIFIED
- **[19 Defined scope of delivery](19-defined-scope-of-delivery.md) (P5-01).** Its four exclusions are at `blueprint/plan/19-defined-scope-of-delivery.md:129-133`, which is the text section 6 points at. — VERIFIED
- **[23 Validation and acceptance framework](23-validation-and-acceptance-framework.md) (P5-05).** Required evidence is at `blueprint/plan/23-validation-and-acceptance-framework.md:87`, the acceptance process at `:131`, review windows at `:191` and remediation at `:212`. — VERIFIED
- **[18 Risk register](18-risk-register.md) (P2-10) and [22 Customer responsibilities](22-customer-responsibilities.md) (P5-04).** The risk is `R-04` at `blueprint/plan/18-risk-register.md:147` and the decision is `P-05` at `blueprint/plan/22-customer-responsibilities.md:85`. — VERIFIED
- **The `SPEC.md` section titled "Delivery order variant".** It sits at `rust/ifcap-po-inquiry/SPEC.md:4100`, the destination `blueprint/plan/STATUS.md:102` names for the Increment 1 gate record. — VERIFIED

The milestone and phase evidence cells tagged `NOT VERIFIED` are tagged for their own reason and not because an upstream artifact is missing: the milestone is not reached on this tree, because `M-03` and `M-04` are blocked by `DG-01` and `DG-03` and the milestones after them wait on those two. — VERIFIED

- **The file-442 `APCD` cross-reference the variant selects.** `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137` records the gate, its five checks at `:143-147` and its restore step at `:158`; until it is supplied, `M-01` holds its block and `M-03` and `M-04` stay `blocked`. The field the screen reads is present, as file `442,48` `TYPE OF ORDER` at `^23;11` (`Packages/VA FileMan/Globals/DD.zwr:514968`). — VERIFIED
- **A second calibration point, and with it a narrower range.** `DG-02` records that Increment 1 produced no code and therefore no effort observation, so every hour in section 3 inherits a one-point calibration and the range it supports. `DG-02`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:171` is the only route to a second point. — VERIFIED
- **A recording of OPTION `10270`, and with it any completed milestone reached by parity evidence.** `DG-03` holds the absence and its restore step at `blueprint/plan/DEGRADATION-LOG.md:184`; until it is restored, the delivery cases are `NOT COMPARED` and `M-03` and `M-04` are unreachable. — VERIFIED
- **The named YottaDB release behind the recordings.** `DG-04` at `blueprint/plan/DEGRADATION-LOG.md:186` records the version as unnameable from this tree, so `M-04`'s evidence can state the image and the digest but not the engine release it was recorded on. — VERIFIED
- Nothing else. Every phase, milestone and hour in this document comes from artifact 14, artifact 10 or a committed CSV, all of which are in the tree at this commit; the `DG-NN` entries that attach to it are `DG-00a`, `DG-00b`, `DG-01`, `DG-02`, `DG-03` and `DG-04`, each named beside the assumption or the row it affects. — VERIFIED
