# 17 Transformation feasibility assessment (P2-08)

This document answers one question — can IFCAP's M code be ported to the Rust crate at the standard this case sets, and where can it not — and it answers it per port tier, because the tier is the case's own classification of how much machinery a ported option needs. Its evidence is the only working evidence in the repository: the port of OPTION `1901` and the facilities that option happened to need. It measures nothing itself. The eligibility figure is quoted from `blueprint/tools/plan/scope.csv` and the tier counts from `blueprint/tools/plan/tiers.csv` (CC-4), so a single re-run of those two scripts corrects every number here.

## Purpose and scope

Six questions, one per section. Which technical constraints bound every port, and where each constraint is written: section 1. Which unknowns remain, how each would be settled, and whether it blocks an artifact: section 2. Whether each tier is feasible, and on what evidence: section 3. What the Tier 2 facilities actually are in the M source: section 4. Whether the export is eligible at all under the Blueprint's size band: section 5. Whether the next increment is feasible, and what its closed gate does and does not prove: section 6.

The standard everything here is measured against is the case's own: the transcript bytes and the return value of a ported option must equal the original's for the same input and the same store, with the M source and its data dictionary as the source of truth and a recording as evidence about the original only (`blueprint/plan/CASE.md:191`).

Out of scope, and stated so that no reader takes this file for something larger. It estimates no effort (`10-effort-estimation.md`, P4-04), sequences nothing (`13-implementation-sequencing.md`, P4-05), prices nothing — `24-pricing.md` (P5-06) owns both commercial inputs, `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE`, and both are `UNSET` — and bounds no delivery (`19-defined-scope-of-delivery.md`, P5-01). It builds nothing: no Rust file, no fixture and no capture comes out of this assessment.

The answer in brief, with the tag each part carries. A Tier 1 option is feasible and one has been ported: OPTION `1901` passes five golden captures and matches `213` of `213` in-scope corpus cases (`rust/ifcap-po-inquiry/REPORT.md:2146`), so the Tier 1 answer is `VERIFIED` for that member and `INFERRED` for the class of `71`. Neither Tier 2 nor Tier 3 is demonstrated on this tree's evidence, each for a different reason that section 3 states; both class answers are `NOT VERIFIED`, because no option of either class has been ported. Eligibility is a separate question and answers yes: the export is `4,192,997` lines of M (`blueprint/tools/plan/scope.csv:3`), inside the `500,000`–`50,000,000` band `E-01` records. And the next increment, OPTION `10270`, is `NOT VERIFIED` for a reason that is not code difficulty but one dictionary definition absent from the export — the file-442 `APCD` cross-reference — the field it would screen on being present (section 6).

## Sources read

