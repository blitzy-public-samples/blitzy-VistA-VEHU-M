# 13 Implementation sequencing (P4-05)

This document fixes the order the work is done in. It takes the `18` work packages of [11 Work breakdown structure](11-work-breakdown-structure.md) (P4-01) as the units, the `49` directed cross-package pairs and `705` edges of [12 Work dependency matrix](12-work-dependency-matrix.md) (P4-03) as the directions those units must respect, and the effort of [10 Effort estimation](10-effort-estimation.md) (P4-04) as the size of each. It states one numbered sequence, the parallel streams that run beside it and the single resource that limits each, the critical path, and what follows once the IFCAP slice is delivered. It orders and nothing else: it measures, estimates and prices nothing, and every figure below is quoted from a committed CSV or from artifact 10's own row and cited to it (CC-4).

## Purpose and scope

Four questions, one owner each. What rule decides the order, and why a work package cannot be the unit of it: section 1. Which step does which work, in what order, waiting on what, and proved by what: section 2, the sequence, with the IFCAP increments at its head in sections 3 and 4. What runs beside the sequence and what limits each stream: section 5. What the longest chain is and how long it is in artifact 10's effort unit: section 6. Section 7 states what follows the 5% at package granularity, section 8 what this order deliberately never sequences, and section 9 walks the sequence to prove that no step precedes what it depends on.

The unit of the sequence is one step: a set of work packages worked together, closed by an evidence item a reviewer can apply. The unit of scope inside a step is `PI-1`'s — one OPTION with its routine closure, weighted by lines of M and classified into a tier — which is why the first five steps are one package's work cut by option rather than by routine.

Out of scope, named so that no reader takes this file for something larger. It estimates no effort: every hour here is quoted from `10-effort-estimation.md`, whose one-point calibration is `DG-02`. It prices nothing: `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` and are named only as such, by `24-pricing.md` (P5-06). It fixes no duration, phase or milestone: `14-transformation-roadmap.md` (P4-06) turns this order into phases and `21-delivery-timeline.md` (P5-03) into milestones, both as durations from start and never as dates. It defines no acceptance: the criterion each step is closed by is `08-acceptance-criteria.md`'s (P4-09), and this file names the key of it. And it re-derives no partition and no edge: the packages are artifact 11's and the pairs are artifact 12's, cited and never recomputed.

## Sources read

Every source below was read in this checkout while this document was written. The two plan CSVs were parsed with the Python `csv` module rather than split by a shell field separator, because several option names carry a comma inside a quoted field.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The partition | `blueprint/tools/plan/work.csv` | every scope cell of section 2: the `18` `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638`, the `TOTAL` row at `:639`, and the two reference options at `:69` and `:489` | VERIFIED |
| The classification | `blueprint/tools/plan/tiers.csv` | the tier counts of section 7 at `blueprint/tools/plan/tiers.csv:621-623`, the population union at `:636`, and the exercised closure of both reference options at `:69` and `:489` | VERIFIED |
| The scope measurement | `blueprint/tools/plan/scope.csv` | the IFCAP slice's size and share at `blueprint/tools/plan/scope.csv:7-9`, and the remainder of the export at `:11` and `:12` | VERIFIED |
| The effort | `blueprint/plan/10-effort-estimation.md` | every effort cell of sections 2 and 6: the `18` package rows at `blueprint/plan/10-effort-estimation.md:245-262`, their sum at `:263`, and the programme figure at `:281-283` | VERIFIED |
| The calibration's weakness | `blueprint/plan/10-effort-estimation.md` | the one-point calibration at `blueprint/plan/10-effort-estimation.md:145-155`, and the statement that sequencing is this artifact's at `:298` | VERIFIED |
| The partition's rule | `blueprint/plan/11-work-breakdown-structure.md` | the package table at `blueprint/plan/11-work-breakdown-structure.md:138-158`, the statement that routine figures are package-local at `:188`, and the criterion-key convention at `:160` | VERIFIED |
| The dependency directions | `blueprint/plan/12-work-dependency-matrix.md` | the `49` pairs at `blueprint/plan/12-work-dependency-matrix.md:139-187`, the degrees at `:195-208`, the hub routines at `:216-228`, the prerequisites per package at `:331-350`, the foundations at `:373-382`, the chain ends at `:390-398`, the `17` mutual pairs at `:406-424`, and the hand-over to this artifact at `:369` | VERIFIED |
| The gate | `blueprint/plan/DEGRADATION-LOG.md` | the five gate commands and their results at `blueprint/plan/DEGRADATION-LOG.md:143-147`, the entry `DG-01` at `:137` with its restore step at `:158`, `DG-02` at `:160`, `DG-03` at `:173`, `DG-04` at `:186`, and the ID map at `:87` | VERIFIED |
| The ledger | `blueprint/plan/STATUS.md` | the `INC-1` row at `blueprint/plan/STATUS.md:102`, the `P4-05` row at `:82`, and the `SC-1` to `SC-14` record at `:110-123` | VERIFIED |
| The case | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171`, the degraded-mode rules and the six invariants at `:212-232`, and the ban on a Docker command at `:146` | VERIFIED |
| The delivery-order option | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `10270` at `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`: type `R`, `K PRCHDELV` at node 15, `S PRCHDELV=1` at node 20, `EN3^PRCHRPT` at node 25 | VERIFIED |
| The ported option | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `1901` `PRCH DISPLAY PO` at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`, action `EN3^PRCHRPT` | VERIFIED |
| The variant's screen | `Packages/IFCAP/Routines/PRCHRPT.m` | the `PRCHDELV` lookup screen at `Packages/IFCAP/Routines/PRCHRPT.m:11` | VERIFIED |
| The variant's index | `Packages/IFCAP/Routines/PRCHPAT.m` | the index selection that names `APCD` at `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |
| The validation record | `blueprint/tools/understand/check_docs.py` | the pass bar this document is graded by: the exact file name, the six-element opening block, live citations, the tag vocabulary and the figure rules | VERIFIED |

## How produced

The order was decided by three inputs and nothing else: the prerequisite rows of artifact 12 section 4.1, the foundations of its section 5.1, and the requirement that the IFCAP increments head the sequence.

| Step | Method | Result | Tag |
|---|---|---|---|
| Foundation order taken, not chosen | the incoming-edge weights of `blueprint/plan/12-work-dependency-matrix.md:373-382` read in descending order | the four foundations — `WP-IFCAP-PRCF` `369`, `WP-IFCAP-PRCS` `170`, `WP-IFCAP-PRCH` `80`, `WP-IFCAP-PRCP` `33` — are placed at or before the steps that call them, or the call is deferred with a reason (section 9) | VERIFIED |
| Every package placed once | the `18` `PACKAGE` rows of `blueprint/tools/plan/work.csv:621-638` listed and matched against the steps of section 2 | `18` packages over `14` steps, no package in two steps and none unassigned | VERIFIED |
| Every prerequisite checked | for each step, the packages it names compared with the prerequisite cells of `blueprint/plan/12-work-dependency-matrix.md:331-350` | every prerequisite resolves to a lower-numbered step; the `19` pairs where it cannot are listed in section 9 as deferred, with the step each deferral retires at | VERIFIED |
| The pairs counted | the `49` rows of `blueprint/plan/12-work-dependency-matrix.md:139-187` parsed, each caller and callee mapped to the step its package is worked at, and every row tested for whether the callee's step is lower | `30` pairs respected carrying `412` edges, `19` pairs deferred carrying `293` edges, and `412 + 293 = 705` | VERIFIED |
| The effort quoted | the `18` base-effort cells of `blueprint/plan/10-effort-estimation.md:245-262` added per step, and the critical path's length derived from the sum row at `:263` | the step cells of section 2 and the path length of section 6, each with its derivation printed beside it | INFERRED |
| Placeholder, date, currency and secret scan | text searches of this file for the three placeholder strings SC-12 forbids, a calendar-date pattern, a currency amount, and a credential value | no placeholder string, no calendar date, no currency amount, discount or term, and no credential or secret value anywhere | VERIFIED |

