# 09 Engineering backlog (P4-02)

This is the engineering backlog of case BC-01: the epics, stories and tasks by which the IFCAP slice of the VistA export is ported to Rust, stated at the granularity a developer picks up. Its population is `blueprint/tools/plan/work.csv`'s, its order is [13 Implementation sequencing](13-implementation-sequencing.md) (P4-05)'s, its criteria are [08 Acceptance criteria](08-acceptance-criteria.md) (P4-09)'s and its findings are [08 Security and vulnerability assessment](../understand/08-security-and-vulnerability-assessment.md) (P2-04)'s: this artifact creates no fourth population, no second order, no third criterion and no new finding (CC-4). One epic exists per work package, `18` in all; one story exists per option the partition places, `619` in all; four stories carry the four security findings that fall in migrated code; and Increment 1 — OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` — is the first story, recorded in the state the request's own gate leaves it in rather than as a build in prospect. — VERIFIED

Two statements carry the whole delivery. The backlog is complete as a plan: every story names the option it ports, the branch to implement, the row of the committed measurement that holds its closure, the acceptance criterion that closes it, and the test that produces that criterion's evidence. And the backlog is not a schedule: it states no effort in hours, no price and no date, because [10 Effort estimation](10-effort-estimation.md) (P4-04), [24 Pricing](24-pricing.md) (P5-06) and [21 Delivery timeline](21-delivery-timeline.md) (P5-03) own those and read this file rather than restating it. — VERIFIED


## Purpose and scope

Three questions are answered here, each with one owner. What work exists, at a granularity someone can start on today: the `18` epics and their `623` stories, sections 1 and 5. In what order it is done: section 2, which follows artifact 13 rather than deciding an order of its own. And what proves each piece of it: the acceptance criterion each story names in artifact 08, never a status word (CC-2). — VERIFIED

The unit of account is the story: one option, one parity case, one acceptance criterion. A story holds tasks, and a task produces one artifact a reviewer can open — a contract row, a fixture, a capture, a ported branch, a passing case. An epic holds the stories of one work package. Nothing smaller than a task is described, because a task is the smallest unit that has a proof. — VERIFIED

A story exists for every option of the population, and the count is the check: `619` `OPTION` rows in `blueprint/tools/plan/work.csv`, `619` register rows below, `619` distinct IENs, and no option in two epics. The four security stories and Increment 1's special identifier are handled explicitly in sections 1.1 and 1.3 so that neither becomes a `620`th story nor a missing one. — VERIFIED

Out of scope, named so that no reader mistakes this file for something larger. It estimates no effort and prices nothing — artifact 10 and artifact 24 own those, and the tier contingencies live there. It fixes no order of its own: the epic sequence is artifact 13's step order, and within an epic the tier order is the cut artifact 13 already makes at step 5. It performs no acceptance and records no reviewer's decision: artifact 08 states each criterion's pass bar, [23 Validation and acceptance framework](23-validation-and-acceptance-framework.md) (P5-05) owns the recorded decision, and a story here names a criterion rather than meeting one. It designs no component: [01 Target state architecture](01-target-state-architecture.md) (P3-05) and [02 High-level design](02-high-level-design.md) (P3-06) own the design, and a task here says what to read and what to prove. And it carries no item from the four exclusions — no data migration, no hosting move, no new business capability or user interface, and no option outside the IFCAP population as a story (section 1.5). — VERIFIED

## Sources read

Every source below was read in this checkout while the artifact was written; a row's citation is the line or the row that supplied the figure beside it, and a source whose path carries no line is one this artifact cites by its own contract rather than by a line. — VERIFIED

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The work-package partition | `blueprint/tools/plan/work.csv` | the `18` `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638` and the `TOTAL` row at `:639`; the `619` `OPTION` rows and their CSV lines; the tier, closure and line-of-M cells every epic section quotes | VERIFIED |
| The tier classification | `blueprint/tools/plan/tiers.csv` | each option's tier, its exercised-closure routine list in the `evidence` cell, the marker citation in the `basis` cell that becomes each story's branch to implement, the `TIER` rows at `blueprint/tools/plan/tiers.csv:621-623` and the `TOTAL` row at `:636` | VERIFIED |
| The option register measurement | `blueprint/understand/data/options.csv` | each option's entry point, entry routine and entry tag; option `1901` at `blueprint/understand/data/options.csv:95` and option `10270` at `:838` | VERIFIED |
| The eligibility measurement | `blueprint/tools/plan/scope.csv` | the repository totals `S-01` and `S-02` at `blueprint/tools/plan/scope.csv:2-3` and the IFCAP slice `S-06` and `S-07` at `:7-8` | VERIFIED |
| The acceptance criteria | [08 Acceptance criteria](08-acceptance-criteria.md) | the Increment 1 criteria at `blueprint/plan/08-acceptance-criteria.md:100-105`, the three criterion classes at `:149-153`, the `18` work-package criteria at `:159-176`, and the statement at `:249` that this artifact carries the criterion each epic and story is accepted against, Increment 1's story carrying `AC-INC-1-05` | VERIFIED |
| The work breakdown | [11 Work breakdown structure](11-work-breakdown-structure.md) | the package table at `blueprint/plan/11-work-breakdown-structure.md:138-158`, the acceptance-criterion key at `:160`, and the section at `:222` that assigns this artifact one epic per work package and Increment 1 as its first story | VERIFIED |
| The implementation order | [13 Implementation sequencing](13-implementation-sequencing.md) | the three ordering clauses at `blueprint/plan/13-implementation-sequencing.md:78-82`, the `14` steps at `:100-115`, the group reasoning at `:91-92`, and the `19` deferral pairs at `:274-294` | VERIFIED |
| The dependency matrix | [12 Work dependency matrix](12-work-dependency-matrix.md) | the directional reading of a dependency at `blueprint/plan/12-work-dependency-matrix.md:55` and the `705` cross-package edges over `49` pairs at `:189`, which is what a boundary task's shim is bounded by | VERIFIED |
| The security findings | [08 Security and vulnerability assessment](../understand/08-security-and-vulnerability-assessment.md) | the `13` finding rows at `blueprint/understand/08-security-and-vulnerability-assessment.md:103-151` with their severities, CWEs, locations, remediations and proving tests, and the register at `:188-200` whose `in migrated code?` column names the four this artifact carries as stories, stated at `:202` | VERIFIED |
| The case's parity reference | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171`, the verdict table at `:175-202` and the degraded-mode rules at `:212-232`; the rule at `:75` that a criterion reads `NOT RUN` until its command has run | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137-158` with its restore step at `:158`, `DG-02` at `:160-171` and `DG-03` at `:173-184` | VERIFIED |
| The Step 3 ledger | `blueprint/plan/STATUS.md` | the `P4-02` row at `blueprint/plan/STATUS.md:78` and the `INC-1` row at `:102`, which are the two rows this commit settles | VERIFIED |
| The increment's option record | `Packages/Kernel/Globals/19+OPTION.zwr` | OPTION `10270` at `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`: type `R`, node 15 `K PRCHDELV`, node 20 `S PRCHDELV=1` and node 25 `EN3^PRCHRPT` | VERIFIED |
| The variant's screen and index | `Packages/IFCAP/Routines/PRCHRPT.m`, `Packages/IFCAP/Routines/PRCHPAT.m` | the `PRCHDELV` lookup screen at `Packages/IFCAP/Routines/PRCHRPT.m:11`, the screen it replaces at `:9`, the `APCD` index selection at `Packages/IFCAP/Routines/PRCHPAT.m:80` and the `EN3` tag it sits in at `:78` | VERIFIED |
| The file-442 dictionary | `Packages/VA FileMan/Globals/DD.zwr` | the `27` cross-reference definitions at `Packages/VA FileMan/Globals/DD.zwr:514205-514231`, none of them `APCD`, and the eight nodes at `:514835-514842` whose 0-node is a computed `CJ1` field | VERIFIED |
| The ported crate | `rust/ifcap-po-inquiry/src/inquiry.rs`, `src/golden.rs`, `src/store.rs`, `tests/equivalence.rs`, `REPORT.md` | the fixed session context at `rust/ifcap-po-inquiry/src/inquiry.rs:117`, the read-only entry point at `:156`, the context validator at `rust/ifcap-po-inquiry/src/golden.rs:516`, the fixture loader at `rust/ifcap-po-inquiry/src/store.rs:345`, the verdict vocabulary at `rust/ifcap-po-inquiry/tests/equivalence.rs:621`, and the corpus line at `rust/ifcap-po-inquiry/REPORT.md:2146` | VERIFIED |
| The document checker | `blueprint/tools/understand/check_docs.py` | the `32`-artifact and `2`-index totals at `blueprint/tools/understand/check_docs.py:262-263` and the seven checks whose result this file is graded by | VERIFIED |

## How produced

Every figure below is quoted from a committed measurement or counted while this file was written; nothing is estimated. The registers of section 5 were generated from the two CSVs by substitution, so a story row holds the CSV's own cells rather than a transcription of them, and every citation in this file was opened at its line before the file was committed. — VERIFIED

| Step | Method | Result | Tag |
|---|---|---|---|
| The epic population fixed | the `row_kind` column of `blueprint/tools/plan/work.csv` counted | `18` `PACKAGE` rows, `619` `OPTION` rows and one `TOTAL` row, and the `18` package `option_count` cells sum to `619` | VERIFIED |
| The epic-count rule applied | one epic written per `PACKAGE` row, keyed by the row's own `work_package_id` | `18` epics, no epic for a package that is not a row, and no `PACKAGE` row without an epic (section 6.1) | VERIFIED |
| The story population fixed | one story written per `OPTION` row, keyed by the row's own `option_ien` | `619` register rows over `619` distinct IENs, so no option is doubled and none is dropped (section 6.2) | VERIFIED |
| Each package's figures reconciled | the `OPTION` rows of each package counted by tier and compared with the package row's `option_count` and three tier cells | zero mismatches over the `18` packages: every package's option count is its own three tier cells summed, with no fourth class beside them | VERIFIED |
| Each story's citations resolved | every `Option record` and `Branch marker` cell and every `Closure row` cell in section 5 opened at its line | `619` option-record lines resolved in `Packages/Kernel/Globals/19+OPTION.zwr`, `615` branch-marker citations resolved to the routine file that carries each marker, and `619` `tiers.csv` rows resolved, with the four resolution stories carrying no marker because their entry routine is a file in no package directory | VERIFIED |
| The findings joined | the `in migrated code?` column of the artifact 08 register read | `4` findings in migrated code, each written as a story whose identifier is the finding's own (section 4), and `9` outside it, each attached to the story of the option it gates or recorded as unresolved (section 4.6) | VERIFIED |
| The criteria joined | every story's criterion name resolved against artifact 08 | `18` distinct `AC-WP-IFCAP-<family>` identifiers plus `AC-INC-1-05`, each present in artifact 08, and no story naming a criterion the artifact does not hold | VERIFIED |
| The order taken | the epic sequence read from artifact 13's `14` steps and the deferral table | `18` epics in `14` step positions, each epic appearing once, and the increment first (section 2.2) | VERIFIED |
| Prohibitions checked | searches of this file for the three placeholder strings, for a calendar-date pattern, for a currency amount and for a credential value | no placeholder string, no calendar date, no currency amount or term, and no credential value anywhere | VERIFIED |
| The document gate run | `python3 -B blueprint/tools/understand/check_docs.py` with an absolute repository root | exit `0`: checks 1 to 7 each `PASS`, `0` `FAIL` rows in `blueprint/tools/understand/check_docs-report.csv`, `6673` citations checked over the `33` documents that carry them, and every one of this file's own rows passing — its opening block, its `2307` citations, its Tag tables and every four-digit figure it carries (derivation: the run's summary lines and the `check_docs-report.csv` it writes) | VERIFIED |

## Assumptions

- The population is the `619` type `R` IFCAP options the tier classification covers, and not the wider `774` type `R` or `A` census, because artifact 13's steps and artifact 08's criteria are stated over that population and a story for an option outside it would have no criterion. — VERIFIED
- An epic is a work package and nothing else: it is not a release, a team or a sprint, so no epic carries a duration or an owner here, and the later artifacts that need those derive them from `work.csv`. — VERIFIED
- A story is an option, none excluded: `615` of the `619` are ported against a measured exercised closure, and the four `WP-IFCAP-PRCM` options, whose entry routine is a file in no package directory, are still work — the work of resolving the entry point — so dropping them would shrink the population below the partition's own count. — VERIFIED
- A task's proof is the criterion that closes its story, so a task never has a proof of its own beyond the criterion's pass bar; that is what keeps the backlog from inventing a second acceptance vocabulary (CC-2, CC-4). — VERIFIED
- A port story's case is `NOT COMPARED` until the team records the original on its own host: no recording exists for any option of the population except `1901`, and a case without a usable recording is never a pass (`blueprint/plan/CASE.md:202`). — VERIFIED
- Increment 1 is the first story and delivers no code on this tree: the request's gate closes it, `DG-01` is its entry, and its one live task is the gate record, delivered at `rust/ifcap-po-inquiry/SPEC.md:4100`. Nothing in this file describes it as built, sized or comparable. — VERIFIED
- The four security stories belong to `WP-IFCAP-PRCH` because that is the package whose port they gate first — it holds the only ported option and the harness, the store and the bridge that port stands on — and each epic's stories carry them as prerequisites rather than as members (section 2.3). — INFERRED
- The `18` epic identifiers are the work packages' own, and the four security stories carry the findings' own identifiers, because a second identifier for either would let two files drift apart; Increment 1's story keeps the ledger's `INC-1` for the same reason (section 1.1). — VERIFIED
- No reviewer is named and no story is marked accepted: nobody answers while the plan runs, so acceptance stays a separate act that artifact 08 section 5 and artifact 23 own. — VERIFIED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `PRCHPAT.m:80` were written for; the node-23 piece-11 field those routines screen on is present on this tree, as `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`. Until that cross-reference is supplied under `Packages/`, `INC-1`'s entry-condition task cannot hand over and every later task of that story stays `NOT STARTED`; `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158` is the only route that changes it. — NOT VERIFIED
- Whether a `Tier 2` option's FileMan facility can be reached from Rust at all, or is served in M for the whole coexistence period: the boundary task of section 1.4 records the choice per option, and the rule that retires a boundary is the switch-over rule [15 Migration strategy](15-migration-strategy.md) (P4-07) states in §4.1 at `blueprint/plan/15-migration-strategy.md:152-160`, where authority for an option moves from M to Rust only when one recorded, deliberate acceptance meets all five of the section's conditions and moves for nothing less. — VERIFIED
- Whether IFCAP's disposition under VA's iFAMS programme retires options before their stories land. It changes no story's shape — a retired option's story closes on the retirement decision — and it blocks no epic. — NOT VERIFIED
- Which option reaches the CLRS transmission path, which `SEC-04`, `SEC-08` and `SEC-09` sit on: artifact 08 records the gating option as `NOT VERIFIED`, so section 4.6 records the risk against the epic whose namespace carries the routines rather than against a story. — NOT VERIFIED

The four migrated-code findings are not an open question: [04 Current-to-future gap analysis](04-current-to-future-gap-analysis.md) (P3-04) records the retain, modify, add or retire verdict for each of `SEC-06`, `SEC-11`, `SEC-12` and `SEC-13` at `blueprint/plan/04-current-to-future-gap-analysis.md:381-384` — `modify` for `SEC-06` at `:382`, `SEC-11` at `:383` and `SEC-12` at `:384`, `retain` for `SEC-13` at `:385`, with the split stated at `:387` — so each security story's disposition is quoted from artifact 04 rather than declared here. — VERIFIED

## 1 The backlog's units, its rules and its task templates

Three units and five templates are enough to describe the whole of the work, and both counts are fixed here once so that no epic has to restate them. — VERIFIED

### 1.1 Three units and their identifiers

| Unit | Identifier | What fixes it | An example |
|---|---|---|---|
| Epic | the work package's own identifier, `WP-IFCAP-<family>` | the `PACKAGE` row of `blueprint/tools/plan/work.csv` | `WP-IFCAP-PRCH` |
| Story | `ST-<family>-<IEN>`, the option's IEN inside the identifier | the `OPTION` row of `blueprint/tools/plan/work.csv` for that IEN | `ST-PRCH-1901` |
| Increment 1's story | `INC-1` | the ledger's row at `blueprint/plan/STATUS.md:102` and `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137` | `INC-1` |
| Security story | the finding's own identifier, `SEC-NN` | the register at `blueprint/understand/08-security-and-vulnerability-assessment.md:188-200` | `SEC-12` |
| Task | `<story>-T<letter>` | the template in section 1.4 that the story's tier selects | `ST-PRCH-1901-Td` |

Three of those choices are deliberate and each replaces a second identifier that would otherwise exist. The epic carries the work package's identifier rather than its own, because the criterion that closes an epic is keyed by the work package (`blueprint/plan/08-acceptance-criteria.md:159-176`) and two identifiers would let the criterion and the epic drift. The security stories carry the finding's identifier rather than a `ST-` one, because artifact 08 states that an identifier which moved would break the join it makes with artifacts 04 and 09 (`blueprint/understand/08-security-and-vulnerability-assessment.md:184`). And Increment 1's story is `INC-1` and not `ST-PRCH-10270`: the ledger and the log already name it that way, so its register row in section 5.1 is labelled `INC-1` with IEN `10270`, and `ST-PRCH-10270` is deliberately not created — one story, one identifier in this file, and the two files that already name it agree with it. — VERIFIED

### 1.2 The epic-count rule: one epic per work package

One epic per `PACKAGE` row of `blueprint/tools/plan/work.csv` and no other epic: `18` rows at `blueprint/tools/plan/work.csv:621-638` give `18` epics, `WP-IFCAP-PRC1` through `WP-IFCAP-PRCV`, and section 6.1 checks the two sets against each other rather than against a list written here. — VERIFIED

The rule is artifact 11's and artifact 08's rather than this artifact's invention. `blueprint/plan/11-work-breakdown-structure.md:222` assigns this artifact one epic per work package and states that the first story is Increment 1; artifact 08 holds exactly one acceptance criterion per work package; and the partition is total — every one of the `619` options is in exactly one package. An epic per family, per tier or per increment would each break one of those three facts: a family is already a package, a tier divides an option's work across two epics and would count one routine's work twice, and an increment is a step of the order rather than a container of options. — VERIFIED

### 1.3 The story-count rule: one story per option

One story per `OPTION` row of `blueprint/tools/plan/work.csv`, keyed by the row's own IEN: `619` rows give `619` stories, one per option, and section 6.2 checks the IEN sets against each other. The story classes below are what that population decomposes into, and the class decides which task template the story takes. — VERIFIED

| Story class | Stories | Which `OPTION` row it is | Why a story and not a task |
|---|---|---|---|
| A ported option — tier `T1`, `T2` or `T3`, measured over its exercised closure | `615` | a row whose `basis` cell names the marker the tier was decided on and whose `evidence` cell lists the exercised closure | the option is one increment of work: one display or report, ported against its own recording, closed by its package's criterion |
| An option whose entry routine the export does not hold — the rule's `Tier 1` fallback | `4` | a row whose `basis` cell records that its entry routine is a file in no package directory, with a `0` closure and the verdict `NOT VERIFIED` | the option is work, but not a port: its first task resolves the entry point and records what it resolves to, and no case can be written until one exists |
| Increment 1 | counted once, inside the `615` (IEN `10270`, tier `T1`) | the `OPTION` row at `blueprint/tools/plan/work.csv:489` | it is a ported option like any other and is separated only by its identifier and by the gate that holds it |
| A migrated-code security finding | `4` | not an option at all: a row of the artifact 08 register whose `in migrated code?` cell reads `yes` | the finding is a code change with its own proving test, sequenced before the port it gates |

So the file holds `623` stories in all: `619` for the options, four of them on the resolution template, and `4` for the findings. Neither total is a target: the `619` is the partition's own count and the `4` is artifact 08's own count, and a change to either would be a change to a committed CSV or to a reviewed finding rather than an edit here. — VERIFIED

### 1.4 The five task templates

A story's tasks are its template's tasks with the story row's cells substituted for the template's placeholders. The template is what the task requires; the row is where a developer starts, because it carries the option's record, the branch marker and the row of the committed measurement that holds the closure. Each template below is stated once, and the five are the whole vocabulary: a story takes exactly one of them, by its tier or by its kind — the four stories on the resolution template taking it by their kind rather than by their tier, for the reason that template states. — VERIFIED

The templates carry no `Tag` column, because they prescribe work rather than assert a fact; the citations in them are among those verified in `How produced`. — VERIFIED

#### The `T1` template — a read-only roll-and-scroll option

Five tasks. Every `Tier 1` story whose closure was measured takes them, and so does `INC-1` once its gate opens; the four `Tier 1` stories on the resolution template are the exception, because a fallback tier carries no measured closure to port.

| Task | The work, and the technical note that makes it pickable-up | Read first | Proof |
|---|---|---|---|
| `Ta` — the contract | Derive every prompt, screen line and return value of the option's exercised path from the M, and write each as a numbered contract in the port rules' form so that the port cites a branch rather than reproducing one | the story's `Option record` cell, its `Branch marker` cell and its `Closure row` cell; `rust/ifcap-po-inquiry/SPEC.md:1051` | the contract row exists, names the branch it was derived from, and cites the routine line that carries it |
| `Tb` — the fixture | Build the data the option reads into a fixture world in world A's own form, loaded only through the store's loader, and write no global | `rust/ifcap-po-inquiry/src/store.rs:345`; `rust/ifcap-po-inquiry/SPEC.md:1303` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `Tc` — the recording | The team records the option's session on its own recording host under the capture conventions and commits the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235`; `blueprint/plan/CASE.md:146` | the capture's recorded context equals `STUB_CONTEXT` key by key and its digests verify |
| `Td` — the port | Implement the branch at the story's marker as cited ordinary Rust beside the ported display: the session under the fixed context, the store taken by reference, and no branch the case does not exercise | the story's `Branch marker` cell; `rust/ifcap-po-inquiry/src/inquiry.rs:117` and `:156` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `Te` — the proof | Run the equivalence target and read the criterion the story names | `rust/ifcap-po-inquiry/REPORT.md:2146`; the criterion's row in `blueprint/plan/08-acceptance-criteria.md:159-176` | the criterion's pass bar of artifact 08 section 2.2 holds for the story's package |

#### The `T2` template — an option reaching a FileMan template, a date prompt, a queue or a screen control

Six tasks: `Ta`, `Tb` and `Tc` of the `T1` template as they stand, then a boundary task before the port, then `Td` and `Te`. — VERIFIED

| Task | The work, and the technical note that makes it pickable-up | Read first | Proof |
|---|---|---|---|
| `Tb2` — the facility boundary | Decide, line group by line group, which lines of the option run in Rust and which stay a FileMan facility in M for the coexistence period, and record the decision against the option. The crate has no print or sort template, no `^%DT` prompt, no queue and no screen control, so a facility is served in M until the switch-over rule retires it | `blueprint/plan/13-implementation-sequencing.md:82`; `rust/ifcap-po-inquiry/SPEC.md:1266` | the boundary is stated per line group in the contract row, and the parity matrix row for the option names the same boundary |

#### The `T3` template — an option with a write path, an RPC or a background job

Six tasks: `Ta`, `Tb`, `Tc` and `Td` of the `T1` template, then a write-isolation proof before the closing proof, then `Te`. — VERIFIED

| Task | The work, and the technical note that makes it pickable-up | Read first | Proof |
|---|---|---|---|
| `Tb3` — write isolation | Prove the port does not become a second writer: the entry point takes the store by reference and returns the transcript and return value, no added line calls `std::fs`, `std::net` or `std::process`, and the write path stays in M for the whole coexistence period | `blueprint/plan/08-acceptance-criteria.md:151`; `rust/ifcap-po-inquiry/src/inquiry.rs:156` | artifact 08's class B pass bar holds, and the capture set's diff is empty |

#### The resolution template — an option whose entry routine is a file in no package directory

Two tasks, and no port task, because there is nothing on this tree to port. Four stories take it: OPTIONS `3094`, `3095`, `3096` and `3098`, whose entry routines `^PRCMDOC`, `^PRCMTR` and `^PRCMRD` no package in the export holds. The tier rule has three classes and no fourth, so each of the four takes the rule's `Tier 1` fallback, stated as a fallback rather than as a measurement: `blueprint/tools/plan/tiers.csv` publishes the cells it could measure, `0` closure routines and `0` lines of M, with the verdict `NOT VERIFIED`. — VERIFIED

| Task | The work, and the technical note that makes it pickable-up | Read first | Proof |
|---|---|---|---|
| `Ta` — resolve the entry point | Resolve the option's entry point from the register, record which package and routine it names and what that routine resolves to, and record the option's access marker as read-only or writing; an option whose entry routine is in no package directory cannot be ported and must not be claimed as ported | the story's `Branch marker` cell, whose text names the entry routine the export does not hold; `blueprint/plan/08-acceptance-criteria.md:153` | check 6 of the document checker holds no `FAIL` row for the option, and artifact 04 states it with its access marker |
| `Tb` — record the fallback | Record that no exercised closure was measured, that the `Tier 1` cell is the rule's fallback rather than a classification, that no parity case can be written for the option, and that it enters the build only when an entry point resolves from the source | the story's `Closure row` cell and its `Tag` cell | the record exists in the epic's section, and the story keeps its `NOT VERIFIED` verdict rather than claiming a closure |

#### The security template — a finding in migrated code

Three tasks, and every security story takes them. — VERIFIED

| Task | The work, and the technical note that makes it pickable-up | Read first | Proof |
|---|---|---|---|
| `Ta` — the finding | Read the finding row, its severity, its CWE, its location and the change it states, and record which artifact 04 verdict the story implements before touching code | the finding's row in `blueprint/understand/08-security-and-vulnerability-assessment.md:103-151` | the story cites the finding identifier unchanged and names its artifact 04 verdict |
| `Tb` — the change | Make the change the finding states, in the file it names, without altering a committed capture, a verdict or an expected value | the same row, and the file its location cell names | the change is confined to the file the finding names, and the byte-identical set of the case is untouched |
| `Tc` — the proving test | Add the test the finding states and make it pass, so that the finding is proved by a case rather than by a reading | the same row's proving-test clause | the test fails before the change and passes after it, and the run is recorded |

### 1.5 The six backlog hygiene rules

Each rule is checkable by a reader against this file, and section 6 states where each is checked. — VERIFIED

1. **No story without an acceptance criterion.** Every one of the `623` stories names a criterion that exists in artifact 08: one of the `18` `AC-WP-IFCAP-<family>` identifiers, or `AC-INC-1-05` for `INC-1`. A criterion is named, never restated, so the artifact that owns its pass bar stays the only copy of it (CC-4). — VERIFIED
2. **No task without a proof.** Every task's row in section 1.4 names what it produces and what proves it, and a task that cannot name a proof is not written. — VERIFIED
3. **No item from an excluded scope.** No story migrates data, moves a host, redesigns a screen or adds a capability; the four exclusions are artifact 19's, and section 7 states them as this file observes them. — VERIFIED
4. **No story outside the population.** Every `ST-` story resolves to an `OPTION` row of `work.csv`; an option outside the `619` enters the plan only as a row of another artifact, never as a story here. — VERIFIED
5. **No second identifier.** An epic, a story and a security story each carry the identifier a committed file already gave them, and nothing here invents a parallel namespace that could drift. — VERIFIED
6. **No effort, no price, no date.** A story's size is its package's quoted quantity, never an hours figure; the estimate is artifact 10's, the price artifact 24's and the timeline artifact 21's, and no calendar date or sprint appears anywhere in this file. — VERIFIED

## 2 The order of the stories

The order is not decided here. It is artifact 13's, applied to the stories artifact 11's partition already holds, and the three rules below are what applying it comes to. — VERIFIED

### 2.1 The three ordering rules

| Rule | The rule | Why it is the rule | Tag |
|---|---|---|---|
| `R1` — the increment heads the list | `INC-1` is the first story of the file and of its epic | the request orders the gate before any code and artifact 13 makes it step 1, and a backlog whose first row is not the only build item the request names would bury it | VERIFIED |
| `R2` — a migrated-code finding sits before the port it gates | each of the four security stories sits immediately before the first story whose port it gates, and its position is stated in section 2.3 | a finding is a hole in the code the port would otherwise be built on; putting it after the port would mean fixing the port twice, and artifact 08 states the same obligation at `blueprint/understand/08-security-and-vulnerability-assessment.md:202` | VERIFIED |
| `R3` — otherwise artifact 13's order, then the tier cut | epics follow artifact 13's step order, and within an epic the stories run tier by tier — `T1`, `T2`, `T3` — each tier in IEN order; the four resolution stories sit in the `T1` cut, because their tier is the rule's `Tier 1` fallback, and the three epics of step 14 keep `work.csv`'s IEN order because artifact 13 fixes no sequence inside that step (sections 2.4, 5.16 to 5.18) | artifact 13 orders packages and cuts `WP-IFCAP-PRCH` by option at step 5, where the `Tier 1` remainder follows the increment; the tier cut is that same cut applied to every package, and the IEN order is the population's own order in `work.csv` | VERIFIED |