Every source below was read in this checkout while this document was written, at the line or row named. The two plan CSVs were parsed with the Python `csv` module, because several of their cells carry commas inside a quoted field.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The eligibility measurement | `blueprint/tools/plan/scope.csv` | the header, its twelve `S-` rows, the `E-01` verdict at `blueprint/tools/plan/scope.csv:14` and the `REC-01` reconciliation at `:15` | VERIFIED |
| The tier classification | `blueprint/tools/plan/tiers.csv` | the three `TIER` rows at `blueprint/tools/plan/tiers.csv:621-623`, the four `CALIBRATION` rows at `:629-632`, the three `RECONCILIATION` rows at `:633-635`, the `TOTAL` row at `:636`, and the option rows for `1901` at `:69` and `10270` at `:489` | VERIFIED |
| The registry totals | `blueprint/understand/data/packages.csv` | `lines_of_m` `4192997` at `blueprint/understand/data/packages.csv:242` and `routine_files` `39621` at `:246` | VERIFIED |
| The inventory of record | `blueprint/understand/01-application-inventory.md` | the repository totals at `blueprint/understand/01-application-inventory.md:72-75`, the IFCAP share at `:81-82`, and the YottaDB release recorded `NOT VERIFIED` at `:399` with its reason at `:402` | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171`, the two invariants at `:191`, the method's transferability at `:209`, and the restore-the-standard part at `:243` | VERIFIED |
| The implementation order | `blueprint/plan/13-implementation-sequencing.md` | Increment 1 as the sequence's first step at `blueprint/plan/13-implementation-sequencing.md:102` and its `NOT STARTED` outcome at `:141` | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137`, `DG-02` at `:160`, `DG-03` at `:173`, `DG-04` at `:186` | VERIFIED |
| The Due-In report | `Packages/IFCAP/Routines/PRCPRDIN.m` | the sort template at `Packages/IFCAP/Routines/PRCPRDIN.m:6` and the print through `EN1^DIP` at `:8` | VERIFIED |
| The Emergency Stock report | `Packages/IFCAP/Routines/PRCPREME.m` | the print through `EN1^DIP` at `Packages/IFCAP/Routines/PRCPREME.m:7`, including the write its `DIOEND` hook performs | VERIFIED |
| The Stock Status report | `Packages/IFCAP/Routines/PRCPRSSR.m` | the `^%DT` month-and-year prompt at `Packages/IFCAP/Routines/PRCPRSSR.m:17`, and the TaskMan queue block opening at `:30` and queueing at `:31` | VERIFIED |
| The ported display | `Packages/IFCAP/Routines/PRCHRPT.m` | the `PRCHDELV` screen at `Packages/IFCAP/Routines/PRCHRPT.m:11` and the `EN3^PRCHPAT` entry at `:13` | VERIFIED |
| The option records | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `1901` at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` and OPTION `10270` at `:81148-81153` | VERIFIED |
| The crate's constraints | `rust/ifcap-po-inquiry/src/store.rs`, `src/inquiry.rs`, `src/mumps.rs` | `Store::from_zwr` at `rust/ifcap-po-inquiry/src/store.rs:198` and `load_fixtures` at `:345`; `InquiryOutput` at `src/inquiry.rs:46`, `STUB_CONTEXT` at `:117`, `inquire` at `:156`; `SESSION_OUTPUT_LIMIT` at `src/mumps.rs:544` | VERIFIED |
| The crate's scope statement | `rust/ifcap-po-inquiry/SPEC.md` | the read-only statement at `rust/ifcap-po-inquiry/SPEC.md:1266` and world A's node count at `:1303` | VERIFIED |
| The ported evidence | `rust/ifcap-po-inquiry/REPORT.md` | the corpus verdict at `rust/ifcap-po-inquiry/REPORT.md:2146` | VERIFIED |

## How produced

The document was written once, in this run, from the sources above. No figure was measured here: each is quoted from a committed CSV row, read at a cited line, or derived from quoted quantities with the derivation printed beside it.

| Step | Method | Result | Tag |
|---|---|---|---|
| Tier counts taken, not computed | the three `TIER` rows and the `TOTAL` row of `tiers.csv` read and copied cell for cell | the table in section 3.2, with the row number of every cell | VERIFIED |
| Tier facilities counted | the `OPTION` rows of `tiers.csv` grouped by the facility their own `basis` cell names, with the count printed in section 3.3 | `67` template calls, `140` queue blocks, `8` List Manager screens and `3` template references make up the `218` Tier 2 rows, the `31` rows citing both `^DIP` and `FLDS=` sitting inside the `67`; `330` of `330` Tier 3 rows name a write or an HL7 driver | INFERRED |
| Tier 2 evidence opened at the line | the four routines read at the lines section 4 quotes | the four rows of section 4, each quoting only what that line holds | VERIFIED |
| Eligibility quoted | the `S-`, `E-01` and `REC-01` rows of `scope.csv` read and copied | the table in section 5, and the band statement below it | VERIFIED |
| Registry cross-check | the `TOTAL` rows of `packages.csv` read and compared with `scope.csv`'s own `REC-01` row | the two agree, which is why section 5 carries no `NOT VERIFIED` comparison | VERIFIED |
| Increment gate re-read | the five checks `DG-01` records, re-run against this tree while writing | the table in section 6.1 | VERIFIED |
| Calibration weakness stated | `DG-02` read, and the one point it names checked against the ported evidence | section 3.4, with every class claim resting on it tagged `NOT VERIFIED` | VERIFIED |

## Assumptions

- The tier counts are quoted and never recomputed, and the row that holds a count is named beside it; a reader who wants a different cut re-runs `blueprint/tools/plan/measure_tiers.py` rather than re-deriving a figure here (CC-4). — VERIFIED
- A feasibility answer about a class of options is a claim about that class, not about a member: one ported Tier 1 option proves that class feasible as a worked example and does not prove the other `70`. — INFERRED
- This artifact is annotated by `DG-02` (`blueprint/plan/DEGRADATION-LOG.md:160`): the effort calibration rests on one data point, and every claim that would need a second — the step from Tier 1 evidence to a Tier 2 or Tier 3 estimate — is tagged `NOT VERIFIED` here. — VERIFIED
- It is annotated by `DG-01` for the increment it assesses: OPTION `10270` produced no code, and section 6 carries that entry's cause rather than a projected outcome. — VERIFIED
- The tier rule itself is stated once in the set, in `blueprint/plan/10-effort-estimation.md` section 1, and is not restated here; this document takes the three class names from `tiers.csv:621-623` and assesses each. — VERIFIED
- There is no per-option feasibility judgement here. The unit of the answer is the tier, because the tier is the finest classification the committed measurement supports. — VERIFIED
- A price, a rate and a schedule are outside this document: the two commercial inputs are `UNSET` and `24-pricing.md` (P5-06) owns them, and no duration appears here. — VERIFIED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `PRCHPAT.m:80` were written for. The field the screen reads is present in this export — field `442,48` `TYPE OF ORDER`, stored at `^23;11` (`Packages/VA FileMan/Globals/DD.zwr:514968`) — so the missing definition is the index alone; until it is supplied under `Packages/`, the increment's feasibility stays `NOT VERIFIED`, and `DG-01`'s restore step is the only route that changes it. — NOT VERIFIED
- How much of FileMan a Tier 2 port must reimplement rather than serve from M (CC-3). One Tier 2 option ported end to end would settle it; none has been, so every Tier 2 feasibility claim here is `NOT VERIFIED`. — NOT VERIFIED
- Whether the customer's recording host can produce a recording of a Tier 2 or Tier 3 option at all, which decides whether those classes are infeasible or merely unmeasured. `DG-03` and `18-risk-register.md` (P2-10) carry it. — NOT VERIFIED
- Whether the `11` options whose exercised closure is a bound rather than a measurement can be ported at all: the four `WP-IFCAP-PRCM` options that take the rule's Tier 1 fallback because their entry routine is a file in no package directory, and the seven whose walk stops at a dynamic reference it cannot resolve. Each is named by IEN in `blueprint/tools/plan/tiers.csv`, where its `verdict` cell reads `NOT VERIFIED`. — NOT VERIFIED
- Which YottaDB release the recordings were made on, which a release upgrade would have to keep. No release string exists in the checkout (`blueprint/understand/01-application-inventory.md:399`), and `DG-04` records the gap. — NOT VERIFIED

## 1 Technical constraints, each with its source

Nine constraints bound any answer this document can give. Each is stated with the file and line that carries it, and with what it rules out, because most of them rule out a way of reaching an answer that would otherwise look cheaper: inventing a definition, deriving a port from a transcript, or porting a facility the crate does not have.

| ID | Constraint | Its source, read at the line | What it rules out | Tag |
|---|---|---|---|---|
| C-1 | The M source and its data dictionary are the source of truth for what a ported option must do | `rust/ifcap-po-inquiry/SPEC.md:9` opens source verification from the routine's lines and the dictionary, and every contract in that document is cited to M | deriving a port from a recording, or from any source other than M and its dictionary | VERIFIED |
| C-2 | A recording of the original is evidence about the original, and never a specification for Rust | `blueprint/plan/CASE.md:191` states both invariants of the evidence chain | reading a transcript as the rule a port implements | VERIFIED |
| C-3 | No Rust output may become an expected value | `blueprint/plan/CASE.md:191`, whose second invariant is that a transcript the port produces is evidence about the port | committing a port's own transcript as a golden case or as a fixture's expected output | VERIFIED |
| C-4 | The port reads an immutable ZWR store and writes no global | `rust/ifcap-po-inquiry/src/inquiry.rs:156` (`inquire` takes `&Store`), `src/store.rs:198` (`Store::from_zwr`) and the scope statement at `rust/ifcap-po-inquiry/SPEC.md:1266` | any ported write path, and any parity method that would need a mutable store | VERIFIED |
| C-5 | One session's output is bounded by `SESSION_OUTPUT_LIMIT` of `1,048,576` bytes, derivation: the constant's value at the path cited | `rust/ifcap-po-inquiry/src/mumps.rs:544` | porting a path that can emit more than the limit without deciding what the cut means for parity | VERIFIED |
| C-6 | The session context is fixed and recorded rather than chosen at runtime | `rust/ifcap-po-inquiry/src/inquiry.rs:117`, whose `STUB_CONTEXT` fixes `DUZ` `.5`, `IOF` `#`, `IOSL` `60` and `STATION` `500` | a port that takes a caller-supplied identity, or a capture made under another context | VERIFIED |
| C-7 | The FileMan facilities the crate does not implement — print and sort templates through `EN1^DIP`, `^%DT` date prompts, TaskMan queueing, List Manager, ScreenMan — cannot be ported without inventing them | the facilities sit at `Packages/IFCAP/Routines/PRCPRDIN.m:8`, `PRCPREME.m:7`, `PRCPRSSR.m:17` and `PRCPRSSR.m:30`; no implementation of any of them exists in `rust/ifcap-po-inquiry/src/`, whose only mentions of one are four comment lines describing the stubbed `^%DT`, at `src/inquiry.rs:558`, `:573`, `:611` and `:612` | inventing a template engine, a date reader or a queue inside a port | VERIFIED |
| C-8 | A requirement that needs such a facility is served in M during coexistence | CC-3 places a facility the crate lacks on the M side of coexistence; `blueprint/plan/CASE.md:209` carries the method that makes each later option's port a new recording | claiming a requirement ported when only the part that renders to the terminal was ported | INFERRED |
| C-9 | No global is written by any script, document or test in this plan | CC-3, and the request's own boundary; the two plan measurement scripts read `Packages/` and write only under `blueprint/` | a fixture built by writing a global, or a measurement that mutates the tree it reads | VERIFIED |

