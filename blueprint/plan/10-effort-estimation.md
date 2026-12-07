# 10 Effort estimation (P4-04)

This document turns the classified IFCAP population into an effort estimate in hours, with a low, base and high figure for every work package. Two committed measurements own its quantities and it owns neither: `blueprint/tools/plan/tiers.csv` classifies the options into port tiers, and `blueprint/tools/plan/work.csv` partitions them into work packages (CC-4). It quotes both, states the classification rule once, derives one per-line rate from the single measured data point the repository holds, and re-measures no count. It estimates effort and nothing else: it does not price, sequence or schedule.

## Purpose and scope

Five questions are answered, each from a measurement that already exists. How the options were classified, and what the four calibration points had to reproduce before any count was written: section 1. What the calibration is, and how weak it is: section 2. Which unit the estimate is in and how the per-line rate was derived from that one point: section 3. What each tier and each work package is estimated to cost in that unit: sections 4 and 5. What the whole classified population is estimated at, and which of the three views is the figure to price: section 6.

Out of scope, and stated so that no reader takes this file for something larger. It does not price — no rate, currency amount, discount or term appears here, and the two commercial inputs `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` and are named only as such, from `24-pricing.md` (P5-06). It does not sequence the work (`13-implementation-sequencing.md`, P4-05), does not fix durations or milestones (`14-transformation-roadmap.md`, P4-06, and `21-delivery-timeline.md`, P5-03), and does not compute the remaining-scope arithmetic beyond citing `blueprint/tools/plan/scope.csv` through `19-defined-scope-of-delivery.md` (P5-01). Section 7 states each of those boundaries with the artifact that owns it.

## Sources read

