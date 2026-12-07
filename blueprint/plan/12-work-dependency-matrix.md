# 12 Work dependency matrix (P4-03)

This document records every routine-to-routine dependency in the export that crosses two work packages of the partition `blueprint/plan/11-work-breakdown-structure.md` defines, states the direction each one imposes on the port, and names every dependency the port deliberately does not carry. Two committed files own its numbers and it owns neither: `blueprint/understand/data/call-edges.csv` is the static call graph of the whole export, one row per distinct routine-to-routine reference, produced by `blueprint/tools/understand/measure_callgraph.py`, and `blueprint/tools/plan/work.csv` is the work-package partition, produced by `blueprint/tools/plan/measure_work.py`. This document reads both, aggregates them under one rule it states in section 1.3, and re-measures neither (CC-4: `call-edges.csv` is the single owner of edge data and `measure_callgraph.py` the only producer).

It fixes no order, no effort and no price. The order is [13 Implementation sequencing](13-implementation-sequencing.md) (P4-05)'s, the effort is [10 Effort estimation](10-effort-estimation.md) (P4-04)'s and the price is [24 Pricing](24-pricing.md) (P5-06)'s; section 5 supplies the direction those three read, and hands the order to artifact 13 by section reference rather than stating it here.

## Purpose and scope

Three questions, one owner each. What a dependency is in this plan is section 1: its unit is a call edge whose caller and callee sit in two different work packages, and section 1.3 states the rule that decides which package a routine belongs to. Which cross-package dependencies exist, how heavy each is and which way each points is section 2, one row per directed pair. Which edges the port deliberately does not carry, and why each is excluded, is section 3. Section 4 puts the prerequisites and the non-code blockers per work package, section 5 states what the matrix implies for sequencing, and section 6 measures the IFCAP slice's internal density.

Outside it, named so that no reader mistakes this file for something larger. It does not estimate, price, schedule or sequence, and it assigns no state to any artifact. It does not classify an option into a tier: that dimension is `blueprint/tools/plan/tiers.csv`'s and `10-effort-estimation.md`'s, and this document reads neither. It does not re-derive the partition: the 18 package identifiers are artifact 11's and are cited, never recomputed. And it says nothing about run-time behaviour, because a caller that references a routine does so in its source text whether or not a session ever reaches the call (`blueprint/understand/05-component-dependency-maps.md:63`).

## Sources read

Every source below was read in this checkout while this document was written, and the two CSVs were streamed with `awk` and the Python `csv` module rather than split by a naive field separator, because a table row may carry a field whose text holds a comma.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The edge set | `blueprint/understand/data/call-edges.csv` | every quantity in sections 1, 2, 3 and 6: its seven columns, its `193,183` data rows, and every count of edges, pairs and routines derived from them (derivation: the row count of the committed file less its header, and the counts of its columns under the rules of 'How produced') | VERIFIED |
| The edge producer | `blueprint/tools/understand/measure_callgraph.py` | the edge grammar (`:65`), the caller scope (`:17`), the callee join by basename (`:718`) and the reading of the 435 callees the export carries no file for (`:22`) | VERIFIED |
| The partition | `blueprint/tools/plan/work.csv` | the 18 work-package identifiers at `blueprint/tools/plan/work.csv:621-638`, their option, closure and line counts, and the two options this document uses as a worked example at `blueprint/tools/plan/work.csv:69` and `:489` | VERIFIED |
| The partition rule | `blueprint/tools/plan/measure_work.py` | the family rule at `blueprint/tools/plan/measure_work.py:19` with its cases at `:23`, and the four-character namespace and `PRC`/`PRX` prefix test at `:187` that section 1.3 mirrors for a routine | VERIFIED |
| The tier file | `blueprint/tools/plan/tiers.csv` | the exercised closure of OPTION `1901` at `blueprint/tools/plan/tiers.csv:69` — seven routines, `572` lines — which is the worked example of section 2.4 | VERIFIED |
| The structure this file extends | `blueprint/plan/11-work-breakdown-structure.md` | the 18 package identifiers, their names and their option counts, and the statement that a package is a routine-namespace family | VERIFIED |
| The registry | `Packages.csv` | the IFCAP row at `Packages.csv:971`, which registers directory `IFCAP` under prefix `PRC`, the join that makes `caller_package=IFCAP` a package-level fact | VERIFIED |
| The ported entry routine | `Packages/IFCAP/Routines/PRCHRPT.m` | the cross-package references of the worked example at `Packages/IFCAP/Routines/PRCHRPT.m:6` and `:13`, and the delivery-order screen at `:11` | VERIFIED |
| The ported lookup routine | `Packages/IFCAP/Routines/PRCHPAT.m` | the cross-package reference at `Packages/IFCAP/Routines/PRCHPAT.m:80`, the index selection the delivery-order variant changes | VERIFIED |
| The shared site wrapper | `Packages/IFCAP/Routines/PRCFSITE.m` | the FileMan date call at `Packages/IFCAP/Routines/PRCFSITE.m:15`, in the routine nine of the twelve participating packages reach, which is why `PRCFSITE` is the heaviest cross-package callee | VERIFIED |
| The Tier 2 evidence | `Packages/IFCAP/Routines/PRCPRDIN.m:8`, `Packages/IFCAP/Routines/PRCPREME.m:7`, `Packages/IFCAP/Routines/PRCPRSSR.m:17` and `:32` | the FileMan print-template, date-prompt and TaskMan-queue calls that the port has no counterpart for, and that section 3.1 and section 3.2 place with the facilities served in M | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | the `DG-NN` identifiers section 4.2 cites, `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137` and `DG-03` at `:173`, rather than restating their content | VERIFIED |
| The ledger | `blueprint/plan/STATUS.md` | the `P4-03` row at `blueprint/plan/STATUS.md:81` and the run's column conventions | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | part 2's scope and exclusions and part 5's degraded-mode rules, which section 3 and section 7 cite by part number | VERIFIED |

## How produced

The edge set was not extracted here and no edge was re-derived: `measure_callgraph.py` wrote `call-edges.csv` once, and this document counted its rows under the rules below. Each check states the command as it was run from the repository root, so a reader at this commit repeats it and gets the same figure; where a command elides the input file as `…`, it stands for `blueprint/understand/data/call-edges.csv`.