Two of the nine carry most of the weight, and it is worth saying which. C-1 and C-3 together are why a missing dictionary definition is a hard stop rather than a detail to fill in: a port that screens on a node the dictionary does not define would have to guess what the node means, and a guess about the original's data is exactly the kind of Rust-side assumption that C-2 forbids. C-4 is why the third tier cannot be reached from here at all: a write path needs a store that changes, and the evidence method compares a store that does not.

## 2 Unknowns, ranked

The ranking is by what an unknown blocks, not by how large it is: an unknown that holds a named deliverable closed ranks above one that only widens an estimate. Every row is unresolved on this tree, so every row is `NOT VERIFIED`; what differs is the artifact each one would change when it resolved.

| Rank | Unknown | What would settle it | Blocks an artifact | Tag |
|---|---|---|---|---|
| U-1 | Whether the file-442 `APCD` cross-reference exists at the patch level the routine expects; the field the screen reads is present in this export, stored at `^23;11` (`Packages/VA FileMan/Globals/DD.zwr:514968`) | the customer supplying it under `Packages/`, then the five gate checks of section 6.1 | yes: it holds `INC-1` at `NOT STARTED` (`blueprint/plan/STATUS.md`), and it is the second calibration point the effort basis lacks (`DG-02`) | NOT VERIFIED |
| U-2 | How much FileMan a Tier 2 port must reimplement rather than serve from M | one Tier 2 option ported end to end against a recording — the smallest print, `Packages/IFCAP/Routines/PRCPRDIN.m:8` | no artifact, but every Tier 2 claim in section 3.3 | NOT VERIFIED |
| U-3 | Whether the customer's recording host can produce a recording of a Tier 2 or Tier 3 option | the customer's answer, recorded in `22-customer-responsibilities.md` (P5-04) | no; it decides whether those classes are infeasible or merely unmeasured, and `18-risk-register.md` (P2-10) carries it | NOT VERIFIED |
| U-4 | Whether the `11` options whose exercised closure is a bound rather than a measurement can be ported at all — the four `WP-IFCAP-PRCM` options on the rule's Tier 1 fallback and the seven that stop at an unresolvable dynamic reference, each named by IEN in `blueprint/tools/plan/tiers.csv` with a `NOT VERIFIED` verdict | porting one of them against a recording, which would measure the closure the walk could not | no; each of the `11` is counted in its own class and named by IEN in the CSV, so the tier counts hold whether or not its closure can be measured — what it does not support is the CSV's closure and line cells being read as a measurement | NOT VERIFIED |
| U-5 | Which YottaDB release the recordings were made on | reading it on the recording host, as `DG-04`'s restore step sets out | no; `DG-04` records it and `22-customer-responsibilities.md` (P5-04) carries the upgrade | NOT VERIFIED |
| U-6 | Why the pre-closure census recorded at `blueprint/tools/plan/tiers.csv:633` differs from the census the plan publishes | re-running the published rule over the same population and diffing the two class counts | no; the tier rows are settled by the exercised closure and do not read the census | NOT VERIFIED |
| U-7 | Whether a tier assignment can be trusted from the exercised closure alone, without a reader checking a sample of rows against their routines | an audit of a sample of `T2` and `T3` rows against the routines each names | no; the classification is calibrated at four points (`blueprint/tools/plan/tiers.csv:629-632`), and the calibration is what section 3.4 reports | NOT VERIFIED |