`R3`'s second half needs one word of justification, because a package could be cut many other ways. The tier order is the order of increasing dependence on a facility the crate lacks: a `Tier 1` option needs only roll-and-scroll, which the ported display already provides; a `Tier 2` option needs a boundary decision; a `Tier 3` option needs a write path left in M. Porting in that order means each later story reuses what the earlier ones built, and it is the same reason artifact 13 places the `Tier 1` remainder of `WP-IFCAP-PRCH` at step 5 rather than interleaving the family's tiers. — INFERRED

### 2.2 The spine: eighteen epics in artifact 13's step order


| Step | Epic | Work package name | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | First story | Tag |
|---|---|---|---|---|---|---|---|---|---|---|
| `1 to 5` | `WP-IFCAP-PRCH` | IFCAP PRCH option family | `193` | `14` | `58` | `121` | `243` | `22944` | `INC-1` | VERIFIED |
| `6` | `WP-IFCAP-PRCF` | IFCAP PRCF option family | `71` | `18` | `14` | `39` | `138` | `9882` | `ST-PRCF-1840` | VERIFIED |
| `7` | `WP-IFCAP-PRCS` | IFCAP PRCS option family | `58` | `7` | `23` | `28` | `85` | `6916` | `ST-PRCS-1789` | VERIFIED |
| `8` | `WP-IFCAP-PRCP` | IFCAP PRCP option family | `100` | `5` | `46` | `49` | `208` | `14792` | `ST-PRCP-9446` | VERIFIED |
| `9` | `WP-IFCAP-PRCO` | IFCAP PRCO option family | `5` | `0` | `4` | `1` | `15` | `1654` | `ST-PRCO-9689` | VERIFIED |
| `9` | `WP-IFCAP-PRCB` | IFCAP PRCB option family | `52` | `5` | `28` | `19` | `56` | `3985` | `ST-PRCB-4390` | VERIFIED |
| `9` | `WP-IFCAP-PRCV` | IFCAP PRCV option family | `2` | `0` | `0` | `2` | `4` | `837` | `ST-PRCV-13346` | VERIFIED |
| `10` | `WP-IFCAP-PRCE` | IFCAP PRCE option family | `14` | `1` | `2` | `11` | `65` | `5109` | `ST-PRCE-7579` | VERIFIED |
| `11` | `WP-IFCAP-PRCG` | IFCAP PRCG option family | `8` | `1` | `1` | `6` | `17` | `1042` | `ST-PRCG-10098` | VERIFIED |
| `11` | `WP-IFCAP-PRC5` | IFCAP PRC5 option family | `1` | `1` | `0` | `0` | `1` | `211` | `ST-PRC5-14806` | VERIFIED |
| `11` | `WP-IFCAP-PRCD` | IFCAP PRCD option family | `12` | `1` | `5` | `6` | `11` | `895` | `ST-PRCD-9561` | VERIFIED |
| `12` | `WP-IFCAP-PRCT` | IFCAP PRCT option family | `10` | `2` | `1` | `7` | `11` | `340` | `ST-PRCT-5609` | VERIFIED |
| `13` | `WP-IFCAP-PRC1` | IFCAP PRC1 option family | `2` | `0` | `2` | `0` | `1` | `26` | `ST-PRC1-13767` | VERIFIED |
| `13` | `WP-IFCAP-PRC2` | IFCAP PRC2 option family | `1` | `0` | `0` | `1` | `1` | `118` | `ST-PRC2-15146` | VERIFIED |
| `13` | `WP-IFCAP-PRCR` | IFCAP PRCR option family | `1` | `0` | `1` | `0` | `3` | `193` | `ST-PRCR-9931` | VERIFIED |
| `14` | `WP-IFCAP-PRCA` | IFCAP PRCA option family | `50` | `11` | `22` | `17` | `74` | `12578` | `ST-PRCA-3618` | VERIFIED |
| `14` | `WP-IFCAP-PRCM` | IFCAP PRCM option family | `4` | `4` | `0` | `0` | `0` | `0` | `ST-PRCM-3094` | VERIFIED |
| `14` | `WP-IFCAP-PRCN` | IFCAP PRCN option family | `35` | `1` | `11` | `23` | `35` | `1722` | `ST-PRCN-9940` | VERIFIED |
| — | `TOTAL` | total of every work package | `619` | `71` | `218` | `330` | `787` | `66894` | `INC-1` | VERIFIED |

The table is `blueprint/tools/plan/work.csv:621-638` with the `TOTAL` row at `:639`, ordered by artifact 13's step instead of by package identifier, and every figure in it is the CSV's cell for that package. The three tier cells of a row sum to its `option_count` — the identity `blueprint/plan/11-work-breakdown-structure.md:136` states — so no option of a package sits outside the tiers. — VERIFIED

Three things about the spine a reader should carry into section 5. The `14` step positions hold `18` epics because four steps group three packages each — steps 9, 11, 13 and 14 — and a grouped step's packages are worked in parallel by one stream rather than in the order they are listed. `WP-IFCAP-PRCH` occupies steps 1 to 5 alone, because the 5% build is that package's work cut by option. And the last step's three epics measure their options' closures over the routine files of the package that owns each entry point rather than over `Packages/IFCAP/Routines`: `74` routines and `12,578` lines of M for `WP-IFCAP-PRCA`, `35` routines and `1,722` lines for `WP-IFCAP-PRCN`, and no closure at all for `WP-IFCAP-PRCM`, whose four options are the resolution stories (`blueprint/tools/plan/work.csv:624`, `:631` and `:632`). — INFERRED

### 2.3 Where the security stories sit

Rule `R2` puts each of the four before the first port it gates, and this is the position each one takes in the list. — VERIFIED

| Story | Severity | What it gates | Sits immediately before | Tag |
|---|---|---|---|---|
| `SEC-06` | medium | the display path of options `1901` and `10270`, and every later display that reuses its entry | `INC-1`'s build tasks, and the acceptance of `ST-PRCH-1901` — the port exists and the finding stands between it and acceptance | VERIFIED |
| `SEC-11` | medium | the recording and parity harness every ported option's evidence rests on | `INC-1`'s recording task, and then every story whose case is read through the capture reader | VERIFIED |
| `SEC-12` | low | the store, and therefore every ported option whose fixtures load through it | `INC-1`'s fixture task, and then the first port story of every epic | VERIFIED |
| `SEC-13` | low | the loopback bridge, the front end of every ported option's demonstration | `INC-1`'s demonstration, and then every demonstration that goes through the bridge | VERIFIED |

The section 4 block therefore stands between `INC-1`'s gate task and `INC-1`'s build tasks: the gate record is the first thing the file does, the four findings are the next thing it does, and every port story of every epic follows them. That is what `R2` means in practice, and it is why `INC-1`'s build tasks are numbered `T3` onwards in section 3.4 — the two tasks that come first are the gate record and the entry condition, and the four security stories occupy the ground between the entry condition and the build. — VERIFIED

### 2.4 What the order does not claim

- It does not claim to be a schedule. Two stories of one epic may run in parallel or not, and the only ordering fact stated here is which story precedes which. — VERIFIED
- It does not claim that a deferred edge is cheap. Artifact 13's `293` deferred edges are `41.6` percent of the cross-package weight, and the largest two are this file's first epic's (`blueprint/plan/13-implementation-sequencing.md:300`), so a `Tier 1` story of a family whose callees come later carries the largest shims in the slice. — INFERRED
- It does not claim that a shim is a port. A shim covers the branch a recorded case exercises and nothing else, so a story that uses one is closed on its own criterion while the callee's story is still ahead. — VERIFIED
- It does not claim that IEN order inside a tier is priority. It is the population's own order in `work.csv`, chosen because it is auditable; a customer who wants a different order inside a tier renumbers the stories rather than the evidence. — VERIFIED
- It does not claim that a register's row order is a work order inside the epic. Sections 5.16 to 5.18 keep `work.csv`'s IEN order, because artifact 13 places `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN` in one step with no sequence inside it; every other epic is cut by tier as rule `R3` states.

## 3 Increment 1 — story `INC-1`, OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`

### 3.1 The story, and the state the request's gate leaves it in

This is the first story of the file and the first of `WP-IFCAP-PRCH`, and it is the only build item the request names. Its option is OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`: type `R`, `K PRCHDELV` at node 15, `S PRCHDELV=1` at node 20 and `EN3^PRCHRPT` at node 25 (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`). With `PRCHDELV` set, the entry routine replaces its lookup screen with `$P($G(^(23)),U,11)="D"` where the purchase-order screen stands (`Packages/IFCAP/Routines/PRCHRPT.m:11`, against `:9`), and selects the `APCD` cross-reference instead of `C` inside the `EN3` tag (`Packages/IFCAP/Routines/PRCHPAT.m:80`, tag at `:78`). — VERIFIED

| What the story is | Value | Where it is fixed | Tag |
|---|---|---|---|
| The option | OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`, type `R` | `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` | VERIFIED |
| Where it sits in the partition | `WP-IFCAP-PRCH`, the `OPTION` row at `blueprint/tools/plan/work.csv:489` | that row | VERIFIED |
| Its tier and its closure | tier `T1`, `7` closure routines, `572` lines of M | `blueprint/tools/plan/tiers.csv:489`, whose `evidence` cell lists the seven routines | VERIFIED |
| The branch it changes | the lookup screen, selected when `PRCHDELV` is set, and the `APCD` index with it | `Packages/IFCAP/Routines/PRCHRPT.m:11` and `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |
| Its acceptance criterion | `AC-INC-1-05`, the gate's record, with `AC-INC-1-01` to `AC-INC-1-04` as its four measurements | `blueprint/plan/08-acceptance-criteria.md:100-105` | VERIFIED |
| Its state | `NOT STARTED`: the request's gate closes it on this tree | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137-158` | VERIFIED |
| Its recordings | none exist, so `DO-01` to `DO-03` would all be `NOT COMPARED` rather than `PASS` | `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173-184` | VERIFIED |
| Its size on this tree, stated once | zero lines of M newly covered, zero routines touched, `0` percent of IFCAP and of VistA | the empty diff over `Packages/` and `rust/ifcap-po-inquiry/src/`, against `blueprint/tools/plan/scope.csv:2-3` and `:7-8` | VERIFIED |

The gate is what makes the story's state a measurement rather than a judgement. Each row below is a command a reader can repeat at the base commit, and the five together are the condition the request sets: where the `APCD` definition is absent from `Packages/`, the run records the absence and writes no code. — VERIFIED

| Gate check | Command | Result on this tree | Tag |
|---|---|---|---|
| `APCD` among file 442's cross-references | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0`: the definitions at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` run AB, AC, AD, AE, AF, AG, AH, AI, AJ, AM, AM1, APC, B, C, D, E, F, G, H, I, J, K, L, M, MAPP, MCH and ST, and none of `APCD`, `APCS` or `APCP` is among them | VERIFIED |
| `APCD` in the new-style index export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The field at node 23 piece 11 | `grep '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` and `sed -n '514968p' "Packages/VA FileMan/Globals/DD.zwr"` | eight nodes, the first of them `^DD(442,23,0)="LAST DIGIT OF FISCAL YEAR^CJ1…"`, which are the self-nodes of the computed field `23` alone, while node 23 itself is a storage node shared by the file-442 fields whose 0-nodes name `^23;` and its piece 11 holds the field the screen tests, `442,48` `TYPE OF ORDER`, placed at `^23;11` by `^DD(442,48,0)` at `Packages/VA FileMan/Globals/DD.zwr:514968` and indexed by `APC` at `:514216`, whose MUMPS cross-reference keys on `$P($G(^PRC(442,DA,23)),U,11)` at `:514971` — so the screen has a piece to test | VERIFIED |
| `APCD` in the file-442 data | `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` against `wc -l` on the same file | `0` of `5` lines | VERIFIED |
| Where the name appears at all | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` alone, at `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |

Seven tasks belong to the story. `INC-1-T1` is the gate record and is the only task that can be done on this tree; `INC-1-T2` is the entry condition the restore step names; `INC-1-T3` to `INC-1-T7` are the build that follows the entry condition and that no part of this tree reaches. The order matters: a later task cannot start while a `NOT STARTED` one stands before it, which is the ladder's rule that a gap is declared rather than filled (`blueprint/plan/CASE.md:212-232`). — VERIFIED

### 3.2 `INC-1-T1` — the gate record

The story's only live task, and the increment's delivered form on this tree: the "Delivery order variant" section of `rust/ifcap-po-inquiry/SPEC.md`. — VERIFIED

| Task | The work, and its technical note | Read first | Proof |
|---|---|---|---|
| `INC-1-T1` — the gate record | Write the section that states the five gate results above, marks the increment `NOT STARTED` with the absent file-442 `APCD` cross-reference named as the cause and the node-23 piece-11 field cited from the source as 442,48 `TYPE OF ORDER`, the field the screen reads being present at `Packages/VA FileMan/Globals/DD.zwr:514968`, gives the increment's size as zero lines of M and zero routines touched, and says that it supersedes the `10270` rejection at `rust/ifcap-po-inquiry/SPEC.md:53` for this increment only. The section cites the source, not this artifact: a citation to a plan does not put the definition in the tree | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137-158`; the four measurements at `blueprint/plan/08-acceptance-criteria.md:100-105`; the `10270` rejection row at `rust/ifcap-po-inquiry/SPEC.md:53` | `AC-INC-1-05` holds: the section exists, carries `NOT STARTED`, `APCD` and a zero-size statement, and the `AC-INC-1-01` to `AC-INC-1-04` measurements are quoted in it |

The criterion is met at its own pass bar: the section is the destination `DG-01` assigns and it holds the gate record at `rust/ifcap-po-inquiry/SPEC.md:4100`, carrying the gate results at `rust/ifcap-po-inquiry/SPEC.md:4123-4128`, the increment marked `NOT STARTED` with the absent file-442 `APCD` cross-reference named as its cause and the node-23 piece-11 field cited from the source as 442,48 `TYPE OF ORDER`, the field the screen reads being present at `Packages/VA FileMan/Globals/DD.zwr:514968`, and the increment's size as the measured zero at `:4160-4167`. `INC-1-T1` is therefore delivered and `AC-INC-1-05` is met (`blueprint/plan/08-acceptance-criteria.md:104`); the section, not this artifact, is the source a reader cites, and `blueprint/plan/STATUS.md:102` keeps the increment itself `NOT STARTED`, which the gate leaves in place. — VERIFIED

### 3.3 `INC-1-T2` — the entry condition

The task that decides whether the story ever becomes a build, and the reason the story is honest about its state: nothing after it can start until it hands over. — VERIFIED