| Check | Command | Result | Tag |
|---|---|---|---|
| The edge set's shape | `head -n 1 blueprint/understand/data/call-edges.csv` and `wc -l < blueprint/understand/data/call-edges.csv` | the seven columns `caller_routine,caller_package,tag,callee_routine,callee_package,callee_is_routine_file,first_line`, and `193,184` lines, one of them the header, so `193,183` data rows (derivation: the `head -n 1` column line and the `wc -l` line count of the Command column, one of those lines the header) | VERIFIED |
| Resolved against unresolved callees | `awk -F, 'NR>1 && $6=="yes"' … \| wc -l` and the same with `$6=="no"`, plus `awk -F, 'NR>1 && $6=="no"{print $4}' … \| sort -u \| wc -l` | `169,854` edges whose callee is a routine file, `23,329` whose callee the export carries no file for, over `435` distinct callee names (derivation: the three `awk` counts of the Command column) | VERIFIED |
| The caller and callee populations | `awk -F, 'NR>1{print $1}' … \| sort -u \| wc -l`, and `awk -F, 'NR>1 && $5!=""{print $5}' … \| sort -u \| wc -l` | `31,185` distinct caller routines, `175` caller packages and `142` distinct resolved callee packages (derivation: the two `awk` distinct-value counts of the Command column) | VERIFIED |
| The IFCAP outbound rows | `awk -F, 'NR>1 && $2=="IFCAP"' … \| wc -l` and `awk -F, 'NR>1 && $2=="IFCAP"{print $1}' … \| sort -u \| wc -l` | `10,529` edges call from an IFCAP routine, over `1,434` distinct IFCAP caller routines (derivation: the two `awk` counts of the Command column) | VERIFIED |
| The IFCAP edge accounting | one `awk` over the file that splits each internal row by whether the four-character namespace of the caller and of the callee is one of artifact 11's 18 package keys | `4,885` IFCAP-to-IFCAP edges, of which `3,722` stay inside one package, `705` cross two packages, `345` leave a package for a namespace that is no package, `54` arrive from one, and `59` stay inside those namespaces — the five-way split of section 1.4, summing to `4,885` (derivation: the namespace split of the IFCAP rows by caller and by callee, counted once per row) | VERIFIED |
| The directed pairs | the same `awk`, grouping the cross-package rows by caller and callee namespace, then counting the groups | `49` directed pairs carrying the `705` edges, and `134` distinct callee routines across them | VERIFIED |
| The outbound packages and facilities | `awk -F, 'NR>1 && $2=="IFCAP" && $5!="" && $5!="IFCAP"{print $5}' … \| sort \| uniq -c \| sort -rn`, and the same printing `$4" ("$5")"` | `4,216` edges into `14` other packages over `82` distinct routines, with `VA FileMan` `3,721` and `Kernel` `221` at the head (derivation: the `awk` grouping by `callee_package` and by `callee_routine` of the Command column) | VERIFIED |
| The unresolved callees IFCAP reaches | `awk -F, 'NR>1 && $2=="IFCAP" && $5==""{print $4}' … \| sort \| uniq -c \| sort -rn` | `1,428` edges over `14` distinct names, `%DTC` `428`, `%DT` `323`, `%ZTLOAD` `237` and `%ZIS` `207` at the head (derivation: the `awk` grouping of the IFCAP rows with an empty `callee_package` by `callee_routine`) | VERIFIED |
| The calls into IFCAP | `awk -F, 'NR>1 && $2!="IFCAP" && $5=="IFCAP"' … \| wc -l` | `143` edges from `10` other packages into IFCAP routines | VERIFIED |
| The IFCAP routine population by namespace | `ls Packages/IFCAP/Routines/*.m \| sed 's/.*\///' \| cut -c1-4 \| sort \| uniq -c` and a `grep -cE` over the 18 keys | `1,640` routine files, of which `1,527` sit in one of the 18 package namespaces and `113` do not (derivation: the four-character namespace of every IFCAP routine file name, counted against artifact 11's 18 keys) | VERIFIED |
| Every citation opens | each `path:line` and `routine.m:line` of this file opened at its line | every one lands on a non-empty line, which is `check_docs.py` check 3's pass bar for this file | VERIFIED |
| Placeholder, date, currency, secret and scope scan | text searches of this file for the three placeholder strings SC-12 forbids, for a calendar-date pattern, for a currency amount, and for a credential value | no placeholder string, no calendar date, no currency amount, discount or term, and no credential value anywhere | VERIFIED |

## Assumptions

- A dependency is directional and is read from the source, not from a run: if routine `A` references routine `B`, then a Rust port of `A` cannot call the M original of `B`, so the package holding `B` must be ported or shimmed before the package holding `A` can be complete. — VERIFIED
- A routine belongs to the work package its four-character namespace names, and section 1.3 states why that rule is the partition's own rule applied one level down rather than a second rule invented here. — INFERRED
- The edge set states what the source text references, not what a session reaches, so a package's prerequisite list is an upper bound on what it needs at run time and never a lower one. — VERIFIED
- A count in this document is a count of rows of a committed CSV under a stated rule; no figure is carried from artifact 05, from artifact 11 or from the AAP, and where a figure is artifact 11's own column it is cited as that file's. — VERIFIED
- The toolchain is present on this host — `rustc` and `cargo` 1.99.1, `python3` 3.13.18 — so no measured claim here is `NOT RUN` for want of a tool, and every figure in this document can be re-measured here rather than taken on trust. — VERIFIED
- The `PRC` namespace is wider than the `IFCAP` directory, and the two are joined by the registry row at `Packages.csv:971`; a routine named `PRC…` is therefore IFCAP's for this matrix whether or not a reader thinks of it as a procurement routine. — VERIFIED

## Open questions

- Whether a shared routine's port belongs to the package whose namespace it carries or to the first package that needs it. `PRCFSITE`, `PRCSUT` and `PRCFQ` serve nine, eight and six packages respectively (section 2.3), and section 5.3 states the consequence without deciding the ownership. — NOT VERIFIED
- Whether the 17 mutual pairs of section 5.3 can be ported package by package at all, or need a joint increment: the matrix shows a dependency in both directions for each, and nothing in the repository states which side a port of either would take first. — NOT VERIFIED
- Whether the customer's own record of IFCAP's disposition under VA's iFAMS programme changes which packages are worth porting. It changes no edge in this matrix and no direction in it, and `18-risk-register.md` (P2-10) is where it belongs. — NOT VERIFIED

## 1 The dependency unit, and the edge set it is read from

### 1.1 What counts as a dependency in this plan

A dependency here is one call edge whose caller and callee sit in two different work packages of `blueprint/plan/11-work-breakdown-structure.md`. One edge is not a dependency, and it is not counted as one: an edge whose two ends are in the same package is that package's internal cohesion (section 6), and an edge whose other end is outside IFCAP altogether is not a dependency between packages but a call the port does not carry (section 3).

Direction is the whole point of the unit. The edge points from caller to callee, so a port of the calling package needs a Rust counterpart of the callee — or a shim that stands in for it — before that package can be finished. Every row of section 2.1 therefore names the callee as the side that must exist first, under that convention and no other.

### 1.2 The edge set: its columns, its size and its producer

`blueprint/understand/data/call-edges.csv` is the only source of edges in this document, and `blueprint/tools/understand/measure_callgraph.py` is its only producer (CC-4). The file holds one row per distinct routine-to-routine reference in the export, and its seven columns are these, as the CSV's header writes them:

| Column | What it holds in this export | Tag |
|---|---|---|
| `caller_routine` | the routine file the reference is written in | VERIFIED |
| `caller_package` | the package of that file, which is its directory under `Packages/` | VERIFIED |
| `tag` | the label before the caret, empty where the reference names the routine alone | VERIFIED |
| `callee_routine` | the routine named after the caret | VERIFIED |
| `callee_package` | the package of the file with that basename, empty where the export carries none | VERIFIED |
| `callee_is_routine_file` | `yes` where a file of that basename exists in the export, `no` otherwise | VERIFIED |
| `first_line` | the first line of the caller on which the pair appears, so a pair is stated once rather than once per occurrence | VERIFIED |

The size of that set, measured as the file stands at this commit:

| Quantity | Value | Derivation | Tag |
|---|---|---|---|
| Data rows | `193,183` | derivation: `wc -l` reports `193,184` lines and one of them is the header | VERIFIED |
| Edges whose callee is a routine file | `169,854` | derivation: rows whose `callee_is_routine_file` is `yes` | VERIFIED |
| Edges whose callee the export carries no file for | `23,329` over `435` distinct names | rows whose `callee_is_routine_file` is `no`, derivation: the count of rows, then the count of distinct `callee_routine` values among them | VERIFIED |
| Distinct caller routines | `31,185` | derivation: the distinct values of `caller_routine` | VERIFIED |
| Caller packages, and distinct resolved callee packages | `175` and `142` | the distinct values of `caller_package`, and of the non-empty `callee_package` | VERIFIED |
| Edges that call from an IFCAP routine | `10,529` over `1,434` distinct caller routines | rows whose `caller_package` is `IFCAP`, derivation: the row count and the count of distinct `caller_routine` among them | VERIFIED |

Two properties of the producer bound what the matrix can claim, and both are the producer's own statements rather than this document's reading of its output. The caller scope is every routine under every `Packages/*/Routines/`, which is why a cross-package edge exists at all in this file (`blueprint/tools/understand/measure_callgraph.py:17`). The callee is joined by its own file name against the unique basenames of those routines, so a callee the export does not carry keeps an empty `callee_package` rather than being resolved by guess (`blueprint/tools/understand/measure_callgraph.py:718`).

### 1.3 How a routine is attributed to a work package

A work package is a routine-namespace family, so a routine belongs to the package whose four-character namespace it carries: `PRCHPAT` is `WP-IFCAP-PRCH`, `PRCFSITE` is `WP-IFCAP-PRCF`, and `PRCUTL` carries the namespace `PRCU`, which is no package at all. The rule is not a second partition invented here. `measure_work.py` builds every package identifier as `WP-IFCAP-` plus the four-character prefix of the option's registered entry routine, and accepts only the `PRC` and `PRX` namespaces at that fixed width (`blueprint/tools/plan/measure_work.py:19`, `:187`); attributing a routine by the same four characters is that rule applied to a routine instead of to an option.

The rule's limits are visible in the data and are stated rather than smoothed over. The 18 package namespaces hold `1,527` of the `1,640` IFCAP routine files, so `113` files sit in namespaces no package owns — `PRCU` `37`, `PRXA` `27`, `PRCX` `10`, `PRC0` `9`, `PRC7` `4`, `PRCI` `4`, `PRXK` `6`, `PRC4` `6`, and ten namespaces holding one file each. On the caller side of the edge table the split is the same shape: of the `1,434` distinct IFCAP caller routines, `1,369` carry a package namespace and `65` do not. Section 1.4 counts the edges those routines carry, and section 3.4 says why they are neither a gap in the matrix nor a package in it. Derivation: the four-character namespace census of the `Packages/IFCAP/Routines/*.m` file names, and the distinct `caller_routine` values of the IFCAP rows in `call-edges.csv`.

### 1.4 The four classes every IFCAP edge falls into

Every one of the `10,529` edges that leaves an IFCAP routine falls into exactly one of five classes, and the first two are what this document is about. Derivation: the rows of `call-edges.csv` whose `caller_package` is `IFCAP`, each counted once under section 1.3's attribution rule.

| Class | Edges | What it is | Where it is handled | Tag |
|---|---|---|---|---|
| Within one work package | `3,722` | caller and callee both in the same one of the 18 packages (derivation: section 1.3's namespace test applied to both ends of each IFCAP row) | section 6, as the slice's internal density | VERIFIED |
| Between two work packages | `705` | caller and callee in two different packages of the 18 | section 2, one row per directed pair | VERIFIED |
| From a package into a namespace no package owns | `345` | caller in one of the 18, callee in `PRC0`, `PRCU`, `PRC4`, `PRC7`, `PRCX`, `PRCI`, `PRXA` or `PRXK` | section 3.4 | VERIFIED |
| From a namespace no package owns into a package | `54` | the reverse direction of the row above | section 3.4 | VERIFIED |
| Entirely inside those unowned namespaces | `59` | neither end carries a package namespace | section 3.4 | VERIFIED |
| Into another package, or into a callee the export carries no file for | `4,216` and `1,428` | the call leaves IFCAP altogether (derivation: rows whose `callee_package` is neither `IFCAP` nor empty, and rows whose `callee_package` is empty) | section 3.1 and section 3.2 | VERIFIED |

The `4,885` edges of the first five classes sum to the internal count and the whole set sums to `10,529`, which is the identity that makes the split a partition rather than a selection: Derivation: `3,722 + 705 + 345 + 54 + 59` for the internal set, and `4,885 + 4,216 + 1,428` for the whole.

| Identity | Value | Derivation | Tag |
|---|---|---|---|
| IFCAP-to-IFCAP edges | `4,885` | rows whose `caller_package` and `callee_package` are both `IFCAP`, derivation: `3,722 + 705 + 345 + 54 + 59` | VERIFIED |
| IFCAP edges into other packages | `4,216` | derivation: rows whose `callee_package` is neither `IFCAP` nor empty | VERIFIED |
| IFCAP edges into a callee with no file | `1,428` | derivation: rows whose `callee_package` is empty | VERIFIED |
| All IFCAP edges | `10,529` | derivation: `4,885 + 4,216 + 1,428` | VERIFIED |

## 2 The cross-work-package edges

### 2.1 The 49 directed pairs

Each row below is one directed pair: the caller's package, the callee's package, the number of `call-edges.csv` rows between them, and how many distinct routine pairs those rows represent. No row sums across pairs — the numbers are counts of rows filtered to one caller namespace and one callee namespace — and no figure is re-derived from another document's summary of the file. The short key in each column is the package's family key, and its full identifier is `WP-IFCAP-` plus that key, exactly as `work.csv` writes it.

| Caller package | Callee package | Edges | Distinct routine pairs | Must exist first | Tag |
|---|---|---|---|---|---|
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCF` | `146` | `143` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCE` | `WP-IFCAP-PRCF` | `99` | `71` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCB` | `WP-IFCAP-PRCF` | `72` | `63` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCS` | `57` | `48` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCE` | `WP-IFCAP-PRCS` | `40` | `31` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCH` | `39` | `39` | `WP-IFCAP-PRCH` | VERIFIED |
| `WP-IFCAP-PRCB` | `WP-IFCAP-PRCS` | `30` | `22` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCP` | `21` | `17` | `WP-IFCAP-PRCP` | VERIFIED |
| `WP-IFCAP-PRCG` | `WP-IFCAP-PRCF` | `18` | `17` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCS` | `17` | `13` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCE` | `WP-IFCAP-PRCH` | `16` | `16` | `WP-IFCAP-PRCH` | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCH` | `15` | `14` | `WP-IFCAP-PRCH` | VERIFIED |
| `WP-IFCAP-PRCP` | `WP-IFCAP-PRCS` | `14` | `13` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCO` | `WP-IFCAP-PRCF` | `11` | `11` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCO` | `10` | `9` | `WP-IFCAP-PRCO` | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCF` | `10` | `9` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCP` | `WP-IFCAP-PRCF` | `9` | `9` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCE` | `8` | `8` | `WP-IFCAP-PRCE` | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCB` | `8` | `2` | `WP-IFCAP-PRCB` | VERIFIED |
| `WP-IFCAP-PRCV` | `WP-IFCAP-PRCS` | `8` | `6` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCE` | `7` | `7` | `WP-IFCAP-PRCE` | VERIFIED |
| `WP-IFCAP-PRCO` | `WP-IFCAP-PRCH` | `4` | `4` | `WP-IFCAP-PRCH` | VERIFIED |
| `WP-IFCAP-PRCV` | `WP-IFCAP-PRCP` | `4` | `4` | `WP-IFCAP-PRCP` | VERIFIED |
| `WP-IFCAP-PRC5` | `WP-IFCAP-PRCF` | `3` | `3` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCB` | `WP-IFCAP-PRCH` | `3` | `3` | `WP-IFCAP-PRCH` | VERIFIED |
| `WP-IFCAP-PRCP` | `WP-IFCAP-PRCT` | `3` | `3` | `WP-IFCAP-PRCT` | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCO` | `3` | `2` | `WP-IFCAP-PRCO` | VERIFIED |
| `WP-IFCAP-PRCS` | `WP-IFCAP-PRCP` | `3` | `3` | `WP-IFCAP-PRCP` | VERIFIED |
| `WP-IFCAP-PRC5` | `WP-IFCAP-PRCB` | `2` | `2` | `WP-IFCAP-PRCB` | VERIFIED |
| `WP-IFCAP-PRC5` | `WP-IFCAP-PRCO` | `2` | `2` | `WP-IFCAP-PRCO` | VERIFIED |
| `WP-IFCAP-PRC5` | `WP-IFCAP-PRCP` | `2` | `2` | `WP-IFCAP-PRCP` | VERIFIED |
| `WP-IFCAP-PRC5` | `WP-IFCAP-PRCS` | `2` | `2` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCB` | `2` | `2` | `WP-IFCAP-PRCB` | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCP` | `2` | `2` | `WP-IFCAP-PRCP` | VERIFIED |
| `WP-IFCAP-PRC5` | `WP-IFCAP-PRCH` | `1` | `1` | `WP-IFCAP-PRCH` | VERIFIED |
| `WP-IFCAP-PRCB` | `WP-IFCAP-PRC5` | `1` | `1` | `WP-IFCAP-PRC5` | VERIFIED |
| `WP-IFCAP-PRCB` | `WP-IFCAP-PRCP` | `1` | `1` | `WP-IFCAP-PRCP` | VERIFIED |
| `WP-IFCAP-PRCD` | `WP-IFCAP-PRCS` | `1` | `1` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCE` | `WP-IFCAP-PRCB` | `1` | `1` | `WP-IFCAP-PRCB` | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCG` | `1` | `1` | `WP-IFCAP-PRCG` | VERIFIED |
| `WP-IFCAP-PRCF` | `WP-IFCAP-PRCO` | `1` | `1` | `WP-IFCAP-PRCO` | VERIFIED |
| `WP-IFCAP-PRCG` | `WP-IFCAP-PRCE` | `1` | `1` | `WP-IFCAP-PRCE` | VERIFIED |
| `WP-IFCAP-PRCG` | `WP-IFCAP-PRCH` | `1` | `1` | `WP-IFCAP-PRCH` | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRC5` | `1` | `1` | `WP-IFCAP-PRC5` | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCE` | `1` | `1` | `WP-IFCAP-PRCE` | VERIFIED |
| `WP-IFCAP-PRCH` | `WP-IFCAP-PRCV` | `1` | `1` | `WP-IFCAP-PRCV` | VERIFIED |
| `WP-IFCAP-PRCO` | `WP-IFCAP-PRCS` | `1` | `1` | `WP-IFCAP-PRCS` | VERIFIED |
| `WP-IFCAP-PRCV` | `WP-IFCAP-PRCF` | `1` | `1` | `WP-IFCAP-PRCF` | VERIFIED |
| `WP-IFCAP-PRCV` | `WP-IFCAP-PRCH` | `1` | `1` | `WP-IFCAP-PRCH` | VERIFIED |

The 49 rows carry all `705` cross-package edges and no edge appears in two rows, which is the property the whole table exists to state: a reader who filters `call-edges.csv` to one caller namespace and one callee namespace, for each row, gets that row's `Edges` figure and nothing left over.

### 2.2 Degrees: what waits for what

Two aggregates over the same 49 rows, and the derivation of each is stated in its own row. A package's out-degree is the number of distinct callee packages its routines reference, and its edge weight is the sum of its outgoing pair counts; its in-degree is the number of distinct packages that reference it, and its weight the sum of its incoming pair counts. Both are derivations of the table above, not of the CSV again.

| Work package | Edges out | Target packages | Edges in | Source packages | What the two figures are derived from | Tag |
|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCF` | `70` | `7` | `369` | `9` | derivation: sum of the incoming pair counts whose callee is `PRCF` — the largest in-degree in the matrix | VERIFIED |
| `WP-IFCAP-PRCS` | `46` | `6` | `170` | `9` | derivation: sum of the incoming pair counts whose callee is `PRCS` | VERIFIED |
| `WP-IFCAP-PRCH` | `237` | `7` | `80` | `8` | derivation: sum of the outgoing and of the incoming pair counts whose caller, or callee, is `PRCH` | VERIFIED |
| `WP-IFCAP-PRCP` | `26` | `3` | `33` | `6` | derivation: sum of the incoming pair counts whose callee is `PRCP` | VERIFIED |
| `WP-IFCAP-PRCE` | `156` | `4` | `17` | `4` | derivation: sum of the incoming pair counts whose callee is `PRCE` | VERIFIED |
| `WP-IFCAP-PRCO` | `16` | `3` | `16` | `4` | derivation: sum of the incoming pair counts whose callee is `PRCO` | VERIFIED |
| `WP-IFCAP-PRCB` | `107` | `5` | `13` | `4` | derivation: sum of the incoming pair counts whose callee is `PRCB` | VERIFIED |
| `WP-IFCAP-PRCT` | `0` | `0` | `3` | `1` | derivation: one incoming pair, from `WP-IFCAP-PRCP` | VERIFIED |
| `WP-IFCAP-PRC5` | `12` | `6` | `2` | `2` | derivation: sum of the incoming pair counts whose callee is `PRC5` | VERIFIED |
| `WP-IFCAP-PRCG` | `20` | `3` | `1` | `1` | derivation: two outgoing pairs, `PRCF` `18` and `PRCE` `1` | VERIFIED |
| `WP-IFCAP-PRCV` | `14` | `4` | `1` | `1` | derivation: three outgoing pairs, `PRCS` `8`, `PRCP` `4` and `PRCF` `1` | VERIFIED |
| `WP-IFCAP-PRCD` | `1` | `1` | `0` | `0` | derivation: one outgoing pair, to `WP-IFCAP-PRCS` | VERIFIED |

Six of the 18 packages appear in no row above and carry no cross-package edge in either direction: `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` and `WP-IFCAP-PRCR`. `PRC1`, `PRC2` and `PRCR` each hold one to three closure routines that call no other package of the 18, and the other three — `PRCA`, `PRCM` and `PRCN` — hold `89` options between them and no routine file under `Packages/IFCAP/Routines`, so no edge of section 2.1 is incident to any of them: PRCA's `74` closure routines and `12,578` lines of M are `Packages/Accounts Receivable/Routines` files and PRCN's `35` and `1,722` are `Packages/Equipment Turn-In Request/Routines` files (`blueprint/tools/plan/work.csv:624`, `:632`), neither package being one of the 18 families this matrix is built over, so neither has a prerequisite among the 18 and nothing among the 18 depends on it, and PRCM's `4` options enter `^PRCMDOC`, `^PRCMTR` and `^PRCMRD`, files of no package directory in this export, so their closure cells are `0` by the classification rule's documented Tier 1 fallback (`blueprint/tools/plan/work.csv:631`). — VERIFIED

### 2.3 What the heaviest callees are made of

The `705` edges do not spread across the `134` callee routines evenly: they concentrate on a small set of shared utilities, and the concentration is the fact that governs sequencing. The column below counts distinct source packages per callee routine, which is a different quantity from the edge count beside it — one routine called forty times from one package and once from each of five others scores six source packages and forty-five edges.

| Callee routine | Its package | Source packages | Edges | What the routine is, from its own first line | Tag |
|---|---|---|---|---|---|
| `PRCFSITE` | `WP-IFCAP-PRCF` | `9` | `100` | returns the `PRC*` site variables the display and print code reads, and reaches FileMan's date reader at `Packages/IFCAP/Routines/PRCFSITE.m:15` | VERIFIED |
| `PRCSUT` | `WP-IFCAP-PRCS` | `8` | `53` | the control point activity utility program (`Packages/IFCAP/Routines/PRCSUT.m:1`) | VERIFIED |
| `PRCFYN` | `WP-IFCAP-PRCF` | `6` | `90` | the yes/no reader and wait (`Packages/IFCAP/Routines/PRCFYN.m:1`) | VERIFIED |
| `PRCFQ` | `WP-IFCAP-PRCF` | `6` | `63` | the queue-printouts helper (`Packages/IFCAP/Routines/PRCFQ.m:1`) | VERIFIED |
| `PRCSES` | `WP-IFCAP-PRCS` | `6` | `27` | the sub-modules called by fields in the Control Point Activity file (`Packages/IFCAP/Routines/PRCSES.m:1`) | VERIFIED |
| `PRCSUT3` | `WP-IFCAP-PRCS` | `5` | `34` | the transaction utility program (`Packages/IFCAP/Routines/PRCSUT3.m:1`) | VERIFIED |
| `PRCSDIC` | `WP-IFCAP-PRCS` | `4` | `9` | the intercept for a `DIC` lookup into file `410` (`Packages/IFCAP/Routines/PRCSDIC.m:1`) | VERIFIED |
| `PRCFFU5` | `WP-IFCAP-PRCF` | `4` | `8` | obligation processing utilities (`Packages/IFCAP/Routines/PRCFFU5.m:1`) | VERIFIED |
| `PRCH58` | `WP-IFCAP-PRCH` | `3` | `13` | the `1358` functions utility (`Packages/IFCAP/Routines/PRCH58.m:1`) | VERIFIED |
| `PRCPWI` | `WP-IFCAP-PRCP` | `3` | `6` | the increment and decrement of due-ins and due-outs for a `2237` (`Packages/IFCAP/Routines/PRCPWI.m:1`) | VERIFIED |
| `PRCSC1`, `PRCSC2` | `WP-IFCAP-PRCS` | `3` each | `4` each | the electronic-signature maintenance routines (`Packages/IFCAP/Routines/PRCSC1.m:1`) | VERIFIED |

Two facts follow, and both matter more than the table's order. First, the hubs sit in two packages: `WP-IFCAP-PRCF` supplies four of the twelve routines above, which carry `261` of the `705` edges — derivation: `100 + 90 + 63 + 8` — and `WP-IFCAP-PRCS` supplies six, which carry `131` — derivation: `53 + 34 + 27 + 9 + 4 + 4` — so `392` of the `705` edges end on a routine in one of those two packages. The heaviest dependency in the slice is therefore not on a business routine but on a handful of shared ones. Second, `PRCFSITE` alone is reached from nine of the twelve packages that participate in the matrix, which is why no package's prerequisite row in section 4.1 can be read without it.

### 2.4 A worked example: the reference option and its entry routine

The ported option `1901` `PRCH DISPLAY PO` enters `EN3^PRCHRPT` and is the one option whose behaviour is already proven against recordings; its exercised closure is seven routines and `572` lines (`blueprint/tools/plan/tiers.csv:69`). Its entry routine carries `19` edge rows in `call-edges.csv`, and four of them leave the package:

| From | To | Callee package | What the edge is | Tag |
|---|---|---|---|---|
| `PRCHRPT` | `PRCFSITE` | `WP-IFCAP-PRCF` | `D ^PRCFSITE` at `Packages/IFCAP/Routines/PRCHRPT.m:6`, the site-context call the option makes before it does anything else | VERIFIED |
| `PRCHRPT` | `PRCFYN` | `WP-IFCAP-PRCF` | the yes/no reader, at `call-edges.csv:109548` | VERIFIED |
| `PRCHRPT` | `PRCSP1A` | `WP-IFCAP-PRCS` | the control point activity helper reached at `call-edges.csv:109552` | VERIFIED |
| `PRCHRPT` | `PRCSDIC` | `WP-IFCAP-PRCS` | the `DIC` intercept, reached at `call-edges.csv:109555` | VERIFIED |

The example states three things about the matrix that no aggregate can. The already-ported option is not self-contained: its own entry routine depends on two other packages, so the port that reproduces it stands on a Rust counterpart — or a shim — of `PRCFSITE`, `PRCFYN` and the two `PRCS` routines above. Its second routine, `PRCHPAT`, adds a fifth cross-package edge, to `PRCFY` at `Packages/IFCAP/Routines/PRCHPAT.m:74`, on the same routine whose line 80 names the index selection the delivery-order variant changes; and the option's exercised closure also reaches `PRCUTL`, whose namespace `PRCU` is no package, so a ported option can depend on a routine no work package owns. And the delivery-order variant the plan's first increment would port changes what `PRCHPAT` screens and indexes without changing any of those five edges, which is why `DG-01`'s gate, and not this matrix, is what blocks Increment 1.


## 3 The edges this matrix deliberately leaves out

Three kinds of edge are outside the matrix, and each is out for a reason that is a scope decision rather than a gap: the call leaves IFCAP for a facility the port does not have (section 3.1), the callee is a name the export carries no file for (section 3.2), or the call comes into IFCAP from a package the port does not touch (section 3.3). A fourth group sits inside IFCAP but on a routine no work package owns, and section 3.4 gives it a disposition rather than a package. The scope decision behind the first and the third is CC-3 as `blueprint/plan/CASE.md` part 2 states it: a facility the crate does not have is served in M during coexistence.

### 3.1 Calls from IFCAP into the 14 packages the port does not reach

`4,216` edges leave IFCAP for `14` other packages over `82` distinct routines, and the weight is concentrated: `VA FileMan` and `Kernel` together carry `3,942` of them — derivation: `3,721 + 221`, so `93.5` percent of the outbound weight — which is the FileMan and Kernel facility set the crate does not implement. Every facility named below is the description on the routine's own first line, and every routine named is one the CSV records under that package.

| Callee package | Edges | Distinct routines | The routines, and the facility each one's first line states | Why it is out of scope | Tag |
|---|---|---|---|---|---|
| `VA FileMan` | `3,721` | `37` | `DIC` lookup (`Packages/VA FileMan/Routines/DIC.m:1`), `DIR` reader and help (`DIR.m:1`), `DIE` data entry (`DIE.m:1`), `DIP` sort specifications (`DIP.m:1`), `DIK` cross-reference execution (`DIK.m:1`), `DIQ` captioned template (`DIQ.m:1`), `DIWE` word-processing start (`DIWE.m:1`), `DDS` ScreenMan's main routine (`DDS.m:1`), and `29` further FileMan routines | the crate implements no FileMan facility; `DIE17` alone accounts for `920` edges and `DIC` for `514` (derivation: the IFCAP rows whose `callee_package` is `VA FileMan`, grouped by `callee_routine`) | VERIFIED |
| `Kernel` | `221` | `13` | `XLFDT` date and time functions (`Packages/Kernel/Routines/XLFDT.m:1`), with `XUPARAM`, `XLFSTR`, `XUPROD`, `XLFNAME`, `XPDUTL`, `XQCHK`, `XQH`, `XQORM1`, `XUAF4`, `XUSHSHP`, `XUSRB1` and `XUWORKDY` | Kernel parameter, string and security utilities have no Rust counterpart, as `%DT` does not (section 3.2) | VERIFIED |
| `MailMan` | `122` | `9` | `XMD` message APIs (`Packages/MailMan/Routines/XMD.m:1`), with `XMB`, `XMA21`, `XMA2`, `XMA1C`, `XMRENT`, `XMBGRP`, `XMCU1` and `XMGAPI0` | no messaging facility is in scope: the port is read-only and sends nothing | VERIFIED |
| `Toolkit` | `51` | `2` | `XPAR` parameters file calls (`Packages/Toolkit/Routines/XPAR.m:1`) and `XTKERMIT` | a parameter store the crate does not have; the ported code reads its parameters from the fixture store instead | VERIFIED |
| `List Manager` | `44` | `3` | `VALM1` screen manipulation utilities (`Packages/List Manager/Routines/VALM1.m:1`), `VALM10`, `VALM2` | List Manager is a screen protocol the crate does not implement, as the AAP's facility list states | VERIFIED |
| `Health Level Seven` | `29` | `8` | `HLOPRS` message parsing (`Packages/Health Level Seven/Routines/HLOPRS.m:1`), with `HLCSUTL`, `HLFNC`, `HLOAPI`, `HLOAPI1`, `HLOAPI2`, `HLOAPI3`, `HLOTLNK` | no interface or messaging protocol is in scope; [06 API and integration catalog](../understand/06-api-and-integration-catalog.md) (P1-08) is where the interfaces live | VERIFIED |
| `Drug Accountability` | `8` | `1` | `PSAGIP` receiving from GIP (`Packages/Drug Accountability/Routines/PSAGIP.m:1`) | another package's business routine, reached from one IFCAP guard | VERIFIED |
| `Generic Code Sheet` | `6` | `2` | `GECSSGET` get data from the stack file (`Packages/Generic Code Sheet/Routines/GECSSGET.m:1`) and `GECSSTAA` | another package's data facility, outside the slice | VERIFIED |
| `Registration` | `5` | `2` | `VADPT` return patient variable arrays (`Packages/Registration/Routines/VADPT.m:1`) and `VASITE` | patient data the crate's fixture store does not model | VERIFIED |
| `Engineering` | `4` | `1` | `ENLIB2` package utilities (`Packages/Engineering/Routines/ENLIB2.m:1`) | another package's utility routine | VERIFIED |
| `Order Entry Results Reporting` | `2` | `1` | `ORVOM` generate ONITS (`Packages/Order Entry Results Reporting/Routines/ORVOM.m:1`) | another package's business routine | VERIFIED |
| `Surgery` | `1` | `1` | `SROPS` select case (`Packages/Surgery/Routines/SROPS.m:1`) | another package's business routine | VERIFIED |
| `CPT HCPCS Codes` | `1` | `1` | `ICPTCOD` CPT code APIs (`Packages/CPT HCPCS Codes/Routines/ICPTCOD.m:1`) | another package's code lookup | VERIFIED |
| `Fee Basis` | `1` | `1` | `FBAAUTL3` fee basis utility routine (`Packages/Fee Basis/Routines/FBAAUTL3.m:1`) | another package's utility routine | VERIFIED |

Two of those rows carry a consequence a reader should not miss. ScreenMan is reached through `DDS` and `DDSVAL`, so a package whose closure edits data through a ScreenMan form needs that protocol as well as FileMan, and neither exists in the crate. And the List Manager and MailMan rows together carry `166` edges — derivation: `122 + 44`, which is more than every cross-package edge `WP-IFCAP-PRCE` sends (`156`) — so a later increment that a List Manager screen or a MailMan message reaches is not a small add-on.

### 3.2 Callees the export carries no file for

`1,428` edges call a name the CSV records as `callee_is_routine_file=no`, over `14` distinct names. Two kinds sit in those fourteen, and the distinction is the producer's rather than this document's: the CSV joins a callee by its exact basename, so a Kernel percent routine — which the export carries in a file whose name drops the percent sign, and whose first line declares the percent name — cannot match that join, while the closure pass in the same script resolves such a target through the declaration check (`blueprint/tools/understand/measure_callgraph.py:665`). Five of the fourteen are of that kind and do exist in the export; of the remaining nine, eight have no file of that name anywhere and one has a file that declares a different routine. Derivation: the IFCAP rows whose `callee_package` is empty, grouped by `callee_routine`.

| Callee | Edges | Whether the export carries it, and what its first line states | Tag |
|---|---|---|---|
| `%DTC` | `428` | no file anywhere under `Packages/*/Routines/`, so the routine is not in this export | VERIFIED |
| `%DT` | `323` | no file; the date reader the exercised closure reaches at `Packages/IFCAP/Routines/PRCFSITE.m:15` | VERIFIED |
| `%ZTLOAD` | `237` | `Packages/Kernel/Routines/ZTLOAD.m:1` declares `%ZTLOAD`, the TaskMan queueing entry | VERIFIED |
| `%ZIS` | `207` | `Packages/Kernel/Routines/ZIS.m:1` declares `%ZIS`, the device handler | VERIFIED |
| `%ZISC` | `146` | `Packages/Kernel/Routines/ZISC.m:1` declares `%ZISC`, the close logic | VERIFIED |
| `%RCR` | `50` | no file under `Packages/*/Routines/` | VERIFIED |
| `%ZISS` | `20` | `Packages/Kernel/Routines/ZISS.m:1` declares `%ZISS` | VERIFIED |
| `%ZTER` | `5` | `Packages/Kernel/Routines/ZTER.m:1` declares `%ZTER`, the Kernel error trap | VERIFIED |
| `%ZISH` | `5` | no file under `Packages/*/Routines/` | VERIFIED |
| `PRCPINIT` | `2` | no file under `Packages/*/Routines/`, although the name carries the IFCAP prefix | VERIFIED |
| `PRCINIT` | `2` | no file under `Packages/*/Routines/`, although the name carries the IFCAP prefix | VERIFIED |
| `%D` | `1` | `Packages/Uncategorized/Routines/D.m:1` exists but declares `RJTMON`, so it is not `%D` and the declaration check refuses it | VERIFIED |
| `%T` | `1` | no file under `Packages/*/Routines/` | VERIFIED |
| `%ZOSV` | `1` | no file under `Packages/*/Routines/` | VERIFIED |

Every one of the fourteen is out of scope for the same reason: the facility behind it is Kernel's or a name the export does not carry, so no Rust counterpart can be derived from this tree. `PRCPINIT` and `PRCINIT` are the two worth a second look, because they carry the IFCAP prefix and would otherwise be attributed to a package; the export carries no file for either, so they are recorded as unresolved rather than guessed into a package — which is CC-5's rule that a branch or routine enters the build only where the source and a case both reach it.

### 3.3 Calls from other packages into IFCAP

`143` edges arrive at IFCAP routines from `10` other packages. They are not a prerequisite of any work package, because a package's port does not depend on who calls it; they are a constraint on retiring the M routine, and therefore on the switch-over rule of [15 Migration strategy](15-migration-strategy.md) (P4-07). The M routine stays until its callers are ported or until the switch-over routes them, and until then the IFCAP routine has two callers to serve rather than one.

| Calling package | Edges into IFCAP | What the row constrains | Tag |
|---|---|---|---|
| `Drug Accountability` | `46` | the largest single constraint on retiring the IFCAP routines it calls | VERIFIED |
| `Fee Basis` | `29` | retirement of the routines it calls | VERIFIED |
| `Prosthetics` | `29` | retirement of the routines it calls | VERIFIED |
| `Accounts Receivable` | `18` | retirement of the routines it calls | VERIFIED |
| `Equipment Turn-In Request` | `7` | retirement of the routines it calls | VERIFIED |
| `Uncategorized` | `6` | retirement of the routines it calls | VERIFIED |
| `Controlled Substances` | `3` | retirement of the routines it calls | VERIFIED |
| `Engineering` | `2` | retirement of the routines it calls | VERIFIED |
| `Pharmacy Data Management` | `2` | retirement of the routines it calls | VERIFIED |
| `Real Time Location System` | `1` | retirement of the routine it calls | VERIFIED |

### 3.4 Edges on the routines no work package owns

`113` of the `1,640` IFCAP routine files sit in a four-character namespace that is not one of the 18 package keys — `PRCU` `37`, `PRXA` `27`, `PRCX` `10`, `PRC0` `9`, `PRXK` `6`, `PRC4` `6`, `PRC7` `4`, `PRCI` `4`, and ten namespaces holding one file each (`PRCC`, `PRCZ`, `PRX4`, `PRX5`, `PRX7`, `PRX9`, `PRXF`, `PRXJ`, `PRXM`, `PRXO`). No option enters a routine with one of those prefixes, so no work package claims them, and the `458` internal IFCAP edges that touch one are recorded here rather than assigned to a package that would then own code no option enters.

| Direction | Edges | Namespaces involved | Disposition | Tag |
|---|---|---|---|---|
| From a package into an unowned namespace | `345` | `PRC0` `237`, `PRCU` `107`, `PRCI` `1` — derivation: the three sum to `345` | ported by the first package that needs it, which is why section 4.1 lists these namespaces as a prerequisite beside the package prerequisites | VERIFIED |
| From an unowned namespace into a package | `54` | `PRC7` `21`, `PRCU` `19`, `PRC0` `7`, `PRC4` `5`, `PRXM` `1`, `PRCX` `1` | the same utility reached in the other direction; it is one shared routine, not two, and the cycle it forms inside IFCAP is the reason a package cannot be ported without its utilities | VERIFIED |
| Inside the unowned namespaces | `59` | `PRCU` to `PRCU` `23`, `PRC0` to `PRC0` `14`, `PRCX` to `PRC0` `5`, `PRXK` to `PRXK` `4`, `PRCU` to `PRC0` `4`, `PRCX` to `PRCX` `2`, `PRC7` to `PRC0` `2`, `PRC4` to `PRC4` `2`, `PRXA` to `PRXA` `1`, `PRCI` to `PRCI` `1`, `PRC4` to `PRCU` `1` — derivation: the eleven sum to `59` | internal to the utility set; in scope for whichever increment first ports a routine in one of those namespaces | VERIFIED |

The `458` rows of this table are the whole of the group: `345 + 54 + 59` is `458`, and section 1.4's identity depends on that sum. `PRC0` and `PRCU` carry `411` of those `458` rows — derivation: `237 + 107 + 19 + 7 + 23 + 14 + 4`, so `89.7` percent — which is why the utility set that matters is two namespaces wide and why an increment that needs the site wrapper's helpers ports them before the package that calls them.

## 4 Prerequisites and blockers per work package

### 4.1 The prerequisites of each work package, as package IDs

One row per package, in artifact 11's order. The option and closure columns are that artifact's own `work.csv` columns, cited rather than re-measured (`blueprint/tools/plan/work.csv:621-638`); the prerequisite columns are this document's, derived from section 2.1's 49 pairs and section 3.4's namespaces, and each row states its own derivation.

| Work package | Options | Closure routines | Work-package prerequisites, by edge count | Shared-namespace prerequisites | Edges to non-IFCAP packages | Edges to callees with no file | Derivation of the prerequisite cells | Tag |
|---|---|---|---|---|---|---|---|---|
| `WP-IFCAP-PRCH` | `193` | `243` | `PRCF` `146`, `PRCS` `57`, `PRCP` `21`, `PRCO` `10`, `PRC5` `1`, `PRCE` `1`, `PRCV` `1` | `PRC0`, `PRCU` | `2,431` | `326` | derivation: the outgoing pairs of section 2.1 whose caller is `PRCH`, and the shared-namespace and outbound counts of the same rows | VERIFIED |
| `WP-IFCAP-PRCP` | `100` | `208` | `PRCS` `14`, `PRCF` `9`, `PRCT` `3` | `PRC0` | `337` | `588` | the outgoing pairs whose caller is `PRCP` | VERIFIED |
| `WP-IFCAP-PRCF` | `71` | `138` | `PRCH` `39`, `PRCS` `17`, `PRCE` `8`, `PRCB` `2`, `PRCP` `2`, `PRCG` `1`, `PRCO` `1` | `PRC0`, `PRCU` | `285` | `127` | the outgoing pairs whose caller is `PRCF` | VERIFIED |
| `WP-IFCAP-PRCS` | `58` | `85` | `PRCH` `15`, `PRCF` `10`, `PRCB` `8`, `PRCE` `7`, `PRCO` `3`, `PRCP` `3` | `PRC0`, `PRCU` | `665` | `138` | the outgoing pairs whose caller is `PRCS` | VERIFIED |
| `WP-IFCAP-PRCB` | `52` | `56` | `PRCF` `72`, `PRCS` `30`, `PRCH` `3`, `PRC5` `1`, `PRCP` `1` | `PRC0`, `PRCU` | `61` | `41` | the outgoing pairs whose caller is `PRCB` | VERIFIED |
| `WP-IFCAP-PRCA` | `50` | `74` | none | none | `0` | `0` | derivation: the `74` closure routines and `12,578` lines of M are the family's own options' closures, measured over `Packages/Accounts Receivable/Routines` because all `50` entry routines are files of that package, which is not one of the 18 families this matrix is built over, so no pair of section 2.1 has this family as caller or callee and no IFCAP caller row carries its edges (`blueprint/tools/plan/work.csv:624`) | VERIFIED |
| `WP-IFCAP-PRCN` | `35` | `35` | none | none | `0` | `0` | derivation: the `35` closure routines and `1,722` lines of M are the family's own options' closures, measured over `Packages/Equipment Turn-In Request/Routines` because all `35` entry routines are files of that package, which is not one of the 18 families this matrix is built over, so no pair of section 2.1 has this family as caller or callee and no IFCAP caller row carries its edges (`blueprint/tools/plan/work.csv:632`) | VERIFIED |
| `WP-IFCAP-PRCE` | `14` | `65` | `PRCF` `99`, `PRCS` `40`, `PRCH` `16`, `PRCB` `1` | `PRC0` | `65` | `30` | the outgoing pairs whose caller is `PRCE` | VERIFIED |
| `WP-IFCAP-PRCD` | `12` | `11` | `PRCS` `1` | `PRC0` | `6` | `0` | the one outgoing pair whose caller is `PRCD` | VERIFIED |
| `WP-IFCAP-PRCT` | `10` | `11` | none | none | `14` | `13` | no cross-package pair leaves `PRCT`; it is a target of `PRCP` only | VERIFIED |
| `WP-IFCAP-PRCG` | `8` | `17` | `PRCF` `18`, `PRCE` `1`, `PRCH` `1` | none | `13` | `21` | the outgoing pairs whose caller is `PRCG` | VERIFIED |
| `WP-IFCAP-PRCO` | `5` | `15` | `PRCF` `11`, `PRCH` `4`, `PRCS` `1` | none | `100` | `55` | the outgoing pairs whose caller is `PRCO` | VERIFIED |
| `WP-IFCAP-PRCM` | `4` | `0` | none | none | `0` | `0` | derivation: the four options enter `^PRCMDOC`, `^PRCMTR` and `^PRCMRD`, files of no package directory in this export, so no exercised closure could be measured and the cells are `0` by the classification rule's documented Tier 1 fallback rather than by a measurement; no routine file of the family exists under `Packages/IFCAP/Routines`, so no pair of section 2.1 has it as caller or callee (`blueprint/tools/plan/work.csv:631`) | VERIFIED |
| `WP-IFCAP-PRC1` | `2` | `1` | none | none | `13` | `2` | no cross-package pair leaves `PRC1` | VERIFIED |
| `WP-IFCAP-PRCV` | `2` | `4` | `PRCS` `8`, `PRCP` `4`, `PRCF` `1`, `PRCH` `1` | `PRC0` | `101` | `19` | the outgoing pairs whose caller is `PRCV` | VERIFIED |
| `WP-IFCAP-PRC2` | `1` | `1` | none | none | `10` | `0` | no cross-package pair leaves `PRC2` | VERIFIED |
| `WP-IFCAP-PRC5` | `1` | `1` | `PRCF` `3`, `PRCB` `2`, `PRCO` `2`, `PRCP` `2`, `PRCS` `2`, `PRCH` `1` | `PRC0`, `PRCI` | `23` | `7` | the outgoing pairs whose caller is `PRC5` | VERIFIED |
| `WP-IFCAP-PRCR` | `1` | `3` | none | none | `9` | `5` | no cross-package pair leaves `PRCR` | VERIFIED |

Three readings of that table are worth stating. The prerequisite column never names a package that appears later in the same column as its own prerequisite without the reverse also appearing, which is section 5.3's cycle. Six packages — `PRCA`, `PRCM`, `PRCN`, `PRC1`, `PRC2`, `PRCR` — need no work package at all: `PRCA`'s `74` closure routines and `PRCN`'s `35` are measured over `Packages/Accounts Receivable/Routines` and `Packages/Equipment Turn-In Request/Routines`, which are not among the 18 families, and `PRCM`'s `4` options take the classification rule's documented Tier 1 fallback, the only one of the three whose package row publishes `0` closure routines (`blueprint/tools/plan/work.csv:624`, `:631`, `:632`). And the last two columns are the reason a package's port is never only its own routines: `PRCH` sends `2,431` edges to non-IFCAP packages and `PRCP` `588` to callees with no file, so a `PRCH` or `PRCP` increment meets FileMan and the Kernel intrinsics before it meets another IFCAP package. Derivation: the outgoing-pair and unresolved-callee columns of the table above, whose `PRCH` and `PRCP` cells carry those two counts. — VERIFIED

### 4.2 Blockers that are not code

The matrix names what has to be ported before what. Three things stand in the way of the port that no edge in it records, and the toolchain row records a condition rather than a blocker, because no blocker beyond those three is present on this host.

| Blocker | What it blocks | Evidence | Where it is recorded | Tag |
|---|---|---|---|---|
| The file-442 `APCD` cross-reference is absent from `Packages/`, the node-23 piece-11 field the variant screens on being present | Increment 1 in `WP-IFCAP-PRCH` — OPTION `10270` — and with it the delivery-order class of the package; no other package depends on it, so the rest of the matrix is unaffected | five gate commands: `0` `APCD` under file 442 and in the `0.11+INDEX.zwr` export, eight nodes that are the self-nodes of the computed field 23 while node 23's piece 11 holds 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`, `0` of `5` data lines, and `Packages/IFCAP/Routines/PRCHPAT.m:80` alone naming the index | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137`, whose restore step adds the missing `APCD` cross-reference and re-runs the gate | VERIFIED |
| No recording of OPTION `10270` exists, and the recording host is the customer's | the parity evidence for the increment and, by the same rule, every case a later package's port would need a recording for | the delivery case folders and fixture are absent; the recording scripts are the team's to run | `DG-03` at `blueprint/plan/DEGRADATION-LOG.md:173`; the customer side is [22 Customer responsibilities](22-customer-responsibilities.md) (P5-04), which owns the recording host as `P-03` at `blueprint/plan/22-customer-responsibilities.md:83` and the recording capacity as `P-07` at `blueprint/plan/22-customer-responsibilities.md:87` | VERIFIED |
| The Rust toolchain, the C linker and `python3` | nothing on this host: `rustc` and `cargo` 1.99.1 and `python3` 3.13.18 are installed, so every figure in this document can be re-measured here | `rustc --version`, `cargo --version`, `python3 --version` | the append-only log records no missing-toolchain entry, because none is missing; a host without them would make each measured claim `NOT RUN` rather than `NOT STARTED` (AAP 0.12) | VERIFIED |
| IFCAP's disposition under VA's iFAMS programme is unstated | nothing in the matrix: it changes no edge and no direction, and a package that the programme retires would not be ported at all | the request excludes replacement of VistA functions by iFAMS from the plan | `18-risk-register.md` (P2-10), where the risk is `R-04` at `blueprint/plan/18-risk-register.md:147` | VERIFIED |

The toolchain row records a condition rather than a blocker: the binaries the plan needs are installed on this host and were read at the versions above, so no figure here is a gap. A later run re-checks the two versions first, because a host without them would make each measured claim `NOT RUN` rather than make the matrix wrong.

## 5 What the matrix implies for sequencing, handed to artifact 13

Two things follow from the tables above and nothing else does: which packages are foundations, because everything calls them, and which pairs cannot be ordered at all, because they call each other. The sequence itself, the parallel streams and the critical path are [13 Implementation sequencing](13-implementation-sequencing.md) (P4-05)'s to state, which it does in its sections `2 The sequence`, `5 Parallel streams and the resource that limits each` and `6 The critical path`; this section is the input it reads, cited by section number rather than anticipated here.

### 5.1 The packages everything waits for

| Work package | Packages that call it | Edges in | Why it is a foundation | Tag |
|---|---|---|---|---|
| `WP-IFCAP-PRCF` | `9` | `369` | it holds `PRCFSITE`, `PRCFYN` and `PRCFQ`, which carry `253` of the `705` edges between them — derivation: `100 + 90 + 63` — and nine of the eleven other participating packages reach into it | VERIFIED |
| `WP-IFCAP-PRCS` | `9` | `170` | it holds the control point activity utilities `PRCSUT`, `PRCSUT3` and `PRCSES`, and nine of the eleven other participating packages reach into it | VERIFIED |
| `WP-IFCAP-PRCH` | `8` | `80` | it is called from eight of the eleven other participating packages, and it is where the reference option and its closure live | VERIFIED |
| `WP-IFCAP-PRCP` | `6` | `33` | `PRCPWI`, the routine it holds that increments and decrements due-ins, is reached from three of those six packages (`Packages/IFCAP/Routines/PRCPWI.m:1`) | VERIFIED |
| `WP-IFCAP-PRCE` | `4` | `17` | it sends `156` edges out to four packages, the second-largest out-degree in the matrix, so it is the heaviest consumer of the foundations above it | VERIFIED |
| `WP-IFCAP-PRCO` | `4` | `16` | it is a mutual partner of both `WP-IFCAP-PRCH` and `WP-IFCAP-PRCF`, so it can be neither ordered after them nor ported without them | VERIFIED |
| `WP-IFCAP-PRCB` | `4` | `13` | it sends `107` edges out to five packages, so it sits in the middle of the chain rather than at either end | VERIFIED |
| `WP-IFCAP-PRCT` | `1` | `3` | it is called only from `WP-IFCAP-PRCP` and calls no package of its own, so it is a sink rather than a foundation | VERIFIED |

The first four rows carry `652` of the `705` cross-package edges — derivation: `369 + 170 + 80 + 33`, so `92.5` percent — which says the interlock is not diffuse: a port that establishes `PRCF`, `PRCS`, `PRCH` and `PRCP` carries almost the whole slice's dependency weight.

### 5.2 The packages nothing waits for

Seven packages are called by no other package's routines, and they are the ends of the chains: six of them also call nothing among the packages, and the seventh, `WP-IFCAP-PRCD`, calls one. A package nothing calls can be ported last without leaving a caller behind, and a package that calls nothing can be ported first, so `PRCD` — the one that is partly both — is the shortest chain in the matrix.

| Work package | Called by | Calls | What it means for a port | Tag |
|---|---|---|---|---|
| `WP-IFCAP-PRCD` | no package | `WP-IFCAP-PRCS` (`1` edge) | the start of a chain: it depends on one routine in one package and on nothing else, so it is portable once `PRCS` exists | VERIFIED |
| `WP-IFCAP-PRC1` | no package | nothing among the packages | a self-contained family: two options over one closure routine | VERIFIED |
| `WP-IFCAP-PRC2` | no package | nothing among the packages | a self-contained family: one option over one closure routine | VERIFIED |
| `WP-IFCAP-PRCR` | no package | nothing among the packages | a self-contained family: one option over three closure routines | VERIFIED |
| `WP-IFCAP-PRCA` | no package | nothing | `50` options over `74` closure routines and `12,578` lines of M, all of them `Packages/Accounts Receivable/Routines` files (`blueprint/tools/plan/work.csv:624`), so it can be ported from that package's routines, which must stay in M for the port to read them, and it waits for no package of the 18 and leaves none behind | VERIFIED |
| `WP-IFCAP-PRCM` | no package | nothing | `4` options with no measured closure: their entry routines `^PRCMDOC`, `^PRCMTR` and `^PRCMRD` are files of no package directory in this export, so the classification rule's documented Tier 1 fallback sets `0` closure routines and `0` lines (`blueprint/tools/plan/work.csv:631`), and it is the one of the three families whose source the tree does not offer at this commit | VERIFIED |
| `WP-IFCAP-PRCN` | no package | nothing | `35` options over `35` closure routines and `1,722` lines of M, all of them `Packages/Equipment Turn-In Request/Routines` files (`blueprint/tools/plan/work.csv:632`), so it can be ported from that package's routines, which must stay in M for the port to read them, and it waits for no package of the 18 and leaves none behind | VERIFIED |

`WP-IFCAP-PRCT` is the seventh package with no outgoing cross-package edge, and it is the mirror image of these: three edges arrive at it from `WP-IFCAP-PRCP`, so it is a sink that must follow its caller rather than a chain that starts alone.

### 5.3 The 17 mutual pairs

Seventeen of the 49 directed pairs have their reverse in the table, which means the two packages in the pair call each other and neither can be finished before the other exists. That is not an ordering failure in the data; it is a property of the source, and it is the reason a package cannot be treated as a unit of delivery without a decision about the shared routines inside it.

| Pair | Edges from the first package | Edges from the second package | Where the weight sits, and the evidence for it | Tag |
|---|---|---|---|---|
| `WP-IFCAP-PRCH` and `WP-IFCAP-PRCF` | `146` | `39` | `PRCH` depends on `PRCF` by roughly four to one: it calls `PRCFSITE`, and `PRCF` calls `PRCHSTAT`, `PRCHDP1` and `PRCHQUE` back, the last of which is the display routine the port already reproduces (`Packages/IFCAP/Routines/PRCHDP1.m:1`) | VERIFIED |
| `WP-IFCAP-PRCE` and `WP-IFCAP-PRCF` | `99` | `8` | `PRCE` depends on `PRCF`, by more than twelve to one, and the reverse is one routine's use | VERIFIED |
| `WP-IFCAP-PRCB` and `WP-IFCAP-PRCF` | `72` | `2` | `PRCB` depends on `PRCF`, almost entirely in one direction | VERIFIED |
| `WP-IFCAP-PRCH` and `WP-IFCAP-PRCS` | `57` | `15` | `PRCH` depends on `PRCS`, by roughly four to one | VERIFIED |
| `WP-IFCAP-PRCE` and `WP-IFCAP-PRCS` | `40` | `7` | `PRCE` depends on `PRCS`, by roughly six to one | VERIFIED |
| `WP-IFCAP-PRCB` and `WP-IFCAP-PRCS` | `30` | `8` | `PRCB` depends on `PRCS`, by roughly four to one | VERIFIED |
| `WP-IFCAP-PRCF` and `WP-IFCAP-PRCS` | `17` | `10` | the two utility families are the most nearly balanced pair in the matrix, so neither can be called the other's foundation | VERIFIED |
| `WP-IFCAP-PRCF` and `WP-IFCAP-PRCG` | `1` | `18` | the dependence runs the other way from the table's order: `PRCG` depends on `PRCF` by eighteen to one | VERIFIED |
| `WP-IFCAP-PRCE` and `WP-IFCAP-PRCH` | `16` | `1` | `PRCE` depends on one `PRCH` routine it reaches repeatedly | VERIFIED |
| `WP-IFCAP-PRCP` and `WP-IFCAP-PRCS` | `14` | `3` | `PRCP` depends on `PRCS`, by roughly five to one | VERIFIED |
| `WP-IFCAP-PRCH` and `WP-IFCAP-PRCO` | `10` | `4` | `PRCH` depends on `PRCO` by two and a half to one, while `PRCO` calls `PRCH` back | VERIFIED |
| `WP-IFCAP-PRCF` and `WP-IFCAP-PRCO` | `1` | `11` | `PRCO` depends on `PRCF`, by eleven to one | VERIFIED |
| `WP-IFCAP-PRCF` and `WP-IFCAP-PRCP` | `2` | `9` | `PRCP` depends on `PRCF`, by four and a half to one | VERIFIED |
| `WP-IFCAP-PRCO` and `WP-IFCAP-PRCS` | `1` | `3` | `PRCO` depends on `PRCS`, by three to one | VERIFIED |
| `WP-IFCAP-PRC5` and `WP-IFCAP-PRCB` | `2` | `1` | the two-option family depends on procurement, and procurement calls it back once | VERIFIED |
| `WP-IFCAP-PRC5` and `WP-IFCAP-PRCH` | `1` | `1` | balanced at one edge each | VERIFIED |
| `WP-IFCAP-PRCH` and `WP-IFCAP-PRCV` | `1` | `1` | balanced at one edge each | VERIFIED |

Two consequences, and neither is this document's to settle. A pair like `PRCF` and `PRCH` (`146` and `39` edges) is not two decisions but one: whichever side is ported first keeps a call to the M original of the other, or a shim stands in for it, and the open question of section 1.3 — whether a shared routine's port belongs to its namespace's package or to the first package that needs it — is what decides which. And the fifteen one-way pairs are the ones that can be ordered: `PRCH` to `PRCP`, `PRC5` to `PRCF`, `PRCP` to `PRCT`, `PRCE` to `PRCB` and `PRCD` to `PRCS` among them, each stated with its count in section 2.1.

## 6 The IFCAP slice's internal density

The 5% build is not a set of independent options, and the measurement that settles it is the share of IFCAP's own edges that stay inside IFCAP rather than leaving it.

| Measure | Value | Derivation | Tag |
|---|---|---|---|
| Edges that call from an IFCAP routine | `10,529` | derivation: rows whose `caller_package` is `IFCAP` | VERIFIED |
| Edges internal to IFCAP | `4,885` | derivation: `4,885 / 10,529`, so `46.4` percent of the slice's own calls stay inside it | VERIFIED |
| Edges leaving IFCAP for another package | `4,216` | derivation: `4,216 / 10,529`, so `40.0` percent | VERIFIED |
| Edges into a callee with no file | `1,428` | derivation: `1,428 / 10,529`, so `13.6` percent | VERIFIED |
| Internal edges that cross two packages | `705` | derivation: `705 / 4,885`, so `14.4` percent of the internal edges cross a package boundary | VERIFIED |
| Internal edges that stay inside one package | `3,722` | derivation: `3,722 / 4,885`, so `76.2` percent | VERIFIED |
| Directed pairs realised, of the pairs possible | `49` of `306` | derivation: `18 × 17 = 306`, so `16.0` percent of the possible directed package pairs are used | VERIFIED |
| Packages that take part in the matrix | `12` of `18` | derivation: the union of the caller and callee columns of section 2.1, which is `PRC5 PRCB PRCD PRCE PRCF PRCG PRCH PRCO PRCP PRCS PRCT PRCV` | VERIFIED |
| Distinct callee routines carrying the `705` cross-package edges | `134` | derivation: the distinct `callee_routine` values of those rows | VERIFIED |

Three readings follow. The slice is more than half inward-facing: `46.4` percent of its calls stay inside it, so an increment that ports one option's closure ports code that other options' code calls. The interlock is narrow rather than diffuse: `16.0` percent of the possible package pairs are used, the `652` edges that end on the four foundation packages are `92.5` percent of the cross-package weight — derivation: `652 / 705` — and `134` routines carry the whole of it — the same routines section 2.3 names. And the calls the port cannot make from IFCAP code are more than the ones it can: `40.0` percent go to other packages and `13.6` percent to callees with no file, so `53.6` percent of the slice's calls leave IFCAP — derivation: `40.0 + 13.6` — which is why a ported option's parity depends on the FileMan facility the crate reproduces through `src/store.rs` and on Kernel intrinsics it stubs, rather than on IFCAP code alone.

## 7 What this file does not cover

- **Run-time reachability.** Every figure here is a count of source references. A routine that is referenced but never reached in a session is in the matrix and not in the run; artifact 05's closure measurement is the one that walks the graph to a depth, and this document does not add a second walk.
- **Global roots.** The matrix is routine-to-routine only. Which globals a routine reads and writes is section 3 of `blueprint/understand/05-component-dependency-maps.md` (P1-06), and the crate reaches a store only through `src/store.rs` (CC-3).
- **Per-option closure.** What a single option exercises is `closures.csv`'s and artifact 05 section 4's. This document aggregates to the package, and an option inside a package need not touch every prerequisite the package has.
- **Order, effort, price.** Section 5 hands the direction to [13 Implementation sequencing](13-implementation-sequencing.md) (P4-05); the effort is [10 Effort estimation](10-effort-estimation.md) (P4-04)'s and the price is [24 Pricing](24-pricing.md) (P5-06)'s. No figure here is a duration or a cost, and the two rate inputs those artifacts name are `UNSET` there rather than supplied here.
- **Data.** No edge in this matrix is a data dependency. The excluded data migration is named in [19 Defined scope of delivery](19-defined-scope-of-delivery.md) (P5-01) and this document neither plans it nor counts it.
- **Interfaces.** The RPC, HL7 and bridge contracts are [06 API and integration catalog](../understand/06-api-and-integration-catalog.md)'s (P1-08) and [03 Target integration architecture](03-target-integration-architecture.md)'s (P3-09). The `29` HL7 edges of section 3.1 are a routine-level fact about IFCAP's source text, not an interface contract.

## Missing

- Nothing in this document's own inputs is absent. `blueprint/understand/data/call-edges.csv`, `blueprint/tools/plan/work.csv`, `blueprint/plan/11-work-breakdown-structure.md` and `blueprint/plan/CASE.md` are all in the tree at this commit, so no figure here is `NOT VERIFIED` for want of its source.
- Two artifacts this document hands to are named rather than assumed. [13 Implementation sequencing](13-implementation-sequencing.md) (P4-05) states the order, the parallel streams and the critical path itself, in its sections `2 The sequence`, `5 Parallel streams and the resource that limits each` and `6 The critical path`; no ordering claim is made here in its place. [22 Customer responsibilities](22-customer-responsibilities.md) (P5-04) owns the recording-capacity statement section 4.2 attributes to the customer, as `P-07` at `blueprint/plan/22-customer-responsibilities.md:87`; the row rests on `DG-03`, which is committed, rather than on that artifact's text.
- No `DG-NN` entry is needed for this artifact. Every quantity it states was measured from a committed CSV on this tree, and the non-code blockers of section 4.2 resolve to `DG-01` and `DG-03` in `blueprint/plan/DEGRADATION-LOG.md` and to the risk register for the iFAMS question — cited here rather than raised.


