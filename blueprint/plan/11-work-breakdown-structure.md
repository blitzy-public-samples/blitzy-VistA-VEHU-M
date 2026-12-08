# 11 Work breakdown structure (P4-01)

This document defines the work packages the whole project is planned and priced in. It partitions the classified IFCAP population — the `619` options of type `R` registered in `Packages/Kernel/Globals/19+OPTION.zwr`, each with the routine closure it exercises — into `18` work packages, states the rule that placed every one of them in exactly one package, and proves the partition from the committed measurement rather than asserting it. Two files own its quantities and this document owns neither: `blueprint/tools/plan/tiers.csv` classifies the options into tiers, and `blueprint/tools/plan/work.csv` holds the partition, with one `OPTION` row per classified option, one `PACKAGE` roll-up per work package and one `TOTAL` row. The document summarizes and links both and re-measures neither (CC-4), so a re-run of the two scripts corrects every figure below at once.

It defines the work and nothing else: no effort is estimated here, no price is stated and no sequence is fixed. Those belong to `10-effort-estimation.md` (P4-04), `24-pricing.md` (P5-06) and `13-implementation-sequencing.md` (P4-05), which read `work.csv` and this structure rather than inventing a second one.

## Purpose and scope

Three questions are answered, each with one owner. Which options are being planned: `blueprint/tools/plan/tiers.csv`, summarized in section 1. Which work package each of them belongs to and on what basis: `blueprint/tools/plan/work.csv`, whose rule is stated in section 2 and whose roll-ups are linked in section 3. Whether the packages are a partition — every option placed once, none in two packages, none left out: section 4, checked against the same CSV.

The unit of account is the work package: one family of IFCAP options, named `WP-IFCAP-<family>`, holding a set of options that share a routine namespace and, because of that, a set of routines a single increment of work would cover. Every option belongs to exactly one package by construction, and the `TOTAL` row states the arithmetic of that placement, so the structure cannot lose an option or count one twice without the CSV showing it.

Out of scope, and named so that no reader mistakes this file for something larger. It does not classify the option families into tiers — that is `tiers.csv` and `10-effort-estimation.md`; it repeats the tier counts a package happens to hold and assigns none. It does not schedule, estimate, price or sequence. It does not decide what is worth building: an option is in the build only if it is an IFCAP option of type `R` or `A` with an entry point resolved in the option register (CC-5), and whether that option ever gets ported is a decision the later artifacts take. And it holds no option that is not in `tiers.csv`: the population is copied from that file, never recomputed, so an option it does not classify cannot enter a package here.

## Sources read

Every source below was read in this checkout while this document was written, and the two CSVs were parsed with the Python `csv` module rather than by field-splitting a shell pipeline, because several option names carry a comma inside a quoted field.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The partition | `blueprint/tools/plan/work.csv` | read directly: all `639` lines — the header, `619` `OPTION` rows, `18` `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638` and the `TOTAL` row at `blueprint/tools/plan/work.csv:639` | every figure in sections 1, 3 and 4: the option counts, the tier composition, the closure-routine and line-of-M roll-ups, the `UNASSIGNED` and `TOTAL` rows | VERIFIED |
| The classification | `blueprint/tools/plan/tiers.csv` | read directly: the header, all `619` `OPTION` rows, the three `TIER` rows ending at `blueprint/tools/plan/tiers.csv:621-623` and the `TOTAL` row at `blueprint/tools/plan/tiers.csv:636` | the population definition, the tier composition the packages carry, and the option set the partition covers | VERIFIED |
| The partition script | `blueprint/tools/plan/measure_work.py` | read directly: the family rule at `blueprint/tools/plan/measure_work.py:19` with its four cases at `:23-37`, the package identifiers at `:54-59`, the tier composition at `:61-68`, the line-of-M rule at `:70-80` and the closed failure behaviour at `:104` | the rule quoted in section 2, the naming convention, and what a `PACKAGE` row's counts mean | VERIFIED |
| The tier script | `blueprint/tools/plan/measure_tiers.py` | read directly: the population it partitions and the calibration it requires before it writes a tier count | that the `619` rows are the classified type `R` options, and that the tiers a package carries are `measure_tiers.py`'s assignment and not this document's | VERIFIED |
| The option census | `blueprint/understand/data/options.csv` | read directly: the header and all `1,035` rows, option `1901` at `blueprint/understand/data/options.csv:95` and option `10270` at `blueprint/understand/data/options.csv:838` | the `type` column behind section 5, and the registered entry routine every type `R` row carries, which is what makes the family rule decidable | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly at the two option records this document names: `Packages/Kernel/Globals/19+OPTION.zwr:14687` for option `1901` and `:81148` for option `10270`, and scanned for its menu child entries in section 2.3 | the two options the plan's reference points sit on, and the menu-membership measurement | VERIFIED |
| The ported entry point | `Packages/IFCAP/Routines/PRCHRPT.m` | read directly at `Packages/IFCAP/Routines/PRCHRPT.m:11`, the delivery-order screen | the routine whose four-character prefix gives the `PRCH` family key of the worked example, and the screen the delivery-order variant adds | VERIFIED |
| The registry | `Packages.csv` | read directly: the IFCAP row at `Packages.csv:971` | the `PRC` prefix the IFCAP package registers, which is why the family keys of this population begin `PRC` | VERIFIED |
| The functional specification | `blueprint/understand/04-current-state-functional-specification.md` | read directly: the population table, including `blueprint/understand/04-current-state-functional-specification.md:76` and `:77` | the type `R` or `A` census of `774` options, and the reconciliation of the request's `662` with the export | VERIFIED |
| The case record and its records | `blueprint/plan/CASE.md`, `blueprint/plan/STATUS.md`, `blueprint/plan/DEGRADATION-LOG.md` | read directly: the case's six parts, the `P4-01` ledger row, and the log's ID map with its entries `DG-00a` to `DG-04` | the `DG-NN` identifiers this document cites, and the state of the artifact set it links into | VERIFIED |