## Assumptions

- A step is a unit of delivery and a work package is a unit of scope, so several packages may share a step and one package may span several: the first five steps are `WP-IFCAP-PRCH`'s work cut by option, because the increments the request names are options and not families. — INFERRED
- The sequence orders the IFCAP slice, which the request calls the 5% build: `1,640` routines and `118,645` lines at `blueprint/tools/plan/scope.csv:7-8`. The remainder of the export is ordered by section 7 at package granularity only, because no tier classification of it exists in this run. — VERIFIED
- A cross-package edge whose callee's step is later than its caller's is deferred, not violated: the caller's step carries a shim standing in for the callee, and the shim is retired at the step that ports the callee. This is artifact 12's own alternative — "a Rust counterpart of the callee — or a shim that stands in for it" — at `blueprint/plan/12-work-dependency-matrix.md:55`. — VERIFIED
- A deferred shim is bounded by the exercised closure: it reproduces the callee only on the branches the caller's recorded cases reach, which is CC-5's rule that a branch enters the build only where the specification resolves it and a case exercises it. — INFERRED
- Recording captures is the team's work on its own host, so a recording is an input to a step and never an output of one; a case with no recording is `NOT COMPARED` and is never `PASS` (`DG-03`, `blueprint/plan/DEGRADATION-LOG.md:183`). — VERIFIED
- Increment 1's build is conditional on the gate reversing, and on this tree it cannot: `DG-01` records the absence of the file-442 `APCD` cross-reference, the node-23 piece-11 field the screen reads being present as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`, and every step that would consume the increment is written as conditional rather than as scheduled work. — VERIFIED
- This artifact is annotated by `DG-01`, which names it among the artifacts whose claims rest on the closed increment (`blueprint/plan/DEGRADATION-LOG.md:156`), and by `DG-02` for the effort it quotes, whose calibration is one point deep. — VERIFIED

## Open questions

- Whether the customer will supply the `APCD` cross-reference Increment 1's gate needs — the one definition the gate lacks, the node-23 piece-11 field it screens on being already present at `Packages/VA FileMan/Globals/DD.zwr:514968` — and when. Every step from 3 onward in the 5% build waits on that answer one way or another, and `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` is the only route that changes it. — NOT VERIFIED
- Whether IFCAP's disposition under VA's iFAMS programme retires any of the package families this sequence orders. A family the programme retires would be dropped rather than ported, and nothing in the repository states which; `18-risk-register.md` (P2-10) carries the risk and `22-customer-responsibilities.md` (P5-04) the decision. — NOT VERIFIED
- Whether the three families whose entry points are not IFCAP routines can be sequenced as a port. `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN` hold `89` options whose entry routines are no file under `Packages/IFCAP/Routines`; `85` of those routines are files of another package and are walked over the owning package's routines, which measures `74` closure routines and `12,578` lines for the first family and `35` and `1,722` for the third (`blueprint/tools/plan/work.csv:624`, `:632`), while the four `WP-IFCAP-PRCM` options name routines no package directory holds and carry `0` closure routines and `0` lines on the documented Tier 1 fallback (`:631`), so Step 14 is `85` options of port and `4` of customer decision. — NOT VERIFIED
- Whether the recording host can produce a delivery-order recording at all, which decides whether Step 4 is a task the team performs or a scope change (`DG-03`, `blueprint/plan/DEGRADATION-LOG.md:184`). — NOT VERIFIED
- Whether a package should be marked complete while a shim still stands in for a callee it calls. This document marks the step complete on its own criterion and records the shim's retirement step separately, so a reader can read either way from section 9; the choice belongs with `15-migration-strategy.md` (P4-07), which owns the switch-over rule. — INFERRED

## 1 The ordering rule

### 1.1 Why a work package cannot be the unit of the order

The `18` packages interlock in both directions, and the interlock is measured rather than suspected. `17` of the `49` directed pairs have their reverse in the matrix (`blueprint/plan/12-work-dependency-matrix.md:406-424`), so for each of those pairs whichever side is ported first keeps a call to the M original of the other until the second lands. The weight is concentrated: `652` of the `705` edges end on four packages — `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCH` and `WP-IFCAP-PRCP` — which is `92.5` percent of the cross-package weight (`blueprint/plan/12-work-dependency-matrix.md:384`), and `113` of the `1,640` IFCAP routine files sit in a namespace no package owns, carrying `458` internal edges of their own (`:315-323`).

A strict package order therefore does not exist, and a document that claimed one would be wrong in a way a reader could check in one command. What exists is an order with deferrals: a sequence in which every prerequisite is either satisfied at a lower-numbered step or named as deferred, with the step at which the deferral retires. Section 9 lists all `19`.

### 1.2 The rule, stated once

Three clauses, applied to every step, decide the order.

| Clause | The rule | What it rests on | Tag |
|---|---|---|---|
| 1 — the increment is the unit | A step covers a set of options within one package, ported against recordings of the original, and one package's work may occupy several steps. The IFCAP increments head the sequence, and the request's Increment 1 is its first step. | `PI-1`, the unit of scope; CC-5, an option enters the build only where it is an IFCAP option with a resolved entry point | VERIFIED |
| 2 — the shared routine goes with its first caller | A routine that several packages call is ported by the first increment whose exercised closure reaches it, and its namespace's package step later reuses that port rather than repeating it. `PRCFSITE` is the case that matters: `WP-IFCAP-PRCH`'s increments reach it before `WP-IFCAP-PRCF`'s own step, and it is reached from `9` of the `12` participating packages with `100` edges. | the disposition of the unowned namespaces at `blueprint/plan/12-work-dependency-matrix.md:319`, and the hub table at `:218` | VERIFIED |
| 3 — an edge into a later step is deferred, not violated | Where clause 2 does not reach — the callee is not on the caller's exercised path — the caller's step carries a shim bounded by the branch its cases exercise, and the shim retires at the step that ports the callee. | artifact 12's "or a shim that stands in for it" at `blueprint/plan/12-work-dependency-matrix.md:55`, and the switch-over rule `15-migration-strategy.md` (P4-07) owns | VERIFIED |

### 1.3 What the rule produces

Stepping the packages under those three clauses gives the order below. The foundations go before the families that call them wherever clause 2 does not already carry a routine forward, the consumers follow their callees, the sinks follow their callers, and the three families whose entry points are not IFCAP routines are last because their step blocks nothing and only four of their `89` options wait on a customer decision.

