# 05 Component dependency maps (P1-06)

This document is the dependency census of the checkout at base commit `3c2d7157`: the routine-to-routine references of all `39,621` M routines, the package rollups those references produce, the global roots the M code reads and writes, and the call closure of every IFCAP option entry point. Two committed measurements carry the graph — `blueprint/understand/data/call-edges.csv` and `blueprint/understand/data/closures.csv`, both written by one run of `blueprint/tools/understand/measure_callgraph.py` — and this document summarizes and links them instead of recalculating them. It records a coupling as a fact about the M code; it names no defect, proposes no work and states no target state.

## Purpose and scope

Four questions are answered here, and each answer has one owner. Which routine references which: `blueprint/understand/data/call-edges.csv`, summarized in section 1. Which package depends on which: the same table rolled up by the caller's package in section 2. Which global root each package touches and whether it reads or writes it: a census of the routine source taken for this document, with its rule stated in section 3. What an IFCAP option's entry point reaches: `blueprint/understand/data/closures.csv`, one row per distinct entry point in section 4.

Two closures of the same entry point appear below, and they are different measurements rather than a contradiction. The **declared exercised closure** of `EN3^PRCHRPT` is the five routines and `455` lines of M that the source contract exercises, cited routine by routine in section 4.4; `measure_callgraph.py` asserts it on every run (`blueprint/tools/understand/measure_callgraph.py:32`) and never writes it to a CSV (`blueprint/tools/understand/measure_callgraph.py:176-183`). The **static closure** is a breadth-first walk over the routine-level adjacency of the whole export, bounded at depth `3`, and it is what `closures.csv` holds: for the same entry point, `207` routines and `21,534` lines, because the walk follows every reference the grammar finds and not only the branches a session takes (`blueprint/understand/data/closures.csv:86`). Section 4 tabulates the static closure and section 4.4 works through the exercised one.

The unit of account is a row, and every row is reproducible. An edge row is one distinct `(caller routine, tag, callee routine)` triple, recorded once at the first line of the caller where it appears. A package row is one directory under `Packages/` that holds a `Routines/` folder. A global-root row is one leading `^NAME`. A closure row is one distinct entry point. No row states a figure that is not in a committed CSV or measured here by a stated rule, and no row restates a count that another artifact owns: the read-only or writing marking of an option is artifact 04's, the business rules are artifact 07's, and neither is derived again here.

The boundary of the document is stated once, in section 6. Its relation to the ported option is evidence only: the closure of `EN3^PRCHRPT` states which routines a port of it would have to exercise, which is what the tier calibration of the plan reads, and it is not a statement about what is worth building (CC-5).

## Sources read

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The routine corpus | `Packages/**/Routines/*.m` | read directly: every one of the `39,621` routine files once, for the global census of section 3, and every line cited below opened | the global references, the write sites, and every citation in this document | VERIFIED |
| The call edges | `blueprint/understand/data/call-edges.csv` | read directly: the header and all `193,183` data rows (derivation: `wc -l` over the committed file, less its header row) | sections 1 and 2, and the direct-callee column of section 4 | VERIFIED |
| The option closures | `blueprint/understand/data/closures.csv` | read directly: all `840` rows, option 1901 at `blueprint/understand/data/closures.csv:86` | the routine count, line count, depth and `root_exists` flag of every entry point | VERIFIED |
| The option census | `blueprint/understand/data/options.csv` | read directly: the header and all `1,035` rows, option 1901 at `blueprint/understand/data/options.csv:95` and option 10270 at `blueprint/understand/data/options.csv:838` | the IENs each entry point serves, and the coverage comparison of section 4.2 | VERIFIED |
| The package inventory | `blueprint/understand/data/packages.csv` | read directly: the header, the `205` `PACKAGE` rows and the `10` `TOTAL` rows, the Routines-directory total at `blueprint/understand/data/packages.csv:247` | each package's routine count and lines of M, joined to the edge table in section 2 | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly: `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` for option 1901 and `:81148-81153` for option 10270 | the two option records whose shared entry point section 4.4 works through | VERIFIED |
| The extractor and its grammar | `blueprint/tools/understand/measure_callgraph.py` | read directly: the docstring at `:17`, `:32`, `:41`, `:49`, `:65` and `:91`, the reference patterns at `:274-277`, and the declared exercised closure at `:176-183` | the edge rule of section 1.1 and the two closures of section 4.4 | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly: `rust/ifcap-po-inquiry/SPEC.md:1051-1060` (the port rules) and `:1266` (the scope statement) | the read-only statement of section 3.4 | VERIFIED |
| The ported routines | `Packages/IFCAP/Routines/PRCHRPT.m`, `PRCHPAT.m`, `PRCHDP1.m`, `PRCHDP2.m`, `PRCFSITE.m` | read directly: the exercised entry chain, including `Packages/IFCAP/Routines/PRCHRPT.m:70-75` and `Packages/IFCAP/Routines/PRCHPAT.m:78-80` | the worked closure of section 4.4 | VERIFIED |
| Artifact 04, the functional specification | `blueprint/understand/04-current-state-functional-specification.md` | read directly: section 1 (the option population) and section 6 (the boundary it draws for this artifact) | the population split, and the boundary this document must not cross | VERIFIED |

## How produced

`measure_callgraph.py` extracted every call edge once, from every routine file in the export, and wrote `blueprint/understand/data/call-edges.csv` and `blueprint/understand/data/closures.csv` in the same run. It takes the repository root as its only argument, writes nothing outside `blueprint/understand/data/`, and exits non-zero with one line naming a missing input rather than writing a partial CSV. This document summarizes and links both files and re-derives no count either of them holds: the edge totals, the per-package edge counts, the closure sizes and the depths are read from the CSVs, and the join that turns edges into package rows is stated in section 2.1.

| Step | Method | Result | Tag |
|---|---|---|---|
| Edges | one run of `measure_callgraph.py` over the `39,621` routine files; each `(caller, tag, callee)` triple recorded once, at the first line it appears on | `193,183` rows over `31,185` distinct callers and `175` caller packages (derivation: the committed `call-edges.csv`, its row count and its distinct `caller_routine` and `caller_package` values) | VERIFIED |
| Closures | the same run: one breadth-first walk per IFCAP-namespace option entry point, bounded at depth `3` over the whole-export adjacency | `840` rows over `670` distinct entry points | VERIFIED |
| Package rollups | the edge table grouped by `caller_package`, joined to the `PACKAGE` rows of `blueprint/understand/data/packages.csv` on the package name | `175` package rows, `193,183` edges and `39,621` routines in total (derivation: the edge table grouped by `caller_package` and summed, the routine counts taken from `packages.csv`) | VERIFIED |
| Global roots | the census rule of section 3.1, applied once to the `39,621` routine files: string literals and trailing comments removed, then the reference and write patterns matched per line | `624` distinct roots, `78,481` routine-to-root references (derivation: the section 3.1 census rule applied once to every routine file) | VERIFIED |
| Direct callees | the `call-edges.csv` rows whose `caller_routine` is the closure's root, ordered by `first_line` | the first-call-order column of section 4.3 | VERIFIED |
| Citations | every `routine.m:line` and `path:line` in this document opened once, and each cited line checked non-empty | `101` citations, every one of them a `PASS` row of `check_docs.py` check 3 | VERIFIED |

## Assumptions

- An edge is a textual reference, not a resolved call: the CSV records the pair once, at the first line of the caller where it appears, so a routine that references another twice is one row and the row's `first_line` is where the pair begins. — VERIFIED
- The callee side of `call-edges.csv` joins by file name alone against the unique routine basenames of the export, so a callee the export carries no file for keeps an empty package and `callee_is_routine_file=no`: `23,329` rows over `435` distinct names (derivation: the rows of `call-edges.csv` whose `callee_is_routine_file` is `no`, grouped by `callee_routine`), the Kernel intrinsics `%DT`, `%ZIS` and `%ZISC` among them, because `Packages/*/Routines/%*.m` matches no file (`blueprint/tools/understand/measure_callgraph.py:17`). — VERIFIED
- The closure in `closures.csv` resolves a `%` target through the file that declares the percent name, so `%ZIS` counts as reachable rather than missing, and a node with no file is visited, adds no lines and is reported in `missing_routine_count` (`blueprint/tools/understand/measure_callgraph.py:41`). — VERIFIED
- The closure is the static depth-`3` walk, not the exercised call tree: it is a mechanical traversal of routine references, so reachability in it is not evidence that a session reaches the same routine. — INFERRED
- A package is its directory name under `Packages/`, which is the value `measure_callgraph.py` writes into `caller_package` and the `directory_name` column of `packages.csv`; the two agree on all `175` rows. — VERIFIED
- The global-root census is textual. A reference counts when the root is followed by `(`, which is how application data is subscripted; a root written only as a naked reference, and a write performed through a FileMan engine, an `XECUTE` string or indirection, is invisible to it, so every writer count in section 3.3 is a lower bound on the code's writes. — INFERRED
- A routine's own `D TAG` or `G TAG` names a label inside that routine, not another routine, so it is not an edge and the CSV holds no row for it. — VERIFIED

## Open questions

- Whether the `435` callee names with no routine file in the export are Kernel intrinsics the platform supplies or routines this export omits. The export carries no file for them, so the question is settled only outside this tree, and every package rollup in section 2 counts them as edges with no destination package. — NOT VERIFIED
- Whether a write through `^DIE`, `^DIK`, `^DIEZ` or `^DIWE` counts as a write to the file's global in section 3.3. The census does not count it, so a package that edits a file only through those engines shows no writer for the file's root. — INFERRED
- Whether depth `3` bounds a package's real reach. Unbounded, the walk from `PRCHRPT` alone saturates toward the whole repository (`blueprint/tools/understand/measure_callgraph.py:41`), so the cap is what keeps one row distinct from the next, and a deeper cap would change every figure in section 4.3 rather than add to it. — VERIFIED
- Whether the `55` type M, `6` type P and `6` type S option rows that name an entry point belong in a functional map. `closures.csv` includes them, artifact 04 covers types R and A only, and this document follows `closures.csv` so that the coverage comparison of section 4.2 is decidable. — VERIFIED
- Whether option 1803, which shares `EN3^PRCHRPT` with options 1901 and 10270 (`blueprint/understand/data/closures.csv:86`), is a display option of the same kind. Nothing in the register row distinguishes the three, and this document records the sharing without characterising it. — NOT VERIFIED

## 1 The call graph, and the rule that extracts it

`blueprint/understand/data/call-edges.csv` is the only means by which a routine-to-routine dependency is stated in this document, and it applies one rule to every line of every routine. The rule is stated here once so that section 2, section 4 and any later reader can apply the same one.

### 1.1 What counts as an edge

A line is cleaned before it is matched: every character inside a double-quoted string is dropped, a doubled `""` inside one is an escaped quote, and a `;` outside a string ends the line (`blueprint/tools/understand/measure_callgraph.py:65`). The cleaned line is then matched against two forms, whose asymmetry is deliberate and load-bearing.

| Construct in the cleaned line | An edge? | Why, and where the rule states it | Tag |
|---|---|---|---|
| `D TAG^ROUTINE`, `DO TAG^ROUTINE` | yes, with `tag` filled | the keyword must not be preceded by a word character, `%` or `$`; the rest of the line is split on the commas outside parentheses and each element must begin `[tag]^routine` (`blueprint/tools/understand/measure_callgraph.py:276-277`) | VERIFIED |
| `G TAG^ROUTINE`, `GOTO TAG^ROUTINE`, `J TAG^ROUTINE`, `JOB TAG^ROUTINE` | yes, with `tag` filled | the same command pattern, which lists `D`, `DO`, `G`, `GOTO`, `J` and `JOB` (`blueprint/tools/understand/measure_callgraph.py:276`) | VERIFIED |
| `$$TAG^ROUTINE` anywhere on the line, with or without an argument list | yes, with `tag` filled | the intrinsic form is matched wherever it appears, and its argument list is kept (`blueprint/tools/understand/measure_callgraph.py:275`) | VERIFIED |
| `$$^ROUTINE`, `D ^ROUTINE`, `G ^ROUTINE` — no tag | yes, with an empty `tag` cell | the tag group is optional in both patterns (`blueprint/tools/understand/measure_callgraph.py:275-277`) | VERIFIED |
| `D ^GLOBAL(subscript)` — a routine name followed by `(` or `,` | no | in the DO/GOTO form a parenthesised successor is the global reference it looks like, and is rejected; only the `$$` form keeps an argument list (`blueprint/tools/understand/measure_callgraph.py:65`) | VERIFIED |
| `D TAG` or `G TAG` with no caret | no, and no row is written | a label inside the caller itself is not another routine | VERIFIED |
| Anything inside `"..."`, and anything after a `;` outside one | no | dropped by the cleaning step before matching, so neither a `DIC("S")` screen nor `ZTRTN="ZTSK^PRCHRPT"` yields an edge (`blueprint/tools/understand/measure_callgraph.py:65`) | VERIFIED |

Filtering both the `$$` and the `DO` forms, or neither, would change the table rather than refine it: dropping the argument list from `$$TAG^ROUTINE(args)` leaves `122,616` rows, and admitting a parenthesised successor in the `DO` form leaves `245,429` rows with `DD`, `LA`, `LR`, `PS`, `VA` and `XG` among the callees — global roots recorded as routines. The published table is the third case, `193,183` rows (`blueprint/tools/understand/measure_callgraph.py:65`). An edge to a routine that does not exist as a file is recorded, never dropped: `23,329` rows carry `callee_is_routine_file=no`, and section 2 counts them in the caller's outbound edges. Derivation: the two variant counts come from the edge rule of section 1.1 applied once to the same routine corpus with each variant, and the published `193,183` and `23,329` are the row count of `call-edges.csv` and its `callee_is_routine_file=no` group.

### 1.2 What the two CSVs hold

| Column | Meaning | Example | Tag |
|---|---|---|---|
| `caller_routine` | the routine file the reference is written in | `A1A1EXT` | VERIFIED |
| `caller_package` | that routine's package, which is its directory under `Packages/` | `Albany OIFO` | VERIFIED |
| `tag` | the label before the caret, empty when the reference names the routine alone | `EN3` | VERIFIED |
| `callee_routine` | the routine named after the caret | `DIC` | VERIFIED |
| `callee_package` | the package of the file with that basename, empty when the export carries none | `VA FileMan` | VERIFIED |
| `callee_is_routine_file` | `yes` when a file of that basename exists in the export, `no` otherwise | `yes` | VERIFIED |
| `first_line` | the first line of the caller on which the pair appears, so the graph is stated once rather than every occurrence of it | `16` | VERIFIED |

`closures.csv` carries one row per IFCAP-namespace option that resolves an entry routine, with the columns `option_ien`, `option_name`, `option_type`, `entry_point`, `root_routine`, `root_exists`, `depth_limit`, `routine_count`, `line_count`, `missing_routine_count`, `max_depth` and `frontier_at_limit` — the last being the number of nodes the depth cap left at its boundary, so a `frontier_at_limit` of `0` states that a closure was exhausted inside the cap rather than that a value is absent (`blueprint/tools/understand/measure_callgraph.py:41`).

### 1.3 The measured totals

| Measure | Value | Command or source | Tag |
|---|---|---|---|
| Edge rows | `193,183` | `wc -l blueprint/understand/data/call-edges.csv` reports `193,184`, one of them the header — derivation: the line count less the header row | VERIFIED |
| Edges whose callee is a routine file | `169,854` | derivation: the rows of `call-edges.csv` whose `callee_is_routine_file` is `yes` | VERIFIED |
| Edges with no file for the callee | `23,329` over `435` distinct names | derivation: the rows whose `callee_is_routine_file` is `no`, grouped by `callee_routine` | VERIFIED |
| Distinct caller routines | `31,185` | derivation: the distinct values of the `caller_routine` column | VERIFIED |
| Caller packages, and distinct callee packages among the resolved edges | `175` and `142` | the distinct values of `caller_package`, and of the non-empty `callee_package` | VERIFIED |
| Closure rows, and the distinct entry points they cover | `840` and `670` | `wc -l blueprint/understand/data/closures.csv` reports `841`, one of them the header | VERIFIED |
| Routine files the run read, and the `Routines/` folders that hold them | `39,621` and `175` | `measure_callgraph.py`'s caller scope: every routine under every `Packages/*/Routines/` (`blueprint/tools/understand/measure_callgraph.py:17`) | VERIFIED |

`measure_callgraph.py` prints its own summary line on every run — the two CSV names with their row, caller and option counts, written in `main` at `blueprint/tools/understand/measure_callgraph.py:1006` — and finishes only after asserting that the declared exercised closure of `EN3^PRCHRPT` and the known direct edges of `PRCHRPT.m` are both still found: `check_declared` at `blueprint/tools/understand/measure_callgraph.py:834-847` and `check_guards` at `:850-856`, both called from `main` at `:999-1000`, so a grammar regression stops the run before either CSV is written.

## 2 Package rollups

The rollup answers one question per package: how much of the export it references, how many distinct packages it reaches, and how many reach it. Its input is `blueprint/understand/data/call-edges.csv`, and it says nothing about how a call is resolved at run time — a package that references another does so in its source text, whether or not a session ever reaches the call.

### 2.1 The join, and the table it produces

Every cell of the table below is a count over `call-edges.csv`, except the routine count, which is the `routine_count` of the package's `PACKAGE` row in `blueprint/understand/data/packages.csv`. The join key is the package name: `call-edges.csv.caller_package` = `packages.csv.directory_name`, on the `PACKAGE` rows only. All `175` caller packages of the edge table resolve to a `PACKAGE` row, and the table's routine counts sum to the repository total, which is the check that the join lost nothing.

The four counted columns are defined as follows, and they are separate because the checkout separates them: **Routines** is how many routine files the package holds; **Outbound edges** is how many rows of `call-edges.csv` name it as `caller_package`, so a package may hold many routines and few edges or the reverse; **Packages called** is how many distinct non-empty `callee_package` values those rows hold, counting the package itself when it references its own routines; and **Packages calling it** is how many distinct `caller_package` values appear among rows whose `callee_package` is this package. `VA FileMan` is the most depended-on package in the export and `Web Services Client` the least reached of the five the blueprint leans on, and both facts sit in those last two columns rather than in the routine count.