Every source below was read in this checkout while this document was written, and the two plan CSVs were parsed with the Python `csv` module rather than by splitting a shell pipeline, because several option names carry a comma inside a quoted field.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The classification | `blueprint/tools/plan/tiers.csv` | read directly: the header and all `636` lines — `619` `OPTION` rows, the three `TIER` rows at `blueprint/tools/plan/tiers.csv:621-623`, the five `CENSUS` rows at `:624-628`, the four `CALIBRATION` rows at `:629-632`, the three `RECONCILIATION` rows at `:633-635` and the `TOTAL` row at `:636` | every tier count, routine count and line count in sections 1, 4 and 6, the marker census, and the four calibration verdicts | VERIFIED |
| The partition | `blueprint/tools/plan/work.csv` | read directly: the header, `619` `OPTION` rows, the `18` `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638` and the `TOTAL` row at `:639` | every row of section 5: the work-package identifiers, option counts, tier composition, closure-routine counts and package-local lines of M | VERIFIED |
| The option census | `blueprint/understand/data/options.csv` | read directly: the header at `blueprint/understand/data/options.csv:1`, the record of option `1901` at `:95` and of option `10270` at `:838` | the type `R` population figure, and the entry point both reference options carry | VERIFIED |
| The tier script | `blueprint/tools/plan/measure_tiers.py` | read directly: the calibration set at `blueprint/tools/plan/measure_tiers.py:271-276`, the command-word vocabulary and the Tier 3 and Tier 2 marker sets at `:311-329`, the roll-and-scroll features at `:1181`, the classifier at `:1218` and the refusal to write a count on a failed calibration at `:1518` | the rule that section 1 states once, and the order in which the script applies it | VERIFIED |
| The partition script | `blueprint/tools/plan/measure_work.py` | read directly: the family rule at `blueprint/tools/plan/measure_work.py:19` and the line-of-M rule at `:70-80` | what a `PACKAGE` row's line count means, which is why a package row and the population total differ (section 6) | VERIFIED |
| The work breakdown | `blueprint/plan/11-work-breakdown-structure.md` | read directly, in full | the package boundaries and their roll-ups, and the recorded relationship between package-local and population-wide routine counts at `blueprint/plan/11-work-breakdown-structure.md:190` | VERIFIED |
| The dependency maps | `blueprint/understand/05-component-dependency-maps.md` | read directly: the worked closure of the ported option at `blueprint/understand/05-component-dependency-maps.md:1153`, whose table totals `455` lines at `:1162` | the five routines and `455` lines of M the published closure of option `1901` names, which the measured walk extends | VERIFIED |
| The effort records | `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md`, `... 9dacbb0d-...md`, `... cba44d3a-...md`, `... d3cd5e06-...md` | read directly: each record's overview at line `5`, and its total and completed hours at `blitzy/documentation/Project Guide - d3cd5e06-5ae1-42c7-8b11-7bb911fc681f.md:18-19` and the equivalent lines of the other three | the four effort records of section 2, and the completed-hours figure the rate ladder is derived from | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | read directly: the three entries that annotate this artifact — `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137-158`, `DG-02` at `:160-171` and `DG-03` at `:173-184` | the identifiers `DG-01`, `DG-02` and `DG-03`, their restore steps, and the reason the calibration has one point | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | read directly: the parity reference at `blueprint/plan/CASE.md:171` and the restore-the-standard part at `:243` | the case the estimate belongs to, and the checks a restored run would re-run | VERIFIED |
| The eligibility measurement | `blueprint/tools/plan/scope.csv` | read directly: its twelve metric rows and its eligibility verdict | the wider scope figure this artifact deliberately does not compute (section 7) | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` | option `1901` `PRCH DISPLAY PO`, type `R`, action `EN3^PRCHRPT`, the calibration point | VERIFIED |
| The ported display | `Packages/IFCAP/Routines/PRCHRPT.m` | read directly at `Packages/IFCAP/Routines/PRCHRPT.m:11` | the screen the delivery-order variant adds, which is the increment this artifact cannot calibrate against | VERIFIED |

## How produced

The document was written once, in this run, and no figure in it was measured here. Each was either quoted from a committed CSV, computed from quoted quantities with its derivation printed beside it, or taken from a Project Guide with the file and line cited.

| Step | Method | Result | Tag |
|---|---|---|---|
| Population taken, not chosen | the `row_kind` column of `tiers.csv` and of `work.csv` counted | `619` `OPTION` rows in each, and the same IEN set in both | VERIFIED |
| Tier and census figures quoted | the `TIER`, `CENSUS`, `CALIBRATION`, `RECONCILIATION` and `TOTAL` rows read from `tiers.csv` | sections 1.1 to 1.3 and 3.4, each cell copied from a named row | VERIFIED |
| Package rows enumerated | the `PACKAGE` rows of `work.csv` read in the CSV's own order | the `18` rows of section 5, and no other: one effort row per package, no more and no fewer | VERIFIED |
| The published census compared | the `AAP_PUBLISHED_CENSUS` reconciliation row read against the five `CENSUS` rows | the CSV records `DIFFERS`; section 1.2 quotes both and names the difference under Missing | NOT VERIFIED |
| The calibration record chosen | the four Project Guides' overviews compared with the port they describe | one record is the port of option `1901` itself and is the calibration input; the other three amend or display that port and are quoted for their spread (section 2.2) | INFERRED |
| The rate ladder derived | the chosen record's completed hours divided by the measured lines of option `1901`'s exercised closure, and the two ends anchored to a second measured quantity | `0.1072`, `0.3342` and `0.5612` hours per line of M, each with its derivation in section 3.2 | INFERRED |
| The contingent effort computed | lines of M multiplied by the rate and by the tier contingency, per tier and per package, each cell rounded to the nearest hour | sections 4, 5 and 6; every cell carries its factors beside it | INFERRED |
| The programme figure computed | the population union of `66,894` lines multiplied by the rate and by the blended contingency | the single row of section 6, which is the figure to price | INFERRED |
| Placeholder, date, currency and secret scan | text searches of this file for the three placeholder strings SC-12 forbids, for a calendar-date pattern, for a currency amount, and for a credential value | no placeholder string, no calendar date, no currency amount or term, and no credential value | VERIFIED |
| Citation liveness | every `path:line` citation in this document opened at its line and tested for content | every citation resolves to a file in the tree and to a non-empty line, which is the pass bar of `blueprint/tools/understand/check_docs.py` check 3 for this file | VERIFIED |

## Assumptions

- The population is the `619` IFCAP options of type `R`, because the request names that population for classification and `measure_tiers.py` classifies exactly those rows; the AAP publishes `662` options of type `R` or `A` (section 0.11.1) and `43` options of type `A` (section 0.6.1's `measure_tiers.py` row), the committed measurement `blueprint/understand/data/options.csv` holds `774` options of the two types over `1,035` rows, of which `619` are type `R` and `155` type `A`, so the measurement supersedes both AAP figures, each tagged `NOT VERIFIED` against that CSV, while the `619` type `R` population the classification runs on is the same under either reading; the `155` type `A` options are inventoried by `blueprint/understand/04-current-state-functional-specification.md` and are not estimated here (CC-5). — VERIFIED
- The effort unit is one hour of engineering effort, and it is the unit `24-pricing.md` (P5-06) prices in. Every figure in sections 3 to 6 is in it. — INFERRED
- Effort is weighted by lines of M on the exercised closure, which is the unit of scope `PI-1` names: one option with its closure, weighted by lines of M and classified into a tier. — VERIFIED
- The per-line rate is an inference from one measured record, not a measurement: the low and high ends are each anchored to a measured quantity and the base is their midpoint, because the record does not say where between them the option's own effort sits (section 3.2). — INFERRED
- The tier contingencies of `PI-6` — Tier 1 `15`, Tier 2 `30`, Tier 3 `50` per cent — are the plan's assumption and not a measurement, and no arithmetic here validates them (section 3.3). — INFERRED
- A work-package row is sized on the package's own closure, and the programme figure on the population-wide union of closure routines, so the package rows sum higher than the programme figure by the lines two or more packages share (section 6). — VERIFIED
- Four options carry no estimate beyond the rule's Tier 1 fallback: `3094`, `3095`, `3096` and `3098` of `WP-IFCAP-PRCM` enter through `^PRCMDOC`, `^PRCMTR` and `^PRCMRD`, which are files in no package directory, so no exercised closure could be measured for them; `blueprint/tools/plan/tiers.csv:97-100` publishes `0` closure routines and `0` lines of M for each and tags the tier `NOT VERIFIED`, because the tier is the rule's fallback rather than a measurement, and there is no line of M to weight for them. — VERIFIED
- The four Project Guides are per-change records on one crate, not four measurements of one port, so their hours are quoted and are not summed (section 2.2). — INFERRED
- This artifact is annotated by `DG-02` in `blueprint/plan/DEGRADATION-LOG.md:160-171`: the calibration rests on one data point because Increment 1 produced no code, and every claim that would rest on a second point is tagged `NOT VERIFIED` here. — VERIFIED

## Open questions

- Whether a second calibration point will ever arrive, and with it the step from Tier 1 evidence to a Tier 2 or Tier 3 estimate that one point cannot support. `DG-02` records it, its restore step is the increment's build, and `18-risk-register.md` (P2-10) carries the misestimate risk it leaves open. — NOT VERIFIED
- Whether Increment 1 will ever be built, and with it the second point itself. `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137-158` records that the delivery-order gate closed the increment before any Rust was written, because the file-442 `APCD` index the variant selects in place of `C` at `Packages/IFCAP/Routines/PRCHPAT.m:80` is absent from `Packages/`, and the screen that tests the field it keys on is present at `Packages/IFCAP/Routines/PRCHRPT.m:11`; the gate record is the whole of its result, so no ported option and no effort observation stands behind it. — VERIFIED
- Whether any parity evidence for OPTION `10270` can be produced, and with it a recorded cost of producing evidence for a new option. `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173-184` records that no recording of the increment exists in the tree, so every delivery case for it is `NOT COMPARED` and this document's calibration has nothing of the increment's to weigh. — VERIFIED
- Whether the four fallback options enter the build at all. They are placed in a work package by `work.csv` but carry no closure, so no effort is estimated for them until the source shows the routines their entry points name; artifact `18-risk-register.md` and `13-implementation-sequencing.md` need the answer too. — NOT VERIFIED
- Whether the four Project Guides' hours can be attributed per change at finer grain than the whole record. Each reports one change's total and completed hours, so the split between the option's own port and the shared runtime is not stated anywhere the plan can read, which is the widest single uncertainty behind the base rate. — NOT VERIFIED
- Whether the customer's own effort — recordings, reviews and sign-off, `PI-7` — belongs in this estimate or only in the customer responsibilities of `22-customer-responsibilities.md` (P5-04). It is stated in hours there and is excluded from every figure here. — INFERRED
- Whether any single tier assignment should be read differently. The assignment is auditable from `tiers.csv` row by row, so a reader can move one option between tiers and see the estimate move, but no such review has been done. — VERIFIED

## 1 The tier rule, stated once

One rule decides the class of every option in this estimate, and it is stated here once and nowhere else in the set. Every IFCAP option of type `R` registered in `Packages/Kernel/Globals/19+OPTION.zwr`, together with the routine closure it exercises, takes the class of the highest-tier feature found on the path the port would exercise. `measure_tiers.py` applies it at `blueprint/tools/plan/measure_tiers.py:1218` against the command-word vocabulary and marker sets at `:311-329` and the roll-and-scroll features at `:1181`; this section states it, and the CSV it writes carries the result.

Two properties of the rule are easy to miss and both are load-bearing. The class is decided on the **exercised** closure — the tags the option's entry point actually reaches — and not on the whole text of every routine the option names, so a marker in a routine the option never reaches cannot decide its tier. And the rule takes the **highest** tier any feature on that path reaches, so one queue call anywhere on the path makes the whole option Tier 2 however many plain reads surround it.

### 1.1 The rule, and the tiers it produces

| Tier | The rule: any feature on the exercised path puts the option in this tier | Options | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|
| `T1` | read-only roll-and-scroll: a `READ`, a line write, a column write, a bell, a form feed — and no FileMan template, no date prompt, no queue and no screen control | `71` | `104` | `10,388` | VERIFIED |
| `T2` | a FileMan print or sort template through `EN1^DIP`, a date prompt through `^%DT`, TaskMan queueing, List Manager or ScreenMan | `218` | `297` | `26,163` | VERIFIED |
| `T3` | a write path, an RPC, an HL7 driver or a background job: a write or kill of a business global, counted whether or not it carries a postconditional and whether or not it sits on an `I`/`ELSE`-guarded line (the postconditional `K` at `PRCH1E.m:14` is such a write path), an RPC entry, an HL7 protocol driver, a TaskMan scheduled entry point | `330` | `551` | `46,034` | VERIFIED |
| Total | the classified population, as the CSV's own `TOTAL` row states it | `619` | `787` | `66,894` | VERIFIED |

Every cell of the three tier rows is copied from `blueprint/tools/plan/tiers.csv:621-623` and the total from `:636`, so nothing is re-measured here. — VERIFIED. The tier row's own basis column records that its routine and line figures are distinct **over the tier**, so a utility shared by two options of the same tier is counted once: the three tier rows therefore sum to `82,585` lines and `952` routines where the population union is `66,894` lines and `787` routines, which is why section 6 does not add them up. Derivation: `10,388 + 26,163 + 46,034 = 82,585` and `104 + 297 + 551 = 952`, against the `66,894` and `787` of the `TOTAL` row. — INFERRED

### 1.2 The marker census before the closure, and its reconciliation

The script's first pass classifies each option by marker text in the option's own action and entry action and in every routine it names, before any closure is walked. That pass is a census, not the classification, and it is quoted here because the AAP publishes a census of its own and the two must be compared rather than merged.

| Class | The `row_kind` of the row that holds it | Options | Tag |
|---|---|---|---|
| A Tier 3 marker in the option's own code or in a routine it names | `CENSUS_T3_MARKED` at `blueprint/tools/plan/tiers.csv:624` | `273` | VERIFIED |
| A Tier 2 marker in the same scope | `CENSUS_T2_MARKED` at `:625` | `183` | VERIFIED |
| No marker, and at least one IFCAP routine named | `CENSUS_NO_MARKER_IFCAP_ROUTINE` at `:626` | `74` | VERIFIED |
| No IFCAP routine named at all | `CENSUS_NO_IFCAP_ROUTINE` at `:627` | `89` | VERIFIED |
| The four classes summed | `CENSUS_TOTAL` at `:628`, verdict `AGREES` | `619` | VERIFIED |
| The census the AAP publishes in its own section 0.11.1 | `AAP_PUBLISHED_CENSUS` at `:633`, verdict `DIFFERS` | `175` / `103` / `50` / `291` | NOT VERIFIED |

The CSV records two stated reasons for the difference, and both are definitional rather than arithmetic. This pass counts a business write in every form that names a `^PRC` or `^PROST` target — a write reached through a piece or extract function included — where the published rule names the literal forms `S ^PRC` and `K ^PRC`; and it treats a named routine as IFCAP's only when a file of that name exists under `Packages/IFCAP/Routines`, so an option whose action names a Kernel routine contributes no IFCAP routine to this census. Neither choice reaches the tier rows, which are settled by the exercised closure: the `89` options of the fourth census class name no IFCAP routine as their entry, and each takes a tier from the exercised closure of the routine it does name exactly as every other option does, so the `273` / `183` / `74` / `89` split changes no estimate in this document. The AAP's published classes are named under Missing, and the measured classes stand. — INFERRED

### 1.3 The four calibration points the counts had to pass

The script writes no tier count at all until four known options land in the tier the plan requires of them; on a failure it stops with one line and writes nothing (`blueprint/tools/plan/measure_tiers.py:1518`). Every count in section 1.1 is therefore post-calibration, and this table is the check that produced it.

| Calibration point | Required tier | Measured tier | Routines | Lines of M | Verdict | Tag |
|---|---|---|---|---|---|---|
| `1901` `PRCH DISPLAY PO`, the ported option | `T1` | `T1` | `7` | `572` | `PASS` | VERIFIED |
| `9424` `PRCP DUE-IN ITEM REPORT` | `T2` | `T2` | `4` | `318` | `PASS` | VERIFIED |
| `9388` `PRCP EMERGENCY STOCK REPORT` | `T2` | `T2` | `4` | `310` | `PASS` | VERIFIED |
| `9469` `PRCP STOCK STATUS REPORT` | `T2` | `T2` | `13` | `1,114` | `PASS` | VERIFIED |

Each row is at `blueprint/tools/plan/tiers.csv:629-632`, with its basis quoted in the row: option `1901` measures Tier 1 from its roll-and-scroll reads and line writes with no template, date prompt, queue or screen control on the exercised path; `9424` and `9388` measure Tier 2 from a print template and a sort template; `9469` measures Tier 2 from a queue call. — VERIFIED

The `1901` row also carries the one difference that matters to the rate in section 3. The published closure of that option is five routines and `455` lines of M, which `blueprint/understand/05-component-dependency-maps.md:1153` works through routine by routine; the measured exercised walk reaches seven routines and `572` lines, adding `PRCHFPNT` with `82` lines and the word-wrap wrapper `PRCUTL` with `35`. The `CLOSURE_1901` reconciliation row at `blueprint/tools/plan/tiers.csv:635` records the difference as `DIFFERS` and reconciles it line by line. Section 3.2 divides by the measured `572` and section 2.4 states what dividing by the published `455` would change. — VERIFIED

### 1.4 What the rule does not decide

- It does not leave an option outside the tiers. The rule yields three tiers, and the delivered CSV assigns one of them to every option in the population: `71 + 218 + 330 = 619`, with no residual class to explain. Four of the `71` Tier 1 options are the rule's fallback rather than a measurement — `3094`, `3095`, `3096` and `3098` of `WP-IFCAP-PRCM` enter through routines that are files in no package directory, so their closure and line cells are `0` and their verdict is `NOT VERIFIED` — which is why that tier's count and the `10,388` lines behind it differ in kind. — VERIFIED
- It does not divide work. A tier classifies an option, and one routine serves options of different tiers, so a tier cannot be a work package: section 5's composition column shows several packages holding options of more than one tier, and `blueprint/plan/11-work-breakdown-structure.md` rejects a tier shard for that reason.
- It does not sequence, estimate or price. Which option is ported first is `13-implementation-sequencing.md` (P4-05); what a tier costs is sections 3 to 6 below; what it is charged at is `24-pricing.md` (P5-06).
- It does not decide whether an option is worth porting. An option is in the build only if it is an IFCAP option of type `R` with a resolved entry point (CC-5), and even then the decision to port it belongs to the backlog and the sequencing artifact.

## 2 The calibration, and how weak it is

An estimate needs at least one measured cost. This repository holds one, it is a record of one option, and this section states exactly which record was used, why, and what a single point cannot support.

### 2.1 The four effort records the repository holds

Four Project Guides sit under `blitzy/documentation/`, each reporting one change's total and completed hours. Each row's hours are quoted from that record's summary table, and each record's own overview sentence is cited so that a reader can see what the hours paid for.

| Record | What its own overview says the change covers | Total hours | Completed hours | Tag |
|---|---|---|---|---|
| `blitzy/documentation/Project Guide - d3cd5e06-5ae1-42c7-8b11-7bb911fc681f.md` | the crate itself: a standard-library-only Rust port of the read-only purchase-order display, reproducing the original's prompts, messages, field order and formatting byte for byte, with the means to prove equivalence — a source contract, a capture harness and a loopback bridge (`:5`), and its achievement line names all `41` source contracts with `108` branches classified against source (`:27`) | `390` | `321` | VERIFIED |
| `blitzy/documentation/Project Guide - cba44d3a-fb41-4a16-9c11-e135b780df6e.md` | the crate amended so that all five captures pass, with one Rust session's output capped and the capture reader the only reader (`:5`) | `371` | `342` | VERIFIED |
| `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md` | a deterministic `231`-session parity corpus added to the same port, with a generator, an offline gate and an integrity-checked reader (`:5`) | `424` | `396` | VERIFIED |
| `blitzy/documentation/Project Guide - 9dacbb0d-90ca-4191-95da-8021b1d2c3d1.md` | a fourth display mode added to the browser front end of the same crate, claiming no new parity evidence (`:5`) | `69` | `52` | VERIFIED |

### 2.2 Which record is the calibration input, and why the four are not summed

The input is the first row's record, `blitzy/documentation/Project Guide - d3cd5e06-5ae1-42c7-8b11-7bb911fc681f.md`, and the reason is what the four records are about. That record is the port of option `1901` itself — the `41` source contracts of `EN3^PRCHRPT`, the store, the capture harness and the bridge that prove it. The other three change the same crate afterwards: one makes the captures pass, one adds a corpus of sessions to its evidence, one displays it in a browser mode. None of them ports an option, so none of them is a second data point for porting an option. — VERIFIED

The four are quoted and never summed. Each reports one change's hours, so adding them would claim a lifetime measurement of the crate that no record states, and a reader who wanted that sum could not verify it from any single file. What the four do supply is a spread: the changes to this one ported option have cost between `52` and `396` completed hours in the records the repository holds, derivation `396 ÷ 52 = 7.6`, so the dearest of them exceeds the cheapest by more than a factor of seven. That spread is the reason no single point is treated as the answer and every figure in this document is a range. — INFERRED

### 2.3 One option deep, not two

The plan's calibration basis is option `1901` **and** Increment 1. Increment 1 produced no code, and therefore no data point: OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` was closed by the delivery-order gate before any Rust was written, because the file-442 `APCD` cross-reference the variant looks up through is absent from `Packages/` (the variant's screen is at `Packages/IFCAP/Routines/PRCHRPT.m:11`, and the field it tests there is present as `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`). Three log entries record the consequences, and each affects this artifact differently. — VERIFIED

| What a second point would have supplied | Why it is absent | Where it is recorded | Tag |
|---|---|---|---|
| An effort observation for a second option, in the same units this section uses | the gate closed the increment before any code, test or capture existed | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137-158` | VERIFIED |
| The step from Tier 1 evidence to a Tier 2 or Tier 3 estimate | there is no second point to fit that step against | `DG-02` at `blueprint/plan/DEGRADATION-LOG.md:160-171`, the entry that annotates this artifact | VERIFIED |
| Any parity evidence for the increment, and with it a recorded cost of producing evidence for a new option | no recording of OPTION `10270` exists | `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173-184` | VERIFIED |

The calibration is therefore **one option deep, not two**, and the document says so rather than describing a two-point calibration the run did not achieve. The tier contingencies of section 3.3 are doing the work a second point would otherwise do, and the misestimate risk that follows — a Tier 2 or Tier 3 option sized on Tier 1 evidence alone — is named here so that `18-risk-register.md` (P2-10) can carry it: this artifact does not record that risk itself.

### 2.4 What one point cannot tell us

- **It cannot separate a first option from a marginal one.** The `321` completed hours of the calibration record paid for the shared stack as well as for the option: the ZWR store, the MUMPS session model, the fail-closed capture reader, the loopback bridge and the front end, all of which every later package reuses unchanged. The crate's own source shows the proportions of what was built — `4,238` lines in the option's module `rust/ifcap-po-inquiry/src/inquiry.rs` against `22,187` lines across the seven modules of `rust/ifcap-po-inquiry/src/`, derivation: the newline count of each of `lib.rs`, `mumps.rs`, `store.rs`, `inquiry.rs`, `golden.rs`, `corpus.rs` and `bridge.rs`. That proportion is the anchor for the low end of the rate ladder and nothing more; it measures code, not hours. — INFERRED
- **It is sensitive to which closure is the denominator.** Dividing `321` by the measured `572` lines gives `0.5612` hours per line; dividing by the published `455` gives `0.7055`, a quarter higher, and by the published five routines' lines rather than seven. The measured figure is used throughout because it is the walk the classifier itself made, but the sensitivity is real and is one reason the high end of every table is as high as it is. — INFERRED
- **It says nothing about Tier 2 or Tier 3.** The calibration point is one Tier 1 option. The higher contingencies for the other two tiers are assumptions, not findings, and no arithmetic in this document validates them. — VERIFIED
- **It cannot be confirmed from the repository, only audited.** No file states what an hour of this porting work contains, so the ladder's arithmetic and its provenance can be checked but its level cannot be confirmed against a second record. The crate's own test counts — `158`, `191` and `209` at three points in its history — measure the evidence base that grew, not the effort that produced it, and none of them is an effort unit. — VERIFIED

The plan's answer to those four limits is the two mitigations this artifact carries, and both are visible in its tables: every estimate is a low/base/high range rather than a number, so a reader sees the width of what is unknown; and every tier assignment is auditable from `tiers.csv` row by row, so a reader can move one option between tiers and watch the estimate move.


## 3 The effort unit, the rates and the contingencies

Everything the tables of sections 4 to 6 multiply is fixed here, once, so that the same three numbers do not reappear in three artifacts in three forms: the unit, the per-line rate and the tier contingency.

### 3.1 The unit

The unit is one hour of engineering effort. Every figure in sections 4, 5 and 6 is in hours; a contingency is a percentage applied to hours and produces hours; and hours are the effort unit `24-pricing.md` (P5-06) prices in, where its two formulas multiply an effort quantity in this unit by a commercial rate it names. Neither rate is supplied here: `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` and are named as such in that artifact. No currency amount, discount or term appears in this document, and effort is never money.

| Quantity | Unit | Where it is used | Tag |
|---|---|---|---|
| Effort | hours of engineering effort | sections 4, 5 and 6, and the effort formula of `24-pricing.md` (P5-06) | INFERRED |
| Per-line rate | hours per line of M | section 3.2, and every multiplication in sections 4 to 6 | INFERRED |
| Contingency | per cent of the base effort at a tier | section 3.3 | INFERRED |
| Usage | lines of M, and lines of Rust projected from them | section 3.4, and the usage formula of `24-pricing.md` (P5-06) | VERIFIED |

### 3.2 The rate ladder

One measured record and two anchors produce three rates, and each end of the ladder means something a reader can test.

| Rate | Hours per line of M | Derivation | Tag |
|---|---|---|---|
| Low | `0.1072` | `0.5612 × 0.1910 = 0.1072`, where `0.1910 = 4,238 ÷ 22,187` is the option-specific share of the crate's source: the option's own module against the seven modules of `rust/ifcap-po-inquiry/src/`. It is the strongest-reuse reading the record's own code supports — every package pays only for what is peculiar to its options | INFERRED |
| Base | `0.3342` | `(0.1072 + 0.5612) ÷ 2 = 0.3342`, the midpoint of the two ends by the stated rule that the record does not say where between them the option's own effort sits | INFERRED |
| High | `0.5612` | `321 ÷ 572 = 0.5612`, the whole calibration record charged to the measured lines of the option's exercised closure, so no reuse of the shared stack is assumed anywhere | INFERRED |

Three facts about the ladder, so that it cannot be read as more than it is.

- The numerator `321` is the completed hours of `blitzy/documentation/Project Guide - d3cd5e06-5ae1-42c7-8b11-7bb911fc681f.md:19`, and the denominator `572` is the measured exercised closure of option `1901` at `blueprint/tools/plan/tiers.csv:629`. Both are measurements; the choice to divide one by the other is the inference. — INFERRED
- The rates are printed to four decimal places and every effort cell in this document is computed from the printed figures, then rounded to the nearest hour. A reader who repeats a cell's multiplication with the factors shown gets that cell, to within rounding.
- No rate here is a rate of anything but lines of M. The line count is the plan's scope weight (`PI-1`), not a claim that a line of M is a fixed amount of work; that claim is exactly what the range spans.

### 3.3 The contingencies

| Tier | Contingency | Basis | Tag |
|---|---|---|---|
| `T1` | `15` per cent | `PI-6`: the plan's assumption for a read-only roll-and-scroll option, whose display primitives the crate already reproduces | INFERRED |
| `T2` | `30` per cent | `PI-6`, raised above Tier 1 because a FileMan facility the crate does not have — print and sort templates through `EN1^DIP`, date prompts, TaskMan queueing, List Manager, ScreenMan — is served in M during coexistence rather than ported (CC-3), so each such option carries a boundary the port cannot close on its own | INFERRED |
| `T3` | `50` per cent | `PI-6`: a write path, an RPC, an HL7 driver or a background job needs evidence the read-only capture harness does not produce, and no such option has been ported | INFERRED |
| Blended, over the three tiers weighted by their lines of M | `1.3926` | `(10,388 × 1.15 + 26,163 × 1.30 + 46,034 × 1.50) ÷ 82,585 = 1.3926`, the factor section 6 applies to the population union | INFERRED |

The contingencies are the plan's assumption and not a measurement. Nothing in the repository measures what a FileMan template or a write path costs in Rust, and no arithmetic here validates the percentages; their job is to widen the range where the evidence is thinnest. They are `PI-6`'s, stated once so that no artifact invents a second set.

### 3.4 The usage quantities that pricing needs

| Quantity | Value | Derivation | Tag |
|---|---|---|---|
| Lines of M to port once, the population union | `66,894` | the `TOTAL` row at `blueprint/tools/plan/tiers.csv:636`, over `787` distinct closure routines | VERIFIED |
| Lines of M, tier-local | `82,585` | derivation: the three tier rows summed, `10,388 + 26,163 + 46,034` | VERIFIED |
| Lines of M, package-local | `83,244` | derivation: the `18` `PACKAGE` rows of `blueprint/tools/plan/work.csv:621-638` summed, whose relationship to the population union `blueprint/plan/11-work-breakdown-structure.md:190` records | VERIFIED |
| Classified options, carrying a tier | `619` | `71 + 218 + 330`, the three tier rows of `blueprint/tools/plan/tiers.csv:621-623` | VERIFIED |
| Options that contribute no line of M | `4` | the four `WP-IFCAP-PRCM` options at `blueprint/tools/plan/tiers.csv:97-100`, each with `0` closure routines and `0` lines of M on the rule's Tier 1 fallback | VERIFIED |
| Lines of Rust projected | `495,624` | `66,894 × 7.4091`, where `7.4091 = 4,238 ÷ 572` is the ported option's Rust lines per line of M | INFERRED |

The last of the usage quantities is a projection, and it is labelled as one. `PI-9` charges platform usage on lines of M processed and lines of Rust generated; the lines of M are measured, and the lines of Rust cannot be measured before anything is ported. They are therefore projected from the one ported option — its module holds `7.4091` Rust lines for each line of its M closure, derivation `4,238 ÷ 572` — and the projection inherits the same one-point weakness as the rate ladder. It is the only figure in this document that describes work not yet done. — INFERRED

## 4 Effort per tier

Three rows, one per tier, each sized on that tier's distinct closure as `tiers.csv` states it. The figure artifact `24-pricing.md` (P5-06) needs per tier is the last numeric column; the column before it shows the same effort before a contingency is applied, so that the contingency's contribution is visible rather than folded in.

| Tier | Options | Lines of M | Base effort: low / base / high, hours | Contingency | Effort after contingency: low / base / high, hours | Derivation | Tag |
|---|---|---|---|---|---|---|---|
| `T1` | `71` | `10,388` | `1,113.6` / `3,471.7` / `5,829.7` | `15` per cent | `1,281` / `3,992` / `6,704` | `10,388 × 0.1072 × 1.15 = 1,281`; `10,388 × 0.3342 × 1.15 = 3,992`; `10,388 × 0.5612 × 1.15 = 6,704` | INFERRED |
| `T2` | `218` | `26,163` | `2,804.7` / `8,743.7` / `14,682.7` | `30` per cent | `3,646` / `11,367` / `19,087` | `26,163 × 0.1072 × 1.30 = 3,646`; `26,163 × 0.3342 × 1.30 = 11,367`; `26,163 × 0.5612 × 1.30 = 19,087` | INFERRED |
| `T3` | `330` | `46,034` | `4,934.8` / `15,384.6` / `25,834.3` | `50` per cent | `7,402` / `23,077` / `38,751` | `46,034 × 0.1072 × 1.50 = 7,402`; `46,034 × 0.3342 × 1.50 = 23,077`; `46,034 × 0.5612 × 1.50 = 38,751` | INFERRED |
| Tier-local sum | `619` | `82,585` | `8,853.1` / `27,599.9` / `46,346.7` | `1.3926` blended | `12,329` / `38,436` / `64,542` | the three rows above summed cell by cell: `1,113.6 + 2,804.7 + 4,934.8 = 8,853.1`, `3,471.7 + 8,743.7 + 15,384.6 = 27,600.0` carried at `27,599.9` from the unrounded products, `5,829.7 + 14,682.7 + 25,834.3 = 46,346.7`, `1,281 + 3,646 + 7,402 = 12,329`, `3,992 + 11,367 + 23,077 = 38,436` and `6,704 + 19,087 + 38,751 = 64,542`; not the programme figure (section 6) | INFERRED |

The four options that leave the table no line to weight are named rather than priced at a confident zero: `3094`, `3095`, `3096` and `3098` of `WP-IFCAP-PRCM` enter through routines that are files in no package directory, so `tiers.csv` publishes `0` closure routines and `0` lines of M for them and the rule's Tier 1 fallback decides their class. Their `4` options sit inside the `71` Tier 1 count and outside the `10,388` lines that tier carries, which is why the tier's option count and its line weight differ in kind; their missing basis is named under Missing instead. — VERIFIED

The sum row is a sum and not a total, for the reason section 1.1 gives: the three tier rows count a utility once per tier, so `82,585` lines is larger than the `66,894` lines that must actually be ported once. Adding the tier rows therefore overstates the population by the `15,691` lines two tiers share, and the tiers' blended contingency is printed so that section 6 can apply the same policy to the smaller, correct denominator. Derivation: the three tier rows summed, and `82,585 − 66,894 = 15,691`. — INFERRED

## 5 Effort per work package

One row per `PACKAGE` row of `blueprint/tools/plan/work.csv:621-638`, in the CSV's own order, and no other: `18` packages, no package added, split, merged or renamed, and none omitted. The package boundaries are `blueprint/plan/11-work-breakdown-structure.md`'s and the composition column is that file's tier columns; this table adds only the effort. — VERIFIED

The contingency factor in each row is `1 + (T1 × 0.15 + T2 × 0.30 + T3 × 0.50) ÷ options`, so a reader can recompute it from the composition column alone, and each effort cell is the package's lines of M multiplied by the rate and by that factor. — INFERRED

| Work package | Options | Tier composition, `T1` / `T2` / `T3` | Lines of M | Contingency factor | Low, hours | Base, hours | High, hours | Derivation | Tag |
|---|---|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRC1` | `2` | `0` / `2` / `0` | `26` | `1.3000` | `4` | `11` | `19` | `26 × 0.1072 / 0.3342 / 0.5612 × 1.3000` | INFERRED |
| `WP-IFCAP-PRC2` | `1` | `0` / `0` / `1` | `118` | `1.5000` | `19` | `59` | `99` | `118 × 0.1072 / 0.3342 / 0.5612 × 1.5000` | INFERRED |
| `WP-IFCAP-PRC5` | `1` | `1` / `0` / `0` | `211` | `1.1500` | `26` | `81` | `136` | `211 × 0.1072 / 0.3342 / 0.5612 × 1.1500` | INFERRED |
| `WP-IFCAP-PRCA` | `50` | `11` / `22` / `17` | `12,578` | `1.3350` | `1,800` | `5,612` | `9,423` | `12,578 × 0.1072 / 0.3342 / 0.5612 × 1.3350` | INFERRED |
| `WP-IFCAP-PRCB` | `52` | `5` / `28` / `19` | `3,985` | `1.3587` | `580` | `1,809` | `3,039` | `3,985 × 0.1072 / 0.3342 / 0.5612 × 1.3587` | INFERRED |
| `WP-IFCAP-PRCD` | `12` | `1` / `5` / `6` | `895` | `1.3875` | `133` | `415` | `697` | `895 × 0.1072 / 0.3342 / 0.5612 × 1.3875` | INFERRED |
| `WP-IFCAP-PRCE` | `14` | `1` / `2` / `11` | `5,109` | `1.4464` | `792` | `2,470` | `4,147` | `5,109 × 0.1072 / 0.3342 / 0.5612 × 1.4464` | INFERRED |
| `WP-IFCAP-PRCF` | `71` | `18` / `14` / `39` | `9,882` | `1.3718` | `1,453` | `4,530` | `7,608` | `9,882 × 0.1072 / 0.3342 / 0.5612 × 1.3718` | INFERRED |
| `WP-IFCAP-PRCG` | `8` | `1` / `1` / `6` | `1,042` | `1.4312` | `160` | `498` | `837` | `1,042 × 0.1072 / 0.3342 / 0.5612 × 1.4312` | INFERRED |
| `WP-IFCAP-PRCH` | `193` | `14` / `58` / `121` | `22,944` | `1.4145` | `3,479` | `10,846` | `18,213` | `22,944 × 0.1072 / 0.3342 / 0.5612 × 1.4145` | INFERRED |
| `WP-IFCAP-PRCM` | `4` | `4` / `0` / `0` | `0` | `1.1500` | `0` | `0` | `0` | no closure to weight: the four options enter through routines that are files in no package directory, so `0` lines of M leave the printed factor inert | NOT VERIFIED |
| `WP-IFCAP-PRCN` | `35` | `1` / `11` / `23` | `1,722` | `1.4271` | `263` | `821` | `1,379` | `1,722 × 0.1072 / 0.3342 / 0.5612 × 1.4271` | INFERRED |
| `WP-IFCAP-PRCO` | `5` | `0` / `4` / `1` | `1,654` | `1.3400` | `238` | `741` | `1,244` | `1,654 × 0.1072 / 0.3342 / 0.5612 × 1.3400` | INFERRED |
| `WP-IFCAP-PRCP` | `100` | `5` / `46` / `49` | `14,792` | `1.3905` | `2,205` | `6,874` | `11,543` | `14,792 × 0.1072 / 0.3342 / 0.5612 × 1.3905` | INFERRED |
| `WP-IFCAP-PRCR` | `1` | `0` / `1` / `0` | `193` | `1.3000` | `27` | `84` | `141` | `193 × 0.1072 / 0.3342 / 0.5612 × 1.3000` | INFERRED |
| `WP-IFCAP-PRCS` | `58` | `7` / `23` / `28` | `6,916` | `1.3784` | `1,022` | `3,186` | `5,350` | `6,916 × 0.1072 / 0.3342 / 0.5612 × 1.3784` | INFERRED |
| `WP-IFCAP-PRCT` | `10` | `2` / `1` / `7` | `340` | `1.4100` | `51` | `160` | `269` | `340 × 0.1072 / 0.3342 / 0.5612 × 1.4100` | INFERRED |
| `WP-IFCAP-PRCV` | `2` | `0` / `0` / `2` | `837` | `1.5000` | `135` | `420` | `705` | `837 × 0.1072 / 0.3342 / 0.5612 × 1.5000` | INFERRED |
| Package-local sum, `18` rows | `619` | `71` / `218` / `330` | `83,244` | — | `12,387` | `38,617` | `64,849` | the sum of the `18` rows above, column by column; not the programme figure (section 6) | INFERRED |

What the table says, in five statements a reader can check against the CSV.

- `WP-IFCAP-PRCH` dominates every column: `193` of the `619` options, `22,944` package-local lines of M and `3,479` / `10,846` / `18,213` hours. It holds both options the plan's evidence rests on — option `1901` at `blueprint/tools/plan/work.csv:69` and option `10270` at `:489`, each classified `T1` over the same `7` closure routines and `572` lines — so the ported option, the closed increment and the largest share of the remaining work are one package. Derivation: the `WP-IFCAP-PRCH` row of the package table above, and that row's `lines_of_m` cell at `blueprint/tools/plan/work.csv:630`. — INFERRED
- One package carries no estimate, and the table says so in its derivation cell rather than printing a confident zero as though the work were free: `WP-IFCAP-PRCM` holds `4` options, all four on the rule's Tier 1 fallback, and `0` lines of M, because their entry routines are files in no package directory. Every other package carries a measured closure, `WP-IFCAP-PRCA` and `WP-IFCAP-PRCN` among them: those two are ordinary sized packages, `50` and `35` options whose entry routines are files in `Accounts Receivable` and `Equipment Turn-In Request`, over `74` and `35` distinct closure routines, estimated at `1,800` / `5,612` / `9,423` hours and `263` / `821` / `1,379` hours. — VERIFIED
- Twelve of the `18` packages hold options of more than one tier, which is the measured reason a tier cannot be a package: `WP-IFCAP-PRCH` alone spans `14` Tier 1, `58` Tier 2 and `121` Tier 3 options, and its single contingency factor is a weighted average rather than a tier's rate. — VERIFIED
- The contingency factor ranges from `1.1500` for a package of Tier 1 options only (`WP-IFCAP-PRC5` and `WP-IFCAP-PRCM`) to `1.5000` for a package of Tier 3 options only (`WP-IFCAP-PRC2` and `WP-IFCAP-PRCV`), so a reader can see the contingency policy's effect inside a single family rather than only in totals. — VERIFIED
- The package figures are package-local: they count a utility such as the site-context wrapper in each family that calls it, which is why `83,244` lines is larger than the `66,894` the population must port once, and why the row's sum is not the figure to price. Derivation: the `18` `PACKAGE` rows summed, against the `66,894` of the `TOTAL` row. — INFERRED

## 6 The programme figure, and what the numbers say

The figure to price is one row, sized on the population-wide union of closure routines, because a routine shared by two packages is ported once and not twice. It is the `TOTAL` row of `tiers.csv` multiplied by the rate ladder and by the blended contingency of section 3.3.

| Quantity | Value | Derivation | Tag |
|---|---|---|---|
| Lines of M, the population union | `66,894` | the `TOTAL` row at `blueprint/tools/plan/tiers.csv:636`, over `787` closure routines | VERIFIED |
| Blended contingency over the three tiers | `1.3926` | section 3.3: `(10,388 × 1.15 + 26,163 × 1.30 + 46,034 × 1.50) ÷ 82,585` | INFERRED |
| Effort, low | `9,986` hours | `66,894 × 0.1072 × 1.3926` | INFERRED |
| Effort, base | `31,133` hours | `66,894 × 0.3342 × 1.3926` | INFERRED |
| Effort, high | `52,279` hours | `66,894 × 0.5612 × 1.3926` | INFERRED |

Five consequences follow, and each is stated so that a later artifact does not have to derive it again.

- **This row is the programme figure, and the two sums above it are not.** The tier-local sum is `38,436` hours at base and the package-local sum `38,617`, both higher than `31,133` because they count a shared routine once per tier or per package. The differences are measurable: `15,691` lines between the tier rows and the union, derivation `82,585 − 66,894`, and `16,350` lines between the package rows and the union, derivation `83,244 − 66,894`. Pricing the population union charges each routine once, which is what porting it costs. — INFERRED
- **In the estimate's own units it is `0.149` / `0.465` / `0.782` hours per line of M**, derivation `9,986 ÷ 66,894`, `31,133 ÷ 66,894` and `52,279 ÷ 66,894`. The band is wide because one measured point spans a first option's cost and a marginal one's, and nothing in the repository narrows it. — INFERRED
- **Per classified option it is `16.1` / `50.3` / `84.5` hours**, derivation `9,986 ÷ 619`, `31,133 ÷ 619` and `52,279 ÷ 619` over all `619` options, every one of which now carries a tier. The `4` fallback options are inside that divisor and add no hours to it, because their closure and line cells are `0`; they are named under Missing rather than deducted here. — INFERRED
- **The range is deliberately wide, by a factor of about `5.2`**, derivation `52,279 ÷ 9,986 = 5.24`. A narrow range from one Tier 1 data point would be a guess dressed as precision; the width is the honest statement of what one point supports, and `DG-02` records why there is only one. — INFERRED
- **It covers porting and proving all `619` options, and nothing else.** It is not a deduction for what is already delivered — option `1901`'s own delivery is the calibration input of section 2, and the subtraction `PI-3` describes is made by `24-pricing.md` (P5-06) against these figures. It excludes the customer's recording, review and sign-off effort, which `PI-7` states in hours and `22-customer-responsibilities.md` (P5-04) owns. And it excludes the rest of the export: the `4,192,997` lines of M measured at `blueprint/tools/plan/scope.csv:3` are the wider scope that `17-transformation-feasibility-assessment.md` (P2-08) assesses and `19-defined-scope-of-delivery.md` (P5-01) bounds, not a quantity this artifact sizes. — INFERRED

## 7 What this artifact does not do

| Not done here | The artifact that owns it | Tag |
|---|---|---|
| Pricing: no rate, no amount, no discount, no term; `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` and named there | `24-pricing.md` (P5-06) | VERIFIED |
| Sequencing: the order of work, the parallel streams and the critical path | `13-implementation-sequencing.md` (P4-05) | VERIFIED |
| The remaining-scope arithmetic over the export's `4,192,997` lines of M, measured once in `blueprint/tools/plan/scope.csv` | `17-transformation-feasibility-assessment.md` (P2-08) and `19-defined-scope-of-delivery.md` (P5-01) | VERIFIED |
| Backlog items, epics and stories, including Increment 1 as the first story | `09-engineering-backlog.md` (P4-02) | VERIFIED |
| A runnable acceptance criterion per work package, keyed by the work-package ID | `08-acceptance-criteria.md` (P4-09) | VERIFIED |
| Durations, phases and milestones, all stated from start and never as dates | `14-transformation-roadmap.md` (P4-06) and `21-delivery-timeline.md` (P5-03) | VERIFIED |
| The misestimate risk of a one-point calibration, named in section 2.3 for its owner to record | `18-risk-register.md` (P2-10) | VERIFIED |
| The tier classification and the work-package partition, both of which this artifact reads and never repeats | `blueprint/tools/plan/tiers.csv` and `blueprint/tools/plan/work.csv`, written by `measure_tiers.py` and `measure_work.py` (CC-4) | VERIFIED |

## Missing

- **The AAP's published marker census.** Its four classes — `175` with a Tier 3 marker, `103` with a Tier 2 marker, `50` with no marker but an IFCAP routine named and `291` with no IFCAP routine named — cannot be reproduced from this tree, and the reconciliation row at `blueprint/tools/plan/tiers.csv:633` records `DIFFERS` with the two definitional reasons section 1.2 states. The measured classes `273` / `183` / `74` / `89` are quoted as the measurement, the AAP's figures are tagged `NOT VERIFIED`, and no estimate depends on either set, because the tiers are settled by the exercised closure. — INFERRED
- **The published `455`-line, five-routine closure of option `1901`.** The measured exercised walk of the same option reaches seven routines and `572` lines, and the `CLOSURE_1901` row at `blueprint/tools/plan/tiers.csv:635` records `DIFFERS` and reconciles the extra `82` and `35` lines. The rate ladder divides by the measured `572`, so a reader who prefers the published figure should read section 2.4's sensitivity note: the high end would rise from `0.5612` to `0.7055` hours per line, and every figure in sections 4 to 6 with it. — NOT VERIFIED
- **A second calibration point.** Increment 1 produced no code, so the calibration is one option deep rather than two, `DG-02` at `blueprint/plan/DEGRADATION-LOG.md:160-171` holds the change, and its restore step is the only route to a second point. Until it lands, the step from Tier 1 evidence to a Tier 2 or Tier 3 estimate rests on the contingencies of section 3.3 alone.
- **An effort basis for the four options that enter through routines in no package directory.** `3094`, `3095`, `3096` and `3098` of `WP-IFCAP-PRCM` are inside the estimate's population and inside a work package, and the rule's Tier 1 fallback assigns them a class, but they carry `0` closure routines and `0` lines of M, so their cells are `0` by construction rather than by measurement and no line of M exists to weight. A later run that decides to build one of them needs the routine its entry point names to be present under `Packages/`. — NOT VERIFIED
- Nothing else. `blueprint/tools/plan/tiers.csv`, `blueprint/tools/plan/work.csv`, `blueprint/understand/data/options.csv` and the four Project Guides are all present and readable, so every figure in this document derives from a measurement that exists in the tree, and no `DG-NN` entry beyond `DG-01`, `DG-02` and `DG-03` attaches to it.

