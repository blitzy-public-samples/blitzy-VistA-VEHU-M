# 15 Migration strategy (P4-07)

This document states how the migration moves authority for an option from M to Rust: what is ported, on what evidence, in what grouping, and what is reverted when a wave fails. It is the artifact the switch-over rule belongs to — `blueprint/plan/13-implementation-sequencing.md:82` defers that rule here by name, and `blueprint/plan/01-target-state-architecture.md:193` names this file as the place a switch-over and a rollback are stated. It is **code migration only**: no data is converted, no host moves, no screen is redesigned and no write path is ported (section 2). Where a ported option's code lives is [01 Target state architecture](01-target-state-architecture.md) (P3-05) and the order it is ported in is [13 Implementation sequencing](13-implementation-sequencing.md) (P4-05); neither is restated here.

## Purpose and scope

Six questions, one section each. What the strategy is, in one paragraph and then as named steps with an owner apiece: section 1. What does not migrate, stated before the mechanics so that no reader takes a switch-over for more than it is: section 2. What runs in M and what runs in Rust while both exist, per option class, and which side owns the transcript: section 3. The single rule by which authority moves, and the evidence that rule requires per input class: section 4. What a rollback reverts, what proves the revert clean, what survives it and who decides: section 5. The waves, each with an entry condition, an exit condition and the options it moves: section 6. Section 7 names what this file does not decide and gives the audit a reviewer applies to it.

Its unit is the option, taken from `PI-1`'s definition as `13-implementation-sequencing.md:9` restates it: one OPTION with its routine closure, weighted by lines of M and classified Tier 1, 2 or 3. Its grouping is the work package `WP-IFCAP-<family>` that `blueprint/tools/plan/work.csv:621-638` partitions the `619` classified type `R` options into.

Out of scope, named so that no reader takes this file for something larger. It places no code and names no module: section 1 of artifact 01 fixes the layout. It orders nothing: artifact 13 fixes the order, and section 6's waves inherit that order rather than changing it. It states no phase, duration or milestone: `14-transformation-roadmap.md` (P4-06) and `21-delivery-timeline.md` (P5-03) own those. It estimates no effort and states no price: `10-effort-estimation.md` (P4-04) and `24-pricing.md` (P5-06) own those, and both commercial rate inputs are `UNSET` wherever the plan names them. It defines no test procedure and performs no acceptance: `16-master-test-strategy.md` (P4-10) and `23-validation-and-acceptance-framework.md` (P5-05) own those, and both are present in this tree at `blueprint/plan/16-master-test-strategy.md` and `blueprint/plan/23-validation-and-acceptance-framework.md`. It passes no retain/modify/add/retire verdict on a package: `04-current-to-future-gap-analysis.md` (P3-04) does.

## Sources read

Every source below was read in this checkout while this document was written. The two plan CSVs were parsed with the Python `csv` module rather than split on a shell field separator, because several option names carry a comma inside a quoted field.