U-1 ranks first because it is the only unknown here that closes a deliverable the request names. U-2 ranks second because it decides the largest part of the population that has not been attempted — `218` Tier 2 options against the `71` of the proven class — and because it is the unknown a reader would most reasonably expect this document to have answered. U-3 ranks third because it gates the evidence rather than the code: no recording means no verdict, and a case with no recording is `NOT COMPARED` (`DG-03`), never `PASS`.

## 3 Feasibility per tier

### 3.1 The rule, and where it is stated once

The tier rule is stated once in the set, in `blueprint/plan/10-effort-estimation.md` section 1, and applied by `blueprint/tools/plan/measure_tiers.py` at `blueprint/tools/plan/measure_tiers.py:1218` against its marker sets; this document neither restates it nor re-applies it. Two properties of that rule matter to a feasibility answer and both are load-bearing: the class is decided on the **exercised** closure — the tags the option's entry point actually reaches — so a facility in a routine the option never reaches cannot decide its tier; and the **highest** tier on that path wins, so one queue call anywhere makes the whole option Tier 2 however many plain reads surround it.

The three class names below are the CSV's own, at `blueprint/tools/plan/tiers.csv:621-623`, one per row and no fourth: every one of the `619` type R options takes a Tier 1, a Tier 2 or a Tier 3 class, and the qualifications section 3.3 states are inside those classes rather than beside them.

### 3.2 The counts, quoted from `tiers.csv`

| Tier | The class as `tiers.csv` names it | Options | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|
| `T1` | `Tier 1 read-only roll-and-scroll` at `blueprint/tools/plan/tiers.csv:621` | `71` | `104` | `10,388` | VERIFIED |
| `T2` | `Tier 2 FileMan template date prompt queue or screen control` at `:622` | `218` | `297` | `26,163` | VERIFIED |
| `T3` | `Tier 3 write RPC HL7 or background job` at `:623` | `330` | `551` | `46,034` | VERIFIED |
| Total | the `TOTAL` row at `:636` | `619` | `787` | `66,894` | VERIFIED |

Every cell above is copied from the row it names and nothing is re-measured. The three tier rows are distinct **over the tier**, so a utility shared by two options of the same tier is counted once: that is why the routine and line columns of the tier rows do not add up to the `TOTAL` row, and why no feasibility conclusion here is drawn from their sum.

### 3.3 The answer, tier by tier