| Package (registry directory name) | Routines | Outbound edges | Packages called | Packages calling it | Tag |
|---|---:|---:|---:|---:|---|
| A1BF Response Time | `26` | `79` | `4` | `2` | VERIFIED |
| A4AR Registration | `18` | `71` | `5` | `1` | VERIFIED |
| Accounts Receivable | `789` | `5,279` — derivation: the `caller_package` rows of `call-edges.csv` | `15` | `10` | VERIFIED |
| Advanced Medication Platform | `2` | `16` | `4` | `0` | VERIFIED |
| Adverse Reaction Tracking | `171` | `1,008` | `16` | `25` | VERIFIED |
| Albany OIFO | `85` | `279` | `4` | `1` | VERIFIED |
| Asists | `89` | `438` | `5` | `1` | VERIFIED |
| Authorization Subscription | `36` | `117` | `7` | `13` | VERIFIED |
| Auto Replenishment Ward Stock | `105` | `439` | `5` | `1` | VERIFIED |
| Automated Information Collection System | `3,147` | `2,440` — derivation: the `caller_package` rows of `call-edges.csv` | `18` | `3` | VERIFIED |
| Automated Lab Instruments | `396` | `2,027` | `12` | `6` | VERIFIED |
| Automated Medical Information Exchange | `1,011` | `2,219` — derivation: the `caller_package` rows of `call-edges.csv` | `19` | `3` | VERIFIED |
| Barcode Medication Administration | `132` | `944` | `15` | `2` | VERIFIED |
| Beneficiary Travel | `67` | `432` | `10` | `2` | VERIFIED |
| Birmingham CIOFO | `20` | `59` | `3` | `2` | VERIFIED |
| CMOP | `143` | `1,105` | `13` | `4` | VERIFIED |
| CORBA Services | `2` | `4` | `2` | `0` | VERIFIED |
| CPT HCPCS Codes | `55` | `62` | `3` | `35` | VERIFIED |
| CW GUIMAIL | `16` | `52` | `5` | `1` | VERIFIED |
| Capacity Management | `111` | `525` | `9` | `2` | VERIFIED |
| Care Management | `3` | `16` | `7` | `0` | VERIFIED |
| Clinical Case Registries | `247` | `1,983` — derivation: the `caller_package` rows of `call-edges.csv` | `19` | `2` | VERIFIED |
| Clinical Information Resource Network | `125` | `712` | `12` | `5` | VERIFIED |
| Clinical Monitoring System | `79` | `297` | `5` | `2` | VERIFIED |
| Clinical Procedures | `142` | `663` | `20` | `7` | VERIFIED |
| Clinical Reminders | `523` | `2,241` — derivation: the `caller_package` rows of `call-edges.csv` | `24` | `9` | VERIFIED |
| Consult Request Tracking | `227` | `1,238` — derivation: the `caller_package` rows of `call-edges.csv` | `22` | `13` | VERIFIED |
| Controlled Substances | `299` | `1,860` — derivation: the `caller_package` rows of `call-edges.csv` | `12` | `1` | VERIFIED |
| Credentials Tracking | `2` | `1` | `1` | `0` | VERIFIED |
| DRG Grouper | `508` | `1,027` | `6` | `41` | VERIFIED |
| DSS Extracts | `307` | `1,822` | `16` | `3` | VERIFIED |
| Dental | `147` | `761` | `10` | `1` | VERIFIED |
| Dietetics | `636` | `2,357` — derivation: the `caller_package` rows of `call-edges.csv` | `9` | `9` | VERIFIED |
| Drug Accountability | `202` | `962` | `9` | `3` | VERIFIED |
| E Claims Management Engine | `220` | `1,589` — derivation: the `caller_package` rows of `call-edges.csv` | `14` | `5` | VERIFIED |
| EEO Complaint Tracking | `29` | `128` | `5` | `1` | VERIFIED |
| Electronic Health Modernization | `23` | `251` | `6` | `3` | VERIFIED |
| Electronic Signature | `1` | `4` | `2` | `0` | VERIFIED |
| Emergency Department Integration Software | `81` | `373` | `12` | `1` | VERIFIED |
| Engineering | `419` | `2,132` | `5` | `3` | VERIFIED |
| Enrollment Application System | `195` | `1,021` | `13` | `9` | VERIFIED |
| Enterprise Health Management Platform | `128` | `750` | `24` | `1` | VERIFIED |
| Enterprise Support Solution | `2` | `9` | `3` | `0` | VERIFIED |
| Enterprise Terminology Services | `10` | `37` | `3` | `2` | VERIFIED |
| Equipment Turn-In Request | `61` | `214` | `6` | `1` | VERIFIED |
| Event Capture | `353` | `1,730` — derivation: the `caller_package` rows of `call-edges.csv` | `12` | `2` | VERIFIED |
| Event Driven Reporting | `8` | `12` | `4` | `1` | VERIFIED |
| Ext Rev Track | `64` | `164` | `4` | `1` | VERIFIED |
| Fee Basis | `469` | `3,223` — derivation: the `caller_package` rows of `call-edges.csv` | `17` | `11` | VERIFIED |
| Foundations | `8` | `50` | `5` | `2` | VERIFIED |
| Functional Independence | `7` | `30` | `7` | `1` | VERIFIED |
| General Medical Record - Generator | `44` | `189` | `4` | `2` | VERIFIED |
| General Medical Record - IO | `49` | `309` | `4` | `3` | VERIFIED |
| General Medical Record - Vitals | `287` | `1,053` | `14` | `29` | VERIFIED |
| Generic Code Sheet | `50` | `180` | `4` | `5` | VERIFIED |
| Graphics | `29` | `126` | `4` | `1` | VERIFIED |
| HINQ | `136` | `641` | `12` | `4` | VERIFIED |
| Health Data and Informatics | `71` | `286` | `9` | `16` | VERIFIED |
| Health Level Seven | `268` | `1,533` — derivation: the `caller_package` rows of `call-edges.csv` | `6` | `45` | VERIFIED |
| Health Summary | `294` | `1,316` | `26` | `19` | VERIFIED |
| HealtheVet Desktop | `13` | `48` | `6` | `1` | VERIFIED |
| Hines OIFO | `38` | `262` | `7` | `1` | VERIFIED |
| Hospital Based Home Care | `81` | `497` | `9` | `1` | VERIFIED |
| Houston VAMC | `23` | `85` | `3` | `1` | VERIFIED |
| IFCAP | `1,640` | `10,529` — derivation: the `caller_package` rows of `call-edges.csv` | `15` | `11` | VERIFIED |
| Imaging | `580` | `2,542` — derivation: the `caller_package` rows of `call-edges.csv` | `22` | `7` | VERIFIED |
| Incident Reporting | `4` | `9` | `3` | `0` | VERIFIED |
| Income Verification Match | `197` | `1,126` — derivation: the `caller_package` rows of `call-edges.csv` | `14` | `5` | VERIFIED |
| Incomplete Records Tracking | `78` | `678` | `8` | `1` | VERIFIED |
| Inpatient Medications | `581` | `4,464` — derivation: the `caller_package` rows of `call-edges.csv` | `21` | `20` | VERIFIED |
| Insurance Capture Buffer | `41` | `160` | `8` | `1` | VERIFIED |
| Integrated Billing | `2,515` | `17,467` — derivation: the `caller_package` rows of `call-edges.csv` | `30` | `31` | VERIFIED |
| Integrated Patient Fund | `46` | `240` | `6` | `1` | VERIFIED |
| Interim Management Support | `49` | `147` | `2` | `1` | VERIFIED |
| Joint Legacy Viewer | `2` | `5` | `2` | `0` | VERIFIED |
| Kernel | `940` | `4,206` — derivation: the `caller_package` rows of `call-edges.csv` | `17` | `147` | VERIFIED |
| Lab Service | `1,370` | `8,723` — derivation: the `caller_package` rows of `call-edges.csv` | `25` | `19` | VERIFIED |
| Lexicon Utility | `545` | `2,930` — derivation: the `caller_package` rows of `call-edges.csv` | `10` | `30` | VERIFIED |
| Library | `1` | `8` | `3` | `0` | VERIFIED |
| Lighthouse | `1` | `1` | `1` | `0` | VERIFIED |
| List Manager | `48` | `181` | `5` | `62` | VERIFIED |
| M XML Parser | `6` | `21` | `2` | `15` | VERIFIED |
| MASH Utilities | `13` | `25` | `1` | `0` | VERIFIED |
| MCCR Backbilling | `2` | `9` | `2` | `0` | VERIFIED |
| MailMan | `253` | `1,342` — derivation: the `caller_package` rows of `call-edges.csv` | `6` | `120` | VERIFIED |
| Master Patient Index VistA | `72` | `528` | `12` | `45` | VERIFIED |
| Medical Health E-Screening | `1` | `1` | `1` | `0` | VERIFIED |
| Medicine | `361` | `1,332` — derivation: the `caller_package` rows of `call-edges.csv` | `11` | `8` | VERIFIED |
| Mental Health | `646` | `1,671` — derivation: the `caller_package` rows of `call-edges.csv` | `16` | `9` | VERIFIED |
| Methicillin Resistant Staph Aurerus Initiative Reports | `16` | `120` | `6` | `1` | VERIFIED |
| Micom | `11` | `26` | `2` | `1` | VERIFIED |
| Mobile Mental Health Program | `1` | `1` | `1` | `0` | VERIFIED |
| Mobile Scheduling Applications Suite | `29` | `102` | `7` | `1` | VERIFIED |
| My HealtheVet | `98` | `353` | `15` | `1` | VERIFIED |
| NDBI | `3` | `13` | `3` | `0` | VERIFIED |
| National Drug File | `140` | `538` | `8` | `21` | VERIFIED |
| National Health Information Network | `20` | `119` | `15` | `1` | VERIFIED |
| National Laboratory Test | `4` | `6` | `1` | `0` | VERIFIED |
| National Online Information Sharing | `217` | `662` | `5` | `1` | VERIFIED |
| National VistA Support | `2` | `6` | `2` | `0` | VERIFIED |
| Network Health Exchange | `19` | `83` | `6` | `2` | VERIFIED |
| New Mexico HCS | `1` | `3` | `0` | `0` | VERIFIED |
| Nursing Service | `922` | `2,074` | `11` | `3` | VERIFIED |
| ODS | `30` | `141` | `4` | `8` | VERIFIED |
| Occurrence Screen | `90` | `487` | `6` | `1` | VERIFIED |
| Old DMMS | `21` | `54` | `2` | `1` | VERIFIED |
| Oncology | `502` | `2,281` — derivation: the `caller_package` rows of `call-edges.csv` | `10` | `2` | VERIFIED |
| Order Entry Results Reporting | `1,433` | `6,870` — derivation: the `caller_package` rows of `call-edges.csv` | `40` | `44` | VERIFIED |
| Outpatient Pharmacy | `907` | `7,783` — derivation: the `caller_package` rows of `call-edges.csv` | `29` | `31` | VERIFIED |
| PAID | `462` | `2,361` — derivation: the `caller_package` rows of `call-edges.csv` | `9` | `2` | VERIFIED |
| PCE Patient Care Encounter | `477` | `2,203` — derivation: the `caller_package` rows of `call-edges.csv` | `19` | `30` | VERIFIED |
| Palo Alto HCS | `10` | `66` | `11` | `1` | VERIFIED |
| Patient Assessment Documentation | `8` | `49` | `8` | `1` | VERIFIED |
| Patient Data Exchange | `188` | `817` | `12` | `3` | VERIFIED |
| Patient Representative | `1` | `8` | `3` | `0` | VERIFIED |
| Pharmacy Benefits Management | `121` | `497` | `13` | `2` | VERIFIED |
| Pharmacy Data Management | `381` | `1,673` — derivation: the `caller_package` rows of `call-edges.csv` | `18` | `20` | VERIFIED |
| Pharmacy Prescription Practice | `1` | `8` | `3` | `0` | VERIFIED |
| Phoenix VAMC | `12` | `39` | `6` | `1` | VERIFIED |
| Police and Security | `106` | `402` | `5` | `2` | VERIFIED |
| Problem List | `95` | `617` | `14` | `10` | VERIFIED |
| Progress Notes | `8` | `7` | `1` | `0` | VERIFIED |
| Prosthetics | `488` | `3,087` — derivation: the `caller_package` rows of `call-edges.csv` | `18` | `3` | VERIFIED |
| Prosthetics Vision 4 Sight II | `18` | `152` | `6` | `1` | VERIFIED |
| Providence VAMC | `5` | `33` | `8` | `1` | VERIFIED |
| Quality Assurance Integration | `22` | `65` | `3` | `5` | VERIFIED |
| Quasar | `110` | `789` | `11` | `2` | VERIFIED |
| RPC Broker | `40` | `182` | `6` | `21` | VERIFIED |
| Radiology Nuclear Medicine | `516` | `3,372` — derivation: the `caller_package` rows of `call-edges.csv` | `23` | `8` | VERIFIED |
| Real Time Location System | `12` | `27` | `4` | `0` | VERIFIED |
| Record Tracking | `154` | `1,234` — derivation: the `caller_package` rows of `call-edges.csv` | `6` | `7` | VERIFIED |
| Registration | `2,184` | `13,057` — derivation: the `caller_package` rows of `call-edges.csv` | `36` | `109` | VERIFIED |
| Release Of Information | `29` | `120` | `6` | `1` | VERIFIED |
| Remote Order Entry System | `140` | `658` | `6` | `1` | VERIFIED |
| Richmond VAMC | `2` | `4` | `0` | `0` | VERIFIED |
| Run Time Library | `30` | `124` | `7` | `2` | VERIFIED |
| Salt Lake OIFO | `5` | `23` | `4` | `0` | VERIFIED |
| Scheduling | `1,830` | `9,641` — derivation: the `caller_package` rows of `call-edges.csv` | `29` | `44` | VERIFIED |
| Screen Handler for Fileman | `20` | `114` | `2` | `1` | VERIFIED |
| Shift Handoff Tool | `19` | `74` | `7` | `1` | VERIFIED |
| Silver Sprint OIFO Applications | `6` | `17` | `4` | `1` | VERIFIED |
| Social Work | `1` | `8` | `3` | `0` | VERIFIED |
| Spinal Cord Dysfunction | `4` | `5` | `1` | `0` | VERIFIED |
| Suicide Hotline | `4` | `32` | `3` | `0` | VERIFIED |
| Surgery | `694` | `4,022` — derivation: the `caller_package` rows of `call-edges.csv` | `20` | `9` | VERIFIED |
| Survey Generator | `39` | `224` | `5` | `1` | VERIFIED |
| Text Integration Utility | `548` | `3,609` | `28` | `26` | VERIFIED |
| Toolkit | `288` | `1,306` | `12` | `60` | VERIFIED |
| Uncategorized | `702` | `2,083` | `38` | `4` | VERIFIED |
| Utilization Management Rollup | `39` | `179` | `7` | `1` | VERIFIED |
| Utilization Review | `38` | `325` | `3` | `1` | VERIFIED |
| VA Certified Components - DSSI | `66` | `296` | `13` | `5` | VERIFIED |
| VA FileMan | `861` | `3,486` — derivation: the `caller_package` rows of `call-edges.csv` | `7` | `168` | VERIFIED |
| VA Point of Service | `48` | `219` | `13` | `1` | VERIFIED |
| VBECS | `63` | `254` | `11` | `3` | VERIFIED |
| VDEF | `12` | `65` | `5` | `6` | VERIFIED |
| VPE Shell | `339` | `771` | `5` | `1` | VERIFIED |
| Vendor - Audiofax Inc | `1` | `11` | `3` | `0` | VERIFIED |
| Vendor - Document Storage Systems | `128` | `398` | `28` | `1` | VERIFIED |
| Vendor - ISI | `61` | `259` | `10` | `2` | VERIFIED |
| Vendor - Pioneer | `30` | `16` | `2` | `1` | VERIFIED |
| Veterans Data Integration and Federation | `1` | `4` | `2` | `0` | VERIFIED |
| Virtual Patient Record | `105` | `736` | `27` | `1` | VERIFIED |
| VistA Integration Adapter | `16` | `86` | `18` | `1` | VERIFIED |
| VistA Web | `1` | `1` | `1` | `0` | VERIFIED |
| VistALink | `18` | `110` | `6` | `6` | VERIFIED |
| VistALink Security | `7` | `69` | `4` | `2` | VERIFIED |
| Visual Impairment Service Team | `32` | `172` | `7` | `1` | VERIFIED |
| Voluntary Timekeeping | `1` | `9` | `3` | `0` | VERIFIED |
| WEBVRAM | `7` | `6` | `3` | `0` | VERIFIED |
| Washington VAMC | `2` | `10` | `2` | `0` | VERIFIED |
| Web Services Client | `19` | `104` | `4` | `16` | VERIFIED |
| West Palm Beach VAMC | `21` | `91` | `6` | `1` | VERIFIED |
| Womens Health | `128` | `800` | `12` | `5` | VERIFIED |
| Wounded Injured and Ill Warriors | `10` | `53` | `6` | `1` | VERIFIED |
| **All `175` packages** | `39,621` | `193,183` — derivation: the column total, which is the row count of `call-edges.csv` | — | — | VERIFIED |

Three facts about the table govern how it is read. `33` of the `175` packages are called by no other package and `86` by at most one, so a package's row states its own outbound reach far more often than its inbound one; the rollup counts a package's references to its own routines, so `Packages called` includes the package itself and a large routine count implies nothing about the inbound side; and an edge to a routine the export does not carry is counted in the caller's outbound edges while contributing no callee package, so `Packages called` bounds the distinct destinations and is not the edge count divided among them.

### 2.2 The five packages the blueprint leans on

The blueprint's own work sits in IFCAP and reaches FileMan and Kernel for its data and its session, so its dependency mapping is stated here in full: every direction between the five packages that the export shows, with a live citation for each. The arrow is a direction of reference, not of data flow: `IFCAP → Kernel` means an IFCAP routine references a Kernel routine, and the citation is the first place in the caller where that reference appears.

| Direction | Edges | Live citation | Tag |
|---|---:|---|---|
| IFCAP → VA FileMan | `3,721` — derivation: the rows of `call-edges.csv` whose `caller_package` and `callee_package` are these two | `Packages/IFCAP/Routines/PRCHPAT.m:24` — the PO lookup's `D ^DIC` | VERIFIED |
| Kernel → VA FileMan | `867` | `Packages/Kernel/Routines/XQ1V5.m:3` — a `D ^DIC` on file 19 | VERIFIED |
| Health Level Seven → Kernel | `395` | `Packages/Health Level Seven/Routines/HLEMEP.m:6` — `$$NOW^XLFDT` | VERIFIED |
| IFCAP → Kernel | `221` | `Packages/IFCAP/Routines/PRC203EN.m:4` — `$$PATCH^XPDUTL` on a patch check | VERIFIED |
| Health Level Seven → VA FileMan | `191` | `Packages/Health Level Seven/Routines/HLLM.m:4` — a `D ^DIK` | VERIFIED |
| VA FileMan → Kernel | `51` | `Packages/VA FileMan/Routines/DI14POST.m:5` — `$$OSNUM^ZTMGRSET` | VERIFIED |
| Kernel → Health Level Seven | `50` | `Packages/Kernel/Routines/XUMF04Q.m:9` — `$$PARAM^HLCS2` | VERIFIED |
| IFCAP → Health Level Seven | `29` | `Packages/IFCAP/Routines/PRCHJR01.m:7` — `$$STARTMSG^HLOPRS` | VERIFIED |
| Web Services Client → VA FileMan | `27` | `Packages/Web Services Client/Routines/XOBWUS1.m:9` — a `DO IX^DIC` | VERIFIED |
| Web Services Client → Kernel | `17` | `Packages/Web Services Client/Routines/XOBWLIB1.m:9` — `$$CJ^XLFSTR` | VERIFIED |
| Kernel → Web Services Client | `5` | `Packages/Kernel/Routines/XUEPCSU1.m:33` — `$$GETREST^XOBWLIB` | VERIFIED |

The directions the table omits are omissions of measurement, not of interest: among the `20` ordered pairs of distinct packages in this group, the `11` above are the only ones `call-edges.csv` holds a row for. `IFCAP → Web Services Client`, `VA FileMan → IFCAP`, `Health Level Seven → IFCAP` and every other pair not listed carry `0` edges, so the graph runs downward into VA FileMan and Kernel, which the other three reference and which reference each other and no one else.

IFCAP's `10,529` outbound edges divide into `4,885` to itself, `3,721` to VA FileMan, `221` to Kernel, `29` to Health Level Seven and `1,673` to everything else — `245` to the other eleven packages it references, and `1,428` whose callee package is empty because the export carries no file for it, so its `15` named destinations are those eleven, VA FileMan, Kernel, Health Level Seven and IFCAP itself. Its row is therefore the statement that a port of an IFCAP option replaces a body of code whose own package is by far its heaviest dependency: just under half of IFCAP's references stay inside IFCAP. Derivation: the `caller_package` and `callee_package` groups of `call-edges.csv` for IFCAP, whose parts sum to the `10,529`.

### 2.3 The `PRC` namespace is not the IFCAP directory

A routine's package is the directory it lives in, never the prefix of its name, and the `PRC` namespace is the case that makes the difference visible. `327` routine files whose names begin `PRC` live outside `Packages/IFCAP/Routines/`: `266` under `Packages/Accounts Receivable/Routines/` and `61` under `Packages/Equipment Turn-In Request/Routines/`.

An edge from such a routine belongs to the package that holds it. `Packages/Equipment Turn-In Request/Routines/PRCNTICM.m:1` declares the routine `PRCNTICM`, and its references are Equipment Turn-In Request's: `Packages/Equipment Turn-In Request/Routines/PRCNTICM.m:3` calls `CMR^PRCNCMR` inside the same package, and `Packages/Equipment Turn-In Request/Routines/PRCNTICM.m:5` calls `^DIC`, which is VA FileMan's. Read from `call-edges.csv`, those rows carry `caller_package` `Equipment Turn-In Request`, so they add to that package's outbound count and to `VA FileMan`'s inbound count, and none of them to IFCAP's.

The Registry in `Packages.csv` records the arrangement rather than contradicting it: the IFCAP row registers four prefixes, `!PRCA;!PRCN;PRC;PRX`, and marks the first two with `!`, which is the registry's own mark on a prefix another package owns — `!PRCA` for Accounts Receivable and `!PRCN` for Equipment Turn-In Request (`Packages.csv:971`). A dependent that selects IFCAP's options by their `PRC` prefix therefore selects options registered across four packages, which is the split artifact 04 records in its own section 1 and does not repeat here.

## 3 Global roots read and written

The second dimension is the global: which roots the M code touches, from which packages, and whether it writes them. No committed CSV holds this dimension — `call-edges.csv` is routine to routine and `packages.csv` records a registry, not a data access — so the census is taken here, once, by the rule below, and every figure in section 3.3 derives from that single pass over the `39,621` routine files.

### 3.1 The rule, stated so that it can be re-applied

Two patterns decide a row, and both are applied to a line after two removals: every character inside a double-quoted string is dropped, and a `;` outside a string ends the line, so a root named in a message or in a trailing comment is not a reference. This is the same cleaning `measure_callgraph.py` applies to the edge table, and it is applied here so that the two dimensions agree about what the source says.

A **reference** to root `^NAME` is the token `^NAME(` at a position where the character before the caret is not a letter, a digit, `%` or `$`. The subscript parenthesis is required because application data is reached through one: `$D(^PRC(411,0))`, `$O(^DPT(DFN,.372,Z,0))` and `S ^XTMP("PRC229",0)=` all qualify, and so does `X ^%ZOSF("RSEL")`, which executes the code stored in the global. The exclusion of a preceding letter, digit, `%` or `$` is what keeps a routine reference out: `EN3^PRCHPAT(`, `$$NOW^XLFDT(` and `$$^%DTC(` name routines, not globals, and `D ^DIK` names a routine with no subscript at all.

A **write** to root `^NAME` is a `SET`, `S`, `KILL`, `K`, `MERGE` or `M` keyword at a command position, followed by whitespace, then by a reference to that root in the keyword's first argument and before any `=`: `S $P(^PRC(442,PRCAPO,0),U,2)=24`, `K ^TMP($J)`, `S ^XMB(3.9,XMZ,2,PRCE,0)=PRCCT` and `M ^SC("AHST1")=^SC("AHST")` all qualify, while `S X=$P(^PRC(0),U,1)` and `K LEXLIST D DESC^%ZTLOAD(` do not, because the first sets a local from a global and the second kills a local and calls a routine whose name ends in the root's letters. A **reader** is a routine that references the root and does not write it, so the two columns partition the referencing routines by construction.

### 3.2 The pass that produced section 3.3

One program applies both patterns to every routine file once. It is stated here in full so that a reader can run it against the same checkout and obtain the same table; it reads `Packages/` and writes nothing.

```python
import collections, pathlib, re
REF = re.compile(r"(?<![A-Za-z0-9%$])\^([A-Za-z%][A-Za-z0-9%]*)\(")
WRITE = re.compile(r"(?:^|[^A-Za-z0-9%$])(?:S|SET|K|KILL|M|MERGE)(?::[^ \t]*)?[ \t]+[^ \t;=]*?\^([A-Za-z%][A-Za-z0-9%]*)\(")
refs, writes, packages = collections.Counter(), collections.Counter(), collections.defaultdict(set)
for path in pathlib.Path("Packages").glob("*/Routines/*.m"):
    lines = [re.sub(r'"[^"]*"', "", line).split(";")[0] for line in path.read_text(errors="replace").split("\n")]
    roots = {match.group(1) for line in lines for match in REF.finditer(line)}
    written = {match.group(1) for line in lines for match in WRITE.finditer(line)}
    for root in roots:
        refs[root] += 1
        packages[root].add(path.parts[1])
    for root in written & roots:
        writes[root] += 1
def line(root):
    return "^%-8s refs %6d writers %6d readers %6d packages %3d" % (
        root, refs[root], writes[root], refs[root] - writes[root], len(packages[root]))
print("roots %d, routine-to-root references %d, routine files %d" % (
    len(refs), sum(refs.values()), 39621))
for root in sorted(refs, key=lambda name: (-refs[name], name))[:20]:
    print(line(root))
for root in ("%ZIS", "XTV", "XUTL"):
    print(line(root))
```

Its output is the table below, root for root:

```text
roots 624, routine-to-root references 78481, routine files 39621
^TMP      refs  12106 writers  10114 readers   1992 packages 147
^DD       refs   4827 writers    297 readers   4530 packages 127
^DIC      refs   4484 writers    249 readers   4235 packages 136
^DPT      refs   3676 writers    225 readers   3451 packages 104
^VA       refs   2848 writers     96 readers   2752 packages 117
^UTILITY  refs   2325 writers   1800 readers    525 packages 120
^%ZOSF    refs   2012 writers     20 readers   1992 packages 120
^XTMP     refs   1881 writers   1448 readers    433 packages  92
^PS       refs   1566 writers    432 readers   1134 packages  35
^SC       refs   1459 writers     76 readers   1383 packages  69
^IBE      refs   1323 writers    172 readers   1151 packages  17
^LAB      refs   1150 writers     96 readers   1054 packages  36
^PRC      refs   1135 writers    246 readers    889 packages  17
^ORD      refs   1066 writers    185 readers    881 packages  65
^DISV     refs   1048 writers    972 readers     76 packages  48
^DG       refs   1047 writers     56 readers    991 packages  52
^XUSEC    refs   1037 writers     15 readers   1022 packages  82
^PSDRUG   refs    942 writers     74 readers    868 packages  33
^XMB      refs    894 writers    252 readers    642 packages  84
^DGCR     refs    879 writers    140 readers    739 packages  12
^%ZIS     refs    474 writers     26 readers    448 packages  48
^XTV      refs    267 writers     30 readers    237 packages  38
^XUTL     refs    190 writers    123 readers     67 packages  20
```

### 3.3 The roots, their packages and their split

The table covers the twenty roots with the most referencing routines and then the three further roots `^%ZIS`, `^XTV` and `^XUTL`, which the blueprint names and the export places below the twenty. The package column gives the count of packages that reference the root and the three that do so from the most routines, with each package's routine count in parentheses, so a root's ownership is stated as well as its size. Every writer and reader citation is a routine the census classed that way, taken from the first package in name order that supplies one, and each was opened and read line by line before it was written down; a different routine would serve as well, and the two columns exist to show that the classification is decidable from a single line. One example was replaced for exactly that reason: the first routine the rule classed as a `^DG` writer sets a local array subscripted by the root rather than a node of it, which is the error section 3.4 records, and the row cites a routine that sets a node instead.