## How produced

The partition was not made here. It was made once by `measure_work.py`, which takes the repository root as its only argument, writes `blueprint/tools/plan/work.csv` and nothing else, and fails closed with one line naming a missing input rather than writing a partial CSV. This document read that file, counted its rows, and checked the identity the AAP sets as this artifact's evidence — the packages partition every option in `tiers.csv`, none in two packages and none unassigned — against the file itself.

| Step | Method | Result | Tag |
|---|---|---|---|
| Population read | the `row_kind` column of both CSVs counted, with the option sets compared as sets of IENs | `619` `OPTION` rows in `tiers.csv` and `619` in `work.csv`, and the two IEN sets identical: the partition covers exactly the classified population | VERIFIED |
| Every option placed once | the distinct `option_ien` values of the `OPTION` rows counted and compared with the row count — derivation: a duplicated IEN is the only way one option enters two packages | `619` rows, `619` distinct IENs, no IEN twice, so no option sits in two packages | VERIFIED |
| Every package accounted for | the `option_count` cells of the `18` `PACKAGE` rows summed and compared with the `TOTAL` row | `619` — the package option counts sum to the population, with nothing left over | VERIFIED |
| The placement bases counted | the `family_basis` column of the `OPTION` rows counted by value | `574` placed by `entry_routine_family`, `45` by `option_name_family`, `0` by `catch_all` and `0` unassigned | VERIFIED |
| The `TOTAL` row read | `blueprint/tools/plan/work.csv:639` | `packages=18 unassigned=0`, `619` options, `787` closure routines, `66,894` lines of M, and the tier columns `71` / `218` / `330` | VERIFIED |
| The tier census compared | the `TIER` rows of `tiers.csv` against the tier columns of the `work.csv` `TOTAL` and `PACKAGE` rows | the three columns sum to the `TIER` rows of `tiers.csv` — `71`, `218` and `330` in both files — and each `PACKAGE` row's three tier cells sum to its `option_count`, so every option carries one of the three tiers | VERIFIED |
| The type split read | the `type` column of `blueprint/understand/data/options.csv` counted, derivation: rows per value over the file's `1,035` data rows | type `R` `619`, type `A` `155`, types `R` or `A` `774`, and `261` rows of the other six types | VERIFIED |
| Menu membership measured | the `,10,` child entries of `Packages/Kernel/Globals/19+OPTION.zwr` scanned, derivation: distinct `(menu IEN, child name)` pairs | `12,406` child entries over `10,659` distinct child names, `1,257` of those names listed under more than one menu, which is why a menu grouping cannot be a partition | VERIFIED |
| Citations checked | every `path:line` and `routine.m:line` citation in this document opened at its line and tested for content | every citation resolves to a file in the tree and to a non-empty line, which is `check_docs.py` check 3's pass bar for this file | VERIFIED |
| Placeholder, date, currency and secret scan | text searches of this file for the three placeholder strings SC-12 forbids, for a calendar-date pattern, for a currency amount, and for a credential value | no placeholder string, no calendar date, no currency amount or term, and no credential value anywhere | VERIFIED |

## Assumptions