| Task | The work, and its technical note | Read first | Proof |
|---|---|---|---|
| `INC-1-T2` — the entry condition | Obtain the file-442 `APCD` cross-reference at the patch level the routines expect, add it under `Packages/`, re-run the five gate commands of section 3.1, and record the outcome in `DG-01` — the node-23 piece-11 field the screen reads needs no procurement, because this tree already holds it as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`. The two routines were written for a patch level this export does not carry, so supplying a definition from another patch level and calling it parity would invent the very thing the gate refuses; the evidence that a supplied definition is the right one is the routine's own expected shape, not a transcription of a recording | `DG-01`'s restore step at `blueprint/plan/DEGRADATION-LOG.md:158`; the cross-reference list at `Packages/VA FileMan/Globals/DD.zwr:514205-514231`; the field definition at `Packages/VA FileMan/Globals/DD.zwr:514968`, whose neighbours at `Packages/VA FileMan/Globals/DD.zwr:514835-514842` are field 23's own self-nodes rather than the piece-11 field | the five gate commands reverse — the `APCD` count on file 442 becomes `1`, the field at node 23 piece 11 being present already at `Packages/VA FileMan/Globals/DD.zwr:514968` — and `DG-01` is closed in the same commit that adds the definition |

If the gate does not reverse, the story stays `NOT STARTED`, the log entry stands, and `INC-1-T3` onwards are not attempted. That is the ladder's `L3` level applied to a build rather than to a document, and it is what keeps the increment's size a measured zero rather than a projection (`blueprint/plan/CASE.md:75`). — VERIFIED

### 3.4 `INC-1-T3` to `INC-1-T7` — the build that follows the entry condition

None of these five tasks exists on this tree, and each is stated so that a later run inherits the sequence and the evidence discipline rather than re-deriving them. Every criterion they point at is `NOT RUN`: `SC-2` to `SC-8` for the delivery contracts (`blueprint/plan/08-acceptance-criteria.md:189-195`). — VERIFIED

| Task | The work, and its technical note | Read first | Proof |
|---|---|---|---|
| `INC-1-T3` — fixture world C | Build world C as world A plus one delivery fixture, with its `APCD` nodes built as the cross-reference definition prescribes, loaded only through the store's loader; world A's node count is unchanged after world C loads | `rust/ifcap-po-inquiry/src/store.rs:345`; `rust/ifcap-po-inquiry/SPEC.md:1303` | `SC-5`'s pass bar: a missing fixture, a malformed one and a valid one each behave as stated, and world A's count is unchanged |
| `INC-1-T4` — the expected outputs | Derive the `DO-01` to `DO-03` transcripts and return values by hand from `PRCHRPT.m`, `PRCHPAT.m` and the display's own routines, and commit them before any Rust: a recording is evidence about the original and never a specification for Rust | `blueprint/plan/CASE.md:171-202`; `Packages/IFCAP/Routines/PRCHRPT.m:11` | `SC-2` and `SC-3`'s byte-equal comparison, and no expected value contains a byte a Rust run produced |
| `INC-1-T5` — the fail-closed reader | Add a `delivery/` reader to the capture reader, add-only, following the contract the existing reader states: a missing folder, a missing input, a transcript without metadata, an unknown key, a missing digest file, a disagreeing digest or two runs that disagree are each an error and never a pass | `rust/ifcap-po-inquiry/src/golden.rs:2145-2152` | `SC-6`'s pass bar: every listed failure returns an error and none returns `PASS`; with no recordings all three cases read `NOT COMPARED` |
| `INC-1-T6` — `inquire_delivery` | Implement the variant as cited ordinary Rust: the screen `$P($G(^(23)),U,11)="D"` and the `APCD` index, parameterising the existing flow's screen and index rather than adding a second flow, with the session under the fixed context and the store by reference | `rust/ifcap-po-inquiry/src/inquiry.rs:715-716`, where the index is currently hardcoded and the variant exists only as a comment; `blueprint/plan/CASE.md:171-202` | `SC-7`'s pass bar: `cargo test --offline --locked --test delivery` compiles and passes, reaching the entry point only through the public interface |
| `INC-1-T7` — the cases and the report | Add the three cases to the equivalence target as part 4 of the report, leaving parts 1 to 3 in their format, and let the verdicts be `NOT COMPARED` until recordings exist | `blueprint/plan/CASE.md:175-202`; `rust/ifcap-po-inquiry/REPORT.md:2146` | `SC-8`'s pass bar: both runs pass alone, part 4 lists `DO-01` to `DO-03` as `NOT COMPARED`, and parts 1 to 3 are unchanged |

### 3.5 What this story does not claim

- It does not claim the option is buildable today. No task beyond `INC-1-T1` can be attempted, and `INC-1-T2` is the condition that would change that. — VERIFIED
- It does not size the increment in hours. Its option, its closure and its lines are quoted above; its own effort is inside `WP-IFCAP-PRCH`'s quantity and is not separable from the family's, which is the second calibration point `DG-02` records the absence of (`blueprint/plan/DEGRADATION-LOG.md:160-171`). — NOT VERIFIED
- It does not claim parity for anything. With no recording of the variant, every delivery case is `NOT COMPARED`, and `DG-03` states why. — NOT VERIFIED
- It does not treat the gate as a failure. The gate is the request's own condition met before any code existed, which is the cheapest possible outcome for a missing definition, and the record is the increment's delivered form rather than a degraded port (`blueprint/plan/CASE.md:212-232`). — VERIFIED

## 4 The four migrated-code security stories

### 4.1 The population, its work package and its rule

Artifact 08 names `13` findings and states that four of them fall in migrated code: `SEC-06`, `SEC-11`, `SEC-12` and `SEC-13` (`blueprint/understand/08-security-and-vulnerability-assessment.md:202`). Each becomes a story here, because each is a code change with its own proving test rather than a note attached to somebody else's work. — VERIFIED

All four belong to `WP-IFCAP-PRCH`, and the assignment is by the port rather than by the file: that package holds the only ported option, the parity harness every port's evidence rests on, the store every fixture loads through and the bridge every demonstration goes through, so it is the package whose work each finding gates first. Every other epic's stories carry them as prerequisites rather than repeating them, and section 2.3 states where they sit. — VERIFIED

Two rules bind all four. `R2` puts each before the first port it gates. And none of them edits code in this run: a story that changes a file the current case freezes — `src/store.rs` and `src/bridge.rs` are both in the byte-identical set of the case — is a build task for the run that implements it, and this planning run writes no Rust at all. What this file adds is the work item, its change, its test and its position; the change itself is the build's. — VERIFIED

| Story | Severity | CWE | The change, in one line | The proving test, in one line | Its artifact 04 verdict | Tag |
|---|---|---|---|---|---|---|
| `SEC-06` | medium | CWE-862 | an authorisation guard over the display path, so a session that lacks the display key is refused rather than rendered | call the boundary with a principal lacking the key and expect a typed refusal rather than a transcript | `modify` (`blueprint/plan/04-current-to-future-gap-analysis.md:381`) | VERIFIED |
| `SEC-11` | medium | CWE-345 | the capture set's digests pinned outside the folder that holds them, so a capture and its digest file cannot be edited together and still pass | rewrite a capture and its digest file together and expect the refusal | `modify` (`blueprint/plan/04-current-to-future-gap-analysis.md:382`) | VERIFIED |
| `SEC-12` | low | CWE-754 | a pre-session check that the store holds the global roots the display reads, refusing the session before any prompt when one is absent | load a fixture with the order global removed and expect a typed store error before the first prompt | `modify` (`blueprint/plan/04-current-to-future-gap-analysis.md:383`) | VERIFIED |
| `SEC-13` | low | CWE-306 | the bridge's literal loopback bind and its `Host` and `Origin` refusals kept under test, so a proxy in front of it fails loudly | send a forged `Host` and a foreign `Origin` and expect both refusals | `retain` (`blueprint/plan/04-current-to-future-gap-analysis.md:384`) | VERIFIED |

The verdict column quotes [04 Current-to-future gap analysis](04-current-to-future-gap-analysis.md) (P3-04), which owns the retain, modify, add or retire verdict for each finding and records the four at `blueprint/plan/04-current-to-future-gap-analysis.md:381-384` — three `modify` and one `retain`, with the split stated at `:386`. The column read `NOT VERIFIED` when this file was written, because that artifact had not landed at its commit and the verdict was its to record; it has landed, so each cell above carries the verdict and the line that holds it. Each story below states the change the finding requires and the test that proves it, and the verdict alters neither. — VERIFIED

### 4.2 `SEC-06` — the ported display path requires no key and runs under one fixed identity

The finding: field 3 of the OPTION file is the lock, "The name of the key required of the user to access this option" (`Packages/VA FileMan/Globals/DD.zwr:56539`), and both display options leave it empty (`Packages/Kernel/Globals/19+OPTION.zwr:14687` and `:81148`); neither the entry at `Packages/IFCAP/Routines/PRCHRPT.m:70` nor the lookup at `Packages/IFCAP/Routines/PRCHPAT.m:80` tests a key, so the display authorises nobody, and the port reproduces that faithfully by running every session as the fixed context at `rust/ifcap-po-inquiry/src/inquiry.rs:117` (`blueprint/understand/08-security-and-vulnerability-assessment.md:122`). — VERIFIED

| Task | The work, and its technical note | Read first | Proof |
|---|---|---|---|
| `SEC-06-Ta` — the finding and its conflict | Read the finding, then read it against CC-1: no caller supplies an identity at any layer, because the identity is a recorded input to the port and `golden::validate_context` rejects a capture whose recorded context differs key by key. A principal handed into the session would make the five captures and the `231` corpus cases unusable, so the guard the finding asks for cannot be built inside the session model | `blueprint/understand/08-security-and-vulnerability-assessment.md:122`; `rust/ifcap-po-inquiry/src/golden.rs:516` | the story records which of the two constraints the artifact 04 verdict honours, and no capture is invalidated by the chosen shape |
| `SEC-06-Tb` — the change | Add the guard where a session is asked for rather than where it runs: a checked principal decides whether a session is created, and the session itself still runs under the fixed context, so the transcript of an authorised session is the transcript the captures hold | the finding's remediation cell at `blueprint/understand/08-security-and-vulnerability-assessment.md:122`; the session request path at `rust/ifcap-po-inquiry/src/bridge.rs:842` | the guard is additive, the fixed context is unchanged, and the byte-identical capture set is untouched |
| `SEC-06-Tc` — the proving test | Call the boundary with a principal that lacks the display key and expect a typed refusal rather than a transcript; call it with a principal that holds the key and expect the transcript the captures hold | the same row's proving-test clause | the refusal test fails before the change and passes after it, and the authorised case still reports `MATCH` |

This story sits before `INC-1`'s build tasks and before the acceptance of `ST-PRCH-1901`, because it is the one finding that touches the display both options share and because the ported display is the front of every later display story. Its criterion is `AC-WP-IFCAP-PRCH`. — VERIFIED on the disposition: `modify` (`blueprint/plan/04-current-to-future-gap-analysis.md:381`). — VERIFIED

### 4.3 `SEC-11` — the capture set is its own trust root and supplies a child process's arguments

The finding: each capture file is verified against the digest file held in the same folder, and the recorded start arguments that become the arguments of a live child are read from that same capture, so a capture and its digest file edited together pass every check (`rust/ifcap-po-inquiry/src/golden.rs:1551` and `:1467`, handed to the child at `rust/ifcap-po-inquiry/src/bridge.rs:2044`; `blueprint/understand/08-security-and-vulnerability-assessment.md:142`). — VERIFIED

| Task | The work, and its technical note | Read first | Proof |
|---|---|---|---|
| `SEC-11-Ta` — the finding | Read the finding and the reader's fail-closed contract: the reader is the only place a capture is opened, so the change lands there or in a manifest the reader consults, and nowhere else | `blueprint/understand/08-security-and-vulnerability-assessment.md:142`; `rust/ifcap-po-inquiry/src/golden.rs:2145-2152` | the change is confined to the reader and to a manifest the suite holds |
| `SEC-11-Tb` — the change | Pin the digests of the committed captures in a constant the suite holds, or verify a manifest kept outside the capture folder, and refuse a set whose digests disagree with it; the child's arguments then come from a source the capture cannot rewrite | the finding's remediation cell | no committed capture and no committed digest file is edited by the change |
| `SEC-11-Tc` — the proving test | Rewrite a capture and its digest file together, in a copy outside the repository, and expect the refusal; then leave the committed set as it stands and expect the ordinary run to pass | the same row's proving-test clause | the refusal test fails before the change and passes after it, and the `231` corpus cases and five captures keep their verdicts |

This story sits before `INC-1`'s recording task and before any story whose case is read through the capture reader, because it decides whether the evidence those stories rest on can be tampered with. Its criterion is `AC-WP-IFCAP-PRCH`. — VERIFIED on the disposition: `modify` (`blueprint/plan/04-current-to-future-gap-analysis.md:382`). — VERIFIED

### 4.4 `SEC-12` — an absent node reads as an empty string, so an incomplete store renders a blank display

The finding: the store returns the empty string for a node it does not hold, which is the original's own `$G` semantics reproduced faithfully, so a fixture missing a whole global renders blank fields instead of refusing, and the only completeness check a fixture carries is its node count (`rust/ifcap-po-inquiry/src/store.rs:236`; `blueprint/understand/08-security-and-vulnerability-assessment.md:143`). — VERIFIED

| Task | The work, and its technical note | Read first | Proof |
|---|---|---|---|
| `SEC-12-Ta` — the finding | Read the finding and the store's read contract, and note which roots a display reads before its first prompt: the change adds a session-time precondition and must not change the per-node empty-string behaviour, which the parity cases depend on | `blueprint/understand/08-security-and-vulnerability-assessment.md:143`; `rust/ifcap-po-inquiry/src/store.rs:236` | the list of roots the display reads is written down, and the per-node behaviour is unchanged |
| `SEC-12-Tb` — the change | Add a pre-session check that the store holds the global roots the display reads and refuse the session with a typed store error when one is absent | the finding's remediation cell | the check runs before the first prompt, and a complete fixture passes it unchanged |
| `SEC-12-Tc` — the proving test | Load a fixture with the order global removed and expect a typed store error before any prompt; then load world A and world B and expect their verdicts unchanged | the same row's proving-test clause | the refusal test fails before the change and passes after it, and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |

This story sits before `INC-1`'s fixture task and before the first port story of every epic, because every ported option's fixture loads through the store it hardens. Its criterion is `AC-WP-IFCAP-PRCH`. — VERIFIED on the disposition: `modify` (`blueprint/plan/04-current-to-future-gap-analysis.md:383`). — VERIFIED

### 4.5 `SEC-13` — the bridge has no authentication, by design

The finding: the server answers a session for any client that reaches its socket and relies on the socket being loopback, on refusing a non-loopback `Host` and a foreign `Origin`, so the design holds only while the bind stays a literal loopback address (`rust/ifcap-po-inquiry/src/bridge.rs:18`, with the refusals at `:842` and `:877`; `blueprint/understand/08-security-and-vulnerability-assessment.md:151`). — VERIFIED

| Task | The work, and its technical note | Read first | Proof |
|---|---|---|---|
| `SEC-13-Ta` — the finding | Read the finding and the bridge's own contract, which states the design rather than leaving it accidental; the change keeps the design and pins it, so that a proxy in front of the bridge fails loudly rather than silently exposing it | `blueprint/understand/08-security-and-vulnerability-assessment.md:151`; `rust/ifcap-po-inquiry/src/bridge.rs:842` | the design statement and the code are read together, and no new network surface is added |
| `SEC-13-Tb` — the change | Keep the bind on a literal loopback address and keep the `Host` and `Origin` refusals under test, so that a deployment which fronts the bridge breaks a test rather than passing quietly | the finding's remediation cell | the bind constant and both refusals are covered by tests that name them |
| `SEC-13-Tc` — the proving test | Send a forged `Host` and a foreign `Origin` and expect both refusals, and assert the bind address is the literal loopback constant | the same row's proving-test clause | both tests fail if either refusal is removed, and the existing bridge tests still pass |

This story sits before `INC-1`'s demonstration and before every demonstration that goes through the bridge. Its criterion is `AC-WP-IFCAP-PRCH`. — VERIFIED on the disposition: `retain` (`blueprint/plan/04-current-to-future-gap-analysis.md:384`). — VERIFIED

### 4.6 The nine findings outside migrated code

Artifact 08's other nine findings are not migrated code, and none becomes a story of its own. Each still names the option that would bring it into a port, so each attaches to that option's story as an inherited-risk task, and the two whose gating option artifact 08 could not resolve attach to the epic instead. — VERIFIED

| Finding | Severity | The option or path it gates | Where it attaches in this file | Tag |
|---|---|---|---|---|
| `SEC-01` | high | OPTION `5620` `PRCT PRINT LABELS` (`blueprint/understand/data/closures.csv:349`) | the task `ST-PRCT-5620-Tg`, in the `WP-IFCAP-PRCT` epic | VERIFIED |
| `SEC-02` | medium | OPTION `5620`, as `SEC-01` | the same task | VERIFIED |
| `SEC-03` | low | OPTION `5620`, as `SEC-01` | the same task | VERIFIED |
| `SEC-04` | high | the CLRS transmission path in `PRCHLO4` and `PRCHLO4A`; the gating option is `NOT VERIFIED` | the epic note of `WP-IFCAP-PRCH`, section 5.1 | INFERRED |
| `SEC-05` | medium | OPTION `14826` `PRCHITEM_BULK_LOAD_VIA_HFS` (`blueprint/understand/data/closures.csv:824`) | the task `ST-PRCH-14826-Tg`, in the `WP-IFCAP-PRCH` epic | VERIFIED |
| `SEC-07` | low | the vendor-edit path that tests the key at `Packages/IFCAP/Routines/PRCFQ1.m:38`; the gating option is `NOT VERIFIED` | the epic note of `WP-IFCAP-PRCF`, section 5.2 | INFERRED |
| `SEC-08` | medium | the CLRS transmission path, as `SEC-04` | the epic note of `WP-IFCAP-PRCH`, section 5.1 | INFERRED |
| `SEC-09` | high | the CLRS transmission path, as `SEC-04` | the epic note of `WP-IFCAP-PRCH`, section 5.1 | INFERRED |
| `SEC-10` | medium | OPTION `13173` `PRCPLO CLO SYSTEM PARAM` (`blueprint/understand/data/closures.csv:796`) | the task `ST-PRCP-13173-Tg`, in the `WP-IFCAP-PRCP` epic | VERIFIED |

An inherited-risk task has one shape, and it is a task rather than a story because the finding's remedy belongs to the code being ported rather than to the harness: before the story's port task, the developer reads the finding, records in the option's contract whether the port keeps the original's behaviour or refuses the branch, and states which — and the record is the proof. On `ST-PRCT-5620` that task is the heaviest in the file, because `SEC-01` makes a stored value a command line and `SEC-02` makes a stored field choose the label: the two together mean the option's dispatch has to become a match on a closed set before any of its display is ported, or the port inherits a code-injection path into Rust. — VERIFIED


## 5 The epics

One section per `PACKAGE` row, in the order section 2.2 states, and within each section one register row per `OPTION` row of that package. A register row carries the story's identifier, the option's IEN and name, its tier, the line of `Packages/Kernel/Globals/19+OPTION.zwr` that holds its record, the routine line the tier was decided on and therefore the branch the port starts from, and the line of `blueprint/tools/plan/tiers.csv` whose `evidence` cell lists the option's exercised closure — which is the routines-to-read of the `T1`, `T2` and `T3` templates. Every cell is that row's own value; nothing in a register is recomputed. — VERIFIED

The `Tag` column is `blueprint/tools/plan/tiers.csv`'s own `verdict` cell for the option: `VERIFIED` for `608` of the `619`, and `NOT VERIFIED` for eleven whose basis records something the classifier could not measure. Six of the eleven are the stories for OPTIONS `1770`, `4315`, `9568`, `9569`, `10234` and `10241`, all on the `T3` template, whose basis records an entry the classifier could not resolve (`EN106^PRCHNPO7`, a dynamic call), so their closure is a bound rather than a measurement; their first task resolves the dynamic entry before the contract is written, because a closure that is a bound cannot serve as the routines-to-read of a port. OPTION `12659` is the seventh, a `T1` option whose exercised closure holds an unresolvable entry (`STARTCR^RCXFMSCR`), so its `W !` marker decides a tier the whole closure cannot confirm. The remaining four are the resolution stories of section 5.17, whose entry routines are files in no package directory: their `Tier 1` cell is the rule's fallback and their `Branch marker` cell records that no marker could be measured. Every `Branch marker` cell is drawn from the row's own `basis` cell in `blueprint/tools/plan/tiers.csv`; the four resolution stories are the only rows with no marker to quote. — VERIFIED

### 5.1 `WP-IFCAP-PRCH` — IFCAP PRCH option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCH` | `193` | `14` | `58` | `121` | `243` | `22944` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:630`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at steps 1 to 5. — VERIFIED

- This is the epic the 5% build rests on: `193` of the `619` options, `243` closure routines and `22,944` lines of M, and the only package holding a ported option. Its first five story positions are artifact 13's steps 1 to 5 — `10270`, then `1901`, then the `Tier 1` remainder — so the epic opens with the two options whose evidence the whole plan's parity claim stands on. — VERIFIED
- The `14` `Tier 1` options are the family's roll-and-scroll display paths and carry no facility the crate lacks; the `58` `Tier 2` options reach a FileMan template, a `^%DT` prompt, a queue or a screen control and carry the boundary task; the `121` `Tier 3` options carry a write path that stays in M for the whole coexistence period. — VERIFIED
- Two findings attach here beyond the four in section 4: `SEC-05` gates OPTION `14826`, whose story carries it, and `SEC-04`, `SEC-08` and `SEC-09` sit on the CLRS transmission path in `PRCHLO4` and `PRCHLO4A`, whose gating option artifact 08 could not resolve and which no option's exercised closure reaches. — VERIFIED
- The epic's deferred edges are the largest in the slice — `146` into `WP-IFCAP-PRCF`, `57` into `WP-IFCAP-PRCS`, `21` into `WP-IFCAP-PRCP` (`blueprint/plan/13-implementation-sequencing.md:276-278`) — so every `Tier 1` story of this epic carries a shim for the `PRCF` routines its closure does not reach, and each shim retires at the step named beside it. — INFERRED

OPTION `14826` carries the inherited-risk task `ST-PRCH-14826-Tg`: `SEC-05` gates it — a host directory typed at a prompt is opened for reading — so the task records, before the port, whether the port keeps the original's behaviour or refuses the branch (§4.6). — VERIFIED

The epic holds `193` stories: `14` on the `T1` template, `58` on `T2` with its boundary task, `121` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order, except that the first two positions are artifact 13's steps 1 and 2. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `INC-1` | `10270` | PRCH DISPLAY DELIVERY ORDER | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:81148` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:489` | `AC-INC-1-05` | VERIFIED |
| `ST-PRCH-1901` | `1901` | PRCH DISPLAY PO | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14687` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:69` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1803` | `1803` | PRCH DSPL PO | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:13967` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:34` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1900` | `1900` | PRCHPM 2237 DEL | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14678` | `Packages/IFCAP/Routines/PRCHRPT3.m:49` | `blueprint/tools/plan/tiers.csv:68` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1903` | `1903` | PRCH REQ DSP | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14703` | `Packages/IFCAP/Routines/PRCSDIC.m:10` | `blueprint/tools/plan/tiers.csv:71` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1914` | `1914` | PRCH DISPLAY ITEM | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14748` | `Packages/IFCAP/Routines/PRCHRPT.m:102` | `blueprint/tools/plan/tiers.csv:77` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1915` | `1915` | PRCH DISPLAY VENDOR | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14757` | `Packages/IFCAP/Routines/PRCHVEND.m:13` | `blueprint/tools/plan/tiers.csv:78` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-7447` | `7447` | PRCHOUT PL100-TX | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:55589` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:237` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10247` | `10247` | PRCH P.C.O. APPROVE RECONCILE | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:80993` | `Packages/IFCAP/Routines/PRCH1B.m:20` | `blueprint/tools/plan/tiers.csv:466` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10279` | `10279` | PRCH P.C.O. ED/REMO RECONCILE | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:81227` | `Packages/IFCAP/Routines/PRCH1D.m:26` | `blueprint/tools/plan/tiers.csv:497` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10281` | `10281` | PRCH ET-FMS DOCUMENT REBUILD | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:81238` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:499` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10282` | `10282` | PRCH ET-FMS DOCUMENT DISPLAY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:81243` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:500` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10308` | `10308` | PRCHQRP6 | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:81468` | `Packages/IFCAP/Routines/PRCHQRP6.m:7` | `blueprint/tools/plan/tiers.csv:520` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10313` | `10313` | PRCHQ12 | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:81524` | `Packages/IFCAP/Routines/PRCHQ10.m:64` | `blueprint/tools/plan/tiers.csv:524` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1762` | `1762` | PRCHOUT FCP | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13736` | `Packages/IFCAP/Routines/PRCHRPT2.m:26` | `blueprint/tools/plan/tiers.csv:6` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1876` | `1876` | PRCH FCP BALANCE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14408` | `Packages/IFCAP/Routines/PRCSP1A.m:35` | `blueprint/tools/plan/tiers.csv:58` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1878` | `1878` | PRCH ITEM CAT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14420` | `Packages/IFCAP/Routines/PRCHRPT1.m:16` | `blueprint/tools/plan/tiers.csv:60` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1907` | `1907` | PRCHPC PO BLD LST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14716` | `Packages/IFCAP/Routines/PRCHRPT8.m:11` | `blueprint/tools/plan/tiers.csv:73` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1911` | `1911` | PRCFA PO BUILD LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14732` | `Packages/IFCAP/Routines/PRCHRPT8.m:11` | `blueprint/tools/plan/tiers.csv:75` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1932` | `1932` | PRCFPC PO BLD LST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14851` | `Packages/IFCAP/Routines/PRCHRPT8.m:11` | `blueprint/tools/plan/tiers.csv:83` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1934` | `1934` | PRCFPC 1358 BLD LST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14867` | `Packages/IFCAP/Routines/PRCHRPT8.m:11` | `blueprint/tools/plan/tiers.csv:85` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-2757` | `2757` | PRCU FPDS <25K | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:19977` | `Packages/IFCAP/Routines/PRCHFPD.m:18` | `blueprint/tools/plan/tiers.csv:95` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4290` | `4290` | PRCHPM REQN BLD LST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:30604` | `Packages/IFCAP/Routines/PRCHRPT8.m:11` | `blueprint/tools/plan/tiers.csv:116` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4303` | `4303` | PRCHOUT FPDS <25K | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:30724` | `Packages/IFCAP/Routines/PRCHFPD.m:18` | `blueprint/tools/plan/tiers.csv:124` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4424` | `4424` | PRCFA RR BLD LST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31696` | `Packages/IFCAP/Routines/PRCHRPT8.m:11` | `blueprint/tools/plan/tiers.csv:194` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-5985` | `5985` | PRCH UNPOSTED DIETETIC REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:43337` | `Packages/IFCAP/Routines/PRCHUPT.m:15` | `blueprint/tools/plan/tiers.csv:232` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-7550` | `7550` | PRCEF BUILD LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:55618` | `Packages/IFCAP/Routines/PRCHRPT8.m:11` | `blueprint/tools/plan/tiers.csv:240` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-9566` | `9566` | PRCH RECON REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73635` | `Packages/IFCAP/Routines/PRCHCARD.m:15` | `blueprint/tools/plan/tiers.csv:390` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-9567` | `9567` | PRCH OVERAGE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73652` | `Packages/IFCAP/Routines/PRCHOV.m:20` | `blueprint/tools/plan/tiers.csv:391` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10230` | `10230` | PRCH UNAPPROVED REC | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:80818` | `Packages/IFCAP/Routines/PRCHURP.m:18` | `blueprint/tools/plan/tiers.csv:452` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10246` | `10246` | PRCH P.C.O. RECONCILIATION | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:80988` | `Packages/IFCAP/Routines/PRCH1A.m:68` | `blueprint/tools/plan/tiers.csv:465` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10249` | `10249` | PRCH P/C REP1 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81004` | `Packages/IFCAP/Routines/PRCHRP1.m:12` | `blueprint/tools/plan/tiers.csv:468` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10250` | `10250` | PRCH P/C REP2 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81012` | `Packages/IFCAP/Routines/PRCHRP2.m:10` | `blueprint/tools/plan/tiers.csv:469` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10251` | `10251` | PRCH P/C REP4 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81018` | `Packages/IFCAP/Routines/PRCHRP4.m:10` | `blueprint/tools/plan/tiers.csv:470` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10252` | `10252` | PRCH P/C REP5 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81023` | `Packages/IFCAP/Routines/PRCHRP5.m:26` | `blueprint/tools/plan/tiers.csv:471` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10253` | `10253` | PRCH P/C REP51 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81029` | `Packages/IFCAP/Routines/PRCHRP5.m:26` | `blueprint/tools/plan/tiers.csv:472` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10254` | `10254` | PRCH P/C REP6 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81035` | `Packages/IFCAP/Routines/PRCHRP6.m:16` | `blueprint/tools/plan/tiers.csv:473` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10255` | `10255` | PRCH P/C REP7 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81042` | `Packages/IFCAP/Routines/PRCHRP7.m:17` | `blueprint/tools/plan/tiers.csv:474` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10256` | `10256` | PRCH P/C REP8 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81048` | `Packages/IFCAP/Routines/PRCHRP8.m:18` | `blueprint/tools/plan/tiers.csv:475` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10257` | `10257` | PRCH P/C REP9 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81055` | `Packages/IFCAP/Routines/PRCHRP9.m:13` | `blueprint/tools/plan/tiers.csv:476` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10258` | `10258` | PRCH P/C REP3 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81061` | `Packages/IFCAP/Routines/PRCHRP3.m:11` | `blueprint/tools/plan/tiers.csv:477` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10259` | `10259` | PRCH P/C REP10 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81067` | `Packages/IFCAP/Routines/PRCHRP10.m:21` | `blueprint/tools/plan/tiers.csv:478` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10266` | `10266` | PRCH P/C REP12 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81123` | `Packages/IFCAP/Routines/PRCHRP5.m:26` | `blueprint/tools/plan/tiers.csv:485` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10267` | `10267` | PRCH P/C REP13 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81129` | `Packages/IFCAP/Routines/PRCHRP5.m:26` | `blueprint/tools/plan/tiers.csv:486` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10268` | `10268` | PRCH INCOMPLETE PC ORDERS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81135` | `Packages/IFCAP/Routines/PRCH442A.m:104` | `blueprint/tools/plan/tiers.csv:487` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10274` | `10274` | PRCH P/C REP121 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81197` | `Packages/IFCAP/Routines/PRCHRP5.m:26` | `blueprint/tools/plan/tiers.csv:492` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10275` | `10275` | PRCH P/C REP131 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81203` | `Packages/IFCAP/Routines/PRCHRP5.m:26` | `blueprint/tools/plan/tiers.csv:493` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10276` | `10276` | PRCH P/C REP101 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81209` | `Packages/IFCAP/Routines/PRCHRP10.m:21` | `blueprint/tools/plan/tiers.csv:494` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10277` | `10277` | PRCH P/C REP102 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81215` | `Packages/IFCAP/Routines/PRCHRP10.m:21` | `blueprint/tools/plan/tiers.csv:495` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10278` | `10278` | PRCH P/C REP91 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81221` | `Packages/IFCAP/Routines/PRCHRP9.m:13` | `blueprint/tools/plan/tiers.csv:496` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10283` | `10283` | PRCH INCOMPLETE PC ORDERS-OFF | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81248` | `Packages/IFCAP/Routines/PRCH442A.m:104` | `blueprint/tools/plan/tiers.csv:501` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10284` | `10284` | PRCH INCOMPLETE PC ORDERS-BUY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81254` | `Packages/IFCAP/Routines/PRCH442A.m:104` | `blueprint/tools/plan/tiers.csv:502` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10285` | `10285` | PRCH P/C REP71 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81260` | `Packages/IFCAP/Routines/PRCHRP7.m:17` | `blueprint/tools/plan/tiers.csv:503` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10290` | `10290` | PRCH P/C REP72 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81301` | `Packages/IFCAP/Routines/PRCHRP7.m:17` | `blueprint/tools/plan/tiers.csv:507` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10301` | `10301` | PRCHQ6 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81423` | `Packages/IFCAP/Routines/PRCHQ10.m:15` | `blueprint/tools/plan/tiers.csv:513` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10302` | `10302` | PRCHQ7 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81432` | `Packages/IFCAP/Routines/PRCHQ11.m:18` | `blueprint/tools/plan/tiers.csv:514` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10303` | `10303` | PRCHQ8 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81439` | `Packages/IFCAP/Routines/PRCHQ11.m:27` | `blueprint/tools/plan/tiers.csv:515` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10304` | `10304` | PRCHQ9 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81445` | `Packages/IFCAP/Routines/PRCHQ12.m:31` | `blueprint/tools/plan/tiers.csv:516` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10306` | `10306` | PRCHQRP3 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81456` | `Packages/IFCAP/Routines/PRCHQRP3.m:10` | `blueprint/tools/plan/tiers.csv:518` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10307` | `10307` | PRCHQRP4 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81462` | `Packages/IFCAP/Routines/PRCHQRP4.m:10` | `blueprint/tools/plan/tiers.csv:519` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10310` | `10310` | PRCHQRP2 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81505` | `Packages/IFCAP/Routines/PRCHQRP5.m:65` | `blueprint/tools/plan/tiers.csv:521` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10316` | `10316` | PRCHQ15 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81544` | `Packages/IFCAP/Routines/PRCHQ11.m:37` | `blueprint/tools/plan/tiers.csv:527` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10463` | `10463` | PRCH DAILY PC CHARGE STATEMENT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:83238` | `Packages/IFCAP/Routines/PRCH2A.m:35` | `blueprint/tools/plan/tiers.csv:530` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10524` | `10524` | PRCH CARD HOLDER DAILY CHARGES | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:83641` | `Packages/IFCAP/Routines/PRCH2A.m:35` | `blueprint/tools/plan/tiers.csv:531` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10614` | `10614` | PRCH PRINT UNREG. CC CHARGES | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:84664` | `Packages/IFCAP/Routines/PRCH2A.m:56` | `blueprint/tools/plan/tiers.csv:533` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10623` | `10623` | PRCH DELIN APP | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:84738` | `Packages/IFCAP/Routines/PRCHDAR.m:30` | `blueprint/tools/plan/tiers.csv:535` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-11187` | `11187` | PRCH CHARGE CARD REG. EXCEPT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:92956` | `Packages/IFCAP/Routines/PRCH2A.m:72` | `blueprint/tools/plan/tiers.csv:552` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-11910` | `11910` | PRCHOUT DEL | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:99912` | `Packages/IFCAP/Routines/PRCHDPO.m:28` | `blueprint/tools/plan/tiers.csv:566` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-13144` | `13144` | PRCH NIF UPDATE REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:112535` | `Packages/IFCAP/Routines/PRCHITM2.m:17` | `blueprint/tools/plan/tiers.csv:576` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-13174` | `13174` | PRCHLO CLO PROCUREMENT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:112811` | `Packages/IFCAP/Routines/PRCHLO5.m:17` | `blueprint/tools/plan/tiers.csv:579` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-13676` | `13676` | PRCH PURCHASE CARD EXCEPTIONS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:120546` | `Packages/IFCAP/Routines/PRCH4RPT.m:16` | `blueprint/tools/plan/tiers.csv:588` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-14826` | `14826` | PRCHITEM_BULK_LOAD_VIA_HFS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:135084` | `Packages/IFCAP/Routines/PRCHITM3.m:46` | `blueprint/tools/plan/tiers.csv:603` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1756` | `1756` | PRCHPC PO ADD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13661` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:2` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1757` | `1757` | PRCHPC ITEM EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13676` | `Packages/IFCAP/Routines/PRCHE.m:18` | `blueprint/tools/plan/tiers.csv:3` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1758` | `1758` | PRCHPC VEN EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13688` | `Packages/IFCAP/Routines/PRCHE1.m:25` | `blueprint/tools/plan/tiers.csv:4` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1759` | `1759` | PRCH SITE EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13702` | `Packages/IFCAP/Routines/PRCHE.m:133` | `blueprint/tools/plan/tiers.csv:5` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1768` | `1768` | PRCHPM PO REC | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13763` | `Packages/IFCAP/Routines/PRCHREC.m:56` | `blueprint/tools/plan/tiers.csv:7` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1770` | `1770` | PRCHPC AMEND | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13771` | `Packages/IFCAP/Routines/PRCHAMU.m:76` | `blueprint/tools/plan/tiers.csv:8` | `AC-WP-IFCAP-PRCH` | NOT VERIFIED |
| `ST-PRCH-1771` | `1771` | PRCHPM REC PRNT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13779` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:9` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1801` | `1801` | PRCHPC PO PRNT F | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13953` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:32` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1802` | `1802` | PRCHPC PO PRNT S | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13960` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:33` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1807` | `1807` | PRCH EMPLOYEE EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14046` | `Packages/IFCAP/Routines/PRCHE.m:82` | `blueprint/tools/plan/tiers.csv:35` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1809` | `1809` | PRCHPC PO EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14065` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:36` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1812` | `1812` | PRCHOUT PAM | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14078` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:38` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1814` | `1814` | PRCHPM PO DEL REC | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14104` | `Packages/IFCAP/Routines/PRCHREC2.m:25` | `blueprint/tools/plan/tiers.csv:39` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1815` | `1815` | PRCH COMNUM EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14110` | `Packages/IFCAP/Routines/PRCHE.m:133` | `blueprint/tools/plan/tiers.csv:40` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1854` | `1854` | PRCHPM REQST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14236` | `Packages/IFCAP/Routines/PRCHG.m:96` | `blueprint/tools/plan/tiers.csv:49` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1855` | `1855` | PRCHPC ASSIGN REQUEST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14243` | `Packages/IFCAP/Routines/PRCHG.m:109` | `blueprint/tools/plan/tiers.csv:50` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1871` | `1871` | PRCHPC ADMINCERT EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14383` | `Packages/IFCAP/Routines/PRCHE.m:133` | `blueprint/tools/plan/tiers.csv:55` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1877` | `1877` | PRCH ITEM HIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14413` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:59` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1881` | `1881` | PRCHOUT SF18 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14449` | `Packages/IFCAP/Routines/PRCHRPT7.m:21` | `blueprint/tools/plan/tiers.csv:61` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1897` | `1897` | PRCHPC DEL EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14667` | `Packages/IFCAP/Routines/PRCHE.m:100` | `blueprint/tools/plan/tiers.csv:66` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1902` | `1902` | PRCHPC RETURN REQUEST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14694` | `Packages/IFCAP/Routines/PRCHG.m:77` | `blueprint/tools/plan/tiers.csv:70` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1904` | `1904` | PRCHPM REQST SPLIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14709` | `Packages/IFCAP/Routines/PRCHNPO2.m:43` | `blueprint/tools/plan/tiers.csv:72` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1908` | `1908` | PRCHPC PO PRNT FROM LST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14725` | `Packages/IFCAP/Routines/PRCHRPT6.m:42` | `blueprint/tools/plan/tiers.csv:74` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1913` | `1913` | PRCFA PO PRINT FROM LIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14740` | `Packages/IFCAP/Routines/PRCHRPT6.m:42` | `blueprint/tools/plan/tiers.csv:76` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1928` | `1928` | PRCH ADJUSTMENT VOUCHER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14810` | `Packages/IFCAP/Routines/PRCHAM.m:8` | `blueprint/tools/plan/tiers.csv:81` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1933` | `1933` | PRCFPC PO PRNT FROM LIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14859` | `Packages/IFCAP/Routines/PRCHRPT6.m:42` | `blueprint/tools/plan/tiers.csv:84` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1935` | `1935` | PRCFPC 1358 PRNT FROM LIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14874` | `Packages/IFCAP/Routines/PRCHRPT6.m:42` | `blueprint/tools/plan/tiers.csv:86` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1942` | `1942` | PRCHPC PO CANCEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14971` | `Packages/IFCAP/Routines/PRCHEA.m:55` | `blueprint/tools/plan/tiers.csv:88` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1943` | `1943` | PRCHPC PO REMOVE 2237 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14979` | `Packages/IFCAP/Routines/PRCHE2.m:30` | `blueprint/tools/plan/tiers.csv:89` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1946` | `1946` | PRCHPC VEN INACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14993` | `Packages/IFCAP/Routines/PRCHEA1.m:80` | `blueprint/tools/plan/tiers.csv:91` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-1947` | `1947` | PRCHPC ITEM INACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:15000` | `Packages/IFCAP/Routines/PRCHEA1.m:126` | `blueprint/tools/plan/tiers.csv:92` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-2756` | `2756` | PRCU FPDS DATA EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:19969` | `Packages/IFCAP/Routines/PRCHFPDE.m:34` | `blueprint/tools/plan/tiers.csv:94` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4164` | `4164` | PRCHPM RQ NEW | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30298` | `Packages/IFCAP/Routines/PRCHEA.m:13` | `blueprint/tools/plan/tiers.csv:106` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4165` | `4165` | PRCHPM RQ EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30311` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:107` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4291` | `4291` | PRCHPM REQN PRNT FROM LST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30611` | `Packages/IFCAP/Routines/PRCHRPT6.m:42` | `blueprint/tools/plan/tiers.csv:117` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4292` | `4292` | PRCHPM REQN EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30619` | `Packages/IFCAP/Routines/PRCHG.m:96` | `blueprint/tools/plan/tiers.csv:118` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4294` | `4294` | PRCHPM CS CREATE (ACQUISITION) | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30634` | `Packages/IFCAP/Routines/PRCHCS.m:23` | `blueprint/tools/plan/tiers.csv:119` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4295` | `4295` | PRCHPC PO GRAB | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30644` | `Packages/IFCAP/Routines/PRCHEA.m:70` | `blueprint/tools/plan/tiers.csv:120` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4302` | `4302` | PRCHOUT FPDS DATA EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30716` | `Packages/IFCAP/Routines/PRCHFPDE.m:34` | `blueprint/tools/plan/tiers.csv:123` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4306` | `4306` | PRCHPC IMPREST FUND ADD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30748` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:125` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4307` | `4307` | PRCHPC IMPREST FUND EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30756` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:126` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4308` | `4308` | PRCHPC IMPREST FUND RECEIPT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30766` | `Packages/IFCAP/Routines/PRCHREC.m:56` | `blueprint/tools/plan/tiers.csv:127` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4310` | `4310` | PRCHPC ITEM REACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30798` | `Packages/IFCAP/Routines/PRCHEA1.m:159` | `blueprint/tools/plan/tiers.csv:128` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4311` | `4311` | PRCHPC VEN REACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30804` | `Packages/IFCAP/Routines/PRCHEA1.m:29` | `blueprint/tools/plan/tiers.csv:129` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4312` | `4312` | PRCHPC IMPREST FUND CANCEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30810` | `Packages/IFCAP/Routines/PRCHEA.m:55` | `blueprint/tools/plan/tiers.csv:130` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4313` | `4313` | PRCHPC IMPREST FUND DEL.2237 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30818` | `Packages/IFCAP/Routines/PRCHE2.m:30` | `blueprint/tools/plan/tiers.csv:131` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4314` | `4314` | PRCHPM LOG DEPT.NO.EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30826` | `Packages/IFCAP/Routines/PRCHE.m:127` | `blueprint/tools/plan/tiers.csv:132` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4315` | `4315` | PRCHPM REQN AMEND | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30832` | `Packages/IFCAP/Routines/PRCHAMU.m:76` | `blueprint/tools/plan/tiers.csv:133` | `AC-WP-IFCAP-PRCH` | NOT VERIFIED |
| `ST-PRCH-4316` | `4316` | PRCHPM REQN ADJ VOUCHER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30840` | `Packages/IFCAP/Routines/PRCHAM4.m:42` | `blueprint/tools/plan/tiers.csv:134` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4317` | `4317` | PRCHPM REQN CANCEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30847` | `Packages/IFCAP/Routines/PRCHEA.m:55` | `blueprint/tools/plan/tiers.csv:135` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4318` | `4318` | PRCHPM REQN REMOVE 2237 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30853` | `Packages/IFCAP/Routines/PRCHE2.m:30` | `blueprint/tools/plan/tiers.csv:136` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4319` | `4319` | PRCHPM REQN DELV DATE EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30860` | `Packages/IFCAP/Routines/PRCHE.m:100` | `blueprint/tools/plan/tiers.csv:137` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4320` | `4320` | PRCHPM CS CREATE (RECEIVING) | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30865` | `Packages/IFCAP/Routines/PRCHCS.m:23` | `blueprint/tools/plan/tiers.csv:138` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4334` | `4334` | PRCHPM CS CREATE (ISSUES) | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30992` | `Packages/IFCAP/Routines/PRCHCS3.m:17` | `blueprint/tools/plan/tiers.csv:147` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4335` | `4335` | PRCHPM DEPOT/GSA PUSH ADD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30999` | `Packages/IFCAP/Routines/PRCHEB.m:50` | `blueprint/tools/plan/tiers.csv:148` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4336` | `4336` | PRCHPM DEPOT/GSA PUSH EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31007` | `Packages/IFCAP/Routines/PRCHEB.m:57` | `blueprint/tools/plan/tiers.csv:149` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4402` | `4402` | PRCFA PO PRNT FISCAL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31608` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:184` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4403` | `4403` | PRCFPC PO PRNT S | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31614` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:185` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4425` | `4425` | PRCFA RR PRNT FROM LIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31702` | `Packages/IFCAP/Routines/PRCHRPT6.m:42` | `blueprint/tools/plan/tiers.csv:195` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-4452` | `4452` | PRCHOUT P.L. 100-322 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31979` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:211` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-5607` | `5607` | PRCHPM CS CREATE (DEPOT) | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:40983` | `Packages/IFCAP/Routines/PRCHCS.m:23` | `blueprint/tools/plan/tiers.csv:214` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-5625` | `5625` | PRCHPM CS CREATE (DEPOT REC) | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41172` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:225` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-5628` | `5628` | PRCHOUT P.L. 100-322 REASON | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41189` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:226` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-5975` | `5975` | PRCH DRUG TYPE CODE EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:43322` | `Packages/IFCAP/Routines/PRCHDRG.m:10` | `blueprint/tools/plan/tiers.csv:231` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-7551` | `7551` | PRCEF PRINT FROM LIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55626` | `Packages/IFCAP/Routines/PRCHRPT6.m:42` | `blueprint/tools/plan/tiers.csv:241` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-7580` | `7580` | PRCH FOOD GROUP EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55863` | `Packages/IFCAP/Routines/PRCHFGRP.m:10` | `blueprint/tools/plan/tiers.csv:261` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-9493` | `9493` | PRCFA BOC EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73181` | `Packages/IFCAP/Routines/PRCHEA.m:34` | `blueprint/tools/plan/tiers.csv:353` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-9520` | `9520` | PRCH AMENDMENT DELETE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73419` | `Packages/IFCAP/Routines/PRCHDEL.m:17` | `blueprint/tools/plan/tiers.csv:370` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-9560` | `9560` | PRCHPC AMEND REPRINT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73604` | `Packages/IFCAP/Routines/PRCHSF3.m:22` | `blueprint/tools/plan/tiers.csv:385` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-9565` | `9565` | PRCH RECALL AN AMENDMENT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73629` | `Packages/IFCAP/Routines/PRCHRET.m:24` | `blueprint/tools/plan/tiers.csv:389` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-9568` | `9568` | PRCH ALL STATUS AMEND TO PO | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73665` | `Packages/IFCAP/Routines/PRCHAMU.m:76` | `blueprint/tools/plan/tiers.csv:392` | `AC-WP-IFCAP-PRCH` | NOT VERIFIED |
| `ST-PRCH-9569` | `9569` | PRCH ALL STATUS AMEND TO REQ | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73674` | `Packages/IFCAP/Routines/PRCHAMU.m:76` | `blueprint/tools/plan/tiers.csv:393` | `AC-WP-IFCAP-PRCH` | NOT VERIFIED |
| `ST-PRCH-9932` | `9932` | PRCH CARD REGISTRATION | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77672` | `Packages/IFCAP/Routines/PRCHUSER.m:10` | `blueprint/tools/plan/tiers.csv:405` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10178` | `10178` | PRCH CONV TEMP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80237` | `Packages/IFCAP/Routines/PRCHCON1.m:42` | `blueprint/tools/plan/tiers.csv:447` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10227` | `10227` | PRCH PC DIRECT DELIVERY1 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80790` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:450` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10228` | `10228` | PRCH PC DIRECT DELIVERY2 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80798` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:451` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10232` | `10232` | PRCH CREATE PURCHASE CARD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80842` | `Packages/IFCAP/Routines/PRCH442.m:63` | `blueprint/tools/plan/tiers.csv:453` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10233` | `10233` | PRCH REC PURCHASE CARD ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80851` | `Packages/IFCAP/Routines/PRCHREC.m:56` | `blueprint/tools/plan/tiers.csv:454` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10234` | `10234` | PRCH AMENDMENT TO P/C ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80858` | `Packages/IFCAP/Routines/PRCHAMU.m:76` | `blueprint/tools/plan/tiers.csv:455` | `AC-WP-IFCAP-PRCH` | NOT VERIFIED |
| `ST-PRCH-10235` | `10235` | PRCH ADUST VOUCH TO P/C ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80865` | `Packages/IFCAP/Routines/PRCHAM.m:8` | `blueprint/tools/plan/tiers.csv:456` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10237` | `10237` | PRCH CONVERT P/C ORDER TO 2237 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80897` | `Packages/IFCAP/Routines/PRCHRP3.m:56` | `blueprint/tools/plan/tiers.csv:457` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10238` | `10238` | PRCH CONV P/C ORDER TO A DEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80904` | `Packages/IFCAP/Routines/PRCHCNV.m:19` | `blueprint/tools/plan/tiers.csv:458` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10239` | `10239` | PRCH CREATE DEL ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80911` | `Packages/IFCAP/Routines/PRCH442.m:63` | `blueprint/tools/plan/tiers.csv:459` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10240` | `10240` | PRCH RECEIVE DELIVERY ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80920` | `Packages/IFCAP/Routines/PRCHREC.m:56` | `blueprint/tools/plan/tiers.csv:460` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10241` | `10241` | PRCH AMEND DELIVERY ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80928` | `Packages/IFCAP/Routines/PRCHAMU.m:76` | `blueprint/tools/plan/tiers.csv:461` | `AC-WP-IFCAP-PRCH` | NOT VERIFIED |
| `ST-PRCH-10242` | `10242` | PRCH ADJUSTMENT TO DEL ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80936` | `Packages/IFCAP/Routines/PRCHAM.m:8` | `blueprint/tools/plan/tiers.csv:462` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10243` | `10243` | PRCH DEL ORDER TO 2237 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80944` | `Packages/IFCAP/Routines/PRCHRP3.m:56` | `blueprint/tools/plan/tiers.csv:463` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10244` | `10244` | PRCH DEL ORDER TO P/C ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80950` | `Packages/IFCAP/Routines/PRCHCNV.m:51` | `blueprint/tools/plan/tiers.csv:464` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10248` | `10248` | PRCH INQUIRE PURCHASE CARD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80998` | `Packages/IFCAP/Routines/PRCHINQ.m:37` | `blueprint/tools/plan/tiers.csv:467` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10260` | `10260` | PRCH ENTER SIMPLIFIED ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81074` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:479` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10261` | `10261` | PRCH EDIT SIMPLIFIED ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81084` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:480` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10262` | `10262` | PRCH ENTER DETAILED ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81093` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:481` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10263` | `10263` | PRCH EDIT DETAILED ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81100` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:482` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10264` | `10264` | PRCH ENTER DELIVERY ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81107` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:483` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10265` | `10265` | PRCH EDIT DELIVERY ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81115` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:484` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10269` | `10269` | PRCH REPRINT PC ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81141` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:488` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10272` | `10272` | PRCH CANCEL PC ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81187` | `Packages/IFCAP/Routines/PRCHPCAR.m:70` | `blueprint/tools/plan/tiers.csv:490` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10273` | `10273` | PRCH CANCEL DO ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81192` | `Packages/IFCAP/Routines/PRCHPCAR.m:81` | `blueprint/tools/plan/tiers.csv:491` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10280` | `10280` | PRCH ZERO MONTHLY PURCHASE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81232` | `Packages/IFCAP/Routines/PRCHCD0.m:9` | `blueprint/tools/plan/tiers.csv:498` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10287` | `10287` | PRCH ENTER PHARMACY ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81275` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:505` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10288` | `10288` | PRCH EDIT PHARMACY ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81282` | `Packages/IFCAP/Routines/PRCHNPO.m:19` | `blueprint/tools/plan/tiers.csv:506` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10295` | `10295` | PRCHQ1 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81374` | `Packages/IFCAP/Routines/PRCHQ2.m:51` | `blueprint/tools/plan/tiers.csv:508` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10296` | `10296` | PRCHQ2 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81382` | `Packages/IFCAP/Routines/PRCHQ3.m:20` | `blueprint/tools/plan/tiers.csv:509` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10298` | `10298` | PRCHQ3 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81400` | `Packages/IFCAP/Routines/PRCHQ5.m:19` | `blueprint/tools/plan/tiers.csv:510` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10299` | `10299` | PRCHQ4 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81408` | `Packages/IFCAP/Routines/PRCHQ4A.m:48` | `blueprint/tools/plan/tiers.csv:511` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10300` | `10300` | PRCHQ5 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81414` | `Packages/IFCAP/Routines/PRCHQ9.m:29` | `blueprint/tools/plan/tiers.csv:512` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10305` | `10305` | PRCHQ MANUAL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81451` | `Packages/IFCAP/Routines/PRCHQM1.m:93` | `blueprint/tools/plan/tiers.csv:517` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10311` | `10311` | PRCHQ10 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81511` | `Packages/IFCAP/Routines/PRCHQ4A.m:73` | `blueprint/tools/plan/tiers.csv:522` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10312` | `10312` | PRCHQ11 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81517` | `Packages/IFCAP/Routines/PRCHQ13.m:14` | `blueprint/tools/plan/tiers.csv:523` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10314` | `10314` | PRCHQ13 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81531` | `Packages/IFCAP/Routines/PRCHQ14.m:25` | `blueprint/tools/plan/tiers.csv:525` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10315` | `10315` | PRCHQ14 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81538` | `Packages/IFCAP/Routines/PRCHQ2B.m:72` | `blueprint/tools/plan/tiers.csv:526` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10318` | `10318` | PRCHQ17 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81585` | `Packages/IFCAP/Routines/PRCHQ13A.m:42` | `blueprint/tools/plan/tiers.csv:528` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10319` | `10319` | PRCHQ19 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:81592` | `Packages/IFCAP/Routines/PRCHQ1C.m:94` | `blueprint/tools/plan/tiers.csv:529` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-10615` | `10615` | PRCH RETRIEVE UNREG CC CHARGES | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:84669` | `Packages/IFCAP/Routines/PRCH1E.m:14` | `blueprint/tools/plan/tiers.csv:534` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-11188` | `11188` | PRCH INACTIVATE EXP CHAR CARD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:92961` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:553` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-13594` | `13594` | PRCH AO CANCEL INCOM PC ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:119264` | `Packages/IFCAP/Routines/PRCHPCAR.m:93` | `blueprint/tools/plan/tiers.csv:587` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-14196` | `14196` | PRCHJ RETRANS 2237 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:126945` | `Packages/IFCAP/Routines/PRCHJTA.m:49` | `blueprint/tools/plan/tiers.csv:594` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-14197` | `14197` | PRCHJ TRANS REPORT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:126961` | `Packages/IFCAP/Routines/PRCHJRP5.m:247` | `blueprint/tools/plan/tiers.csv:595` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-14198` | `14198` | PRCHJ TRANS REPORT2 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:126971` | `Packages/IFCAP/Routines/PRCHJRP5.m:247` | `blueprint/tools/plan/tiers.csv:596` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-14440` | `14440` | PRCHJ TRANS REPORT3 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:131260` | `Packages/IFCAP/Routines/PRCHJRP5.m:247` | `blueprint/tools/plan/tiers.csv:597` | `AC-WP-IFCAP-PRCH` | VERIFIED |
| `ST-PRCH-14829` | `14829` | PRCHITEM MANUFACTURER LOAD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:135113` | `Packages/IFCAP/Routines/PRCHITM6.m:67` | `blueprint/tools/plan/tiers.csv:604` | `AC-WP-IFCAP-PRCH` | VERIFIED |