| Group of steps | Steps | What places them there | Tag |
|---|---|---|---|
| The 5% build's increments | 1 to 5 | the request names Increment 1 first, and the package that holds it — `WP-IFCAP-PRCH`, `193` of the `619` options — is also the largest family in the slice | VERIFIED |
| The foundations | 6 to 8 | `WP-IFCAP-PRCF` carries `369` incoming edges and `WP-IFCAP-PRCS` `170`, the two largest in-degrees; `WP-IFCAP-PRCP` follows because `14` of its edges go to `PRCS` | VERIFIED |
| The mid-chain and consumers | 9 to 11 | `WP-IFCAP-PRCB` sends `107` edges to five packages and `WP-IFCAP-PRCE` `156` to four, so each follows the packages it calls; `WP-IFCAP-PRCG` follows `PRCE` on its one edge and `WP-IFCAP-PRC5` follows `PRCB` | VERIFIED |
| The sink and the self-contained families | 12 and 13 | `WP-IFCAP-PRCT` is called only from `WP-IFCAP-PRCP` and calls no package, so it follows its caller; `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2` and `WP-IFCAP-PRCR` call nothing and are called by nothing, so their position is a choice and not a dependency | VERIFIED |
| The families off the IFCAP routine tree | 14 | `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN` hold `89` options whose entry routines are no file under `Packages/IFCAP/Routines`: `85` of those routines are files of another package and are walked there, which gives `74` routines and `12,578` lines for the first family and `35` and `1,722` for the third (`blueprint/tools/plan/work.csv:624`, `:632`), and only the `4` fallback options of the second (`:631`) wait on a customer decision | VERIFIED |

## 2 The sequence

Fourteen steps, in order. Each row names the work packages it works, the scope it covers as `work.csv` states it, the steps it waits on, the effort artifact 10 sizes it at in base hours, the evidence that closes it, and a tag. The `Tag` column grades the evidence cell only: the scope and prerequisite cells are measured from committed CSVs and are quoted, and the tag says how far the closing check is established on this tree.