| Source | Path and section | What it supplied | Tag |
|---|---|---|---|
| The target architecture | `blueprint/plan/01-target-state-architecture.md:75`, `:124-131`, `:139-144`, `:184-193` | the placement rules, the coexistence table per option class, the switch-over preconditions and the list of what stays in M — cited, never restated | VERIFIED |
| The order of work | `blueprint/plan/13-implementation-sequencing.md:9`, `:80-82`, `:100-115`, `:129-143`, `:249-268`, `:270-296` | the unit of the sequence, the three ordering clauses (clause 3 at `:82` defers the switch-over rule here), the `14` steps, the gate's outcome, the prerequisite audit and the `19` deferred pairs | VERIFIED |
| The work-package partition | `blueprint/tools/plan/work.csv` | the `18` `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638`, the `TOTAL` row at `:639`, and the two reference options at `:69` and `:489` | VERIFIED |
| The tier classification | `blueprint/tools/plan/tiers.csv` | the four `TIER` rows at `blueprint/tools/plan/tiers.csv:621-624`, the population total at `:637`, option `1901` at `:69` and option `10270` at `:489` | VERIFIED |
| The scope measurement | `blueprint/tools/plan/scope.csv` | the routine-file and line-of-M totals at `blueprint/tools/plan/scope.csv:2-3`, the IFCAP slice at `:7-8`, and the remainder at `:11-12` | VERIFIED |
| The verdict vocabulary | `rust/ifcap-po-inquiry/tests/equivalence.rs:93`, `:624-627`, `:647` | `NOT_COMPARED` as a constant with its reasons, the four corpus verdicts, and the five verdict columns of the count table | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md:53`, `:1051-1060`, `:1266`, `:1281`, `:1303`, `:4100` | the `10270` rejection row, the port rules, the scope statement's read-only claim, the parity corpus, world A's node count, and the delivered gate record | VERIFIED |
| The ported entry point | `rust/ifcap-po-inquiry/src/inquiry.rs:117-122`, `:156`, `:166` | `STUB_CONTEXT`, `inquire`'s signature over `&Store`, and its traced form | VERIFIED |
| The two doors to the data | `rust/ifcap-po-inquiry/src/store.rs:198`, `:345` | `Store::from_zwr` and `load_fixtures`, the only ways a global is read | VERIFIED |
| The evidence reader | `rust/ifcap-po-inquiry/src/golden.rs:89`, `:516`, `:1348`, `:2161`, `:2676`, `:3302` | the exit input, the context check, the case and corpus loaders and the digest, which fail closed | VERIFIED |
| The session model | `rust/ifcap-po-inquiry/src/mumps.rs:544` | `SESSION_OUTPUT_LIMIT`, `1,048,576` bytes (derivation: the constant's value at the line cited), the one shared behaviour no family may re-implement | VERIFIED |
| The report and its verdicts | `rust/ifcap-po-inquiry/REPORT.md:2083`, `:2146`, `:2698` | the five capture verdict lines, `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, and the acceptance record reading "Not accepted." | VERIFIED |
| The case record | `blueprint/plan/CASE.md:137-140`, `:171`, `:183-191`, `:195-202`, `:212-232`, `:241` | the four exclusions, the parity reference, the evidence chain and its two invariants, the verdict table, the six invariants no degraded delivery may relax, and that the toolchain is present on this host | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md:83`, `:124`, `:137-158`, `:173` | the ID map (which names this artifact on `DG-00c`), the rollback rule declared and unexplored, `DG-01` with the five gate checks and its restore step, and `DG-03` | VERIFIED |
| The acceptance criteria | `blueprint/plan/08-acceptance-criteria.md:149`, `:151`, `:153` | the three criterion classes, whose pass bars fix what a switched-over package must still satisfy | VERIFIED |
| The exclusions | `blueprint/plan/19-defined-scope-of-delivery.md:130-135` | the four exclusions with their consequences, and the separation of a version record from a hosting move | VERIFIED |
| The delivery-order variant | `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`, `Packages/IFCAP/Routines/PRCHRPT.m:11`, `Packages/IFCAP/Routines/PRCHPAT.m:80` | OPTION `10270`'s type, `K PRCHDELV`, `S PRCHDELV=1` and `EN3^PRCHRPT`; the lookup screen it narrows; the `APCD` index it would select | VERIFIED |
| The ported option | `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` | OPTION `1901` `PRCH DISPLAY PO`, type `R`, action `EN3^PRCHRPT` | VERIFIED |
| The facilities served in M | `Packages/IFCAP/Routines/PRCPRDIN.m:8`, `Packages/IFCAP/Routines/PRCPREME.m:7`, `Packages/IFCAP/Routines/PRCPRSSR.m:17`, `:30-31` | the FileMan print-template entries and the date prompt and queue block that keep a Tier 2 option's output in M | VERIFIED |
| The toolchain pin | `rust/ifcap-po-inquiry/rust-toolchain.toml:2` | `channel = "1.99.1"`, the toolchain a rollback proof re-runs under | VERIFIED |

## How produced

Written once in this run. The switch-over rule was fixed before any prose about it, because it is the one sentence the rest of the artifact must not contradict; the waves were then summed from the committed partition, so that no wave quantity in section 6 is a new measurement (`CC-4`).

| Step | Method | Result | Tag |
|---|---|---|---|
| Rule fixed before prose | the acceptance conditions of `blueprint/plan/01-target-state-architecture.md:139-144` read against the verdict vocabulary of `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647` and the six invariants of `blueprint/plan/CASE.md:223-230` | one rule in section 4, stated once, whose every clause resolves to a line of one of the three sources | VERIFIED |
| Class populations quoted, not recounted | the four `TIER` rows of `blueprint/tools/plan/tiers.csv:621-624` read as populations | `55` Tier 1, `185` Tier 2, `290` Tier 3 and `89` Tier 0 options in section 3, summing to the `619` the `TOTAL` row at `:637` states | VERIFIED |
| Wave quantities summed | the `18` `PACKAGE` rows of `blueprint/tools/plan/work.csv:621-638` grouped into the five waves of section 6, with each addition printed on its row | the five waves cover `193 + 229 + 94 + 14 + 89 = 619` options, of which `72 + 113 + 49 + 6 + 0 = 240` are Tier 1 or Tier 2 and `121 + 116 + 45 + 8 + 0 = 290` are Tier 3 — the same `619`, `240` and `290` the CSVs state | VERIFIED |
| Rollback checked against the case record | `AAP 0.8.5` read with `DG-00c` at `blueprint/plan/DEGRADATION-LOG.md:124` and the six invariants at `blueprint/plan/CASE.md:223-230` | section 5 reverts the Rust commit only, keeps the evidence about the source, and states its proof command as `NOT RUN` with the reason the log gives rather than a missing toolchain, which `blueprint/plan/CASE.md:241` records as present | VERIFIED |
| The gate's outcome quoted | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137` and the five checks at `:143-147`, re-read against the delivered record at `rust/ifcap-po-inquiry/SPEC.md:4100` | wave 1's first item is `NOT STARTED`, with its cause and its restore step named | VERIFIED |
| Placeholder, date, currency and secret scan | text searches of this file for the three placeholder strings `SC-12` forbids, a calendar-date pattern, a currency amount, and a credential value | no placeholder string, no calendar date, no currency amount, discount or term, and no credential or secret value anywhere; the paths, option IENs and dictionary keys named here are locations, and no value stands beside one | VERIFIED |

## Assumptions

- Authority is transferred per option and never wholesale: the unit of a switch-over is one OPTION's exercised input classes, because that is the only unit for which a recording exists and a verdict can be stated. — VERIFIED
- The M system remains the source of truth until an acceptance record says otherwise, and this strategy never treats a matching transcript as acceptance. — VERIFIED, per `blueprint/plan/CASE.md:226`
- A wave's quantity is a plan position and not an estimate: a family's option count is `blueprint/tools/plan/work.csv`'s, and its tier split is `blueprint/tools/plan/tiers.csv`'s, quoted at the line named. — VERIFIED
- The tools are present on this host, so no step of this strategy is blocked by a missing toolchain: `rustc` and `cargo` `1.99.1` and a C linker are as the setup records, and `blueprint/plan/CASE.md:241` states the same fact from the case's side. A criterion here that reads `NOT RUN` reads that way for a reason the plan gives, never for want of a compiler. — VERIFIED
- Recording captures is the team's work on its own Docker host, so a recording is an input to a wave and never an output of one. — VERIFIED, per `blueprint/plan/CASE.md:146`
- A Tier 3 option never switches over, because the port has no write path and the store is immutable behind `&Store`; that is a permanent state of the plan and not a stage it will pass through. — VERIFIED
- `15-migration-strategy.md` is named on `DG-00c`, `DG-01` and `DG-03` of `blueprint/plan/DEGRADATION-LOG.md:83`, so this file carries those IDs beside its assumptions and tags each affected claim `NOT VERIFIED`. — VERIFIED

## Open questions

- **Can the Rust side ever answer a live session?** The crate's only doors to the data are ZWR exports — `Store::from_zwr` at `rust/ifcap-po-inquiry/src/store.rs:198` and `load_fixtures` at `:345` — and its only server is the loopback bridge in replay mode. A switch-over that served a live session would need a data-access path the crate does not have, and building one is a scope decision this plan does not take; the consequence is stated in section 2 and section 4 rather than resolved. — NOT VERIFIED
- Whether the customer will supply the file-442 `APCD` cross-reference that wave 1's first item waits on, the node-23 piece-11 field the variant screens on being present already as 442,48 `TYPE OF ORDER` (`Packages/VA FileMan/Globals/DD.zwr:514968`). `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` is the only route that changes the answer, and until it does, wave 1 opens on a gate record and not on a port. — NOT VERIFIED
- Whether the team's recording host can produce a delivery-order recording at all, which decides whether `DO-01` to `DO-03` are a task the team performs or a scope change. `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173` records that no such recording exists on this tree. — NOT VERIFIED
- Which artifact defines the act that transfers authority. `23-validation-and-acceptance-framework.md` (P5-05) does, and it is present at that path: its section 2.1 states acceptance as a recorded, deliberate act (`blueprint/plan/23-validation-and-acceptance-framework.md:145`), so that artifact settles the question and section 4 cites it for the act. — VERIFIED
- Whether a family should be switched over whole or option by option inside a wave. This file states the rule per option and groups waves by family, so the question is one of scheduling and not of evidence; it is left open because the answer depends on the customer's appetite for running two implementations of one family side by side. — INFERRED
- Whether a package may be marked complete while a shim stands in for a callee it calls, which `blueprint/plan/13-implementation-sequencing.md:64` leaves to this artifact. Section 4 answers it from the rule and not by preference: the shim decides nothing, the coverage of the option's input classes decides everything, and an unrecorded class keeps the option on the M side. — VERIFIED