| Tier | Feasible on this tree's evidence | The evidence | What a port would still take | Tag |
|---|---|---|---|---|
| `T1` | yes, and demonstrated on one member | OPTION `1901` is `T1` with `7` closure routines and `572` lines of M measured (`blueprint/tools/plan/tiers.csv:69` and `:629`), its published closure is `5` routines and `455` lines (`:629`), and its port passes five captures and matches `213` of `213` in-scope corpus cases (`rust/ifcap-po-inquiry/REPORT.md:2146`) | nothing the crate does not already have: the store reader at `rust/ifcap-po-inquiry/src/store.rs:345`, the session at `src/mumps.rs:544` and the capture reader at `src/golden.rs` | VERIFIED |
| `T2` | not demonstrated | all `218` `T2` options' own deciding evidence names one of four facilities: `67` a template call through `^DIP`, `140` a TaskMan queue block, `8` a List Manager screen, `3` a template reference `FLDS=`; derivation: the `OPTION` rows of `blueprint/tools/plan/tiers.csv` whose tier cell reads `T2` — the `218` the `TIER` row at `:622` counts — were each read for the facility its `basis` cell names, and those four counts sum to that population; the `34` rows that cite `FLDS=` are not a fifth class, because `31` of them also call `^DIP` and sit inside the `67`, leaving the `3` as the `FLDS=`-only rows, so `67` + `140` + `8` + `3` = `218` | a facility layer or M-side coexistence (C-8) that reproduces record selection, sort order and formatting, plus one recording per option | NOT VERIFIED |
| `T3` | not reachable under the case's invariants | every one of the `330` `T3` rows names a write or an HL7 driver in its own `basis` cell, and the port has no write path (`rust/ifcap-po-inquiry/SPEC.md:1266`); derivation: the `330` `OPTION` rows of `blueprint/tools/plan/tiers.csv` whose tier cell reads `T3` were each checked against `^DIE`, `^DIK`, an `S ^PRC`-style write, a `K ^PRC`-style kill, an `M ^PRC`-style merge or an `^HL` call, and every one of the `330` carries at least one of them | a mutable store and an evidence method that compares store state, neither of which the case has, and both outside the request's scope | NOT VERIFIED |

**Tier 1.** The proven case is one option, and it is the whole of the tier's evidence. OPTION `1901` `PRCH DISPLAY PO` is type `R` with the action `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`), its display is written with line writes, column writes and a form feed rather than through a template, and a Rust port of it reproduces the original's transcript byte for byte over five recorded cases and `213` in-scope corpus cases. That is evidence a `T1` option can be ported, and it is evidence about one member: the step from `1` to `71` is an inference, which is why the class claim is `INFERRED` in the paragraph at the head of this file and `VERIFIED` only for the member.

**Tier 2.** Nothing of this tier has been ported, and the reason is structural rather than a matter of effort. The deciding evidence of all `218` options is a FileMan facility: a print template with a `FLDS=` name and a sort template set through `PRCPSORT` and `D EN1^DIP`, a `^%DT` date prompt, a TaskMan queue block through `^%ZIS` and `^%ZTLOAD`, a List Manager screen, or a template reference. The crate renders a terminal faithfully — it tracks `$X` and `$Y` and bounds output at `SESSION_OUTPUT_LIMIT` (`rust/ifcap-po-inquiry/src/mumps.rs:544`) — but it has no notion of a FileMan file, a print template, a sort template, a device prompt or a queued job, so what a Tier 2 option needs is a record-selection and formatting engine rather than a better terminal. That engine can be built, or the facility can stay in M while the option's own logic is ported (C-8); which one is cheaper is `U-2`, and until one Tier 2 option is ported the class answer is `NOT VERIFIED` rather than a yes with a caveat.

**Tier 3.** This tier is not "Tier 2 with more work": it is a different evidence problem. Every option here writes, and the case's harness compares a store before a session with the same store after it and requires them equal (`blueprint/plan/CASE.md:179`); a write path breaks that comparison by design. Reproducing a write would take a mutable store, a state differ, and an expectation derived from somewhere other than the port — and C-1 and C-3 forbid the last of those. The finding is therefore a scope finding and not a measurement: no Tier 3 option was attempted, and this document does not claim that a write path is impossible, only that the case as written has no way to prove one correct. That distinction is the one a reader should carry away from this tier.

**The two qualifications inside the classes.** No option sits outside the three: every one of the `619` takes a Tier 1, a Tier 2 or a Tier 3 class, and the `89` whose entry point is not a routine under `Packages/IFCAP/Routines` are classified on the same rule as the rest. Where such an option's entry routine is a file in another package's `Routines/` directory, the exercised closure is measured over the routines of the package that owns it, which is how `85` of them — `50` in `Accounts Receivable` and `35` in `Equipment Turn-In Request` — came out `12` Tier 1, `33` Tier 2 and `40` Tier 3; derivation: the `OPTION` rows of `blueprint/tools/plan/tiers.csv` joined to the `entry_point` column of `blueprint/understand/data/options.csv`, each entry routine tested for a file under `Packages/*/Routines/`, the tier read from the CSV row and the owning directory read from the path of that file. Eleven options in all are weaker than the rest, and the CSV records the weakness in its own `verdict` cell. The four `WP-IFCAP-PRCM` options at `blueprint/tools/plan/tiers.csv:96-99` — `3094` `PRCM DISPLAY`, `3095` `PRCM DT SAVE`, `3096` `PRCM DT BREAK` and `3098` `PRCM MS CHECK` — take the rule's Tier 1 fallback with a `NOT VERIFIED` verdict, because their entry routines `^PRCMDOC`, `^PRCMTR` and `^PRCMRD` are files in no package directory, so no exercised closure could be measured and their closure and line cells read `0`: their `T1` class is the rule's default rather than a statement about the code. The seven whose walk stops at a dynamic reference it cannot resolve carry a `NOT VERIFIED` verdict too — `1770`, `4315`, `9568`, `9569`, `10234`, `10241` and `12659`, each named by IEN in the same CSV — so their closure and line cells are a lower bound on what a port would exercise rather than a measurement. The other `608` options carry a measured closure and a `VERIFIED` verdict. — INFERRED