| Root | Referencing routines | Packages referencing it | Writers | Readers | A writer, cited | A reader, cited | Tag |
|---|---:|---|---:|---:|---|---|---|
| `^TMP` | `12,106` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `147` (Integrated Billing `838`, Order Entry Results Reporting `837`, Scheduling `592`) | `10,114` | `1,992` | `Packages/IFCAP/Routines/PRC4INS2.m:10` — `K ^TMP($J,"PRC4INS2")` | `Packages/IFCAP/Routines/PRCFARRD.m:5` — `$D(^TMP("PRCFARR",$J))` | VERIFIED |
| `^DD` | `4,827` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `127` (Registration `534`, VA FileMan `411`, Integrated Billing `373`) | `297` | `4,530` | `Packages/IFCAP/Routines/PRC5A.m:9` — `K ^DD(420.01,2,9.01)` | `Packages/IFCAP/Routines/PRCSREC2.m:39` — `$P(^DD(410,60,0),"^",2)` | VERIFIED |
| `^DIC` | `4,484` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `136` (Registration `469`, Integrated Billing `460`, Scheduling `337`) | `249` | `4,235` | `Packages/IFCAP/Routines/PRXAINI2.m:14` — `S $P(^DIC(9.2,DA,10,0),U,3,4)=` | `Packages/IFCAP/Routines/PRC0B2.m:51` — `$O(^DIC(9.4,"B",PRCA,""))` | VERIFIED |
| `^DPT` | `3,676` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `104` (Registration `672`, Scheduling `428`, Integrated Billing `385`) | `225` | `3,451` | `Packages/Albany OIFO/Routines/A1CKC.m:181` — `K ^DPT("AEL",DA,+X)` | `Packages/IFCAP/Routines/PRCHAM1.m:37` — `$D(^DPT(PRCHO,0))` | VERIFIED |
| `^VA` | `2,848` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `117` (Kernel `234`, Scheduling `176`, Lab Service `171`) | `96` | `2,752` | `Packages/IFCAP/Routines/PRCSUT41.m:19` — `K ^VA(200,XDA,400)` | `Packages/IFCAP/Routines/PRC5129.m:61` — `$O(^VA(200,PRCI))` | VERIFIED |
| `^UTILITY` | `2,325` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `120` (Registration `253`, VA FileMan `158`, Medicine `132`) | `1,800` | `525` | `Packages/IFCAP/Routines/PRCE58P0.m:24` — `K ^UTILITY($J)` | `Packages/IFCAP/Routines/PRCBTCP.m:4` — `$D(^UTILITY($J,1))` | VERIFIED |
| `^%ZOSF` | `2,012` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `120` (Automated Medical Information Exchange `257`, Kernel `176`, Automated Lab Instruments `154`) | `20` | `1,992` | `Packages/Fee Basis/Routines/FBMRASVR.m:4` — `S @^%ZOSF("TRAP")` | `Packages/IFCAP/Routines/PRC4ICST.m:15` — `X ^%ZOSF("UCI")` | VERIFIED |
| `^XTMP` | `1,881` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `92` (Registration `137`, Outpatient Pharmacy `129`, Scheduling `120`) | `1,448` | `433` | `Packages/IFCAP/Routines/PRC229.m:24` — `S ^XTMP("PRC229",0)=` | `Packages/A4AR Registration/Routines/A4ARIG0.m:5` — `$G(^XTMP("A4ARIG",$J,"BILL",0))` | VERIFIED |
| `^PS` | `1,566` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `35` (Outpatient Pharmacy `575`, Inpatient Medications `466`, Pharmacy Data Management `263`) | `432` | `1,134` | `Packages/CMOP/Routines/PSX41PST.m:53` — `K ^PS(52.5,INDX,SDT,DFN,REC)` | `Packages/Albany OIFO/Routines/A1A1EXT.m:105` — `$G(^PS(59.7,1,49.99))` | VERIFIED |
| `^SC` | `1,459` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `69` (Scheduling `534`, Order Entry Results Reporting `99`, Radiology Nuclear Medicine `58`) | `76` | `1,383` | `Packages/Consult Request Tracking/Routines/GMRC3P52.m:110` — `M ^SC("AHST1")=^SC("AHST")` | `Packages/Accounts Receivable/Routines/RCXVDC4.m:60` — `$G(^SC(RCXVP1,0))` | VERIFIED |
| `^IBE` | `1,323` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `17` (Integrated Billing `1,029`, Automated Information Collection System `239`, Accounts Receivable `11`) | `172` | `1,151` | `Packages/Automated Information Collection System/Routines/IBD3KPT.m:27` — `S ^IBE(357.6,IBDIFN,17)=` | `Packages/Accounts Receivable/Routines/PRCA280.m:26` — `$P(^IBE(350.1,IBAT,0),"^")` | VERIFIED |
| `^LAB` | `1,150` | `36` (Lab Service `728`, Automated Lab Instruments `267`, Order Entry Results Reporting `35`) | `96` | `1,054` | `Packages/Automated Lab Instruments/Routines/LAPOS.m:6` — `K ^LAB(62.06,"AD")` | `Packages/Automated Lab Instruments/Routines/LA1103.m:5` — `$O(^LAB(62.4,0))` | VERIFIED |
| `^PRC` | `1,135` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `17` (IFCAP `960`, Prosthetics `103`, Drug Accountability `24`) | `246` | `889` | `Packages/IFCAP/Routines/PRC5192P.m:14` — `K ^PRC(442,"C",PRCDA,PRCDB)` | `Packages/IFCAP/Routines/PRC0C.m:72` — `$G(^PRC(420,+A,1,+C,4,B,2))` | VERIFIED |
| `^ORD` | `1,066` | `65` (Order Entry Results Reporting `459`, Consult Request Tracking `53`, Kernel `52`) | `185` | `881` | `Packages/IFCAP/Routines/PRCPONI3.m:19` — `S $P(^ORD(101,DA,0),U,12)=%` | `Packages/IFCAP/Routines/PRXAINI3.m:10` — `$D(^ORD(100.99))` | VERIFIED |
| `^DISV` | `1,048` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `48` (IFCAP `202`, Integrated Billing `186`, Registration `168`) | `972` | `76` | `Packages/IFCAP/Routines/PRCHT1.m:26` — `S ^DISV(DUZ,"DIE",DLB)=X` | `Packages/IFCAP/Routines/PRCPEAD2.m:10` — `$G(^DISV(DUZ,"^PRCP(445.2,"))` | VERIFIED |
| `^DG` | `1,047` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `52` (Registration `434`, Scheduling `156`, Integrated Billing `92`) | `56` | `991` | `Packages/Registration/Routines/DGV53PT1.m:23` — `S $P(^DG(43,1,"PCL",0),U,3,4)=` | `Packages/Accounts Receivable/Routines/PRCAMDA1.m:50` — `$P(^DG(40.8,PRCADIV,0),U,1)` | VERIFIED |
| `^XUSEC` | `1,037` — derivation: the section 3.1 census rule applied to every routine file, counted per root | `82` (Outpatient Pharmacy `126`, Controlled Substances `85`, Kernel `68`) | `15` | `1,022` | `Packages/Kernel/Routines/XQ12.m:138` — `S $P(^XUSEC(19,XQLTL,0),U,5)=%` | `Packages/IFCAP/Routines/PRC5129.m:44` — `$D(^XUSEC("PRCPW MGRKEY",PRCI))` | VERIFIED |
| `^PSDRUG` | `942` | `33` (Outpatient Pharmacy `240`, Pharmacy Data Management `159`, Controlled Substances `143`) | `74` | `868` | `Packages/Auto Replenishment Ward Stock/Routines/PSGWADE1.m:28` — `S ^PSDRUG(PSGWDR,"PSG")=` | `Packages/Accounts Receivable/Routines/RCDMCR4B.m:185` — `$G(^PSDRUG(RXNAM,0))` | VERIFIED |
| `^XMB` | `894` | `84` (MailMan `181`, Integrated Billing `71`, Kernel `50`) | `252` | `642` | `Packages/IFCAP/Routines/PRC5B4.m:60` — `S ^XMB(3.9,XMZ,2,PRCE,0)=PRCCT` | `Packages/IFCAP/Routines/PRC4ICST.m:14` — `$G(^XMB("NAME"))` | VERIFIED |
| `^DGCR` | `879` | `12` (Integrated Billing `811`, Accounts Receivable `44`, Uncategorized `5`) | `140` | `739` | `Packages/Integrated Billing/Routines/IB20IN.m:88` — `K ^DGCR(399.1,"OCC")` | `Packages/Accounts Receivable/Routines/PRCAAPR.m:62` — `$G(^DGCR(399,RCBILL,0))` | VERIFIED |
| `^%ZIS` | `474` | `48` (Kernel `143`, Uncategorized `57`, VA FileMan `33`) | `26` | `448` | `Packages/Kernel/Routines/XU8P546.m:36` — `K ^%ZIS(1,"AHG")` | `Packages/IFCAP/Routines/PRCHQUE.m:114` — `$D(^%ZIS(1,"B",X))` | VERIFIED |
| `^XTV` | `267` | `38` (Kernel `103`, Order Entry Results Reporting `42`, Toolkit `36`) | `30` | `237` | `Packages/Imaging/Routines/MAGSPID.m:62` — `S $P(^XTV(8989.3,1,"SID"),U,1)=1` | `Packages/IFCAP/Routines/PRCFVEX.m:8` — `$G(^XTV(8989.3,1,"XUS"))` | VERIFIED |
| `^XUTL` | `190` | `20` (Kernel `112`, Order Entry Results Reporting `26`, List Manager `7`) | `123` | `67` | `Packages/Engineering/Routines/ENEQLT.m:31` — `K ^XUTL("ENLT",ENDATE("I"))` | `Packages/Capacity Management/Routines/KMPRBD01.m:39` — `$D(^XUTL("XQ",JOB))` | VERIFIED |

Four properties of the table are worth stating, because they are what a dependency map is read for. The scratch roots dominate the code: `^TMP`, `^UTILITY`, `^XTMP` and `^DISV` together hold `17,360` references, and each is a root a routine writes far more often than it only reads, which is what scratch storage looks like in a census. The dictionary and index roots are the reverse: `^DD` is read by `4,530` routines and written by `297`, and `^DIC` by `4,235` and `249`, so the two roots that describe the database are overwhelmingly read. IFCAP's own global, `^PRC`, is reached by `1,135` routines in `17` packages, and `960` of those routines are IFCAP's own — the dependency the ported option exercises. And `^TMP` is written by `10,114` routines, more than any other root, which is why a port that must not write a global has to replace that scratch storage rather than reproduce it, as the ported option already does by construction (`rust/ifcap-po-inquiry/SPEC.md:1266`). Derivation: the referencing-routine, writer and reader columns of section 3.3.

### 3.4 What the split does not see, and what it is not

Four limits bound the census, and each is a limit of a textual rule rather than of the checkout. A naked reference — `S ^(3)="X"`, which writes into the root the routine last named — carries no root in its text, so a routine that writes only that way is counted as a reader or not at all. A write performed by an engine rather than by a set — `D FILE^DIE`, `D ^DIE`, `D ^DIK`, `D ^DIEZ`, `UPDATE^DIE` — sets nodes under the file's global without naming the root at the set, so a package that edits a file only through FileMan shows writers for the file's root only where its code also sets a node directly. A `SET` whose postconditional carries an `=` before the root (`S:X=1 ^PRC(1)=2`) is not matched, so the writer column understates. And the rule can overstate: a set whose target is a local array subscripted by the root — `S RCVAUTD(^DG(40.8,"ADV",Y))=VAUTD(Y)` at `Packages/Accounts Receivable/Routines/RCDPEFA2.m:18` — writes the local and reads the root, and the rule counts it as a write. The writer counts are therefore approximate in both directions, which is why no figure in section 3.3 is used to decide what any routine does; the per-row citations are what carry the classification, and each of the `46` of them was read.

The classification is also about the M code and nothing else. This run writes no global: the census opens `Packages/` read-only, the ported option reads the store through `rust/ifcap-po-inquiry/src/store.rs` and has no write path (`rust/ifcap-po-inquiry/SPEC.md:1266`), and no figure in section 3.3 is a statement about what this work does with a database (CC-3). The `Writers` column classifies the routines a port would replace; it does not describe the port.

## 4 The call closure of every IFCAP option entry point

An option's closure is what a port of it would have to reach. It is measured, not assumed: `measure_callgraph.py` reads the option register once, resolves each option's entry point, and walks the whole-export adjacency from that entry point's root routine to depth `3` (`blueprint/tools/understand/measure_callgraph.py:41`). The population is every IFCAP-namespace option whose entry point resolves to a routine: an option is a `^DIC(19,<ien>,0)` record whose first piece begins `PRC`, its entry point is the `^DIC(19,<ien>,25)` value or the `^DIC(19,<ien>,20)` entry action where field 25 is empty, and an option that names no routine gets no row rather than a padded one (`blueprint/tools/understand/measure_callgraph.py:49`).

### 4.1 What a closure row holds

| Column | Meaning | Example, from `EN3^PRCHRPT` | Tag |
|---|---|---|---|
| `option_ien`, `option_name`, `option_type` | the register record the row was walked for | `1901`, `PRCH DISPLAY PO`, `R` | VERIFIED |
| `entry_point` | the value the register resolves to, `TAG^ROUTINE` or a bare routine name | `EN3^PRCHRPT` | VERIFIED |
| `root_routine` | the routine half of that entry point, and the node the walk starts at | `PRCHRPT` | VERIFIED |
| `root_exists` | `yes` when the export carries a file for the root routine | `yes` | VERIFIED |
| `depth_limit` | the cap the walk was bounded at, `3` on every row of the file | `3` | VERIFIED |
| `routine_count` | the routines reached, the root included, with a node the export does not carry counted as one | `207` | VERIFIED |
| `line_count` | the lines of M those routines hold together, a missing routine adding `0` | `21,534` | VERIFIED |
| `missing_routine_count` | the nodes in the closure the export carries no file for | `6` | VERIFIED |
| `max_depth` | the deepest level reached, which is below the cap when a closure is exhausted first | `3` | VERIFIED |
| `frontier_at_limit` | the nodes discovered exactly at the cap, so `0` states exhaustion rather than absence | `118` | VERIFIED |

### 4.2 The coverage of the table, proved against both CSVs

The table in section 4.3 has one row per **distinct entry point**, which is the unit the two CSVs agree on. `options.csv` holds `1,035` option rows and `670` distinct entry points among them; `closures.csv` holds `840` rows and the same `670` distinct entry points, because `195` of the options name no routine and get no row, and the remaining `840` fold onto `670` entry points — `610` of which serve exactly one option, the largest serving `22`.

| Check | Command | Result | Tag |
|---|---|---|---|
| The two entry-point sets are equal | `python3 -B -c "import csv; o={r['entry_point'] for r in csv.DictReader(open('blueprint/understand/data/options.csv')) if r['entry_point']}; c={r['entry_point'] for r in csv.DictReader(open('blueprint/understand/data/closures.csv')) if r['entry_point']}; print(len(o), len(c), o == c, len(o - c), len(c - o))"` | `670 670 True 0 0` | VERIFIED |
| Data rows in each file | `wc -l blueprint/understand/data/options.csv blueprint/understand/data/closures.csv` | `1036` and `841`, one header line each — derivation: `wc -l` over each committed file, one of its lines the header | VERIFIED |
| Rows by option type in `closures.csv` | the `option_type` column counted per value | `R` `619`, `A` `154`, `M` `55`, `P` `6`, `S` `6`, totalling `840` | VERIFIED |
| Options that name no entry point | the `entry_point` column of `options.csv`, counted where empty | `195`, of every type: option `4628` is the one type A option among them, which is why the type A count above is `154` of the `155` in `options.csv` | VERIFIED |
| Entry points whose root the export does not carry | the `root_exists` column, counted where `no` | `6` rows over `5` routines: `PRC`, `PRCMDOC`, `PRCMRD`, `PRCMTR` and `RC` | VERIFIED |
| Entry points that reach nothing | the `max_depth` column, counted where `0` | `9` rows: the `6` above, plus `DEL2237^PRCHRPT3`, `PRCPUEMS` and `ZERO^PRCHCD0`, whose roots make no reference the closure grammar records | VERIFIED |

The `670` on each side is the checker's rule as well: `check_docs.py` check 6 compares the same two sets and reports `entry points match: 670 in options.csv and 670 in closures.csv`, so this table's row count and the CSVs' coverage cannot drift apart without the check failing.

### 4.3 Every entry point, with its closure

One row per distinct entry point, in entry-point order. The `Routines`, `Lines of M` and `Max depth` cells are the closure's own columns, taken unchanged from `closures.csv`. The `Direct callees` cell lists the root routine's direct callees in the order their first reference appears on the root's lines — the order a reader meets them in the source, not the sorted order the walk itself follows — up to five of them with the total in parentheses. Two grammars meet in that cell: the walk behind the counts reads a reference in a command position with its argument list, while the callee list comes from `call-edges.csv`, whose rule rejects a parenthesised successor, so the two agree on most edges and not on all and the column is a reading aid rather than a decomposition of the count beside it. A row whose entry point serves several options lists every IEN it serves: the `840` option rows that resolve an entry point are all present here, folded onto the `670` rows that share their closures, and the two files agree on which option enters which entry point for all `840`.