## Missing

The inputs this strategy's forward path depends on are not all present in this checkout: the four absences are listed below, after the sibling artifacts that are present and cited at the line which fixes what each owns. — VERIFIED

- `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05) owns the act that transfers authority: its section 2.1 states the acceptance act as a recorded, deliberate decision by a named reviewer (`blueprint/plan/23-validation-and-acceptance-framework.md:145`), its section 2 carries the procedure out at step 5, and its sections 5 and 6 fix the review windows and the remediation (`:191`, `:212`). Section 4 of this file states the rule and takes the act from that artifact. — VERIFIED
- `blueprint/plan/16-master-test-strategy.md` (P4-10) owns the test procedure: its section 3 fixes who records the captures (`blueprint/plan/16-master-test-strategy.md:168`) and its section 4 fixes the verdict handling in the crate's own vocabulary and precedence (`blueprint/plan/16-master-test-strategy.md:185`, matching `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647`). Section 4 of this file adopts that vocabulary and cites this artifact as the owner of the procedure. — VERIFIED
- `blueprint/plan/22-customer-responsibilities.md` (P5-04) owns the two parties section 5 depends on: the recording host as `P-03` (`blueprint/plan/22-customer-responsibilities.md:83`) and the named reviewer who takes the decision as `P-04` (`blueprint/plan/22-customer-responsibilities.md:84`), which stands `NOT VERIFIED` there because no name exists on this tree. Section 5 names the reviewer as the deciding party and leaves the naming of that party to those two obligations. — VERIFIED
- `blueprint/plan/00-index.md` owns the set's address list: the index lists the 24 artifacts and, separately, the three run records, and no Part 1 artifact is missing from this tree. This file depends on none of them for a quantity: the figures it states come from the two committed plan CSVs and are cited at the line. — VERIFIED
- The file-442 `APCD` cross-reference, absent from `Packages/`: `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137`, its five gate checks at `:143-147` and its restore step at `:158`. That absence is why wave 1's first item reads `NOT STARTED` and no port of the variant begins. — NOT VERIFIED
- A recording of OPTION `10270`: `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173`. That absence is why every delivery case `DO-01` to `DO-03` reports `NOT COMPARED` and never `PASS`. — NOT VERIFIED
- The acceptance record itself: no option has one on this tree, and `rust/ifcap-po-inquiry/REPORT.md:2698` reads "Not accepted." — NOT VERIFIED
- A second calibration point for the effort figures: `DG-02` at `blueprint/plan/DEGRADATION-LOG.md:160`. This strategy states no hour of its own, so the width that absence implies travels with `blueprint/plan/10-effort-estimation.md` (P4-04) and `blueprint/plan/14-transformation-roadmap.md` (P4-06). — NOT VERIFIED

## 1 The strategy

### 1.1 In one paragraph

Port one option at a time: reproduce the branches its recorded cases exercise as cited ordinary Rust over an immutable store, prove the port against recordings of the original made before any Rust for that option existed, and let authority pass to the Rust side only when an acceptance record states, for every input class the option admits, that the Rust transcript and return value equal the original's recording byte for byte and that the store is unchanged — wave by wave and never wholesale, with the original M routine left in place and running throughout, and with nothing reverted except the Rust commit when a criterion fails.

### 1.2 The eight steps, and where each is fixed

The evidence chain this strategy runs on is `blueprint/plan/CASE.md:183-191`'s five links, in the order they are produced. Below, each link becomes a migration step with an owner and a place it is fixed, and the two steps this artifact owns are marked as its own.

| Step | What it produces | Who produces it | Where it is fixed | Tag |
|---|---|---|---|---|
| 1 | the contract: every branch the port carries, cited to the M source and the data dictionary | the port, from the source | `rust/ifcap-po-inquiry/SPEC.md:1051-1060` and the contracts above them | VERIFIED |
| 2 | the fixture worlds the port runs on, built from repository exports and never from an expected output | the port | `rust/ifcap-po-inquiry/src/store.rs:198`, `:345`; world A's `29,874` nodes at `rust/ifcap-po-inquiry/SPEC.md:1303`, derivation: the count that statement records | VERIFIED |
| 3 | a recording of the original, twice per case with a published checksum list | the team, on its own Docker host | the corpus conventions `DG-03`'s restore step names at `blueprint/plan/DEGRADATION-LOG.md:184` | VERIFIED |
| 4 | the port: an entry point taking `&Store` and returning a transcript and a returned value | the port | `rust/ifcap-po-inquiry/src/inquiry.rs:156`, `:166` | VERIFIED |
| 5 | the comparison and the per-case verdict | the harness, through the only writer of `REPORT.md` | the verdict vocabulary at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647` | VERIFIED |
| 6 | the acceptance record for one option | the customer's named reviewer | `blueprint/plan/23-validation-and-acceptance-framework.md:145` fixes the act, and its section 2 step 5 writes the record at `rust/ifcap-po-inquiry/SPEC.md:4084`; no option has such a record on this tree, which `rust/ifcap-po-inquiry/REPORT.md:2698` records as "Not accepted." | NOT VERIFIED |
| 7 | the switch-over of one option, or its refusal | this artifact, section 4 | section 4 of this file | VERIFIED |
| 8 | the rollback of a wave whose criterion fails | this artifact, section 5 | section 5 of this file | VERIFIED |