### 3.4 The classification is calibrated; the effort is not

The four `CALIBRATION` rows at `blueprint/tools/plan/tiers.csv:629-632` are the check on the classification, and all four read `PASS`: OPTION `1901` comes out `T1` as the request's reference requires, and the three GIP reports — `9424` Due-In, `9388` Emergency Stock and `9469` Stock Status — come out `T2`. So the tier assignment behind section 3.2 is checked at four points, one per tier boundary that matters, and a reader can audit any single row.

The effort behind those tiers is calibrated at one point, not four. `DG-02` records why: Increment 1 produced no code, so option `1901` is the only measured data point and a second point does not exist. Every feasibility claim in section 3.3 that reaches beyond `1901` is therefore tagged for that gap rather than for doubt about the classification: the Tier 1 class claim is `INFERRED`, resting on one member against `70` unproven, and every Tier 2 and Tier 3 claim is `NOT VERIFIED`. This document adds no rate and no per-option figure; `10-effort-estimation.md` (P4-04) holds the estimate and `24-pricing.md` (P5-06) the price.

## 4 The Tier 2 evidence, cited to the line

Four lines carry the Tier 2 finding. Each was opened while writing this document, and each row quotes only what its line holds. The option numbers come from the calibration rows that record the same routines, at `blueprint/tools/plan/tiers.csv:630-632`.

| Facility | Where it sits in the source | The line, as read here | What a Rust port would have to reproduce | Tag |
|---|---|---|---|---|
| A FileMan print template, with a sort template and an entry screen | `Packages/IFCAP/Routines/PRCPRDIN.m:8` — OPTION `9424` `PRCP DUE-IN ITEM REPORT` | `S DIC="^PRCP(445,",L=0,FLDS="[PRCP REPORT:DUEIN]",DIS(0)="I D0=PRCP(""I"")",PRCPSORT="D SORT^PRCPRDIN",DIOEND="D END^PRCPUREP" D EN1^DIP` | the print template `[PRCP REPORT:DUEIN]`, the `DIC` and `L` lookup over file `445`, the `DIS(0)` entry screen, the sort hook set at `PRCPRDIN.m:6` and the `DIOEND` hook | VERIFIED |
| The same, with a store write inside the option | `Packages/IFCAP/Routines/PRCPREME.m:7` — OPTION `9388` `PRCP EMERGENCY STOCK REPORT` | `S DIC="^PRCP(445,",L=0,FLDS="[PRCP REPORT:EMERGENCY]",DIS(0)="I D0=PRCP(""I"")",PRCPSORT="D SORT^PRCPREME",DIOEND="S:$P(^PRCP(445,PRCP(""I""),0),U,9)=""Y"" $P(^(0),U,9)="""" D END^PRCPUREP" D EN1^DIP Q` | the same three things, plus the `DIOEND` write of piece 9 of the inventory point's 0-node — a Tier 2 option that writes | VERIFIED |
| A `^%DT` date prompt for a month and a year | `Packages/IFCAP/Routines/PRCPRSSR.m:17` — OPTION `9469` `PRCP STOCK STATUS REPORT` | `D NOW^%DTC S TODAY=X,Y=$E(X,1,5)_"00" S %DT(0)=-Y D DD^%DT S %DT="AEP",%DT("B")=Y,%DT("A")="Print Stock Status for MONTH and YEAR: " D ^%DT K %DT I Y<1 Q` | the `^%DT` prompt with its `AEP` flags, the `%DT(0)` lower bound and the month-and-year answer the report then reads at `PRCPRSSR.m:18` | VERIFIED |
| A TaskMan queue block, and the device prompt that opens it | `Packages/IFCAP/Routines/PRCPRSSR.m:30`, with the queue call at `:31` | `N ZTDESC,ZTRTN,ZTSAVE,POP` at `:30`, then `W ! S %ZIS="Q" D ^%ZIS Q:POP I $D(IO("Q")) D  D ^%ZTLOAD K IO("Q"),ZTSK Q` at `:31` | a device selection, a queueing decision and a background entry point `DQ^PRCPRSSR` — none of which an in-process read-only session can produce | VERIFIED |

Three conclusions follow from those four lines, and they are what makes the Tier 2 answer what it is. First, the gap is record handling, not screen handling: every one of the four lines hands a file number, a template name and a sort to FileMan and lets FileMan decide which records are printed and in what order, so a port that renders the terminal perfectly still has nothing to render. Second, the tiers are not a read-only partition: `PRCPREME.m:7` writes piece 9 of `^PRCP(445,...,0)` from its `DIOEND` hook, so an option can be Tier 2 and still write, which is why the Tier 2 answer says "a facility layer" rather than "a read-only port of a report". Third, `PRCPRSSR.m:17` and `:30` are the same option: the Stock Status report both prompts for a date and queues itself, so a single ported option can need two facilities at once, and the count of `218` Tier 2 options is not a count of `218` single-facility ports.