#### The story after `INC-1`, `ST-PRCH-1901`, spelled out

The epic's first story is `INC-1` and section 3 spells its tasks out; on this tree it delivers no code. The next story is `ST-PRCH-1901`, the one option the build has already delivered, so its table is the `T1` template completed — the record of what delivery took rather than work still ahead of it, and the model for the `614` ported stories that follow. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCH-1901-Ta` | Contract the option's exercised path — `PRCH DISPLAY PO` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:14687`, `Packages/IFCAP/Routines/PRCFSITE.m:20` and `blueprint/tools/plan/tiers.csv:69` | the contract row names the branch at `Packages/IFCAP/Routines/PRCFSITE.m:20` and cites the routine line that carries it |
| `ST-PRCH-1901-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCH-1901-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCH-1901-Td` | Port the branch at `Packages/IFCAP/Routines/PRCFSITE.m:20` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCFSITE, PRCHDP1, PRCHDP2, PRCHFPNT, PRCHPAT, PRCHRPT, PRCUTL` | `Packages/IFCAP/Routines/PRCFSITE.m:20`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCH-1901-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCH` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:168` | `AC-WP-IFCAP-PRCH`'s pass bar holds for the story's package |

### 5.2 `WP-IFCAP-PRCF` — IFCAP PRCF option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCF` | `71` | `18` | `14` | `39` | `138` | `9882` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:628`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 6. — VERIFIED

- The first foundation: `369` incoming edges, the largest in-degree in the matrix (`blueprint/plan/13-implementation-sequencing.md:91`), which is why the package follows the increment family rather than preceding it. `PRCFSITE` — the site-context wrapper almost every closure calls — is ported by the increment's own closure first and reused here under artifact 13's clause 2. — INFERRED
- `71` options over `18` `Tier 1`, `14` `Tier 2` and `39` `Tier 3`, with `SEC-07`'s vendor-edit path (`PRCFQ1`) inside it: the finding's gating option was not resolved by artifact 08, so the epic carries the risk as a note on the epic rather than as a story. — VERIFIED

The epic holds `71` stories: `18` on the `T1` template, `14` on `T2` with its boundary task, `39` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCF-1840` | `1840` | PRCFA VENDOR FILE EDIT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14140` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:44` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1846` | `1846` | PRCFA HISTORY CODE SHEET/ORDER | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14155` | `Packages/IFCAP/Routines/PRCFAC4.m:1` | `blueprint/tools/plan/tiers.csv:45` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1922` | `1922` | PRCFA TRANSMIT CODE SHEETS | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14794` | `Packages/IFCAP/Routines/PRCFACR.m:8` | `blueprint/tools/plan/tiers.csv:79` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4298` | `4298` | PRCHPM CS TRANSMIT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:30677` | `Packages/IFCAP/Routines/PRCFACR.m:8` | `blueprint/tools/plan/tiers.csv:122` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4325` | `4325` | PRCHPM CS REPRINT BATCH | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:30902` | `Packages/IFCAP/Routines/PRCFAC5.m:8` | `blueprint/tools/plan/tiers.csv:143` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4337` | `4337` | PRCHPM CS INQUIRY TRANS/BATCH | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:31016` | `Packages/IFCAP/Routines/PRCFALOG.m:39` | `blueprint/tools/plan/tiers.csv:150` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4432` | `4432` | PRCFD VENDOR EDIT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:31771` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:199` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4449` | `4449` | PRCFD VIEW CERTIFIED INVOICE | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:31953` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:209` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-5629` | `5629` | PRCF INQ 410 | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:41196` | `Packages/IFCAP/Routines/PRCFINQ.m:11` | `blueprint/tools/plan/tiers.csv:227` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-5631` | `5631` | PRCF INQ 442 | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:41204` | `Packages/IFCAP/Routines/PRCFINQ.m:16` | `blueprint/tools/plan/tiers.csv:228` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9494` | `9494` | PRCFD FMS ERROR PROCESSING | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73192` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:354` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9524` | `9524` | PRCFA FMS PO (MO/SO) INQUIRY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73452` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:373` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9525` | `9525` | PRCFA FMS 1358 (SO) INQUIRY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73460` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:374` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9526` | `9526` | PRCFA PO (MO/SO) REBUILD/TRANS | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73467` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:375` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9527` | `9527` | PRCFA 1358 (SO) REBUILD/TRANS | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73475` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:376` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9529` | `9529` | PRCFD FMS PV INQUIRY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73488` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:378` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-11461` | `11461` | PRCFA PO/1358 (AR) REBLD/TRANS | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:95561` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:554` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-11462` | `11462` | PRCFA FMS PO/1358 (AR) INQUIRY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:95570` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:555` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1839` | `1839` | PRCFA BATCH & PRINT CS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14134` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:43` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4297` | `4297` | PRCHPM CS BATCH & PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:30670` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:121` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4326` | `4326` | PRCHPM CS PURGE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:30909` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:144` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4416` | `4416` | PRCFA RR TRANSMIT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31642` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:188` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4422` | `4422` | PRCFA RR PRINT BATCH LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31690` | `Packages/IFCAP/Routines/PRCFARRA.m:19` | `blueprint/tools/plan/tiers.csv:193` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4426` | `4426` | PRCFUO | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31709` | `Packages/IFCAP/Routines/PRCFUOM.m:24` | `blueprint/tools/plan/tiers.csv:196` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4431` | `4431` | PRCFUOMS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31760` | `Packages/IFCAP/Routines/PRCFUOMS.m:10` | `blueprint/tools/plan/tiers.csv:198` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4433` | `4433` | PRCFD LATE PAYMENT REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31779` | `Packages/IFCAP/Routines/PRCFDCIP.m:14` | `blueprint/tools/plan/tiers.csv:200` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4450` | `4450` | PRCFA RR HISTORY REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31962` | `Packages/IFCAP/Routines/PRCFARRT.m:54` | `blueprint/tools/plan/tiers.csv:210` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-6685` | `6685` | PRCFUO AUTO | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:48690` | `Packages/IFCAP/Routines/PRCFUOA.m:11` | `blueprint/tools/plan/tiers.csv:233` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-7569` | `7569` | PRCB 826 PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:55778` | `Packages/IFCAP/Routines/PRCF826.m:24` | `blueprint/tools/plan/tiers.csv:255` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-7575` | `7575` | PRCFA STACK DOCUMENTS PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:55829` | `Packages/IFCAP/Routines/PRCFPR1.m:31` | `blueprint/tools/plan/tiers.csv:256` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-13589` | `13589` | PRCHPM CS PURGE ALL | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:119214` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:586` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-14028` | `14028` | PRCFD INVOICE CERT SOD RPT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:125041` | `Packages/IFCAP/Routines/PRCFSDR.m:59` | `blueprint/tools/plan/tiers.csv:592` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1836` | `1836` | PRCFA OBLIGATION PROCESSING | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14117` | `Packages/IFCAP/Routines/PRCFFU12.m:19` | `blueprint/tools/plan/tiers.csv:41` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1837` | `1837` | PRCFA RECEIVING REPORT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14128` | `Packages/IFCAP/Routines/PRCFA8.m:24` | `blueprint/tools/plan/tiers.csv:42` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1849` | `1849` | PRCFA AMENDMENT PROCESSING | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14202` | `Packages/IFCAP/Routines/PRCFFM1M.m:53` | `blueprint/tools/plan/tiers.csv:46` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1872` | `1872` | PRCHPM CS ADD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14389` | `Packages/IFCAP/Routines/PRCFAC.m:32` | `blueprint/tools/plan/tiers.csv:56` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1873` | `1873` | PRCHPM CS EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14398` | `Packages/IFCAP/Routines/PRCFAC.m:41` | `blueprint/tools/plan/tiers.csv:57` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1899` | `1899` | PRCFA RETURN TO SUPPLY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14672` | `Packages/IFCAP/Routines/PRCHES5.m:59` | `blueprint/tools/plan/tiers.csv:67` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1923` | `1923` | PRCFA RETRANSMIT BATCH | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14802` | `Packages/IFCAP/Routines/PRCFACR5.m:9` | `blueprint/tools/plan/tiers.csv:80` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-1948` | `1948` | PRCFA UPDATE STATUS OF FUNDS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:15006` | `Packages/IFCAP/Routines/PRCFAC1.m:5` | `blueprint/tools/plan/tiers.csv:93` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-2760` | `2760` | PRCFA REPRINT RECEIVING REPORT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:20000` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:96` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4321` | `4321` | PRCHPM CS DELETE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30872` | `Packages/IFCAP/Routines/PRCFAC2.m:35` | `blueprint/tools/plan/tiers.csv:139` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4322` | `4322` | PRCHPM CS KEYPUNCH | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30879` | `Packages/IFCAP/Routines/PRCFAC.m:13` | `blueprint/tools/plan/tiers.csv:140` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4323` | `4323` | PRCHPM CS EDIT KEYPUNCHED CS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30886` | `Packages/IFCAP/Routines/PRCFACR4.m:14` | `blueprint/tools/plan/tiers.csv:141` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4324` | `4324` | PRCHPM CS MODIFY BATCH PRI. | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30895` | `Packages/IFCAP/Routines/PRCFAC2.m:39` | `blueprint/tools/plan/tiers.csv:142` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4327` | `4327` | PRCHPM CS ADD TO BATCH | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30918` | `Packages/IFCAP/Routines/PRCFACR2.m:10` | `blueprint/tools/plan/tiers.csv:145` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4328` | `4328` | PRCHPM CS DELETE FROM BATCH | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30930` | `Packages/IFCAP/Routines/PRCFACR2.m:24` | `blueprint/tools/plan/tiers.csv:146` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4380` | `4380` | PRCB CLEAR LOCK | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31444` | `Packages/IFCAP/Routines/PRCFALCK.m:18` | `blueprint/tools/plan/tiers.csv:170` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4413` | `4413` | PRCFA CLEAR LOCK | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31630` | `Packages/IFCAP/Routines/PRCFALCK.m:18` | `blueprint/tools/plan/tiers.csv:186` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4415` | `4415` | PRCFA REBUILD CODE SHEET MAP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31636` | `Packages/IFCAP/Routines/PRCFACX5.m:21` | `blueprint/tools/plan/tiers.csv:187` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4417` | `4417` | PRCFA RR DELETE FROM LIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31648` | `Packages/IFCAP/Routines/PRCFARRA.m:16` | `blueprint/tools/plan/tiers.csv:189` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4418` | `4418` | PRCFA RR CHANGE TRANS DATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31653` | `Packages/IFCAP/Routines/PRCFARRA.m:36` | `blueprint/tools/plan/tiers.csv:190` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4419` | `4419` | PRCFA RR RETRANS SINGLE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31659` | `Packages/IFCAP/Routines/PRCFARRQ.m:69` | `blueprint/tools/plan/tiers.csv:191` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4420` | `4420` | PRCFA RR QUEUE SINGLE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31665` | `Packages/IFCAP/Routines/PRCFARRQ.m:69` | `blueprint/tools/plan/tiers.csv:192` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4427` | `4427` | PRCFA GPF REQUEST PROCESSING | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31723` | `Packages/IFCAP/Routines/PRCFGPF.m:7` | `blueprint/tools/plan/tiers.csv:197` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4434` | `4434` | PRCFD PROCESS PAYMENT IN ACCTG | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31788` | `Packages/IFCAP/Routines/PRCFDA.m:65` | `blueprint/tools/plan/tiers.csv:201` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4436` | `4436` | PRCFD CHECKIN INVOICE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31796` | `Packages/IFCAP/Routines/PRCFDCI.m:5` | `blueprint/tools/plan/tiers.csv:202` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4437` | `4437` | PRCFD APPROVE PAYMENT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31803` | `Packages/IFCAP/Routines/PRCFDCI.m:5` | `blueprint/tools/plan/tiers.csv:203` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4438` | `4438` | PRCFD ADD NEW INVOICE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31810` | `Packages/IFCAP/Routines/PRCFDCI.m:62` | `blueprint/tools/plan/tiers.csv:204` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4439` | `4439` | PRCFD EDIT INCOMPLETE INVOICE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31818` | `Packages/IFCAP/Routines/PRCFDE.m:59` | `blueprint/tools/plan/tiers.csv:205` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4440` | `4440` | PRCFD RECHARGE AN INVOICE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31825` | `Packages/IFCAP/Routines/PRCFDE1.m:49` | `blueprint/tools/plan/tiers.csv:206` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4441` | `4441` | PRCFD CREATE SUSPENSION LETTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31833` | `Packages/IFCAP/Routines/PRCFDSUS.m:69` | `blueprint/tools/plan/tiers.csv:207` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-4448` | `4448` | PRCFD RETURN INV TO AUDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31946` | `Packages/IFCAP/Routines/PRCFDE1.m:49` | `blueprint/tools/plan/tiers.csv:208` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-5606` | `5606` | PRCFD OVERDUE BULLETINS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:40976` | `Packages/IFCAP/Routines/PRCFDBL2.m:40` | `blueprint/tools/plan/tiers.csv:213` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-5632` | `5632` | PRCFD DELETE CI | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41212` | `Packages/IFCAP/Routines/PRCFDE.m:11` | `blueprint/tools/plan/tiers.csv:229` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-5633` | `5633` | PRCFD BULLETIN DUE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41218` | `Packages/IFCAP/Routines/PRCFDBL.m:41` | `blueprint/tools/plan/tiers.csv:230` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-7576` | `7576` | PRCFA STACK DOCUMENTS DELETE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55836` | `Packages/IFCAP/Routines/PRCFPR2.m:18` | `blueprint/tools/plan/tiers.csv:257` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-7577` | `7577` | PRCFA STACK DOC QUEUED PURGE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55842` | `Packages/IFCAP/Routines/PRCFPR2.m:40` | `blueprint/tools/plan/tiers.csv:258` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9484` | `9484` | PRCHPM CS RE-TRANSMIT BATCH | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73104` | `Packages/IFCAP/Routines/PRCFACR5.m:9` | `blueprint/tools/plan/tiers.csv:347` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-9519` | `9519` | PRCFA RETURN AMEND TO SUPPLY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73413` | `Packages/IFCAP/Routines/PRCFRET.m:24` | `blueprint/tools/plan/tiers.csv:369` | `AC-WP-IFCAP-PRCF` | VERIFIED |
| `ST-PRCF-10536` | `10536` | PRC SO TO AR | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:83751` | `Packages/IFCAP/Routines/PRCFD8L.m:88` | `blueprint/tools/plan/tiers.csv:532` | `AC-WP-IFCAP-PRCF` | VERIFIED |

#### The epic's first story, `ST-PRCF-1840`, spelled out