- The population is the type `R` options and only those, because the request names that population for classification; the type `R` or `A` census is artifact 04's population and section 5 states why it is inventoried rather than partitioned. — VERIFIED
- A work package is a routine-namespace family, not a deliverable release and not a team: nothing about staffing, sequence or size follows from the grouping itself, and the later artifacts that need those quantities derive them from `tiers.csv` and `work.csv`. — INFERRED
- The grouping is fixed by the option's registered entry routine wherever one exists, because the register carries one for every type `R` row of the census; the option-name token is a fallback for an entry routine outside the `PRC`/`PRX` namespaces and not a second opinion about the same option. — VERIFIED
- A package's closure-routine count and line-of-M count are that package's own distinct closure, while the `TOTAL` row counts distinct routines over the whole population, so the package figures sum higher than the total and the difference is routine sharing rather than an arithmetic fault (section 4.4). — VERIFIED
- Every option of the population lands in one of the three tiers, so a package's three tier cells sum to its `option_count` and no option sits outside the classification; the four `WP-IFCAP-PRCM` options take the rule's Tier 1 fallback because their entry routines are files in no package directory, and their rows carry the verdict `NOT VERIFIED` rather than a fourth class (`blueprint/tools/plan/measure_tiers.py:95-106`). — VERIFIED
- Increment 1, OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`, sits in `WP-IFCAP-PRCH` at `blueprint/tools/plan/work.csv:489` with option `1901` at `:69`, so the first increment and the already-ported option share one package, one tier and one closure of `7` routines and `572` lines. — VERIFIED
- The artifact set's counts are the same here as in the rest of the set: `8` Step 2 artifacts, `24` Step 3 artifacts, `3` run records, `8` measurement scripts, `9` committed CSVs, `32` artifacts and `2` indexes. — VERIFIED
- No option of type `A` is a work package row, so the plan's work is smaller than the inventory it rests on: the `155` type `A` options are documented by artifact 04 and carried into the build only through the sequencing artifact's own decisions. — INFERRED

## Open questions

- Which population the request's `662` type `R` or `A` options describe. The census reproduces `619` type `R` exactly and gives `155` type `A`, so `774` options are of type `R` or `A`; the request's `662` and the `43` it implies cannot be reproduced from the export, which `blueprint/understand/04-current-state-functional-specification.md:76` and `:77` record. The partition follows the measured population, and the reconciliation stays `NOT VERIFIED`. — NOT VERIFIED
- Whether the four `WP-IFCAP-PRCM` options should ever enter the build. Their entry points are `PRCMDOC`, `PRCMTR` and `PRCMRD`, files in no package directory, so no exercised closure could be measured: `tiers.csv` gives each of them the Tier 1 fallback and the verdict `NOT VERIFIED` with `0` closure routines and `0` lines of M, and a later run that builds one of them would need a closure the source does not offer here. — NOT VERIFIED
- Whether the customer's own reporting boundary follows the routine-namespace families this structure uses. Several families are registered to other packages in the registry while carrying `PRC` names — `blueprint/understand/04-current-state-functional-specification.md:53` records the `PRCA` and `PRCN` case — so a customer whose reporting boundary follows the `9.4` package register would see the same options grouped differently. — NOT VERIFIED
- Whether the `WP-IFCAP-PRCA` package's mixed basis needs splitting. `45` of its `50` options are placed by their name token and `5` by an entry routine, and the `PACKAGE` row publishes the dominant basis alone, which is a labelling compromise rather than a partition fault. — INFERRED

## 1 The population this structure partitions

The partition covers the IFCAP options of type `R` — the report options the request names for classification — and nothing else. It is the same set the tier classification covers, read from the same rows, so the structure and the classification cannot drift apart.

| Quantity | Value | Where it is held | Tag |
|---|---|---|---|
| IFCAP options of type `R`, the classified population | `619` | the `TIER` rows of `blueprint/tools/plan/tiers.csv:621-623`, whose option counts sum to the `TOTAL` row at `:636` | VERIFIED |
| IFCAP options of type `R` or `A` in the census | `774` | derivation: the `type` column of `blueprint/understand/data/options.csv`, `619` of type `R` plus `155` of type `A` | VERIFIED |
| `OPTION` rows in the partition | `619` | the `row_kind` column of `blueprint/tools/plan/work.csv` | VERIFIED |
| Distinct option IENs over those rows | `619` | derivation: distinct `option_ien` values of the `OPTION` rows, one row per option and no option twice | VERIFIED |
| Work packages | `18` | the `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638` | VERIFIED |
| Options placed in no package | `0` | the `TOTAL` row's note, `blueprint/tools/plan/work.csv:639` | VERIFIED |

### 1.1 Why the population is the type `R` options

The request names the type `R` population for classification, and `measure_tiers.py` classifies exactly those rows, so the partition inherits the population rather than choosing one. The wider census of type `R` or `A` options — `774` rows — belongs to `blueprint/understand/04-current-state-functional-specification.md`, which inventories it; section 5 states where the difference sits and why it is inventory rather than work. Nothing in the partition depends on an option outside the `619`: `measure_work.py` reads `options.csv` for two things only, the registered entry routine and a name where `tiers.csv` holds none, and an option absent from `tiers.csv` cannot enter a work package.

### 1.2 The tier composition the packages carry

The tiers are `measure_tiers.py`'s assignment and this structure quotes them; it assigns none and re-measures none.

| Tier | Options | What the tier means | Tag |
|---|---|---|---|
| `T1` | `71` | read-only roll-and-scroll: `READ`, `W !`, `W ?n`, form feed, with no FileMan template, date prompt, queue or screen control in the exercised closure (`blueprint/tools/plan/tiers.csv:621`) | VERIFIED |
| `T2` | `218` | a FileMan print or sort template, a `^%DT` date prompt, TaskMan queueing, List Manager or ScreenMan in the exercised closure (`blueprint/tools/plan/tiers.csv:622`) | VERIFIED |
| `T3` | `330` | a write path, an RPC, an HL7 driver or a background job in the exercised closure (`blueprint/tools/plan/tiers.csv:623`) | VERIFIED |
| Total | `619` | the three rows sum to the population, which the `TOTAL` row states at `blueprint/tools/plan/tiers.csv:636` | VERIFIED |

The three tier rows sum to the population and the partition carries the same composition: the `TOTAL` row of `work.csv` publishes `71`, `218` and `330`, and every option of the population is placed in exactly one work package, so the package tier cells and the `TIER` rows account for the same `619` options.
What a tier means for effort is `10-effort-estimation.md`'s question, and its calibration rests on one measured point, which `blueprint/plan/DEGRADATION-LOG.md` records as `DG-02`.

## 2 The partition rule

### 2.1 The rule, as the file that applies it states it

One rule decides the package, applied case by case in a fixed order, and the losing cases never fire once a case matches. It is quoted here from `blueprint/tools/plan/measure_work.py:19`, where its four cases occupy `blueprint/tools/plan/measure_work.py:23-37`.

| Case | The condition, and the value it writes to `family_basis` | Options placed by it | Tag |
|---|---|---|---|
| 1 | `entry_routine_family` — the option's exercised-closure root routine, whose four-character prefix is the family key when it begins `PRC` or `PRX`, so `PRCHRPT` gives `PRCH`; the degraded variant of this same case writes `closure_head_family` instead, never `entry_routine_family`, when `blueprint/understand/data/options.csv` does not carry the option or exists but cannot be used, the closure list head then standing in for the registered entry routine and one warning line naming that file going to stderr (`0` options here) | `574` | VERIFIED |
| 2 | `option_name_family` — otherwise the first whitespace-delimited token of the option name, when that token begins `PRC` or `PRX` and is at least four characters, so `PRCAC WAIVED PART` gives `PRCA` | `45` | VERIFIED |
| 3 | `catch_all` — otherwise `PRC-OTHER`, for an option whose entry point lives in another package or whose name carries no `PRC` or `PRX` token | `0` | VERIFIED |
| 4 | `WP-IFCAP-UNASSIGNED` plus a `row_kind=UNASSIGNED` row — reserved for an option row whose IEN is empty, which no rule above can place, so a genuinely unplaceable row is visible rather than dropped | `0` | VERIFIED |

The order of the cases is part of the rule and not an implementation detail: an option whose entry routine carries a `PRC` prefix is placed by case 1 even when its name would give another family, so the package follows the code the option runs rather than the label it carries. Case 3 never fired on this tree — `work.csv` holds no `PRC-OTHER` package — because every option whose entry point lies outside the `PRC`/`PRX` namespaces still carries a `PRC` name token; case 4 never fired because no `OPTION` row of `tiers.csv` lacks an IEN. Both absences are published facts rather than omissions: a package is written only when an option lands in it (`blueprint/tools/plan/measure_work.py:54-59`), so a case that fires nowhere leaves no row.

### 2.2 Why the root routine is the registered entry routine

The family key is read from the routine the option enters, not from the head of its closure list, and the difference is large enough to have changed the whole structure. `tiers.csv` stores each closure alphabetically, so `PRCFSITE` — the site-context wrapper most closures call — sorts first in almost all of them; reading rule 1 off that list head would have put `279` of the `619` options in `PRCF` and only `50` in `PRCH`, an artifact of sort order rather than of the source (`blueprint/tools/plan/measure_work.py:39-52`). The registered entry routine instead reproduces the routine census `measure_inventory.py` measures for the same prefixes, which is the check that the grouping follows the source.

The family key is the first four characters of that routine, and the package identifier is `WP-IFCAP-<family>` (`blueprint/tools/plan/measure_work.py:191`), built from the family key alone and labelled `IFCAP <family> option family`. The prefix test accepts the two IFCAP namespaces, `PRC` and `PRX` (`blueprint/tools/plan/measure_work.py:198`), at a fixed width of four characters (`blueprint/tools/plan/measure_work.py:199`). A package is named from its family key alone because the most frequent second word of an option name is a numeric or abbreviated token in several families, and a label built from one would assert a business meaning the source does not support (`blueprint/tools/plan/measure_work.py:54-59`).

Worked through on the option the plan rests on: option `1901` `PRCH DISPLAY PO` enters `EN3^PRCHRPT` — the entry action is the `25` node of the option at `Packages/Kernel/Globals/19+OPTION.zwr:14691`, and the routine is the `entry_routine` cell at `blueprint/understand/data/options.csv:95` — so its family key is `PRCH` and it lands in `WP-IFCAP-PRCH` at `blueprint/tools/plan/work.csv:69`. Option `10270` `PRCH DISPLAY DELIVERY ORDER` enters the same routine with `PRCHDELV` set, so it lands in the same package at `blueprint/tools/plan/work.csv:489`.

### 2.3 Why the alternatives were rejected

Each alternative was tested against the export before the family rule was adopted, and each fails a property the structure needs rather than merely being less convenient.

| Alternative | Why it cannot carry the structure | Evidence | Tag |
|---|---|---|---|
| By menu | Menu membership is many-to-many: `12,406` child entries name `10,659` distinct children, and `1,257` of those names are listed under more than one menu, so an option would fall in several packages and the option count would stop reconciling with the population | derivation: distinct `(menu IEN, child name)` pairs read from the `,10,` child entries of `Packages/Kernel/Globals/19+OPTION.zwr` | VERIFIED |
| By department | The option record carries no department: its zero node holds name, menu text, out-of-order message, type, creator, lock and package, and the entry action and routine sit in the `20` and `25` nodes, so no field of the record states an organisational owner | `Packages/Kernel/Globals/19+OPTION.zwr:14687`, `:14690` and `:14691`, with the position coding at `blueprint/tools/understand/measure_options.py:15` | VERIFIED |
| By tier | A tier classifies an option; it does not divide work. `12` of the `18` packages hold options of more than one tier, and the same routine serves options in different tiers, so a tier shard would count one routine's work in two packages | the tier columns of the `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638`; derivation: `968` package closure routines against `787` distinct over the population, the gap being routine sharing | VERIFIED |
| By alphabetical range of the family key | It would split one closure for no reason the source carries, and it would place `PRCHRPT`, `PRCHPAT` and `PRCHDP1` — a single exercised closure — in different ranges | the closure column of `blueprint/tools/plan/tiers.csv:69` | INFERRED |

The family rule survives what each of them fails: it is decidable from fields the export carries for every option (all `619` type `R` rows of `options.csv` have a non-empty `entry_point` and `entry_routine`), it places each option once, and the basis that decided each placement is written beside the row in the `family_basis` column, so a reviewer can audit a single assignment without re-running the script.

## 3 The work packages

One row per `PACKAGE` row of `blueprint/tools/plan/work.csv:621-638`, in the CSV's own order, with the `TOTAL` row the file publishes last. The table carries what the CSV does not — the boundary this document owns, the family basis behind each package and the acceptance-criterion key — and links each package's option count, tier split, closure routines and lines of M to the CSV row that publishes them rather than reprinting them; the three tier cells of a `PACKAGE` row sum to its `option_count`, which is the identity the row carries by construction (`blueprint/tools/plan/measure_work.py:61-68`).

| Work package | Name | Family basis | Acceptance criterion | Option count, tiers, closure and lines of M | Tag |
|---|---|---|---|---|---|
| `WP-IFCAP-PRC1` | IFCAP PRC1 option family | `entry_routine_family` | `WP-IFCAP-PRC1` | `blueprint/tools/plan/work.csv:621` | VERIFIED |
| `WP-IFCAP-PRC2` | IFCAP PRC2 option family | `entry_routine_family` | `WP-IFCAP-PRC2` | `blueprint/tools/plan/work.csv:622` | VERIFIED |
| `WP-IFCAP-PRC5` | IFCAP PRC5 option family | `entry_routine_family` | `WP-IFCAP-PRC5` | `blueprint/tools/plan/work.csv:623` | VERIFIED |
| `WP-IFCAP-PRCA` | IFCAP PRCA option family | `option_name_family` | `WP-IFCAP-PRCA` | `blueprint/tools/plan/work.csv:624` | VERIFIED |
| `WP-IFCAP-PRCB` | IFCAP PRCB option family | `entry_routine_family` | `WP-IFCAP-PRCB` | `blueprint/tools/plan/work.csv:625` | VERIFIED |
| `WP-IFCAP-PRCD` | IFCAP PRCD option family | `entry_routine_family` | `WP-IFCAP-PRCD` | `blueprint/tools/plan/work.csv:626` | VERIFIED |
| `WP-IFCAP-PRCE` | IFCAP PRCE option family | `entry_routine_family` | `WP-IFCAP-PRCE` | `blueprint/tools/plan/work.csv:627` | VERIFIED |
| `WP-IFCAP-PRCF` | IFCAP PRCF option family | `entry_routine_family` | `WP-IFCAP-PRCF` | `blueprint/tools/plan/work.csv:628` | VERIFIED |
| `WP-IFCAP-PRCG` | IFCAP PRCG option family | `entry_routine_family` | `WP-IFCAP-PRCG` | `blueprint/tools/plan/work.csv:629` | VERIFIED |
| `WP-IFCAP-PRCH` | IFCAP PRCH option family | `entry_routine_family` | `WP-IFCAP-PRCH` | `blueprint/tools/plan/work.csv:630` | VERIFIED |
| `WP-IFCAP-PRCM` | IFCAP PRCM option family | `entry_routine_family` | `WP-IFCAP-PRCM` | `blueprint/tools/plan/work.csv:631` | VERIFIED |
| `WP-IFCAP-PRCN` | IFCAP PRCN option family | `entry_routine_family` | `WP-IFCAP-PRCN` | `blueprint/tools/plan/work.csv:632` | VERIFIED |
| `WP-IFCAP-PRCO` | IFCAP PRCO option family | `entry_routine_family` | `WP-IFCAP-PRCO` | `blueprint/tools/plan/work.csv:633` | VERIFIED |
| `WP-IFCAP-PRCP` | IFCAP PRCP option family | `entry_routine_family` | `WP-IFCAP-PRCP` | `blueprint/tools/plan/work.csv:634` | VERIFIED |
| `WP-IFCAP-PRCR` | IFCAP PRCR option family | `entry_routine_family` | `WP-IFCAP-PRCR` | `blueprint/tools/plan/work.csv:635` | VERIFIED |
| `WP-IFCAP-PRCS` | IFCAP PRCS option family | `entry_routine_family` | `WP-IFCAP-PRCS` | `blueprint/tools/plan/work.csv:636` | VERIFIED |
| `WP-IFCAP-PRCT` | IFCAP PRCT option family | `entry_routine_family` | `WP-IFCAP-PRCT` | `blueprint/tools/plan/work.csv:637` | VERIFIED |
| `WP-IFCAP-PRCV` | IFCAP PRCV option family | `entry_routine_family` | `WP-IFCAP-PRCV` | `blueprint/tools/plan/work.csv:638` | VERIFIED |
| `TOTAL` | total of every work package | — | — | the population totals are the `blueprint/tools/plan/work.csv:639` `TOTAL` row's, quoted in section 4.3 | VERIFIED |

The acceptance-criterion column names the key that [08 Acceptance criteria](08-acceptance-criteria.md) (P4-09) resolves for the package: the AAP requires that artifact to hold at least one criterion per work package in `work.csv`, and the criterion itself is not restated here, because a restated criterion is a second copy that can disagree with the artifact that owns it. That artifact is present at `blueprint/plan/08-acceptance-criteria.md`, where its section 2.3 states the criterion `AC-WP-IFCAP-<family>` for each of the `18` packages at `blueprint/plan/08-acceptance-criteria.md:159-176`, so each cell carries the work-package ID that artifact resolves and each key finds its criterion there. — VERIFIED

### 3.1 What the rows say

Five facts follow from the `PACKAGE` rows of `blueprint/tools/plan/work.csv` that the table links, and each is what the later artifacts read it for.

- `WP-IFCAP-PRCH` is the largest package by every quantity `blueprint/tools/plan/work.csv` publishes: `193` of the `619` options, derivation `193 / 619`, over `243` routines and `22,944` lines of M. It holds both options the plan's evidence rests on, option `1901` at `blueprint/tools/plan/work.csv:69` and option `10270` at `:489`, so the first increment and the already-ported option are one package.
- Two packages are measured over the routine files of the package that owns their options' entry points rather than over `Packages/IFCAP/Routines`: `WP-IFCAP-PRCA`, whose `50` options all enter a routine file under `Packages/Accounts Receivable/Routines`, carries `74` closure routines and `12,578` lines of M, and `WP-IFCAP-PRCN`, whose `35` options all enter one under `Packages/Equipment Turn-In Request/Routines`, carries `35` closure routines and `1,722` lines of M. One package carries no closure at all: `WP-IFCAP-PRCM`'s `4` options enter `PRCMDOC`, `PRCMTR` and `PRCMRD`, files in no package directory, so no exercised closure could be measured and the row publishes `0` routines and `0` lines of M (`blueprint/tools/plan/measure_tiers.py:95-106`).
- `WP-IFCAP-PRCA` is the one package whose published `family_basis` is `option_name_family`, and the value is the dominant basis rather than the only one: `45` of its `50` options were placed by their name token and `5` by an entry routine. The `PACKAGE` row publishes the dominant value (`blueprint/tools/plan/measure_work.py:54-59`), so the label is a summary and the per-option basis in the `OPTION` rows is the record.
- The write tier is concentrated rather than spread: `WP-IFCAP-PRCH` holds `121` of the `330` `T3` options, `WP-IFCAP-PRCP` `49`, `WP-IFCAP-PRCF` `39` and `WP-IFCAP-PRCS` `28`, so four of the `18` packages carry `237` of the population's `330` write paths, derivation `121 + 49 + 39 + 28`.
- Fifteen packages hold more than one option and three hold exactly one — `WP-IFCAP-PRC2`, `WP-IFCAP-PRC5` and `WP-IFCAP-PRCR` — so the structure is a few large families and a tail of small ones. No package is empty, because a package is written only when an option lands in it (`blueprint/tools/plan/measure_work.py:54-59`).

## 4 The partition check

The AAP sets this artifact's evidence as a property of the CSV: the work packages partition every option in `tiers.csv`, with no option in two packages and none unassigned. Each clause is checked against the file below, and a reader can repeat every check from a checkout at the base commit.

### 4.1 Every option is placed, and placed once

`blueprint/tools/plan/work.csv` carries `619` `OPTION` rows and `619` distinct `option_ien` values, so no option appears twice; the same set of IENs as `tiers.csv`'s `OPTION` rows, compared as sets, so no option is missing; and the `18` `PACKAGE` rows' `option_count` cells sum to `619`, so every placement is accounted for in a roll-up. The three statements together are the partition property, and the derivation of each is one pass over the CSV: row count, distinct count, and the sum of a column.

### 4.2 No `UNASSIGNED` row

The file holds rows of three kinds and no others: `619` `OPTION`, `18` `PACKAGE` and `1` `TOTAL`. There is no `row_kind=UNASSIGNED` row, which is the outcome the rule reserves for an option row with no IEN (`blueprint/tools/plan/measure_work.py:35-37`), and none occurred, so no option escaped the family rules and no `DG-NN` entry is needed for one. Had the row existed, this section would list what it held, why it could not be placed, and the log entry that records it.

### 4.3 The `TOTAL` row

`blueprint/tools/plan/work.csv:639` reads `packages=18 unassigned=0` and publishes `619` options over the three tier columns `71`, `218` and `330`, with `787` closure routines and `66,894` lines of M over the whole population. It is the file's own statement of the partition's arithmetic, and this document quotes it rather than restating a computed total.

### 4.4 Why the package routine and line figures sum higher than the `TOTAL`

The `18` `PACKAGE` rows' closure-routine cells sum to `968` and their line cells to `83,244`, while the `TOTAL` row publishes `787` and `66,894`, and the difference is routine sharing rather than an arithmetic fault. A `PACKAGE` row counts the distinct closure routines of its own options and their whole-file line counts (`blueprint/tools/plan/measure_work.py:70-80`), so a utility that serves two families — `PRCFSITE` serves almost all of them — is counted in each family that uses it; the `TOTAL` row instead counts the union of every closure over the whole population, so each routine is counted once. The partition property is stated over options and not over routines, which is why the option counts reconcile exactly and the routine counts do not, and a reader comparing the two figures should read `968` as package-local and `787` as population-wide. Derivation: the closure-routine and `lines_of_m` cells of those `18` `PACKAGE` rows summed, against the `TOTAL` row of the same file.

## 5 Out-of-partition items

The structure covers the type `R` options. The IFCAP census is wider, and the options outside the partition are inventoried rather than planned, for the reason the request gives: it names the type `R` population for classification.

| Option type | Rows in the census | In the partition | Where it is accounted for instead | Tag |
|---|---|---|---|---|
| `R`, report | `619` | `619` | this document, sections 1 to 4 | VERIFIED |
| `A`, action | `155` | `0` | `blueprint/understand/04-current-state-functional-specification.md`, one entry per option with a read-only or writing marking | VERIFIED |
| `M`, `P`, `I`, `E`, `S`, `B` | `261` | `0` | the population table of the same inventory, which counts these types without an entry per option | VERIFIED |
| Total IFCAP-prefixed options | `1,035` | `619` | derivation: the `type` column of `blueprint/understand/data/options.csv`, whose row count this table sums | VERIFIED |
| Options of type `R` or `A`, artifact 04's population | `774` | `619` | derivation: `619` of type `R` plus `155` of type `A` | VERIFIED |
| The request's stated population | `662` | — | quoted from the request; it does not reproduce from the export, and `blueprint/understand/04-current-state-functional-specification.md:76` and `:77` record it as `NOT VERIFIED` with the `43` type `A` options it implies | NOT VERIFIED |

Two consequences follow. The build's work is the `619` options and not the `774`, so a plan that priced the type `R` or `A` census would price `155` options that are inventoried only; and the `662` figure cannot be used as a population without contradicting a CSV in the tree, so the measured `774` stands and the request's figure is recorded as unreconciled rather than adopted. The reconciliation is artifact 04's to hold, and this document links it instead of repeating it.

## 6 What each package does not include

Four exclusions hold for every package in the table, and each is a scope decision of the request rather than a gap in this structure (AAP 0.3.1). Each is stated once and pointed at the artifact that owns it.

- **No data migration.** A package covers code that reads the FileMan globals where they are; no package converts a store, moves a global or changes a data model, and the excluded data migration is named with its consequence in `19-defined-scope-of-delivery.md` (P5-01).
- **No hosting change.** A package covers routines and their Rust counterparts; none moves where VistA runs, changes the bridge's deployment or touches the recording host, which `19-defined-scope-of-delivery.md` records as an infrastructure move the plan excludes.
- **No new business capability.** A package reproduces behaviour the source already has and adds none; no screen is redesigned, no report is invented and `frontend/**` is unchanged, as `19-defined-scope-of-delivery.md` and `06-functional-parity-matrix.md` (P3-11) state.
- **No option outside IFCAP.** A package holds IFCAP options of type `R` only; every other package in the export is inventory, and the packages outside IFCAP enter the plan only as the wider scope that `17-transformation-feasibility-assessment.md` (P2-08) assesses for feasibility and `19-defined-scope-of-delivery.md` (P5-01) bounds.

## 7 How the rest of the plan reads this file

The structure is the join between the classification and everything that is planned or priced, so five artifacts read it and none of them re-derives it.

| Artifact | What it takes from this structure | Tag |
|---|---|---|
| `09-engineering-backlog.md` (P4-02) | one epic per work package, and the first story is Increment 1 in `WP-IFCAP-PRCH`, which is `NOT STARTED` for the reason `DG-01` records rather than for anything this structure decides | VERIFIED |
| `10-effort-estimation.md` (P4-04) | the package boundaries and their option and line quantities; the calibration that turns them into effort is that artifact's, and its one-point basis is `DG-02` | VERIFIED |
| [08 Acceptance criteria](08-acceptance-criteria.md) (P4-09) | the key of every package's criterion, which is the work-package ID in the column above | INFERRED |
| `12-work-dependency-matrix.md` (P4-03) | the packages as the units whose cross-package dependencies are recorded | VERIFIED |
| `24-pricing.md` (P5-06) | the package quantities, with the rate inputs `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` named as `UNSET` there rather than supplied here | VERIFIED |

No package is added, split, renamed or merged by those artifacts: a different grouping would make this document and `work.csv` disagree with the backlog and the price at once, so a change to the grouping is a change to `measure_work.py` and a re-run of the two scripts, not an edit to any artifact's table.

## Missing

- [08 Acceptance criteria](08-acceptance-criteria.md) (P4-09): the criterion each package is proved by is held there, one per work package, keyed `AC-WP-IFCAP-<family>`, in its section 2.3 at `blueprint/plan/08-acceptance-criteria.md:159-176`, each ID the work-package ID with `AC-` in front; its text is not restated here, because a restated criterion is a second copy that can disagree with the artifact that owns it (CC-4).
- Nothing else. `blueprint/tools/plan/work.csv`, `blueprint/tools/plan/tiers.csv` and `blueprint/understand/data/options.csv` are all present, so no figure here is `NOT VERIFIED` for want of its measurement, and no option is unplaced, so no `DG-NN` entry beyond those the assumptions and open questions above already cite attaches to this artifact.