| Entry point | Option IENs | Root routine | Routines | Lines of M | Max depth | Direct callees in first-call order | Tag |
|---|---|---|---|---|---|---|---|
| `ACSCP^PRCSED` | 1890 | PRCSED | `166` | `17,848` | 3 | PRCSUT, DIE, PRCSUT3, PRCSUT1, PRCSCK +3 more (`8`) | VERIFIED |
| `AC^PRCPSSQA` | 11964 | PRCPSSQA | `110` | `12,545` | 3 | PRCPUREP, PRCFSITE, DIC, DIK, DIE (`5`) | VERIFIED |
| `ADDEDIT^RCXFMSUR` | 10754 | RCXFMSUR | `187` | `22,711` | 3 | IBRFN, RCXFMSUF, DIE, VADPT, DGMTUB +5 more (`10`) | VERIFIED |
| `ADDNEW^PRCPENLM` | 9481 | PRCPENLM | `153` | `15,611` | 3 | PRCPUSEL, PRCPUINV, PRCPUX1, PRCPENL1, PRCPENE1 +5 more (`10`) | VERIFIED |
| `ADD^PRCBCC` | 4390 | PRCBCC | `142` | `14,821` | 3 | DIC, PRCFYN, PRCFQ, PRCBSA, DIE +1 more (`6`) | VERIFIED |
| `ADD^PRCBSA` | 9486 | PRCBSA | `139` | `14,565` | 3 | DIC, PRCFYN, PRCFQ, DIE, DIP (`5`) | VERIFIED |
| `ADD^PRCFALOG` | 4327 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `ALLCP^PRCSP1` | 7568 | PRCSP1 | `191` | `18,604` | 3 | PRCSUT, PRCSDIC, PRCFYN, PRCSP1B, %ZTLOAD +6 more (`11`) | VERIFIED |
| `ANTN^PRCSUT2` | 1781 | PRCSUT2 | `222` | `22,738` | 3 | PRCSUT, PRCSDIC, PRCSUT3, PRCEN, DIC +15 more (`20`) | VERIFIED |
| `AOCANPC^PRCHPCAR` | 13594 | PRCHPCAR | `278` | `29,302` | 3 | DIR, PRCHE, PRCHEA, PRCHMA, PRCHEB +4 more (`9`) | VERIFIED |
| `BATCH^PRCFALOG` | 4297 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `BKGND^PRCHQ10` | 10313 | PRCHQ10 | `222` | `26,048` | 3 | DIC, DIR, DIP, %DTC, DICN +4 more (`9`) | VERIFIED |
| `CANC^RCDMC90U` | 10639 | RCDMC90U | `209` | `24,610` | 3 | XMD, %DTC, DIR, DIP, DIC (`5`) | VERIFIED |
| `CANDEL^PRCHRP3` | 10243 | PRCHRP3 | `236` | `26,198` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `CANDO^PRCHPCAR` | 10273 | PRCHPCAR | `278` | `29,302` | 3 | DIR, PRCHE, PRCHEA, PRCHMA, PRCHEB +4 more (`9`) | VERIFIED |
| `CANPC^PRCHPCAR` | 10272 | PRCHPCAR | `278` | `29,302` | 3 | DIR, PRCHE, PRCHEA, PRCHMA, PRCHEB +4 more (`9`) | VERIFIED |
| `CAN^PRCHRP3` | 10237 | PRCHRP3 | `236` | `26,198` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `CASECART^PRCPCED0` | 9447 | PRCPCED0 | `127` | `13,607` | 3 | PRCPUSEL, DIE, DIC, %ZIS, PRCPUX1 +1 more (`6`) | VERIFIED |
| `CCS^PRCFALOG` | 1872 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `CCT^PRCSP1C` | 1795 | PRCSP1C | `77` | `7,852` | 3 | %ZIS, %ZTLOAD, PRCSUT, %DT, %DTC +1 more (`6`) | VERIFIED |
| `CERT^PRCFDCI1` | 4437 | PRCFDCI1 | `149` | `14,912` | 3 | PRCFDE, PRCFSITE, DIC, PRCFDSOD, PRCFDE2 +4 more (`9`) | VERIFIED |
| `CHANGE^PRCFARRA` | 4418 | PRCFARRA | `188` | `19,718` | 3 | PRCFSITE, PRCFYN, PRCFACR, PRCFQ, DIC +5 more (`10`) | VERIFIED |
| `CHK^PRCGF424` | 13684 | PRCGF424 | `27` | `3,034` | 3 | %DTC, XLFDT, DIK (`3`) | VERIFIED |
| `CLEAR^PRCFALCK` | 4380, 4413 | PRCFALCK | `73` | `7,772` | 3 | %DTC, %DT, DIC, PRCFQ, PRCFYN (`5`) | VERIFIED |
| `CLEAR^PRCSREC1` | 9558 | PRCSREC1 | `205` | `23,359` | 3 | %DT, XMD, DIP, PRCSUT, %ZIS +6 more (`11`) | VERIFIED |
| `CLOSE^PRCEFIS` | 7564 | PRCEFIS | `106` | `10,934` | 3 | DIR, PRCFQ, PRCH58, PRCHSTAT, PRCFSITE (`5`) | VERIFIED |
| `CLRSTMTQ^RCCPCPS` | 15112 | RCCPCPS | `294` | `35,287` | 3 | DIQ, DICRW, PRCAGU, %DT, %DTC +17 more (`22`) | VERIFIED |
| `CMR^PRCNDISP` | 9977 | PRCNDISP | `86` | `10,352` | 3 | PRCNCMR, DIC, PRCNPRNT (`3`) | VERIFIED |
| `CMR^PRCNRPT` | 9960 | PRCNRPT | `67` | `6,440` | 3 | DIP (`1`) | VERIFIED |
| `CMR^PRCNSTAT` | 9956 | PRCNSTAT | `67` | `6,447` | 3 | DIP (`1`) | VERIFIED |
| `COMMIT^PRCBBUL` | 9518 | PRCBBUL | `156` | `18,668` | 3 | %DT, %DTC, XMD, %RCR, PRCSUT +4 more (`9`) | VERIFIED |
| `COM^PRCTBAR` | 5608 | PRCTBAR | `86` | `9,006` | 3 | DIC, %ZIS, PRCTMES1, PRCTLAB, %ZISC +1 more (`6`) | VERIFIED |
| `CON^PRCNOTHR` | 9970 | PRCNOTHR | `135` | `15,694` | 3 | DIC, PRCNPRNT, DICN, DIWE, PRCNUTL +2 more (`7`) | VERIFIED |
| `CPB^PRCSP1A` | 1783 | PRCSP1A | `177` | `18,194` | 3 | PRCSUT, DICN, %ZISC, %ZTLOAD, %DT +10 more (`15`) | VERIFIED |
| `CPT^PRCSP1A1` | 1787 | PRCSP1A1 | `139` | `14,575` | 3 | %ZIS, DICN, %ZISC, PRCSUT, DIP +1 more (`6`) | VERIFIED |
| `CTR^PRCSP1A` | 1784 | PRCSP1A | `177` | `18,194` | 3 | PRCSUT, DICN, %ZISC, %ZTLOAD, %DT +10 more (`15`) | VERIFIED |
| `CT^PRCSEA` | 1779 | PRCSEA | `194` | `21,717` | 3 | PRCSDIC, PRCSEB, PRCSUT3, DIC, DIE +8 more (`13`) | VERIFIED |
| `DATA^PRCTUTL` | 5616 | PRCTUTL | `126` | `13,871` | 3 | DIC, DIE, DIM, DIQ (`4`) | VERIFIED |
| `DCS^PRCFALOG` | 4321 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `DEA^PRCB1A2` | 4379 | PRCB1A2 | `87` | `9,834` | 3 | PRCFSITE, PRC0B1, PRCB1A (`3`) | VERIFIED |
| `DEA^PRCBCC` | 4369 | PRCBCC | `142` | `14,821` | 3 | DIC, PRCFYN, PRCFQ, PRCBSA, DIE +1 more (`6`) | VERIFIED |
| `DEA^PRCBSA` | 9487 | PRCBSA | `139` | `14,565` | 3 | DIC, PRCFYN, PRCFQ, DIE, DIP (`5`) | VERIFIED |
| `DECREASE^RCBEADJ` | 3653 | RCBEADJ | `227` | `28,811` | 3 | RCBEUBIL, RCBDBBAL, RCBEUTR1, RCTCSPD5, %DT +7 more (`12`) | VERIFIED |
| `DEL2237^PRCHRPT3` | 1900 | PRCHRPT3 | `1` | `53` | 0 | none | VERIFIED |
| `DELETE^PRCFALOG` | 4328 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `DELETE^PRCFARRA` | 4417 | PRCFARRA | `188` | `19,718` | 3 | PRCFSITE, PRCFYN, PRCFACR, PRCFQ, DIC +5 more (`10`) | VERIFIED |
| `DEL^PRCSRIE1` | 1892 | PRCSRIE1 | `167` | `19,214` | 3 | PRCOSS3, DIC, XPAR, DIE, DICN +4 more (`9`) | VERIFIED |
| `DE^PRCFDE` | 5632 | PRCFDE | `182` | `18,191` | 3 | PRCFSITE, DIC, PRCFQ, PRCFYN, DIK +6 more (`11`) | VERIFIED |
| `DIE` | 5623 | DIE | `126` | `13,579` | 3 | DILIBF, DIKC1, DIKCU, DIE17, DIALOGZ +13 more (`18`) | VERIFIED |
| `DIP` | 5611 | DIP | `155` | `15,427` | 3 | DICRW, DIEFU, DII, DIALOG, DIP1 +7 more (`12`) | VERIFIED |
| `DISTPT^PRCPRCOM` | 9383 | PRCPRCOM | `87` | `8,011` | 3 | PRCPUSEL, PRCPUX1, DIP, PRCPUDPT (`4`) | VERIFIED |
| `DOPC^PRCHCNV` | 10244 | PRCHCNV | `173` | `18,887` | 3 | PRCFSITE, DIC, PRCHUTL, %RCR, DIE +2 more (`7`) | VERIFIED |
| `DQ^PRCPXALL` | 7539 | PRCPXALL | `21` | `1,681` | 3 | %DTC, PRCPXDIS, PRCPXREC, PRCPXTRA, PRCPXUSE +1 more (`6`) | VERIFIED |
| `DT^PRCSEA` | 1780 | PRCSEA | `194` | `21,717` | 3 | PRCSDIC, PRCSEB, PRCSUT3, DIC, DIE +8 more (`13`) | VERIFIED |
| `E10^PRCFAC3` | 1840, 4432 | PRCFAC3 | `178` | `19,057` | 3 | PRCFQ, PRCFSITE, DIC, PRCFAC31, %RCR +4 more (`9`) | VERIFIED |
| `ECS^PRCFALOG` | 1873 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `EDIT^PRCFDE1` | 4439 | PRCFDE1 | `165` | `16,463` | 3 | %DT, DIE, PRCFDCIP, PRCFYN, PRCFDCI +7 more (`12`) | VERIFIED |
| `EDIT^PRCPUCC` | 9439 | PRCPUCC | `115` | `12,687` | 3 | DIC, DIE, PRCPUSEL, %DT, PRCPUX1 (`5`) | VERIFIED |
| `EDIT^PRCSRIE1` | 1865 | PRCSRIE1 | `167` | `19,214` | 3 | PRCOSS3, DIC, XPAR, DIE, DICN +4 more (`9`) | VERIFIED |
| `EDIT^RCRJRBDE` | 9620 | RCRJRBDE | `161` | `20,182` | 3 | DIR, RCRJR, RCRJRBDR, DIC, DIE (`5`) | VERIFIED |
| `EDRS^PRCSEA` | 1774 | PRCSEA | `194` | `21,717` | 3 | PRCSDIC, PRCSEB, PRCSUT3, DIC, DIE +8 more (`13`) | VERIFIED |
| `EDTD^PRCSEB0` | 1776 | PRCSEB0 | `226` | `23,860` | 3 | PRCSDIC, DIE, PRCSEB, XPAR, DIC +5 more (`10`) | VERIFIED |
| `ED^PRCEN` | 7560 | PRCEN | `210` | `21,483` | 3 | PRCSUT, DIC, PRCSUT3, DIE, PRCSEB +5 more (`10`) | VERIFIED |
| `ED^PRCSEA1` | 9552 | PRCSEA1 | `165` | `17,517` | 3 | PRCSDIC, PRCSUT3, DIE, PRCSEB, DIR +1 more (`6`) | VERIFIED |
| `EKCS^PRCFALOG` | 4323 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `EN0^PRCB2B` | 9651 | PRCB2B | `95` | `9,876` | 3 | PRCSUT, PRC0C, PRC0D, DIP (`4`) | VERIFIED |
| `EN0^PRCHEA1` | 4311 | PRCHEA1 | `140` | `17,197` | 3 | DIC, PRCFYN, DIE, XPAR, %DTC (`5`) | VERIFIED |
| `EN0^PRCHEB` | 4318 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN10^PRCHE` | 1807 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN11^PRCAREPT` | 11111 | PRCAREPT | `138` | `14,325` | 3 | DICN, DIP, PRCAQUE, PRCAPTR, DIR +1 more (`6`) | VERIFIED |
| `EN11^PRCHE` | 1871 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN12^PRCHE` | 1897 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN14^PRCHE` | 1928, 10235, 10242 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN15^PRCHE` | 4314 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN1^PRCB1A3` | 12699 | PRCB1A3 | `95` | `9,176` | 3 | PRCPUREP, DIP, %DT, %DTC, %ZIS +2 more (`7`) | VERIFIED |
| `EN1^PRCB1C` | 9522 | PRCB1C | `105` | `11,022` | 3 | PRC0B2, PRC0C, PRC0D, PRC0B1, PRC0F (`5`) | VERIFIED |
| `EN1^PRCBE` | 4351 | PRCBE | `124` | `13,687` | 3 | PRCFYN, PRCFSITE, DIC, DIE, DIK +1 more (`6`) | VERIFIED |
| `EN1^PRCBP` | 4347 | PRCBP | `126` | `12,214` | 3 | PRCFSITE, DIP, DIC, %ZIS, %ZISC +2 more (`7`) | VERIFIED |
| `EN1^PRCBP1` | 4391 | PRCBP1 | `78` | `7,456` | 3 | PRCFSITE, DIP (`2`) | VERIFIED |
| `EN1^PRCD1A` | 9499 | PRCD1A | `95` | `9,906` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN1^PRCD1B` | 9498 | PRCD1B | `95` | `9,922` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN1^PRCD1C` | 9502 | PRCD1C | `95` | `9,924` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN1^PRCD1D` | 9507 | PRCD1D | `95` | `9,949` | 3 | PRC0B, PRC0B1, DIP (`3`) | VERIFIED |
| `EN1^PRCD1E` | 9555 | PRCD1E | `95` | `9,897` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN1^PRCFINQ` | 5629 | PRCFINQ | `105` | `10,824` | 3 | DIC, DIQ, PRCFQ (`3`) | VERIFIED |
| `EN1^PRCH1C` | 10281 | PRCH1C | `88` | `9,720` | 3 | PRCH0A (`1`) | VERIFIED |
| `EN1^PRCH2A` | 10524 | PRCH2A | `101` | `10,369` | 3 | PRC0C, DIP, PRCFSITE (`3`) | VERIFIED |
| `EN1^PRCHDEP3` | 5607 | PRCHDEP3 | `169` | `16,779` | 3 | PRCHDEP4, PRCHRCS, PRCFYN, PRCHDP1, PRCHEC2 +8 more (`13`) | VERIFIED |
| `EN1^PRCHE` | 1757 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN1^PRCHEA1` | 1946 | PRCHEA1 | `140` | `17,197` | 3 | DIC, PRCFYN, DIE, XPAR, %DTC (`5`) | VERIFIED |
| `EN1^PRCHEC` | 4294 | PRCHEC | `178` | `17,624` | 3 | PRCHEC1, PRCHRCS, PRCFYN, PRCHDP1, PRCHEC2 +10 more (`15`) | VERIFIED |
| `EN1^PRCHFPDE` | 2756, 4302 | PRCHFPDE | `261` | `27,942` | 3 | PRCHE, PRCHNPO6, DICN, PRCHNPO2, PRCHFPD2 +5 more (`10`) | VERIFIED |
| `EN1^PRCHG` | 1855 | PRCHG | `309` | `31,889` | 3 | %DTC, PRCHJS01, XLFDT, DIR, PRCHQQ +14 more (`19`) | VERIFIED |
| `EN1^PRCHRPL` | 5628 | PRCHRPL | `81` | `8,082` | 3 | PRCFSITE, PRCHRPT1, PRCHQUE, %DT, %DTC +1 more (`6`) | VERIFIED |
| `EN1^PRCHRPT` | 1801, 4402 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN1^PRCHRPT1` | 1878 | PRCHRPT1 | `140` | `13,951` | 3 | PRCFSITE, DIC, PRCHQUE, PRCHRPT2, DIP +5 more (`10`) | VERIFIED |
| `EN1^PRCHRPT5` | 4290 | PRCHRPT5 | `74` | `8,251` | 3 | PRCHRPT8, DIC, %DT, PRCFYN, PRCFSITE (`5`) | VERIFIED |
| `EN1^PRCHRPT6` | 4291 | PRCHRPT6 | `100` | `11,172` | 3 | DIC, %DT, %ZIS, PRCFYN, PRCHRPT8 +4 more (`9`) | VERIFIED |
| `EN1^PRCHRPT9` | 4452 | PRCHRPT9 | `81` | `8,141` | 3 | PRCFSITE, PRCHRPT1, PRCFYN, PRCHQUE, %DT +2 more (`7`) | VERIFIED |
| `EN1^PRCSRCD` | 4178 | PRCSRCD | `100` | `11,273` | 3 | PRCSUT, %DT, DIE, PRCSDIC (`4`) | VERIFIED |
| `EN2^PRCB1A3` | 12700 | PRCB1A3 | `95` | `9,176` | 3 | PRCPUREP, DIP, %DT, %DTC, %ZIS +2 more (`7`) | VERIFIED |
| `EN2^PRCBE` | 4352 | PRCBE | `124` | `13,687` | 3 | PRCFYN, PRCFSITE, DIC, DIE, DIK +1 more (`6`) | VERIFIED |
| `EN2^PRCBP` | 4348 | PRCBP | `126` | `12,214` | 3 | PRCFSITE, DIP, DIC, %ZIS, %ZISC +2 more (`7`) | VERIFIED |
| `EN2^PRCBP1` | 4392 | PRCBP1 | `78` | `7,456` | 3 | PRCFSITE, DIP (`2`) | VERIFIED |
| `EN2^PRCFRET` | 9519 | PRCFRET | `164` | `18,103` | 3 | PRCFSITE, DIC, PRCHES5, DIE, DIR +1 more (`6`) | VERIFIED |
| `EN2^PRCH2A` | 10614 | PRCH2A | `101` | `10,369` | 3 | PRC0C, DIP, PRCFSITE (`3`) | VERIFIED |
| `EN2^PRCHDEP3` | 5625 | PRCHDEP3 | `169` | `16,779` | 3 | PRCHDEP4, PRCHRCS, PRCFYN, PRCHDP1, PRCHEC2 +8 more (`13`) | VERIFIED |
| `EN2^PRCHE` | 1759 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN2^PRCHEA1` | 1947 | PRCHEA1 | `140` | `17,197` | 3 | DIC, PRCFYN, DIE, XPAR, %DTC (`5`) | VERIFIED |
| `EN2^PRCHEB` | 4316 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN2^PRCHEC` | 4320 | PRCHEC | `178` | `17,624` | 3 | PRCHEC1, PRCHRCS, PRCFYN, PRCHDP1, PRCHEC2 +10 more (`15`) | VERIFIED |
| `EN2^PRCHG` | 1902 | PRCHG | `309` | `31,889` | 3 | %DTC, PRCHJS01, XLFDT, DIR, PRCHQQ +14 more (`19`) | VERIFIED |
| `EN2^PRCHQ2` | 10295 | PRCHQ2 | `145` | `16,378` | 3 | PRCHQ1C, DIC1, PRCHQ2B, DIC, DIQ1 +1 more (`6`) | VERIFIED |
| `EN2^PRCHRPT` | 1812 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN2^PRCHRPT5` | 1934, 7550 | PRCHRPT5 | `74` | `8,251` | 3 | PRCHRPT8, DIC, %DT, PRCFYN, PRCFSITE (`5`) | VERIFIED |
| `EN2^PRCHRPT6` | 1935, 7551 | PRCHRPT6 | `100` | `11,172` | 3 | DIC, %DT, %ZIS, PRCFYN, PRCHRPT8 +4 more (`9`) | VERIFIED |
| `EN2^PRCSRCD` | 4177 | PRCSRCD | `100` | `11,273` | 3 | PRCSUT, %DT, DIE, PRCSDIC (`4`) | VERIFIED |
| `EN3^PRCBE` | 4357 | PRCBE | `124` | `13,687` | 3 | PRCFYN, PRCFSITE, DIC, DIE, DIK +1 more (`6`) | VERIFIED |
| `EN3^PRCBP` | 4349 | PRCBP | `126` | `12,214` | 3 | PRCFSITE, DIP, DIC, %ZIS, %ZISC +2 more (`7`) | VERIFIED |
| `EN3^PRCBP1` | 4393 | PRCBP1 | `78` | `7,456` | 3 | PRCFSITE, DIP (`2`) | VERIFIED |
| `EN3^PRCFINQ` | 5631 | PRCFINQ | `105` | `10,824` | 3 | DIC, DIQ, PRCFQ (`3`) | VERIFIED |
| `EN3^PRCH2A` | 11187 | PRCH2A | `101` | `10,369` | 3 | PRC0C, DIP, PRCFSITE (`3`) | VERIFIED |
| `EN3^PRCHEA` | 4164 | PRCHEA | `235` | `24,139` | 3 | PRCHPAT, PRCHSTAT, PRCHNPO, DIC, DIE +6 more (`11`) | VERIFIED |
| `EN3^PRCHEA1` | 4310 | PRCHEA1 | `140` | `17,197` | 3 | DIC, PRCFYN, DIE, XPAR, %DTC (`5`) | VERIFIED |
| `EN3^PRCHEB` | 4306 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN3^PRCHG` | 1904 | PRCHG | `309` | `31,889` | 3 | %DTC, PRCHJS01, XLFDT, DIR, PRCHQQ +14 more (`19`) | VERIFIED |
| `EN3^PRCHRPT` | 1803, 1901, 10270 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN3^PRCHRPT5` | 1911, 1932 | PRCHRPT5 | `74` | `8,251` | 3 | PRCHRPT8, DIC, %DT, PRCFYN, PRCFSITE (`5`) | VERIFIED |
| `EN3^PRCHRPT6` | 1913, 1933 | PRCHRPT6 | `100` | `11,172` | 3 | DIC, %DT, %ZIS, PRCFYN, PRCHRPT8 +4 more (`9`) | VERIFIED |
| `EN4^PRCBE0` | 4399 | PRCBE0 | `104` | `11,977` | 3 | PRCFSITE, DIC, DIE, PRCFYN (`4`) | VERIFIED |
| `EN4^PRCBP` | 4358 | PRCBP | `126` | `12,214` | 3 | PRCFSITE, DIP, DIC, %ZIS, %ZISC +2 more (`7`) | VERIFIED |
| `EN4^PRCBP1` | 4394 | PRCBP1 | `78` | `7,456` | 3 | PRCFSITE, DIP (`2`) | VERIFIED |
| `EN4^PRCFAC1` | 1948 | PRCFAC1 | `117` | `12,722` | 3 | DIC, DIE, PRCFSITE, PRCFYN, %DT +3 more (`8`) | VERIFIED |
| `EN4^PRCFAC4` | 2760 | PRCFAC4 | `120` | `12,256` | 3 | DIC, PRCFYN, PRCHDP1, PRCFSITE, PRCHRPT +1 more (`6`) | VERIFIED |
| `EN4^PRCHEA` | 4165 | PRCHEA | `235` | `24,139` | 3 | PRCHPAT, PRCHSTAT, PRCHNPO, DIC, DIE +6 more (`11`) | VERIFIED |
| `EN4^PRCHEB` | 4307 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN4^PRCHG` | 4292 | PRCHG | `309` | `31,889` | 3 | %DTC, PRCHJS01, XLFDT, DIR, PRCHQQ +14 more (`19`) | VERIFIED |
| `EN4^PRCHRPT` | 1771 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN4^PRCHRPT5` | 1907 | PRCHRPT5 | `74` | `8,251` | 3 | PRCHRPT8, DIC, %DT, PRCFYN, PRCFSITE (`5`) | VERIFIED |
| `EN4^PRCHRPT6` | 1908 | PRCHRPT6 | `100` | `11,172` | 3 | DIC, %DT, %ZIS, PRCFYN, PRCHRPT8 +4 more (`9`) | VERIFIED |
| `EN5^PRCBP` | 4350 | PRCBP | `126` | `12,214` | 3 | PRCFSITE, DIP, DIC, %ZIS, %ZISC +2 more (`7`) | VERIFIED |
| `EN5^PRCBP1` | 4395 | PRCBP1 | `78` | `7,456` | 3 | PRCFSITE, DIP (`2`) | VERIFIED |
| `EN5^PRCHE` | 1756, 10227, 10260, 10262, 10264, 10287 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN5^PRCHEA` | 9493 | PRCHEA | `235` | `24,139` | 3 | PRCHPAT, PRCHSTAT, PRCHNPO, DIC, DIE +6 more (`11`) | VERIFIED |
| `EN5^PRCHEB` | 4308 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN5^PRCHRPT` | 1876 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN5^PRCHRPT2` | 1762 | PRCHRPT2 | `101` | `10,674` | 3 | PRCFSITE, PRCHRPT1, %ZTLOAD, DIC, %DT +3 more (`8`) | VERIFIED |
| `EN5^PRCHRPT5` | 4424 | PRCHRPT5 | `74` | `8,251` | 3 | PRCHRPT8, DIC, %DT, PRCFYN, PRCFSITE (`5`) | VERIFIED |
| `EN5^PRCHRPT6` | 4425 | PRCHRPT6 | `100` | `11,172` | 3 | DIC, %DT, %ZIS, PRCFYN, PRCHRPT8 +4 more (`9`) | VERIFIED |
| `EN6^PRCBP` | 4356 | PRCBP | `126` | `12,214` | 3 | PRCFSITE, DIP, DIC, %ZIS, %ZISC +2 more (`7`) | VERIFIED |
| `EN6^PRCBP1` | 4396 | PRCBP1 | `78` | `7,456` | 3 | PRCFSITE, DIP (`2`) | VERIFIED |
| `EN6^PRCHE` | 1809, 10228, 10261, 10263, 10265, 10288 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN6^PRCHEB` | 4312 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN6^PRCHRPT` | 1881 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN73^PRCFAC1` | 1899 | PRCFAC1 | `117` | `12,722` | 3 | DIC, DIE, PRCFSITE, PRCFYN, %DT +3 more (`8`) | VERIFIED |
| `EN7^PRCBP1` | 4397 | PRCBP1 | `78` | `7,456` | 3 | PRCFSITE, DIP (`2`) | VERIFIED |
| `EN7^PRCHEA` | 1942 | PRCHEA | `235` | `24,139` | 3 | PRCHPAT, PRCHSTAT, PRCHNPO, DIC, DIE +6 more (`11`) | VERIFIED |
| `EN7^PRCHEB` | 4313 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN7^PRCHRPT` | 1903 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN8^PRCFA8` | 1837 | PRCFA8 | `191` | `20,191` | 3 | PRCFSITE, DIC, PRCFYN, PRCHDP1, DIE +4 more (`9`) | VERIFIED |
| `EN8^PRCHE` | 1814 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN8^PRCHEA` | 4295 | PRCHEA | `235` | `24,139` | 3 | PRCHPAT, PRCHSTAT, PRCHNPO, DIC, DIE +6 more (`11`) | VERIFIED |
| `EN8^PRCHEB` | 4335 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN8^PRCHRPT` | 1914 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN9^PRCHE` | 1815 | PRCHE | `321` | `35,873` | 3 | PRCFSITE, PRCOSS1, DIC, DIE, XPAR +12 more (`17`) | VERIFIED |
| `EN9^PRCHEB` | 4336 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `ENA^PRCHEB` | 4319 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `ENA^PRCSEB1` | 1782 | PRCSEB1 | `196` | `23,784` | 3 | DIE, PRCSUT, PRCSDIC, PRCSUT3, PRC0D +8 more (`13`) | VERIFIED |
| `ENFIS^PRCSEB1` | 10085 | PRCSEB1 | `196` | `23,784` | 3 | DIE, PRCSUT, PRCSDIC, PRCSUT3, PRC0D +8 more (`13`) | VERIFIED |
| `ENRB^PRCSEB` | 1775 | PRCSEB | `258` | `26,354` | 3 | DIR, PRCSUT3, DIC, DIE, PRCSUT1 +9 more (`14`) | VERIFIED |
| `ENRS^PRCSEA` | 1773 | PRCSEA | `194` | `21,717` | 3 | PRCSDIC, PRCSEB, PRCSUT3, DIC, DIE +8 more (`13`) | VERIFIED |
| `ENT^PRCHLO5` | 13174 | PRCHLO5 | `147` | `17,665` | 3 | %ZTLOAD, PRCHLO4A, XUPROD, %ZOSV, PRCHLO5 +6 more (`11`) | VERIFIED |
| `ENT^PRCHQ14` | 10314 | PRCHQ14 | `159` | `17,345` | 3 | DIC, DIR, DIP, %DTC, DIE +4 more (`9`) | VERIFIED |
| `ENT^PRCPAODI` | 13428 | PRCPAODI | `149` | `16,162` | 3 | PRCPUREP, DIC, DIQ, PRCFSITE, DIK +2 more (`7`) | VERIFIED |
| `ENT^PRCPLO3` | 13172 | PRCPLO3 | `167` | `19,263` | 3 | %ZTLOAD, XLFDT, XPAR, XMD, DIQ +1 more (`6`) | VERIFIED |
| `ENT^PRCPLO4` | 13173 | PRCPLO4 | `66` | `7,116` | 3 | XPAR, DIR, XUSRB1 (`3`) | VERIFIED |
| `EN^PRC229` | 15146 | PRC229 | `145` | `17,115` | 3 | XLFDT, VASITE, XUPROD, DIC (`4`) | VERIFIED |
| `EN^PRCABARP` | 15046 | PRCABARP | `149` | `16,145` | 3 | RCTCSJR, %ZIS, %ZTLOAD, RCRPRPU, DIR +5 more (`10`) | VERIFIED |
| `EN^PRCAMDA1` | 14083 | PRCAMDA1 | `141` | `14,133` | 3 | DIQ, VALM1, XLFDT, XQORM1, VALM10 +3 more (`8`) | VERIFIED |
| `EN^PRCB1A` | 4354 | PRCB1A | `115` | `13,410` | 3 | PRCFSITE, PRC0B1, PRC0B, PRCB1A1 (`4`) | VERIFIED |
| `EN^PRCB1A4` | 12701 | PRCB1A4 | `124` | `12,881` | 3 | PRCFSITE, DIR, DIP, DIC (`4`) | VERIFIED |
| `EN^PRCB1B` | 9509 | PRCB1B | `101` | `10,713` | 3 | PRC0C, PRC0D, PRCFSITE, PRC0B, PRCB1B +3 more (`8`) | VERIFIED |
| `EN^PRCB1C` | 9521 | PRCB1C | `105` | `11,022` | 3 | PRC0B2, PRC0C, PRC0D, PRC0B1, PRC0F (`5`) | VERIFIED |
| `EN^PRCB1D` | 9559 | PRCB1D | `79` | `9,074` | 3 | PRC0C, PRCSUT, PRC0D, PRC0B1, PRC0F +2 more (`7`) | VERIFIED |
| `EN^PRCB1E` | 9648 | PRCB1E | `93` | `9,946` | 3 | PRCFSITE, PRC0C, PRC0D, PRCFQ (`4`) | VERIFIED |
| `EN^PRCB1F` | 10084 | PRCB1F | `114` | `12,066` | 3 | PRCFSITE, PRC0C, PRCFQ (`3`) | VERIFIED |
| `EN^PRCB1G` | 10647 | PRCB1G | `74` | `7,071` | 3 | PRCFSITE, PRC0C, PRC0D, PRCFQ (`4`) | VERIFIED |
| `EN^PRCB1GE` | 15020 | PRCB1GE | `68` | `6,668` | 3 | PRCFSITE, PRC0C, PRC0D, %ZTLOAD (`4`) | VERIFIED |
| `EN^PRCB2A` | 9649 | PRCB2A | `39` | `3,233` | 3 | %ZIS, %ZTLOAD, %ZISC, %D, %T +1 more (`6`) | VERIFIED |
| `EN^PRCB2B` | 9650 | PRCB2B | `95` | `9,876` | 3 | PRCSUT, PRC0C, PRC0D, DIP (`4`) | VERIFIED |
| `EN^PRCD1A` | 9500 | PRCD1A | `95` | `9,906` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN^PRCD1B` | 9497 | PRCD1B | `95` | `9,922` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN^PRCD1C` | 9501 | PRCD1C | `95` | `9,924` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN^PRCD1D` | 9506 | PRCD1D | `95` | `9,949` | 3 | PRC0B, PRC0B1, DIP (`3`) | VERIFIED |
| `EN^PRCD1E` | 9554 | PRCD1E | `95` | `9,897` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN^PRCD1F` | 9564 | PRCD1F | `95` | `9,900` | 3 | PRC0B1, DIP (`2`) | VERIFIED |
| `EN^PRCD3A` | 9561 | PRCD3A | `79` | `9,068` | 3 | PRC0C, PRCSUT, PRC0D, PRC0B1, PRC0F (`5`) | VERIFIED |
| `EN^PRCEN` | 7559 | PRCEN | `210` | `21,483` | 3 | PRCSUT, DIC, PRCSUT3, DIE, PRCSEB +5 more (`10`) | VERIFIED |
| `EN^PRCFDBL2` | 5606 | PRCFDBL2 | `126` | `15,142` | 3 | PRCFYN, PRCFSITE, PRCFQ, %DT, XMD (`5`) | VERIFIED |
| `EN^PRCFGPF` | 4427 | PRCFGPF | `216` | `24,059` | 3 | PRCFSITE, PRCHG, DIE, PRCHQUE, PRCSES +2 more (`7`) | VERIFIED |
| `EN^PRCH1A` | 10246 | PRCH1A | `108` | `11,061` | 3 | %ZISS, PRCSUT, DIP (`3`) | VERIFIED |
| `EN^PRCH1B` | 10247 | PRCH1B | `109` | `11,498` | 3 | PRCSUT, PRCHDP1, PRCH0A (`3`) | VERIFIED |
| `EN^PRCH1C` | 10282 | PRCH1C | `88` | `9,720` | 3 | PRCH0A (`1`) | VERIFIED |
| `EN^PRCH1D` | 10279 | PRCH1D | `132` | `14,110` | 3 | PRCSUT, DIR, PRCHDP1, PRCH1A1, PRCH0A (`5`) | VERIFIED |
| `EN^PRCH1E` | 10615 | PRCH1E | `72` | `8,276` | 3 | PRCFSITE (`1`) | VERIFIED |
| `EN^PRCH2A` | 10463 | PRCH2A | `101` | `10,369` | 3 | PRC0C, DIP, PRCFSITE (`3`) | VERIFIED |
| `EN^PRCH3A` | 11188 | PRCH3A | `91` | `9,794` | 3 | PRCFSITE, %DTC, %ZTLOAD, %ZIS (`4`) | VERIFIED |
| `EN^PRCHEB` | 4317 | PRCHEB | `235` | `24,384` | 3 | PRCHEA, PRCHE2, PRCHE, PRCHNPO, PRCHPAT +6 more (`11`) | VERIFIED |
| `EN^PRCHG` | 1854 | PRCHG | `309` | `31,889` | 3 | %DTC, PRCHJS01, XLFDT, DIR, PRCHQQ +14 more (`19`) | VERIFIED |
| `EN^PRCHITM` | 13143 | PRCHITM | `223` | `27,066` | 3 | %DTC, XLFDT, DIQ, XUPARAM, DIC +2 more (`7`) | VERIFIED |
| `EN^PRCHJRP5` | 14197, 14198, 14440 | PRCHJRP5 | `132` | `14,193` | 3 | XQCHK, DIQ, DIR, %DT, %DTC +5 more (`10`) | VERIFIED |
| `EN^PRCHQ10` | 10301 | PRCHQ10 | `222` | `26,048` | 3 | DIC, DIR, DIP, %DTC, DICN +4 more (`9`) | VERIFIED |
| `EN^PRCHQ11` | 10302 | PRCHQ11 | `98` | `9,951` | 3 | DIC, DIR, DIP (`3`) | VERIFIED |
| `EN^PRCHQ13` | 10312 | PRCHQ13 | `176` | `20,224` | 3 | DIC, DDS, DIE, DIR, DDSVAL (`5`) | VERIFIED |
| `EN^PRCHQ13A` | 10318 | PRCHQ13A | `170` | `17,741` | 3 | DIC, DIR, DIP, DIE, PRCHQ410 +1 more (`6`) | VERIFIED |
| `EN^PRCHQ2` | 10315 | PRCHQ2 | `145` | `16,378` | 3 | PRCHQ1C, DIC1, PRCHQ2B, DIC, DIQ1 +1 more (`6`) | VERIFIED |
| `EN^PRCHQ9` | 10300 | PRCHQ9 | `219` | `24,297` | 3 | DIC, DIR, DIP, %DTC, DICN +7 more (`12`) | VERIFIED |
| `EN^PRCHRPT` | 1802, 4403, 10269 | PRCHRPT | `207` | `21,534` | 3 | PRCFSITE, PRCHPAT, %ZIS, %ZISC, PRCHQUE +14 more (`19`) | VERIFIED |
| `EN^PRCHRPT1` | 1877 | PRCHRPT1 | `140` | `13,951` | 3 | PRCFSITE, DIC, PRCHQUE, PRCHRPT2, DIP +5 more (`10`) | VERIFIED |
| `EN^PRCN2237` | 9952 | PRCN2237 | `167` | `18,327` | 3 | DIC, PRCSUT, DIE, PRCSEB, PRCSUT3 +1 more (`6`) | VERIFIED |
| `EN^PRCNCNCL` | 9942, 9979 | PRCNCNCL | `107` | `12,601` | 3 | DIC, %DT, DIQ1, DICN, DIE (`5`) | VERIFIED |
| `EN^PRCNEQAP` | 9969 | PRCNEQAP | `101` | `10,716` | 3 | DIR, PRCNEQA2, PRCNEQA1, PRCNEQS, DIQ1 (`5`) | VERIFIED |
| `EN^PRCNREQE` | 9941 | PRCNREQE | `137` | `15,633` | 3 | PRCNCMR, DIC, PRCNPRNT, DICN, DIE +2 more (`7`) | VERIFIED |
| `EN^PRCNREQN` | 9940 | PRCNREQN | `126` | `14,258` | 3 | %DTC, PRCFSITE, PRCNUTL, DIC, DICN +4 more (`9`) | VERIFIED |
| `EN^PRCNRSMT` | 9973, 9983 | PRCNRSMT | `116` | `13,549` | 3 | DIC, PRCNPRNT, DICN, DIE (`4`) | VERIFIED |
| `EN^PRCNSERP` | 9958 | PRCNSERP | `110` | `11,326` | 3 | DIR, %ZIS, %ZTLOAD, DIC, %ZISC +3 more (`8`) | VERIFIED |
| `EN^PRCNTIPR` | 9980 | PRCNTIPR | `84` | `8,988` | 3 | DIC, %ZIS, %ZTLOAD, PRCNPRNT, %ZISC +1 more (`6`) | VERIFIED |
| `EN^PRCNTIWH` | 9966 | PRCNTIWH | `161` | `19,210` | 3 | DIC, PRCNPRNT, XMB, XLFSTR, DIE +2 more (`7`) | VERIFIED |
| `EN^PRCPCSPX` | 11777 | PRCPCSPX | `129` | `14,131` | 3 | PRCPUX1, DIQ, PRCPUYN, PRCPUX2, DIE +3 more (`8`) | VERIFIED |
| `EN^PRCSEA1` | 9551 | PRCSEA1 | `165` | `17,517` | 3 | PRCSDIC, PRCSUT3, DIE, PRCSEB, DIR +1 more (`6`) | VERIFIED |
| `EN^RCRCEL` | 10751 | RCRCEL | `65` | `5,794` | 3 | VALM1, XLFDT, XQORM1, VALM10 (`4`) | VERIFIED |
| `EN^RCRFRPT` | 15169 | RCRFRPT | `123` | `13,818` | 3 | RCRPRPU, RCTCSJR, %ZIS, %ZTLOAD, VADPT +4 more (`9`) | VERIFIED |
| `EN^RCRJRCOU` | 14663 | RCRJRCOU | `264` | `34,099` | 3 | VAUTOMA, RCTCSJR, %ZIS, %ZTLOAD, XLFDT +15 more (`20`) | VERIFIED |
| `EN^RCRPINQ` | 14941 | RCRPINQ | `161` | `18,865` | 3 | RCRPU1, %ZISS, XLFSTR, %ZIS, %ZTLOAD +10 more (`15`) | VERIFIED |
| `EN^RCRPSTR` | 14958 | RCRPSTR | `164` | `18,959` | 3 | RCRPRPU, RCTCSJR, %ZIS, %ZTLOAD, DIR +6 more (`11`) | VERIFIED |
| `EN^RCRPTLR` | 15035 | RCRPTLR | `118` | `13,292` | 3 | RCRPRPU, RCTCSJR, %ZIS, %ZTLOAD, RCFN01 +4 more (`9`) | VERIFIED |
| `EN^RCRPWL` | 15128 | RCRPWL | `98` | `10,866` | 3 | VALM1, VALM10, DILFD, RCRPU3, XLFSTR (`5`) | VERIFIED |
| `EN^RCXVPARM` | 12769 | RCXVPARM | `160` | `19,270` | 3 | HLCS2, DIQ, DIR, DIE (`4`) | VERIFIED |
| `EXCEPT^PRCSREC1` | 9508 | PRCSREC1 | `205` | `23,359` | 3 | %DT, XMD, DIP, PRCSUT, %ZIS +6 more (`11`) | VERIFIED |
| `FACPT^PRCSP1E` | 1790 | PRCSP1E | `117` | `11,191` | 3 | PRCSUT, %DT, PRCSAPP1, DIP, %ZIS +1 more (`6`) | VERIFIED |
| `FMSRPT^PRCSREC1` | 9528 | PRCSREC1 | `205` | `23,359` | 3 | %DT, XMD, DIP, PRCSUT, %ZIS +6 more (`11`) | VERIFIED |
| `FPD^PRCHFPD` | 2757, 4303 | PRCHFPD | `67` | `6,504` | 3 | %DT, DIP (`2`) | VERIFIED |
| `GECSCALL` | 4676, 4677, 4678, 4679, 4680, 4681, 4682, 4683, 4684, 4685, 4686, 4687, 4688, 4689, 9510, 9511, 9512, 9513, 9514, 9516, 9517, 9553 | GECSCALL | `134` | `14,385` | 3 | GECSEDIT, GECSBATC, GECSMUT1, GECSTRAN, GECSMUT2 +5 more (`10`) | VERIFIED |
| `GETTRAN^PRCBSTF` | 4385 | PRCBSTF | `154` | `15,860` | 3 | PRCFSITE, PRCFYN, DIC, DIK, DIE +4 more (`9`) | VERIFIED |
| `IBOAMS` | 5907 | IBOAMS | `138` | `14,938` | 3 | %ZIS, DIC, %DT, DIR, %ZTLOAD +4 more (`9`) | VERIFIED |
| `IBRREL` | 6206 | IBRREL | `418` | `58,561` | 3 | %ZIS, DIC, IBEFUNC, VALM1, DIR +9 more (`14`) | VERIFIED |
| `IN1^PRC1358C` | 13767 | PRC1358C | `72` | `6,812` | 3 | XLFDT, DIP (`2`) | VERIFIED |
| `IN3^PRC1358C` | 13768 | PRC1358C | `72` | `6,812` | 3 | XLFDT, DIP (`2`) | VERIFIED |
| `INCOM1^PRCH442A` | 10284 | PRCH442A | `221` | `23,833` | 3 | PRCHUTL, DIR, DIK, DIE, DICN +10 more (`15`) | VERIFIED |
| `INCOM2^PRCH442A` | 10283 | PRCH442A | `221` | `23,833` | 3 | PRCHUTL, DIR, DIK, DIE, DICN +10 more (`15`) | VERIFIED |
| `INCOM^PRCH442A` | 10268 | PRCH442A | `221` | `23,833` | 3 | PRCHUTL, DIR, DIK, DIE, DICN +10 more (`15`) | VERIFIED |
| `INCREASE^RCBEADJ` | 3654 | RCBEADJ | `227` | `28,811` | 3 | RCBEUBIL, RCBDBBAL, RCBEUTR1, RCTCSPD5, %DT +7 more (`12`) | VERIFIED |
| `INIT^PRCPHLFM` | 11837 | PRCPHLFM | `130` | `15,204` | 3 | %DTC, PRCPUVEN, PRCPUSEL, PRCPUINV, DIR (`5`) | VERIFIED |
| `INQUIRY^PRCFALOG` | 4337 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `INQ^PRCHINQ` | 10248 | PRCHINQ | `128` | `14,477` | 3 | PRCFSITE, DIC, DIQ, PRCFYN, DICN +1 more (`6`) | VERIFIED |
| `INQ^PRCTUTL` | 5622 | PRCTUTL | `126` | `13,871` | 3 | DIC, DIE, DIM, DIQ (`4`) | VERIFIED |
| `INSTRKIT^PRCPCED0` | 9453 | PRCPCED0 | `127` | `13,607` | 3 | PRCPUSEL, DIE, DIC, %ZIS, PRCPUX1 +1 more (`6`) | VERIFIED |
| `IN^PRCHITM4` | 14825 | PRCHITM4 | `152` | `19,449` | 3 | XUAF4, XUPARAM, XUPROD, XMD, XMA1C (`5`) | VERIFIED |
| `ITEMH^PRCSP1A` | 1850 | PRCSP1A | `177` | `18,194` | 3 | PRCSUT, DICN, %ZISC, %ZTLOAD, %DT +10 more (`15`) | VERIFIED |
| `KCS^PRCFALOG` | 4322 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `LESSW^RCDMC90U` | 10640 | RCDMC90U | `209` | `24,610` | 3 | XMD, %DTC, DIR, DIP, DIC (`5`) | VERIFIED |
| `LINKASK^RCXFMSUV` | 11176 | RCXFMSUV | `145` | `15,720` | 3 | PRCAACC, PRCHUTL, DIR, DIC, DIE (`5`) | VERIFIED |
| `LOGIN^PRCFDE3` | 4436 | PRCFDE3 | `183` | `18,377` | 3 | PRCFSITE, DIC, DIR, PRCFQ, PRCFDE1 +7 more (`12`) | VERIFIED |
| `MAIN^RCHRFS` | 14972 | RCHRFS | `173` | `19,735` | 3 | RCHRFSUT, %ZIS, DICD, VASITE, DGPFAPIU +7 more (`12`) | VERIFIED |
| `MAIN^RCRPADD` | 14959 | RCRPADD | `169` | `20,136` | 3 | RCRPU1, %ZISS, XLFSTR, RCRPU, DIQ +7 more (`12`) | VERIFIED |
| `MAIN^RCRPFB` | 15038 | RCRPFB | `182` | `21,949` | 3 | RCRPU1, %ZISS, XLFSTR, RCRPINQ, DIR +4 more (`9`) | VERIFIED |
| `MBP^PRCFALOG` | 4324 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `MDL^PRCSP1F` | 4287 | PRCSP1F | `151` | `14,849` | 3 | PRCSP1B, PRCSUT, DIP, PRCSEB0, PRCSDIC (`5`) | VERIFIED |
| `NEWMSG^PRCPHL70` | 11834 | PRCPHL70 | `151` | `18,651` | 3 | DIK, PRCPUX1, XMB, PRCPRDIS (`4`) | VERIFIED |
| `NEW^PRCFDE` | 4438 | PRCFDE | `182` | `18,191` | 3 | PRCFSITE, DIC, PRCFQ, PRCFYN, DIK +6 more (`11`) | VERIFIED |
| `NITECHK^PRCVIT` | 13346 | PRCVIT | `199` | `24,797` | 3 | XPAR, DIQ, XUPARAM, XLFDT, XMD (`5`) | VERIFIED |
| `NITECHK^PRCVNDR` | 13347 | PRCVNDR | `147` | `17,407` | 3 | XPAR, DIQ, XUPARAM (`3`) | VERIFIED |
| `NOTIFY^PRCHQRP5` | 10310 | PRCHQRP5 | `113` | `12,000` | 3 | PRCSUT, DIC, DIR, %ZIS, %ZISC +3 more (`8`) | VERIFIED |
| `NREP^PRCSED` | 1798 | PRCSED | `166` | `17,848` | 3 | PRCSUT, DIE, PRCSUT3, PRCSUT1, PRCSCK +3 more (`8`) | VERIFIED |
| `NSS^PRCPAGSS` | 11836 | PRCPAGSS | `116` | `13,135` | 3 | PRCPUDPT, PRCPUX1, PRCPAGS1, XMB (`4`) | VERIFIED |
| `OBL^PRCHRP1` | 10249 | PRCHRP1 | `121` | `13,334` | 3 | PRCFSITE, DIC, DICN, %ZIS, %ZISC +2 more (`7`) | VERIFIED |
| `ONECP^PRCSP1D` | 1936 | PRCSP1D | `153` | `16,565` | 3 | PRCSUT, PRC0B2, PRCB0B, PRCSEZZ, DIC +2 more (`7`) | VERIFIED |
| `OPCODES^PRCPCED0` | 9471 | PRCPCED0 | `127` | `13,607` | 3 | PRCPUSEL, DIE, DIC, %ZIS, PRCPUX1 +1 more (`6`) | VERIFIED |
| `OTR^PRCSP1` | 1785 | PRCSP1 | `191` | `18,604` | 3 | PRCSUT, PRCSDIC, PRCFYN, PRCSP1B, %ZTLOAD +6 more (`11`) | VERIFIED |
| `PARAM^PRCTUTL` | 5618 | PRCTUTL | `126` | `13,871` | 3 | DIC, DIE, DIM, DIQ (`4`) | VERIFIED |
| `PARTIAL^RCWROFF1` | 3618 | RCWROFF1 | `148` | `18,787` | 3 | RCBEUBIL, RCWROFF, RCBEUTRA, PRCAACC, %DT +2 more (`7`) | VERIFIED |
| `PCDO^PRCHCNV` | 10238 | PRCHCNV | `173` | `18,887` | 3 | PRCFSITE, DIC, PRCHUTL, %RCR, DIE +2 more (`7`) | VERIFIED |
| `POST^PRC5129` | 14806 | PRC5129 | `159` | `19,526` | 3 | XLFDT, DIQ, XUPARAM, XQCHK, XUPROD +1 more (`6`) | VERIFIED |
| `POST^PRCBMT` | 4383 | PRCBMT | `117` | `12,806` | 3 | PRCFSITE, DIC, PRCFYN, PRCBMT1, PRCFQ +1 more (`6`) | VERIFIED |
| `POS^PRCSP1B` | 1851 | PRCSP1B | `178` | `17,975` | 3 | PRCSUT, DIP, %DT, %ZIS, %ZTLOAD +8 more (`13`) | VERIFIED |
| `PO^PRCHMA` | 1770, 9568, 10234, 10241 | PRCHMA | `240` | `25,053` | 3 | PRCHMA1, PRCFSITE, PRCHAMU, PRCHES5, PRCHAMXB +14 more (`19`) | VERIFIED |
| `PPM^PRCNSTAT` | 9976 | PRCNSTAT | `67` | `6,447` | 3 | DIP (`1`) | VERIFIED |
| `PRC` | 10095 | PRC | `1` | `0` | 0 | root not carried by the export | VERIFIED |
| `PRCAAPR` | 6308, 7734 | PRCAAPR | `146` | `16,936` | 3 | VALM1, RCFN01, DIC, PRCAAPR1 (`4`) | VERIFIED |
| `PRCABD` | 3591 | PRCABD | `143` | `15,494` | 3 | %ZIS, %ZTLOAD, RCAMADD, RCFN01, PRCABIL1 +4 more (`9`) | VERIFIED |
| `PRCABIL1` | 3587, 3588, 3589, 7715 | PRCABIL1 | `253` | `26,828` | 3 | PRCABIL2, PRCABIL, PRCAUTL, DICN, PRCAUT2 +10 more (`15`) | VERIFIED |
| `PRCABIL2` | 3658 | PRCABIL2 | `167` | `19,406` | 3 | PRCABIL, PRCAUTL, PRCABIL1, DIE, RCMSNUM +1 more (`6`) | VERIFIED |
| `PRCABIL3` | 3590 | PRCABIL3 | `121` | `13,477` | 3 | PRCASIG, PRCABIL, PRCAUTL, DICN, PRCABD +6 more (`11`) | VERIFIED |
| `PRCABJ` | 7731 | PRCABJ | `268` | `34,592` | 3 | RCCPCBJ, RCFMOBR, RCRJR, %DTC, XMB +13 more (`18`) | VERIFIED |
| `PRCABPF` | 3627, 3675 | PRCABPF | `70` | `7,353` | 3 | %ZIS, %ZISC, %ZTLOAD, PRCAUTL (`4`) | VERIFIED |
| `PRCACDRP` | 14824 | PRCACDRP | `143` | `16,537` | 3 | PRCACDRP, %ZIS, %ZTLOAD, DGENA, DGENCDA +7 more (`12`) | VERIFIED |
| `PRCACM` | 7720, 7721 | PRCACM | `196` | `22,386` | 3 | DIE, PRCAWO1, PRCATO4, DICN, PRCADJ +8 more (`13`) | VERIFIED |
| `PRCACOL` | 7732 | PRCACOL | `110` | `11,049` | 3 | DIR, RCFN01, XLFDT, %ZIS, %ZISC +3 more (`8`) | VERIFIED |
| `PRCADEL` | 3545, 3546, 3547, 3548, 3549, 7735 | PRCADEL | `76` | `7,586` | 3 | DIP, %DT, %DTC, RCFN01 (`4`) | VERIFIED |
| `PRCAEIN` | 3570 | PRCAEIN | `235` | `25,987` | 3 | PRCAUDT, PRCAFUT, PRCAUT2, PRCAACC, DIE +10 more (`15`) | VERIFIED |
| `PRCAEOL` | 3631 | PRCAEOL | `220` | `25,031` | 3 | PRCAUDT, PRCAUT3, PRCAUT2, DIE, PRCAWO1 +7 more (`12`) | VERIFIED |
| `PRCAEXM` | 3608 | PRCAEXM | `161` | `19,343` | 3 | VALM1, PRCAWO, DICN, PRCAWO1, DIE (`5`) | VERIFIED |
| `PRCAFBD1` | 9624 | PRCAFBD1 | `92` | `10,875` | 3 | DIC, DIE (`2`) | VERIFIED |
| `PRCAFBDU` | 9589, 9590, 9603, 9611, 9613 | PRCAFBDU | `215` | `23,267` | 3 | DIC, RCFMFN02, DIR, RCMSITE, DIP +1 more (`6`) | VERIFIED |
| `PRCAFDCT` | 9608, 9610 | PRCAFDCT | `88` | `10,131` | 3 | DIC, DIC1, PRCATF1, PRCATF2 (`4`) | VERIFIED |
| `PRCAFOR` | 7714 | PRCAFOR | `88` | `8,788` | 3 | PRCABIL, DIC, DIP (`3`) | VERIFIED |
| `PRCAG` | 3564, 3609, 7730, 7733 | PRCAG | `103` | `11,402` | 3 | %DT, DIC, %ZIS, %ZTLOAD, %ZISC +2 more (`7`) | VERIFIED |
| `PRCAGDR` | 7738 | PRCAGDR | `136` | `14,795` | 3 | DIC, RCAMFN01, RCFN01, PRCAMRKC, %ZIS +7 more (`12`) | VERIFIED |
| `PRCAHIS` | 7737 | PRCAHIS | `133` | `13,422` | 3 | DIR, XLFDT, DIC, %ZIS, %ZISC +6 more (`11`) | VERIFIED |
| `PRCAHOL` | 3561, 3562, 3563 | PRCAHOL | `139` | `15,211` | 3 | DIC, RCFN01, DIE, DICN, PRCAMESG +1 more (`6`) | VERIFIED |
| `PRCAKBT` | 7727 | PRCAKBT | `165` | `21,013` | 3 | DICN, %ZTLOAD, DIQ1, PRCAKBT1, XMD (`5`) | VERIFIED |
| `PRCAKM` | 7726 | PRCAKM | `166` | `20,644` | 3 | %DTC, RCFN01, %DT, DICN, %ZTLOAD +3 more (`8`) | VERIFIED |
| `PRCAKMR` | 7723 | PRCAKMR | `45` | `3,856` | 3 | RCFN01, PRCAFN, %DT, %DTC, %ZIS +2 more (`7`) | VERIFIED |
| `PRCAKS` | 7729 | PRCAKS | `175` | `23,165` | 3 | %DT, %DTC, DICN, %ZTLOAD, PRCAKTP +3 more (`8`) | VERIFIED |
| `PRCAKTP` | 7728 | PRCAKTP | `98` | `12,133` | 3 | DICN (`1`) | VERIFIED |
| `PRCAKUN` | 7724 | PRCAKUN | `158` | `18,325` | 3 | DIR, DIC, DICN, DIE, %ZTLOAD (`5`) | VERIFIED |
| `PRCALET` | 3652 | PRCALET | `103` | `10,397` | 3 | DIC, %ZIS, %ZTLOAD, %ZISC (`4`) | VERIFIED |
| `PRCALST` | 3602, 3603, 3650 | PRCALST | `92` | `8,878` | 3 | PRCAREPT, PRCAQUE, PRCABIL, %ZIS, %ZTLOAD +2 more (`7`) | VERIFIED |
| `PRCALST1` | 3666 | PRCALST1 | `93` | `9,922` | 3 | RCEVUTL1, DIC, %DTC, %ZISC, PRCAREPC +2 more (`7`) | VERIFIED |
| `PRCAMARK` | 7739 | PRCAMARK | `67` | `6,438` | 3 | DIP (`1`) | VERIFIED |
| `PRCAMAS` | 3670, 3671 | PRCAMAS | `57` | `5,823` | 3 | PRCAREPT, PRCAQUE (`2`) | VERIFIED |
| `PRCAOLD` | 3630 | PRCAOLD | `187` | `20,805` | 3 | PRCAUDT, RCMSNUM, DIC, PRCAEOL, PRCABIL4 +1 more (`6`) | VERIFIED |
| `PRCAPCL` | 5351, 7711 | PRCAPCL | `145` | `15,747` | 3 | %DTC, RCRCUTL, DIR, VADPT, RCEVUTL1 +5 more (`10`) | VERIFIED |
| `PRCAPRO` | 3560, 3664 | PRCAPRO | `180` | `19,970` | 3 | DIC1, %ZIS, %ZTLOAD, %ZISC, DIC +5 more (`10`) | VERIFIED |
| `PRCAREP` | 3610 | PRCAREP | `162` | `19,302` | 3 | PRCAUTL, PRCAWO1, %DT, PRCAUT1, DIK +6 more (`11`) | VERIFIED |
| `PRCAREPT` | 3540, 3598, 3604, 3605, 3646, 3647, 3660 | PRCAREPT | `138` | `14,325` | 3 | DICN, DIP, PRCAQUE, PRCAPTR, DIR +1 more (`6`) | VERIFIED |
| `PRCARETN` | 3656, 3657 | PRCARETN | `204` | `22,001` | 3 | PRCAUTL, DICN, PRCAUPD, DIE, PRCAUT2 +6 more (`11`) | VERIFIED |
| `PRCARFD` | 6315 | PRCARFD | `234` | `26,930` | 3 | DIC, RCFMFN02, %DT, DIR, PRCAPRO +4 more (`9`) | VERIFIED |
| `PRCARFD2` | 9592 | PRCARFD2 | `142` | `16,716` | 3 | DIC, RCFMFN02, PRCARFD1 (`3`) | VERIFIED |
| `PRCARFD3` | 9587 | PRCARFD3 | `54` | `4,854` | 3 | %ZIS, %ZTLOAD, PRCATRF, %ZISC (`4`) | VERIFIED |
| `PRCARFP` | 6316 | PRCARFP | `93` | `10,063` | 3 | %DT, %DTC, %ZIS, %ZTLOAD, %ZISC +2 more (`7`) | VERIFIED |
| `PRCARPM` | 14675 | PRCARPM | `119` | `14,116` | 3 | PRCARPU, RCFN01, DIR (`3`) | VERIFIED |
| `PRCARPS` | 3613, 3617 | PRCARPS | `85` | `9,514` | 3 | PRCAUTL, %DT, %ZIS, PRCARPS1, %ZTLOAD +2 more (`7`) | VERIFIED |
| `PRCASET` | 3553, 9583 | PRCASET | `182` | `20,246` | 3 | PRCAUDT, RCMSNUM, DIC, PRCAEIN, PRCABIL4 (`5`) | VERIFIED |
| `PRCAUDT` | 3585 | PRCAUDT | `295` | `32,970` | 3 | DIR, DIQ, PRCAFUT, PRCAUDT1, PRCAUT3 +14 more (`19`) | VERIFIED |
| `PRCAUPD` | 3584, 3622, 3649 | PRCAUPD | `109` | `12,324` | 3 | PRCAUTL, RCRCUTL, XLFDT, PRCATO9 (`4`) | VERIFIED |
| `PRCAUT2` | 3595 | PRCAUT2 | `69` | `7,949` | 3 | DIE, PRCABIL (`2`) | VERIFIED |
| `PRCAUT3` | 3552 | PRCAUT3 | `146` | `17,691` | 3 | RCFN01, RCCPCBAK, RCRCUTL, XLFDT, DICN +2 more (`7`) | VERIFIED |
| `PRCAWO` | 3638, 3641, 3642, 12662 | PRCAWO | `112` | `14,401` | 3 | PRCAUTL, RCRCUTL, PRCAWO1, DIE (`4`) | VERIFIED |
| `PRCAWO1` | 3558 | PRCAWO1 | `149` | `18,264` | 3 | PRCAWO, DIE, RCTCSPD5, PRCATO3, DICN +2 more (`7`) | VERIFIED |
| `PRCAWOF` | 6314 | PRCAWOF | `41` | `3,565` | 3 | %DT, %DTC, %ZIS, %ZTLOAD, %ZISC +1 more (`6`) | VERIFIED |
| `PRCAWREA` | 6313 | PRCAWREA | `242` | `27,383` | 3 | PRCAUDT, PRCAUTL, PRCAACC, PRCAWO, DIE +3 more (`8`) | VERIFIED |
| `PRCAXP` | 7065 | PRCAXP | `125` | `13,290` | 3 | %DT, %DTC, %ZIS, %ZTLOAD, VADPT +4 more (`9`) | VERIFIED |
| `PRCBMT` | 4382 | PRCBMT | `117` | `12,806` | 3 | PRCFSITE, DIC, PRCFYN, PRCBMT1, PRCFQ +1 more (`6`) | VERIFIED |
| `PRCBR` | 4355 | PRCBR | `170` | `17,202` | 3 | PRCFALCK, PRCFSITE, PRCFACX0, DIR, PRCBE +3 more (`8`) | VERIFIED |
| `PRCBR2` | 4362 | PRCBR2 | `172` | `18,126` | 3 | PRCSUT, PRCSUT3, DIE, PRCBBUL, PRCFYN +8 more (`13`) | VERIFIED |
| `PRCBRBR` | 4361 | PRCBRBR | `59` | `5,500` | 3 | PRCFYN, PRCBSUT, PRCFQ (`3`) | VERIFIED |
| `PRCBRCP` | 4360 | PRCBRCP | `108` | `11,389` | 3 | %ZTLOAD, %DTC, PRCSUT, PRCBRCP, PRC0B2 +2 more (`7`) | VERIFIED |
| `PRCE58P` | 7579 | PRCE58P | `163` | `16,954` | 3 | PRCSUT, DICN, DIR, %ZTLOAD, %ZISC +3 more (`8`) | VERIFIED |
| `PRCEADJ` | 7563 | PRCEADJ | `148` | `15,710` | 3 | PRCSUT, PRCEN, %DT, PRC0B, PRCH58 +5 more (`10`) | VERIFIED |
| `PRCEADJ1` | 7556 | PRCEADJ1 | `205` | `21,125` | 3 | PRCFSITE, DICD, PRCFQ, PRCE0A, PRCFFU6 +2 more (`7`) | VERIFIED |
| `PRCEAU` | 7561 | PRCEAU | `181` | `19,060` | 3 | PRCSUT, PRCH58, %DTC, DIR, DIC +9 more (`14`) | VERIFIED |
| `PRCEBAL` | 7572, 7573 | PRCEBAL | `104` | `11,081` | 3 | PRCFSITE, PRCSUT, PRCH58, PRCFU (`4`) | VERIFIED |
| `PRCECAL` | 7570, 7571 | PRCECAL | `126` | `13,204` | 3 | PRCFSITE, PRCSUT, PRCH58, PRCFU, DIR (`5`) | VERIFIED |
| `PRCEDRE` | 7562 | PRCEDRE | `185` | `19,286` | 3 | PRCSUT, PRCH58, DIR, DIC, PRCFQ +9 more (`14`) | VERIFIED |
| `PRCEFIS1` | 7552 | PRCEFIS1 | `240` | `26,300` | 3 | PRCEOB, PRCFSITE, DIR, DIE, PRCFQ +4 more (`9`) | VERIFIED |
| `PRCELIQ` | 7557 | PRCELIQ | `217` | `25,521` | 3 | PRCFSITE, DIR, PRCSUT3, DIC, PRCH58 +4 more (`9`) | VERIFIED |
| `PRCEOPN` | 7578 | PRCEOPN | `110` | `10,406` | 3 | PRCSP1B, PRCSUT, DIP (`3`) | VERIFIED |
| `PRCESOE` | 7555 | PRCESOE | `310` | `31,327` | 3 | PRCFSITE, PRCFFUZ, PRCEOB1, DICN, PRCSP1 +18 more (`23`) | VERIFIED |
| `PRCF826` | 7569 | PRCF826 | `68` | `6,402` | 3 | PRCFSITE, %ZIS, %ZTLOAD, %ZISC, PRC0C (`5`) | VERIFIED |
| `PRCFAC3` | 1841 | PRCFAC3 | `178` | `19,057` | 3 | PRCFQ, PRCFSITE, DIC, PRCFAC31, %RCR +4 more (`9`) | VERIFIED |
| `PRCFAC4` | 1846 | PRCFAC4 | `120` | `12,256` | 3 | DIC, PRCFYN, PRCHDP1, PRCFSITE, PRCHRPT +1 more (`6`) | VERIFIED |
| `PRCFACP` | 1839 | PRCFACP | `80` | `8,381` | 3 | PRCFSITE, PRCFQ, DIC (`3`) | VERIFIED |
| `PRCFACR` | 1922 | PRCFACR | `83` | `8,577` | 3 | PRCFSITE, %DTC, PRCFQ, DIC (`4`) | VERIFIED |
| `PRCFACX5` | 4415 | PRCFACX5 | `73` | `7,788` | 3 | DIC, PRCFQ, PRCFYN (`3`) | VERIFIED |
| `PRCFARRA` | 4416 | PRCFARRA | `188` | `19,718` | 3 | PRCFSITE, PRCFYN, PRCFACR, PRCFQ, DIC +5 more (`10`) | VERIFIED |
| `PRCFDA` | 4434 | PRCFDA | `236` | `22,951` | 3 | PRCFSITE, DIC, PRCFDA2, PRCFDE2, PRCFYN +8 more (`13`) | VERIFIED |
| `PRCFDBL` | 5633 | PRCFDBL | `160` | `18,805` | 3 | %DT, PRCFSITE, DIR, %ZTLOAD, PRCFQ +1 more (`6`) | VERIFIED |
| `PRCFDRET` | 4448 | PRCFDRET | `113` | `11,678` | 3 | PRCFSITE, DIC, PRCFQ, PRCFYN, PRCFDE1 (`5`) | VERIFIED |
| `PRCFFMO` | 1836 | PRCFFMO | `235` | `22,911` | 3 | PRCFSITE, DIC, %ZIS, PRCFFUA1, PRCFAC0J +9 more (`14`) | VERIFIED |
| `PRCFFMOM` | 1849 | PRCFFMOM | `291` | `28,748` | 3 | PRCFSITE, DIC, PRCHES5, PRCFFU, PRCHSF3 +26 more (`31`) | VERIFIED |
| `PRCFPR1` | 7575 | PRCFPR1 | `98` | `9,818` | 3 | %ZISS, PRCFSITE, DIR, %DTC, %ZIS +3 more (`8`) | VERIFIED |
| `PRCFQ1` | 1916, 4353, 4359, 4363, 4364, 4365, 4366, 4367, 4398, 4429, 4442, 4447, 9485 | PRCFQ1 | `62` | `7,599` | 3 | %DT, DICN (`2`) | VERIFIED |
| `PRCFSDR` | 14028 | PRCFSDR | `130` | `13,505` | 3 | XLFDT, DIR, DIC, %ZIS, %ZTLOAD +5 more (`10`) | VERIFIED |
| `PRCFSITE` | 1800, 1804, 1879, 1931, 2522, 4443 | PRCFSITE | `101` | `10,169` | 3 | %DTC, %DT, PRCFSI1, DIC, PRCPUX2 +3 more (`8`) | VERIFIED |
| `PRCFUOA` | 6685 | PRCFUOA | `67` | `6,438` | 3 | DIP (`1`) | VERIFIED |
| `PRCFUOM` | 4426 | PRCFUOM | `168` | `16,751` | 3 | DIR, PRCFSITE, %DT, DICD, %ZISC +4 more (`9`) | VERIFIED |
| `PRCFUOMS` | 4431 | PRCFUOMS | `67` | `6,453` | 3 | DIP (`1`) | VERIFIED |
| `PRCFVEX1` | 9855 | PRCFVEX1 | `137` | `17,547` | 3 | XMD, XMA1C (`2`) | VERIFIED |
| `PRCG237Q` | 11746 | PRCG237Q | `66` | `6,402` | 3 | PRCFYN, PRCFSITE, %DTC, PRCGPUTL, PRCGU +2 more (`7`) | VERIFIED |
| `PRCG238Q` | 11775 | PRCG238Q | `66` | `6,393` | 3 | PRCFYN, PRCFSITE, %DTC, PRCGPUTL, PRCGU +2 more (`7`) | VERIFIED |
| `PRCG239Q` | 13375 | PRCG239Q | `66` | `6,386` | 3 | PRCFYN, PRCFSITE, %DTC, PRCGPUTL, PRCGU +2 more (`7`) | VERIFIED |
| `PRCGARC` | 10098 | PRCGARC | `123` | `11,684` | 3 | %ZIS, PRCFSITE, DIR, PRCGU, %DT +2 more (`7`) | VERIFIED |
| `PRCGARCF` | 10097 | PRCGARCF | `64` | `6,197` | 3 | PRCFSITE, %DTC, PRCGPUTL, PRCFYN, PRCFQ (`5`) | VERIFIED |
| `PRCGARP` | 10099 | PRCGARP | `41` | `4,142` | 3 | PRCFYN, PRCFSITE, PRCGU (`3`) | VERIFIED |
| `PRCGPM` | 10096 | PRCGPM | `18` | `1,155` | 3 | PRCGPM1, %DTC, %ZTLOAD (`3`) | VERIFIED |
| `PRCH0A` | 1883, 10231, 10271 | PRCH0A | `12` | `1,000` | 3 | PRC0C (`1`) | VERIFIED |
| `PRCH4RPT` | 13676 | PRCH4RPT | `100` | `9,912` | 3 | PRCFSITE, DIR, %ZIS, %ZTLOAD, PRCH4RPT +3 more (`8`) | VERIFIED |
| `PRCHAMU1` | 9560 | PRCHAMU1 | `86` | `9,187` | 3 | PRCFSITE, DIC, PRCHSF3, PRCHQUE (`4`) | VERIFIED |
| `PRCHCARD` | 9566 | PRCHCARD | `97` | `9,540` | 3 | PRCFSITE, DIR, DIP (`3`) | VERIFIED |
| `PRCHCON1` | 10178 | PRCHCON1 | `177` | `18,864` | 3 | DIC, PRCSEB0, PRCSUT3, DIE, PRCSEB +7 more (`12`) | VERIFIED |
| `PRCHDAR` | 10623 | PRCHDAR | `114` | `11,665` | 3 | PRCFSITE, DIC, DIR, %ZIS, %ZISC +4 more (`9`) | VERIFIED |
| `PRCHDEL` | 9520 | PRCHDEL | `87` | `10,532` | 3 | %DTC, DIE (`2`) | VERIFIED |
| `PRCHDPO` | 11910 | PRCHDPO | `80` | `8,175` | 3 | DIR, %ZIS, %ZISC, %ZTLOAD, %DT +1 more (`6`) | VERIFIED |
| `PRCHDRG` | 5975 | PRCHDRG | `92` | `10,866` | 3 | DIC, DIE (`2`) | VERIFIED |
| `PRCHE1` | 1758 | PRCHE1 | `159` | `17,838` | 3 | PRCFSITE, XPAR, DIC, %RCR, DIR +4 more (`9`) | VERIFIED |
| `PRCHE2` | 1943 | PRCHE2 | `181` | `19,641` | 3 | PRCHE, PRCHPAT, PRCFYN, DICD, DIK +1 more (`6`) | VERIFIED |
| `PRCHED` | 4334 | PRCHED | `139` | `14,183` | 3 | DIC, PRCHCS3, PRCHCS6, DIE, PRCFSITE +1 more (`6`) | VERIFIED |
| `PRCHFCY` | 10229, 10621, 10625 | PRCHFCY | `84` | `9,275` | 3 | PRCSPC, DIR, DIC (`3`) | VERIFIED |
| `PRCHFGRP` | 7580 | PRCHFGRP | `92` | `10,866` | 3 | DIC, DIE (`2`) | VERIFIED |
| `PRCHFPD` | 2528, 2529, 2758, 2759, 4299, 4300, 4301, 4304, 4305 | PRCHFPD | `67` | `6,504` | 3 | %DT, DIP (`2`) | VERIFIED |
| `PRCHOV` | 9567 | PRCHOV | `123` | `13,151` | 3 | DICN, PRCFSITE, DIC, DIP (`4`) | VERIFIED |
| `PRCHQ3` | 10296 | PRCHQ3 | `154` | `18,139` | 3 | PRCHQ1C, DIC, DIE, DDS, %DTC (`5`) | VERIFIED |
| `PRCHQ5` | 10298 | PRCHQ5 | `180` | `21,067` | 3 | PRCHQ1C, DIC, DICN, DIQ1, DIE +4 more (`9`) | VERIFIED |
| `PRCHRAT9` | 7447 | PRCHRAT9 | `120` | `11,723` | 3 | PRCFSITE, PRCHRPT1, %DTC, DIR, %DT +2 more (`7`) | VERIFIED |
| `PRCHREC` | 1768, 10233, 10240 | PRCHREC | `249` | `24,936` | 3 | %DTC, PRCFSITE, PRCHUTL, PRCHPAT, PRCPAUTH +13 more (`18`) | VERIFIED |
| `PRCHRET` | 9565 | PRCHRET | `139` | `14,816` | 3 | PRCFSITE, DIC, PRCFQ, PRCHES5, DIE +1 more (`6`) | VERIFIED |
| `PRCHUPT` | 5985 | PRCHUPT | `97` | `9,540` | 3 | PRCFSITE, DIR, DIP (`3`) | VERIFIED |
| `PRCHUSER` | 9932 | PRCHUSER | `135` | `15,001` | 3 | PRCFSITE, DIC, DIE, DIK, DICN +3 more (`8`) | VERIFIED |
| `PRCHUTL` | 1760, 1805, 1847, 1848, 1884, 1889 | PRCHUTL | `154` | `16,799` | 3 | %DT, DIC, PRCFYN, PRCHSTAT, PRCPUX2 +6 more (`11`) | VERIFIED |
| `PRCHVEND` | 1915 | PRCHVEND | `81` | `8,393` | 3 | DIR, DIQ (`2`) | VERIFIED |
| `PRCMDOC` | 3094 | PRCMDOC | `1` | `0` | 0 | root not carried by the export | VERIFIED |
| `PRCMRD` | 3096 | PRCMRD | `1` | `0` | 0 | root not carried by the export | VERIFIED |
| `PRCMTR` | 3095 | PRCMTR | `1` | `0` | 0 | root not carried by the export | VERIFIED |
| `PRCNCMR` | 9946 | PRCNCMR | `148` | `18,312` | 3 | DIC, PRCNPRNT, DIE, XMB (`4`) | VERIFIED |
| `PRCNCOST` | 9968 | PRCNCOST | `58` | `5,321` | 3 | %ZIS, %ZTLOAD, %ZISC, DIQ1, %DT +1 more (`6`) | VERIFIED |
| `PRCNENG` | 9964 | PRCNENG | `119` | `13,707` | 3 | DIC, PRCNPRNT, DICN, DIE, PRCNUTL (`5`) | VERIFIED |
| `PRCNPPM` | 9948 | PRCNPPM | `158` | `19,007` | 3 | DIC, DIE, PRCNPRNT, PRCNMESG, XMB +1 more (`6`) | VERIFIED |
| `PRCNPRNT` | 9972 | PRCNPRNT | `108` | `12,367` | 3 | DIC, DICN, %ZIS, PRCNPR2, %ZISC (`5`) | VERIFIED |
| `PRCNPURG` | 9974 | PRCNPURG | `64` | `7,273` | 3 | DIR, %DTC, DIK (`3`) | VERIFIED |
| `PRCNRNK` | 9971 | PRCNRNK | `106` | `12,367` | 3 | DIC, PRCNPRNT, DIE (`3`) | VERIFIED |
| `PRCNSPL` | 9975 | PRCNSPL | `109` | `12,579` | 3 | DIC, PRCNPRNT, DICN, %RCR, DIK +1 more (`6`) | VERIFIED |
| `PRCNTICM` | 9950 | PRCNTICM | `157` | `18,840` | 3 | PRCNCMR, DIC, PRCNTIPR, DIE, ENFAUTL +1 more (`6`) | VERIFIED |
| `PRCNTICN` | 9947 | PRCNTICN | `106` | `12,522` | 3 | DIC, %DT, DICN, DIE (`4`) | VERIFIED |
| `PRCNTIED` | 9949 | PRCNTIED | `123` | `14,040` | 3 | DIC, PRCNTIPR, DICN, DIE (`4`) | VERIFIED |
| `PRCNTIRQ` | 9944 | PRCNTIRQ | `133` | `14,724` | 3 | %DTC, PRCFSITE, PRCNUTL, DIC, DICN +3 more (`8`) | VERIFIED |
| `PRCOER` | 10286 | PRCOER | `95` | `9,466` | 3 | %ZIS, %ZISS, VALM10, VALM1, DIR (`5`) | VERIFIED |
| `PRCORV` | 9689 | PRCORV | `122` | `11,397` | 3 | VALM10, VALM1, XQORM1, %ZIS, %ZISS +5 more (`10`) | VERIFIED |
| `PRCOSS3` | 1806 | PRCOSS3 | `62` | `7,171` | 3 | DIE (`1`) | VERIFIED |
| `PRCOVL` | 11174, 11175 | PRCOVL | `161` | `16,153` | 3 | %ZIS, %ZISS, VALM10, VALM1, XQORM1 +5 more (`10`) | VERIFIED |
| `PRCPAGP0` | 9441 | PRCPAGP0 | `116` | `11,663` | 3 | PRCPUSEL, PRCPAGPR, PRCPEGRP, PRCPAGPV, PRCPAGP1 +1 more (`6`) | VERIFIED |
| `PRCPAGS0` | 9427 | PRCPAGS0 | `66` | `5,519` | 3 | PRCPUSEL, PRCPUDPT, PRCPUX1, PRCPAGS1, PRCPUYN (`5`) | VERIFIED |
| `PRCPAWA0` | 9431 | PRCPAWA0 | `145` | `13,271` | 3 | PRCPUSEL, PRCPCUT1, PRCPUREP, DIR, %ZIS +5 more (`10`) | VERIFIED |
| `PRCPAWAP` | 9432 | PRCPAWAP | `107` | `11,352` | 3 | PRCPUSEL, %ZIS, %DT, %DTC, PRCPUYN +3 more (`8`) | VERIFIED |
| `PRCPAWR0` | 9433 | PRCPAWR0 | `88` | `8,907` | 3 | PRCPUSEL, PRCPAWAP, PRCPUYN, %ZIS, %ZTLOAD +6 more (`11`) | VERIFIED |
| `PRCPCASC` | 9448 | PRCPCASC | `108` | `11,229` | 3 | PRCPUSEL, PRCPCUT1, %ZIS, PRCPCED0, PRCPUREP +2 more (`7`) | VERIFIED |
| `PRCPCASK` | 9455 | PRCPCASK | `108` | `11,234` | 3 | PRCPUSEL, PRCPCUT1, %ZIS, PRCPCED0, PRCPUREP +2 more (`7`) | VERIFIED |
| `PRCPCDIC` | 9449 | PRCPCDIC | `108` | `11,199` | 3 | PRCPUSEL, PRCPCUT1, %ZIS, PRCPCED0, PRCPUREP +2 more (`7`) | VERIFIED |
| `PRCPCDIK` | 9456 | PRCPCDIK | `108` | `11,206` | 3 | PRCPUSEL, PRCPCUT1, %ZIS, PRCPCED0, PRCPUREP +2 more (`7`) | VERIFIED |
| `PRCPCRDC` | 9450 | PRCPCRDC | `103` | `10,297` | 3 | PRCPUSEL, PRCPCRU1, %ZIS, %ZTLOAD, PRCPUREP +6 more (`11`) | VERIFIED |
| `PRCPCRDK` | 9454 | PRCPCRDK | `103` | `10,318` | 3 | PRCPUSEL, PRCPCRU1, %ZIS, %ZTLOAD, PRCPUREP +6 more (`11`) | VERIFIED |
| `PRCPCRLO` | 9457 | PRCPCRLO | `95` | `9,283` | 3 | PRCPUSEL, PRCPUITM, %ZIS, %ZTLOAD, PRCPUX1 +4 more (`9`) | VERIFIED |
| `PRCPCROC` | 9472 | PRCPCROC | `99` | `9,620` | 3 | PRCPUSEL, PRCPCRU1, %ZIS, %ZTLOAD, %DT +5 more (`10`) | VERIFIED |
| `PRCPCSOR` | 9459 | PRCPCSOR | `208` | `21,393` | 3 | XPDUTL, PRCPUSEL, PRCPUDPT, PRCPUX1, %ZIS +10 more (`15`) | VERIFIED |
| `PRCPCSP` | 11776 | PRCPCSP | `93` | `9,729` | 3 | PRCPUSEL, PRCPUX1, PRCPUDPT, PRCPCSP1 (`4`) | VERIFIED |
| `PRCPE441` | 9475 | PRCPE441 | `114` | `11,918` | 3 | PRCPUSEL, PRCPUREP, PRCPUITM, DIE (`4`) | VERIFIED |
| `PRCPECPP` | 9416 | PRCPECPP | `134` | `14,725` | 3 | PRCPUSEL, PRCPUDPT, PRCPUITM, PRCPUX1, PRCPUYN +1 more (`6`) | VERIFIED |
| `PRCPECPS` | 9417 | PRCPECPS | `145` | `16,149` | 3 | PRCPUSEL, PRCPUDPT, PRCPUITM, PRCPUX1, PRCPUYN +3 more (`8`) | VERIFIED |
| `PRCPEGRP` | 9442 | PRCPEGRP | `132` | `14,483` | 3 | PRCPUSEL, DIC, DIE, PRCPUX2, DICN (`5`) | VERIFIED |
| `PRCPEILM` | 9379 | PRCPEILM | `147` | `15,220` | 3 | PRCPUSEL, PRCPUITM, VALM1, PRCPUX1, PRCPEIL0 +4 more (`9`) | VERIFIED |
| `PRCPEITD` | 9409 | PRCPEITD | `137` | `14,935` | 3 | PRCPUSEL, PRCPUDPT, PRCPUITM, PRCPEGRP, PRCPUX1 +2 more (`7`) | VERIFIED |
| `PRCPENLM` | 9391 | PRCPENLM | `153` | `15,611` | 3 | PRCPUSEL, PRCPUINV, PRCPUX1, PRCPENL1, PRCPENE1 +5 more (`10`) | VERIFIED |
| `PRCPESTO` | 9443 | PRCPESTO | `120` | `12,998` | 3 | PRCPUSEL, DIC, DIE, PRCPUX2 (`4`) | VERIFIED |
| `PRCPOPL` | 9473 | PRCPOPL | `134` | `13,946` | 3 | PRCPUSEL, PRCPUDPT, PRCPUX1, PRCPOPUS, PRCPUREP +4 more (`9`) | VERIFIED |
| `PRCPPOLM` | 9385 | PRCPPOLM | `99` | `9,517` | 3 | PRCPUSEL, PRCPCUT1, PRCPPOU1, %DT, PRCPUX1 +1 more (`6`) | VERIFIED |
| `PRCPRADJ` | 9462 | PRCPRADJ | `86` | `8,119` | 3 | PRCPUSEL, %DT, PRCPURS0, %ZIS, %ZTLOAD +5 more (`10`) | VERIFIED |
| `PRCPRAIR` | 9466 | PRCPRAIR | `105` | `10,553` | 3 | PRCPUSEL, PRCPRAIP, PRCPURS0, %ZIS, %ZTLOAD +6 more (`11`) | VERIFIED |
| `PRCPRALS` | 9474 | PRCPRALS | `115` | `11,126` | 3 | PRCPUSEL, DIR, PRCPURS4, PRCPUX2, %DT +7 more (`12`) | VERIFIED |
| `PRCPRAVL` | 9460 | PRCPRAVL | `109` | `11,107` | 3 | PRCPUSEL, PRCPRAVP, PRCPURS0, %ZIS, %ZTLOAD +7 more (`12`) | VERIFIED |
| `PRCPRCAT` | 9382 | PRCPRCAT | `102` | `10,280` | 3 | PRCPUSEL, PRCPUDPT, PRCPUX1, %DT, PRCPUYN +7 more (`12`) | VERIFIED |
| `PRCPRCFR` | 9467 | PRCPRCFR | `90` | `8,473` | 3 | PRCPUSEL, PRCPRCFP, PRCPURS0, %ZIS, %ZTLOAD +5 more (`10`) | VERIFIED |
| `PRCPRCOM` | 9381 | PRCPRCOM | `87` | `8,011` | 3 | PRCPUSEL, PRCPUX1, DIP, PRCPUDPT (`4`) | VERIFIED |
| `PRCPRCOS` | 9429 | PRCPRCOS | `68` | `6,134` | 3 | PRCPUSEL, %ZIS, %ZTLOAD, %DT, %DTC +4 more (`9`) | VERIFIED |
| `PRCPRCTA` | 9463 | PRCPRCTA | `88` | `8,191` | 3 | PRCPUSEL, PRCPRCTP, PRCPURS2, PRCPURS0, %ZIS +6 more (`11`) | VERIFIED |
| `PRCPRDCR` | 9464 | PRCPRDCR | `90` | `8,741` | 3 | PRCPUSEL, PRCPUINV, %ZIS, %ZTLOAD, PRCPRDC0 +1 more (`6`) | VERIFIED |
| `PRCPRDI0` | 9418 | PRCPRDI0 | `108` | `10,213` | 3 | PRCPUSEL, %DT, PRCPUREP, DIR, PRCPUYN +3 more (`8`) | VERIFIED |
| `PRCPRDIN` | 9424 | PRCPRDIN | `87` | `8,001` | 3 | PRCPUSEL, DIP, PRCPUDUE, %DT (`4`) | VERIFIED |
| `PRCPRDIS` | 11833 | PRCPRDIS | `142` | `15,761` | 3 | PRCPUSEL, PRCPUX1, PRCPUYN, %ZIS, %ZTLOAD +5 more (`10`) | VERIFIED |
| `PRCPRDOR` | 9414, 9438 | PRCPRDOR | `83` | `7,758` | 3 | PRCPUSEL, PRCPUREP, PRCPUYN, %ZIS, %ZTLOAD +1 more (`6`) | VERIFIED |
| `PRCPREME` | 9388 | PRCPREME | `86` | `7,961` | 3 | PRCPUSEL, DIP, %DT (`3`) | VERIFIED |
| `PRCPRGRA` | 9479 | PRCPRGRA | `83` | `7,821` | 3 | PRCPUSEL, PRCPUITM, PRCPUYN, PRCPUX1, %DTC (`5`) | VERIFIED |
| `PRCPRIIR` | 9404 | PRCPRIIR | `91` | `8,538` | 3 | PRCPUSEL, PRCPRIIP, PRCPURS0, %DT, %DTC +7 more (`12`) | VERIFIED |
| `PRCPRINQ` | 9476 | PRCPRINQ | `151` | `15,310` | 3 | PRCPUSEL, DIR, PRCPUYN, DIQ, PRCPUITM +7 more (`12`) | VERIFIED |
| `PRCPRINV` | 9395 | PRCPRINV | `85` | `8,043` | 3 | PRCPUSEL, PRCPUDPT, PRCPUX1, %ZIS, %ZTLOAD +5 more (`10`) | VERIFIED |
| `PRCPRISR` | 9461 | PRCPRISR | `91` | `8,404` | 3 | PRCPUSEL, PRCPRISP, PRCPRISS, PRCPURS0, %ZIS +3 more (`8`) | VERIFIED |
| `PRCPRIT0` | 9380 | PRCPRIT0 | `90` | `8,520` | 3 | PRCPUSEL, PRCPUDPT, PRCPUITM, %ZIS, %ZTLOAD +1 more (`6`) | VERIFIED |
| `PRCPRKWZ` | 9422 | PRCPRKWZ | `86` | `7,950` | 3 | PRCPUSEL, DIP, PRCPUX1 (`3`) | VERIFIED |
| `PRCPRLAS` | 9397 | PRCPRLAS | `86` | `7,964` | 3 | PRCPUSEL, DIP, PRCPUX1 (`3`) | VERIFIED |
| `PRCPRLDO` | 9482 | PRCPRLDO | `114` | `11,316` | 3 | PRCPUSEL, PRCPUYN, PRCPBAL3, %ZIS, %ZTLOAD +8 more (`13`) | VERIFIED |
| `PRCPRNON` | 9434 | PRCPRNON | `74` | `6,612` | 3 | PRCPUSEL, PRCPURS4, %ZIS, %ZTLOAD, %DT +4 more (`9`) | VERIFIED |
| `PRCPRPCR` | 9480 | PRCPRPCR | `103` | `10,149` | 3 | PRCPUSEL, PRCPURS0, PRCPUYN, %ZIS, %ZTLOAD +3 more (`8`) | VERIFIED |
| `PRCPRPDH` | 9430 | PRCPRPDH | `104` | `10,300` | 3 | PRCPUSEL, DIR, %DT, %DTC, PRCPUYN +5 more (`10`) | VERIFIED |
| `PRCPRPHP` | 9445 | PRCPRPHP | `92` | `9,472` | 3 | PRCPUSEL, PRCPUYN, PRCPEGRP, PRCPRPH1, %ZIS +1 more (`6`) | VERIFIED |
| `PRCPRPHW` | 9444 | PRCPRPHW | `119` | `12,331` | 3 | PRCPUSEL, PRCPUYN, DIR, %ZIS, %ZTLOAD +6 more (`11`) | VERIFIED |
| `PRCPRPIT` | 9428 | PRCPRPIT | `94` | `9,483` | 3 | PRCPUSEL, PRCPUTRS, %DT, PRCPUREP, PRCPUX1 +5 more (`10`) | VERIFIED |
| `PRCPRPKG` | 9426 | PRCPRPKG | `80` | `6,982` | 3 | PRCPUSEL, PRCPURS4, %ZIS, %ZTLOAD, PRCPRPK1 +2 more (`7`) | VERIFIED |
| `PRCPRPOS` | 9396 | PRCPRPOS | `86` | `7,956` | 3 | PRCPUSEL, DIP (`2`) | VERIFIED |
| `PRCPRQDR` | 9468 | PRCPRQDR | `87` | `8,210` | 3 | PRCPUSEL, PRCPRQDP, PRCPURS0, %ZIS, %ZTLOAD +5 more (`10`) | VERIFIED |
| `PRCPRSOH` | 9470 | PRCPRSOH | `133` | `13,406` | 3 | PRCPUSEL, PRCPURS2, %DTC, %DT, DIR +9 more (`14`) | VERIFIED |
| `PRCPRSSR` | 9469 | PRCPRSSR | `127` | `13,962` | 3 | PRCPUSEL, %DT, %DTC, PRCPRSSP, %ZIS +6 more (`11`) | VERIFIED |
| `PRCPRSTK` | 9393 | PRCPRSTK | `95` | `9,283` | 3 | PRCPUSEL, PRCPUITM, %ZIS, %ZTLOAD, PRCPUX1 +5 more (`10`) | VERIFIED |
| `PRCPRSUB` | 9465 | PRCPRSUB | `85` | `8,031` | 3 | PRCPUSEL, PRCPURS0, %ZIS, %ZTLOAD, PRCPUX1 +4 more (`9`) | VERIFIED |
| `PRCPRTRA` | 9398 | PRCPRTRA | `125` | `13,698` | 3 | PRCPUSEL, %DT, PRCPUYN, %ZIS, %ZTLOAD +4 more (`9`) | VERIFIED |
| `PRCPRUS1` | 9406 | PRCPRUS1 | `108` | `10,634` | 3 | PRCPUSEL, PRCPRUS2, %DT, %DTC, DIR +5 more (`10`) | VERIFIED |
| `PRCPRUSE` | 9405 | PRCPRUSE | `107` | `10,861` | 3 | PRCPUSEL, PRCPURS2, %DTC, %DT, PRCPURS4 +7 more (`12`) | VERIFIED |
| `PRCPRVSR` | 9437 | PRCPRVSR | `125` | `13,639` | 3 | PRCPUSEL, %DT, %DTC, %ZIS, %ZTLOAD +4 more (`9`) | VERIFIED |
| `PRCPSFR0` | 9483 | PRCPSFR0 | `108` | `11,258` | 3 | PRCPUSEL, GECSSTAA, %DT, PRCPUYN (`4`) | VERIFIED |
| `PRCPSMB0` | 9440 | PRCPSMB0 | `154` | `17,710` | 3 | PRCPUSEL, %ZIS, PRCPUITM, PRCPSMB1, PRCPUX1 +4 more (`9`) | VERIFIED |
| `PRCPSSQT` | 11965 | PRCPSSQT | `169` | `18,696` | 3 | PRCPUSEL, PRCPUREP, DIR, DIE, PRCPUITM +2 more (`7`) | VERIFIED |
| `PRCPUEMS` | 9415 | PRCPUEMS | `1` | `7` | 0 | none | VERIFIED |
| `PRCPUSEL` | 4100, 4114, 4200, 9378, 9384, 9386, 9392, 9394, 9399, 9400, 9401, 9411, 9412, 9413, 9421, 9423, 9425, 9458 | PRCPUSEL | `95` | `10,067` | 3 | PRCFSITE, PRCPUINV, DIC, %DT, %ZIS +1 more (`6`) | VERIFIED |
| `PRCPWDOR` | 9420 | PRCPWDOR | `85` | `8,312` | 3 | PRCPUSEL, %ZIS, %ZTLOAD, %DT, %DTC +5 more (`10`) | VERIFIED |
| `PRCPWDOU` | 9419 | PRCPWDOU | `97` | `9,294` | 3 | PRCPUSEL, %DT, %DTC, %ZIS, PRCPUYN +6 more (`11`) | VERIFIED |
| `PRCPWPLM` | 9410 | PRCPWPLM | `105` | `9,895` | 3 | PRCPUSEL, PRCPCUT1, PRCPUDPT, PRCPUYN, PRCPUX1 +3 more (`8`) | VERIFIED |
| `PRCPWPPL` | 9407 | PRCPWPPL | `100` | `9,586` | 3 | PRCPUSEL, PRCPCUT1, PRCPWPPB, PRCPUX1, PRCSDIC (`5`) | VERIFIED |
| `PRCPXDIS` | 9390 | PRCPXDIS | `59` | `6,256` | 3 | PRCPUSEL, %DT, %DTC, PRCPUYN, DIK (`5`) | VERIFIED |
| `PRCPXREC` | 9402 | PRCPXREC | `59` | `6,257` | 3 | PRCPUSEL, %DT, %DTC, PRCPUYN, DIK (`5`) | VERIFIED |
| `PRCPXTRA` | 9387 | PRCPXTRA | `59` | `6,257` | 3 | PRCPUSEL, %DT, %DTC, PRCPUYN, DIK (`5`) | VERIFIED |
| `PRCPXUSE` | 9389 | PRCPXUSE | `59` | `6,258` | 3 | PRCPUSEL, %DT, %DTC, PRCPUYN, DIK (`5`) | VERIFIED |
| `PRCRIA` | 9931 | PRCRIA | `114` | `11,205` | 3 | PRCRIA1, %ZIS, %ZTLOAD, DIQ, %ZISC +3 more (`8`) | VERIFIED |
| `PRCS` | 1862, 1885, 1887, 4174, 4175 | PRCS | `14` | `1,035` | 3 | %ZIS (`1`) | VERIFIED |
| `PRCSAPP` | 1793 | PRCSAPP | `169` | `17,198` | 3 | PRCSUT1, PRCSUT, DICN, PRCSAPP1, PRCSAPP2 +1 more (`6`) | VERIFIED |
| `PRCSCPY` | 9505 | PRCSCPY | `201` | `20,911` | 3 | PRCSDIC, XPAR, PRCSUT3, %DT, PRCSECP1 +7 more (`12`) | VERIFIED |
| `PRCSECP` | 4182 | PRCSECP | `242` | `25,354` | 3 | %DT, PRCSUT, PRCSDIC, PRCHJUTL, DIQ +13 more (`18`) | VERIFIED |
| `PRCSED1` | 4273 | PRCSED1 | `165` | `17,717` | 3 | PRCSED, PRCSDIC, DIE, DIC, PRCSUT3 +2 more (`7`) | VERIFIED |
| `PRCSEM` | 4277 | PRCSEM | `211` | `24,895` | 3 | PRCSEB0, PRCSUT, PRCSDIC, DIE, XMD +1 more (`6`) | VERIFIED |
| `PRCSOUT` | 5352 | PRCSOUT | `83` | `8,617` | 3 | PRCSUT, %DT, %DTC, %ZIS, %ZISC +1 more (`6`) | VERIFIED |
| `PRCSP1A2` | 9504 | PRCSP1A2 | `83` | `8,602` | 3 | PRCSUT, %DT, %DTC, PRCSES, %ZIS +2 more (`7`) | VERIFIED |
| `PRCSP1F` | 4274 | PRCSP1F | `151` | `14,849` | 3 | PRCSP1B, PRCSUT, DIP, PRCSEB0, PRCSDIC (`5`) | VERIFIED |
| `PRCSRIE` | 1864 | PRCSRIE | `170` | `18,761` | 3 | PRCSUT3, PRCSECP, DIC, %DTC, DIE +2 more (`7`) | VERIFIED |
| `PRCSRIG` | 1867 | PRCSRIG | `171` | `18,337` | 3 | PRCFSITE, PRCOSS3, DICN, DIC, PRCSUT2 +5 more (`10`) | VERIFIED |
| `PRCSRIP` | 1866 | PRCSRIP | `123` | `12,508` | 3 | DIC, %ZIS, %ZTLOAD, %DT, %DTC +4 more (`9`) | VERIFIED |
| `PRCSUT1` | 1869, 1870 | PRCSUT1 | `159` | `16,285` | 3 | PRCSRDIS, DIC1, PRCSUT, PRCSEB, DIP (`5`) | VERIFIED |
| `PRCSUT41` | 11826 | PRCSUT41 | `131` | `15,197` | 3 | DICN, DIK, DIR, DIE (`4`) | VERIFIED |
| `PRCTBAR` | 5609 | PRCTBAR | `86` | `9,006` | 3 | DIC, %ZIS, PRCTMES1, PRCTLAB, %ZISC +1 more (`6`) | VERIFIED |
| `PRCTLAB` | 5620 | PRCTLAB | `104` | `9,779` | 3 | DIC, PRCTQUES, DIS, DIP (`4`) | VERIFIED |
| `PRCTMAN` | 5612 | PRCTMAN | `98` | `10,507` | 3 | DIC, PRCTQUES, PRCTREAD, PRCTUTL, %DT +1 more (`6`) | VERIFIED |
| `PRCTREAD` | 5617 | PRCTREAD | `114` | `12,125` | 3 | %DTC, PRCTPRG, %ZIS, DIC, PRCTTI +6 more (`11`) | VERIFIED |
| `PRCTRED` | 5619 | PRCTRED | `93` | `10,919` | 3 | DIC, DIE, PRCTRCH (`3`) | VERIFIED |
| `PREF^PRCHQ1C` | 10319 | PRCHQ1C | `119` | `13,502` | 3 | %DTC, DIR, DIC, DICN, DIE (`5`) | VERIFIED |
| `PRF^PRCSP1` | 1789 | PRCSP1 | `191` | `18,604` | 3 | PRCSUT, PRCSDIC, PRCFYN, PRCSP1B, %ZTLOAD +6 more (`11`) | VERIFIED |
| `PRIMARY^PRCPRODA` | 13429 | PRCPRODA | `112` | `11,212` | 3 | PRCPUSEL, PRCPUX2, PRCPUX1, %DTC, %ZIS +6 more (`11`) | VERIFIED |
| `PRIM^PRCPRODM` | 13430 | PRCPRODM | `113` | `11,521` | 3 | PRCPRODS, %DT, %DTC, PRCPUREP, PRCPUSEL +6 more (`11`) | VERIFIED |
| `PRINT^PRCEFIS4` | 7567 | PRCEFIS4 | `169` | `16,925` | 3 | PRCELIQ, DIP, PRCEFIS5, PRCFYN, PRCFSITE +1 more (`6`) | VERIFIED |
| `PRINT^PRCFARRA` | 4422 | PRCFARRA | `188` | `19,718` | 3 | PRCFSITE, PRCFYN, PRCFACR, PRCFQ, DIC +5 more (`10`) | VERIFIED |
| `PRINT^PRCFARRT` | 4450 | PRCFARRT | `204` | `22,223` | 3 | PRCFARR, XMD, DIC, PRCFQ, PRCFSITE +1 more (`6`) | VERIFIED |
| `PRINT^RCRJRBDR` | 9627 | RCRJRBDR | `149` | `19,209` | 3 | %ZIS, %ZTLOAD, RCRJR, RCRJRBD, %DT +3 more (`8`) | VERIFIED |
| `PRNT^PRCSP1` | 6787 | PRCSP1 | `191` | `18,604` | 3 | PRCSUT, PRCSDIC, PRCFYN, PRCSP1B, %ZTLOAD +6 more (`11`) | VERIFIED |
| `PROJ^PRCSP1B` | 1792 | PRCSP1B | `178` | `17,975` | 3 | PRCSUT, DIP, %DT, %ZIS, %ZTLOAD +8 more (`13`) | VERIFIED |
| `PRO^PRCTUTL` | 5615 | PRCTUTL | `126` | `13,871` | 3 | DIC, DIE, DIM, DIQ (`4`) | VERIFIED |
| `PRT1^PRCBCC` | 4374 | PRCBCC | `142` | `14,821` | 3 | DIC, PRCFYN, PRCFQ, PRCBSA, DIE +1 more (`6`) | VERIFIED |
| `PRT1^PRCBSA` | 9490 | PRCBSA | `139` | `14,565` | 3 | DIC, PRCFYN, PRCFQ, DIE, DIP (`5`) | VERIFIED |
| `PRT2^PRCBCC` | 9489 | PRCBCC | `142` | `14,821` | 3 | DIC, PRCFYN, PRCFQ, PRCBSA, DIE +1 more (`6`) | VERIFIED |
| `PRTMSG^PRCHQ11` | 10303 | PRCHQ11 | `98` | `9,951` | 3 | DIC, DIR, DIP (`3`) | VERIFIED |
| `PRTRFQ^PRCHQ11` | 10316 | PRCHQ11 | `98` | `9,951` | 3 | DIC, DIR, DIP (`3`) | VERIFIED |
| `PRT^PRCHITM2` | 13144 | PRCHITM2 | `109` | `10,910` | 3 | DIQ, XUPARAM, DIP, DIR (`4`) | VERIFIED |
| `PRT^PRCNDISP` | 9978 | PRCNDISP | `86` | `10,352` | 3 | PRCNCMR, DIC, PRCNPRNT (`3`) | VERIFIED |
| `PRT^PRCSUT1` | 4215 | PRCSUT1 | `159` | `16,285` | 3 | PRCSRDIS, DIC1, PRCSUT, PRCSEB, DIP (`5`) | VERIFIED |
| `PURGE2^PRCFALOG` | 13589 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `PURGE^PRCFALOG` | 4326 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `PURGE^PRCFPR2` | 7576 | PRCFPR2 | `91` | `9,858` | 3 | PRCFSITE, DIR, %DTC, DIK, %DT +1 more (`6`) | VERIFIED |
| `QD^PRCFPR2` | 7577 | PRCFPR2 | `91` | `9,858` | 3 | PRCFSITE, DIR, %DTC, DIK, %DT +1 more (`6`) | VERIFIED |
| `QUE^PRCFDCIP` | 4433 | PRCFDCIP | `93` | `8,821` | 3 | DIP, PRCFQ, %DTC (`3`) | VERIFIED |
| `QUOTEVU^PRCHQ12` | 10304 | PRCHQ12 | `147` | `15,189` | 3 | DIC, DIR, DDBRT, %ZIS, %ZTLOAD +3 more (`8`) | VERIFIED |
| `R1^PRCHRP3` | 10266 | PRCHRP3 | `236` | `26,198` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `R2^PRCHRP3` | 10274 | PRCHRP3 | `236` | `26,198` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `RC` | 7719 | RC | `1` | `0` | 0 | root not carried by the export | VERIFIED |
| `RCAM` | 5488, 7707 | RCAM | `167` | `18,221` | 3 | DIC, DIE, RCAMADD, DIR, %DTC +6 more (`11`) | VERIFIED |
| `RCAMLET` | 3573 | RCAMLET | `92` | `10,858` | 3 | DIC, DIE (`2`) | VERIFIED |
| `RCCPW` | 8107 | RCCPW | `107` | `11,476` | 3 | RCMSITE, %DT, DIR, %ZTLOAD (`4`) | VERIFIED |
| `RCDPDEPT` | 12659 | RCDPDEPT | `150` | `17,678` | 3 | DIC, DIE, DIR (`3`) | VERIFIED |
| `RCFMCAF` | 9618 | RCFMCAF | `167` | `20,572` | 3 | DIR, %ZTLOAD, DIE, XMD (`4`) | VERIFIED |
| `RCFMOBR` | 9615, 9622 | RCFMOBR | `189` | `22,810` | 3 | %DT, RCMSITE, %DTC, XMD, DIR +2 more (`7`) | VERIFIED |
| `RCFMUDL` | 9612 | RCFMUDL | `79` | `7,747` | 3 | %ZISC, DIP, %DTC (`3`) | VERIFIED |
| `RCMSITE` | 3541, 3571, 3651, 7710, 9601, 9617 | RCMSITE | `154` | `16,262` | 3 | DIC, DIE, XLFDT, DIR, %DTC +2 more (`7`) | VERIFIED |
| `RCRCAL` | 10749 | RCRCAL | `121` | `12,480` | 3 | RCRCAL1, IBJTLA, XQORM1, VALM1, VALM10 +2 more (`7`) | VERIFIED |
| `RCRCRR` | 10748 | RCRCRR | `224` | `27,053` | 3 | DIR, %DT, RCMSITE, RCRCUTL, XMD +4 more (`9`) | VERIFIED |
| `RCRCRT1` | 3559, 3639, 3645 | RCRCRT1 | `164` | `19,616` | 3 | PRCAUPD, RCRCRT2, PRCAUTL, DIE, DIQ +4 more (`9`) | VERIFIED |
| `RCRCUTL` | 3644 | RCRCUTL | `74` | `9,354` | 3 | DIC, PRCAUTL, VADPT (`3`) | VERIFIED |
| `RCRCVL` | 10747 | RCRCVL | `119` | `12,426` | 3 | RCRCVL1, IBJTLA, XQORM1, VALM1, VALM10 +2 more (`7`) | VERIFIED |
| `RCRJRBDT` | 9628 | RCRJRBDT | `141` | `18,170` | 3 | DIR, RCRJR, RCRJRBD, %DT (`4`) | VERIFIED |
| `RCRJRCO` | 10643 | RCRJRCO | `178` | `23,052` | 3 | RCRJR, RCRJRBD, %DT, %ZTLOAD, RCMSITE +1 more (`6`) | VERIFIED |
| `RCRJRDEP` | 10753 | RCRJRDEP | `114` | `13,054` | 3 | RCRJRTRA, %ZIS, %ZTLOAD, RCMSITE, %DT +4 more (`9`) | VERIFIED |
| `RCRJRTRA` | 10212 | RCRJRTRA | `89` | `9,716` | 3 | %ZIS, %ZTLOAD, RCRJRCOT, RCRJRTR1, %ZISC +2 more (`7`) | VERIFIED |
| `RCRPDR` | 15036, 15037 | RCRPDR | `193` | `23,770` | 3 | RCRPRPU, RCTCSJR, %ZIS, %ZTLOAD, RCAMADD +6 more (`11`) | VERIFIED |
| `RCTRAN` | 8514 | RCTRAN | `119` | `12,414` | 3 | RCEVUTL1, DIC, %ZIS, %ZISC, %ZTLOAD +4 more (`9`) | VERIFIED |
| `RCWROFF` | 3619, 3624, 3625, 7725 | RCWROFF | `184` | `22,906` | 3 | RCBEUBIL, RCBEUTRA, PRCAACC, %DT, RCAMFN01 +3 more (`8`) | VERIFIED |
| `RCXFMSCR` | 12660 | RCXFMSCR | `196` | `24,245` | 3 | PRCAACC, RCMSNUM, RCFN01, RCXFMSC1, RCBEUTRA (`5`) | VERIFIED |
| `RCXFMSPR` | 10628 | RCXFMSPR | `35` | `3,030` | 3 | %ZIS, %ZTLOAD, %DT, %DTC, %ZISC (`5`) | VERIFIED |
| `RCY215A` | 12658 | RCY215A | `129` | `14,153` | 3 | %ZIS, %ZTLOAD, %DT, %DTC, %ZISC +3 more (`8`) | VERIFIED |
| `RCYPAY` | 10655 | RCYPAY | `102` | `10,931` | 3 | DIR, DIC, %ZIS, %ZTLOAD, %ZISC +2 more (`7`) | VERIFIED |
| `REA^PRCB1A2` | 4378 | PRCB1A2 | `87` | `9,834` | 3 | PRCFSITE, PRC0B1, PRCB1A (`3`) | VERIFIED |
| `REA^PRCBCC` | 4368 | PRCBCC | `142` | `14,821` | 3 | DIC, PRCFYN, PRCFQ, PRCBSA, DIE +1 more (`6`) | VERIFIED |
| `REA^PRCBSA` | 9488 | PRCBSA | `139` | `14,565` | 3 | DIC, PRCFYN, PRCFQ, DIE, DIP (`5`) | VERIFIED |
| `RECHARGE^PRCFDE3` | 4440 | PRCFDE3 | `183` | `18,377` | 3 | PRCFSITE, DIC, DIR, PRCFQ, PRCFDE1 +7 more (`12`) | VERIFIED |
| `REGENWR^RCXFMSW1` | 9614 | RCXFMSW1 | `207` | `24,683` | 3 | RCDPTPLM, PRCAACC, RCMSNUM, PRCAFBD1, RCXFMSC1 +4 more (`9`) | VERIFIED |
| `REMFLAG^PRCPOPR` | 11832 | PRCPOPR | `178` | `20,143` | 3 | PRCPOPER, PRCPOPL, PRCPOPU, %DTC, PRCPUX1 +6 more (`11`) | VERIFIED |
| `REOPEN^PRCEFIS` | 7565 | PRCEFIS | `106` | `10,934` | 3 | DIR, PRCFQ, PRCH58, PRCHSTAT, PRCFSITE (`5`) | VERIFIED |
| `REPL^PRCSRIE1` | 1893 | PRCSRIE1 | `167` | `19,214` | 3 | PRCOSS3, DIC, XPAR, DIE, DICN +4 more (`9`) | VERIFIED |
| `REPORT^RCDMC90U` | 10638 | RCDMC90U | `209` | `24,610` | 3 | XMD, %DTC, DIR, DIP, DIC (`5`) | VERIFIED |
| `REPRINT^PRCFALOG` | 4325 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `REP^PRCFDSUS` | 4441 | PRCFDSUS | `168` | `16,608` | 3 | PRCFDCI, PRCFQ, %DTC, DIWW, DIC +3 more (`8`) | VERIFIED |
| `REP^PRCSED` | 1797 | PRCSED | `166` | `17,848` | 3 | PRCSUT, DIE, PRCSUT3, PRCSUT1, PRCSCK +3 more (`8`) | VERIFIED |
| `REQ^PRCHMA` | 4315, 9569 | PRCHMA | `240` | `25,053` | 3 | PRCHMA1, PRCFSITE, PRCHAMU, PRCHES5, PRCHAMXB +14 more (`19`) | VERIFIED |
| `RETRANS^PRCFALOG` | 9484 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `RETRANS^PRCFARRQ` | 4419 | PRCFARRQ | `128` | `14,091` | 3 | PRCFYN, PRCFQ, %ZTLOAD, DIC, DIE +2 more (`7`) | VERIFIED |
| `RETRANS^PRCHJS07` | 14196 | PRCHJS07 | `171` | `19,975` | 3 | DIC, DIR, PRCHJS01, XLFDT, PRCSD12 (`5`) | VERIFIED |
| `RETRANS^PRCHQ8` | 10299 | PRCHQ8 | `119` | `12,670` | 3 | DIC, DIR, DIP, PRCHQ4A (`4`) | VERIFIED |
| `RRR^RCRCRR` | 10203 | RCRCRR | `224` | `27,053` | 3 | DIR, %DT, RCMSITE, RCRCUTL, XMD +4 more (`9`) | VERIFIED |
| `RRV^PRCNPEDT` | 9982 | PRCNPEDT | `123` | `14,052` | 3 | DIC, PRCNPRNT, DICN, DIE, PRCNTIPR (`5`) | VERIFIED |
| `RSND864^PRCHQ8` | 10311 | PRCHQ8 | `119` | `12,670` | 3 | DIC, DIR, DIP, PRCHQ4A (`4`) | VERIFIED |
| `RT^PRCFACR5` | 1923 | PRCFACR5 | `86` | `8,627` | 3 | PRCFSITE, PRCFQ, PRCFACR, DIC, PRCFYN (`5`) | VERIFIED |
| `S1^PRCH442` | 10239 | PRCH442 | `215` | `24,015` | 3 | DIC, PRC0B, PRC0C, PRCSUT, PRCH410 +7 more (`12`) | VERIFIED |
| `S2^PRCH442` | 10232 | PRCH442 | `215` | `24,015` | 3 | DIC, PRC0B, PRC0C, PRCSUT, PRCH410 +7 more (`12`) | VERIFIED |
| `SELECT^PRCNTIPP` | 9951, 9965 | PRCNTIPP | `136` | `15,023` | 3 | PRCNFAP, DIC, PRCNTIPR, DIE, DICN +2 more (`7`) | VERIFIED |
| `SERVER^PRCAMDS` | 14082 | PRCAMDS | `145` | `17,989` | 3 | XMRENT, XUPROD, DIC, DIE (`4`) | VERIFIED |
| `SERVER^PRCOSRV` | 5979 | PRCOSRV | `104` | `13,333` | 3 | PRCOSRV1, %ZTLOAD, XMD, %DTC, XMA1C (`5`) | VERIFIED |
| `SERVER^PRCOSRV2` | 8638 | PRCOSRV2 | `108` | `13,868` | 3 | PRCOSRV3, %ZTLOAD, XMD, %DTC, XMA1C (`5`) | VERIFIED |
| `SER^PRCNRPT` | 9961 | PRCNRPT | `67` | `6,440` | 3 | DIP (`1`) | VERIFIED |
| `SHOW^RCXFMSUR` | 10755 | RCXFMSUR | `187` | `22,711` | 3 | IBRFN, RCXFMSUF, DIE, VADPT, DGMTUB +5 more (`10`) | VERIFIED |
| `SINGLE^PRCFARRQ` | 4420 | PRCFARRQ | `128` | `14,091` | 3 | PRCFYN, PRCFQ, %ZTLOAD, DIC, DIE +2 more (`7`) | VERIFIED |
| `SITE^RCRCXMS` | 10750 | RCRCXMS | `282` | `32,940` | 3 | DICN, DIE, XLFDT, RCMSITE, DIK +7 more (`12`) | VERIFIED |
| `SOAR^PRCFD8L` | 10536 | PRCFD8L | `65` | `6,734` | 3 | DIQ1, %DTC, XLFDT, DIR (`4`) | VERIFIED |
| `SSS^PRCPAGSS` | 11835 | PRCPAGSS | `116` | `13,135` | 3 | PRCPUDPT, PRCPUX1, PRCPAGS1, XMB (`4`) | VERIFIED |
| `START1^PRCHRP5` | 10252 | PRCHRP5 | `96` | `9,770` | 3 | PRCFSITE, DIR, %ZIS, %ZISC, %ZTLOAD +2 more (`7`) | VERIFIED |
| `START^PRCHQM1` | 10305 | PRCHQM1 | `151` | `16,425` | 3 | DIR, DIC, %ZIS, %ZISC, %ZTLOAD +8 more (`13`) | VERIFIED |
| `START^PRCHQRP3` | 10306 | PRCHQRP3 | `79` | `8,555` | 3 | DIC, %ZIS, %ZISC, %ZTLOAD, %DT +1 more (`6`) | VERIFIED |
| `START^PRCHQRP4` | 10307 | PRCHQRP4 | `79` | `8,555` | 3 | DIC, %ZIS, %ZISC, %ZTLOAD, %DT +1 more (`6`) | VERIFIED |
| `START^PRCHQRP6` | 10308 | PRCHQRP6 | `98` | `9,942` | 3 | DIR, DIC, DIP (`3`) | VERIFIED |
| `START^PRCHRP10` | 10259 | PRCHRP10 | `96` | `9,731` | 3 | PRCFSITE, DIR, %ZIS, %ZISC, %ZTLOAD +2 more (`7`) | VERIFIED |
| `START^PRCHRP2` | 10250 | PRCHRP2 | `34` | `2,840` | 3 | %ZIS, %ZISC, %ZTLOAD, %DT (`4`) | VERIFIED |
| `START^PRCHRP4` | 10251 | PRCHRP4 | `61` | `5,728` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +1 more (`6`) | VERIFIED |
| `START^PRCHRP5` | 10253 | PRCHRP5 | `96` | `9,770` | 3 | PRCFSITE, DIR, %ZIS, %ZISC, %ZTLOAD +2 more (`7`) | VERIFIED |
| `START^PRCHRP6` | 10254 | PRCHRP6 | `96` | `9,727` | 3 | PRCFSITE, DIR, %ZIS, %ZISC, %ZTLOAD +2 more (`7`) | VERIFIED |
| `START^PRCHRP7` | 10255 | PRCHRP7 | `61` | `5,775` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DTC +1 more (`6`) | VERIFIED |
| `START^PRCHRP8` | 10256 | PRCHRP8 | `96` | `9,724` | 3 | PRCFSITE, DIR, %ZIS, %ZISC, %ZTLOAD +2 more (`7`) | VERIFIED |
| `START^PRCHRP9` | 10257 | PRCHRP9 | `61` | `5,746` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +1 more (`6`) | VERIFIED |
| `START^PRCHURP` | 10230 | PRCHURP | `110` | `11,428` | 3 | PRCFSITE, DIR, DIC, %ZIS, %ZISC +3 more (`8`) | VERIFIED |
| `START^PRCOPHA` | 7036 | PRCOPHA | `126` | `14,094` | 3 | PRCFSITE, PRCHPAT, DICN, DIE (`4`) | VERIFIED |
| `START^PRCSQR` | 1788 | PRCSQR | `127` | `13,896` | 3 | PRCSUT, %ZIS, %ZISC, %ZTLOAD, %DT +4 more (`9`) | VERIFIED |
| `START^PRCSREC4` | 9562 | PRCSREC4 | `131` | `15,077` | 3 | DICN, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `START^RCRJRCOU` | 14607 | RCRJRCOU | `264` | `34,099` | 3 | VAUTOMA, RCTCSJR, %ZIS, %ZTLOAD, XLFDT +15 more (`20`) | VERIFIED |
| `START^RCVCR1` | 14918 | RCVCR1 | `184` | `22,677` | 3 | %ZIS, DIC, VADPT, DIR, DIQ +4 more (`9`) | VERIFIED |
| `STATMNT^RCCPCPS` | 15111 | RCCPCPS | `294` | `35,287` | 3 | DIQ, DICRW, PRCAGU, %DT, %DTC +17 more (`22`) | VERIFIED |
| `STR1^PRCHRP10` | 10276 | PRCHRP10 | `96` | `9,731` | 3 | PRCFSITE, DIR, %ZIS, %ZISC, %ZTLOAD +2 more (`7`) | VERIFIED |
| `STR2^PRCHRP10` | 10277 | PRCHRP10 | `96` | `9,731` | 3 | PRCFSITE, DIR, %ZIS, %ZISC, %ZTLOAD +2 more (`7`) | VERIFIED |
| `STRT1^PRCHRP7` | 10290 | PRCHRP7 | `61` | `5,775` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DTC +1 more (`6`) | VERIFIED |
| `STRT^PRCHRP7` | 10285 | PRCHRP7 | `61` | `5,775` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DTC +1 more (`6`) | VERIFIED |
| `STRT^PRCHRP9` | 10278 | PRCHRP9 | `61` | `5,746` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +1 more (`6`) | VERIFIED |
| `ST^PRCHITM3` | 14826 | PRCHITM3 | `179` | `21,870` | 3 | DIR, %ZISH, XUAF4, XUPARAM, %ZTLOAD +2 more (`7`) | VERIFIED |
| `ST^PRCHITM6` | 14829 | PRCHITM6 | `193` | `23,189` | 3 | DIR, %ZISH, %ZTLOAD, XUAF4, XUPARAM +4 more (`9`) | VERIFIED |
| `SUBCP^PRCSP1B` | 1891 | PRCSP1B | `178` | `17,975` | 3 | PRCSUT, DIP, %DT, %ZIS, %ZTLOAD +8 more (`13`) | VERIFIED |
| `SUBTOT^PRCSP1A1` | 9503 | PRCSP1A1 | `139` | `14,575` | 3 | %ZIS, DICN, %ZISC, PRCSUT, DIP +1 more (`6`) | VERIFIED |
| `SUB^PRCSP1C1` | 1810 | PRCSP1C1 | `101` | `10,018` | 3 | %ZIS, %ZTLOAD, PRCSUT, PRCSAPP1, %DT +2 more (`7`) | VERIFIED |
| `T1358I^PRCFFER` | 9525 | PRCFFER | `46` | `3,909` | 3 | PRCFQ (`1`) | VERIFIED |
| `T1358R^PRCFFER` | 9527 | PRCFFER | `46` | `3,909` | 3 | PRCFQ (`1`) | VERIFIED |
| `TARI^PRCFFER` | 11462 | PRCFFER | `46` | `3,909` | 3 | PRCFQ (`1`) | VERIFIED |
| `TARR^PRCFFER` | 11461 | PRCFFER | `46` | `3,909` | 3 | PRCFQ (`1`) | VERIFIED |
| `TASKMAN^PRCPSMB0` | 9446 | PRCPSMB0 | `154` | `17,710` | 3 | PRCPUSEL, %ZIS, PRCPUITM, PRCPSMB1, PRCPUX1 +4 more (`9`) | VERIFIED |
| `TASKSET^PRCPUBAL` | 7542 | PRCPUBAL | `169` | `21,062` | 3 | %DTC, DICN, PRCPUDUE, DIE, PRCPUX1 +1 more (`6`) | VERIFIED |
| `TCSP^RCMSITE` | 14822 | RCMSITE | `154` | `16,262` | 3 | DIC, DIE, XLFDT, DIR, %DTC +2 more (`7`) | VERIFIED |
| `TEMPT^PRCSP1B` | 1791 | PRCSP1B | `178` | `17,975` | 3 | PRCSUT, DIP, %DT, %ZIS, %ZTLOAD +8 more (`13`) | VERIFIED |
| `TESTN^PRCMTR` | 3098 | PRCMTR | `1` | `0` | 0 | root not carried by the export | VERIFIED |
| `TOR^PRCSP1D` | 1944 | PRCSP1D | `153` | `16,565` | 3 | PRCSUT, PRC0B2, PRCB0B, PRCSEZZ, DIC +2 more (`7`) | VERIFIED |
| `TPOI^PRCFFER` | 9524 | PRCFFER | `46` | `3,909` | 3 | PRCFQ (`1`) | VERIFIED |
| `TPOR^PRCFFER` | 9526 | PRCFFER | `46` | `3,909` | 3 | PRCFQ (`1`) | VERIFIED |
| `TPVI^PRCFDPV` | 9529 | PRCFDPV | `46` | `3,879` | 3 | PRCFQ (`1`) | VERIFIED |
| `TPVR^PRCFDPV` | 9494 | PRCFDPV | `46` | `3,879` | 3 | PRCFQ (`1`) | VERIFIED |
| `TRANSMIT^PRCFALOG` | 4298 | PRCFALOG | `128` | `11,910` | 3 | PRCFAC, PRCFAC2, PRCFACR4, PRCFACR3, PRCFACG +7 more (`12`) | VERIFIED |
| `TRV^PRCNPEDT` | 9981 | PRCNPEDT | `123` | `14,052` | 3 | DIC, PRCNPRNT, DICN, DIE, PRCNTIPR (`5`) | VERIFIED |
| `TSS^PRCSP1` | 1930 | PRCSP1 | `191` | `18,604` | 3 | PRCSUT, PRCSDIC, PRCFYN, PRCSP1B, %ZTLOAD +6 more (`11`) | VERIFIED |
| `TS^PRCSP1` | 1786 | PRCSP1 | `191` | `18,604` | 3 | PRCSUT, PRCSDIC, PRCFYN, PRCSP1B, %ZTLOAD +6 more (`11`) | VERIFIED |
| `UNPAID^PRCHRP3` | 10258 | PRCHRP3 | `236` | `26,198` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `UR1^PRCHRP3` | 10267 | PRCHRP3 | `236` | `26,198` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `UR2^PRCHRP3` | 10275 | PRCHRP3 | `236` | `26,198` | 3 | PRCFSITE, %ZIS, %ZISC, %ZTLOAD, %DT +6 more (`11`) | VERIFIED |
| `USERIN^PRCSUT41` | 9652 | PRCSUT41 | `131` | `15,197` | 3 | DICN, DIK, DIR, DIE (`4`) | VERIFIED |
| `USR^PRCNSTAT` | 9943 | PRCNSTAT | `67` | `6,447` | 3 | DIP (`1`) | VERIFIED |
| `VIEW^PRCFDCI1` | 4449 | PRCFDCI1 | `149` | `14,912` | 3 | PRCFDE, PRCFSITE, DIC, PRCFDSOD, PRCFDE2 +4 more (`9`) | VERIFIED |
| `V^PRCBCS` | 4381 | PRCBCS | `145` | `14,561` | 3 | PRCFSITE, PRC0B2, PRC0C, PRCFALCK, PRC0B1 +2 more (`7`) | VERIFIED |
| `ZERO^PRCHCD0` | 10280 | PRCHCD0 | `1` | `52` | 0 | none | VERIFIED |