Steps 1 to 5 exist for one option today, OPTION `1901` `PRCH DISPLAY PO` (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`), whose five captures and `231`-case corpus are committed and whose acceptance record reads "Not accepted." at `rust/ifcap-po-inquiry/REPORT.md:2698`. Steps 6 to 8 have never run, because step 6 has never been taken for any option on this tree.

### 1.3 What the strategy reuses rather than rebuilds

Nothing in this strategy adds a layer to the crate. A ported option's code calls the seven single owners artifact 01 names at `blueprint/plan/01-target-state-architecture.md:150-158` — the session model, the store, the evidence reader, the corpus world, the report writer, the public surface and the one Rust-only interface — and it wraps none of them, because a second copy of any of them is a second answer to the same question. Two consequences bind every wave in section 6: a family group never opens a `.zwr` file itself, since `Store::from_zwr` at `rust/ifcap-po-inquiry/src/store.rs:198` and `load_fixtures` at `:345` are the only two doors to the data; and a family group never opens a capture or a corpus file itself, because `rust/ifcap-po-inquiry/src/golden.rs` is the only reader and its failures are errors rather than passes.

## 2 What does not migrate

Seven things stay where they are for the life of this plan. They are stated before the mechanics because each one bounds what a switch-over can claim: a reader who meets the rule in section 4 first will otherwise take it for a statement that the Rust side replaces something, and it does not.

| What stays | Where it is fixed | What this strategy therefore never does | The consequence for a parity claim | Tag |
|---|---|---|---|---|
| The data: FileMan globals stay where they are, with no conversion to another database | `blueprint/plan/19-defined-scope-of-delivery.md:130` (`X-01`); the read-only claim at `rust/ifcap-po-inquiry/SPEC.md:1266` | it converts no store, moves no global, changes no data model, and plans no data-migration step in any wave | a switch-over changes how a display is produced and not what the store holds, so no acceptance may be read as a data-integrity claim; a data-accuracy finding — VA OIG `26-02023-176`, which `X-01` names — is untouched by a language migration, and no wave proposes to repair one | VERIFIED |
| Any dual write or synchronisation scheme between an M store and a Rust copy | the same two sources; `Store::from_zwr` at `rust/ifcap-po-inquiry/src/store.rs:198` is a parser over an export, not a client | it builds no second writer, no change-data-capture path, no replica and no reconciliation job | there is no moment at which two stores must agree, so a wave cannot introduce a divergence a parity case would have to detect; what a case compares is one transcript against one recording over one store | VERIFIED |
| A live connection from Rust to the running M system | `rust/ifcap-po-inquiry/src/bridge.rs:169` is a loopback replay server, and the only data doors are the two export readers | it opens no socket to a database, no RPC client and no terminal session against the original | authority moves over recorded input classes evaluated against a store snapshot; a switch-over that served live sessions would need a data-access path the crate does not have, which is the open question above and a decision no wave of this plan takes | VERIFIED |
| Where VistA runs: no infrastructure or hosting move | `blueprint/plan/19-defined-scope-of-delivery.md:131` (`X-02`) | it adds no host, no service, no managed platform and no deployment change for the bridge or the VEHU container | the recording host is a customer responsibility and not a deliverable, so a wave that needs a recording waits on the customer's host rather than moving it; a YottaDB release upgrade inside the recording image is a version record and not a hosting move, as `blueprint/plan/19-defined-scope-of-delivery.md:135` separates the two | VERIFIED |
| The user interface and any new business capability | `blueprint/plan/19-defined-scope-of-delivery.md:132` (`X-03`) | it redesigns no screen, adds no option and changes no file under `frontend/` | a switched-over option must be indistinguishable from the original at the terminal, which is what byte-for-byte comparison of a transcript establishes; a wave may not earn its exit by improving what the user sees | VERIFIED |
| Every write path, and every Tier 3 option outright | `rust/ifcap-po-inquiry/SPEC.md:1266`; the `290` Tier 3 options at `blueprint/tools/plan/tiers.csv:623`; artifact 01's list at `blueprint/plan/01-target-state-architecture.md:184-193` | it ports no create, edit, receive, amend or cancel path, no RPC entry, no HL7 driver and no queued entry point, in any wave | a Tier 3 option's transcript is produced by M for the life of the plan, so no wave of this artifact can switch one over; a Tier 3 option's read path may be compared where a case exercises it, and that comparison never makes the option authoritative in Rust | VERIFIED |
| The original of every ported option: M keeps the routine and keeps running it | `blueprint/plan/01-target-state-architecture.md:193` | it deletes no M routine, retires no tag and proposes no replacement of a VistA function; the iFAMS disposition is a customer decision nowhere planned (`X-04` at `blueprint/plan/19-defined-scope-of-delivery.md:133`) | parity is always stated against a running original, so a wave can be rolled back to a working system at any point; the plan never reaches a state in which the only implementation of an option is the Rust one | INFERRED |

One line follows from the table and is worth stating plainly, because it is the line a reader is most likely to test wrongly: **a switch-over is a statement about read-only behaviour for recorded inputs, and nothing in this plan makes the Rust side the only implementation of anything.**

## 3 Coexistence per option class

### 3.1 The classes, quoted from the classification

An option's class is the tier `blueprint/tools/plan/measure_tiers.py` assigned it by the highest-tier feature in its exercised closure, so a change in that classification moves an option between rows below without a line of code changing. The populations are the four `TIER` rows of `blueprint/tools/plan/tiers.csv:621-624`, quoted and not recounted.

The rule that fills the middle columns is `CC-3`'s: **a facility the crate does not have is served in M for as long as the crate does not have it, and an option that needs one is not ported.** For a Tier 2 option that makes coexistence asymmetric — M keeps the FileMan template engine, the date prompt and the queue, and therefore keeps the transcript, while any Rust surface for the option reads the same store without writing and without owning the display. For a Tier 3 option coexistence is not a transition at all: the write path stays in M permanently, so the Rust side can only ever hold a read-only comparison.

### 3.2 The table

| Option class | Population | What runs in M | What runs in Rust | Which side answers the user during the transition | The records that must exist before the Rust side answers alone | Tag |
|---|---:|---|---|---|---|---|
| Tier 1 — read-only roll-and-scroll | `55`, `blueprint/tools/plan/tiers.csv:621` | the option's routine, unmodified, for every live session and for every case that has no recording | a read-only port over an immutable store, for the option's recorded cases; the reference is OPTION `1901` in `rust/ifcap-po-inquiry/src/inquiry.rs:156` | M, for every live session, until section 4's acceptance; Rust answers only a comparison | a recording of every input class the option's prompts admit, twice per case with `SHA256SUMS` published last; the fixture world the cases run on; a per-case verdict of `MATCH`; and the acceptance record of section 4 | INFERRED |
| of which OPTION `1901`, `PRCH DISPLAY PO` | `1`, `blueprint/tools/plan/tiers.csv:69` | `EN3^PRCHRPT` and its exercised closure, unmodified | `inquire` over world A and world B, reproducing five recorded captures and the `231`-case corpus at `rust/ifcap-po-inquiry/SPEC.md:1281` | M: the port's acceptance record reads "Not accepted." at `rust/ifcap-po-inquiry/REPORT.md:2698`, so nothing has transferred | the same records, of which the recording and the fixture world exist; the acceptance record does not, and the five captures' `PASS` verdicts at `rust/ifcap-po-inquiry/REPORT.md:2083` are a comparison and not an acceptance | VERIFIED |
| of which OPTION `10270`, `PRCH DISPLAY DELIVERY ORDER` | `1`, `blueprint/tools/plan/tiers.csv:489` | `EN3^PRCHRPT` with `PRCHDELV` set, unmodified | nothing: the delivery-order gate closed the increment, so no function, no fixture and no case exist | M, and only M | none can exist yet: the file-442 `APCD` cross-reference the variant selects is absent from `Packages/` — the node-23 piece-11 field it screens on is present as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` — which is `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137`, and no recording of the variant exists, which is `DG-03` at `:173` | VERIFIED |
| Tier 2 — FileMan template, date prompt, queue or screen control | `185`, `blueprint/tools/plan/tiers.csv:622` | the option, unmodified, **including the facility it needs**: the print and sort template engine entered through `EN1^DIP` (`Packages/IFCAP/Routines/PRCPRDIN.m:8`), the `^%DT` date prompt (`Packages/IFCAP/Routines/PRCPRSSR.m:17`) and the TaskMan queue block (`Packages/IFCAP/Routines/PRCPRSSR.m:30-31`) | an optional read-only surface that reads the same store and does not own the display; no port of a template engine or a scheduler exists or is planned here | M owns the transcript for the whole coexistence period, because the facility that produces the bytes is M's | a decision to build the facility in Rust, taken against artifact 01's section on the facilities a later family needs (`blueprint/plan/01-target-state-architecture.md:168-176`), followed by the Tier 1 records; until that decision, none can exist and the option does not switch | VERIFIED |
| Tier 3 — write path, RPC, HL7 or background job | `290`, `blueprint/tools/plan/tiers.csv:623` | the option, unmodified, permanently, with no end state in which it moves | nothing, and nothing planned: the port takes `&Store` and has no write path (`rust/ifcap-po-inquiry/SPEC.md:1266`) | M, permanently | none, and this is the class where the absence is the design rather than a gap: a write path would need a mutable store, an audit of what was written and a rollback that does not exist | VERIFIED |
| Tier 0 — not classifiable from source | `89`, `blueprint/tools/plan/tiers.csv:624` | the option, unmodified | nothing: the entry point names no routine of `Packages/IFCAP/Routines/`, so there is no closure to port | M | none on this evidence: `CC-5` admits an option to the build only where its entry point resolves in the option register and a case exercises it | VERIFIED |

### 3.3 What is fixed for every class

Three decisions bind the table's rows and are not re-opened per class. **Identity:** no caller supplies an identity at any layer; every session on either side runs under the fixed `STUB_CONTEXT` — `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` at `rust/ifcap-po-inquiry/src/inquiry.rs:117-122` — and `golden::validate_context` rejects a capture whose recorded context differs key by key (`rust/ifcap-po-inquiry/src/golden.rs:516`), so a switch-over never introduces a per-user branch. **Writes:** the ported code performs no store write; the original's own non-business writes (`^DISV`, the device handler's scratch under `^XUTL`, the DEVICE file's open count, and the word-wrap and delivery scratch under `^UTILITY` and `^TMP`) are documented at `rust/ifcap-po-inquiry/SPEC.md:1266` and are not reproduced on either side. **Branches:** a branch is carried over only where the contract's branch inventory resolves it and a case exercises it; a branch no case exercises is not implemented, and a session that reaches it ends after the last prompt written while inventing no output — which is why a case in that state is a reported class and not a pass.

## 4 The switch-over rule

### 4.1 The rule

**Authority for an option moves from M to Rust only when one recorded, deliberate acceptance for that option states all five of the following, and it moves for nothing less:**

1. **Per input class.** For every input class the option's prompts admit — the ordered answers to its READ prompts, each one typed line without its terminator, ending with the exit input `^` where the option takes one — there is a recording of the original, made before any Rust for that option existed.
2. **Byte for byte.** For each of those classes the Rust transcript equals the recorded transcript byte for byte with no normalisation, and the entry point's returned value equals the recorded one.
3. **The store unchanged.** The store after the session equals the store before it, because the entry point takes `&Store` and has no write path.
4. **No outstanding failure.** No case of the option reports `MISMATCH`, and no case that previously reported `PASS` has regressed.
5. **The act is recorded.** The customer's named reviewer writes the acceptance for that option, against the procedure `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05) defines; a matching transcript is evidence that the port is a candidate and is never the act itself.

The evidence of each condition is the crate's own vocabulary, and each state it can report has one meaning that a switch-over may not redraw:

| Verdict or state | What decides it | What it is worth to a switch-over | Tag |
|---|---|---|---|
| `MATCH` | the recorded transcript equals the Rust transcript byte for byte, with no normalisation | it satisfies condition 2 for the class the case stands for, and it is the only verdict that does | VERIFIED |
| `MISMATCH` | any other capture, reported with its first differing line and never patched by editing the recording | it fails condition 4 outright, and a single outstanding `MISMATCH` holds the whole option on the M side | VERIFIED |
| `BOUNDARY` | the case's class is `BOUNDARY`: it halts at a branch the contract says is not implemented, which is its expected outcome | it keeps its corpus meaning and stays outside equivalence; it satisfies nothing, and a class that only a `BOUNDARY` case covers is not an accepted class | VERIFIED |
| `QUARANTINED` | the run summary marks a case that is otherwise usable | it is a disposition with review work attached and is not a pass; the class it covers stays unaccepted until the review closes | VERIFIED |
| `NOT COMPARED` | no usable recording, or an integrity check of the run or of the case failed | it is never evidence of anything, which is why an option with an unrecorded class does not switch over at all | VERIFIED |

The vocabulary is the crate's, defined at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647` with `NOT_COMPARED`'s own reasons at `:93`; only `MISMATCH` and a `PASS` regression fail a criterion, and the other three are reported states whose meanings this strategy adopts rather than re-defines.

### 4.2 What the rule requires, condition by condition

| Condition | The record that proves it | Where that record is fixed | Standing on this tree | Tag |
|---|---|---|---|---|
| A recording of every admitted class | a capture or corpus case, with `meta.txt`, a transcript, a returned value and a published checksum list | `rust/ifcap-po-inquiry/src/golden.rs:1348` for a capture and `:2161`, `:2676` for a corpus case, which fail closed on a missing file, a missing digest list, a hash disagreement or two runs that disagree | five captures and `231` corpus cases exist for OPTION `1901`; none exists for OPTION `10270` (`DG-03`) | VERIFIED |
| Byte equality of transcript and returned value | the comparison the harness writes per case, through the single writer of `REPORT.md` at `rust/ifcap-po-inquiry/tests/equivalence.rs:1937` | that writer's verdicts, which are the vocabulary at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647` | `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` at `rust/ifcap-po-inquiry/REPORT.md:2146`, over the corpus's in-scope classes | VERIFIED |
| The store unchanged | the entry point's signature and the harness's before-and-after comparison | `inquire`'s `&Store` at `rust/ifcap-po-inquiry/src/inquiry.rs:156`, and the read-only claim at `rust/ifcap-po-inquiry/SPEC.md:1266` | proved for OPTION `1901` | VERIFIED |
| No outstanding failure | the report's verdict lines | `rust/ifcap-po-inquiry/REPORT.md:2083` and the corpus line at `:2146` | five `PASS` verdicts and one corpus line, with nothing outstanding | VERIFIED |
| A recorded act of acceptance | the acceptance record itself | `blueprint/plan/23-validation-and-acceptance-framework.md:145`, whose section 2.1 states the act as recorded and deliberate and whose section 2 step 5 writes the decision into `rust/ifcap-po-inquiry/SPEC.md:4084` | no option is accepted; `rust/ifcap-po-inquiry/REPORT.md:2698` reads "Not accepted." | VERIFIED |

### 4.3 What the rule decides, applied

Three applications, and none of them restates the rule.

**OPTION `1901` does not switch over on this tree.** Conditions 1 to 4 hold for the classes its five captures exercise, and condition 5 does not: the acceptance record reads "Not accepted." at `rust/ifcap-po-inquiry/REPORT.md:2698`. M therefore remains authoritative for the one option the crate does port, which is the case record's own position at `blueprint/plan/CASE.md:226`.

**OPTION `10270` cannot reach the rule at all.** There is no function to compare, no fixture and no recording (`DG-01`, `DG-03`), so condition 1 is unsatisfiable before any other is reached. Its wave opens on the gate and not on a port.

**A Tier 2 option reaches the rule only after a facility decision.** M produces the transcript through the template engine, the date prompt or the queue, so there is nothing for a Rust transcript to be compared against until the facility exists in Rust — a decision artifact 01 leaves open at `blueprint/plan/01-target-state-architecture.md:168-176`. Until then the option's coexistence is M plus a read-only Rust surface that does not own the transcript, as section 3 states.

**The shim question, answered from the rule.** `blueprint/plan/13-implementation-sequencing.md:64` asks whether a package may be marked complete while a shim stands in for a callee it calls. The shim decides nothing here: what a switch-over needs is coverage of the option's input classes, and a shim is simply the implementation that carries the caller's recorded classes until the callee is ported. So a family may be marked complete with a shim standing — that is a fact about the port's progress — and an option inside it switches over only for the classes whose cases pass through the shim's branches. A class whose case would reach a callee branch the shim does not reproduce is unrecorded, and condition 1 keeps the option, and anything serving that class, on the M side. The shim's retirement step, which artifact 13 records at `blueprint/plan/13-implementation-sequencing.md:270-296`, must land before the callee's own switch-over is proposed.

## 5 Rollback

### 5.1 The revert unit

A rollback has one unit and it is never a file: **the wave's Rust commit.** A wave's port arrives as commits against one crate, and reverting one puts the crate back at its baseline at `3c2d715`, which is the state `DG-00c` at `blueprint/plan/DEGRADATION-LOG.md:124` names as the state a restore returns to. Nothing under `Packages/` is reverted, because nothing under `Packages/` is ever changed; nothing in the recording set is reverted, because a recording is evidence about the original and not a product of the port.

### 5.2 The proof that a revert is clean

Two commands, and the pass bar of each is a figure this plan already holds.

| Proof | The command | The pass bar | Standing on this host | Tag |
|---|---|---|---|---|
| The crate behaves as it did | `cargo test --offline --locked --no-fail-fast -- --test-threads=1`, run from `rust/ifcap-po-inquiry` | `209` tests passing across the four targets — `169` library, `20` in `tests/bridge.rs`, `8` in `tests/corpus.rs`, `12` in `tests/equivalence.rs` — with GC-01 to GC-05 reading `PASS` and the `MATCHED` line unique, which is `SC-1`'s bar as `blueprint/plan/STATUS.md:110-123` records it | `NOT RUN` as a rollback proof: nothing was built in this run, so nothing was reverted. The toolchain is present — `rustc` and `cargo` `1.99.1`, pinned at `rust/ifcap-po-inquiry/rust-toolchain.toml:2`, with a C linker — so the command is runnable and unblocked; what it has never done is prove a revert | VERIFIED |
| Nothing outside the reverted commit moved | `git diff --name-status 3c2d715` from the repository root | no path under `Packages/`, `frontend/`, `rust/ifcap-po-inquiry/src/` or `rust/ifcap-po-inquiry/tests/golden/`, and no path to `Cargo.lock` or `rust-toolchain.toml` — the byte-identical set of `blueprint/plan/CASE.md:150` | `VERIFIED` to the extent this run's own diff is empty in those paths; the rollback it would prove has not run | VERIFIED |

### 5.3 What survives a rollback

A rollback reverts code and keeps evidence, and the split is not a preference: evidence about the source is worth the same after a failed wave as before it, and evidence about Rust that failed is not evidence.

| Item | Survives a rollback | Why | Tag |
|---|---|---|---|
| The `SPEC.md` section that states the increment's gate and the four baseline statements (`rust/ifcap-po-inquiry/SPEC.md:4100`) | yes | it is a record of what the source says and of what was verified about the tree, not a claim about Rust | VERIFIED |
| The committed expected outputs and the fixture world a wave ran on | yes, if `SC-1` passes with them present | they are derived by hand from the M source, and the rule that no Rust output becomes an expected value is what makes them reusable evidence; if `SC-1` fails with them present, they are dropped instead | VERIFIED |
| The recordings of the original | always | a recording is the team's evidence about the original; a rollback changes nothing about it, and deleting one would destroy the only thing a later attempt can be compared against | VERIFIED |
| The wave's Rust commit and every line it added | no | that is the revert unit | VERIFIED |
| The wave's acceptance record | no | the acceptance it recorded is void with the code it accepted; the log entry that says so survives instead | INFERRED |

### 5.4 Who decides, and when the window closes

The decision to roll a wave back belongs to the customer's named reviewer — the same party `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05) names for the acceptance act, and the party `blueprint/plan/22-customer-responsibilities.md:84` names for it — on the engineering lead's recommendation, and it is taken when a criterion of artifact 08 fails after the wave's commit. The window closes when the wave's exit condition is met: at that point the Rust side answers for the classes the acceptance record covers, and a later defect is a defect to fix rather than a rollback to perform. A red or half-built tree is never left behind, which is the outcome the rule exists to secure.

### 5.5 The rule as it stands in this run

The rule above has never been exercised. `DG-00c` at `blueprint/plan/DEGRADATION-LOG.md:124` declares it and says why: the Increment 1 gate closed the increment before any Rust commit existed, so no criterion was ever in a position to fail, and there was nothing to revert. The crate's own state is the outcome the rule aims at — no path under `src/` or `tests/` differs from `3c2d715` — but it is reached without the rollback rather than by it, and a later run must not read the rule's presence in this artifact as evidence that it works.

## 6 The waves

### 6.1 What a wave is, and what it is not

A wave is the set of work-package families whose switch-overs are accepted together, with the options each family contributes to the switch-over and the options it keeps in M. It is **not** a phase: artifact 13 orders the porting work and `14-transformation-roadmap.md:92-108` turns that order into phases with durations, while a wave governs only when authority moves. The grouping follows artifact 13's step order so that no wave inverts a prerequisite — the wave boundary is drawn where artifact 13 already draws a dependency boundary — and a wave's position is therefore read from `blueprint/plan/13-implementation-sequencing.md:100-115` rather than chosen here.

Every wave therefore has two conditions, and both are checkable without judgement. Its **entry condition** is that the porting steps it covers have closed on artifact 08's criterion for each family (class A, B or C as `blueprint/plan/08-acceptance-criteria.md:149-153` defines them) and that a recording exists for every input class the wave's options will be asked to serve. Its **exit condition** is that every option in the wave the rule of section 4 can switch has its acceptance record written with no `MISMATCH` outstanding, and that every option it cannot switch is recorded as staying in M with its reason — its tier, the facility it needs, or an unrecorded class.

### 6.2 The five waves

The quantities are the `PACKAGE` rows of `blueprint/tools/plan/work.csv:621-638`, summed with the addition printed on each row. "Switchable" is the family's Tier 1 plus Tier 2 count, because those are the classes section 3 leaves with a route to authority in Rust; the Tier 3 count is what no wave moves.

| Wave | Families, by work package | Options in the wave | Of which the rule can switch | Steps of artifact 13 it follows | Entry condition | Exit condition | Tag |
|---|---|---:|---:|---|---|---|---|
| 1 — the 5% build | `WP-IFCAP-PRCH` (`blueprint/tools/plan/work.csv:630`) | `193` (`14` T1 + `58` T2 + `121` T3) | `72` = `14 + 58` | 1 to 5 (`blueprint/plan/13-implementation-sequencing.md:102-106`) | the four baseline statements hold on the tree, and nothing else: the request orders the increment's gate first | every Tier 1 option of the family that the rule can switch is accepted, and the increment's gate is resolved either way | VERIFIED |
| 2 — the foundations | `WP-IFCAP-PRCF` (`:628`), `WP-IFCAP-PRCS` (`:636`), `WP-IFCAP-PRCP` (`:634`) | `229` = `71 + 58 + 100` (`18`/`14`/`39` + `7`/`23`/`28` + `5`/`46`/`49`) | `113` = `18 + 14` + `7 + 23` + `5 + 46` | 6 to 8 (`:107-109`) | wave 1 exited, and the shared routines the three families reach are ported under artifact 13's clause 2 | each family's acceptance criteria met, its recorded classes accepted, and its `116` Tier 3 options = `39 + 28 + 49` recorded as staying in M | VERIFIED |
| 3 — the consumers and the mid-chain | `WP-IFCAP-PRCO` (`:633`), `WP-IFCAP-PRCB` (`:625`), `WP-IFCAP-PRCV` (`:638`), `WP-IFCAP-PRCE` (`:627`), `WP-IFCAP-PRCG` (`:629`), `WP-IFCAP-PRC5` (`:623`), `WP-IFCAP-PRCD` (`:626`) | `94` = `5 + 52 + 2 + 14 + 8 + 1 + 12` | `49` = `4 + 33 + 0 + 3 + 2 + 1 + 6` | 9 to 11 (`:110-112`) | waves 1 and 2 exited, and the deferrals artifact 13 lists at `:270-296` that this wave's callees retire are retired or bounded by a shim whose branches its cases exercise | the same test as wave 2, with its `45` Tier 3 options = `1 + 19 + 2 + 11 + 6 + 0 + 6` staying in M | VERIFIED |
| 4 — the sink and the self-contained families | `WP-IFCAP-PRCT` (`:637`), `WP-IFCAP-PRC1` (`:621`), `WP-IFCAP-PRC2` (`:622`), `WP-IFCAP-PRCR` (`:635`) | `14` = `10 + 2 + 1 + 1` | `6` = `3 + 2 + 0 + 1` | 12 and 13 (`:113-114`) | waves 1 and 2 exited: these four families call nothing that waves 1 to 3 do not already cover | the same test as wave 2, with its `8` Tier 3 options = `7 + 0 + 1 + 0` staying in M | VERIFIED |
| 5 — the options with no closure | `WP-IFCAP-PRCA` (`:624`), `WP-IFCAP-PRCM` (`:631`), `WP-IFCAP-PRCN` (`:632`) | `89` = `50 + 4 + 35` | `0`: every one of the `89` is Tier 0 | 14 (`:115`) | the customer's decision on whether those `89` options enter the build at all | the decision is recorded, with the reason, in `blueprint/plan/04-current-to-future-gap-analysis.md`'s verdict for each package; no switch-over is possible on this evidence | VERIFIED |
| **Total** | `18` families | **`619`** = `193 + 229 + 94 + 14 + 89` | **`240`** = `72 + 113 + 49 + 6 + 0` | `14` steps | — | — | VERIFIED |

The totals reconcile two ways and both are worth checking: `619` options and `240` switchable is the `TOTAL` row of `blueprint/tools/plan/work.csv:639` (`619` options, `678` closure routines, `52,594` lines) against the `55` Tier 1 and `185` Tier 2 rows of `blueprint/tools/plan/tiers.csv:621-622`, since `55 + 185 = 240`; and the `290` Tier 3 options the waves leave in M are the third `TIER` row at `blueprint/tools/plan/tiers.csv:623`, since `121 + 116 + 45 + 8 + 0 = 290`. No option falls in two waves and none is unassigned, which is the CSV's own `packages=18 unassigned=0` note at `:639`.

### 6.3 Wave 1, the 5% build, in detail

Wave 1 is one family and five items, and only the first of them is attempted in this run.

| Item | What it is | Standing on this tree | Tag |
|---|---|---|---|
| 1 | the Increment 1 gate: the file-442 `APCD` cross-reference, checked against `Packages/` before any code | `NOT STARTED`. The five checks at `blueprint/plan/DEGRADATION-LOG.md:143-147` return `0`, `0`, eight nodes at `:514835-514842` that are field 23's own self-nodes while node 23's piece 11 is 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` (`sed -n '514968p'`), `5` data lines with `0` `APCD`, and `PRCHPAT.m` alone naming the index at line `80`; the gate record is `DG-01` at `:137` and the increment's delivered form is the section at `rust/ifcap-po-inquiry/SPEC.md:4100` | VERIFIED |
| 2 | OPTION `1901`'s baseline, re-confirmed rather than built | in the tree and re-confirmed by the crate's own targets; its acceptance record is not written, so nothing has switched (`rust/ifcap-po-inquiry/REPORT.md:2698`) | VERIFIED |
| 3 | the increment's build, if the gate reverses: the fixture and the hand-derived expected outputs in one commit, the Rust changes in the next | not begun, and not schedulable while item 1 reads what it reads; `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` is the only route that changes it | NOT VERIFIED |
| 4 | the recording `DO-01` to `DO-03`, without which no delivery case can be compared | absent: `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173` records that no recording of OPTION `10270` exists, and its restore step fixes the procedure | NOT VERIFIED |
| 5 | the `12` remaining Tier 1 options of `WP-IFCAP-PRCH` — `14` in the family at `blueprint/tools/plan/work.csv:630` less the two reference options | not begun: item 5 waits on items 2, 3 and 4, as `blueprint/plan/13-implementation-sequencing.md:106` states | NOT VERIFIED |

Wave 1 therefore exits with nothing switched, which is a legitimate exit only in the sense that its exit condition is unmet and its state is recorded: item 1 is `NOT STARTED` on the request's own condition, and a wave that stopped there leaves the M system authoritative for every option in the family. The wave's `121` Tier 3 options were never candidates.

### 6.4 What no wave moves

Four things are outside every wave and are named so that no reader adds them later: the `290` Tier 3 options, permanently in M; the `89` Tier 0 options, which have no closure to port until a later run resolves one; the `185` Tier 2 options, which stay in M until the facility decision section 3 names; and the data, the hosting, the interface and the original routines of section 2, which no wave's exit condition can move.

## 7 What this strategy does not decide

- Where a ported option's code lives, and which module group holds a family: `blueprint/plan/01-target-state-architecture.md:75`. Section 1.3 cites the shared owners and adds none. — VERIFIED
- The order, the parallel streams and the critical path: `blueprint/plan/13-implementation-sequencing.md:100-115`, `:193-199`. Section 6 inherits the order and states no stream of its own. — VERIFIED
- The phases, the durations and the milestones: `14-transformation-roadmap.md` (P4-06) and `21-delivery-timeline.md` (P5-03), both as durations from start and never as dates. — VERIFIED
- The test procedure, who records and how a verdict is produced: `blueprint/plan/16-master-test-strategy.md` (P4-10), present at that path, its section 3 fixing who records the captures and its section 4 how a verdict is handled (`blueprint/plan/16-master-test-strategy.md:168`, `:185`). Section 4 adopts the crate's vocabulary rather than writing a procedure. — VERIFIED
- The act of acceptance itself, its review window and its remediation: `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05), present at that path, its section 2.1 stating the act, its section 5 fixing the review windows and its section 6 the remediation (`blueprint/plan/23-validation-and-acceptance-framework.md:145`, `:191`, `:212`). Section 4 states the rule; that artifact carries it out. — VERIFIED
- Effort, price and any contingency: `blueprint/plan/10-effort-estimation.md` (P4-04) and `blueprint/plan/24-pricing.md` (P5-06). No hour appears in this file. — VERIFIED
- Whether the Rust side ever answers a live session, which needs a data-access path the crate does not have: the open question above. Nothing in this file assumes it. — VERIFIED