## 5 The Blueprint eligibility measurement

Eligibility is one quantity, and `blueprint/tools/plan/scope.csv` owns it (CC-4). The rows below are quoted as they stand, including each row's own verdict cell, so that the answer to "is the export inside the band" is the CSV's and not an arithmetic performed here.

| `metric_id` | `metric` | `value` | The row's own verdict cell | Tag |
|---|---|---|---|---|
| `S-01` | `ROUTINE_FILE_COUNT` at `blueprint/tools/plan/scope.csv:2` | `39621` | `MEASURED` | VERIFIED |
| `S-02` | `LINES_OF_M` at `:3` | `4192997` | `MEASURED` | VERIFIED |
| `S-06` | `IFCAP_ROUTINE_COUNT` at `:7` | `1640` | `MEASURED` | VERIFIED |
| `S-07` | `IFCAP_LINES_OF_M` at `:8` | `118645` | `MEASURED` | VERIFIED |
| `E-01` | `ELIGIBILITY_BAND` at `:14`, whose derivation cell reads `AAP 0.7.2.4 (P2-08 evidence) eligibility band on S-02 (500000 <= lines of M <= 50000000)` | `500000-50000000` | `INSIDE_500K_50M` | VERIFIED |
| `REC-01` | `PACKAGES_CSV_TOTAL_RECONCILIATION` at `:15` | `4192997` | `AGREES` | VERIFIED |

**The eligibility statement, in the form the review requires.** The measured total is `4,192,997` lines of M across `39,621` routine files (`S-02` and `S-01`), and that figure lies inside the `500,000`–`50,000,000` band the Blueprint eligibility rule requires. The verdict is the CSV's `INSIDE_500K_50M` on row `E-01`, which tests `S-02` against that band; it is not a comparison this document performed, and no second figure for the same quantity appears anywhere in it.

**Agreement with the inventory of record.** `E-01` is only as good as the count beneath it, so the count is reconciled twice. `REC-01` compares `S-02` with the `lines_of_m` total row of `blueprint/understand/data/packages.csv` and records `AGREES`; read directly, that CSV carries `4192997` at `blueprint/understand/data/packages.csv:242` and `39621` at `:246`, the same two figures. There is therefore no disagreement between the two measurements to report, and no `NOT VERIFIED` comparison stands in this section. Artifact 01 states the same totals from the same rows (`blueprint/understand/01-application-inventory.md:72-75`), which is the third reading of the pair and the last one this document needs.

**What eligibility does not decide.** The band is a property of the export's size, so it answers the same way for every tier: the whole of `Packages/` is eligible, and the answer says nothing about whether a `T2` or `T3` option can be ported. Nor does it say anything about the fit of this work to a 5% increment: IFCAP holds `1,640` of the `39,621` routine files and `118,645` of the `4,192,997` lines of M (`S-06` and `S-07` against `S-01` and `S-02`), and the increment of this run adds none of them (section 6). The two measurements answer different questions and are kept apart here on purpose.

## 6 Feasibility of the next increment: OPTION 10270

### 6.1 The gate and its five checks

Increment 1 is OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`, type `R`, with `K PRCHDELV` at node 15, `S PRCHDELV=1` at node 20 and `EN3^PRCHRPT` at node 25 (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`). With `PRCHDELV` set, the routine narrows the lookup screen to `$P($G(^(23)),U,11)="D"` at `Packages/IFCAP/Routines/PRCHRPT.m:11` and selects the `APCD` cross-reference instead of `C` at `PRCHPAT.m:80`. The request orders the gate before any code, and on this tree it closes the increment. The five checks below were re-run while writing this document; each is repeatable by a reader at this commit.