`1840` `PRCFA VENDOR FILE EDIT` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCF-1840-Ta` | Contract the option's exercised path — `PRCFA VENDOR FILE EDIT` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:14140`, `Packages/IFCAP/Routines/PRCFSITE.m:20` and `blueprint/tools/plan/tiers.csv:44` | the contract row names the branch at `Packages/IFCAP/Routines/PRCFSITE.m:20` and cites the routine line that carries it |
| `ST-PRCF-1840-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCF-1840-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCF-1840-Td` | Port the branch at `Packages/IFCAP/Routines/PRCFSITE.m:20` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCFAC3, PRCFQ, PRCFSI1, PRCFSITE, PRCPUX2` | `Packages/IFCAP/Routines/PRCFSITE.m:20`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCF-1840-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCF` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:166` | `AC-WP-IFCAP-PRCF`'s pass bar holds for the story's package |

### 5.3 `WP-IFCAP-PRCS` — IFCAP PRCS option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCS` | `58` | `7` | `23` | `28` | `85` | `6916` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:636`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 7. — VERIFIED

- The second foundation: `170` incoming edges, `58` options over `7` `Tier 1`, `23` `Tier 2` and `28` `Tier 3`, and `85` closure routines. Its utility routines (`PRCSUT`, `PRCSUT1`, `PRCSDIC`) are the ones the `Tier 1` options of this epic port first, because the later options of the family call them. — INFERRED

The epic holds `58` stories: `7` on the `T1` template, `23` on `T2` with its boundary task, `28` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCS-1789` | `1789` | PRCSPRF | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:13892` | `Packages/IFCAP/Routines/PRCSP1.m:42` | `blueprint/tools/plan/tiers.csv:24` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1790` | `1790` | PRCSFACPT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:13898` | `Packages/IFCAP/Routines/PRCSUT.m:101` | `blueprint/tools/plan/tiers.csv:25` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1791` | `1791` | PRCSLTT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:13905` | `Packages/IFCAP/Routines/PRCSP1B.m:9` | `blueprint/tools/plan/tiers.csv:26` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1793` | `1793` | PRCSAPP | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:13917` | `Packages/IFCAP/Routines/PRCUESIG.m:24` | `blueprint/tools/plan/tiers.csv:28` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1890` | `1890` | PRCSSCP | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14628` | `Packages/IFCAP/Routines/PRCSDIC.m:10` | `blueprint/tools/plan/tiers.csv:62` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1891` | `1891` | PRCSSCPR | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:14635` | `Packages/IFCAP/Routines/PRCFYN.m:11` | `blueprint/tools/plan/tiers.csv:63` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-5352` | `5352` | PRCSOAR | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:39029` | `Packages/IFCAP/Routines/PRCSUT.m:101` | `blueprint/tools/plan/tiers.csv:212` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1783` | `1783` | PRCSCPB | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13849` | `Packages/IFCAP/Routines/PRCSP1A.m:8` | `blueprint/tools/plan/tiers.csv:18` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1784` | `1784` | PRCSCTR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13859` | `Packages/IFCAP/Routines/PRCSP1A.m:69` | `blueprint/tools/plan/tiers.csv:19` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1785` | `1785` | PRCSOTR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13865` | `Packages/IFCAP/Routines/PRCSP1.m:10` | `blueprint/tools/plan/tiers.csv:20` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1786` | `1786` | PRCSTS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13870` | `Packages/IFCAP/Routines/PRCSP1.m:21` | `blueprint/tools/plan/tiers.csv:21` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1787` | `1787` | PRCSCPT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13877` | `Packages/IFCAP/Routines/PRCSP1A1.m:26` | `blueprint/tools/plan/tiers.csv:22` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1788` | `1788` | PRCSCPOQR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13884` | `Packages/IFCAP/Routines/PRCSQR.m:7` | `blueprint/tools/plan/tiers.csv:23` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1792` | `1792` | PRCSPNR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13912` | `Packages/IFCAP/Routines/PRCSP1B.m:8` | `blueprint/tools/plan/tiers.csv:27` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1795` | `1795` | PRCSPCCT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:13927` | `Packages/IFCAP/Routines/PRCSP1C.m:5` | `blueprint/tools/plan/tiers.csv:29` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1810` | `1810` | PRCSSUB RPT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14072` | `Packages/IFCAP/Routines/PRCSP1C1.m:5` | `blueprint/tools/plan/tiers.csv:37` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1850` | `1850` | PRCSPITEMH | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14208` | `Packages/IFCAP/Routines/PRCSP1A.m:143` | `blueprint/tools/plan/tiers.csv:47` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1866` | `1866` | PRCSRI PRINT/DISPLAY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14300` | `Packages/IFCAP/Routines/PRCSRIP.m:15` | `blueprint/tools/plan/tiers.csv:53` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1930` | `1930` | PRCSTSS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14826` | `Packages/IFCAP/Routines/PRCSP1.m:26` | `blueprint/tools/plan/tiers.csv:82` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1944` | `1944` | PRCSTOR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:14986` | `Packages/IFCAP/Routines/PRCSP1D.m:61` | `blueprint/tools/plan/tiers.csv:90` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4215` | `4215` | PRCSCPO REQUEST LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:30498` | `Packages/IFCAP/Routines/PRCSUT1.m:102` | `blueprint/tools/plan/tiers.csv:111` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4274` | `4274` | PRCSCSCP | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:30513` | `Packages/IFCAP/Routines/PRCSP1F.m:7` | `blueprint/tools/plan/tiers.csv:113` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4287` | `4287` | PRCSMDL | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:30532` | `Packages/IFCAP/Routines/PRCSP1F.m:16` | `blueprint/tools/plan/tiers.csv:115` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-6787` | `6787` | PRCSPRFT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:49806` | `Packages/IFCAP/Routines/PRCE58P0.m:39` | `blueprint/tools/plan/tiers.csv:234` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-7568` | `7568` | PRCF 2237 PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:55772` | `Packages/IFCAP/Routines/PRCE58P0.m:39` | `blueprint/tools/plan/tiers.csv:254` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9503` | `9503` | PRCSSDT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73282` | `Packages/IFCAP/Routines/PRCSP1A1.m:22` | `blueprint/tools/plan/tiers.csv:361` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9504` | `9504` | PRCSPPM | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73290` | `Packages/IFCAP/Routines/PRCSP1A2.m:13` | `blueprint/tools/plan/tiers.csv:362` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9505` | `9505` | PRCSCPY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73296` | `Packages/IFCAP/Routines/PRCSP1.m:66` | `blueprint/tools/plan/tiers.csv:363` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9508` | `9508` | PRCS EXCEPTION REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73322` | `Packages/IFCAP/Routines/PRCSREC1.m:31` | `blueprint/tools/plan/tiers.csv:366` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9528` | `9528` | PRCSFMS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73482` | `Packages/IFCAP/Routines/PRCSREC1.m:38` | `blueprint/tools/plan/tiers.csv:377` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1773` | `1773` | PRCSENRS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13785` | `Packages/IFCAP/Routines/PRCSEA.m:40` | `blueprint/tools/plan/tiers.csv:10` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1774` | `1774` | PRCSEDRS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13795` | `Packages/IFCAP/Routines/PRCSEA.m:97` | `blueprint/tools/plan/tiers.csv:11` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1775` | `1775` | PRCSENRB | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13801` | `Packages/IFCAP/Routines/PRCSEB.m:32` | `blueprint/tools/plan/tiers.csv:12` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1776` | `1776` | PRCSEDTD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13810` | `Packages/IFCAP/Routines/PRCSEB0.m:17` | `blueprint/tools/plan/tiers.csv:13` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1779` | `1779` | PRCSCT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13817` | `Packages/IFCAP/Routines/PRCSEA.m:136` | `blueprint/tools/plan/tiers.csv:14` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1780` | `1780` | PRCSDT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13824` | `Packages/IFCAP/Routines/PRCSEA.m:176` | `blueprint/tools/plan/tiers.csv:15` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1781` | `1781` | PRCSANTN | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13831` | `Packages/IFCAP/Routines/PRCHJR03.m:39` | `blueprint/tools/plan/tiers.csv:16` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1782` | `1782` | PRCSENA | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13840` | `Packages/IFCAP/Routines/PRCSEB1.m:18` | `blueprint/tools/plan/tiers.csv:17` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1797` | `1797` | PRCSREP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13933` | `Packages/IFCAP/Routines/PRCSED.m:6` | `blueprint/tools/plan/tiers.csv:30` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1798` | `1798` | PRCSNREP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:13938` | `Packages/IFCAP/Routines/PRCSED.m:14` | `blueprint/tools/plan/tiers.csv:31` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1851` | `1851` | PRCSPOS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14214` | `Packages/IFCAP/Routines/PRCFPR.m:15` | `blueprint/tools/plan/tiers.csv:48` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1864` | `1864` | PRCSRI ENTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14288` | `Packages/IFCAP/Routines/PRCSRIE.m:25` | `blueprint/tools/plan/tiers.csv:51` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1865` | `1865` | PRCSRI EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14295` | `Packages/IFCAP/Routines/PRCSRIE1.m:19` | `blueprint/tools/plan/tiers.csv:52` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1867` | `1867` | PRCSRI GENERATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14306` | `Packages/IFCAP/Routines/PRCSRIG.m:16` | `blueprint/tools/plan/tiers.csv:54` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1892` | `1892` | PRCSRI DELETE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14643` | `Packages/IFCAP/Routines/PRCSRIE1.m:39` | `blueprint/tools/plan/tiers.csv:64` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1893` | `1893` | PRCSRI REPLACE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14649` | `Packages/IFCAP/Routines/PRCSRIE1.m:49` | `blueprint/tools/plan/tiers.csv:65` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-1936` | `1936` | PRCSRBCP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:14881` | `Packages/IFCAP/Routines/PRCSP1D.m:26` | `blueprint/tools/plan/tiers.csv:87` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4177` | `4177` | PRCS REC.DATE SINGLE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30437` | `Packages/IFCAP/Routines/PRCSRCD.m:19` | `blueprint/tools/plan/tiers.csv:108` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4178` | `4178` | PRCS REC.DATE ALL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30447` | `Packages/IFCAP/Routines/PRCSRCD.m:19` | `blueprint/tools/plan/tiers.csv:109` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4182` | `4182` | PRCSECP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30468` | `Packages/IFCAP/Routines/PRCSCK.m:101` | `blueprint/tools/plan/tiers.csv:110` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4273` | `4273` | PRCSESCP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30505` | `Packages/IFCAP/Routines/PRCSED1.m:8` | `blueprint/tools/plan/tiers.csv:112` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-4277` | `4277` | PRCSENMDR | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:30525` | `Packages/IFCAP/Routines/PRCSEB0.m:17` | `blueprint/tools/plan/tiers.csv:114` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9551` | `9551` | PRCS1358 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73536` | `Packages/IFCAP/Routines/PRCSEA1.m:27` | `blueprint/tools/plan/tiers.csv:379` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9552` | `9552` | PRCS1358A | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73541` | `Packages/IFCAP/Routines/PRCSEA1.m:74` | `blueprint/tools/plan/tiers.csv:380` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9558` | `9558` | PRCS EXCEPTION CLEAR | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73590` | `Packages/IFCAP/Routines/PRCSREC1.m:58` | `blueprint/tools/plan/tiers.csv:383` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9562` | `9562` | PRCS REPOST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73616` | `Packages/IFCAP/Routines/PRCSREC4.m:43` | `blueprint/tools/plan/tiers.csv:387` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-9652` | `9652` | PRCS REINSTATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:74225` | `Packages/IFCAP/Routines/PRCSUT41.m:47` | `blueprint/tools/plan/tiers.csv:402` | `AC-WP-IFCAP-PRCS` | VERIFIED |
| `ST-PRCS-10085` | `10085` | PRCSENA FISCAL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:79374` | `Packages/IFCAP/Routines/PRCSEB1.m:46` | `blueprint/tools/plan/tiers.csv:442` | `AC-WP-IFCAP-PRCS` | VERIFIED |

#### The epic's first story, `ST-PRCS-1789`, spelled out

`1789` `PRCSPRF` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCS-1789-Ta` | Contract the option's exercised path — `PRCSPRF` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:13892`, `Packages/IFCAP/Routines/PRCSP1.m:42` and `blueprint/tools/plan/tiers.csv:24` | the contract row names the branch at `Packages/IFCAP/Routines/PRCSP1.m:42` and cites the routine line that carries it |
| `ST-PRCS-1789-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCS-1789-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCS-1789-Td` | Port the branch at `Packages/IFCAP/Routines/PRCSP1.m:42` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCSP1, PRCSUT, PRCSUT1` | `Packages/IFCAP/Routines/PRCSP1.m:42`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCS-1789-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCS` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:174` | `AC-WP-IFCAP-PRCS`'s pass bar holds for the story's package |

### 5.4 `WP-IFCAP-PRCP` — IFCAP PRCP option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCP` | `100` | `5` | `46` | `49` | `208` | `14792` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:634`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 8. — VERIFIED

- The third foundation and the family that holds the three GIP reports the tier rule was calibrated on — OPTION `9424` `PRCP DUE-IN ITEM REPORT`, OPTION `9388` `PRCP EMERGENCY STOCK REPORT` and OPTION `9469` `PRCP STOCK STATUS REPORT`, each `Tier 2` and each a `PASS` in `blueprint/tools/plan/tiers.csv:630-632`. They are the epic's reference stories for the template and queue boundaries. — VERIFIED
- `100` options over `5` `Tier 1`, `46` `Tier 2` and `49` `Tier 3`; `SEC-10` gates OPTION `13173`, whose story carries it. — VERIFIED

OPTION `13173` carries the inherited-risk task `ST-PRCP-13173-Tg`: `SEC-10` gates it — the parameter editor echoes a stored credential back to the terminal — so the task records, before the port, whether the port keeps the original's behaviour or refuses the branch (§4.6). — VERIFIED

The epic holds `100` stories: `5` on the `T1` template, `46` on `T2` with its boundary task, `49` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCP-9446` | `9446` | PRCP ISMS BALANCE TASKMAN | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:72545` | `Packages/IFCAP/Routines/PRCPSMB0.m:59` | `blueprint/tools/plan/tiers.csv:314` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9483` | `9483` | PRCP FMS REBUILD/RETRANSMIT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73098` | `Packages/IFCAP/Routines/PRCPUYN.m:16` | `blueprint/tools/plan/tiers.csv:346` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11835` | `11835` | PRCP SUPPLY STA ORDER BUILDER | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:99301` | `Packages/IFCAP/Routines/PRCPAGS1.m:19` | `blueprint/tools/plan/tiers.csv:563` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11836` | `11836` | PRCP NON-SS ORDER BUILDER | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:99308` | `Packages/IFCAP/Routines/PRCPAGS1.m:19` | `blueprint/tools/plan/tiers.csv:564` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-13173` | `13173` | PRCPLO CLO SYSTEM PARAM | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:112801` | `Packages/IFCAP/Routines/PRCPLO4.m:45` | `blueprint/tools/plan/tiers.csv:578` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9380` | `9380` | PRCP DISPLAY ITEM | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71587` | `Packages/IFCAP/Routines/PRCPRIT0.m:13` | `blueprint/tools/plan/tiers.csv:265` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9381` | `9381` | PRCP COMPREHENSIVE ITEM REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71596` | `Packages/IFCAP/Routines/PRCPRCOM.m:10` | `blueprint/tools/plan/tiers.csv:266` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9382` | `9382` | PRCP CATALOG/ORDER FORM PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71607` | `Packages/IFCAP/Routines/PRCPRCAT.m:52` | `blueprint/tools/plan/tiers.csv:267` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9383` | `9383` | PRCP PRINT ITEM ON DISTR INV | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71614` | `Packages/IFCAP/Routines/PRCPRCOM.m:10` | `blueprint/tools/plan/tiers.csv:268` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9388` | `9388` | PRCP EMERGENCY STOCK REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71710` | `Packages/IFCAP/Routines/PRCPREME.m:7` | `blueprint/tools/plan/tiers.csv:271` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9393` | `9393` | PRCP WHERE ITEM STOCKED REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71787` | `Packages/IFCAP/Routines/PRCPRSTK.m:9` | `blueprint/tools/plan/tiers.csv:275` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9395` | `9395` | PRCP INV CONTROL PARAM PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71809` | `Packages/IFCAP/Routines/PRCPRINV.m:11` | `blueprint/tools/plan/tiers.csv:276` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9396` | `9396` | PRCP POSTED STOCK ITEMS REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71819` | `Packages/IFCAP/Routines/PRCPRPOS.m:7` | `blueprint/tools/plan/tiers.csv:277` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9397` | `9397` | PRCP LAST PROC SOURCE REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71828` | `Packages/IFCAP/Routines/PRCPRLAS.m:6` | `blueprint/tools/plan/tiers.csv:278` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9398` | `9398` | PRCP TRANSACTION REG REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71838` | `Packages/IFCAP/Routines/PRCPRTRA.m:46` | `blueprint/tools/plan/tiers.csv:279` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9404` | `9404` | PRCP INACTIVE ITEMS REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71954` | `Packages/IFCAP/Routines/PRCPRIIR.m:16` | `blueprint/tools/plan/tiers.csv:281` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9405` | `9405` | PRCP USAGE DEMAND ITEM REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71965` | `Packages/IFCAP/Routines/PRCPRUSE.m:54` | `blueprint/tools/plan/tiers.csv:282` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9406` | `9406` | PRCP USAGE DEMAND ANALYSIS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:71980` | `Packages/IFCAP/Routines/PRCPRUS1.m:20` | `blueprint/tools/plan/tiers.csv:283` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9418` | `9418` | PRCP DUEIN CALCULATE/UPDATE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72166` | `Packages/IFCAP/Routines/PRCPRDI0.m:22` | `blueprint/tools/plan/tiers.csv:291` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9419` | `9419` | PRCP DUEOUT/OUTST TRAN CLEAN | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72189` | `Packages/IFCAP/Routines/PRCPWDOU.m:19` | `blueprint/tools/plan/tiers.csv:292` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9420` | `9420` | PRCP DUEOUT/OUTST TRAN REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72211` | `Packages/IFCAP/Routines/PRCPWDOR.m:9` | `blueprint/tools/plan/tiers.csv:293` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9422` | `9422` | PRCP KWZ REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72267` | `Packages/IFCAP/Routines/PRCPRKWZ.m:6` | `blueprint/tools/plan/tiers.csv:294` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9424` | `9424` | PRCP DUE-IN ITEM REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72298` | `Packages/IFCAP/Routines/PRCPRDIN.m:8` | `blueprint/tools/plan/tiers.csv:295` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9426` | `9426` | PRCP PACKAGING DISCREP PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72344` | `Packages/IFCAP/Routines/PRCPRPKG.m:11` | `blueprint/tools/plan/tiers.csv:296` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9428` | `9428` | PRCP PICK TKT REPRINT (POSTED) | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72377` | `Packages/IFCAP/Routines/PRCPRPIT.m:11` | `blueprint/tools/plan/tiers.csv:298` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9429` | `9429` | PRCP UNIT COSTING REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72384` | `Packages/IFCAP/Routines/PRCPRCOS.m:8` | `blueprint/tools/plan/tiers.csv:299` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9430` | `9430` | PRCP DIST HISTORY REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72392` | `Packages/IFCAP/Routines/PRCPRPDH.m:15` | `blueprint/tools/plan/tiers.csv:300` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9433` | `9433` | PRCPW ADJUST UNAPPROVE REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72420` | `Packages/IFCAP/Routines/PRCPAWR0.m:23` | `blueprint/tools/plan/tiers.csv:303` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9434` | `9434` | PRCPW ADJUST NONISSUE REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72427` | `Packages/IFCAP/Routines/PRCPRNON.m:11` | `blueprint/tools/plan/tiers.csv:304` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9437` | `9437` | PRCP VOUCHER SUMMARY REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72463` | `Packages/IFCAP/Routines/PRCPRVSR.m:11` | `blueprint/tools/plan/tiers.csv:305` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9440` | `9440` | PRCP ISMS BALANCE UPDATE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72483` | `Packages/IFCAP/Routines/PRCPSMB0.m:22` | `blueprint/tools/plan/tiers.csv:308` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9444` | `9444` | PRCPW PHYSICAL COUNT FORM | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72531` | `Packages/IFCAP/Routines/PRCPRPHW.m:37` | `blueprint/tools/plan/tiers.csv:312` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9445` | `9445` | PRCP PHYSICAL COUNT FORM | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72537` | `Packages/IFCAP/Routines/PRCPRPHP.m:37` | `blueprint/tools/plan/tiers.csv:313` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9450` | `9450` | PRCP CC DEFINITION REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72595` | `Packages/IFCAP/Routines/PRCPCRDC.m:11` | `blueprint/tools/plan/tiers.csv:318` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9454` | `9454` | PRCP IK DEFINITION REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72654` | `Packages/IFCAP/Routines/PRCPCRDK.m:12` | `blueprint/tools/plan/tiers.csv:320` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9457` | `9457` | PRCP CC/IK LOCATOR REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72700` | `Packages/IFCAP/Routines/PRCPCRLO.m:9` | `blueprint/tools/plan/tiers.csv:323` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9460` | `9460` | PRCP AVAILABILITY LISTING | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72749` | `Packages/IFCAP/Routines/PRCPRAVL.m:16` | `blueprint/tools/plan/tiers.csv:325` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9461` | `9461` | PRCP INVENTORY SALES REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72777` | `Packages/IFCAP/Routines/PRCPRISR.m:19` | `blueprint/tools/plan/tiers.csv:326` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9462` | `9462` | PRCP ADJUSTMENT VOUCHER RECAP | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72802` | `Packages/IFCAP/Routines/PRCPRADJ.m:15` | `blueprint/tools/plan/tiers.csv:327` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9463` | `9463` | PRCP COST TREND ANALYSIS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72827` | `Packages/IFCAP/Routines/PRCPRCTA.m:18` | `blueprint/tools/plan/tiers.csv:328` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9465` | `9465` | PRCP SUBSTITUTE LISTING | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72866` | `Packages/IFCAP/Routines/PRCPRSUB.m:10` | `blueprint/tools/plan/tiers.csv:330` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9466` | `9466` | PRCP ABBREVIATED ITEM REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72879` | `Packages/IFCAP/Routines/PRCPRAIR.m:12` | `blueprint/tools/plan/tiers.csv:331` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9467` | `9467` | PRCP CONVERSION FACTOR REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72895` | `Packages/IFCAP/Routines/PRCPRCFR.m:13` | `blueprint/tools/plan/tiers.csv:332` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9468` | `9468` | PRCP QUANTITY DISTRIBUTION | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72913` | `Packages/IFCAP/Routines/PRCPRQDR.m:20` | `blueprint/tools/plan/tiers.csv:333` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9469` | `9469` | PRCP STOCK STATUS REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72936` | `Packages/IFCAP/Routines/PRCPRSSR.m:31` | `blueprint/tools/plan/tiers.csv:334` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9472` | `9472` | PRCP CC OPCODE-CC LINK REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:72987` | `Packages/IFCAP/Routines/PRCPCROC.m:10` | `blueprint/tools/plan/tiers.csv:337` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9479` | `9479` | PRCP GRAPH USAGE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73069` | `Packages/IFCAP/Routines/PRCPRGRA.m:14` | `blueprint/tools/plan/tiers.csv:342` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9480` | `9480` | PRCP PATIENT DISTR COST REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73075` | `Packages/IFCAP/Routines/PRCPRPC2.m:20` | `blueprint/tools/plan/tiers.csv:343` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-13172` | `13172` | PRCPLO CLO GIP OPTION | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:112786` | `Packages/IFCAP/Routines/PRCPLO3.m:14` | `blueprint/tools/plan/tiers.csv:577` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-13429` | `13429` | PRCP ON-DEMAND AUDIT REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:117717` | `Packages/IFCAP/Routines/PRCPRODA.m:46` | `blueprint/tools/plan/tiers.csv:584` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-13430` | `13430` | PRCP ON-DEMAND CONFLICT REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:117725` | `Packages/IFCAP/Routines/PRCPRODM.m:40` | `blueprint/tools/plan/tiers.csv:585` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-7539` | `7539` | PRCP PURGE AUTOMATIC RUN | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55600` | `Packages/IFCAP/Routines/PRCPXDIS.m:14` | `blueprint/tools/plan/tiers.csv:238` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-7542` | `7542` | PRCP OPEN BALANCES TASKMAN SET | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55608` | `Packages/IFCAP/Routines/PRCPUBAL.m:48` | `blueprint/tools/plan/tiers.csv:239` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9379` | `9379` | PRCP EDIT INVENTORY ITEMS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71574` | `Packages/IFCAP/Routines/PRCPULOC.m:34` | `blueprint/tools/plan/tiers.csv:264` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9385` | `9385` | PRCP RECEIVE PURCHASE ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71665` | `Packages/IFCAP/Routines/PRCPULOC.m:44` | `blueprint/tools/plan/tiers.csv:269` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9387` | `9387` | PRCP PURGE TRANS REGISTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71700` | `Packages/IFCAP/Routines/PRCPXTRA.m:14` | `blueprint/tools/plan/tiers.csv:270` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9389` | `9389` | PRCP PURGE USAGE/DISTRIBUTION | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71726` | `Packages/IFCAP/Routines/PRCPXUSE.m:15` | `blueprint/tools/plan/tiers.csv:272` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9390` | `9390` | PRCP PURGE DISTRIBUTION HIST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71736` | `Packages/IFCAP/Routines/PRCPXDIS.m:14` | `blueprint/tools/plan/tiers.csv:273` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9391` | `9391` | PRCP INVPT PARAM ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71744` | `Packages/IFCAP/Routines/PRCPULOC.m:34` | `blueprint/tools/plan/tiers.csv:274` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9402` | `9402` | PRCP PURGE RECEIPTS HISTORY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71926` | `Packages/IFCAP/Routines/PRCPXREC.m:15` | `blueprint/tools/plan/tiers.csv:280` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9407` | `9407` | PRCP RECEIVE ISSUE BOOK ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:71995` | `Packages/IFCAP/Routines/PRCPULOC.m:34` | `blueprint/tools/plan/tiers.csv:284` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9409` | `9409` | PRCP EDIT DISTR PT ITEMS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72023` | `Packages/IFCAP/Routines/PRCPEITD.m:29` | `blueprint/tools/plan/tiers.csv:285` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9410` | `9410` | PRCP POST ISSUE BOOK ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72032` | `Packages/IFCAP/Routines/PRCPWPLM.m:27` | `blueprint/tools/plan/tiers.csv:286` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9414` | `9414` | PRCP DIST ORDER SECOND DUEINS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72135` | `Packages/IFCAP/Routines/PRCPUDUE.m:20` | `blueprint/tools/plan/tiers.csv:287` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9415` | `9415` | PRCP NIGHTLY EMER STK LVL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72142` | `Packages/IFCAP/Routines/PRCPUEMS.m:6` | `blueprint/tools/plan/tiers.csv:288` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9416` | `9416` | PRCP COPY PRIMARY TO SECONDARY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72154` | `Packages/IFCAP/Routines/PRCPECPP.m:80` | `blueprint/tools/plan/tiers.csv:289` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9417` | `9417` | PRCP COPY SECOND TO SECOND | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72160` | `Packages/IFCAP/Routines/PRCPECPS.m:92` | `blueprint/tools/plan/tiers.csv:290` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9427` | `9427` | PRCP2 AUTOGENERATE SECONDARY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72351` | `Packages/IFCAP/Routines/PRCPAGS2.m:29` | `blueprint/tools/plan/tiers.csv:297` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9431` | `9431` | PRCPW ADJUST QUANTITY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72400` | `Packages/IFCAP/Routines/PRCPAWI1.m:42` | `blueprint/tools/plan/tiers.csv:301` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9432` | `9432` | PRCPW ADJUST APPROVAL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72410` | `Packages/IFCAP/Routines/PRCPAWAP.m:43` | `blueprint/tools/plan/tiers.csv:302` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9438` | `9438` | PRCP DIST ORDER PRIM DUEOUTS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72469` | `Packages/IFCAP/Routines/PRCPUDUE.m:20` | `blueprint/tools/plan/tiers.csv:306` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9439` | `9439` | PRCP DIST COST EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72476` | `Packages/IFCAP/Routines/PRCPUCC.m:34` | `blueprint/tools/plan/tiers.csv:307` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9441` | `9441` | PRCP AUTOGENERATE PRIM/WHSE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72491` | `Packages/IFCAP/Routines/PRCPAGP2.m:30` | `blueprint/tools/plan/tiers.csv:309` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9442` | `9442` | PRCP GROUP CATEGORY EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72519` | `Packages/IFCAP/Routines/PRCPEGRP.m:9` | `blueprint/tools/plan/tiers.csv:310` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9443` | `9443` | PRCP STORAGE LOCATION EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72525` | `Packages/IFCAP/Routines/PRCPESTO.m:9` | `blueprint/tools/plan/tiers.csv:311` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9447` | `9447` | PRCP CC ENTER/EDIT DEFINITION | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72556` | `Packages/IFCAP/Routines/PRCPCED0.m:23` | `blueprint/tools/plan/tiers.csv:315` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9448` | `9448` | PRCP CC ASSEMBLE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72564` | `Packages/IFCAP/Routines/PRCPCASC.m:50` | `blueprint/tools/plan/tiers.csv:316` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9449` | `9449` | PRCP CC DISASSEMBLE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72584` | `Packages/IFCAP/Routines/PRCPCDIC.m:51` | `blueprint/tools/plan/tiers.csv:317` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9453` | `9453` | PRCP IK ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72645` | `Packages/IFCAP/Routines/PRCPCED0.m:13` | `blueprint/tools/plan/tiers.csv:319` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9455` | `9455` | PRCP IK ASSEMBLE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72668` | `Packages/IFCAP/Routines/PRCPCASK.m:55` | `blueprint/tools/plan/tiers.csv:321` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9456` | `9456` | PRCP IK DISASSEMBLE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72689` | `Packages/IFCAP/Routines/PRCPULOC.m:34` | `blueprint/tools/plan/tiers.csv:322` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9459` | `9459` | PRCP SURGERY ORDER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72738` | `Packages/IFCAP/Routines/PRCPOPD.m:54` | `blueprint/tools/plan/tiers.csv:324` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9464` | `9464` | PRCP DIETETIC COST REPORT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72858` | `Packages/IFCAP/Routines/PRCPXTRM.m:54` | `blueprint/tools/plan/tiers.csv:329` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9470` | `9470` | PRCP DAYS STOCK ON HAND REPORT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72953` | `Packages/IFCAP/Routines/PRCPRSOH.m:81` | `blueprint/tools/plan/tiers.csv:335` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9471` | `9471` | PRCP CC LINK OPCODES | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:72979` | `Packages/IFCAP/Routines/PRCPCED0.m:34` | `blueprint/tools/plan/tiers.csv:336` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9473` | `9473` | PRCP DIST ORDER PROCESSING | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73002` | `Packages/IFCAP/Routines/PRCPOPUS.m:58` | `blueprint/tools/plan/tiers.csv:338` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9474` | `9474` | PRCP AUTOMATIC LEVEL SETTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73009` | `Packages/IFCAP/Routines/PRCPRAL1.m:59` | `blueprint/tools/plan/tiers.csv:339` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9475` | `9475` | PRCP EDIT MASTER ITEM FILE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73018` | `Packages/IFCAP/Routines/PRCPE441.m:10` | `blueprint/tools/plan/tiers.csv:340` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9476` | `9476` | PRCP INQUIRE FILE ENTRIES | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73025` | `Packages/IFCAP/Routines/PRCPOPUS.m:58` | `blueprint/tools/plan/tiers.csv:341` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9481` | `9481` | PRCP PPM INVPT PARAM E/E | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73082` | `Packages/IFCAP/Routines/PRCPULOC.m:34` | `blueprint/tools/plan/tiers.csv:344` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-9482` | `9482` | PRCP DIST ORDER LIST TO/FROM | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73087` | `Packages/IFCAP/Routines/PRCPOPR.m:29` | `blueprint/tools/plan/tiers.csv:345` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11776` | `11776` | PRCP CONVERT SECONDARY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:98869` | `Packages/IFCAP/Routines/PRCPCSP1.m:11` | `blueprint/tools/plan/tiers.csv:558` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11777` | `11777` | PRCP UNDO CONVERSION | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:98883` | `Packages/IFCAP/Routines/PRCPCSPX.m:30` | `blueprint/tools/plan/tiers.csv:559` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11832` | `11832` | PRCP REMOVE SS FROM DIST ORD | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:99278` | `Packages/IFCAP/Routines/PRCPOPR.m:95` | `blueprint/tools/plan/tiers.csv:560` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11833` | `11833` | PRCP SS QTY DISCREPANCIES | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:99286` | `Packages/IFCAP/Routines/PRCPHLQU.m:14` | `blueprint/tools/plan/tiers.csv:561` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11834` | `11834` | PRCP2 SUPPLY STATION TXN RUN | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:99294` | `Packages/IFCAP/Routines/PRCPHL70.m:47` | `blueprint/tools/plan/tiers.csv:562` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11837` | `11837` | PRCP UPDATE SUPPLY STA ITEMS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:99315` | `Packages/IFCAP/Routines/PRCPHLFM.m:57` | `blueprint/tools/plan/tiers.csv:565` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11964` | `11964` | PRCP LET STAFF REPLACE QOH | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:101153` | `Packages/IFCAP/Routines/PRCPSSQA.m:35` | `blueprint/tools/plan/tiers.csv:567` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-11965` | `11965` | PRCP REPLACE ON-HAND INVENTORY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:101161` | `Packages/IFCAP/Routines/PRCPSSQT.m:39` | `blueprint/tools/plan/tiers.csv:568` | `AC-WP-IFCAP-PRCP` | VERIFIED |
| `ST-PRCP-13428` | `13428` | PRCP ON-DEMAND USERS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:117710` | `Packages/IFCAP/Routines/PRCPAODI.m:94` | `blueprint/tools/plan/tiers.csv:583` | `AC-WP-IFCAP-PRCP` | VERIFIED |