| Step | Work package(s) | Scope, quoted from `work.csv` | Prerequisites | Base effort, hours (P4-04 §5) | Evidence that closes it | Tag |
|---|---|---|---|---|---|---|
| 1 | `WP-IFCAP-PRCH` — OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` | `1` option, Tier `T1`, `7` closure routines, `572` lines of M (`blueprint/tools/plan/work.csv:489`; `blueprint/tools/plan/tiers.csv:489`) | none: the request orders the gate before any code, so this step precedes all others | inside the `WP-IFCAP-PRCH` row: the increment's own share is the second calibration point `DG-02` records the absence of | the five gate commands at `blueprint/plan/DEGRADATION-LOG.md:143-147`, each re-read in the entry condition of section 3, and the criterion artifact 08 holds for Increment 1 | VERIFIED |
| 2 | `WP-IFCAP-PRCH` — OPTION `1901` `PRCH DISPLAY PO`, the delivered port | `1` option, Tier `T1`, `7` routines, `572` lines (`blueprint/tools/plan/work.csv:69`) | 1 | the calibration input, not a cost to schedule: `321` completed hours in the record `blueprint/plan/10-effort-estimation.md:134` names | SC-1 and SC-10's pass bars, and artifact 08's criterion keyed `WP-IFCAP-PRCH` | INFERRED |
| 3 | `WP-IFCAP-PRCH` — OPTION `10270`'s build, if the gate reverses | the same `1` option, `T1`, `7` routines, `572` lines; the fixture and the hand-derived expected outputs in one commit and the Rust changes in the next | 1, 2 | inside `WP-IFCAP-PRCH`, as step 1 | SC-2 to SC-8, and artifact 08's Increment 1 criterion | NOT VERIFIED |
| 4 | `WP-IFCAP-PRCH` — the increment's recording, `DO-01` to `DO-03` | `3` cases over the same `7`-routine closure, recorded from the original on the team's own host | 1: the definitions the variant screens on | customer effort, stated in hours and priced nowhere (`PI-7`; artifact 22) | SC-2 and SC-3's byte-equal transcripts, which no case can meet without a recording | NOT VERIFIED |
| 5 | `WP-IFCAP-PRCH` — the Tier 1 remainder of the family | `12` of the package's `14` Tier 1 options; the package holds `193` options, `14`/`58`/`121` over the tiers, `243` routines and `22,944` lines (`blueprint/tools/plan/work.csv:630`) | 2, 3, 4 | `10,846` — the package row at `blueprint/plan/10-effort-estimation.md:254`, counted once for steps 1 to 5 | artifact 08's criterion keyed `WP-IFCAP-PRCH` | NOT VERIFIED |
| 6 | `WP-IFCAP-PRCF` — the site-context and yes/no utilities | `71` options, `18`/`14`/`39`, `138` routines, `9,882` lines (`blueprint/tools/plan/work.csv:628`) | 5 | `4,530` (`blueprint/plan/10-effort-estimation.md:252`) | artifact 08's criterion keyed `WP-IFCAP-PRCF` | NOT VERIFIED |
| 7 | `WP-IFCAP-PRCS` — the control-point activity utilities | `58` options, `7`/`23`/`28`, `85` routines, `6,916` lines (`blueprint/tools/plan/work.csv:636`) | 6 | `3,186` (`blueprint/plan/10-effort-estimation.md:260`) | artifact 08's criterion keyed `WP-IFCAP-PRCS` | NOT VERIFIED |
| 8 | `WP-IFCAP-PRCP` — the supply and inventory family | `100` options, `5`/`46`/`49`, `208` routines, `14,792` lines (`blueprint/tools/plan/work.csv:634`) | 6, 7 | `6,874` (`blueprint/plan/10-effort-estimation.md:258`) | artifact 08's criterion keyed `WP-IFCAP-PRCP` | NOT VERIFIED |
| 9 | `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCV` | `5` options `0`/`4`/`1`, `15` routines, `1,654` lines (`blueprint/tools/plan/work.csv:633`); `52` options `5`/`28`/`19`, `56` routines, `3,985` lines (`:625`); `2` options `0`/`0`/`2`, `4` routines, `837` lines (`:638`) | 6, 7, 8 | `2,970`: `741 + 1,809 + 420`, the three package rows at `blueprint/plan/10-effort-estimation.md:257`, `:249` and `:262` | artifact 08's criteria keyed `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB` and `WP-IFCAP-PRCV` | NOT VERIFIED |
| 10 | `WP-IFCAP-PRCE` | `14` options, `1`/`2`/`11`, `65` routines, `5,109` lines (`blueprint/tools/plan/work.csv:627`) | 9: `PRCE` calls `PRCB` on one edge | `2,470` (`blueprint/plan/10-effort-estimation.md:251`) | artifact 08's criterion keyed `WP-IFCAP-PRCE` | NOT VERIFIED |
| 11 | `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCD` | `8` options `1`/`1`/`6`, `17` routines, `1,042` lines (`blueprint/tools/plan/work.csv:629`); `1` option `1`/`0`/`0`, `1` routine, `211` lines (`:623`); `12` options `1`/`5`/`6`, `11` routines, `895` lines (`:626`) | 7 for `WP-IFCAP-PRCD`, 8 and 9 for `WP-IFCAP-PRC5`, 10 for `WP-IFCAP-PRCG` | `994`: `498 + 81 + 415`, the rows at `blueprint/plan/10-effort-estimation.md:253`, `:247` and `:250` | artifact 08's criteria keyed `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5` and `WP-IFCAP-PRCD` | NOT VERIFIED |
| 12 | `WP-IFCAP-PRCT` — the sink | `10` options, `2`/`1`/`7`, `11` routines, `340` lines (`blueprint/tools/plan/work.csv:637`) | 8: `PRCT` is called only from `PRCP`, on three edges | `160` (`blueprint/plan/10-effort-estimation.md:261`) | artifact 08's criterion keyed `WP-IFCAP-PRCT` | NOT VERIFIED |
| 13 | `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR` — the self-contained families | `2` options `0`/`2`/`0`, `1` routine, `26` lines (`blueprint/tools/plan/work.csv:621`); `1` option `0`/`0`/`1`, `1` routine, `118` lines (`:622`); `1` option `0`/`1`/`0`, `3` routines, `193` lines (`:635`) | 2 only: none of the three calls or is called by another package | `154`: `11 + 59 + 84`, the rows at `blueprint/plan/10-effort-estimation.md:245`, `:246` and `:259` | artifact 08's criteria keyed `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2` and `WP-IFCAP-PRCR` | NOT VERIFIED |
| 14 | `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` — the families off the IFCAP routine tree | `50` options `11`/`22`/`17` over `74` routines and `12,578` lines (`blueprint/tools/plan/work.csv:624`); `4` options `4`/`0`/`0` over `0` routines and `0` lines on the Tier 1 fallback (`:631`); `35` options `1`/`11`/`23` over `35` routines and `1,722` lines (`:632`) | none in code: the step blocks no other step | `6,433` — `5,612 + 0 + 821`, the three package rows at `blueprint/plan/10-effort-estimation.md:248`, `:255` and `:256`: `WP-IFCAP-PRCA` at `1,800` / `5,612` / `9,423`, `WP-IFCAP-PRCM` at `0` / `0` / `0` by construction and `NOT VERIFIED`, and `WP-IFCAP-PRCN` at `263` / `821` / `1,379` | artifact 08's criteria keyed `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN`, plus the customer's decision on whether the `4` fallback options enter the build | NOT VERIFIED |

What the table says, in five statements a reader can check.

- The `18` packages are all placed, each in exactly one step, over `14` steps: `12` of them appear in steps 1 to 12, three in step 13 and three in step 14. No package is added, split, merged or renamed (CC-4).
- The five steps of the 5% build are one package's work. `WP-IFCAP-PRCH` holds `193` of the `619` options and both reference options — `1901` at `blueprint/tools/plan/work.csv:69` and `10270` at `:489` — so the request's increment and the already-ported display are the same family, the same tier and the same `7`-routine closure of `572` lines.
- The effort cell of a step is artifact 10's row for its package, or the sum of the quoted rows where a step groups packages, with the addition printed beside it. Steps 1 to 4 carry no cell of their own because artifact 10 sizes packages and not options; their effort is inside step 5's `10,846` and is counted once there. Derivation: artifact 10's `WP-IFCAP-PRCH` row at `blueprint/plan/10-effort-estimation.md:254`.
- Steps 13 and 14 could be moved anywhere after step 2 without breaking a prerequisite: the three self-contained families call nothing and are called by nothing, and the three families off the IFCAP routine tree have no edge at all. They are numbered last because they close the last of the `18`, not because they wait.
- Step 14's `4` fallback options carry `0` effort because their closure and line cells are `0`, not because the work is free, while the other `85` are sized like any other family. Artifact 10 tags the fallback row `NOT VERIFIED` at `blueprint/plan/10-effort-estimation.md:255`, and a later run that builds one of those four options needs a closure the source does not offer at this commit.

## 3 The 5% build at the head: steps 1 to 5

The request's build is Increment 1, and the sequence puts it first. The five steps below are `WP-IFCAP-PRCH`'s work cut by option, and only the first of them is attempted in this run: the gate is executed, and on this tree it closes the increment before any code exists.

### 3.1 Step 1 — the gate, and its outcome on this tree

OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` is an IFCAP option of type `R` whose entry action clears and sets `PRCHDELV` and then enters `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`). With `PRCHDELV` set, the routine replaces the lookup screen with `$P($G(^(23)),U,11)="D"` at `Packages/IFCAP/Routines/PRCHRPT.m:11` and selects the `APCD` index instead of `C` at `Packages/IFCAP/Routines/PRCHPAT.m:80`, so the variant rests on a file-442 cross-reference and a field at node 23 piece 11 — the field this tree holds as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`, the cross-reference it lacks — and the request orders the gate over both before any code.

| Gate check | Command | Result at this commit | Tag |
|---|---|---|---|
| `APCD` among file 442's cross-references | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0` | VERIFIED |
| `APCD` in the new-style index export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The field at node 23 piece 11 | `grep '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` and `sed -n '514968p' "Packages/VA FileMan/Globals/DD.zwr"` | eight nodes whose first is the computed `CJ1` field `23` alone, which are the self-nodes of that computed field while node 23 itself is a storage node shared by the file-442 fields whose 0-nodes name `^23;`; the field the variant screens on is `442,48` `TYPE OF ORDER`, placed at `^23;11` by `^DD(442,48,0)` at `Packages/VA FileMan/Globals/DD.zwr:514968` and indexed by `APC` at `:514216`, whose MUMPS cross-reference keys on `$P($G(^PRC(442,DA,23)),U,11)` at `:514971`, so the screen has a piece to test | VERIFIED |
| `APCD` nodes in the file-442 data export | `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` | `0` of `5` lines | VERIFIED |
| Where the name appears at all | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` alone, at line `80` | VERIFIED |

**The step's outcome on this tree is `NOT STARTED`.** Its delivered form is the gate record that `DG-01` holds at `blueprint/plan/DEGRADATION-LOG.md:137` and that the ledger's `INC-1` row names as the `SPEC.md` section titled "Delivery order variant" (`blueprint/plan/STATUS.md:102`). The increment's size is measured rather than projected: zero lines of M newly covered, zero routines touched, and `0` percent of the `39,621` routine files and `4,192,997` lines of M that `blueprint/tools/plan/scope.csv:2-3` measures.

**The step's entry condition is the restore precondition, and it is the precondition of steps 3 and 4 as well.** `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` fixes it: obtain the file-442 `APCD` cross-reference at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `Packages/IFCAP/Routines/PRCHPAT.m:80` were written for, add it under `Packages/` as the dictionary and data export carry the rest of file 442 — the node-23 piece-11 field the screen reads at `Packages/VA FileMan/Globals/DD.zwr:514968` needs no procurement, because this tree holds it as 442,48 `TYPE OF ORDER` — then re-run the five checks above and require `grep -rl 'APCD' Packages/IFCAP` to name the new definition as well as `PRCHPAT.m`. While the five return what they return now, step 1 closes as it did and steps 3 and 4 do not begin.

Building the increment without those definitions would require inventing them, in order to write the fixture's nodes and to derive the expected transcripts by hand. That would make a Rust-side guess the source of truth for the original and would make expected output depend on the port, which are two of the six invariants no degraded delivery may relax (`blueprint/plan/CASE.md:223-230`). The ladder's prohibition on filling a gap with an estimate is what keeps this step honest, and it is why the step is `NOT STARTED` rather than `PARTIAL`.

### 3.2 Step 2 — the baseline the rest of the sequence stands on

Every later increment's parity claim is read by the same capture reader and compared by the same harness as option `1901`'s, so the baseline is a step and not an assumption. What it holds is already in the tree and is re-confirmed rather than built: the five captures `GC-01` to `GC-05`, the `231`-case corpus, the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `rust/ifcap-po-inquiry/REPORT.md:2146`, and world A's `29,874` nodes at `rust/ifcap-po-inquiry/SPEC.md:1303`. Derivation: the count is the statement at `rust/ifcap-po-inquiry/SPEC.md:1303`, not a recount.

The step closes on SC-1 and SC-10's pass bars: `209` existing tests passing unchanged, the five captures still reading `PASS`, the corpus line still unique, world A's node count unchanged, and clippy, `cargo fmt --check` and the `-D warnings` documentation build exiting `0`. Those commands were run on this tree and are recorded as `SC-1` at `blueprint/plan/STATUS.md:110` and `SC-10` at `blueprint/plan/STATUS.md:119`, which is why the row is tagged `INFERRED` in section 2 — this document ran none of them — and what the boundary integration step owns is `SC-11`'s combined-tree re-execution of that same set, so this step produces no new evidence of its own.

### 3.3 Steps 3 and 4 — the build, and the recording that proves it

Had the gate reversed, step 3 would deliver in the two commits the request fixes and in that order: the fixture world and the expected transcripts derived by hand from `PRCHRPT.m`, `PRCHPAT.m` and `PRCHDP1.m` in one commit, and the Rust changes in the next (`blueprint/plan/DEGRADATION-LOG.md:158`). The order is the invariant rather than a convenience: no Rust output ever becomes an expected value, and no port is derived from a recording (`blueprint/plan/CASE.md:191`). Step 3 also carries the first ports of the two routines the variant's closure reaches but no package owns — `PRCFSITE` in `WP-IFCAP-PRCF` and `PRCUTL` in the namespace `PRCU`, which is no package at all (`blueprint/plan/12-work-dependency-matrix.md:105`) — under clause 2 of section 1.2.

Step 4 is the recording, and it is not this plan's work to perform. Captures are made by the team on its own host, under the corpus conventions `DG-03`'s restore step fixes at `blueprint/plan/DEGRADATION-LOG.md:184`: `load_corpus.sh`, then `record_corpus.sh` twice per case on a fresh container from the recording snapshot so that a two-run identity check is possible, then `check_corpus.sh`, with `SHA256SUMS` published last. It waits on step 1 because the variant cannot be recorded until the definitions it screens on exist, and it is a prerequisite of step 5 because no case in the family can be compared before a recording exists. A case with no recording is `NOT COMPARED`, never `PASS` (`blueprint/plan/DEGRADATION-LOG.md:183`), and `DG-03` records that no recording of OPTION `10270` exists on this tree.

### 3.4 Step 5 — the rest of the family, and why it follows rather than leads

`WP-IFCAP-PRCH` holds `193` of the `619` options over `243` routines and `22,944` lines (`blueprint/tools/plan/work.csv:630`), of which `14` are Tier 1. Two of those `14` are the reference options of steps 1 to 4, which leaves `12` for this step. It follows steps 2, 3 and 4 because the increment establishes the family's closure, its fixture world and its expected-output method, and because three of the `12` reach the same `PRCFSITE` and `PRCUTL` that step 3 ports first.

Tier 1 is the cheapest class the classification has: read-only roll-and-scroll — a `READ`, a line write, a column write, a bell, a form feed — with no FileMan template, no date prompt, no queue and no screen control in the exercised closure (`blueprint/tools/plan/tiers.csv:621`). The `58` Tier 2 and `121` Tier 3 options of the same package are not in this step: the Tier 2 options reach a FileMan facility the crate does not have and the Tier 3 options reach a write path, an RPC, an HL7 driver or a background job, and neither is a step this document schedules inside the 5% build.

## 4 Steps 6 to 14: the remaining IFCAP packages

The sequence leaves the increment family at step 5 and works the other `14` packages. Nothing here is a fallback to the exclusion the request sets: every step is a plan row, no code is written for any of them in this run, and no step receives a duration or a date — the roadmap and the timeline own those.

### 4.1 The foundations: steps 6, 7 and 8

The first three steps after the increment family are the packages everything calls, ordered by in-degree: `WP-IFCAP-PRCF` with `369` incoming edges from `9` packages (`blueprint/plan/12-work-dependency-matrix.md:375`), `WP-IFCAP-PRCS` with `170` from `9` (`:376`), and `WP-IFCAP-PRCP` with `33` from `6` (`:378`). Between them they hold `229` of the `619` options and `31,590` of the `66,894` lines the population must port once. Derivation: the `lines_of_m` cells of those three `PACKAGE` rows in `blueprint/tools/plan/work.csv` summed, against that file's `TOTAL` row.

Each waits on the one before it for a stated reason and not by convention. `WP-IFCAP-PRCS` follows `WP-IFCAP-PRCF` because the two are the most nearly balanced mutual pair in the matrix — `17` edges one way and `10` the other (`blueprint/plan/12-work-dependency-matrix.md:414`) — so neither can be called the other's foundation and the tie is broken by in-degree, with `WP-IFCAP-PRCF`'s `17` edges into `PRCS` shimmed until step 7 retires them. `WP-IFCAP-PRCP` follows both because `14` of its edges go to `PRCS` and `9` to `PRCF` (`:334`).

### 4.2 The mid-chain and the consumers: steps 9, 10 and 11

Step 9 takes the three packages whose callees are in place: `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB` and `WP-IFCAP-PRCV`, which send `16`, `107` and `14` edges out respectively (`blueprint/plan/12-work-dependency-matrix.md:202-203`, `:207`). Step 10 takes `WP-IFCAP-PRCE`, which sends `156` edges to four packages — the second-largest out-degree in the matrix (`:201`) — and waits on step 9 only for the single edge into `PRCB`. Step 11 takes the three families that are pure consumers of what steps 6 to 10 have established: `WP-IFCAP-PRCG`, which reaches `PRCF` on `18` edges and `PRCE` and `PRCH` on one each; `WP-IFCAP-PRC5`, which reaches six packages — `PRCF` three times, `PRCB`, `PRCO`, `PRCP` and `PRCS` twice each and `PRCH` once; and `WP-IFCAP-PRCD`, whose one edge goes to `PRCS`.

### 4.3 The sink and the self-contained families: steps 12 and 13

`WP-IFCAP-PRCT` is a sink: three edges arrive at it from `WP-IFCAP-PRCP` and it calls no package of its own (`blueprint/plan/12-work-dependency-matrix.md:382`, `:400`), so it follows its caller and closes at step 12. Step 13 takes the three families that neither call nor are called by another package — `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2` and `WP-IFCAP-PRCR`, `4` options over `5` routines and `337` lines between them (`26 + 118 + 193`) — and their position is a choice rather than a dependency: they could be worked at any point after step 2.

### 4.4 The families off the IFCAP routine tree: step 14

`WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN` hold `89` of the `619` options, and their entry points name no routine under `Packages/IFCAP/Routines` — the pre-closure census class the classifier records at `blueprint/tools/plan/tiers.csv:627`. `85` of those entry routines are files of another package, `50` under `Accounts Receivable` and `35` under `Equipment Turn-In Request`, so the same walk is made over the owning package's routines and measures `74` closure routines and `12,578` lines for `WP-IFCAP-PRCA` and `35` routines and `1,722` lines for `WP-IFCAP-PRCN` (`blueprint/tools/plan/work.csv:624`, `:632`). Only the four `WP-IFCAP-PRCM` options name routines no package directory holds: they take the documented Tier 1 fallback with `0` closure routines and `0` lines (`:631`), so it is those four, and not the three families, that CC-5's test stops at. — VERIFIED

The step is therefore mostly a port and partly a decision: the `85` options the owning packages' routines measure are sized and sequenced like any other family, while the customer decides whether the `4` fallback options enter the build at all, and a later run that builds one of them needs a closure the source does not offer at this commit (`blueprint/plan/10-effort-estimation.md:311`). It is sequenced last because it blocks nothing, and it is the only step in section 2 whose effort cell carries a package at zero by construction beside two measured rows.

## 5 Parallel streams and the resource that limits each

The sequence is one line, but several of its parts do not wait on each other. Below is what can run beside what, and for each stream the single shared resource that decides how far its parallelism actually reaches.

| Stream | Steps it covers | What confines it | The one resource that limits it | Tag |
|---|---|---|---|---|
| The increment chain | 1, 3, 5 to 12 | every step builds and tests one crate against the same reader, harness and fixtures, so the steps are ordered by what they call rather than by who works on them | one Rust toolchain host with the pinned `1.99.1` toolchain and a C linker (`rust/ifcap-po-inquiry/rust-toolchain.toml:2`): a second host parallelises packages inside a step and does not shorten the chain | VERIFIED |
| The recording stream | 4, and the recording every later increment needs before its cases can be compared | a capture is made from the original on the team's own host and is an input to a step, never an output of one (`blueprint/plan/CASE.md:146`) | one Docker host carrying `worldvista/vehu:202609`, owned by the customer (`22-customer-responsibilities.md`, P5-04, `NOT VERIFIED` here): while it is unavailable every dependent case stays `NOT COMPARED` | NOT VERIFIED |
| The self-contained families | 13 | the three families call nothing and are called by nothing, so they can be worked at any point after step 2 | the same Rust toolchain host as the increment chain, which is why they do not in practice overlap with it | VERIFIED |
| The customer's decisions | 14, and the two decisions that gate the rest: IFCAP's disposition under iFAMS and the recording image's engine release (`DG-04`) | each is a decision by the named owner and none is a code change this plan can make | one named customer reviewer, because the three decisions are taken by the same body and its answers are what the later steps read | NOT VERIFIED |
| The measurement and documentation stream | none: it closed before the sequence begins | the eight scripts and nine committed CSVs that every scope and effort figure here is quoted from are already in the tree | nothing further: the sequence waits on no measurement | VERIFIED |

Two statements bind the second and fourth streams, and neither is this artifact's to relax. Recording captures is the team's work on its own host, not this plan's: the request forbids a Docker command and a recording run, and `DG-03` records that no recording of OPTION `10270` exists (`blueprint/plan/DEGRADATION-LOG.md:173`). And a case with no recording is `NOT COMPARED` and is never `PASS`, which means a step whose recording has not been made is closed by its own criterion and never by a parity claim it cannot support (`blueprint/plan/CASE.md:228`).

## 6 The critical path

The critical path is the longest chain of steps that a later step waits on, and it runs through the increment family and the three foundations. Nine steps, in order, with the reason each link is on it.

| Position | Step | Why it is on the path | Tag |
|---|---|---|---|
| 1 | 1 — the Increment 1 gate | it is the sequence's first step and it waits on a customer-supplied input — the two dictionary definitions — which no work in this plan can substitute for | VERIFIED |
| 2 | 3 — the increment's build | it waits on step 1 reversing the gate, and it is the only step that establishes the family's closure, fixture world and expected-output method | NOT VERIFIED |
| 3 | 5 — the Tier 1 remainder of `WP-IFCAP-PRCH` | it waits on steps 2, 3 and 4, so the recording's availability is on the path and not beside it | NOT VERIFIED |
| 4 | 6 — `WP-IFCAP-PRCF` | the largest in-degree in the matrix, `369`, from `9` packages: everything that follows calls it | NOT VERIFIED |
| 5 | 7 — `WP-IFCAP-PRCS` | the second-largest in-degree, `170`, and the mutual pair with step 6 that the order can break only by placing one of them first | NOT VERIFIED |
| 6 | 8 — `WP-IFCAP-PRCP` | `33` incoming edges, and it is the caller whose sink `WP-IFCAP-PRCT` cannot start without | NOT VERIFIED |
| 7 | 9 — `WP-IFCAP-PRCO`, `PRCB` and `PRCV` | `WP-IFCAP-PRCE` waits on `PRCB` by one edge, so this step and not the larger `PRCE` step is the one that must finish first | NOT VERIFIED |
| 8 | 10 — `WP-IFCAP-PRCE` | it sends `156` edges to four packages, so the families that consume it cannot close before it | NOT VERIFIED |
| 9 | 11 — `WP-IFCAP-PRCG`, `PRC5` and `PRCD` | the last step that another step waits on: `PRCG` follows `PRCE` on one edge, and `PRC5` and `PRCD` follow the foundations | NOT VERIFIED |

Five steps are off the path, and each for a stated reason. Step 2 is the baseline, which produces no new evidence and waits on nothing but step 1. Step 4 is the recording, which waits on step 1 rather than on step 3 and can be made while the build is in progress. Step 12 is `WP-IFCAP-PRCT`, a sink that nothing waits on: it hangs off step 8 rather than off the chain. Step 13's three families have no prerequisite beyond step 2. Step 14 is the three families off the IFCAP routine tree, which block no step and on which nothing waits, and it and step 13 are numbered last only because they close the last of the `18`.

**The path's length is `31,870` hours at base, `10,223` at low and `53,519` at high**, in artifact 10's unit of one hour of engineering effort (`blueprint/plan/10-effort-estimation.md:173`). Those are artifact 10's figures and not a new estimate: the path carries `11` of the `18` packages, so its length is the sum row of the package rows at `blueprint/plan/10-effort-estimation.md:263` — `12,387` / `38,617` / `64,849` — less the seven package rows it does not carry, `51 + 4 + 19 + 27 + 1,800 + 0 + 263 = 2,164` at low, `160 + 11 + 59 + 84 + 5,612 + 0 + 821 = 6,747` at base and `269 + 19 + 99 + 141 + 9,423 + 0 + 1,379 = 11,330` at high, which are `WP-IFCAP-PRCT`, `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN` at `:261`, `:246`, `:246`, `:259`, `:248`, `:255` and `:256`; `12,387 − 2,164 = 10,223`, `38,617 − 6,747 = 31,870` and `64,849 − 11,330 = 53,519`. It is not the programme figure of `31,133` hours at `:282`, because a package row counts a shared routine once in each package that calls it and the programme figure counts it once. Derivation: artifact 10's package-row sum at `blueprint/plan/10-effort-estimation.md:263` less the seven rows the path does not carry, the three additions printed above.

That length carries the one-point weakness `DG-02` records, and it does not narrow it: the same `66,894` lines and the same rate ladder produce a range a factor of `5.2` wide at the programme level (`blueprint/plan/10-effort-estimation.md:290`), and every hour above inherits it. The reason it is quoted rather than recomputed is CC-4's: a second arithmetic of the same quantity is a second answer that a later reader would have to reconcile.

## 7 What comes after the 5%

The 5% build is the IFCAP slice: `1,640` routines and `118,645` lines (`blueprint/tools/plan/scope.csv:7-8`), which is `4.139` percent of the export's `39,621` routine files and `2.830` percent of its `4,192,997` lines (`blueprint/tools/plan/scope.csv:9-10`). Steps 1 to 14 above deliver it. What follows is the other `95` percent, and it is stated here at package granularity only: the phases are `14-transformation-roadmap.md`'s (P4-06) and the milestones `21-delivery-timeline.md`'s (P5-03), both as durations from start with no date.

| What is ordered next | The unit | The quantities, quoted | Tag |
|---|---|---|---|
| The remainder of the export | one package folder under `Packages/`, worked by the same three clauses of section 1.2 | `37,981` routines and `4,074,352` lines of M (`blueprint/tools/plan/scope.csv:11-12`) in `175` `Routines/` folders over `205` registered packages (`:4-5`) | VERIFIED |
| The IFCAP part already classified, for the tier mix the rest inherits | the tier rows of `tiers.csv` | `71` Tier 1, `218` Tier 2 and `330` Tier 3 options over `787` closure routines and `66,894` lines as a population union (`blueprint/tools/plan/tiers.csv:621-623`, `:636`), against `83,244` lines package-local (`blueprint/tools/plan/work.csv:621-638`, whose difference artifact 11 explains at `blueprint/plan/11-work-breakdown-structure.md:188`, derivation: those `PACKAGE` rows summed) | VERIFIED |
| The `89` options whose entry points are not IFCAP routines | the three families of step 14 | `50`, `4` and `35` options; `74` routines and `12,578` lines for the first and `35` routines and `1,722` for the third, measured over the owning package's routines, and `0` routines and `0` lines for the `4` fallback options of the second (`blueprint/tools/plan/work.csv:624`, `:631`, `:632`) | VERIFIED |
| The tier mix of anything outside IFCAP | not measured in this run | no classification of a non-IFCAP option exists: `tiers.csv` classifies the `619` type `R` IFCAP options only, so the same three clauses apply to the remainder without a tier count to size it | NOT VERIFIED |

Three things follow, and each is the reason the section stops at package granularity. The eligibility of the whole export is inside the band the plan assumes — `500000` to `50000000` lines of M, verdict `INSIDE_500K_50M` at `blueprint/tools/plan/scope.csv:14` — so the remainder is a candidate for the same treatment and not a different problem. The remainder carries no tier classification, so an order for it would have to be built on the classification method rather than on counts, which is `17-transformation-feasibility-assessment.md`'s (P2-08) question. And the switch-over from M to Rust is what decides when a ported package actually runs, which `15-migration-strategy.md` (P4-07) owns and this section does not anticipate.

## 8 What this order deliberately does not sequence

Four things are named as exclusions rather than left out, and each is one sentence pointing at the artifact that owns it.

- **Data migration.** FileMan globals stay where they are: no step converts a store, moves a global or changes a data model, and `19-defined-scope-of-delivery.md` (P5-01) names the exclusion with its consequence.
- **Infrastructure or hosting moves.** No step moves where VistA runs, redeploys the loopback bridge or relocates the recording host — the image's YottaDB release is a version change recorded by `DG-04` and owned by `22-customer-responsibilities.md` (P5-04), and a hosting move is excluded by `19-defined-scope-of-delivery.md`.
- **New business capability and user interface redesign.** Every step reproduces behaviour the source already has, `frontend/**` stays byte-identical, and no step redesigns a screen or invents a report, as `19-defined-scope-of-delivery.md` and `06-functional-parity-matrix.md` (P3-11) state.
- **Any option other than OPTION `10270` inside the 5% build.** Steps 5 to 14 are plan rows for later increments: they name the work and write no code in this run, and the request's "port no option other than 10270" binds the build rather than the plan, which `19-defined-scope-of-delivery.md` bounds.

No step in this sequence writes an M global, and no step runs a Docker command or a recording script: the first is the port's read-only claim, the second is the case's own rule at `blueprint/plan/CASE.md:146`.

## 9 The prerequisite audit

### 9.1 Every step waits only on a lower-numbered step

| Step | Prerequisites named in section 2 | Every one lower-numbered | Edges leaving this step's packages for a later step | Tag |
|---|---|---|---|---|
| 1 | none | yes, it is the first | `7` pairs carrying `237` edges, all deferred to steps 6 to 11 | VERIFIED |
| 2 | 1 | yes | none: option `1901` is delivered | VERIFIED |
| 3 | 1, 2 | yes | as step 1, whose packages this step shares | VERIFIED |
| 4 | 1 | yes | none: a recording is not a code step | VERIFIED |
| 5 | 2, 3, 4 | yes | as step 1 | VERIFIED |
| 6 | 5 | yes | `6` pairs carrying `31` edges, deferred to steps 7 to 11 | VERIFIED |
| 7 | 6 | yes | `4` pairs carrying `21` edges, deferred to steps 8 to 10 | VERIFIED |
| 8 | 6, 7 | yes | `1` pair carrying `3` edges, deferred to step 12 | VERIFIED |
| 9 | 6, 7, 8 | yes | `1` pair carrying `1` edge, deferred to step 11 | VERIFIED |
| 10 | 9 | yes | none | VERIFIED |
| 11 | 7, 8, 9, 10 | yes | none | VERIFIED |
| 12 | 8 | yes | none | VERIFIED |
| 13 | 2 | yes | none | VERIFIED |
| 14 | none in code | yes, it waits on a customer decision for its `4` fallback options | none: no edge of the matrix leaves or enters these three families | VERIFIED |

### 9.2 The 19 pairs whose callee is ported later, and where each deferral retires

These are the pairs artifact 12 records at `blueprint/plan/12-work-dependency-matrix.md:139-187` whose callee's step is not lower than its caller's. Each is deferred under clause 3 of section 1.2, and the step that ports the callee is the step at which the deferral retires.

| Caller | Callee | Edges | Why deferred | Retires at step | Tag |
|---|---|---|---|---|---|
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCF` | `146` | the increment's option-scoped steps precede `PRCF`'s package step; the increment ports only `PRCFSITE`, the one `PRCF` routine its closure reaches, so the family's other `PRCF` calls are shimmed | 6 | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCS` | `57` | no `PRCS` routine is on the increment's exercised closure, so the family's `PRCS` calls are shimmed until that package lands | 7 | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCP` | `21` | the same: `PRCP` is a foundation but nothing on the increment's path reaches it | 8 | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCS` | `17` | the two utility families are the most nearly balanced mutual pair in the matrix, so the order breaks the tie by in-degree and shims `PRCF`'s calls into `PRCS` | 7 | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCO` | `10` | a consumer of the foundations, placed after them | 9 | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCE` | `8` | `PRCE` consumes `PRCF` on `99` edges and is placed after its callees | 10 | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCB` | `8` | `PRCB` consumes `PRCS` on `30` edges and follows the foundations | 9 | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCE` | `7` | as the row above: `PRCE` follows its callees | 10 | VERIFIED |
| `WP-IFCAP-PRCP` | `WP-IFCAP-PRCT` | `3` | `PRCT` is a sink called only from `PRCP`, so it follows its caller rather than preceding it | 12 | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCO` | `3` | a consumer of the foundations | 9 | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCP` | `3` | `PRCP` is the last of the three foundations and follows the other two | 8 | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCB` | `2` | as the `PRCB` row above | 9 | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCP` | `2` | as the `PRCP` row above | 8 | VERIFIED |
| `WP-IFCAP-PRCB` | `WP-IFCAP-PRC5` | `1` | a mutual pair with `PRC5`, broken in `PRCB`'s favour because `PRCB` is the larger family and `PRC5` sits in the consumer group | 11 | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCG` | `1` | `PRCG` consumes `PRCF` on `18` edges and is placed with the consumers | 11 | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCO` | `1` | a consumer of the foundations | 9 | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRC5` | `1` | `PRC5` sits in the consumer group, after the foundations it calls | 11 | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCE` | `1` | `PRCE` is the heaviest consumer of the foundations and follows them | 10 | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCV` | `1` | `PRCV` consumes `PRCS`, `PRCP` and `PRCF` and follows them | 9 | VERIFIED |

The arithmetic of the audit, so that a reader can check the order rather than take it on trust: `30` of the `49` pairs are respected, carrying `412` of the `705` edges, and these `19` are deferred, carrying `293`. `412 + 293 = 705`, the total artifact 12 records at `blueprint/plan/12-work-dependency-matrix.md:189`, and `30 + 19 = 49`. The last retirement in the order is step 12, so once step 12 closes, no shim this sequence placed is still standing for a package in the partition.

### 9.3 What the audit does not claim

- It does not claim that a deferred edge is cheap. The `293` deferred edges are `41.6` percent of the cross-package weight, and the two heaviest — `146` into `PRCF` and `57` into `PRCS` — are the increment family's, so the shims the 5% build carries are the largest ones in the slice.
- It does not claim that a shim is a port. A shim covers the branch a recorded case exercises and nothing else (CC-5), so a later increment that reaches another branch of the same callee needs the callee's port and not the shim.
- It does not decide whether a package is complete while a shim stands for a callee it calls. Section 2 closes a step on its own criterion and this section records the retirement step separately, so a reader who needs the stricter rule — no package complete until its deferred edges retire — can read it from the two tables; the choice belongs with `15-migration-strategy.md` (P4-07), which owns the switch-over.
- It does not cover the `458` internal IFCAP edges that touch a namespace no package owns, beyond noting that they are settled by clause 2: a routine in `PRC0`, `PRCU`, `PRC4`, `PRC7`, `PRCX`, `PRCI`, `PRXA` or `PRXK` is ported by the first package that needs it (`blueprint/plan/12-work-dependency-matrix.md:315-323`), and step 3 is where the first two such routines — `PRCFSITE`'s helpers and `PRCUTL` — would land.

## Missing

- **[08 Acceptance criteria](08-acceptance-criteria.md) (P4-09).** This document states no criterion of its own: every evidence cell above names the work-package ID artifact 11 fixes as the criterion's key (`blueprint/plan/11-work-breakdown-structure.md:160`), and each of those keys resolves to its own row of 08's section 2.3 — the `AC-WP-IFCAP-<family>` criteria, one per work package of `work.csv`, the first at `blueprint/plan/08-acceptance-criteria.md:159` — while the cells stay `NOT VERIFIED` here, so a reviewer resolves each key from 08 rather than finding nothing behind it. The steps whose evidence is an AAP criterion instead — SC-1 and SC-10 for step 2, SC-2 to SC-8 for step 3 — are identified by that criterion and not by artifact 08.
- **[22 Customer responsibilities](22-customer-responsibilities.md) (P5-04).** The customer's obligations are 22's section 1, `P-01` to `P-07`, and the `P-07` row at `blueprint/plan/22-customer-responsibilities.md:87` is the recording capacity the recording stream of section 5 rests on beside `DG-03`. The customer's effort stays counted in hours and priced nowhere — `PI-7` counts the recording, the reviews and the sign-off and prices none of them (`blueprint/plan/24-pricing.md:97`) — and this document prices none of it and invents no hour figure for it.
- **[15 Migration strategy](15-migration-strategy.md) (P4-07) and [23 Validation and acceptance framework](23-validation-and-acceptance-framework.md) (P5-05).** The switch-over rule that retires a shim is 15's section 4.1 (`blueprint/plan/15-migration-strategy.md:152-160`), and the acceptance that closes a step once its evidence exists, as a recorded and deliberate act, is 23's section 2.1 (`blueprint/plan/23-validation-and-acceptance-framework.md:145`). The rule and the acceptance act are theirs; this document states the deferral and the retirement step and does not state either. `DG-00c` records that the rollback rule was declared and never exercised.
- **The `SPEC.md` section titled "Delivery order variant".** Step 1's outcome is citable from the crate's specification at `rust/ifcap-po-inquiry/SPEC.md:4100`, which is the destination `blueprint/plan/STATUS.md:102` names for the Increment 1 gate record, as well as from `DG-01` and that ledger row; the section, not this document, is the citation source for it. Nothing in this document depends on the section's text, and the outcome `NOT STARTED` is the ledger's word.
- **The increment's own effort.** `DG-02` records that no second calibration point exists, so no figure here sizes steps 1 to 4 separately: their effort is inside `WP-IFCAP-PRCH`'s `10,846` base hours and is not separable from the family's. A later run that builds the increment appends the second point as `DG-02`'s restore step requires (`blueprint/plan/DEGRADATION-LOG.md:171`). Derivation: the `WP-IFCAP-PRCH` row of `blueprint/plan/10-effort-estimation.md:254`.
- **A closure for the `4` options of step 14 that sit on the rule's Tier 1 fallback.** `WP-IFCAP-PRCM`'s `3094`, `3095`, `3096` and `3098` enter through `^PRCMDOC`, `^PRCMTR` and `^PRCMRD`, files of no package directory in this export, so their closure and line cells are `0` and they carry no effort, no evidence and no parity case behind them until a customer decides whether they enter the build. The other `85` options of the three families are measured work the step carries: `WP-IFCAP-PRCA`'s `74` closure routines and `12,578` lines and `WP-IFCAP-PRCN`'s `35` and `1,722` (`blueprint/tools/plan/work.csv:624`, `:632`).

- Nothing else. Every package, edge and effort figure in this document comes from a committed CSV or from artifact 10's own row, all of which are in the tree at this commit, and no `DG-NN` entry beyond `DG-00c`, `DG-01` and `DG-02` attaches to it.