The distribution the table shows is worth one paragraph, because it is what the later estimation reads. A closure at depth `3` is not a small object: across the `670` rows the routine count has a median of `127` and a maximum of `418`, the line count a median of `13,663` and a maximum of `58,561`, and the rows hold `92,534` routines and `9,975,843` lines between them — more than twice the export's `4,192,997` lines, because one FileMan or Kernel routine stands in hundreds of closures. The `frontier_at_limit` column of the file, not reproduced above, is non-zero on `831` of its `840` rows, which states that the cap and not exhaustion stopped the walk; that is one figure for the whole table, so it is stated here rather than in `670` cells. Derivation: the `routine_count`, `line_count` and `frontier_at_limit` columns of `closures.csv`, counted over its rows.

### 4.4 The worked closure of the ported option

The one closure this blueprint uses as evidence in its own right is the exercised one, and it is worked here in full. `EN3^PRCHRPT` is the entry point of option 1901 (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`) and of option 10270 (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`), and of option 1803; each record's field 25 holds `EN3^PRCHRPT`, and all three therefore share the single row that entry point occupies in section 4.3.

| Routine | Lines of M | Its place in the closure, cited | Tag |
|---|---:|---|---|
| `PRCHRPT` | `139` | the entry routine: `Packages/IFCAP/Routines/PRCHRPT.m:70-75` is the `EN3` display block the option enters, `D ST`, then `EN30 D PO` and `D ^PRCHDP1` | VERIFIED |
| `PRCFSITE` | `54` | `Packages/IFCAP/Routines/PRCHRPT.m:6` — `D ^PRCFSITE`, from the `ST` tag that every branch of the routine runs first | VERIFIED |
| `PRCHPAT` | `88` | `Packages/IFCAP/Routines/PRCHRPT.m:13` — `D EN3^PRCHPAT`, from `PO`, the lookup the display loop sits on | VERIFIED |
| `PRCHDP1` | `72` | `Packages/IFCAP/Routines/PRCHRPT.m:74` — `S D0=PRCHPO D ^PRCHDP1,K`, the display itself | VERIFIED |
| `PRCHDP2` | `102` | `Packages/IFCAP/Routines/PRCHDP1.m:64` — `G ^PRCHDP2`, the second half of the display | VERIFIED |
| **Total** | **`455`** | five routines, which is the figure `measure_callgraph.py` asserts on every run (`blueprint/tools/understand/measure_callgraph.py:176-183`) | VERIFIED |