| Gate check | Command | Result on this tree | Tag |
|---|---|---|---|
| `APCD` among file 442's cross-references | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0`: the twenty-seven cross-reference definitions at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` hold no `APCD`, and neither `APCS` nor `APCP` either | VERIFIED |
| `APCD` in the new-style index export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The field the variant screens on | `grep '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` | eight nodes whose 0-node defines the computed `CJ1` single-value field `LAST DIGIT OF FISCAL YEAR`; piece 11 of node 23 is where field `442,48` `TYPE OF ORDER` is stored, its own 0-node reading `^23;11` at `Packages/VA FileMan/Globals/DD.zwr:514968`, so the field the screen reads is defined in this export and this check does not close the gate — the gate closes on the `APCD` cross-reference alone | VERIFIED |
| `APCD` in the file-442 data export | `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` | `0` of `5` lines | VERIFIED |
| Where the name appears at all | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` alone, at `PRCHPAT.m:80` | VERIFIED |

### 6.2 What the result means for the increment and for its class

The increment's own source class is `T1`, and `T1` is the proven class. `blueprint/tools/plan/tiers.csv:489` classifies OPTION `10270` as `T1` with `7` closure routines and `572` lines of M, on the same roll-and-scroll evidence as the already-ported `1901` at `:69` — a read at `PRCFSITE.m:20` and a line write at `PRCHDP1.m:15`, with no template, date prompt, queue or screen control in the exercised closure. In other words the increment's difficulty is not code. It is one dictionary definition this export does not carry: the file-442 `APCD` cross-reference the port would have to select. The field the screen reads is not what is missing: it is `TYPE OF ORDER`, field `442,48`, stored at `^23;11` (`Packages/VA FileMan/Globals/DD.zwr:514968`), so the blocker is the index rather than the field.

Two consequences, stated separately because they are often run together. For the **increment**, the feasibility claim is `NOT VERIFIED`, with that cause: what node 23 piece 11 holds is defined — field `442,48` `TYPE OF ORDER`, at `Packages/VA FileMan/Globals/DD.zwr:514968` — while the `APCD` cross-reference the port would have to select is absent from `Packages/`, and C-1 forbids inventing it. `DG-01` records the gate and its restore step, and `DG-03` records the companion gap: no recording of the variant exists, so every delivery case would be `NOT COMPARED` rather than `PASS`. For the **class**, the claim is unchanged: OPTION `1901` remains a worked `T1` port, and a `T1` option whose definitions are present in the export would be ported the same way.

### 6.3 What a closed gate does and does not prove

A single closed gate is evidence about what this tree contains, and it is not evidence that the class is infeasible. Three sentences fix the line. It does **not** prove that OPTION `10270` cannot be ported: the variant screens on a node and selects an index, both ordinary M constructs, and once the definition is in the export the increment becomes an ordinary `T1` port of the kind already demonstrated. It **does** prove that this run could not have ported the variant without inventing the index definition it would select, which is the one thing C-1 and C-3 rule out, so the honest form of the statement is "not on this tree" rather than "not possible". What would change the verdict is named and executable: obtain the file-442 `APCD` cross-reference for the patch level `PRCHRPT.m:11` and `PRCHPAT.m:80` expect, add it under `Packages/`, and re-run the five checks of section 6.1; the increment becomes buildable only when those checks read as the opposite of their recorded results.

The fixture base such a port would build on is already in place, which is why the feasibility question is narrow. World A is `13` fixture files and `29,874` nodes (`rust/ifcap-po-inquiry/SPEC.md:1303`), loaded only through `store::load_fixtures` (`rust/ifcap-po-inquiry/src/store.rs:345`), and the harness that would compare a delivery transcript is the one that already compares five captures and a corpus. Nothing about the increment needs a new evidence method; what it needs is the `APCD` definition and a recording. Derivation: the `13` and `29,874` are the fixture-file and node counts `rust/ifcap-po-inquiry/SPEC.md:1303` states, not a recount.

## 7 What this assessment does not claim

- **No estimate, price or schedule.** No rate, effort figure, duration, milestone or calendar date appears here; `10-effort-estimation.md` (P4-04), `13-implementation-sequencing.md` (P4-05) and `24-pricing.md` (P5-06) own those, and the two commercial inputs `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` there. — VERIFIED
- **No per-option verdict.** The unit of the answer is the tier, and a reader wanting a single option's feasibility has to port it; the classification makes that option's tier auditable from `blueprint/tools/plan/tiers.csv` row by row. — VERIFIED
- **No measurement of Tier 2 or Tier 3.** Neither class was attempted, so neither answer rests on a test, a timing or a trial port; both are stated as what the evidence does and does not reach. — VERIFIED
- **No claim that the missing `APCD` cross-reference does not exist in the running system.** The claim is narrower: it is absent from this export at this patch level, and `DG-01`'s restore step is how the team confirms or refutes that on the running original. The field the screen reads is present in this export, at `Packages/VA FileMan/Globals/DD.zwr:514968`. — NOT VERIFIED
- **No claim that a class answer becomes a cost answer.** `DG-02` records that the effort basis has one point, so a later step from "feasible" to "feasible at this cost" would rest on evidence this assessment does not have. — NOT VERIFIED

## Missing

- **Nothing in the upstream set this artifact rests on is `PARTIAL` or `NOT STARTED`.** `blueprint/tools/plan/scope.csv`, `blueprint/tools/plan/tiers.csv`, `blueprint/understand/01-application-inventory.md`, `blueprint/plan/CASE.md` and `blueprint/plan/13-implementation-sequencing.md` are all in the tree and all `COMPLETE` in `blueprint/plan/STATUS.md`, so no claim here rests on a missing upstream section. — VERIFIED
- **The file-442 `APCD` cross-reference is absent from `Packages/`, while the field the screen reads is present** — field `442,48` `TYPE OF ORDER`, stored at `^23;11` (`Packages/VA FileMan/Globals/DD.zwr:514968`) — so section 6's increment feasibility stays `NOT VERIFIED` and only the index is missing. `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137` holds the cause and the restore step. — VERIFIED
- **No recording of OPTION `10270` exists**, so no delivery case could be compared even had the increment built; `DG-03` at `:173` records it. — VERIFIED
- **The second calibration point does not exist**, so every claim here that would extrapolate past the one ported option is tagged `NOT VERIFIED`; `DG-02` at `:160` records it. — VERIFIED
- **No Tier 2 or Tier 3 option has been ported or recorded**, which is a gap in the evidence rather than in this document: `U-2` and `U-3` name what would close it. — NOT VERIFIED