#### The epic's first story, `ST-PRCP-9446`, spelled out

`9446` `PRCP ISMS BALANCE TASKMAN` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCP-9446-Ta` | Contract the option's exercised path — `PRCP ISMS BALANCE TASKMAN` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:72545`, `Packages/IFCAP/Routines/PRCPSMB0.m:59` and `blueprint/tools/plan/tiers.csv:314` | the contract row names the branch at `Packages/IFCAP/Routines/PRCPSMB0.m:59` and cites the routine line that carries it |
| `ST-PRCP-9446-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCP-9446-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCP-9446-Td` | Port the branch at `Packages/IFCAP/Routines/PRCPSMB0.m:59` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCPSMB0, PRCPSMB1, PRCPSMCS, PRCPUX1` | `Packages/IFCAP/Routines/PRCPSMB0.m:59`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCP-9446-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCP` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:172` | `AC-WP-IFCAP-PRCP`'s pass bar holds for the story's package |

### 5.5 `WP-IFCAP-PRCO` — IFCAP PRCO option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCO` | `5` | `0` | `4` | `1` | `15` | `1654` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:633`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 9. — VERIFIED

- A consumer of the foundations: `5` options, `4` of them `Tier 2` and one `Tier 3`, over `15` closure routines. It follows `PRCF`, `PRCS` and `PRCP` at step 9, and `WP-IFCAP-PRCH` sends `10` edges into it (`blueprint/plan/13-implementation-sequencing.md:280`), so it is placed after the packages it consumes rather than before them. — INFERRED

The epic holds `5` stories: `0` on the `T1` template, `4` on `T2` with its boundary task, `1` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCO-9689` | `9689` | PRCO VRQ REVIEW | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:74684` | `Packages/IFCAP/Routines/PRCORV.m:12` | `blueprint/tools/plan/tiers.csv:403` | `AC-WP-IFCAP-PRCO` | VERIFIED |
| `ST-PRCO-10286` | `10286` | PRCO EDI REPORTS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:81267` | `Packages/IFCAP/Routines/PRCOER.m:22` | `blueprint/tools/plan/tiers.csv:504` | `AC-WP-IFCAP-PRCO` | VERIFIED |
| `ST-PRCO-11174` | `11174` | PRCO AR VENDOR EDIT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:92627` | `Packages/IFCAP/Routines/PRCOVL.m:17` | `blueprint/tools/plan/tiers.csv:549` | `AC-WP-IFCAP-PRCO` | VERIFIED |
| `ST-PRCO-11175` | `11175` | PRCO AR SUPPLY VENDOR EDIT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:92641` | `Packages/IFCAP/Routines/PRCOVL.m:17` | `blueprint/tools/plan/tiers.csv:550` | `AC-WP-IFCAP-PRCO` | VERIFIED |
| `ST-PRCO-7036` | `7036` | PRCO EDI RETRAN | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:51963` | `Packages/IFCAP/Routines/PRCOPHA.m:11` | `blueprint/tools/plan/tiers.csv:235` | `AC-WP-IFCAP-PRCO` | VERIFIED |

#### The epic's first story, `ST-PRCO-9689`, spelled out

`9689` `PRCO VRQ REVIEW` is the epic's first story and takes the `T2` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCO-9689-Ta` | Contract the option's exercised path — `PRCO VRQ REVIEW` at tier `T2` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:74684`, `Packages/IFCAP/Routines/PRCORV.m:12` and `blueprint/tools/plan/tiers.csv:403` | the contract row names the branch at `Packages/IFCAP/Routines/PRCORV.m:12` and cites the routine line that carries it |
| `ST-PRCO-9689-Tb2` | Fix the facility boundary: name which lines run in Rust and which stay a FileMan facility in M, per line group, and record it against the option | `blueprint/plan/13-implementation-sequencing.md:82`; `rust/ifcap-po-inquiry/SPEC.md:1266` | the boundary is stated per line group in the contract row |
| `ST-PRCO-9689-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCO-9689-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCO-9689-Td` | Port the branch at `Packages/IFCAP/Routines/PRCORV.m:12` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCORV` | `Packages/IFCAP/Routines/PRCORV.m:12`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCO-9689-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCO` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:171` | `AC-WP-IFCAP-PRCO`'s pass bar holds for the story's package |

### 5.6 `WP-IFCAP-PRCB` — IFCAP PRCB option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCB` | `52` | `5` | `28` | `19` | `56` | `3985` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:625`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 9. — VERIFIED

- The largest consumer: `52` options over `5` `Tier 1`, `28` `Tier 2` and `19` `Tier 3`, sending `107` edges into five packages (`blueprint/plan/13-implementation-sequencing.md:92`), so it follows every package it calls. — INFERRED

The epic holds `52` stories: `5` on the `T1` template, `28` on `T2` with its boundary task, `19` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCB-4390` | `4390` | PRCB CC ADD/EDIT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:31522` | `Packages/IFCAP/Routines/PRCFYN.m:11` | `blueprint/tools/plan/tiers.csv:175` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9486` | `9486` | PRCB BOC ADD/EDIT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73127` | `Packages/IFCAP/Routines/PRCFYN.m:11` | `blueprint/tools/plan/tiers.csv:348` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9521` | `9521` | PRCB FMS DOCUMENT INQUIRY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73429` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:371` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9522` | `9522` | PRCB FMS REJECTED DOC PROCESS | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73434` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:372` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-10084` | `10084` | PRCB MONTHLY ACCRUAL | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:79360` | `Packages/IFCAP/Routines/PRCB1F.m:7` | `blueprint/tools/plan/tiers.csv:441` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4347` | `4347` | PRCB PRINT RANGE OF TRANS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31054` | `Packages/IFCAP/Routines/PRCBP.m:12` | `blueprint/tools/plan/tiers.csv:151` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4349` | `4349` | PRCB PRINT TDA | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31070` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:153` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4350` | `4350` | PRCB APPROP SUMMARY (DETAIL) | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31075` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:154` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4356` | `4356` | PRCB APPROP SUMMARY (TOTALS) | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31151` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:159` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4358` | `4358` | PRCB FTEE SUM BY APPRO | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31162` | `Packages/IFCAP/Routines/PRCBP.m:123` | `blueprint/tools/plan/tiers.csv:161` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4360` | `4360` | PRCB RECALCULATE ALL FCP | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31188` | `Packages/IFCAP/Routines/PRCBRCP.m:6` | `blueprint/tools/plan/tiers.csv:162` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4361` | `4361` | PRCB CPA RUNNING BALANCE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31202` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:163` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4374` | `4374` | PRCB CC LISTING | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31409` | `Packages/IFCAP/Routines/PRCBCC.m:51` | `blueprint/tools/plan/tiers.csv:167` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4391` | `4391` | PRCB BUDGET 1ST QTR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31528` | `Packages/IFCAP/Routines/PRCBP1.m:22` | `blueprint/tools/plan/tiers.csv:176` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4392` | `4392` | PRCB BUDGET 2ND QTR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31534` | `Packages/IFCAP/Routines/PRCBP1.m:22` | `blueprint/tools/plan/tiers.csv:177` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4393` | `4393` | PRCB BUDGET 3RD QTR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31540` | `Packages/IFCAP/Routines/PRCBP1.m:22` | `blueprint/tools/plan/tiers.csv:178` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4394` | `4394` | PRCB BUDGET 4TH QTR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31546` | `Packages/IFCAP/Routines/PRCBP1.m:22` | `blueprint/tools/plan/tiers.csv:179` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4395` | `4395` | PRCB BUDGET OCT - MARCH | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31553` | `Packages/IFCAP/Routines/PRCBP1.m:22` | `blueprint/tools/plan/tiers.csv:180` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4396` | `4396` | PRCB BUDGET APR - SEP | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31559` | `Packages/IFCAP/Routines/PRCBP1.m:22` | `blueprint/tools/plan/tiers.csv:181` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4397` | `4397` | PRCB BUDGET COMPLETE YEAR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:31565` | `Packages/IFCAP/Routines/PRCBP1.m:22` | `blueprint/tools/plan/tiers.csv:182` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9489` | `9489` | PRCB CC LISTING/W BOC | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73147` | `Packages/IFCAP/Routines/PRCBCC.m:54` | `blueprint/tools/plan/tiers.csv:351` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9490` | `9490` | PRCB BOCT LISTING | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73154` | `Packages/IFCAP/Routines/PRCBSA.m:45` | `blueprint/tools/plan/tiers.csv:352` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9509` | `9509` | PRCB ROLLOVER FCP BALANCE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73330` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:367` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9518` | `9518` | PRCB COMMIT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73408` | `Packages/IFCAP/Routines/PRCBBUL.m:43` | `blueprint/tools/plan/tiers.csv:368` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9648` | `9648` | PRCB CARRY FORWARD QUARTERLY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:74201` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:398` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9649` | `9649` | PRCB RPT FISCAL PENDING ACTION | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:74206` | `Packages/IFCAP/Routines/PRCB2A.m:19` | `blueprint/tools/plan/tiers.csv:399` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9650` | `9650` | PRCB RPT ENTERED, NOT APP REQS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:74213` | `Packages/IFCAP/Routines/PRCB2B.m:51` | `blueprint/tools/plan/tiers.csv:400` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9651` | `9651` | PRCS RPT ENTERED, NOT APP REQS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:74218` | `Packages/IFCAP/Routines/PRCB2B.m:51` | `blueprint/tools/plan/tiers.csv:401` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-10647` | `10647` | PRCB YEAR TO DATE ACCRUAL | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:85041` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:541` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-12699` | `12699` | PRCB FCP LIST CC | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:108293` | `Packages/IFCAP/Routines/PRCB1A3.m:13` | `blueprint/tools/plan/tiers.csv:572` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-12700` | `12700` | PRCB FCP LIST EXCP | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:108297` | `Packages/IFCAP/Routines/PRCB1A3.m:51` | `blueprint/tools/plan/tiers.csv:573` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-12701` | `12701` | PRCB FCP USER COPY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:108303` | `Packages/IFCAP/Routines/PRCB1A4.m:26` | `blueprint/tools/plan/tiers.csv:574` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-15020` | `15020` | PRCB YTD ACCRUAL EXTRACT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:137662` | `Packages/IFCAP/Routines/PRCB1GE.m:34` | `blueprint/tools/plan/tiers.csv:610` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4348` | `4348` | PRCB PRINT SELECTED FCP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31063` | `Packages/IFCAP/Routines/PRCBP.m:94` | `blueprint/tools/plan/tiers.csv:152` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4351` | `4351` | PRCB ADD NEW TRANSACTION | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31080` | `Packages/IFCAP/Routines/PRCBE.m:11` | `blueprint/tools/plan/tiers.csv:155` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4352` | `4352` | PRCB EDIT UNRELEASED TRANS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31090` | `Packages/IFCAP/Routines/PRCBE.m:31` | `blueprint/tools/plan/tiers.csv:156` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4354` | `4354` | PRCB FCP ADD/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31134` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:157` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4355` | `4355` | PRCB RELEASE TRANSACTIONS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31144` | `Packages/IFCAP/Routines/PRCBE.m:31` | `blueprint/tools/plan/tiers.csv:158` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4357` | `4357` | PRCB DELETE UNRELEASED TRANS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31156` | `Packages/IFCAP/Routines/PRCBE.m:41` | `blueprint/tools/plan/tiers.csv:160` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4362` | `4362` | PRCB ENTER CEILING TRANS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31208` | `Packages/IFCAP/Routines/PRCBR2.m:7` | `blueprint/tools/plan/tiers.csv:164` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4368` | `4368` | PRCB CC REACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31398` | `Packages/IFCAP/Routines/PRCBCC.m:8` | `blueprint/tools/plan/tiers.csv:165` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4369` | `4369` | PRCB CC DEACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31404` | `Packages/IFCAP/Routines/PRCBCC.m:12` | `blueprint/tools/plan/tiers.csv:166` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4378` | `4378` | PRCB FCP REACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31432` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:168` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4379` | `4379` | PRCB FCP DEACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31438` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:169` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4381` | `4381` | PRCB GENERATE CODE SHEETS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31458` | `Packages/IFCAP/Routines/PRCBCS.m:5` | `blueprint/tools/plan/tiers.csv:171` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4382` | `4382` | PRCB MULTIPLE CREATE/POST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31465` | `Packages/IFCAP/Routines/PRCBMT.m:28` | `blueprint/tools/plan/tiers.csv:172` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4383` | `4383` | PRCB MULTIPLE POST/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31474` | `Packages/IFCAP/Routines/PRCBMT.m:28` | `blueprint/tools/plan/tiers.csv:173` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4385` | `4385` | PRCB SINGLE TRANSFER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31491` | `Packages/IFCAP/Routines/PRCBSTF.m:7` | `blueprint/tools/plan/tiers.csv:174` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-4399` | `4399` | PRCB BUDGET DISTRIBUTION | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:31593` | `Packages/IFCAP/Routines/PRCBE0.m:16` | `blueprint/tools/plan/tiers.csv:183` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9487` | `9487` | PRCB BOC DEACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73137` | `Packages/IFCAP/Routines/PRCBSA.m:12` | `blueprint/tools/plan/tiers.csv:349` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9488` | `9488` | PRCB BOC REACTIVATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73142` | `Packages/IFCAP/Routines/PRCBSA.m:8` | `blueprint/tools/plan/tiers.csv:350` | `AC-WP-IFCAP-PRCB` | VERIFIED |
| `ST-PRCB-9559` | `9559` | PRCB FCP RESET YEARLY ACC ELE. | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73596` | `Packages/IFCAP/Routines/PRCB1D.m:71` | `blueprint/tools/plan/tiers.csv:384` | `AC-WP-IFCAP-PRCB` | VERIFIED |

#### The epic's first story, `ST-PRCB-4390`, spelled out

`4390` `PRCB CC ADD/EDIT` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCB-4390-Ta` | Contract the option's exercised path — `PRCB CC ADD/EDIT` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:31522`, `Packages/IFCAP/Routines/PRCFYN.m:11` and `blueprint/tools/plan/tiers.csv:175` | the contract row names the branch at `Packages/IFCAP/Routines/PRCFYN.m:11` and cites the routine line that carries it |
| `ST-PRCB-4390-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCB-4390-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCB-4390-Td` | Port the branch at `Packages/IFCAP/Routines/PRCFYN.m:11` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCBCC, PRCFYN` | `Packages/IFCAP/Routines/PRCFYN.m:11`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCB-4390-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCB` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:163` | `AC-WP-IFCAP-PRCB`'s pass bar holds for the story's package |

### 5.7 `WP-IFCAP-PRCV` — IFCAP PRCV option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCV` | `2` | `0` | `0` | `2` | `4` | `837` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:638`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 9. — VERIFIED

- `2` options, both `Tier 3`, over `4` closure routines: the smallest epic that still has a closure, and the one where a write path is the whole of the work. — VERIFIED

The epic holds `2` stories: `0` on the `T1` template, `0` on `T2` with its boundary task, `2` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCV-13346` | `13346` | PRCV ITEM UPDATE TO DYNAMED | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:116695` | `Packages/IFCAP/Routines/PRCVIT.m:25` | `blueprint/tools/plan/tiers.csv:580` | `AC-WP-IFCAP-PRCV` | VERIFIED |
| `ST-PRCV-13347` | `13347` | PRCV VENDOR UPDATE TO DYNAMED | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:116704` | `Packages/IFCAP/Routines/PRCVNDR.m:17` | `blueprint/tools/plan/tiers.csv:581` | `AC-WP-IFCAP-PRCV` | VERIFIED |

#### The epic's first story, `ST-PRCV-13346`, spelled out

`13346` `PRCV ITEM UPDATE TO DYNAMED` is the epic's first story and takes the `T3` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCV-13346-Ta` | Contract the option's exercised path — `PRCV ITEM UPDATE TO DYNAMED` at tier `T3` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:116695`, `Packages/IFCAP/Routines/PRCVIT.m:25` and `blueprint/tools/plan/tiers.csv:580` | the contract row names the branch at `Packages/IFCAP/Routines/PRCVIT.m:25` and cites the routine line that carries it |
| `ST-PRCV-13346-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCV-13346-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCV-13346-Td` | Port the branch at `Packages/IFCAP/Routines/PRCVIT.m:25` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCVIMF, PRCVIT` | `Packages/IFCAP/Routines/PRCVIT.m:25`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCV-13346-Tb3` | Prove the port does not become a second writer: the entry point takes the store by reference, no added line calls `std::fs`, `std::net` or `std::process`, and the write path stays in M | `blueprint/plan/08-acceptance-criteria.md:151`; `rust/ifcap-po-inquiry/src/inquiry.rs:156` | class B's pass bar holds and the capture set's diff is empty |
| `ST-PRCV-13346-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCV` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:176` | `AC-WP-IFCAP-PRCV`'s pass bar holds for the story's package |

### 5.8 `WP-IFCAP-PRCE` — IFCAP PRCE option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCE` | `14` | `1` | `2` | `11` | `65` | `5109` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:627`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 10. — VERIFIED

- The heaviest consumer of the foundations — `156` edges into four packages — with `14` options over `1` `Tier 1`, `2` `Tier 2` and `11` `Tier 3`. It follows its callees at step 10. — INFERRED

The epic holds `14` stories: `1` on the `T1` template, `2` on `T2` with its boundary task, `11` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCE-7579` | `7579` | PRCEC PRINT 1358 | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:55857` | `Packages/IFCAP/Routines/PRCE58P.m:1` | `blueprint/tools/plan/tiers.csv:260` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7567` | `7567` | PRCEF DISPLAY/PRINT 1358 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:55765` | `Packages/IFCAP/Routines/PRCE58P.m:17` | `blueprint/tools/plan/tiers.csv:253` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7578` | `7578` | PRCEC OPEN 1358S | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:55851` | `Packages/IFCAP/Routines/PRCEOPN.m:10` | `blueprint/tools/plan/tiers.csv:259` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7552` | `7552` | PRCEF RETURN TO SERVICE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55633` | `Packages/IFCAP/Routines/PRCEFIS1.m:16` | `blueprint/tools/plan/tiers.csv:242` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7555` | `7555` | PRCEF OBLIGATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55679` | `Packages/IFCAP/Routines/PRCEOB1.m:29` | `blueprint/tools/plan/tiers.csv:243` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7556` | `7556` | PRCEF ADJUST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55685` | `Packages/IFCAP/Routines/PRCFFU6.m:80` | `blueprint/tools/plan/tiers.csv:244` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7557` | `7557` | PRCEF LIQUIDATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55691` | `Packages/IFCAP/Routines/PRCELIQ.m:29` | `blueprint/tools/plan/tiers.csv:245` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7559` | `7559` | PRCEC NEW | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55721` | `Packages/IFCAP/Routines/PRCEN.m:36` | `blueprint/tools/plan/tiers.csv:246` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7560` | `7560` | PRCEC EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55728` | `Packages/IFCAP/Routines/PRCEN.m:77` | `blueprint/tools/plan/tiers.csv:247` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7561` | `7561` | PRCEC AUTHORIZATION | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55734` | `Packages/IFCAP/Routines/PRCEAU.m:37` | `blueprint/tools/plan/tiers.csv:248` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7562` | `7562` | PRCEC DAILY ACTIVITY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55740` | `Packages/IFCAP/Routines/PRCEAU1.m:29` | `blueprint/tools/plan/tiers.csv:249` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7563` | `7563` | PRCEC ADJUST | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55746` | `Packages/IFCAP/Routines/PRCEADJ.m:111` | `blueprint/tools/plan/tiers.csv:250` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7564` | `7564` | PRCEF CLOSE 1358 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55753` | `Packages/IFCAP/Routines/PRCHSTAT.m:20` | `blueprint/tools/plan/tiers.csv:251` | `AC-WP-IFCAP-PRCE` | VERIFIED |
| `ST-PRCE-7565` | `7565` | PRCEF REOPEN 1358 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:55759` | `Packages/IFCAP/Routines/PRCHSTAT.m:20` | `blueprint/tools/plan/tiers.csv:252` | `AC-WP-IFCAP-PRCE` | VERIFIED |

#### The epic's first story, `ST-PRCE-7579`, spelled out

`7579` `PRCEC PRINT 1358` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCE-7579-Ta` | Contract the option's exercised path — `PRCEC PRINT 1358` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:55857`, `Packages/IFCAP/Routines/PRCE58P.m:1` and `blueprint/tools/plan/tiers.csv:260` | the contract row names the branch at `Packages/IFCAP/Routines/PRCE58P.m:1` and cites the routine line that carries it |
| `ST-PRCE-7579-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCE-7579-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCE-7579-Td` | Port the branch at `Packages/IFCAP/Routines/PRCE58P.m:1` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCE58P, PRCSUT, PRCSUT1` | `Packages/IFCAP/Routines/PRCE58P.m:1`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCE-7579-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCE` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:165` | `AC-WP-IFCAP-PRCE`'s pass bar holds for the story's package |

### 5.9 `WP-IFCAP-PRCG` — IFCAP PRCG option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCG` | `8` | `1` | `1` | `6` | `17` | `1042` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:629`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 11. — VERIFIED

- `8` options over `1` `Tier 1`, `1` `Tier 2` and `6` `Tier 3`, following `PRCE` on its single edge. Small enough that its first `Tier 1` story is the one that ports the routine the rest of the family calls. — INFERRED

The epic holds `8` stories: `1` on the `T1` template, `1` on `T2` with its boundary task, `6` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCG-10098` | `10098` | PRCG ARCHIVE IFCAP RECORDS | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:79497` | `Packages/IFCAP/Routines/PRCFSITE.m:20` | `blueprint/tools/plan/tiers.csv:445` | `AC-WP-IFCAP-PRCG` | VERIFIED |
| `ST-PRCG-10097` | `10097` | PRCG ARCHIVE FIND | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:79489` | `Packages/IFCAP/Routines/PRCFQ.m:8` | `blueprint/tools/plan/tiers.csv:444` | `AC-WP-IFCAP-PRCG` | VERIFIED |
| `ST-PRCG-10096` | `10096` | PRCG PURGEMASTER (TASKMANAGER) | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:79482` | `Packages/IFCAP/Routines/PRCGPM1.m:18` | `blueprint/tools/plan/tiers.csv:443` | `AC-WP-IFCAP-PRCG` | VERIFIED |
| `ST-PRCG-10099` | `10099` | PRCG LOAD PURGEMASTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:79504` | `Packages/IFCAP/Routines/PRCGPM1.m:18` | `blueprint/tools/plan/tiers.csv:446` | `AC-WP-IFCAP-PRCG` | VERIFIED |
| `ST-PRCG-11746` | `11746` | PRCG LOAD 442 PURGEMASTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:98658` | `Packages/IFCAP/Routines/PRCG237Q.m:90` | `blueprint/tools/plan/tiers.csv:556` | `AC-WP-IFCAP-PRCG` | VERIFIED |
| `ST-PRCG-11775` | `11775` | PRCG LOAD 410 PURGEMASTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:98860` | `Packages/IFCAP/Routines/PRCGPM1.m:18` | `blueprint/tools/plan/tiers.csv:557` | `AC-WP-IFCAP-PRCG` | VERIFIED |
| `ST-PRCG-13375` | `13375` | PRCG LOAD 417 PURGMASTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:117021` | `Packages/IFCAP/Routines/PRCGPM1.m:18` | `blueprint/tools/plan/tiers.csv:582` | `AC-WP-IFCAP-PRCG` | VERIFIED |
| `ST-PRCG-13684` | `13684` | PRCG CLEAN 424/424.1 FILES | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:120614` | `Packages/IFCAP/Routines/PRCGF424.m:39` | `blueprint/tools/plan/tiers.csv:589` | `AC-WP-IFCAP-PRCG` | VERIFIED |

#### The epic's first story, `ST-PRCG-10098`, spelled out