All five routines are also inside the `207` routines of the static closure of the same entry point, since `PRCFSITE`, `PRCHPAT` and `PRCHDP1` are direct callees of `PRCHRPT` and `PRCHDP2` is a direct callee of `PRCHDP1`; the static closure adds `202` further routines reached through the branches those five call, which is why the two figures differ by an order of magnitude and why each is stated with the method that produced it. The exercised figure is the one the blueprint's tier classification uses; the static figure is the one section 4.3 tabulates.

## 5 The two maps, as diagrams

Both diagrams below restate tables that precede them — section 2.2 for the package directions and section 4.4 for the closure — and neither adds a node or an edge the tables do not already hold. Each is a `flowchart` whose nodes are named without punctuation and whose labels are quoted, and neither uses a `subgraph`, so there is no subgraph to leave unclosed.

The five packages, with the edge count on each direction:

```mermaid
flowchart LR
    IFCAP["IFCAP - 1640 routines"]
    KERNEL["Kernel - 940 routines"]
    FILEMAN["VA FileMan - 861 routines"]
    HL7["Health Level Seven - 268 routines"]
    WSC["Web Services Client - 19 routines"]
    IFCAP -->|"3721"| FILEMAN
    IFCAP -->|"221"| KERNEL
    IFCAP -->|"29"| HL7
    KERNEL -->|"867"| FILEMAN
    KERNEL -->|"50"| HL7
    KERNEL -->|"5"| WSC
    HL7 -->|"395"| KERNEL
    HL7 -->|"191"| FILEMAN
    FILEMAN -->|"51"| KERNEL
    WSC -->|"27"| FILEMAN
    WSC -->|"17"| KERNEL
```