### 7.1 The audit a reviewer applies

Six checks, each a command or an observation with a pass bar a reviewer applies without judgement.

| Check | How to check | Pass bar | Tag |
|---|---|---|---|
| The switch-over rule appears once | read section 4.1 and search the file for the rule's opening words, `Authority for an option moves` | one numbered list of five conditions, in section 4.1, and exactly two lines carrying the opening words: the rule itself and this audit row's quotation of them; every other mention of the rule in the file is a cross-reference to section 4 | VERIFIED |
| Data is stated to stay in FileMan globals, with no migration and no dual write | read section 2's first two rows | both rows present, each naming its consequence, and neither softening the exclusion at `blueprint/plan/19-defined-scope-of-delivery.md:130` | VERIFIED |
| Every wave has an entry condition, an exit condition and the options it moves | read section 6.2's table | five rows plus a total, each of the five with both conditions populated and its option count derived by an addition printed on the row | VERIFIED |
| The rollback names its revert unit, its proof, what survives and who decides | read section 5 | sections 5.1 to 5.4 present, and 5.5 records that the rule has never been exercised, with `DG-00c` | VERIFIED |
| No calendar date, no currency amount, no placeholder and no credential value | a search of this file for a calendar-date pattern, a currency symbol followed by a digit, the three placeholder strings `SC-12` forbids, and any value standing beside the word for a secret | no match for any of them; the paths, option IENs and dictionary keys this file names are locations and no value stands beside one | VERIFIED |
| The document checker grades it | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"` from the repository root, with an absolute root | exit `0`, and no `FAIL` row naming `blueprint/plan/15-migration-strategy.md`; the run rewrites `blueprint/tools/understand/check_docs-report.csv`, which travels in this artifact's commit | VERIFIED |

The three `DG` entries this artifact carries are `DG-00c` (the rollback rule, declared and never exercised), `DG-01` (the Increment 1 gate closing wave 1's first item) and `DG-03` (no recording of OPTION `10270`, so every delivery case is `NOT COMPARED`). Each is written in full only in `blueprint/plan/DEGRADATION-LOG.md`, and the ID map at `blueprint/plan/DEGRADATION-LOG.md:83` is the table that records this artifact as one of the places each is named.