`10098` `PRCG ARCHIVE IFCAP RECORDS` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCG-10098-Ta` | Contract the option's exercised path — `PRCG ARCHIVE IFCAP RECORDS` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:79497`, `Packages/IFCAP/Routines/PRCFSITE.m:20` and `blueprint/tools/plan/tiers.csv:445` | the contract row names the branch at `Packages/IFCAP/Routines/PRCFSITE.m:20` and cites the routine line that carries it |
| `ST-PRCG-10098-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCG-10098-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCG-10098-Td` | Port the branch at `Packages/IFCAP/Routines/PRCFSITE.m:20` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCFSI1, PRCFSITE, PRCGARC, PRCGARC1, PRCGU, PRCPUX2` | `Packages/IFCAP/Routines/PRCFSITE.m:20`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCG-10098-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCG` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:167` | `AC-WP-IFCAP-PRCG`'s pass bar holds for the story's package |

### 5.10 `WP-IFCAP-PRC5` — IFCAP PRC5 option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRC5` | `1` | `1` | `0` | `0` | `1` | `211` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:623`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 11. — VERIFIED

- A single `Tier 1` option over one closure routine and `211` lines of M: the epic whose whole work is one display path, and the cheapest test of whether the task templates in section 1.4 are enough without a boundary task. — VERIFIED

The epic holds `1` stories: `1` on the `T1` template, `0` on `T2` with its boundary task, `0` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRC5-14806` | `14806` | PRCHUSER ROLE COUNTS | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:134834` | `Packages/IFCAP/Routines/PRC5129.m:5` | `blueprint/tools/plan/tiers.csv:600` | `AC-WP-IFCAP-PRC5` | VERIFIED |

#### The epic's first story, `ST-PRC5-14806`, spelled out

`14806` `PRCHUSER ROLE COUNTS` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRC5-14806-Ta` | Contract the option's exercised path — `PRCHUSER ROLE COUNTS` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:134834`, `Packages/IFCAP/Routines/PRC5129.m:5` and `blueprint/tools/plan/tiers.csv:600` | the contract row names the branch at `Packages/IFCAP/Routines/PRC5129.m:5` and cites the routine line that carries it |
| `ST-PRC5-14806-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRC5-14806-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRC5-14806-Td` | Port the branch at `Packages/IFCAP/Routines/PRC5129.m:5` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRC5129` | `Packages/IFCAP/Routines/PRC5129.m:5`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRC5-14806-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRC5` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:161` | `AC-WP-IFCAP-PRC5`'s pass bar holds for the story's package |

### 5.11 `WP-IFCAP-PRCD` — IFCAP PRCD option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCD` | `12` | `1` | `5` | `6` | `11` | `895` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:626`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 11. — VERIFIED

- `12` options over `1` `Tier 1`, `5` `Tier 2` and `6` `Tier 3`, following `PRCS` at step 11. — VERIFIED

The epic holds `12` stories: `1` on the `T1` template, `5` on `T2` with its boundary task, `6` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCD-9561` | `9561` | PRCD MNT GEN FUND/REQUIRED TAB | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73610` | `Packages/IFCAP/Routines/PRCD3A.m:28` | `blueprint/tools/plan/tiers.csv:386` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9498` | `9498` | PRCD RPT STANDARD DIC LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73248` | `Packages/IFCAP/Routines/PRCD1B.m:76` | `blueprint/tools/plan/tiers.csv:356` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9499` | `9499` | PRCD RPT DEFINED STANDARD DIC | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73255` | `Packages/IFCAP/Routines/PRCD1A.m:49` | `blueprint/tools/plan/tiers.csv:357` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9502` | `9502` | PRCD RPT FUND LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73275` | `Packages/IFCAP/Routines/PRCD1C.m:78` | `blueprint/tools/plan/tiers.csv:360` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9507` | `9507` | PRC RPT DOC REQUIRED DATA | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73311` | `Packages/IFCAP/Routines/PRCD1D.m:103` | `blueprint/tools/plan/tiers.csv:365` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9555` | `9555` | PRCD RPT FUND/APPROPRI LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73559` | `Packages/IFCAP/Routines/PRCD1E.m:51` | `blueprint/tools/plan/tiers.csv:382` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9497` | `9497` | PRCD LOAD STANDARD DICTIONARY | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73239` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:355` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9500` | `9500` | PRCD DEFINE STANDARD DIC | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73262` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:358` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9501` | `9501` | PRCD FUND ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73268` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:359` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9506` | `9506` | PRCD DOC REQUIRED DATA | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73303` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:364` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9554` | `9554` | PRCD FUND/APPROP ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73553` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:381` | `AC-WP-IFCAP-PRCD` | VERIFIED |
| `ST-PRCD-9564` | `9564` | PRCD SUBSTATION ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73624` | `Packages/IFCAP/Routines/PRC0B.m:45` | `blueprint/tools/plan/tiers.csv:388` | `AC-WP-IFCAP-PRCD` | VERIFIED |

#### The epic's first story, `ST-PRCD-9561`, spelled out

`9561` `PRCD MNT GEN FUND/REQUIRED TAB` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCD-9561-Ta` | Contract the option's exercised path — `PRCD MNT GEN FUND/REQUIRED TAB` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:73610`, `Packages/IFCAP/Routines/PRCD3A.m:28` and `blueprint/tools/plan/tiers.csv:386` | the contract row names the branch at `Packages/IFCAP/Routines/PRCD3A.m:28` and cites the routine line that carries it |
| `ST-PRCD-9561-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCD-9561-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCD-9561-Td` | Port the branch at `Packages/IFCAP/Routines/PRCD3A.m:28` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRC0A, PRC0C, PRCD3A` | `Packages/IFCAP/Routines/PRCD3A.m:28`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCD-9561-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCD` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:164` | `AC-WP-IFCAP-PRCD`'s pass bar holds for the story's package |

### 5.12 `WP-IFCAP-PRCT` — IFCAP PRCT option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCT` | `10` | `2` | `1` | `7` | `11` | `340` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:637`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 12. — VERIFIED

- The sink: called only from `WP-IFCAP-PRCP`, on three edges, and calling no package. `10` options over `2` `Tier 1`, `1` `Tier 2` and `7` `Tier 3`. `SEC-01`, `SEC-02` and `SEC-03` all gate its OPTION `5620` `PRCT PRINT LABELS`, which is `Tier 2` and whose story carries all three. — INFERRED

OPTION `5620` carries the inherited-risk task `ST-PRCT-5620-Tg`: all three gate it — a stored command line that is executed, a stored field that selects the label, and an indirection target taken from a node — so the task is the heaviest inherited-risk task in the file: the option's dispatch is ported as a match on a closed set before any of its display is, or the port inherits a code-injection path into Rust (§4.6). — VERIFIED

The epic holds `10` stories: `2` on the `T1` template, `1` on `T2` with its boundary task, `7` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCT-5609` | `5609` | PRCT DOWNLOAD BARCODE PROGRAM | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:41007` | `Packages/IFCAP/Routines/PRCTBAR.m:10` | `blueprint/tools/plan/tiers.csv:216` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5622` | `5622` | PRCT INQUIRE LABEL | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:41148` | `Packages/IFCAP/Routines/PRCTUTL.m:28` | `blueprint/tools/plan/tiers.csv:224` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5620` | `5620` | PRCT PRINT LABELS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:41131` | `Packages/IFCAP/Routines/PRCTLAB.m:13` | `blueprint/tools/plan/tiers.csv:223` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5608` | `5608` | PRCT COMMENT ALIGNMENT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:40990` | `Packages/IFCAP/Routines/PRCTBAR.m:42` | `blueprint/tools/plan/tiers.csv:215` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5612` | `5612` | PRCT SCHEDULE DATA TO PROCESS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41062` | `Packages/IFCAP/Routines/PRCTREAD.m:48` | `blueprint/tools/plan/tiers.csv:217` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5615` | `5615` | PRCT PROGRAM ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41098` | `Packages/IFCAP/Routines/PRCTUTL.m:5` | `blueprint/tools/plan/tiers.csv:218` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5616` | `5616` | PRCT ENTER/EDIT/VIEW | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41103` | `Packages/IFCAP/Routines/PRCTUTL.m:13` | `blueprint/tools/plan/tiers.csv:219` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5617` | `5617` | PRCT UPLOAD BARCODE DATA | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41110` | `Packages/IFCAP/Routines/PRCTPRG.m:5` | `blueprint/tools/plan/tiers.csv:220` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5618` | `5618` | PRCT PARAMETER ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41116` | `Packages/IFCAP/Routines/PRCTUTL.m:10` | `blueprint/tools/plan/tiers.csv:221` | `AC-WP-IFCAP-PRCT` | VERIFIED |
| `ST-PRCT-5619` | `5619` | PRCT DESIGN LABEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:41124` | `Packages/IFCAP/Routines/PRCTRED.m:5` | `blueprint/tools/plan/tiers.csv:222` | `AC-WP-IFCAP-PRCT` | VERIFIED |

#### The epic's first story, `ST-PRCT-5609`, spelled out

`5609` `PRCT DOWNLOAD BARCODE PROGRAM` is the epic's first story and takes the `T1` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCT-5609-Ta` | Contract the option's exercised path — `PRCT DOWNLOAD BARCODE PROGRAM` at tier `T1` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:41007`, `Packages/IFCAP/Routines/PRCTBAR.m:10` and `blueprint/tools/plan/tiers.csv:216` | the contract row names the branch at `Packages/IFCAP/Routines/PRCTBAR.m:10` and cites the routine line that carries it |
| `ST-PRCT-5609-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCT-5609-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCT-5609-Td` | Port the branch at `Packages/IFCAP/Routines/PRCTBAR.m:10` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCTBAR, PRCTLAB, PRCTMES1` | `Packages/IFCAP/Routines/PRCTBAR.m:10`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCT-5609-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCT` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:175` | `AC-WP-IFCAP-PRCT`'s pass bar holds for the story's package |

### 5.13 `WP-IFCAP-PRC1` — IFCAP PRC1 option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRC1` | `2` | `0` | `2` | `0` | `1` | `26` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:621`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 13. — VERIFIED

- `2` options, both `Tier 2`, over one closure routine and `26` lines of M — the smallest quantity in the partition, and a member of the self-contained group that calls nothing and is called by nothing. — VERIFIED

The epic holds `2` stories: `0` on the `T1` template, `2` on `T2` with its boundary task, `0` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRC1-13767` | `13767` | PRC 1358 MONITORING | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:121451` | `Packages/IFCAP/Routines/PRC1358C.m:13` | `blueprint/tools/plan/tiers.csv:590` | `AC-WP-IFCAP-PRC1` | VERIFIED |
| `ST-PRC1-13768` | `13768` | PRC 1358 SEPARATION VIOL | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:121460` | `Packages/IFCAP/Routines/PRC1358C.m:21` | `blueprint/tools/plan/tiers.csv:591` | `AC-WP-IFCAP-PRC1` | VERIFIED |

#### The epic's first story, `ST-PRC1-13767`, spelled out

`13767` `PRC 1358 MONITORING` is the epic's first story and takes the `T2` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRC1-13767-Ta` | Contract the option's exercised path — `PRC 1358 MONITORING` at tier `T2` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:121451`, `Packages/IFCAP/Routines/PRC1358C.m:13` and `blueprint/tools/plan/tiers.csv:590` | the contract row names the branch at `Packages/IFCAP/Routines/PRC1358C.m:13` and cites the routine line that carries it |
| `ST-PRC1-13767-Tb2` | Fix the facility boundary: name which lines run in Rust and which stay a FileMan facility in M, per line group, and record it against the option | `blueprint/plan/13-implementation-sequencing.md:82`; `rust/ifcap-po-inquiry/SPEC.md:1266` | the boundary is stated per line group in the contract row |
| `ST-PRC1-13767-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRC1-13767-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRC1-13767-Td` | Port the branch at `Packages/IFCAP/Routines/PRC1358C.m:13` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRC1358C` | `Packages/IFCAP/Routines/PRC1358C.m:13`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRC1-13767-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRC1` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:159` | `AC-WP-IFCAP-PRC1`'s pass bar holds for the story's package |

### 5.14 `WP-IFCAP-PRC2` — IFCAP PRC2 option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRC2` | `1` | `0` | `0` | `1` | `1` | `118` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:622`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 13. — VERIFIED

- One `Tier 3` option over one closure routine and `118` lines: a single write path, and therefore the epic that shows what a `Tier 3` template costs when the whole package is one story. — VERIFIED

The epic holds `1` stories: `0` on the `T1` template, `0` on `T2` with its boundary task, `1` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRC2-15146` | `15146` | PRC DELETE SITE/FCP=0 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:138946` | `Packages/IFCAP/Routines/PRC229.m:38` | `blueprint/tools/plan/tiers.csv:619` | `AC-WP-IFCAP-PRC2` | VERIFIED |

#### The epic's first story, `ST-PRC2-15146`, spelled out

`15146` `PRC DELETE SITE/FCP=0` is the epic's first story and takes the `T3` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRC2-15146-Ta` | Contract the option's exercised path — `PRC DELETE SITE/FCP=0` at tier `T3` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:138946`, `Packages/IFCAP/Routines/PRC229.m:38` and `blueprint/tools/plan/tiers.csv:619` | the contract row names the branch at `Packages/IFCAP/Routines/PRC229.m:38` and cites the routine line that carries it |
| `ST-PRC2-15146-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRC2-15146-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRC2-15146-Td` | Port the branch at `Packages/IFCAP/Routines/PRC229.m:38` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRC229` | `Packages/IFCAP/Routines/PRC229.m:38`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRC2-15146-Tb3` | Prove the port does not become a second writer: the entry point takes the store by reference, no added line calls `std::fs`, `std::net` or `std::process`, and the write path stays in M | `blueprint/plan/08-acceptance-criteria.md:151`; `rust/ifcap-po-inquiry/src/inquiry.rs:156` | class B's pass bar holds and the capture set's diff is empty |
| `ST-PRC2-15146-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRC2` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:160` | `AC-WP-IFCAP-PRC2`'s pass bar holds for the story's package |

### 5.15 `WP-IFCAP-PRCR` — IFCAP PRCR option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCR` | `1` | `0` | `1` | `0` | `3` | `193` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:635`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 13. — VERIFIED

- One `Tier 2` option over `3` closure routines and `193` lines, self-contained like `PRC1` and `PRC2`. — VERIFIED

The epic holds `1` stories: `0` on the `T1` template, `1` on `T2` with its boundary task, `0` on `T3` with its write-isolation proof, and `0` on the resolution template. The order below is rule `R3`'s: the tiers in that order, each in IEN order. — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCR-9931` | `9931` | PRC REVIEW OF VOUCHERS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:77646` | `Packages/IFCAP/Routines/PRCRIA.m:17` | `blueprint/tools/plan/tiers.csv:404` | `AC-WP-IFCAP-PRCR` | VERIFIED |

#### The epic's first story, `ST-PRCR-9931`, spelled out

`9931` `PRC REVIEW OF VOUCHERS` is the epic's first story and takes the `T2` template: the option record, the branch marker and the exercised closure are this story's own, and the template's five or six tasks are what its register row instantiates. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCR-9931-Ta` | Contract the option's exercised path — `PRC REVIEW OF VOUCHERS` at tier `T2` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:77646`, `Packages/IFCAP/Routines/PRCRIA.m:17` and `blueprint/tools/plan/tiers.csv:404` | the contract row names the branch at `Packages/IFCAP/Routines/PRCRIA.m:17` and cites the routine line that carries it |
| `ST-PRCR-9931-Tb2` | Fix the facility boundary: name which lines run in Rust and which stay a FileMan facility in M, per line group, and record it against the option | `blueprint/plan/13-implementation-sequencing.md:82`; `rust/ifcap-po-inquiry/SPEC.md:1266` | the boundary is stated per line group in the contract row |
| `ST-PRCR-9931-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCR-9931-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCR-9931-Td` | Port the branch at `Packages/IFCAP/Routines/PRCRIA.m:17` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCRIA, PRCRIA1, PRCRIA10` | `Packages/IFCAP/Routines/PRCRIA.m:17`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCR-9931-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCR` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:173` | `AC-WP-IFCAP-PRCR`'s pass bar holds for the story's package |

### 5.16 `WP-IFCAP-PRCA` — IFCAP PRCA option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCA` | `50` | `11` | `22` | `17` | `74` | `12578` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:624`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 14. — VERIFIED

- The Accounts Receivable family: not one of its `50` options names a routine under `Packages/IFCAP/Routines`, so each exercised closure is measured over the routine files of the package that owns the entry point, and the `50` options come to `74` routines and `12,578` lines of M (`blueprint/tools/plan/work.csv:624`). Every story here is a port story on the template its tier selects — `11` on `T1`, `22` on `T2` with the boundary task and `17` on `T3` with the write-isolation proof.
- Its placement basis is also the partition's one compromise: `45` of its `50` options were placed by the first word of their name and `5` by an entry routine, so the package follows the option names rather than the code they run (`blueprint/tools/plan/work.csv:624`). — VERIFIED

The epic holds `50` stories: `11` on the `T1` template, `22` on `T2` with its boundary task, `17` on `T3` with its write-isolation proof, and `0` on the resolution template. The register below keeps `work.csv`'s IEN order rather than rule `R3`'s tier cut, because artifact 13 places this package in one step with no sequence inside it, and each row's `Tier` cell names the template its story takes (section 2.4).

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCA-3618` | `3618` | PRCAC WAIVED PART | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:26449` | `S ^PRCA @ RCWROFF1.m:67 (label PARTIAL)` | `blueprint/tools/plan/tiers.csv:101` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-3619` | `3619` | PRCAC WAIVED FULL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:26457` | `^DIE @ RCBEUBIL.m:53 (label CHGSTAT)` | `blueprint/tools/plan/tiers.csv:102` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-3624` | `3624` | PRCAC TR TERM-FISCAL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:26481` | `^DIE @ RCBEUBIL.m:53 (label CHGSTAT)` | `blueprint/tools/plan/tiers.csv:103` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-3625` | `3625` | PRCAC TR TERM-COMPROMISE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:26488` | `^DIE @ RCBEUBIL.m:53 (label CHGSTAT)` | `blueprint/tools/plan/tiers.csv:104` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-3653` | `3653` | PRCAC TR DECREASE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:26698` | `^DIE @ RCBEADJ.m:82 (label ADJBILL)` | `blueprint/tools/plan/tiers.csv:105` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-7065` | `7065` | PRCAX CO-PAY EXEMPTION REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:51980` | `queueing ^%ZTLOAD @ PRCAXP.m:9 (label BEG)` | `blueprint/tools/plan/tiers.csv:236` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-7725` | `7725` | PRCAC TR SUSPENDED | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:57423` | `^DIE @ RCBEUBIL.m:53 (label CHGSTAT)` | `blueprint/tools/plan/tiers.csv:262` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-8107` | `8107` | PRCA CO-PAY WAIVER REPORT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:61343` | `roll-and-scroll READ @ RCCPW.m:17 (label READ); W ! @ RCCPW.m:5 (label ENTERDT); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:263` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-9614` | `9614` | PRCA FMS WRITE-OFF | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73935` | `roll-and-scroll W ! @ RCXFMSW1.m:10 (label REGENWR); W ?n @ RCXFMSW1.m:118 (label SHOWTRAN); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:394` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-9620` | `9620` | PRCA NRNR BAD DEBT ACCR. EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:73960` | `^DIE @ RCRJRBDE.m:53 (label EDIT)` | `blueprint/tools/plan/tiers.csv:395` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-9627` | `9627` | PRCA NR BAD DEBT ACCR. REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:73980` | `queueing ^%ZTLOAD @ RCRJRBDR.m:16 (label PRINT); queue block opens at RCRJRBDR.m:15` | `blueprint/tools/plan/tiers.csv:396` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-9628` | `9628` | PRCA FMS BDE REGEN | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:73992` | `roll-and-scroll W ! @ RCRJRBDT.m:7 (label RCRJRBDT); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:397` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10203` | `10203` | PRCAC RC RRR | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:80469` | `^DIE @ RCRCXMS.m:25 (label ENTE)` | `blueprint/tools/plan/tiers.csv:448` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10212` | `10212` | PRCA REPT AR TRANSACTION LIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:80553` | `queueing ^%ZTLOAD @ RCRJRTRA.m:18 (label RCRJRTRA)` | `blueprint/tools/plan/tiers.csv:449` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10628` | `10628` | PRCA FMS RSC REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:84797` | `queueing ^%ZTLOAD @ RCXFMSPR.m:9 (label RCXFMSPR)` | `blueprint/tools/plan/tiers.csv:536` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10638` | `10638` | PRCA RCDMC 90 DAY REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:84915` | `template ^DIP @ RCDMC90U.m:70 (label PRINT)` | `blueprint/tools/plan/tiers.csv:537` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10639` | `10639` | PRCA RCDMC CANCEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:84920` | `K ^PRCA @ RCDMC90U.m:102 (label CANC2)` | `blueprint/tools/plan/tiers.csv:538` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10640` | `10640` | PRCA RCDMC LESSER WITHHOLDING | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:84925` | `roll-and-scroll W ! @ RCDMC90U.m:87 (label LESSW); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:539` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10643` | `10643` | PRCA FMS NDB,SV,WR REGEN | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:85004` | `queueing ^%ZTLOAD @ RCRJRCO.m:123 (label RCRJRCO); queue block opens at RCRJRCO.m:121` | `blueprint/tools/plan/tiers.csv:540` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10748` | `10748` | PRCAC RC RRR TASK | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:86183` | `^DIK @ RCRCRR.m:102 (label PRG)` | `blueprint/tools/plan/tiers.csv:542` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10750` | `10750` | PRCA RC PARAMETERS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:86204` | `^DIE @ RCRCXMS.m:44 (label SITE)` | `blueprint/tools/plan/tiers.csv:543` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10751` | `10751` | PRCAC RC TRANSMISSION | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:86210` | `List Manager ^VALM @ RCRCEL.m:6 (label EN)` | `blueprint/tools/plan/tiers.csv:544` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10753` | `10753` | PRCA DEPOSIT RECON REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:86221` | `queueing ^%ZTLOAD @ RCRJRDEP.m:35 (label RCRJRDEP)` | `blueprint/tools/plan/tiers.csv:545` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10754` | `10754` | PRCA FMS RSC ENTER/EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:86230` | `^DIE @ RCXFMSUR.m:203 (label UPD)` | `blueprint/tools/plan/tiers.csv:546` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-10755` | `10755` | PRCA FMS RSC CALCULATE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:86240` | `^DIE @ RCXFMSUR.m:62 (label STORE)` | `blueprint/tools/plan/tiers.csv:547` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-11111` | `11111` | PRCA RCDMC REFERRED RPT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:91955` | `template ^DIP @ PRCAREPT.m:12 (label DIP); print template FLDS= @ PRCAREPT.m:11 (label DIP)` | `blueprint/tools/plan/tiers.csv:548` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-11176` | `11176` | PRCA VENDOR LINK | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:92655` | `^DIE @ RCXFMSUV.m:154 (label STOREL)` | `blueprint/tools/plan/tiers.csv:551` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-12658` | `12658` | PRCAY PRINT 215 | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:108039` | `queueing ^%ZTLOAD @ RCY215A.m:18 (label RCY215A)` | `blueprint/tools/plan/tiers.csv:569` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-12659` | `12659` | PRCA DEPOSIT MONEY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:108047` | `roll-and-scroll W ! @ RCDPDEPT.m:6 (label RCDPDEPT); no template, date prompt, queue or screen control in the exercised closure; unresolvable STARTCR^RCXFMSCR` | `blueprint/tools/plan/tiers.csv:570` | `AC-WP-IFCAP-PRCA` | NOT VERIFIED |
| `ST-PRCA-12660` | `12660` | PRCA FMS CASH RECEIPT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:108053` | `no Tier 2 or Tier 3 marker in the exercised closure; first reachable line RCXFMSCR.m:1 (label RCXFMSCR)` | `blueprint/tools/plan/tiers.csv:571` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-12769` | `12769` | PRCA CBO PARAMETERS | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:109027` | `^HLCS2 @ RCXVPARM.m:13 (label EN)` | `blueprint/tools/plan/tiers.csv:575` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14083` | `14083` | PRCA MDA WORKLIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:125649` | `List Manager ^VALM @ PRCAMDA1.m:9 (label EN)` | `blueprint/tools/plan/tiers.csv:593` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14607` | `14607` | PRCA ARDC REPORT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:132745` | `^DIE @ RCXFMSUR.m:62 (label STORE)` | `blueprint/tools/plan/tiers.csv:598` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14663` | `14663` | PRCA ARDC MONTHLY REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:133378` | `queueing ^%ZTLOAD @ RCRJRCOU.m:282 (label EN); queue block opens at RCRJRCOU.m:280` | `blueprint/tools/plan/tiers.csv:599` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14822` | `14822` | PRCA STOP SITE | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:135058` | `roll-and-scroll W ! @ RCMSITE.m:31 (label TCSP); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:601` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14824` | `14824` | PRCA CD EXEMPT COPAY CHRG RPT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:135069` | `queueing ^%ZTLOAD @ PRCACDRP.m:31 (label EN); queue block opens at PRCACDRP.m:29` | `blueprint/tools/plan/tiers.csv:602` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14918` | `14918` | PRCA FP VETERAN CHRG RPT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:135948` | `roll-and-scroll W ! @ RCVCR1.m:31 (label START); form feed @ RCVCR1.m:50 (label INIT); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:605` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14941` | `14941` | PRCAC PLAN INQUIRY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:136194` | `queueing ^%ZTLOAD @ RCRPINQ.m:28 (label EN1); queue block opens at RCRPINQ.m:26` | `blueprint/tools/plan/tiers.csv:606` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14958` | `14958` | PRCAC PLAN STATUS REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:136394` | `queueing ^%ZTLOAD @ RCRPSTR.m:26 (label EN); queue block opens at RCRPSTR.m:24` | `blueprint/tools/plan/tiers.csv:607` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14959` | `14959` | PRCAC REPAY ADD | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:136401` | `roll-and-scroll W ! @ RCRPADD.m:72 (label PROCPLN1); W ?n @ RCRPINQ.m:112 (label PRTHDR); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:608` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-14972` | `14972` | PRCA HRFS RECONCILIATION RPT | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:136659` | `roll-and-scroll W ! @ RCHRFS.m:42 (label MAIN); form feed @ RCHRFS.m:38 (label MAIN); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:609` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15035` | `15035` | PRCAC TERM LENGTH REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:137868` | `queueing ^%ZTLOAD @ RCRPTLR.m:22 (label EN); queue block opens at RCRPTLR.m:20` | `blueprint/tools/plan/tiers.csv:611` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15036` | `15036` | PRCAC DEL LETTER REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:137875` | `queueing ^%ZTLOAD @ RCRPDR.m:28 (label EN); queue block opens at RCRPDR.m:25` | `blueprint/tools/plan/tiers.csv:612` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15037` | `15037` | PRCAC DEF LETTER REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:137880` | `queueing ^%ZTLOAD @ RCRPDR.m:28 (label EN); queue block opens at RCRPDR.m:25` | `blueprint/tools/plan/tiers.csv:613` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15038` | `15038` | PRCAC GRANT FORBEARANCE | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:137885` | `roll-and-scroll W ! @ RCRPFB.m:17 (label MAIN); W ?n @ RCRPINQ.m:112 (label PRTHDR); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:614` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15046` | `15046` | PRCA ADDR DISCREPANCY REPORT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:137950` | `queueing ^%ZTLOAD @ PRCABARP.m:23 (label EN); queue block opens at PRCABARP.m:21` | `blueprint/tools/plan/tiers.csv:615` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15111` | `15111` | PRCAE LOCAL STATEMENT PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:138641` | `queueing ^%ZTLOAD @ RCCPCPS.m:177 (label STATMNT); queue block opens at RCCPCPS.m:175` | `blueprint/tools/plan/tiers.csv:616` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15112` | `15112` | PRCAE CLEAR LOCAL STMNT QUEUE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:138650` | `^DIE @ RCCPCPS.m:249 (label FILEOSFG)` | `blueprint/tools/plan/tiers.csv:617` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15128` | `15128` | PRCAC RPP WORKLIST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:138787` | `List Manager ^VALM @ RCRPWL.m:14 (label EN)` | `blueprint/tools/plan/tiers.csv:618` | `AC-WP-IFCAP-PRCA` | VERIFIED |
| `ST-PRCA-15169` | `15169` | PRCAC MULT REF RPT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:139105` | `queueing ^%ZTLOAD @ RCRFRPT.m:25 (label EN); queue block opens at RCRFRPT.m:23` | `blueprint/tools/plan/tiers.csv:620` | `AC-WP-IFCAP-PRCA` | VERIFIED |

#### The epic's first story, `ST-PRCA-3618`, spelled out

`3618` `PRCAC WAIVED PART` is the epic's first story and takes the `T3` template: its entry point `PARTIAL^RCWROFF1` is a file of the Accounts Receivable package and its exercised closure writes `^PRCA` at `RCWROFF1.m:67` in the `PARTIAL` label, so the story carries a write-isolation proof ahead of its closing proof. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCA-3618-Ta` | Contract the option's exercised path — `PRCAC WAIVED PART` at tier `T3` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:26449`, `RCWROFF1.m:67` and `blueprint/tools/plan/tiers.csv:101` | the contract row names the branch at `RCWROFF1.m:67` and cites the routine line that carries it |
| `ST-PRCA-3618-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCA-3618-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCA-3618-Td` | Port the branch at `RCWROFF1.m:67` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCAACC, RCAMFN01, RCBEUBIL, RCBEUTRA, RCDPBTLM, RCRCUTL, RCRJR, RCRPENTR, RCRPU, RCRPU1, RCRPU3, RCWROFF, RCWROFF1, RCXFMSW1` | `RCWROFF1.m:67`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCA-3618-Tb3` | Prove the port does not become a second writer: the entry point takes the store by reference, no added line calls `std::fs`, `std::net` or `std::process`, and the write path stays in M | `blueprint/plan/08-acceptance-criteria.md:151`; `rust/ifcap-po-inquiry/src/inquiry.rs:156` | class B's pass bar holds and the capture set's diff is empty |
| `ST-PRCA-3618-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCA` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:162` | `AC-WP-IFCAP-PRCA`'s pass bar holds for the story's package |

### 5.17 `WP-IFCAP-PRCM` — IFCAP PRCM option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCM` | `4` | `4` | `0` | `0` | `0` | `0` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:631`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 14. — VERIFIED

- The only package with no closure at all: `4` options whose entry routines `^PRCMDOC`, `^PRCMTR` and `^PRCMRD` are files in no package directory, so no exercised closure could be measured. Each takes the rule's `Tier 1` fallback with the verdict `NOT VERIFIED` (`blueprint/tools/plan/tiers.csv:97-100`), so all four are resolution stories, and the package's 5% share is zero by construction.

The epic holds `4` stories: `0` on the `T1` template, `0` on `T2` with its boundary task, `0` on `T3` with its write-isolation proof, and `4` on the resolution template, each a `Tier 1` fallback whose entry routine is absent from the export. The register below keeps `work.csv`'s IEN order rather than rule `R3`'s tier cut, because artifact 13 places this package in one step with no sequence inside it, and each row's `Tier` cell names the template its story takes (section 2.4). — VERIFIED

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCM-3094` | `3094` | PRCM DISPLAY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:21560` | none: entry routine `^PRCMDOC` is a file in no package directory, so no marker could be measured and `Tier 1` is the rule's fallback | `blueprint/tools/plan/tiers.csv:97` | `AC-WP-IFCAP-PRCM` | NOT VERIFIED |
| `ST-PRCM-3095` | `3095` | PRCM DT SAVE | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:21563` | none: entry routine `^PRCMTR` is a file in no package directory, so no marker could be measured and `Tier 1` is the rule's fallback | `blueprint/tools/plan/tiers.csv:98` | `AC-WP-IFCAP-PRCM` | NOT VERIFIED |
| `ST-PRCM-3096` | `3096` | PRCM DT BREAK | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:21566` | none: entry routine `^PRCMRD` is a file in no package directory, so no marker could be measured and `Tier 1` is the rule's fallback | `blueprint/tools/plan/tiers.csv:99` | `AC-WP-IFCAP-PRCM` | NOT VERIFIED |
| `ST-PRCM-3098` | `3098` | PRCM MS CHECK | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:21589` | none: entry routine `^PRCMTR` is a file in no package directory, so no marker could be measured and `Tier 1` is the rule's fallback | `blueprint/tools/plan/tiers.csv:100` | `AC-WP-IFCAP-PRCM` | NOT VERIFIED |