The exercised closure of the ported option, with the call that enters each routine:

```mermaid
flowchart TB
    OPT["option 1901 PRCH DISPLAY PO, option 10270 PRCH DISPLAY DELIVERY ORDER"]
    EN3["EN3 label of PRCHRPT"]
    ST["ST label of PRCHRPT"]
    PO["PO label of PRCHRPT"]
    SITE["PRCFSITE"]
    PAT["PRCHPAT"]
    DP1["PRCHDP1"]
    DP2["PRCHDP2"]
    OPT --> EN3
    EN3 -->|"PRCHRPT line 72"| PO
    EN3 -->|"PRCHRPT line 71"| ST
    ST -->|"PRCHRPT line 6"| SITE
    PO -->|"PRCHRPT line 13"| PAT
    PO -->|"PRCHRPT line 74"| DP1
    DP1 -->|"PRCHDP1 line 64"| DP2
```

A reader who cannot render Mermaid loses nothing: the eleven directions with their counts and citations are the table in section 2.2, and the five routines of the closure, with the call that enters each, are the table in section 4.4, which carries a live citation for every one of them.

## 6 What this document does not cover

Five subjects belong to other artifacts, and none of them is anticipated here. The interfaces are artifact 06's: no remote procedure, HL7 message type, web-service contract or bridge endpoint appears in this document, and an edge to a Kernel routine is a call and not an interface contract. The business rules are artifact 07's: this document records that a routine reads `^PRC(442,…)` and not what the read enforces, and it names no rule identifier. The security review is artifact 08's: a write site cited in section 3 is cited as behaviour, not as a weakness, and no finding, severity or trust boundary appears here. The read-only or writing marking of an option is artifact 04's, taken there from a write scan of the option's own closure, and section 3 classifies global roots per package rather than per option so that the two do not answer the same question twice. The target state, the gap analysis, the work breakdown, the sequencing and any judgement about a coupling recorded above are the plan artifacts', and no row of this document proposes a port, an order of work or a price. What remains outside all five is deliberate as well: a routine is described only by the lines cited for it, a package only by its measured counts, and no session of any option is described — the one session this set draws is artifact 03's.