#### The epic's first story, `ST-PRCM-3094`, spelled out

`3094` `PRCM DISPLAY` is the epic's first story and takes the resolution template: its entry routine `PRCMDOC` is a file in no package directory, so no exercised closure could be measured, the tier is the rule's `Tier 1` fallback and `blueprint/tools/plan/tiers.csv:97` carries the verdict `NOT VERIFIED`; the story's work is to resolve the entry point and record what it resolves to. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCM-3094-Ta` | Resolve the entry point `PRCMDOC` from the register, record the package and routine it names and what that routine resolves to, and record the option's access marker as read-only or writing. No port may be claimed for it: no exercised closure exists, so no parity case can be written | `blueprint/tools/plan/tiers.csv:97`; `blueprint/plan/08-acceptance-criteria.md:153` | check 6 of the document checker holds no `FAIL` row for OPTION `3094`, and artifact 04 states it with its access marker |
| `ST-PRCM-3094-Tb` | Record in this epic that OPTION `3094` has no exercised closure, that its `Tier 1` cell is the rule's fallback rather than a classification, that no case can be written for it, and that it enters the build only when an entry point resolves from the source | `blueprint/tools/plan/tiers.csv:97` | the record exists here and the story keeps its `NOT VERIFIED` verdict rather than claiming a closure |

### 5.18 `WP-IFCAP-PRCN` — IFCAP PRCN option family

| The epic | Options | `T1` | `T2` | `T3` | Closure routines | Lines of M | Tag |
|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCN` | `35` | `1` | `11` | `23` | `35` | `1722` | VERIFIED |

Quoted from the `PACKAGE` row at `blueprint/tools/plan/work.csv:632`: its three tier cells, its closure-routine count and its line count are that row's own, and the three tier cells sum to the row's `option_count`. Artifact 13 places this package at step 14. — VERIFIED

- The Equipment Turn-In Request family: not one of its `35` options names a routine under `Packages/IFCAP/Routines`, so each exercised closure is measured over that package's routine files, and the `35` options come to `35` routines and `1,722` lines of M (`blueprint/tools/plan/work.csv:632`). Every story here is a port story on the template its tier selects — `1` on `T1`, `11` on `T2` with the boundary task and `23` on `T3` with the write-isolation proof.

The epic holds `35` stories: `1` on the `T1` template, `11` on `T2` with its boundary task, `23` on `T3` with its write-isolation proof, and `0` on the resolution template. The register below keeps `work.csv`'s IEN order rather than rule `R3`'s tier cut, because artifact 13 places this package in one step with no sequence inside it, and each row's `Tier` cell names the template its story takes (section 2.4).

| Story | IEN | Option | Tier | Option record | Branch marker | Closure row | Criterion | Tag |
|---|---|---|---|---|---|---|---|---|
| `ST-PRCN-9940` | `9940` | PRCN NX NEW | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77737` | `^DIE @ PRCNREQN.m:17 (label EN)` | `blueprint/tools/plan/tiers.csv:406` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9941` | `9941` | PRCN NX EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77745` | `K ^PRCN @ PRCNREQE.m:9 (label EN)` | `blueprint/tools/plan/tiers.csv:407` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9942` | `9942` | PRCN NX CANCEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77753` | `^DIE @ PRCNCNCL.m:31 (label ASK)` | `blueprint/tools/plan/tiers.csv:408` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9943` | `9943` | PRCN NX STATUS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:77760` | `template ^DIP @ PRCNSTAT.m:15 (label PRT); print template FLDS= @ PRCNSTAT.m:13 (label PRT)` | `blueprint/tools/plan/tiers.csv:409` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9944` | `9944` | PRCN TURN ENTER | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77768` | `S ^PRCN @ PRCNTIRQ.m:20 (label ENR)` | `blueprint/tools/plan/tiers.csv:410` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9946` | `9946` | PRCN NX CMR APP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77797` | `^DIE @ PRCNCMR.m:12 (label REV)` | `blueprint/tools/plan/tiers.csv:411` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9947` | `9947` | PRCN TURN CANCEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77805` | `^DIE @ PRCNTICN.m:25 (label ASK)` | `blueprint/tools/plan/tiers.csv:412` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9948` | `9948` | PRCN NX PPM | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77812` | `^DIE @ PRCNPPM.m:10 (label REV)` | `blueprint/tools/plan/tiers.csv:413` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9949` | `9949` | PRCN TURN EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77820` | `^DIE @ PRCNTIED.m:10 (label EDIT)` | `blueprint/tools/plan/tiers.csv:414` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9950` | `9950` | PRCN TURN CMR APP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77828` | `^DIE @ PRCNTICM.m:7 (label EN)` | `blueprint/tools/plan/tiers.csv:415` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9951` | `9951` | PRCN TURN DISP | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77837` | `^DIE @ PRCNFAP.m:15 (label CK)` | `blueprint/tools/plan/tiers.csv:416` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9952` | `9952` | PRCN NX PPM 2237 | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77845` | `S ^PRCS @ PRCN2237.m:15 (label LIST)` | `blueprint/tools/plan/tiers.csv:417` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9956` | `9956` | PRCN NX CMR STATUS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:77931` | `template ^DIP @ PRCNSTAT.m:15 (label PRT); print template FLDS= @ PRCNSTAT.m:13 (label PRT)` | `blueprint/tools/plan/tiers.csv:418` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9958` | `9958` | PRCN NX SERVICE REPORT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:77951` | `K ^PRCN @ PRCNSERP.m:27 (label TRN)` | `blueprint/tools/plan/tiers.csv:419` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9960` | `9960` | PRCN NX TURN BY CMR | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:77973` | `template ^DIP @ PRCNRPT.m:10 (label CMR); print template FLDS= @ PRCNRPT.m:9 (label CMR)` | `blueprint/tools/plan/tiers.csv:420` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9961` | `9961` | PRCN NX TURN BY SERVICE | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:77979` | `template ^DIP @ PRCNRPT.m:15 (label SER); print template FLDS= @ PRCNRPT.m:14 (label SER)` | `blueprint/tools/plan/tiers.csv:421` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9964` | `9964` | PRCN NX ENG | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78007` | `^DIE @ PRCNENG.m:12 (label REV)` | `blueprint/tools/plan/tiers.csv:422` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9965` | `9965` | PRCN TURN PPM | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78015` | `^DIE @ PRCNFAP.m:15 (label CK)` | `blueprint/tools/plan/tiers.csv:423` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9966` | `9966` | PRCN TURN WHSE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78021` | `S ^PRCN @ PRCNTIWH.m:16 (label ASSIG)` | `blueprint/tools/plan/tiers.csv:424` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9968` | `9968` | PRCN NX EQ COMM COST | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:78051` | `queueing ^%ZTLOAD @ PRCNCOST.m:8 (label EN); queue block opens at PRCNCOST.m:7` | `blueprint/tools/plan/tiers.csv:425` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9969` | `9969` | PRCN NX EQ COMM APPROVE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78058` | `K ^PRCN @ PRCNEQAP.m:30 (label BEG)` | `blueprint/tools/plan/tiers.csv:426` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9970` | `9970` | PRCN NX CONCUR | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78067` | `S ^PRCN @ PRCNOTHR.m:17 (label ASK)` | `blueprint/tools/plan/tiers.csv:427` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9971` | `9971` | PRCN NX EQ RANK | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78076` | `^DIE @ PRCNRNK.m:7 (label SELECT)` | `blueprint/tools/plan/tiers.csv:428` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9972` | `9972` | PRCN NX DISPLAY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:78085` | `queueing ^%ZTLOAD @ PRCNPR2.m:29 (label QUE); queue block opens at PRCNPR2.m:27` | `blueprint/tools/plan/tiers.csv:429` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9973` | `9973` | PRCN NX RESUBMIT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:78093` | `queueing ^%ZTLOAD @ PRCNPR2.m:29 (label QUE); queue block opens at PRCNPR2.m:27` | `blueprint/tools/plan/tiers.csv:430` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9974` | `9974` | PRCNPURGE | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78101` | `^DIK @ PRCNPURG.m:23 (label DK)` | `blueprint/tools/plan/tiers.csv:431` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9975` | `9975` | PRCN NX SPLIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78110` | `S ^PRCN @ PRCNSPL.m:22 (label NEW)` | `blueprint/tools/plan/tiers.csv:432` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9976` | `9976` | PRCN NX PPM STATUS | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:78116` | `template ^DIP @ PRCNSTAT.m:15 (label PRT); print template FLDS= @ PRCNSTAT.m:13 (label PRT)` | `blueprint/tools/plan/tiers.csv:433` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9977` | `9977` | PRCN NX CMR DISPLAY | `T1` | `Packages/Kernel/Globals/19+OPTION.zwr:78122` | `roll-and-scroll W ! @ PRCNPRNT.m:13 (label VIEWA); form feed @ PRCNPRNT.m:20 (label VIEWA); no template, date prompt, queue or screen control in the exercised closure` | `blueprint/tools/plan/tiers.csv:434` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9978` | `9978` | PRCN NX PPM DISPLAY | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:78129` | `queueing ^%ZTLOAD @ PRCNPR2.m:29 (label QUE); queue block opens at PRCNPR2.m:27` | `blueprint/tools/plan/tiers.csv:435` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9979` | `9979` | PRCN NX PPM CANCEL | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78135` | `^DIE @ PRCNCNCL.m:31 (label ASK)` | `blueprint/tools/plan/tiers.csv:436` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9980` | `9980` | PRCN TURN PRINT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:78143` | `queueing ^%ZTLOAD @ PRCNTIPR.m:10 (label SETUP); queue block opens at PRCNTIPR.m:8` | `blueprint/tools/plan/tiers.csv:437` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9981` | `9981` | PRCN TURN PPM EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78151` | `^DIE @ PRCNPEDT.m:24 (label TRV)` | `blueprint/tools/plan/tiers.csv:438` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9982` | `9982` | PRCN NX PPM EDIT | `T3` | `Packages/Kernel/Globals/19+OPTION.zwr:78156` | `^DIE @ PRCNPEDT.m:9 (label RRV)` | `blueprint/tools/plan/tiers.csv:439` | `AC-WP-IFCAP-PRCN` | VERIFIED |
| `ST-PRCN-9983` | `9983` | PRCN NX CMR RESUBMIT | `T2` | `Packages/Kernel/Globals/19+OPTION.zwr:78162` | `queueing ^%ZTLOAD @ PRCNPR2.m:29 (label QUE); queue block opens at PRCNPR2.m:27` | `blueprint/tools/plan/tiers.csv:440` | `AC-WP-IFCAP-PRCN` | VERIFIED |

#### The epic's first story, `ST-PRCN-9940`, spelled out

`9940` `PRCN NX NEW` is the epic's first story and takes the `T3` template: its entry point `EN^PRCNREQN` is a file of the Equipment Turn-In Request package and its exercised closure files a record through `^DIE` at `PRCNREQN.m:17` in the `EN` label, so the story carries a write-isolation proof ahead of its closing proof. — VERIFIED

| Task | The work, for this story | Read first | Proof |
|---|---|---|---|
| `ST-PRCN-9940-Ta` | Contract the option's exercised path — `PRCN NX NEW` at tier `T3` — writing each prompt, screen line and return value as a numbered contract in the port rules' form | `Packages/Kernel/Globals/19+OPTION.zwr:77737`, `PRCNREQN.m:17` and `blueprint/tools/plan/tiers.csv:406` | the contract row names the branch at `PRCNREQN.m:17` and cites the routine line that carries it |
| `ST-PRCN-9940-Tb` | Build the fixture: the data this option reads, added to a fixture world in world A's form, loaded only through the store's loader | `rust/ifcap-po-inquiry/src/store.rs:345` | the fixture loads and world A's node count is unchanged at `29,874` (derivation: world A's node count as `rust/ifcap-po-inquiry/SPEC.md:1303` states it) |
| `ST-PRCN-9940-Tc` | Record the original on the team's recording host under the capture conventions and commit the capture; this run runs no Docker command and no recording script | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:235` | the capture's context equals `STUB_CONTEXT` key by key and its digests verify |
| `ST-PRCN-9940-Td` | Port the branch at `PRCNREQN.m:17` as cited ordinary Rust, with the session under the fixed context and the store taken by reference; the exercised closure to read is `PRCNREQN, PRCNUTL` | `PRCNREQN.m:17`; `rust/ifcap-po-inquiry/src/inquiry.rs:117` | the case reports `MATCH`, or `NOT COMPARED` while no recording exists |
| `ST-PRCN-9940-Tb3` | Prove the port does not become a second writer: the entry point takes the store by reference, no added line calls `std::fs`, `std::net` or `std::process`, and the write path stays in M | `blueprint/plan/08-acceptance-criteria.md:151`; `rust/ifcap-po-inquiry/src/inquiry.rs:156` | class B's pass bar holds and the capture set's diff is empty |
| `ST-PRCN-9940-Te` | Run the equivalence target and read `AC-WP-IFCAP-PRCN` | `rust/ifcap-po-inquiry/REPORT.md:2146`; `blueprint/plan/08-acceptance-criteria.md:170` | `AC-WP-IFCAP-PRCN`'s pass bar holds for the story's package |


## 6 The coverage checks

Five checks make the file's completeness auditable rather than asserted, and each is one comparison a reader can repeat. This section is the artifact's own evidence: it is what `How produced` reports as run. — VERIFIED

### 6.1 Every work package has exactly one epic

The `18` `PACKAGE` rows of `blueprint/tools/plan/work.csv:621-638` and the `18` epic sections of section 5 are the same set, compared by identifier. — VERIFIED

| `PACKAGE` row | Epic identifier | Epic section | Tag |
|---|---|---|---|
| `blueprint/tools/plan/work.csv:630` | `WP-IFCAP-PRCH` | 5.1 | VERIFIED |
| `blueprint/tools/plan/work.csv:628` | `WP-IFCAP-PRCF` | 5.2 | VERIFIED |
| `blueprint/tools/plan/work.csv:636` | `WP-IFCAP-PRCS` | 5.3 | VERIFIED |
| `blueprint/tools/plan/work.csv:634` | `WP-IFCAP-PRCP` | 5.4 | VERIFIED |
| `blueprint/tools/plan/work.csv:633` | `WP-IFCAP-PRCO` | 5.5 | VERIFIED |
| `blueprint/tools/plan/work.csv:625` | `WP-IFCAP-PRCB` | 5.6 | VERIFIED |
| `blueprint/tools/plan/work.csv:638` | `WP-IFCAP-PRCV` | 5.7 | VERIFIED |
| `blueprint/tools/plan/work.csv:627` | `WP-IFCAP-PRCE` | 5.8 | VERIFIED |
| `blueprint/tools/plan/work.csv:629` | `WP-IFCAP-PRCG` | 5.9 | VERIFIED |
| `blueprint/tools/plan/work.csv:623` | `WP-IFCAP-PRC5` | 5.10 | VERIFIED |
| `blueprint/tools/plan/work.csv:626` | `WP-IFCAP-PRCD` | 5.11 | VERIFIED |
| `blueprint/tools/plan/work.csv:637` | `WP-IFCAP-PRCT` | 5.12 | VERIFIED |
| `blueprint/tools/plan/work.csv:621` | `WP-IFCAP-PRC1` | 5.13 | VERIFIED |
| `blueprint/tools/plan/work.csv:622` | `WP-IFCAP-PRC2` | 5.14 | VERIFIED |
| `blueprint/tools/plan/work.csv:635` | `WP-IFCAP-PRCR` | 5.15 | VERIFIED |
| `blueprint/tools/plan/work.csv:624` | `WP-IFCAP-PRCA` | 5.16 | VERIFIED |
| `blueprint/tools/plan/work.csv:631` | `WP-IFCAP-PRCM` | 5.17 | VERIFIED |
| `blueprint/tools/plan/work.csv:632` | `WP-IFCAP-PRCN` | 5.18 | VERIFIED |

An epic for a package that is not a row, or a row without an epic, would appear above as a mismatch; the count is `18` on both sides, and no epic in section 5 carries a work-package identifier absent from the CSV. — VERIFIED

### 6.2 Every option has exactly one story

The `619` `OPTION` rows of `work.csv` and the `619` `ST-` register rows of section 5 are compared by IEN. `INC-1` is the register row for IEN `10270`, so it is counted once and not twice; the four security stories are not options and are not counted here. — VERIFIED

| Epic | `OPTION` rows | Register rows | First story | Last story | Tag |
|---|---|---|---|---|---|
| `WP-IFCAP-PRCH` | `193` | `193` | `INC-1` | `ST-PRCH-14829` | VERIFIED |
| `WP-IFCAP-PRCF` | `71` | `71` | `ST-PRCF-1840` | `ST-PRCF-10536` | VERIFIED |
| `WP-IFCAP-PRCS` | `58` | `58` | `ST-PRCS-1789` | `ST-PRCS-10085` | VERIFIED |
| `WP-IFCAP-PRCP` | `100` | `100` | `ST-PRCP-9446` | `ST-PRCP-13428` | VERIFIED |
| `WP-IFCAP-PRCO` | `5` | `5` | `ST-PRCO-9689` | `ST-PRCO-7036` | VERIFIED |
| `WP-IFCAP-PRCB` | `52` | `52` | `ST-PRCB-4390` | `ST-PRCB-9559` | VERIFIED |
| `WP-IFCAP-PRCV` | `2` | `2` | `ST-PRCV-13346` | `ST-PRCV-13347` | VERIFIED |
| `WP-IFCAP-PRCE` | `14` | `14` | `ST-PRCE-7579` | `ST-PRCE-7565` | VERIFIED |
| `WP-IFCAP-PRCG` | `8` | `8` | `ST-PRCG-10098` | `ST-PRCG-13684` | VERIFIED |
| `WP-IFCAP-PRC5` | `1` | `1` | `ST-PRC5-14806` | `ST-PRC5-14806` | VERIFIED |
| `WP-IFCAP-PRCD` | `12` | `12` | `ST-PRCD-9561` | `ST-PRCD-9564` | VERIFIED |
| `WP-IFCAP-PRCT` | `10` | `10` | `ST-PRCT-5609` | `ST-PRCT-5619` | VERIFIED |
| `WP-IFCAP-PRC1` | `2` | `2` | `ST-PRC1-13767` | `ST-PRC1-13768` | VERIFIED |
| `WP-IFCAP-PRC2` | `1` | `1` | `ST-PRC2-15146` | `ST-PRC2-15146` | VERIFIED |
| `WP-IFCAP-PRCR` | `1` | `1` | `ST-PRCR-9931` | `ST-PRCR-9931` | VERIFIED |
| `WP-IFCAP-PRCA` | `50` | `50` | `ST-PRCA-3618` | `ST-PRCA-15169` | VERIFIED |
| `WP-IFCAP-PRCM` | `4` | `4` | `ST-PRCM-3094` | `ST-PRCM-3098` | VERIFIED |
| `WP-IFCAP-PRCN` | `35` | `35` | `ST-PRCN-9940` | `ST-PRCN-9983` | VERIFIED |
| `TOTAL` | `619` | `619` | `INC-1` | `ST-PRCN-9983` | VERIFIED |

The two totals agree at `619`, every register row carries a distinct IEN, and no IEN appears in two epics, because a package's `OPTION` rows are read once and its stories are written from them. — VERIFIED

### 6.3 Every story's criterion exists

Every register row's `Criterion` cell is one of `18` `AC-WP-IFCAP-<family>` identifiers or `AC-INC-1-05`, and each of those `19` identifiers is a row of `blueprint/plan/08-acceptance-criteria.md:159-176` or `:104`. A story cannot name a criterion the artifact does not hold, and the artifact's `AC-DOC-07` check — one criterion for every work package and none for a package that does not exist — is satisfied from this side as well as from artifact 08's. — VERIFIED

### 6.4 Every finding is carried, and each migrated-code one is a story

The join is artifact 08's register against this file: `4` findings in migrated code, each a story in section 4 with the finding's own identifier, its change and its proving test; `9` findings outside migrated code, each attached to the story of the option it gates or to the epic whose namespace carries the unresolved path (section 4.6). No finding identifier is dropped, renamed or merged, which is the join artifact 08 states at `blueprint/understand/08-security-and-vulnerability-assessment.md:184`. — VERIFIED

### 6.5 The six hygiene rules, and where each is checked

| Rule | Where it is checked | Tag |
|---|---|---|
| No story without an acceptance criterion | section 6.3, and every `Criterion` cell of section 5 | VERIFIED |
| No task without a proof | the `Proof` column of every template in section 1.4 and of every spelled-out story; a task row with no proof would be visible as an empty cell | VERIFIED |
| No item from an excluded scope | section 7, and the absence of any story for data migration, a hosting move, a user interface change or a new capability | VERIFIED |
| No story outside the population | section 6.2: every `ST-` story is an `OPTION` row's IEN, and the totals agree at `619` | VERIFIED |
| No second identifier | section 1.1: the epic, the story and the security story each carry an identifier a committed file already gave them | VERIFIED |
| No effort, no price, no date | the searches recorded under `How produced`: no currency amount, no calendar date and no hours figure anywhere in this file | VERIFIED |

### 6.6 The prohibitions, checked

Four searches over this file, each of which a reviewer can repeat: the three placeholder strings the case forbids return no hit; the calendar-date pattern returns no hit; no currency symbol, code, discount or term appears; and no credential or secret value appears — the paths, option IENs and finding identifiers this file names are locations, and no value stands beside one. — VERIFIED

## 7 What this artifact does not do

- It estimates no effort. A story's size is its package's quoted option count, closure and lines; the hours are `10-effort-estimation.md`'s (P4-04), whose one-point calibration is `DG-02`. — VERIFIED
- It states no price. The formulas and the unset rate inputs are `24-pricing.md`'s (P5-06), and no currency amount appears here. — VERIFIED
- It fixes no order of its own. Section 2 applies artifact 13's and says so; a change to the order is a change to that artifact, not to this one. — VERIFIED
- It accepts nothing. Every criterion it names is `NOT RUN` at this commit except `AC-INC-1-05`, which the gate record in section 3.2 meets, and the recorded decision is artifact 23's (P5-05). — VERIFIED
- It designs nothing. The components a task names are the ones `01-target-state-architecture.md` (P3-05) and `02-high-level-design.md` (P3-06) place; a task here says what to read and what to prove. — VERIFIED
- It migrates no data, moves no host, redesigns no screen and adds no capability. The four exclusions are artifact 19's (P5-01), and this file carries no story for any of them. — VERIFIED
- It ports nothing. The only build item the request names is Increment 1, the gate closes it, and no Rust file is changed by this commit. — VERIFIED

## Missing

- The one absence this section records is the recording of OPTION `10270`, the last of the absences below; the five bullets between name the siblings this file takes its evidence from, at the line that holds each, and every one of them is present in this tree. — VERIFIED
- [04 Current-to-future gap analysis](04-current-to-future-gap-analysis.md) (P3-04). It records the retain, modify, add or retire verdict of each of the four migrated-code findings at `blueprint/plan/04-current-to-future-gap-analysis.md:381-384` — three `modify` and one `retain`, the split stated at `:387` — so section 4.1's verdict column quotes each verdict with the line that holds it, and no story's disposition is left unclaimed. — VERIFIED
- [05 Functional requirements](05-functional-requirements.md) (P3-02) and [07 Requirements traceability matrix](07-requirements-traceability-matrix.md) (P3-12). The requirement behind a story is cited rather than promised: the requirement rows are `blueprint/plan/05-functional-requirements.md:154-163` for OPTION `1901` and `:179-183` for OPTION `10270`, and artifact 07 resolves each of them to its work package, backlog item, test and criterion at `blueprint/plan/07-requirements-traceability-matrix.md:114-123` and `:133-137`, the second of those two tables naming `INC-1` with its gate task `INC-1-T1`. — VERIFIED
- [06 Functional parity matrix](06-functional-parity-matrix.md) (P3-11). A `Tier 2` story's boundary task cites the matrix rather than naming a decision it cannot point at: the row form and the three dispositions are `blueprint/plan/06-functional-parity-matrix.md:71-81`, the five verdicts it quotes are `:85-95`, and the increment's own six rows are `PM-10270-01` to `PM-10270-06` at `:200-205`. The task's own proof remains the contract row, which is present. — VERIFIED
- [15 Migration strategy](15-migration-strategy.md) (P4-07) and [23 Validation and acceptance framework](23-validation-and-acceptance-framework.md) (P5-05). The switch-over rule that retires a shim is cited at `blueprint/plan/15-migration-strategy.md:152-160` (§4.1) and the acceptance that closes a criterion is stated as a recorded, deliberate act at `blueprint/plan/23-validation-and-acceptance-framework.md:145-149` (§2.1), with neither restated here. — VERIFIED
- `rust/ifcap-po-inquiry/SPEC.md`, the section titled "Delivery order variant". It is the destination of `INC-1-T1` and holds the gate record at `rust/ifcap-po-inquiry/SPEC.md:4100`, carrying the gate results at `rust/ifcap-po-inquiry/SPEC.md:4123-4128`, the increment marked `NOT STARTED` with the absent file-442 `APCD` cross-reference named as its cause and the node-23 piece-11 field cited from the source as 442,48 `TYPE OF ORDER`, the field the screen reads being present at `Packages/VA FileMan/Globals/DD.zwr:514968`, and the increment's size as the measured zero at `:4160-4167`. `INC-1-T1` is therefore delivered and `AC-INC-1-05` is met at the criterion's own pass bar (`blueprint/plan/08-acceptance-criteria.md:104`), while `blueprint/plan/STATUS.md:102` keeps the increment itself `NOT STARTED`. — VERIFIED
- A recording of OPTION `10270`. No delivery case exists and none can be recorded in this run, so every such case is `NOT COMPARED` (`DG-03`), and no story in this file claims a parity verdict for the increment. — VERIFIED
- Nothing else. Every figure, tier, closure and criterion this file quotes comes from a CSV or a document present at this commit, and the `19` identifier set of section 6.3 is present in artifact 08 in full. — VERIFIED

## 8 What reads this file

| Reader | What it takes from this backlog | Tag |
|---|---|---|
| [07 Requirements traceability matrix](07-requirements-traceability-matrix.md) (P3-12) | the story identifiers as the backlog leg of every requirement's chain, and `INC-1`'s gate result as the end of Increment 1's chain | INFERRED |
| [10 Effort estimation](10-effort-estimation.md) (P4-04) | the epics as the unit a package's effort is stated against, and the story population of `619` as the denominator of any per-option rate | INFERRED |
| [16 Master test strategy](16-master-test-strategy.md) (P4-10) | the four task templates' proof clauses as the tests each story's evidence comes from, and the recording task's owner as the customer's obligation | INFERRED |
| [23 Validation and acceptance framework](23-validation-and-acceptance-framework.md) (P5-05) | the criterion each story names as the precondition of its acceptance, and the rule that acceptance is a separate recorded act | INFERRED |
| [24 Pricing](24-pricing.md) (P5-06) | the story count and the tier mix per epic, which the price's quantities are summed over | INFERRED |

No epic is added, split, renamed or merged by those artifacts. A change to the grouping is a change to `measure_work.py` and a re-run of it, and a change to a story's criterion is a change to artifact 08; neither is an edit to this file's tables. — VERIFIED
