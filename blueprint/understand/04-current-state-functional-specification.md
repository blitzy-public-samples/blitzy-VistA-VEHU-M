# 04 Current-state functional specification (P1-05)

This document states what each of the `205` registered packages provides, and records one entry for every IFCAP-prefixed menu option of type R or of type A — `774` of them — giving its identity, the routine it enters and a read-only or writing marking that carries its evidence in the adjacent column. It is the functional map of the checkout at base commit `3c2d7157`, written from the source and from the committed measurement batch, with no instruction, no target-state design and no judgement about what is worth building.

## Purpose and scope

The unit of account is a row. A **package row** is a registered package: the `205` rows of `Packages.csv` whose first field is non-empty, each stated with its directory, the first of its registered prefixes, the files the registry assigns it, its measured size and, for the packages the rest of this blueprint leans on, a live routine citation and a statement of what the package provides. An **option row** is an IFCAP-prefixed menu option of type R (report) or type A (action): every such option in `blueprint/understand/data/options.csv`, each stated with its IEN, name, type, entry action, action, entry point and an access marking whose evidence sits beside it.

Two questions are answered here and a third is not. The first question is what a package provides, answered from the registry, the package directories and one routine header per package. The second is whether an option's code reads or writes, answered by a write scan of the option's routine closure under the rule section 3.1 states in full. The third question — whether the branch a session actually exercises writes — is answered for one option only, by the source contract of the ported option, and section 3.6 states why the closure scan cannot answer it for the other `773`.

The boundary is fixed by the other artifacts of the set. The routine layout and the namespace convention are artifact 02's; the routine-to-routine edges, the package rollups and the option closures are artifact 05's, and this document quotes their closures rather than re-deriving them; the interface catalogue is artifact 06's; the business rules are artifact 07's; the security review is artifact 08's; and the target state and every Step 3 artifact are outside this step. Section 6 states that boundary once, with the reason for each omission.

## Sources read

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The package registry | `Packages.csv` | read directly: the header row, the `205` rows with a non-empty first field, their continuation rows, and the IFCAP row at `Packages.csv:971` | the package table's names, directories, prefixes and registered file numbers and names | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly: `Packages/Kernel/Globals/19+OPTION.zwr:14455`, `:14462`, `:14687-14693` and `:81148-81154` | the two option records of section 4 and the menu placement of option 1901 | VERIFIED |
| The IFCAP routines | `Packages/IFCAP/Routines/*.m` | read directly: every routine of every option closure, line by line, through the write scan of section 3.1, and the header of `Packages/IFCAP/Routines/PRCHPAT.m:1` for the package row | the write sites the Evidence column cites, and the statement of what IFCAP provides | VERIFIED |
| The option census | `blueprint/understand/data/options.csv` | read directly: all `1,035` data rows over the columns `ien`, `name`, `menu_text`, `type`, `entry_action`, `action`, `entry_point`, `entry_field` and `package_ien`; option 1901 at `blueprint/understand/data/options.csv:95` and option 10270 at `blueprint/understand/data/options.csv:838` | the first six columns of every option row and the `774`-row population | VERIFIED |
| The option closures | `blueprint/understand/data/closures.csv` | read directly: all `840` rows, option 1901 at `blueprint/understand/data/closures.csv:86` | each entry point's root routine, depth limit, routine count, line count and `root_exists` flag | VERIFIED |
| The call edges | `blueprint/understand/data/call-edges.csv` | read directly: the header, the `193,183` data rows, the `31,185` distinct callers and the `169,854` rows whose callee is a routine file (derivation: the row count and the distinct `caller_routine` and `callee_is_routine_file` counts of that CSV); the closure walk reuses the routine grammar of `blueprint/tools/understand/measure_callgraph.py`, whose published table this file is | the routine-to-routine graph the closure walk traverses | VERIFIED |
| The package inventory | `blueprint/understand/data/packages.csv` | read directly: the header, the `205` `PACKAGE` rows, the unregistered `Uncategorized` row at `blueprint/understand/data/packages.csv:174`, the `29` rows with `on_disk` no and the `10` `TOTAL` rows at `blueprint/understand/data/packages.csv:238-247` | each package's routine count, lines of M and global-export count, and the repository totals quoted in section 2 | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly: the headings and the sections at `rust/ifcap-po-inquiry/SPEC.md:249` (`## Contracts`), `:1051` (`## Port rules`), `:1266` (`## Scope statement`) and `:1277` (`## Exit input`) | the ported option's declared scope, its read-only statement and its contract set | VERIFIED |
| Artifact 03, the architecture diagrams | `blueprint/understand/03-current-state-architecture-diagrams.md` | read directly: the heading list and the rows that name the option layer, the menu record and the five ported routines | the cross-reference that the option layer section 4 describes is the layer diagram 2 draws | VERIFIED |

## How produced

`measure_options.py` extracted every option record once and wrote `blueprint/understand/data/options.csv`; `blueprint/understand/data/closures.csv` supplies each entry point's depth-`3` routine closure; this artifact summarizes and links both and re-measures neither. The one dimension this artifact measures for itself is the write scan of section 3.1, which reads each routine of each closure once and records every write site it finds.

| Step | Method | Result | Tag |
|---|---|---|---|
| Population | the rows of `blueprint/understand/data/options.csv` whose `type` column is `R` or `A` | `774` options over `651` distinct entry points | VERIFIED |
| Closure | the row of `blueprint/understand/data/closures.csv` for the option's `entry_point`, and the closure of its root routine walked over the call-edge graph | `456` distinct root routines, `2,096` routines in their union, `2,082` of them carried by the export | VERIFIED |
| Write scan | each of the `2,082` routines read once, string literals and trailing comments removed, writes found by the rule of section 3.1 and one site per routine recorded | `222` distinct write sites cited for `767` Writing rows, and `7` options with no write site | VERIFIED |
| Package join | the `Packages.csv` rows joined to the `blueprint/understand/data/packages.csv` rows on the package name, `205` on each side | `205` package rows, `29` of them with no directory on disk and one of those a registry row with no prefix | VERIFIED |
| Option fields | the `entry_action`, `action` and `entry_point` columns copied from `blueprint/understand/data/options.csv`, never re-read from the register | every option row's first six columns are the CSV's values unchanged | VERIFIED |
| Figures | every count quoted from a CSV or counted here, and no figure recomputed from another artifact | the counts of this table are the counts section 1 and section 3 state | VERIFIED |

## Assumptions

- An option belongs to the population when piece 1 of its zero node begins `PRC`, which is the rule `measure_options.py` applies and the rule the registry supports: the IFCAP row registers `!PRCA;!PRCN;PRC;PRX` at `Packages.csv:971`. The family therefore spans four packages — `143` options carry the IFCAP package pointer, `77` Accounts Receivable, `35` Equipment/Turn-in Request and `4` Generic Inventory, while `515` carry none — and section 1 records that split rather than narrowing the population to one package. — VERIFIED
- The closure is the depth-`3` static closure of `blueprint/understand/data/closures.csv`, not the exercised call tree: it is a mechanical walk over routine references, so a write anywhere in it is reachable in the call graph and is not thereby on the path a session takes. — VERIFIED
- The scan is routine-level and textual. Every line of every closure routine is read whatever tag it belongs to, and a write performed by `XECUTE`, by indirection or by a routine the export does not carry is invisible to it. — INFERRED
- The globals the rule sets aside are the roots that hold session state rather than application data: the scratch roots the source contract names as the original's non-business writes at `rust/ifcap-po-inquiry/SPEC.md:1266` — `^TMP`, `^UTILITY`, `^XUTL`, `^DISV` and `^XTMP`, with `^ZZTMP` — the TaskMan queue state `^%ZTSK`, `^%ZTUCI` and `^%ZTSCH`, and the device handler's state and queue, `^%ZIS` and `^%ZISL`. A write to any other global counts. — INFERRED
- A `D`-command call to the FileMan editing engines `^DIE`, `^DIK`, `^DIWE` and `^DIEZ` counts as a write; the print-and-sort driver `EN1^DIP` does not, and no `$$` function call does. — INFERRED
- A package's function is stated from one live routine header and the registry's file names, never from the package's name; where no directory exists to cite, the row says so and carries `NOT VERIFIED`. — VERIFIED
- The `Globals` cell of the IFCAP registry row is empty while `Packages/IFCAP/Globals/` holds `144` exports (`blueprint/understand/data/packages.csv:77`): both facts are recorded and neither is treated as the other's correction. — VERIFIED

## Open questions

- How the request's `662`-option population was derived. The type R count reproduces exactly at `619`, and no rule tried here — the prefix rule, or the rule that an option's action names a `PRC` routine — returns `662` or an implied `43` type A options, so the measured `774` stands and the request's figure is recorded as not reproduced. — NOT VERIFIED
- Whether the `!` marks on `PRCA` and `PRCN` in the IFCAP registry row exclude those prefixes from IFCAP's own scope. Both prefixes are registered to other packages at `Packages/Kernel/Globals/9.4+PACKAGE.zwr:194527` and `Packages/Kernel/Globals/9.4+PACKAGE.zwr:241835`, and the `774`-option family includes their options, so which of them the request counts as IFCAP options is unstated. — NOT VERIFIED
- Whether the five options whose entry routine the export does not carry read or write: `PRCMDOC`, `PRCMTR` and `PRCMRD` for three of them, `RC` for a fourth, and the option that enters no code for the fifth. — NOT VERIFIED
- Whether any option's closure holds a write the textual scan cannot see, performed by `XECUTE`, by indirection or inside a routine the export does not carry. — NOT VERIFIED
- Whether every package directory's `Globals/` folder is complete against the file numbers its registry row lists. The registry lists the numbers, `blueprint/understand/data/packages.csv` counts the exports beside each directory, and the two are not reconciled here. — NOT VERIFIED
- Whether the file-442 `APCD` cross-reference exists at the patch level the routines were written for. It is absent from this checkout, which section 4.2 records with the searches that settle it, and that absence is what option 10270's gate turns on; the node-23 piece-11 field the same screen reads is present here, as field `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`. — VERIFIED


## 1 The option population, and the one correction on it

The population is the IFCAP-prefixed menu option of type R (report) or type A (action), and the registration rule is the one the registry supports: piece 1 of an option's zero node in `Packages/Kernel/Globals/19+OPTION.zwr` begins `PRC`. `measure_options.py` applied that rule once and wrote `blueprint/understand/data/options.csv`, so the population is that file's row count under the two types, and the table below states every figure it contains with its derivation.

| Measure | Value | Derivation | Tag |
|---|---|---|---|
| IFCAP-prefixed options, all types | `1,035` | `measure_options.py` row count in `data/options.csv`: every `^DIC(19,IEN,0)` name beginning `PRC` | VERIFIED |
| ... of type R (report) | `619` | piece 4 of the option 0-node = `R` | VERIFIED |
| ... of type A (action) | `155` | piece 4 = `A` | VERIFIED |
| ... of type R or A: this document's population | `774` | `619` + `155` | VERIFIED |
| ... of type M (menu) | `171` | piece 4 = `M` | VERIFIED |
| ... of type P (protocol) | `45` | piece 4 = `P` | VERIFIED |
| ... of type I (input) | `28` | piece 4 = `I` | VERIFIED |
| ... of type E (edit) | `10` | piece 4 = `E` | VERIFIED |
| ... of type S (screen) | `6` | piece 4 = `S` | VERIFIED |
| ... of type B | `1` | piece 4 = `B` | VERIFIED |
| Request's stated population | `662` | quoted from the request; does not reproduce from the export | NOT VERIFIED |
| Request's implied type A count | `43` | `662` - `619` | NOT VERIFIED |


The request's population of `662` rows, and the `43` type A options it implies, could not be reproduced from `Packages/Kernel/Globals/19+OPTION.zwr` by the registration rule the registry supports: the prefix rule returns `774`, of which `619` are type R and `155` type A, and the type R count reproduces the request's figure exactly while the type A count does not. A second rule, keyed on the routine an option enters rather than on its name, returns `746` over the whole table and `680` over the two types, so it does not reach `662` either. This document therefore reports the measured population of `774` and records the request's `662` and its implied `43` as superseded, in the same way and for the same reason that the directive-notice census elsewhere in this set records a corrected figure: the export decides, and a figure that does not reproduce is recorded rather than adopted. The population is not trimmed to reach `662`, and no option judged outside the prefix rule is dropped or added.

The registry facts the rule rests on are one row of the registry and the measured size of the directory beside it.

| Registry fact | Value | Derivation | Tag |
|---|---|---|---|
| Package name | `IFCAP` | `Packages.csv:971`, first field | VERIFIED |
| Directory name | `IFCAP` | `Packages.csv:971`, second field; `Packages/IFCAP/Routines/` exists | VERIFIED |
| Prefixes | `!PRCA;!PRCN;PRC;PRX` | `Packages.csv:971`, third field, and the `prefix_count` of `4` at `blueprint/understand/data/packages.csv:77` | VERIFIED |
| File numbers | `137` registered, beginning `410`, `410.1`, `410.2` | `Packages.csv:971` and its continuation rows; `file_number_count` at `blueprint/understand/data/packages.csv:77` | VERIFIED |
| Globals cell of the registry row | empty | `Packages.csv:971`, sixth field | VERIFIED |
| Global exports on disk | `144` | `blueprint/understand/data/packages.csv:77`, `globals_export_count`, being the `Packages/IFCAP/Globals/*.zwr` files | VERIFIED |
| VDL ID | `42` | `Packages.csv:971`, seventh field | VERIFIED |
| Routines and lines of M | `1,640` routines, `118,645` lines | `blueprint/understand/data/packages.csv:77`, and the `TOTAL` rows of the same file | VERIFIED |

The prefix cell is worth one sentence of its own, because it is what makes the population wider than the package. The IFCAP row registers four prefixes, and two of them — `PRCA` and `PRCN` — are also registered to packages of their own, Accounts Receivable at `Packages/Kernel/Globals/9.4+PACKAGE.zwr:194527` and Equipment/Turn-in Request at `Packages/Kernel/Globals/9.4+PACKAGE.zwr:241835`. The option record carries its own package pointer, so the split is measurable, and it is this.

| Package pointer of the option (`package_ien`) | Options of type R or A | Evidence | Tag |
|---|---|---|---|
| `121`, IFCAP | `143` | `Packages/Kernel/Globals/9.4+PACKAGE.zwr:85794` names package `121` IFCAP; counted over `blueprint/understand/data/options.csv` | VERIFIED |
| `261`, Accounts Receivable | `77` | `Packages/Kernel/Globals/9.4+PACKAGE.zwr:194527` names package `261` ACCOUNTS RECEIVABLE; counted over the same file | VERIFIED |
| `508`, Equipment/Turn-in Request | `35` | `Packages/Kernel/Globals/9.4+PACKAGE.zwr:241835` names package `508` EQUIPMENT/TURN-IN REQUIEST; counted over the same file | VERIFIED |
| `326`, Generic Inventory Package | `4` | `Packages/Kernel/Globals/9.4+PACKAGE.zwr:220706` names package `326` GENERIC INVENTORY PACKAGE; counted over the same file | VERIFIED |
| empty | `515` | `package_ien` empty, option 1901 among them at `blueprint/understand/data/options.csv:95` | VERIFIED |
| Total | `774` | `143` + `77` + `35` + `4` + `515` | VERIFIED |

Two consequences follow, and the rest of this document holds to them. The first is that the option tables of section 3 cover the whole `PRC` prefix family, not only the options that point at the IFCAP package, because the population rule is the registry's rule and narrowing it would drop `631` options that the register places in the same namespace. The second is that the only IFCAP-only count in this document is the package row of section 2, which is the IFCAP directory's own measurement. Whether the `!` marks on `PRCA` and `PRCN` were meant to remove those prefixes from IFCAP's scope is not settled by anything in this checkout and stands as an open question above.


## 2 What each registered package provides

The table below holds one row per registered package — `205` rows, alphabetical, numbered so that a row can be cited — and each row states the package's directory, the first of its registered prefixes, the files the registry assigns it, its measured size, and the source evidence for what it provides. The registry is `Packages.csv`; the sizes are the per-package rows of `blueprint/understand/data/packages.csv`; the evidence is a live citation.

The prefix column carries a single value per row, and the rule that reduces the registry's set to it is stated here so that the column can be read without opening the registry. `Packages.csv` groups its rows per package — the row that names the package, then the continuation rows whose Package Name cell is empty — and the column carries the first prefix of that set. `204` of the `205` packages register at least one prefix and every one of them shows its first: ACCOUNTS RECEIVABLE shows `PRCA` where its registry rows name `PRCA`, `PRY` and `RC` at `Packages.csv:2-4`, and `46` of the `205` register more than one prefix in all, the whole set being in the registry rather than in this column. The `205`th row is TEMPORARY GLOBALS, which registers no prefix and reads `none`. — VERIFIED

Two conventions govern the evidence column, and both are stated so that a reader can reproduce it. For the five packages the rest of this blueprint leans on — IFCAP, Kernel, VA FileMan, Health Level Seven and Web Services Client — the row carries a hand-written statement of what the package provides together with a citation to a routine that shows it. For the other `171` packages on disk the row quotes the first line of the alphabetically first routine file in the package's `Routines/` directory, which is the package's own one-line description of itself, and gives the file and line it came from. A routine header is quoted, never paraphrased: the row does not turn a package's name into a claim about its behaviour, and where a header is terse the row is terse with it.

The registry, the disk and the inventory disagree in three measured ways, and the table shows all three rather than reconciling them. `205` package names are registered and `177` package directories exist on disk; `29` registered packages have no directory to cite, and their rows say so and carry `NOT VERIFIED`; and one directory on disk belongs to no registered package, the `Uncategorized` row at `blueprint/understand/data/packages.csv:174`, which holds `702` routines, `40,926` lines of M and `36` global exports and is not a row of this table because it is not a registered package. The whole-tree totals the same inventory publishes are `39,621` routine files, `4,192,997` lines of M and `3,155` global exports at `blueprint/understand/data/packages.csv:238-247`, and the `10` `TOTAL` rows those figures come from are the measurement batch's, not this document's.

| # | Package | Directory | Prefix (registry's first) | Registered files | Routines | Lines of M | Global exports | Source evidence | Tag |
|---|---|---|---|---|---|---|---|---|---|
| 1 | A1BF RESPONSE TIME | A1BF Response Time | A1BF | none registered | `26` | `1235` | `0` | `A1BFCHK1.m:1 A1BFCHK1 ;ALBANY ISC ; ECF ; 1MAR93 2:03pm [ 06/17/93  4:23 PM ]` | VERIFIED |
| 2 | A4AR REGISTRATION | A4AR Registration | A4AR | none registered | `18` | `1076` | `0` | `A4ARIG.m:1 A4ARIG ;HINES CIOFO/JJM-IG REPORTS ; 1/13/98 18:10` | VERIFIED |
| 3 | ACCOUNTS RECEIVABLE | Accounts Receivable | PRCA | `63` files: AR DEBTOR, AR REPAYMENT PLAN, AR RPP AUDIT LOG COMMENT, ... | `789` | `104356` | `65` | `PRCA192E.m:1 PRCA192E ;BAY-OI/RLC - ENVIRONMENTAL CHECK FOR PATCH 192 ;03/08/04` | VERIFIED |
| 4 | ADVANCED MEDICATION PLATFORM | Advanced Medication Platform | PREA | none registered | `2` | `302` | `0` | `PREAPO2.m:1 PREAPO2 ;BIR/RTR - Post Install routine for patch PREA*1*2 ; JUL 31, 2020` | VERIFIED |
| 5 | ADVERSE REACTION TRACKING | Adverse Reaction Tracking | GMRA | `8` files: PATIENT ALLERGIES, GMR ALLERGIES, SIGN/SYMPTOMS, ... | `171` | `12366` | `8` | `GMRA2PRE.m:1 GMRA2PRE ;HIRMFO/FPT-Pre-init for GMRA*4*2 ;7/24/96  08:43` | VERIFIED |
| 6 | ALBANY OIFO | Albany OIFO | A1 | none registered | `85` | `3711` | `0` | `A1A1EXT.m:1 A1A1EXT ;ALB/CAW,PKE - Loop through and extract data ;04/05/95 [ 05/29/96  8:15 AM ]` | VERIFIED |
| 7 | ALTOONA VA | Altoona VA | ABS | none registered | `0` | `0` | `1` | no routine directory on disk to cite | NOT VERIFIED |
| 8 | ASISTS | Asists | OOPS | `32` files: ASISTS ACCIDENT REPORTING, ASISTS CHARACTERIZATION OF INJURY, ASISTS DOL ANATOMICAL LOCATION CODES, ... | `89` | `10397` | `32` | `OOPS233P.m:1 OOPS233P ;MNT/RFS - OOPS*2*33 post install routine ; Feb 9, 2022@08:54` | VERIFIED |
| 9 | AUTHORIZATION/SUBSCRIPTION | Authorization Subscription | USR | `7` files: USR CLASS, USR AUTHORIZATION/SUBSCRIPTION, USR ROLE, ... | `36` | `2199` | `7` | `USR27.m:1 USR27 ; SLC/MAM - Environment check - new USR Action Link to Flag ;2/17/05` | VERIFIED |
| 10 | AUTO REPLENISHMENT/WARD STOCK | Auto Replenishment Ward Stock | PSGW | `18` files: PHARMACY AOU STOCK, AOU INVENTORY TYPE, AOU ITEM LOCATION, ... | `105` | `3560` | `19` | `PSGWADE.m:1 PSGWADE ;BHAM ISC/PTD,CML-Enter AMIS Data for All Drugs in All AOUs ; 02/13/90 10:19` | VERIFIED |
| 11 | AUTOMATED INFO COLLECTION SYS | Automated Information Collection System | IBD | `40` files: ENCOUNTER FORM, AICS PURGE LOG, ENCOUNTER FORM PARAMETERS, ... | `3147` | `410451` | `41` | `IBD21P4.m:1 IBD21P4 ;ALB/MAC - POST INIT - 6/11/96` | VERIFIED |
| 12 | AUTOMATED LAB INSTRUMENTS | Automated Lab Instruments | LA | `11` files: LABORATORY INSTRUMENT CODE, LA7 MESSAGE PARAMETER, LA7 MESSAGE LOG BULLETINS, ... | `396` | `38526` | `16` | `LA105PST.m:1 LA105PST ;NMG/HDSO - POST-INSTALL ROUTINE; Dec 13, 2024@12:16` | VERIFIED |
| 13 | AUTOMATED MED INFO EXCHANGE | Automated Medical Information Exchange | DVBA | `25` files: FORM 7131, AMIE SITE PARAMETER, CAPRI DIVISION EXAM LIST, ... | `1011` | `92808` | `25` | `DVBA143P.m:1 DVBA143P ;ALB/RPM - PATCH DVBA*2.7*143 POST-INSTALL ;10/08/2009` | VERIFIED |
| 14 | BAR CODE MED ADMIN | Barcode Medication Administration | PSB | `8` files: BCMA IV PARAMETERS, BCMA MISSING DOSE REQUEST, BCMA REPORT REQUEST, ... | `132` | `20593` | `9` | `ALPB8.m:1 ALPB8 ;OIFO-DALLAS/SED  BCMA-POST INIT ;5/2/2002` | VERIFIED |
| 15 | BED MANAGEMENT SOLUTIONS | Bed Management Solutions | WEBB | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 16 | BENEFICIARY TRAVEL | Beneficiary Travel | DGBT | `15` files: BENEFICIARY TRAVEL CLAIM, BENEFICIARY TRAVEL DISTANCE, BENEFICIARY TRAVEL CERTIFICATION, ... | `67` | `6920` | `15` | `DGBT1.m:1 DGBT1 ;ALB/SCK/BLD - BENEFICIARY TRAVEL DISPLAY SCREEN 1 ; 10/31/05` | VERIFIED |
| 17 | BIRMINGHAM CIOFO | Birmingham CIOFO | A3 | none registered | `20` | `624` | `0` | `A3ADRG.m:1 A3ADRG ; B'HAM - C. LARSEN ;FISCAL YEAR DRG DATA (FY86-89)` | VERIFIED |
| 18 | CAPACITY MANAGEMENT | Capacity Management | KMP | `11` files: RESOURCE USAGE MONITOR, VSM CONFIGURATION, VSM MONITOR DEFAULTS, ... | `111` | `16234` | `10` | `KMPBEMRT.m:1 KMPBEMRT ;SP/JML - VBEM Nightly compression and transmission;2/1/2023` | VERIFIED |
| 19 | CARE MANAGEMENT | Care Management | ORRC | `3` files: CPRS QUERY DEFINITION, PATIENT TASK, ORDER ACKNOWLEDGEMENT | `3` | `254` | `3` | `ORRCACK.m:1 ORRCACK ;SLC/MKB - Result Acknowledgement file utilities ; 25 Jul 2003  9:31 AM` | VERIFIED |
| 20 | CLINICAL CASE REGISTRIES | Clinical Case Registries | ROR | `20` files: ROR REGISTRY RECORD, ROR REGISTRY PARAMETERS, ROR SELECTION RULE, ... | `247` | `46386` | `20` | `ROR.m:1 ROR ;HCIOFO/SG - CLINICAL CASE REGISTRIES ;1/26/07 4:54pm` | VERIFIED |
| 21 | CLINICAL INFO RESOURCE NETWORK | Clinical Information Resource Network | RG | `7` files: CIRN REPOSITORY SITE PARAMETER, CIRN HL7 EXCEPTION LOG, CIRN HL7 EXCEPTION TYPE, ... | `125` | `11076` | `9` | `RG1P55.m:1 RG1P55 ;ALB/MJB - POST-INSTALL RG*1*55 ; 11/7/08 2:53pm` | VERIFIED |
| 22 | CLINICAL MONITORING SYSTEM | Clinical Monitoring System | QAM | `9` files: QA MONITOR, FALL OUT, MONITOR HISTORY, ... | `79` | `3264` | `9` | `QAMAHO1.m:1 QAMAHO1 ;HISC/GJC-REPORTS FOR FALLOUT FILE ;11/15/94  13:47` | VERIFIED |
| 23 | CLINICAL PROCEDURES | Clinical Procedures | MD | `43` files: CP TRANSACTION, CP_TRANSACTION_TIU_HISTORY, CP DEFINITION, ... | `142` | `15216` | `43` | `MDAPI.m:1 MDAPI ; HOIFO/DP/NCA - CP API Calls ; [05-05-2003 10:28]` | VERIFIED |
| 24 | CLINICAL REMINDERS | Clinical Reminders | PXRM | `33` files: CLINICAL REMINDER PARAMETERS, REMINDER DIALOG, REMINDER GUI PROCESS, ... | `523` | `75737` | `33` | `PXRM.m:1 PXRM ;SLC/PKR - Clinical Reminders entry points. ;04/01/2022` | VERIFIED |
| 25 | CLINICAL WORKSTATION | Clinical Workstation | CW | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 26 | CMOP | CMOP | PSX | `13` files: CMOP SYSTEM, CMOP RX QUEUE, CMOP TRANSMISSION, ... | `143` | `11307` | `3` | `PSX41NDX.m:1 PSX41NDX ;BIR/PDW-Execute new indexes in PSX patch 41 ;08/12/2002` | VERIFIED |
| 27 | COMMUNICATIONS SERVICE LIBRARY | Communications Service Library | CSL | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 28 | COMMUNITY VIEWER | Community Viewer | WEBE | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 29 | CONSULT/REQUEST TRACKING | Consult Request Tracking | GMRC | `8` files: REQUEST/CONSULTATION, GMRC CONSULT MAPPING, REQUEST ACTION TYPES, ... | `227` | `26770` | `8` | `GMRC101.m:1 GMRC101 ;SLC/DLT - Create Protocol entries for OE/RR ADD orders screens ;5/20/98  14:20` | VERIFIED |
| 30 | CONTROLLED SUBSTANCES | Controlled Substances | PSD | `7` files: CS ORDER STATUS, CS COMPLETION STATUS, CS WORKSHEET, ... | `299` | `15553` | `8` | `PSD68P.m:1 PSD68P ;B'ham ISC/RJS - PSD*3*68 POST INSTALL ; 30 Oct 09` | VERIFIED |
| 31 | CORBA SERVICES | CORBA Services | OMG | none registered | `2` | `805` | `0` | `OMGCOAS1.m:1 OMGCOAS1 ;BIR/RSB-GCPR API for CPRS Remote Data View extracts ; 02 Oct 2000` | VERIFIED |
| 32 | CPRS PLUGINS | CPRS Plugins | ORRJ | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 33 | CPT/HCPCS CODES | CPT HCPCS Codes | ICPT | `4` files: CPT, CPT CATEGORY, CPT COPYRIGHT, ... | `55` | `10243` | `2` | `DGYACPT.m:1 DGYACPT ;ALB/ABR - CPT Utilities ;3/15/97` | VERIFIED |
| 34 | CREDENTIALS TRACKING | Credentials Tracking | QAR | none registered | `2` | `25` | `0` | `QARUTL.m:1 QARUTL ;HISC/DAD-QAR UTILITIES ;7/20/98  12:43` | VERIFIED |
| 35 | CW GUIMAIL | CW GUIMAIL | CWMA | none registered | `16` | `1351` | `0` | `CWMACPPI.m:1 CWMACPPI ;RVAMC/PLS - Convert Personal Preferences to Parameters Utility;21-Jun-2005 06:34;CLC` | VERIFIED |
| 36 | DENTAL | Dental | DENT | `27` files: DENTAL PATIENT, DENTAL TOOTH STATUS CODE, DENTAL CLASSIFICATION, ... | `147` | `12561` | `28` | `DENBNTEG.m:1 DENBNTEG ;ISC/XTSUMBLD KERNEL - Package checksum checker ;MAY 15, 1995@10:24` | VERIFIED |
| 37 | DIETETICS | Dietetics | FH | `47` files: DIETS, DIET PATTERNS, FOOD NUTRIENTS, ... | `636` | `64678` | `48` | `FH.m:1 FH ; HISC/REL - Dietetics System ;2/15/95  15:56` | VERIFIED |
| 38 | DIRECT SECURE MESSAGING | Direct Secure Messaging | WEBD | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 39 | DRG GROUPER | DRG Grouper | ICD | `26` files: ICD DIAGNOSIS, ICD OPERATION/PROCEDURE, DRG, ... | `508` | `66375` | `38` | `ICD10TB0.m:1 ICD10TB0 ;KUM - GROUPER UTILITY FUNCTIONS;05/04/2012` | VERIFIED |
| 40 | DRUG ACCOUNTABILITY | Drug Accountability | PSA | `7` files: RETURN DRUG, RETURN DRUG CONTRACTOR, DRUG ACCOUNTABILITY STATS, ... | `202` | `14807` | `7` | `PSA48P0.m:1 PSA48P0 ;VMP/PDW-BUILD MCKESSON XTMP( ;9/19/2004` | VERIFIED |
| 41 | DSS EXTRACTS | DSS Extracts | ECX | `46` files: DSS EXTRACT LOG, EXTRACT DEFINITIONS, DSS LAB TESTS, ... | `307` | `31301` | `37` | `ECX108PT.m:1 ECX108PT ;ALB/ESD - PATCH ECX*3.0*108 Post-Init Rtn ; 06/27/07 1:00pm` | VERIFIED |
| 42 | DSS VXVISTA ENHANCEMENT | DSS vxVistA Enhancement | VFD | `30` files: MODIFICATIONS TO VISTA, VXVISTA EXCEPTION, VXVISTA EXCEPTION APPLICATION, ... | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 43 | E CLAIMS MGMT ENGINE | E Claims Management Engine | BPS | `44` files: BPS CLAIMS, BPS RESPONSES, BPS LOG, ... | `220` | `35964` | `44` | `BPS10P17.m:1 BPS10P17 ; ALB/hrubovcak - BPS*1.0*17 Post-Installation Processing ;Jun 06, 2014@19:13:53` | VERIFIED |
| 44 | EEO COMPLAINT TRACKING | EEO Complaint Tracking | EEO | `7` files: EEO COMPLAINTS, EEO COMPLAINT BASIS, EEO CORRECTIVE ACTIONS, ... | `29` | `1743` | `7` | `EEO0210.m:1 EEO0210 ;HISC/JWR - GENERATES EEO COUNSELORS COMPLAINT INTAKE FORM (0210) ;Apr 20, 1995` | VERIFIED |
| 45 | ELECTRONIC HEALTH MODERNIZATION | Electronic Health Modernization | EHM | `3` files: EHRM HL7 Message, EHRM HL7 Message Retention, EHRM ACTIVE CLINIC | `23` | `4526` | `3` | `EHM013P.m:1 EHM013P ;ALB/WTC - EHRM APPOINTMENT MAINTENANCE; Jun 05, 2025@14:48:28` | VERIFIED |
| 46 | ELECTRONIC SIGNATURE | Electronic Signature | XOBE | none registered | `1` | `204` | `0` | `XOBESIG.m:1 XOBESIG ;Oakland/mko-ELECTRONIC SIGNATURE CODES ;9:29 AM  14 Jul 2006` | VERIFIED |
| 47 | EMERGENCY DEPARTMENT INTEGRATION SOFTWARE | Emergency Department Integration Software | EDP | `20` files: ED LOG, ED LOG HISTORY, TRACKING BOARD, ... | `81` | `8533` | `20` | `EDP2ENV.m:1 EDP2ENV ;SLC/BWF - Environment check ;2/28/12 08:33am` | VERIFIED |
| 48 | ENGINEERING | Engineering | EN | `60` files: ENG INIT PARAMETERS, ENGINEERING COMPUTER PORT, ENG SOFTWARE OPTIONS, ... | `419` | `29332` | `62` | `EN.m:1 EN ;(WASH ISC)/DLM-Engineering Driver ;8-24-94` | VERIFIED |
| 49 | ENROLLMENT APPLICATION SYSTEM | Enrollment Application System | EAS | `15` files: INDIVIDUAL ANNUAL INCOME, INCOME RELATION, ANNUAL MEANS TEST, ... | `195` | `22863` | `15` | `EAS1043A.m:1 EAS1043A ;ALB/RMM - PRE-INSTALL ROUTINE FOR EAS*1.0*43 ; 11/07/2003` | VERIFIED |
| 50 | ENTERPRISE HEALTH MANAGEMENT PLATFORM | Enterprise Health Management Platform | HMP | `10` files: HMP SUBSCRIPTION, HMP PATIENT OBJECT, HMP OBJECT, ... | `128` | `18191` | `10` | `HMP0311P.m:1 HMP0311P ;ASMR/hrubovcak - HMP DGPF ASSIGN FLAG Protocol to ITEM;Mar 20, 2015@14:34:08` | VERIFIED |
| 51 | ENTERPRISE SUPPORT SOLUTION | Enterprise Support Solution | FSES | `1` files: FEE BASIS FEE SCHEDULE | `2` | `405` | `1` | `FSESFILE.m:1 FSESFILE        ;JAS/ISA; CODE FOR EXTRACTING DATA FROM FILE 7100` | VERIFIED |
| 52 | ENTERPRISE TERMINOLOGY SERVICES | Enterprise Terminology Services | ETS | `10` files: LOINC, LOINC COMPONENT, LOINC AXIS CODES, ... | `10` | `2070` | `23` | `ETS1P1.m:1 ETS1P1 ;O-OIFO/FM23 - ETS*1.0*1 Post-Install ;04/19/2017` | VERIFIED |
| 53 | EQUIPMENT/TURN-IN REQUIEST | Equipment Turn-In Request | PRCN | `7` files: EQUIPMENT REQUEST, TURN-IN REQUEST, EQUIPMENT COMMITTEE, ... | `61` | `3260` | `7` | `PRCN109.m:1 PRCN109 ;WOIFO/SU-Extract Equipment Turn-In user counts ; 04/09/2001  03:30 PM` | VERIFIED |
| 54 | EVENT CAPTURE | Event Capture | EC | `12` files: *EVENT CAPTURE PROCEDURE, EVENT CAPTURE LOG, *EVENT CODE SCREENING, ... | `353` | `39018` | `10` | `EC20P95.m:1 EC20P95 ;ALB/RPM - PATCH 95 ENV/PRE/POST INSTALL ; 07/29/08` | VERIFIED |
| 55 | EVENT DRIVEN REPORTING | Event Driven Reporting | EDR | `1` files: EDR EVENT | `8` | `267` | `2` | `EDRBOUNC.m:1 EDRBOUNC ; EDR inactivity bouncer , removes inactive jobs [ 10/22/93  11:54 AM ]` | VERIFIED |
| 56 | EXT REV TRACK | Ext Rev Track | A1AX | none registered | `64` | `2470` | `0` | `A1AXAC.m:1 A1AXAC ;SLL/ALB ISC; Action Plan Report ;1/15/88` | VERIFIED |
| 57 | FEE BASIS | Fee Basis | FB | `50` files: FEE BASIS PATIENT, FEE BASIS VENDOR, FEE BASIS CNH CONTRACT, ... | `469` | `42939` | `53` | `FB1358.m:1 FB1358 ;WOIFO/SAB - IFCAP 1358 OBLIGATION UTILITIES ;3/13/2012` | VERIFIED |
| 58 | FEE BASIS CLAIMS SYSTEM | Fee Basis Claims System | DSIF | `1` files: FBCS CONSULT TRACKING | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 59 | FILEMAN DELPHI COMPONENTS | FileMan Delphi Components | FMDC | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 60 | FOUNDATIONS | Foundations | XOBU | `1` files: FOUNDATIONS SITE PARAMETERS | `8` | `1155` | `1` | `XOBUENV.m:1 XOBUENV ;; ld/alb - VistaLink Environment Check ; 11/15/2007  08:44` | VERIFIED |
| 61 | FUNCTIONAL INDEPENDENCE | Functional Independence | RMIM | `2` files: FUNCTIONAL INDEPENDENCE MEASUREMENT RECORD, FUNCTIONAL INDEPENDENCE MEASUREMENT PARAMETER | `7` | `709` | `2` | `RMIM3PST.m:1 RMIM3PST ;ALB/TMD ; FUNCTIONAL INDEPENDENCE INSTALL UTILITY ; 5/4/04 12:02pm` | VERIFIED |
| 62 | GEN. MED. REC. - GENERATOR | General Medical Record - Generator | GMRG | `4` files: GMRG PARAMETERS, AGGREGATE TERM, TERM CLASSIFICATION, ... | `44` | `1847` | `4` | `GMRGARC0.m:1 GMRGARC0 ;HIRMFO/RM-ARCHIVE/PURGE UTILITY FOR GMR TEXT FILE ;4/15/96` | VERIFIED |
| 63 | GEN. MED. REC. - I/O | General Medical Record - IO | GMRY | `11` files: GMRY PATIENT I/O FILE, GMRY INPUT TYPE, GMRY OUTPUT TYPE, ... | `49` | `1956` | `11` | `GMRYAPI.m:1 GMRYAPI ;HIOFO/FT-I/O APIs ;1/24/02  14:34` | VERIFIED |
| 64 | GEN. MED. REC. - VITALS | General Medical Record - Vitals | GMRV | `6` files: GMRV VITAL MEASUREMENT, GMRV VITAL TYPE, GMRV VITAL QUALIFIER, ... | `287` | `16700` | `6` | `GMRV2ENV.m:1 GMRV2ENV ;HIRMFO/FT-Environment check for GMRV*4*1 ;6/5/97 13:13` | VERIFIED |
| 65 | GENERIC CODE SHEET | Generic Code Sheet | GEC | `9` files: GENERIC CODE SHEET, GENERIC CODE SHEET STACK, GENERIC CODE SHEET BATCH TYPE, ... | `50` | `2866` | `10` | `GEC29TR.m:1 GEC29TR ;WIOFO/BGJ-POST INIT FOR GEC*2*29 ;03/05/02` | VERIFIED |
| 66 | GRAPHICS | Graphics | GR | none registered | `29` | `1390` | `0` | `GRPX7.m:1 GRPX7 ; GENERATED FROM 'DG LOAD EDIT SCREEN 7' INPUT TEMPLATE(#1093), FILE 2;12/03/01` | VERIFIED |
| 67 | HEALTH DATA & INFORMATICS | Health Data and Informatics | HDI | `10` files: HDIS DOMAIN, HDIS XML TEMPLATE, HDIS STATUS, ... | `71` | `9438` | `10` | `HDI1000A.m:1 HDI1000A ;BPFO/JRP - HDI v1.0 POST-INSTALL ROUTINE;2/17/2005` | VERIFIED |
| 68 | HEALTH DATA REPOSITORY | Health Data Repository | HDS | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 69 | HEALTH LEVEL SEVEN | Health Level Seven | HL | `39` files: HL7 NON-DHCP APPLICATION PARAMETER, HL7 APPLICATION PARAMETER, HL7 FIELD, ... | `268` | `42259` | `43` | `Packages/Health Level Seven/Routines/HLCS.m:1` HL7 messaging: the communications server `HLCS` and inbound message validation `HLCHK` | VERIFIED |
| 70 | HEALTH SUMMARY | Health Summary | GMTS | `5` files: HEALTH SUMMARY TYPE, HEALTH SUMMARY COMPONENT, HEALTH SUMMARY OBJECTS, ... | `294` | `27226` | `6` | `GMTS.m:1 GMTS ; SLC/KER - Health Summary Main Routine ; 02/27/2002` | VERIFIED |
| 71 | HEALTHEVET DESKTOP | HealtheVet Desktop | XHD | none registered | `13` | `1150` | `0` | `XHDAUTH.m:1 XHDAUTH ; SLC/JER - Authentication calls for HeVD ; 25 Jul 2003  9:42 AM` | VERIFIED |
| 72 | HINES OIFO | Hines OIFO | A4 | none registered | `38` | `4231` | `0` | `A4AA350.m:1 A4AA350 ;ISC4/JJM - PROGRAM TO CHECK FILE 350 ; 7/15/99 13:35` | VERIFIED |
| 73 | HINQ | HINQ | DVB | `8` files: DISABILITY CONDITION, DVB PARAMETERS, ENTITLEMENT CODES, ... | `136` | `11532` | `10` | `DVB254P2.m:1 DVB254P2 ;ALB/CP/BG - PATCH DVBA*2.7*254 POST-INSTALL ROUTINE; MAY 28, 2025@16:20 ; 5/29/25 9:13am` | VERIFIED |
| 74 | HOSPITAL BASED HOME CARE | Hospital Based Home Care | HBH | `22` files: HBHC PATIENT, HBHC REJECT/WITHDRAW REASON, HBHC EXPRESSIVE COMMUNICATION, ... | `81` | `5501` | `23` | `HBHC32EN.m:1 HBHC32EN ;HPS/DSK - Pre-install environment check; May 02, 2021@14:20` | VERIFIED |
| 75 | HOUSTON VAMC | Houston VAMC | AJJ | `8` files: AJK1UB SITE PARAMETERS, AJK1UB TRANSMITAL, AJK1UB STATUS CHANGE, ... | `23` | `1947` | `8` | `AJK1UBCP.m:1 AJK1UBCP ;580/MRL - Collections, Parameters; 07-Nov-97` | VERIFIED |
| 76 | IFCAP | IFCAP | PRC | `137` files: CONTROL POINT ACTIVITY, TRANSACTION NUMBER, CLASSIFICATION OF REQUEST, ... | `1640` | `118645` | `144` | `Packages/IFCAP/Routines/PRCHPAT.m:79` Procurement and accounting: the file 442 purchase-order lookup entered by `EN3^PRCHRPT`, the display routines `PRCHDP1` to `PRCHDP6`, and the print drivers `PRCHRPT` and `PRCHRPT7` | VERIFIED |
| 77 | IMAGING | Imaging | MAG | `165` files: IMAGE, IMAGING STUDY, IMAGING ANNOTATION, ... | `580` | `85908` | `167` | `MAG7UCFG.m:1 MAG7UCFG ;WOIFO/MLH,DAC - Configure HL7 PACS interface ; 16 NOV 2014 4:29 PM` | VERIFIED |
| 78 | INCIDENT REPORTING | Incident Reporting | QAN | `7` files: QA PATIENT INCIDENT REVIEW, QA INCIDENTS, QA MEDICATION ERRORS, ... | `4` | `136` | `0` | `QAN26PRE.m:1 QAN26PRE ;;WCIOFO/ERC - Pre-install for QAN*2*26 ;7/23/99` | VERIFIED |
| 79 | INCOME VERIFICATION MATCH | Income Verification Match | IVM | `12` files: IVM PATIENT, IVM TRANSMISSION LOG, IVM BILLING TRANSMISSION, ... | `197` | `22624` | `12` | `IVM16PF.m:1 IVM16PF ;HEC/KSD - Patch Pre-Install rtn functions IVM*2*34;01.23.2001 ; 9/20/01 4:16pm` | VERIFIED |
| 80 | INCOMPLETE RECORDS TRACKING | Incomplete Records Tracking | DGJ | `5` files: INCOMPLETE RECORDS, MAS SERVICE, IRT STATUS, ... | `78` | `5029` | `5` | `DGJ1INIP.m:1 DGJ1INIP ;ALB/MRY - Post-install of DGJ v1.0 ;[ 11/21/01 13:20 pm]` | VERIFIED |
| 81 | INPATIENT MEDICATIONS | Inpatient Medications | PSJ | `25` files: IV CATEGORY, PRIMARY DRUG, DRUG APPLICATION, ... | `581` | `56410` | `25` | `PSGAH.m:1 PSGAH ;ALB/DRP - ADMINISTRATION HISTORY RPT ;29 Oct 2015 12:44 PM` | VERIFIED |
| 82 | INSURANCE CAPTURE BUFFER | Insurance Capture Buffer | DSIV | `5` files: DSIV VISTA IMAGING QUEUE TRACKING, DSIV REPORT DATA, DSIV EXCEPTION LOCATIONS, ... | `41` | `5467` | `5` | `DSIV04.m:1 DSIV04 ;DSS/KC - PRE INSTALL P4 ;12/10/2010` | VERIFIED |
| 83 | INTEGRATED BILLING | Integrated Billing | IB | `234` files: INSURANCE COMPANY, INTEGRATED BILLING ACTION, IB ACTION TYPE, ... | `2515` | `311431` | `230` | `IB20428P.m:1 IB20428P ;ALB/LBD - POST-INIT FOR IB*2.0*428; 11/25/2008 ; 1/7/10 10:49am` | VERIFIED |
| 84 | INTEGRATED HOME TELEHEALTH | Integrated Home Telehealth | WEBI | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 85 | INTEGRATED PATIENT FUNDS | Integrated Patient Fund | PRPF | `8` files: PATIENT FUNDS, PATIENT FUNDS MASTER TRANSACTION, PATIENT FUNDS FORMS, ... | `46` | `2758` | `8` | `PFXIP11.m:1 PFXIP11 ;WOIFO/MJE-PATCH INSTALL ROUTINE ;8/1/2001` | VERIFIED |
| 86 | INTERIM MANAGEMENT SUPPORT | Interim Management Support | ECT | `4` files: NATIONAL SERVICE, VAMC MANAGEMENT, VAMC PLANNED EQUIPMENT, ... | `49` | `1305` | `4` | `ECTASPC.m:1 ECTASPC ;B'ham ISC/PTD-Space Survey by Service or Building Number ;01/29/91 08:00` | VERIFIED |
| 87 | JOINT LEGACY VIEWER | Joint Legacy Viewer | JLV | none registered | `2` | `43` | `0` | `JLV29P1.m:1 JLV29P1 ;;HON/JLV - JLV Pre-install for JLV 2.9 p1;;6/19/20 13:15` | VERIFIED |
| 88 | KERNEL | Kernel | XU | `77` files: FAILED ACCESS ATTEMPTS LOG, PROGRAMMER MODE LOG, ERROR LOG, ... | `940` | `91029` | `86` | `Packages/Kernel/Routines/ZIS.m:1` Menu, user, device and task management: the `%ZIS` device handler, the programmer-environment setup `XUP`, and the option file `^DIC(19)` the population below is read from | VERIFIED |
| 89 | LAB SERVICE | Lab Service | LR | `81` files: LABORATORY TEST, TOPOGRAPHY FIELD, MORPHOLOGY FIELD, ... | `1370` | `121593` | `84` | `LR01NTEG.m:1 LR01NTEG ;ISC/XTSUMBLD KERNEL - Package checksum checker ;AUG 08, 1995@15:23:04` | VERIFIED |
| 90 | LEXICON UTILITY | Lexicon Utility | LEX | `29` files: MAJOR CONCEPT MAP, CONCEPT USAGE, EXPRESSIONS, ... | `545` | `84493` | `72` | `GMP1L.m:1 GMP1L ; List Template Exporter ; 01-SEP-1995` | VERIFIED |
| 91 | LIBRARY | Library | LBR | `14` files: LOCAL SERIALS, PUBLISHER, FREQUENCY, ... | `1` | `84` | `1` | `LBR25P15.m:1 LBR25P15 ;ADM/DBE - Library Package Decommission ;12/21/17` | VERIFIED |
| 92 | LIGHTHOUSE | Lighthouse | LHS | none registered | `1` | `38` | `0` | `LHSRPC.m:1 LHSRPC ;ALB/BNT - LIGHTHOUSE RPCS ;30-MAR-2021` | VERIFIED |
| 93 | LIST MANAGER | List Manager | VALM | `1` files: LIST TEMPLATE | `48` | `3064` | `1` | `VALM.m:1 VALM ;MJK/ALB - List Manager ;05/13/2003  12:09` | VERIFIED |
| 94 | M XML PARSER | M XML Parser | MXML | none registered | `6` | `998` | `0` | `MXMLDOM.m:1 MXMLDOM ;SAIC/DKM - XML Parser - DOM model ;02/27/2002  13:24` | VERIFIED |
| 95 | MAILMAN | MailMan | XM | `18` files: BULLETIN, MAILBOX, MESSAGES TO BE NEW AT A LATER DATE, ... | `253` | `26955` | `20` | `XM.m:1 XM ;ISC-SF/GMB-MailMan Main Driver ;04/22/2002  14:31` | VERIFIED |
| 96 | MASH UTILITIES | MASH Utilities | ut | none registered | `13` | `2540` | `0` | `ZZUTPOST.m:1 %utPOST ;VEN-SMH/JLI - post install for M-Unit Test software ;07/04/17  12:50` | VERIFIED |
| 97 | MASTER PATIENT INDEX VISTA | Master Patient Index VistA | MPIF | `4` files: MASTER PATIENT INDEX (LOCAL NUMBERS), MPI CHECKDIGIT, MPI ICN BUILD MANAGEMENT, ... | `72` | `8133` | `4` | `MPIF001.m:1 MPIF001 ;ALB/RJS/CMC-UTILITY ROUTINE OF APIS ; 10/28/20 8:35pm` | VERIFIED |
| 98 | MCCR BACKBILLING | MCCR Backbilling | A1BM | none registered | `2` | `92` | `0` | `A1BM1.m:1 A1BM1 ;ALB/QAD - BACK BILLING STORAGE, CONTINUED ; 22 AUG 90` | VERIFIED |
| 99 | MCCR NATIONAL DATABASE - FIELD | MCCR National Database - Field | PRQS | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 100 | MEDICAL HEALTH ESCREENING | Medical Health E-Screening | MHE | none registered | `1` | `48` | `0` | `MHERPC.m:1 MHERPC ;OIT/RRP - Create Application Proxy user for Mental Health Escreening ;April 8,2021@17:09` | VERIFIED |
| 101 | MEDICATION ORDER CHECK HEALTHCARE APPLICATION | Medication Order Check Healthcare Application | PREM | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 102 | MEDICINE | Medicine | MC | `71` files: MEDICAL PATIENT, MEDICINE PACKAGE PARAMETERS, MEDICINE VIEW, ... | `361` | `23652` | `72` | `MC2310.m:1 MC2310 ;HCIOFO/DAD-PREINSTALL: DELETE CARD CATH IMAGE MULT ;7/8/97  10:25` | VERIFIED |
| 103 | MENTAL HEALTH | Mental Health | YS | `78` files: MEDICAL RECORD, PT. TEXT, CRISIS NOTE DISPLAY, ... | `646` | `56892` | `83` | `YS103PRE.m:1 YS103PRE ;HIOFO/FT - YS*5.01*103 PRE-INIT ; 2/7/11 11:54am` | VERIFIED |
| 104 | MICOM | Micom | CUAA | `7` files: MICOM LOADER, MICOM CONTENTION DEVICES, MICOM ACTION TYPES, ... | `11` | `143` | `7` | `CUAA.m:1 CUAA ;RJ WILMINGTON DE & LM COLUMBIA SC-MICOM LOADER MENU; 6-9-85` | VERIFIED |
| 105 | MOBILE MENTAL HEALTH PROGRAM | Mobile Mental Health Program | MBAD | none registered | `1` | `33` | `0` | `MBAD1PST.m:1 MBAD1PST ;HPE/ART MHPRO Patch 1 Post Install ;09/12/2016` | VERIFIED |
| 106 | MOBILE SCHEDULING APPLICATIONS SUITE | Mobile Scheduling Applications Suite | MBAA | none registered | `29` | `4192` | `0` | `MBAAAPI1.m:1 MBAAAPI1 ;OIT-PD/VSL,LAB - SCHEDULING CONSULT API ;06/23/2022` | VERIFIED |
| 107 | MRSA INITIATIVE REPORTS | Methicillin Resistant Staph Aurerus Initiative Reports | MMRS | `4` files: MRSA SITE PARAMETERS, MRSA TOOLS LAB SEARCH/EXTRACT, MDRO TYPES, ... | `16` | `3397` | `4` | `MMRSCDI.m:1 MMRSCDI ;LEIDOS/TCK - Print CDI report ; 4/10/17 2:08pm` | VERIFIED |
| 108 | MY HEALTHEVET | My HealtheVet | MHV | `7` files: HEALTH EVET REGISTER, MHV REQUEST TYPE, MHV RESPONSE MAP, ... | `98` | `12001` | `7` | `EVETAUD.m:1 EVETAUD ;;HINES/DS - Audit of communications between VistA and Health eVet ; 10/23/02 9:32am` | VERIFIED |
| 109 | NATIONAL DRUG FILE | National Drug File | PSN | `21` files: VA GENERIC, VA DRUG CLASS, MASTER DOSAGE FORM, ... | `140` | `11795` | `33` | `PSN119E.m:1 PSN119E ;BHM/DB-Environment Check for PMI data updates ; 28 Apr 2006  12:50 PM` | VERIFIED |
| 110 | NATIONAL HEALTH INFORMATION NETWORK | National Health Information Network | NHIN | none registered | `20` | `2551` | `0` | `NHINP025.m:1 NHINP025 ;EDE/SAB - post install ; June 03, 2024@12:57:56` | VERIFIED |
| 111 | NATIONAL LABORATORY TEST | National Laboratory Test | NLT | none registered | `4` | `174` | `0` | `NLTIPCK.m:1 NLTIPCK ;DALIAC/FHS - PRE-INIT ENVIRONMENT CHECK FOR NLT INSTALL` | VERIFIED |
| 112 | NATIONAL ONLINE INFORMATION SHARING | National Online Information Sharing | FSC | `45` files: NOIS CALL, NOIS COUNTER, NOIS NOTIFICATION, ... | `217` | `13616` | `0` | `FSCAFFIL.m:1 FSCAFFIL ;SLC/STAFF-NOIS Affiliation ;1/17/98  16:50` | VERIFIED |
| 113 | NATIONAL UTILIZATION MANAGEMENT INTEGRATION | National Utilization Management Integration | WEBN | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 114 | NATIONAL VISTA SUPPORT | National VistA Support | NVS | none registered | `2` | `266` | `0` | `NVSMSG.m:1 NVSMSG ;slcciofo/maw,mb-alert and messaging utility ;02:21 PM  19 Apr 2000` | VERIFIED |
| 115 | NDBI | NDBI | A7R | none registered | `3` | `211` | `0` | `A7RBIVC.m:1 A7RBIVC ;DCIOFO/CMS -STUFF PATIENT POLICY VERIFICATION DATE ;12/17/98` | VERIFIED |
| 116 | NETWORK HEALTH EXCHANGE | Network Health Exchange | AFJX | `4` files: VAMC NETWORK HEALTH EXCHANGE, VAMC NETWORK PATIENT, VAMC NETWORK HEALTH TYPES, ... | `19` | `1200` | `4` | `AFJXALRT.m:1 AFJXALRT ;FO-OAKLAND/GMB-PROCESS INFO AND ALERT USER ;3/17/99  13:42` | VERIFIED |
| 117 | NEW MEXICO HCS | New Mexico HCS | ABM | none registered | `1` | `23` | `0` | `ABMDCE.m:1 ABMDCE ;ABQ*RLA;18JAN94; DELETE CLINIC ENROLLMENTS` | VERIFIED |
| 118 | NURSING SERVICE | Nursing Service | NUR | `32` files: NURS STAFF, NURS PAY SCALE, *NURS GRADE/STEP, ... | `922` | `76940` | `33` | `NUR20PST.m:1 NUR20PST ; HCIOFO/MD-Post-Init for Patch 20` | VERIFIED |
| 119 | OCCUPATIONAL HEALTH RECORD-KEEPING SYSTEM | Occupational Health Record-Keeping System | OHRS | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 120 | OCCURRENCE SCREEN | Occurrence Screen | QAO | `14` files: QA OCCURRENCE SCREEN, QA OCCURRENCE SCREEN CRITERIA, QA OCCURRENCE REVIEW LEVEL, ... | `90` | `4884` | `14` | `QAOAUTO.m:1 QAOAUTO ;HISC/DAD-AUTO ENROLL RERUN FOR A DATE RANGE ;6/23/93  09:35` | VERIFIED |
| 121 | ODS | ODS | A1B2 | `9` files: ODS PATIENT, ODS ADMISSIONS, DISPLACED PATIENT, ... | `30` | `1548` | `10` | `A1B2ADM.m:1 A1B2ADM ;ALB/MIR - Create ODS ADMISSION record from past admission record ;23 JAN 91` | VERIFIED |
| 122 | ODS-MAS | ODS-MAS | A1B2 | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 123 | OLD DMMS | Old DMMS | PRM | none registered | `21` | `765` | `0` | `PRMOCONF.m:1 PRMOCONF ;GLRISC/JES-PRIVACY STATEMENT ; 88/11/3  1:58 PM ;` | VERIFIED |
| 124 | ONCOLOGY | Oncology | ONC | `67` files: COUNTY, ONCOLOGY PATIENT, ONCOLOGY SITE PARAMETERS, ... | `502` | `56426` | `68` | `ONC2PR12.m:1 ONC2PR12 ;Hines OIFO/RTK - Pre-Install Routine for Patch ONC*2.2*12 ;06/02/20` | VERIFIED |
| 125 | ORDER ENTRY/RESULTS REPORTING | Order Entry Results Reporting | OR | `70` files: ORDER, ORDER STATUS, NATURE OF ORDER, ... | `1433` | `195629` | `74` | `OCXBDT.m:1 OCXBDT ;SLC/RJS,CLA - BUILD OCX PACKAGE DIAGNOSTIC ROUTINES ;8/04/98  13:21` | VERIFIED |
| 126 | OUTPATIENT PHARMACY | Outpatient Pharmacy | PSO | `39` files: DUE QUESTIONNAIRE, DUE ANSWER SHEET, DUE QUESTION, ... | `907` | `119977` | `39` | `APSPT04.m:1 APSPT04 ; GENERATED FROM 'PSO INTERVENTION EDIT' INPUT TEMPLATE(#1381), FILE 9009032.4;09/17/98` | VERIFIED |
| 127 | PAID | PAID | PRS | `43` files: PAID EMPLOYEE, PAID EXTRACT, PAID DOWNLOAD MESSAGE ERROR, ... | `462` | `43339` | `48` | `PRS4P149.m:1 PRS4P149 ;ALB/DBE - ANNUITANT INDICATOR (#454.0126) SUB FILE UPDATE ;10/11/16` | VERIFIED |
| 128 | PALO ALTO HCS | Palo Alto HCS | AOV | none registered | `10` | `1148` | `0` | `AOVSIG.m:1 AOVSIG ; SLC/JER/AFE - OP Rx Summary Component (V6) ;JUN 09, 1998@17:00;` | VERIFIED |
| 129 | PATCH MODULE | Patch Module | A1AE | `5` files: DHCP PATCHES, DHCP PATCH MESSAGE, DHCP HFS MESSAGE, ... | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 130 | PATIENT ASSESSMENT DOCUMENTATION | Patient Assessment Documentation | NUPA | `14` files: NUPA SAVED NOTES, NUPA ASSESSMENT PROBLEMS, NUPA PLAN DESCRIPTION, ... | `8` | `1607` | `14` | `NUPABCL.m:1 NUPABCL ;PHOENIX/KLD; 7/1/99; ADMISSION ASSESSMENT BROKER CALL UTILITIES; 1/11/12  8:37 AM` | VERIFIED |
| 131 | PATIENT DATA EXCHANGE | Patient Data Exchange | VAQ | `18` files: *PDX TRANSACTION, *PDX DATA, *PDX PARAMETER, ... | `188` | `16372` | `18` | `VAQ1.m:1 VAQ1 ;ALB/JRP - INIT/ONIT DRIVER FOR PATCH 7;08-AUG-94` | VERIFIED |
| 132 | PATIENT REPRESENTATIVE | Patient Representative | QAC | `7` files: CONSUMER CONTACT, CONTACT ISSUE CODE, *QUALITY MATRIX, ... | `1` | `119` | `0` | `QAC2P25.m:1 QAC2P25 ;ADM/TXH - Patient Representative Package Decommission ;Aug 05, 2021@12:14` | VERIFIED |
| 133 | PATIENT-CENTERED MANAGEMENT MODULE | Patient-Centered Management Module | WEBP | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 134 | PCE PATIENT CARE ENCOUNTER | PCE Patient Care Encounter | PX | `48` files: ANCILLARY DSS ID, VSIT SITE CODES, VISIT TRACKING PARAMETERS, ... | `477` | `56129` | `51` | `AUPNPAT.m:1 AUPNPAT ;IHS/OHPRD/EDE - POST SELECTION SETS FOR PATIENT LOOKUP ; 24-MAY-1993` | VERIFIED |
| 135 | PHARMACY BENEFITS MANAGEMENT | Pharmacy Benefits Management | PSU | `1` files: PBM PATIENT DEMOGRAPHICS | `121` | `14288` | `1` | `PSU23PI.m:1 PSU23PI ;BIR/MFR - Post-Install to update the HL LOGICAL LINK file w/ correct DNS DOMAIN ;30 OCT 2017` | VERIFIED |
| 136 | PHARMACY DATA MANAGEMENT | Pharmacy Data Management | PSS | `28` files: DRUG, DRUG ELECTROLYTES, DRUG CLASSIFICATION, ... | `381` | `42260` | `28` | `PSS0052.m:1 PSS0052 ;BIR/JLC-POPULATE FIRST SERVICE DATE ;01/14/2002` | VERIFIED |
| 137 | PHARMACY ENTERPRISE CUSTOMIZATION SYSTEM | Pharmacy Enterprise Customization System | PREC | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 138 | PHARMACY PRESCRIPTION PRACTICE | Pharmacy Prescription Practice | PPP | none registered | `1` | `79` | `0` | `PPP44PI.m:1 PPP44PI ;BIRM/JAM - Post Install to remove PPP data and DDs ;06/05/09` | VERIFIED |
| 139 | PHARMACY PRODUCT SYSTEM-NATIONAL | Pharmacy Product System - National | PREN | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 140 | PHOENIX VAMC | Phoenix VAMC | APG | none registered | `12` | `1415` | `0` | `APGIDO.m:1 APGIDO ;PHX/GEH ;PATIENT IDENTIFIERS IN FILE 2` | VERIFIED |
| 141 | POLICE & SECURITY | Police and Security | ES | `18` files: ESP MASTER NAME INDEX, ESP ACTIVITY REPORT, ESP POLICE REGISTRATION LOG, ... | `106` | `5733` | `18` | `ES1P46.m:1 ES1P46 ;PHOENIX/KLD - Patch ES*1*46 Post-init - remove W,D,L file access to Police files; 5/15/09  4:04 PM` | VERIFIED |
| 142 | PROBLEM LIST | Problem List | GMPL | `7` files: PROBLEM SELECTION LIST, PROBLEM SELECTION LIST CONTENTS, PROBLEM SELECTION CATEGORY, ... | `95` | `10835` | `8` | `GMPL.m:1 GMPL ; SLC/MKB/AJB/TC -- Problem List Driver;09/07/17  13:29` | VERIFIED |
| 143 | PROGRESS NOTES | Progress Notes | GMN | none registered | `8` | `248` | `0` | `GMN1POST.m:1 GMN1POST ;ISC-SLC/MJC;POST INIT FOR BATCH PRT PATCH;12-27-94 2:07pm` | VERIFIED |
| 144 | PROSTHETICS | Prosthetics | RMPR | `39` files: RECORD OF PROS APPLIANCE/REPAIR, PROS RETURNED/CONDEMNED, PROSTHETICS RE-ISSUE ITEM, ... | `488` | `47943` | `40` | `RMPOBIL0.m:1 RMPOBIL0 ;EDS/MDB/HINES CIOFO/HNC - HOME OXYGEN BILLING TRANSACTIONS ;7/24/98  07:34` | VERIFIED |
| 145 | PROSTHETICS VISION 4 SIGHT II | Prosthetics Vision 4 Sight II | RMPV | none registered | `18` | `2267` | `0` | `RMPV0RMPRDIS.m:1 RMPV0RMPRDIS ; OIT/JDA - Adapted from RMPRDIS; Dec 01, 2024@21:44:41` | VERIFIED |
| 146 | PROVIDENCE VAMC | Providence VAMC | AQA | none registered | `5` | `507` | `0` | `AQAOBJ.m:1 AQAOBJ ;PROVIDENCE/GD;APRIL 2000;TIU OBJECTS - LAB TESTS & PANELS (TRENDS);` | VERIFIED |
| 147 | QUALITY ASSURANCE INTEGRATION | Quality Assurance Integration | QAQ | `3` files: QUALITY ASSURANCE SITE PARAMETERS, AD HOC MACRO, QA AUDIT | `22` | `1174` | `3` | `QAQ171EN.m:1 QAQ171EN ;ALB/CM environment check routine ;05/07/96` | VERIFIED |
| 148 | QUASAR | Quasar | ACKQ | `10` files: CDR ACCOUNT, A&SP DIAGNOSTIC CONDITION, A&SP PATIENT, ... | `110` | `13937` | `10` | `ACKQ316P.m:1 ACKQ316P ;ALB/BR-Compile Templates;` | VERIFIED |
| 149 | RADIOLOGY/NUCLEAR MEDICINE | Radiology Nuclear Medicine | RA | `40` files: CONTRACT/SHARING AGREEMENTS, RAD/NUC MED PATIENT, NUC MED EXAM DATA, ... | `516` | `55689` | `44` | `RA.m:1 RA ;HCIOFO/SG - RADIOLOGY/NUCLEAR MEDICINE (README) ; 1/22/08 11:30am` | VERIFIED |
| 150 | REAL TIME LOCATION SYSTEM | Real Time Location System | VIAA | `1` files: PENDING RTLS EVENTS | `12` | `1172` | `0` | `VIAAEAD.m:1 VIAAEAD ;ALB/CR - RTLS Multiple RPCs for Engineering ;5/4/16 10:08am` | VERIFIED |
| 151 | RECORD TRACKING | Record Tracking | RT | `14` files: RECORDS, REQUESTED RECORDS, MISSING RECORDS, ... | `154` | `8189` | `15` | `RT.m:1 RT ;MJK/TROY ISC;Record Tracking Main Options; ; 2/2/87  8:50 AM ;` | VERIFIED |
| 152 | REGISTRATION | Registration | DG | `157` files: PATIENT, ELIGIBILITY CODE, MAS ELIGIBILITY CODE, ... | `2184` | `220202` | `167` | `DG10.m:1 DG10 ;ALB/MRL,DAK,AEG,PHH,TMK,ASMR/JD-LOAD/EDIT PATIENT DATA ; 09/30/15 @ 08:34` | VERIFIED |
| 153 | RELEASE OF INFORMATION | Release Of Information | DSIR | `30` files: DSIR NEW REQUESTOR, DSIR SF 544, DSIR LABELS, ... | `29` | `5761` | `28` | `DSIRBIL.m:1 DSIRBIL ;AMC/EWL - Document Storage System;Billing RPC's and other ;04/14/2011 11:18` | VERIFIED |
| 154 | REMOTE ORDER/ENTRY SYSTEM | Remote Order Entry System | RMPF | `15` files: STATION ORDER, ORDER TYPE, ORDER STATUS, ... | `140` | `8332` | `15` | `RMPC6.m:1 RMPC6 ;DDC/KAW-POST-INIT FOR ROES PATCH RMPF*1.1*6-AHS;;07/02/93  9:14 AM` | VERIFIED |
| 155 | RICHMOND VAMC | Richmond VAMC | AQD | none registered | `2` | `106` | `0` | `AQDBAR.m:1 AQDBAR ;CGA/RAF routine to print Codabar and Code 128 barcodes; 20 Apr 06` | VERIFIED |
| 156 | RPC BROKER | RPC Broker | XWB | `2` files: REMOTE PROCEDURE, RPC BROKER SITE PARAMETERS | `40` | `5230` | `3` | `XWB2HL7.m:1 XWB2HL7 ;ISF/RWF - Remote RPC via HL7 ;08/24/09  14:32` | VERIFIED |
| 157 | RUN TIME LIBRARY | Run Time Library | RGUT | none registered | `30` | `2462` | `0` | `RGUT.m:1 RGUT ;CAIRO/DKM - General purpose utilities;17-Sep-1998 14:14;DKM` | VERIFIED |
| 158 | SALT LAKE OIFO | Salt Lake OIFO | A5 | none registered | `5` | `375` | `0` | `A5A5.m:1 A5A5 ;FIX USER/PERSON STRUCTURE CJS/SLC ; 8/27/86  3:05 PM ;` | VERIFIED |
| 159 | SCHEDULING | Scheduling | SD | `100` files: SD TELE HEALTH STOP CODE FILE, CLINIC STOP, LOCATION TYPE, ... | `1830` | `225049` | `102` | `SC40447P.m:1 SC40447P ;BP-CIOFO/TEH CROSS-REFERENCE REPAIR UTILITY ; 28 Apr 04  04:11PM` | VERIFIED |
| 160 | SCREEN HANDLER FOR FILEMAN | Screen Handler for Fileman | DJ | `2` files: FM SCREEN USER, FM SCREEN DRIVER | `20` | `741` | `2` | `DJ.m:1 DJ ;JA/VDC2 SCREEN HANDLER  ; 05 Dec 86  9:19 AM` | VERIFIED |
| 161 | SEA ISLAND SYSTEM REGISTRATION | Sea Island Systems Registration | SIS | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 162 | SHIFT HANDOFF TOOL | Shift Handoff Tool | CRHD | `4` files: CRHD HANDOFF PARAMETERS, CRHD TEMPORARY DATA, CRHD HOT TEAM PATIENT LIST, ... | `19` | `2102` | `4` | `CRHD.m:1 CRHD ; CAIRO/CLC - GET THE PATIENT DATA ELEMENTS FOR CHANGEOVER LIST ;04-Mar-2008 16:00;CLC` | VERIFIED |
| 163 | SILVER SPRING OIFO | Silver Sprint OIFO Applications | A2 | `1` files: VISTA APPLICATIONS | `6` | `337` | `1` | `A2APAT1.m:1 A2APAT1 ;WASH/PEH - CHECK PATCH ROUTINE FINDER ;2/10/93  15:50` | VERIFIED |
| 164 | SOCIAL WORK | Social Work | SOW | `11` files: SOCIAL WORK CASE, SOCIAL WORK SITE PARAMETERS, COST DISTRIBUTION CENTER, ... | `1` | `84` | `1` | `SOW3P65.m:1 SOW3P65 ;ADM/DBE - Social Work Package Decommission ;5/9/19` | VERIFIED |
| 165 | SPINAL CORD DYSFUNCTION | Spinal Cord Dysfunction | SPN | `13` files: SCD (SPINAL CORD) REGISTRY, SCD NLOI CATEGORY, ETIOLOGY, ... | `4` | `172` | `0` | `SPNLNTEG.m:1 SPNLNTEG ;ISC/XTSUMBLD KERNEL - Package checksum checker ;SEP 12, 1994@13:02:13` | VERIFIED |
| 166 | SUICIDE HOTLINE | Suicide Hotline | SH | none registered | `4` | `235` | `0` | `SHER1.m:1 QIP3NUR1 ;B'HAM ISC/SAB,WRT-QUIC Neuroleptic Meds/Outpatient ; [ 10/25/93  9:48 AM ]` | VERIFIED |
| 167 | SURGERY | Surgery | SR | `40` files: SURGERY, ICD SEARCH API, PERSON FIELD RESTRICTION, ... | `694` | `37682` | `41` | `SR00109.m:1 SR00109 ;BIR/JLC - CONVERT DEFAULT BLOOD COMPONENTS;30 JUL 02` | VERIFIED |
| 168 | SURVEY GENERATOR | Survey Generator | QAP | `4` files: SURVEY, DEMOGRAPHIC REFERENCE, SURVEY QUESTIONS, ... | `39` | `1611` | `4` | `QAP2P08.m:1 QAP2P08 ; ALB/MJB - SET QAP OPTIONS OUT OF ORDER ;` | VERIFIED |
| 169 | TBI - TRAUMATIC BRAIN INJURY | TBI - Traumatic Brain Injury | TBI | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 170 | TEMPORARY GLOBALS | Temporary Globals | none | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 171 | TEXT INTEGRATION UTILITIES | Text Integration Utility | TIU | `34` files: TIU DOCUMENT, TIU DOCUMENT DEFINITION, TIU UPLOAD BUFFER, ... | `548` | `58842` | `34` | `GMRPNCW.m:1 GMRPNCW ;SLC/DJP,MKB,MJC - CWAD Utility ;Jan 13, 2021@10:55` | VERIFIED |
| 172 | TOOLKIT | Toolkit | XT | `25` files: PATCH MONITOR, PATCH MONITOR PARAMETER, DUPLICATE RECORD, ... | `288` | `29281` | `26` | `AWCMCPR1.m:1 AWCMCPR1        ;VISN 7/THM-CPRS MONITOR ;Feb 27, 2004` | VERIFIED |
| 173 | UTILIZATION MANAGEMENT ROLLUP | Utilization Management Rollup | IBQ | `1` files: UTILIZATION MANAGEMENT ROLLUP | `39` | `2169` | `1` | `IBQL356.m:1 IBQL356 ;LEB/MRY - UM ROLLUP - IBT DATA EXTRACTS ; 6-JUN-95` | VERIFIED |
| 174 | UTILIZATION REVIEW | Utilization Review | PRMQ | `2` files: UTILIZATION REVIEW CONFIGURATION, UTILIZATION REVIEW | `38` | `1729` | `3` | `PRMQDGPM.m:1 PRMQDGPM ;Chicago ISC/DDA-  PATIENT MOVEMENT DRIVER ;7/22/90  15:32` | VERIFIED |
| 175 | VA CERTIFIED COMPONENTS - DSSI | VA Certified Components - DSSI | DSIC | none registered | `66` | `8276` | `0` | `DSICCPT.m:1 DSICCPT ;DSS/SGM - UTILITIES FOR ACCESSING CODE FILES ;07/09/2004 09:36` | VERIFIED |
| 176 | VA FILEMAN | VA FileMan | DI | `45` files: INDEX, DESTINATION, KEY, ... | `861` | `95215` | `50` | `Packages/VA FileMan/Routines/DIC.m:1` File and data-dictionary engine: the lookup `DIC` and the data-editing engine `DIE` | VERIFIED |
| 177 | VA POINT OF SERVICE | VA Point of Service | VPS | `9` files: VPS CONFIG HISTORY, VPS HL7 SITE PARAMETERS, VPS ALLERGY DISCREPANCY INDICATORS, ... | `48` | `8503` | `9` | `VPSALL01.m:1 VPSALL01 ;DALOI/KML - Retrieve Allergies for Vetlink ;11/20/11 15:30` | VERIFIED |
| 178 | VA-DOD SHARING | VA-DOD Sharing | ID | `1` files: FEDERAL GRADES-RANKS | `0` | `0` | `1` | no routine directory on disk to cite | NOT VERIFIED |
| 179 | VBECS | VBECS | VBEC | `7` files: VBECS WORKLOAD CAPTURE, VBECS DSS EXTRACT, VBEC INTEGRITY, ... | `63` | `7629` | `7` | `VBEC2P1.m:1 VBEC2P1 ;RLM/VBEC - VBECS PATCH PREINSTALL ROUTINE ; Jan 04, 2018@15:33` | VERIFIED |
| 180 | VDEF | VDEF | VDEF | `7` files: VDEF EVENT DESCRIPTION, VDEF EVENT SUBTYPES, VDEF REQUESTOR, ... | `12` | `1300` | `7` | `VDEFCONT.m:1 VDEFCONT ;INTEGIC/AM & BPOIFO/JG - VDEF CONTROL PROGRAM ; 16 Nov 2005  1:08 PM` | VERIFIED |
| 181 | VENDOR - AUDIOFAX INC. | Vendor - Audiofax Inc | VEX | none registered | `1` | `177` | `0` | `VEXRX.m:1 VEXRX    ;MUSKOGEE VAMC/GLD - AUDIOFAX SUBROUTINE - 6-21-94` | VERIFIED |
| 182 | VENDOR - DOCUMENT STORAGE SYS | Vendor - Document Storage Systems | VEJD | none registered | `128` | `12324` | `0` | `VEJDAUD0.m:1 VEJDAUD0 ;DBB;AUDIT RPC CALLS` | VERIFIED |
| 183 | VENDOR - ISI | Vendor - ISI | ISI | `4` files: ISI PT IMPORT TEMPLATE, ISIJ DYNAMIC QUERY STATS, ISIJ FAVORITES, ... | `61` | `7615` | `4` | `ISIDICR1.m:1 ISIDICR1 ; ISI/JHC - RPCs for Dictation ; 10/17/2022` | VERIFIED |
| 184 | VENDOR - PIONEER | Vendor - Pioneer | VEC | none registered | `30` | `1129` | `2` | `VEC1102.m:1 START ; SG` | VERIFIED |
| 185 | VETERANS AUTHORIZATION AND PREFERENCES | Veterans Authorization and Preferences | WEBA | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 186 | VETERANS DATA INTEGRATION AND FEDERATION | Veterans Data Integration and Federation | VDI | none registered | `1` | `55` | `0` | `VDI1P2.m:1 VDI1P2 ;ALB/MRY - Patch 2 Post-Init ; 3/23/2023` | VERIFIED |
| 187 | VETERANS HEALTH IDENTIFICATION CARD | Veterans Health Identification Card | WEBC | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 188 | VIRTUAL PATIENT RECORD | Virtual Patient Record | VPR | `2` files: VPR SUBSCRIPTION, VPR CONTAINER | `105` | `13554` | `2` | `VPR1P36.m:1 VPR1P36 ;SLC/MKB/CMF -- Patch 36 CTP ;9/13/23  10:46` | VERIFIED |
| 189 | VISN 20 | VISN 20 | AXV | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 190 | VISTA INTEGRATION ADAPTER | VistA Integration Adapter | VIAB | none registered | `16` | `2778` | `0` | `VIAB1P22.m:1 VIAB1P22 ;ALB;DRP - VIA RPCs ;04/05/2016` | VERIFIED |
| 191 | VISTA PACKAGE SIZING UTILITY | VistA Package Sizing Utility | A1VS | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 192 | VISTA WEB | VistA Web | WEBV | none registered | `1` | `71` | `0` | `WEBVY15.m:1 WEBVY15 ;SLC/SLCOIFO-Pre and Post-init for patch WEBV*1*15 ;07/08/08 13:54` | VERIFIED |
| 193 | VISTALINK | VistALink | XOBV | `3` files: VISTALINK LISTENER CONFIGURATION, VISTALINK LISTENER STARTUP LOG, VISTALINK MESSAGE TYPE | `18` | `2494` | `3` | `XOBV8P.m:1 XOBV8P ;RTW/HDSO - VistaLink Post-Init ; 06/11/2025  13:00` | VERIFIED |
| 194 | VISTALINK SECURITY | VistALink Security | XOBS | none registered | `7` | `1118` | `0` | `XOBSCAV.m:1 XOBSCAV ;; kec/oak/TECHNATOMY/PB - VistaLink Access/Verify Security ; 12/09/2002  17:00` | VERIFIED |
| 195 | VISUAL IMPAIRMENT SERVICE TEAM | Visual Impairment Service Team | ANRV | `12` files: VIST ROSTER, VIST PARAMETERS, VIST EYE DIAGNOSIS, ... | `32` | `1964` | `12` | `ANRV4P6.m:1 ANRV4P6 ; HOIFO/CD - Post Init Version Control ; 8/5/03 2:55pm` | VERIFIED |
| 196 | VOLUNTARY SERVICE SYSTEM | Voluntary Service System | VSS | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 197 | VOLUNTARY TIMEKEEPING | Voluntary Timekeeping | ABSV | `28` files: VOLUNTARY MASTER, VOLUNTARY TEMPORARY LOG, VOLUNTARY MEAL TICKET, ... | `1` | `105` | `0` | `ABSV4P45.m:1 ABSV4P45 ;LKG/OI&T - VOLUNTARY TIMEKEEPING PKG DECOMMISSIONING ;12/10/20  10:35` | VERIFIED |
| 198 | VPE SHELL | VPE Shell | VEEM | `5` files: VPE RTN LBRY, VPE PERSON, VPE RTN VERSIONING, ... | `339` | `27782` | `6` | `VEEMI001.m:1 VEEMI001 ; ; 04-JAN-2004` | VERIFIED |
| 199 | WASHINGTON VAMC | Washington VAMC | ATS | none registered | `2` | `118` | `0` | `ATSHECTR.m:1 ATSHECTR ;WVAMC/HAG-TERMINATE USERS THAT HAVE NOT SIGNED ON OVER 120 DAYS;1/12/95  15:09 ;1/3/96  09:03` | VERIFIED |
| 200 | WEB SERVICES CLIENT | Web Services Client | XOBW | `3` files: WEB SERVICE, WEB SERVER, WEB SERVER LOOKUP KEY | `19` | `3317` | `3` | `Packages/Web Services Client/Routines/XOBWLIB.m:1` SOAP/HTTP client for VistA web services: the HWSC utilities library `XOBWLIB` and the environment check `XOBWENV` | VERIFIED |
| 201 | WEBVRAM | WEBVRAM | WEBG | none registered | `7` | `575` | `0` | `WEBG012P.m:1 WEBG012P ; SLC/JAS - WEBG*3*12 Pre/Post Init Routine; Mar 31, 2023@3:15 PM` | VERIFIED |
| 202 | WEST PALM BEACH VAMC | West Palm Beach VAMC | AXA | `5` files: MODIFICATIONS TO NATIONAL PACKAGES NEW, PATCH STATUS, PATCH PACKAGE, ... | `21` | `2448` | `5` | `AXAFM.m:1 AXAFM ;WPB/JLTP ; PROGRAMMING WITH FILEMAN CALLS ; 11-AUG-98` | VERIFIED |
| 203 | WIRELESS MEDICATION ADMIN | Wireless Medication Administration | WMA | none registered | not on disk | not on disk | not on disk | no routine directory on disk to cite | NOT VERIFIED |
| 204 | WOMEN'S HEALTH | Womens Health | WV | `26` files: WV PATIENT, WV CASE MANAGER, WV MATERNITY CARE COORDINATOR, ... | `128` | `15967` | `25` | `WV1024P.m:1 WV1024P ;ISP/RFR - PATCH 24 INSTALLATION TASKS;03/25/2020` | VERIFIED |
| 205 | WOUNDED INJURED & ILL WARRIORS | Wounded Injured and Ill Warriors | WII | `2` files: WII ADMISSIONS DISCHARGES, WII PARAMETERS | `10` | `708` | `2` | `WIIACT4.m:1 WIIACT4 ;VISN20/WDE/WHN/WII Admission & Discharges or OIE-OEF PTS TO VISN CONTACT` | VERIFIED |

Three reading notes on the columns. `Registered files` counts the file numbers the registry pairs with the package — `Packages.csv` wraps long lists across continuation rows, and the count is of the paired number-and-name entries, so the IFCAP row's `137` is the length of its file list and not its last file number. `Routines`, `Lines of M` and `Global exports` are the per-package measurements of `blueprint/understand/data/packages.csv`, and a package with no directory on disk carries nothing in them because there is nothing to measure. `Source evidence` is a citation whose line opens to a non-empty line; the five hand-written rows are the only rows in which the evidence column states a function in words of this document's own.

## 3 Every IFCAP option of type R or of type A

`774` options follow, one row each, grouped by namespace. Every row carries the option's identity from `blueprint/understand/data/options.csv`, the routine it enters, and an access marking with the evidence for it beside it.

### 3.1 The access rule, stated once

An option is marked **Writing** when at least one write site exists in its routine closure, and **Read-only** when none does. The rule needs its four parts fixed, because each of them decides rows.

- **The closure.** The row of `blueprint/understand/data/closures.csv` for the option's `entry_point`: its root routine, its `depth_limit` of `3`, and the routines within three routine references of that root. `840` such rows exist for `670` distinct entry points, and `2,096` routines appear in the union of the closures of this population, `2,082` of which the export carries. An option whose entry point is empty has no closure row.
- **What counts as a write.** Two forms, and nothing else. First, a `SET`, `KILL` or `MERGE` whose destination is a global: the left-hand side of the assignment begins with `^`, including a piece assignment such as `$P(^G(...),U,n)=`, and the global's root is not one of the session-state roots listed under Assumptions — the scratch roots `^TMP`, `^UTILITY`, `^XUTL`, `^DISV`, `^XTMP` and `^ZZTMP`, the TaskMan queue state `^%ZTSK`, `^%ZTUCI` and `^%ZTSCH`, and the device handler's `^%ZIS` and `^%ZISL`. Second, a `DO` call to a FileMan editing engine — `^DIE`, `^DIK`, `^DIWE` or `^DIEZ` under any tag except the read-only tags `GET`, `GET1`, `PUT`, `FIND`, `FIND1`, `CHECK`, `CHK`, `NOW`, `ASK`, `LOOK`, `LOOKUP`, `VAL` and `VALID`. `EN1^DIP`, the print-and-sort driver, is not a write, and no `$$` function call is.
- **What the scan reads.** Every line of every closure routine, whatever tag the line belongs to, with string literals and trailing comments removed before the test. The scan is textual and tag-blind: a write that sits under a tag the option never enters still counts, and a write performed by `XECUTE`, by indirection or inside a routine the export does not carry is not seen at all.
- **Which site the row cites.** One site per option: the write site nearest the entry routine by the number of routine references between them; among sites at equal distance, a global whose root begins `PRC` first, then a FileMan filing call, then any other global, and then the routine's name in ascending order. The Evidence cell gives the routine and line, what the line does, the site's kind and its distance from the entry routine.

The marking carries the tag the evidence supports. A `Writing` row is `VERIFIED`: a site is cited, and the line it cites performs the write. A `Read-only` row whose closure was scanned is `INFERRED`, because an absence of write sites is an inference from a scan rather than a verification of a behaviour. A `Read-only` row whose closure could not be scanned — the entry routine is absent from the export, or the option enters no code — is `NOT VERIFIED`, because the inference has nothing to rest on.

### 3.2 The entry point column

The entry point is the CSV's `entry_point` column, copied and not re-read: the first `TAG^ROUTINE` of node 25 where node 25 holds a call (`620` options), the first of node 20 where node 25 is empty (`153` options, marked *node 20* in the table), a bare routine name where the node names a routine with no tag, `unresolved` where both nodes are empty (`1` option, IEN `4628`), and `unresolved` never otherwise. The `Entry action` and `Action` columns are the node 20 and node 25 values as the CSV holds them, and `(empty)` is an empty node.

### 3.3 What the measurement found

The marking splits `767` to `7`, and the seven are the options whose closure holds no write site: one whose closure was scanned and holds no write site, option `1900` on `PRCHRPT3`, five whose entry routine the export does not carry — options `7719`, `3094`, `3095`, `3096` and `3098` — and one that enters no code, option `4628`. Apart from `1900`, no option whose entry routine the export carries has a closure free of writes at depth `3`, which is a property of the export rather than of the options: the FileMan and Kernel editing engines sit within three routine references of nearly every IFCAP routine.

| Measure | Count | Derivation | Tag |
|---|---|---|---|
| Options marked Writing | `767` | rows of the section 3 tables carrying `Writing` | VERIFIED |
| Options marked Read-only | `7` | rows carrying `Read-only` | VERIFIED |
| … of those, closure scanned and free of writes | `1` | option `1900`, closure `PRCHRPT3`, `53` lines | VERIFIED |
| … of those, entry routine absent from the export | `5` | `PRCMDOC`, `PRCMTR` (twice), `PRCMRD`, `RC`, each with `root_exists` no in `blueprint/understand/data/closures.csv` | VERIFIED |
| … of those, no code entered | `1` | option `4628`, nodes 20 and 25 both empty | VERIFIED |

The distance of the cited site from the entry routine is the second measure, and it separates a write the option's own code performs from one it reaches through a routine it calls.

| Distance of the cited write site | Options | What it means | Tag |
|---|---|---|---|
| The option's own entry routine | `255` | the entry routine itself writes, so the write is the option's own code | VERIFIED |
| One routine reference away | `348` | a routine the entry routine calls writes | VERIFIED |
| Two routine references away | `151` | a routine two calls out writes | VERIFIED |
| Three routine references away | `13` | a routine at the closure's depth limit writes | VERIFIED |
| No site | `7` | closure scanned and free of writes, absent, or not entered | VERIFIED |

The third measure is the kind of the cited site, which separates business data from the engines that edit it.

| Kind of the cited site | Options | Example site | Tag |
|---|---|---|---|
| A global whose root begins `PRC` | `576` | `PRCFSITE.m:53` | VERIFIED |
| A FileMan filing call | `135` | `DIE.m:76` calling `DIEN^DIWE` | VERIFIED |
| Any other global | `56` | `GECSMUT2.m:21` writing `^GECS` | VERIFIED |
| No site | `7` | — | VERIFIED |

The sites are heavily shared, which is the most important qualification on the whole column: `222` distinct write sites carry the `767` cited rows, and six of them carry `329` rows between them — `PRCFSITE.m:53` for `169` options, `DIE.m:76` for `57`, `DII.m:18` for `51`, `GECSMUT2.m:21` for `22`, `PRCFAC.m:13` for `20` and `RCMSITE.m:37` for `10`. The first of those sits under the tag `PRIMARY`, the input transform of file 411 field 21 at `Packages/IFCAP/Routines/PRCFSITE.m:47`, whose write at line :53 resets the primary-station flag; it is reached because `PRCFSITE` is called by nearly every IFCAP option and because the scan is tag-blind. A `Writing` marking therefore states that a write exists somewhere in the closure, and section 3.6 states what it does not state.

### 3.4 The tables, grouped by namespace

The namespace of a row is the first four characters of the first token of the option's name, which is how the export's prefixes are conventionally read, and the seventeen groups that result appear in descending size: `PRCH` `199`, `PRCA` `166`, `PRCP` `100`, `PRCF` `66`, `PRCS` `59`, `PRCB` `53`, `PRCN` `35`, `PRCE` `20`, `PRC` `14`, `PRCC` `14`, `PRCT` `12`, `PRCD` `11`, `PRCG` `8`, `PRCU` `6`, `PRCO` `5`, `PRCM` `4` and `PRCV` `2`. The registry also registers a `PRX` prefix at `Packages.csv:971`, and no option of type R or A carries it, so the group is empty and is not printed. All `774` rows of `blueprint/understand/data/options.csv` whose type is `R` or `A` appear once and once only, and the count is the check section 5 reports.


#### Namespace `PRCH` — `199` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `1756` | `PRCHPC PO ADD` | R | (empty) | `EN5^PRCHE` | `EN5^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1757` | `PRCHPC ITEM EDIT` | R | (empty) | `EN1^PRCHE` | `EN1^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1758` | `PRCHPC VEN EDIT` | R | (empty) | `PRCHE1` | `PRCHE1` | Writing | `PRCHE1.m:25` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1759` | `PRCH SITE EDIT` | R | (empty) | `EN2^PRCHE` | `EN2^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1762` | `PRCHOUT FCP` | R | (empty) | `EN5^PRCHRPT2` | `EN5^PRCHRPT2` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1768` | `PRCHPM PO REC` | R | (empty) | `PRCHREC` | `PRCHREC` | Writing | `PRCHREC.m:56` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1770` | `PRCHPC AMEND` | R | `K PRCHREQ` | `PO^PRCHMA` | `PO^PRCHMA` | Writing | `PRCHMA.m:111` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1771` | `PRCHPM REC PRNT` | R | (empty) | `EN4^PRCHRPT` | `EN4^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1801` | `PRCHPC PO PRNT F` | R | (empty) | `EN1^PRCHRPT` | `EN1^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1802` | `PRCHPC PO PRNT S` | R | (empty) | `EN^PRCHRPT` | `EN^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1803` | `PRCH DSPL PO` | R | (empty) | `EN3^PRCHRPT` | `EN3^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1807` | `PRCH EMPLOYEE EDIT` | R | (empty) | `EN10^PRCHE` | `EN10^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1809` | `PRCHPC PO EDIT` | R | (empty) | `EN6^PRCHE` | `EN6^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1812` | `PRCHOUT PAM` | R | (empty) | `EN2^PRCHRPT` | `EN2^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1814` | `PRCHPM PO DEL REC` | R | (empty) | `EN8^PRCHE` | `EN8^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1815` | `PRCH COMNUM EDIT` | R | (empty) | `EN9^PRCHE` | `EN9^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1854` | `PRCHPM REQST` | R | (empty) | `EN^PRCHG` | `EN^PRCHG` | Writing | `PRCHG.m:19` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1855` | `PRCHPC ASSIGN REQUEST` | R | (empty) | `EN1^PRCHG` | `EN1^PRCHG` | Writing | `PRCHG.m:19` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1871` | `PRCHPC ADMINCERT EDIT` | R | (empty) | `EN11^PRCHE` | `EN11^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1872` | `PRCHPM CS ADD` | R | (empty) | `CCS^PRCFALOG` | `CCS^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `1873` | `PRCHPM CS EDIT` | R | (empty) | `ECS^PRCFALOG` | `ECS^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `1876` | `PRCH FCP BALANCE` | R | (empty) | `EN5^PRCHRPT` | `EN5^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1877` | `PRCH ITEM HIST` | R | (empty) | `EN^PRCHRPT1` | `EN^PRCHRPT1` | Writing | `PRCHRPT1.m:19` sets `^TEMP`: non-PRC global, the option's entry routine | VERIFIED |
| `1878` | `PRCH ITEM CAT` | R | (empty) | `EN1^PRCHRPT1` | `EN1^PRCHRPT1` | Writing | `PRCHRPT1.m:19` sets `^TEMP`: non-PRC global, the option's entry routine | VERIFIED |
| `1881` | `PRCHOUT SF18` | R | (empty) | `EN6^PRCHRPT` | `EN6^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1897` | `PRCHPC DEL EDIT` | R | (empty) | `EN12^PRCHE` | `EN12^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1900` | `PRCHPM 2237 DEL` | R | (empty) | `DEL2237^PRCHRPT3` | `DEL2237^PRCHRPT3` | Read-only | closure is the single routine `PRCHRPT3` (`53` lines); its only writes are to the scratch global `^TMP` at `PRCHRPT3.m:4`, and no FileMan filing call appears | INFERRED |
| `1901` | `PRCH DISPLAY PO` | R | (empty) | `EN3^PRCHRPT` | `EN3^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1902` | `PRCHPC RETURN REQUEST` | R | (empty) | `EN2^PRCHG` | `EN2^PRCHG` | Writing | `PRCHG.m:19` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1903` | `PRCH REQ DSP` | R | (empty) | `EN7^PRCHRPT` | `EN7^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1904` | `PRCHPM REQST SPLIT` | R | (empty) | `EN3^PRCHG` | `EN3^PRCHG` | Writing | `PRCHG.m:19` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1907` | `PRCHPC PO BLD LST` | R | (empty) | `EN4^PRCHRPT5` | `EN4^PRCHRPT5` | Writing | `PRCHRPT5.m:53` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1908` | `PRCHPC PO PRNT FROM LST` | R | (empty) | `EN4^PRCHRPT6` | `EN4^PRCHRPT6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1914` | `PRCH DISPLAY ITEM` | R | (empty) | `EN8^PRCHRPT` | `EN8^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1915` | `PRCH DISPLAY VENDOR` | R | (empty) | `PRCHVEND` | `PRCHVEND` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `1928` | `PRCH ADJUSTMENT VOUCHER` | R | (empty) | `EN14^PRCHE` | `EN14^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1942` | `PRCHPC PO CANCEL` | R | (empty) | `EN7^PRCHEA` | `EN7^PRCHEA` | Writing | `PRCHEA.m:13` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1943` | `PRCHPC PO REMOVE 2237` | R | (empty) | `PRCHE2` | `PRCHE2` | Writing | `PRCHE2.m:30` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1946` | `PRCHPC VEN INACTIVATE` | R | (empty) | `EN1^PRCHEA1` | `EN1^PRCHEA1` | Writing | `PRCVIT.m:25` sets `^PRCV`: PRC business global, depth 1 of the closure | VERIFIED |
| `1947` | `PRCHPC ITEM INACTIVATE` | R | (empty) | `EN2^PRCHEA1` | `EN2^PRCHEA1` | Writing | `PRCVIT.m:25` sets `^PRCV`: PRC business global, depth 1 of the closure | VERIFIED |
| `4164` | `PRCHPM RQ NEW` | R | (empty) | `EN3^PRCHEA` | `EN3^PRCHEA` | Writing | `PRCHEA.m:13` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4165` | `PRCHPM RQ EDIT` | R | (empty) | `EN4^PRCHEA` | `EN4^PRCHEA` | Writing | `PRCHEA.m:13` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4290` | `PRCHPM REQN BLD LST` | R | (empty) | `EN1^PRCHRPT5` | `EN1^PRCHRPT5` | Writing | `PRCHRPT5.m:53` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4291` | `PRCHPM REQN PRNT FROM LST` | R | (empty) | `EN1^PRCHRPT6` | `EN1^PRCHRPT6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4292` | `PRCHPM REQN EDIT` | R | (empty) | `EN4^PRCHG` | `EN4^PRCHG` | Writing | `PRCHG.m:19` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `4294` | `PRCHPM CS CREATE (ACQUISITION)` | R | (empty) | `EN1^PRCHEC` | `EN1^PRCHEC` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4295` | `PRCHPC PO GRAB` | R | (empty) | `EN8^PRCHEA` | `EN8^PRCHEA` | Writing | `PRCHEA.m:13` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4297` | `PRCHPM CS BATCH & PRINT` | R | (empty) | `BATCH^PRCFALOG` | `BATCH^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4298` | `PRCHPM CS TRANSMIT` | R | (empty) | `TRANSMIT^PRCFALOG` | `TRANSMIT^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4299` | `PRCHOUT FPDS CONTRACT` | A | `S DIC="^PRC(442,",L=0,FLDS="[PRCH FPDS CONTRACT # PRINT]",BY="[PRCH FPDS CONTRACT #]",FR="?,,,"_PRC("SITE")_"-",TO="?,,,"_PRC("SITE")_"z" D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `4300` | `PRCHOUT FPDS LI` | A | `S DIC="^PRC(442,",L=0,FLDS="[PRCH FPDS LI PRINT]",BY="[PRCH FPDS LI]",FR="?,"_PRC("SITE")_",9,",TO="?,"_PRC("SITE")_"z,," D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `4301` | `PRCHOUT FPDS PO REG` | A | `D AUDIT^R2IVVOA S DIC="^PRC(442,",L=0,FLDS="[PRCH FPDS PO REG PRINT]",BY="[PRCH FPDS PO REG]",FR="?,9,,"_PRC("SITE")_"-",TO="?,,,"_PRC("SITE")_"z" D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `4302` | `PRCHOUT FPDS DATA EDIT` | R | (empty) | `EN1^PRCHFPDE` | `EN1^PRCHFPDE` | Writing | `PRCHFPDE.m:34` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4303` | `PRCHOUT FPDS <25K` | R | (empty) | `FPD^PRCHFPD` | `FPD^PRCHFPD` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `4304` | `PRCHOUT >25K WITHOUT FPDS DATA` | A | `S DIC="^PRC(442,",DHD="Over 25K Without FPDS Data",L=0,FLDS="[PRCH W/O FPDS]",BY="[PRCH W/O FPDS]",FR="?,"_PRC("SITE")_"-,9,25000.01,1",TO="?,"_PRC("SITE")_"z,,,1" D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `4305` | `PRCHOUT <25K W/O FPDS` | A | `S DIC="^PRC(442,",DHD="25K or Less Without FPDS Data",L=0,FLDS="[PRCH W/O FPDS]",BY="[PRCH W/O FPDS]",FR="?,"_PRC("SITE")_"-,9,0,1",TO="?,"_PRC("SITE")_"z,,25000,1" D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `4306` | `PRCHPC IMPREST FUND ADD` | R | (empty) | `EN3^PRCHEB` | `EN3^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4307` | `PRCHPC IMPREST FUND EDIT` | R | (empty) | `EN4^PRCHEB` | `EN4^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4308` | `PRCHPC IMPREST FUND RECEIPT` | R | (empty) | `EN5^PRCHEB` | `EN5^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4310` | `PRCHPC ITEM REACTIVATE` | R | (empty) | `EN3^PRCHEA1` | `EN3^PRCHEA1` | Writing | `PRCVIT.m:25` sets `^PRCV`: PRC business global, depth 1 of the closure | VERIFIED |
| `4311` | `PRCHPC VEN REACTIVATE` | R | (empty) | `EN0^PRCHEA1` | `EN0^PRCHEA1` | Writing | `PRCVIT.m:25` sets `^PRCV`: PRC business global, depth 1 of the closure | VERIFIED |
| `4312` | `PRCHPC IMPREST FUND CANCEL` | R | (empty) | `EN6^PRCHEB` | `EN6^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4313` | `PRCHPC IMPREST FUND DEL.2237` | R | (empty) | `EN7^PRCHEB` | `EN7^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4314` | `PRCHPM LOG DEPT.NO.EDIT` | R | (empty) | `EN15^PRCHE` | `EN15^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4315` | `PRCHPM REQN AMEND` | R | `S PRCHREQ=1` | `REQ^PRCHMA` | `REQ^PRCHMA` | Writing | `PRCHMA.m:111` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `4316` | `PRCHPM REQN ADJ VOUCHER` | R | (empty) | `EN2^PRCHEB` | `EN2^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4317` | `PRCHPM REQN CANCEL` | R | (empty) | `EN^PRCHEB` | `EN^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4318` | `PRCHPM REQN REMOVE 2237` | R | (empty) | `EN0^PRCHEB` | `EN0^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4319` | `PRCHPM REQN DELV DATE EDIT` | R | (empty) | `ENA^PRCHEB` | `ENA^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4320` | `PRCHPM CS CREATE (RECEIVING)` | R | (empty) | `EN2^PRCHEC` | `EN2^PRCHEC` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4321` | `PRCHPM CS DELETE` | R | (empty) | `DCS^PRCFALOG` | `DCS^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4322` | `PRCHPM CS KEYPUNCH` | R | (empty) | `KCS^PRCFALOG` | `KCS^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4323` | `PRCHPM CS EDIT KEYPUNCHED CS` | R | (empty) | `EKCS^PRCFALOG` | `EKCS^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4324` | `PRCHPM CS MODIFY BATCH PRI.` | R | (empty) | `MBP^PRCFALOG` | `MBP^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4325` | `PRCHPM CS REPRINT BATCH` | R | (empty) | `REPRINT^PRCFALOG` | `REPRINT^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4326` | `PRCHPM CS PURGE` | R | (empty) | `PURGE^PRCFALOG` | `PURGE^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4327` | `PRCHPM CS ADD TO BATCH` | R | (empty) | `ADD^PRCFALOG` | `ADD^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4328` | `PRCHPM CS DELETE FROM BATCH` | R | (empty) | `DELETE^PRCFALOG` | `DELETE^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4334` | `PRCHPM CS CREATE (ISSUES)` | R | (empty) | `PRCHED` | `PRCHED` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4335` | `PRCHPM DEPOT/GSA PUSH ADD` | R | (empty) | `EN8^PRCHEB` | `EN8^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4336` | `PRCHPM DEPOT/GSA PUSH EDIT` | R | (empty) | `EN9^PRCHEB` | `EN9^PRCHEB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4337` | `PRCHPM CS INQUIRY TRANS/BATCH` | R | (empty) | `INQUIRY^PRCFALOG` | `INQUIRY^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4452` | `PRCHOUT P.L. 100-322` | R | (empty) | `EN1^PRCHRPT9` | `EN1^PRCHRPT9` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `5607` | `PRCHPM CS CREATE (DEPOT)` | R | (empty) | `EN1^PRCHDEP3` | `EN1^PRCHDEP3` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `5625` | `PRCHPM CS CREATE (DEPOT REC)` | R | (empty) | `EN2^PRCHDEP3` | `EN2^PRCHDEP3` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `5628` | `PRCHOUT P.L. 100-322 REASON` | R | (empty) | `EN1^PRCHRPL` | `EN1^PRCHRPL` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `5975` | `PRCH DRUG TYPE CODE EDIT` | R | (empty) | `PRCHDRG` | `PRCHDRG` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `5985` | `PRCH UNPOSTED DIETETIC REPORT` | R | (empty) | `PRCHUPT` | `PRCHUPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7447` | `PRCHOUT PL100-TX` | R | (empty) | `PRCHRAT9` | `PRCHRAT9` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7580` | `PRCH FOOD GROUP EDIT` | R | (empty) | `PRCHFGRP` | `PRCHFGRP` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9484` | `PRCHPM CS RE-TRANSMIT BATCH` | R | (empty) | `RETRANS^PRCFALOG` | `RETRANS^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `9520` | `PRCH AMENDMENT DELETE` | R | (empty) | `PRCHDEL` | `PRCHDEL` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9560` | `PRCHPC AMEND REPRINT` | R | (empty) | `PRCHAMU1` | `PRCHAMU1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9565` | `PRCH RECALL AN AMENDMENT` | R | (empty) | `PRCHRET` | `PRCHRET` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9566` | `PRCH RECON REPORT` | R | (empty) | `PRCHCARD` | `PRCHCARD` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9567` | `PRCH OVERAGE` | R | (empty) | `PRCHOV` | `PRCHOV` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9568` | `PRCH ALL STATUS AMEND TO PO` | R | `S TRANSCMP=1` | `PO^PRCHMA` | `PO^PRCHMA` | Writing | `PRCHMA.m:111` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9569` | `PRCH ALL STATUS AMEND TO REQ` | R | `S TRANSCMP=1` | `REQ^PRCHMA` | `REQ^PRCHMA` | Writing | `PRCHMA.m:111` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9932` | `PRCH CARD REGISTRATION` | R | (empty) | `PRCHUSER` | `PRCHUSER` | Writing | `PRCHUSER.m:19` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10178` | `PRCH CONV TEMP` | R | (empty) | `PRCHCON1` | `PRCHCON1` | Writing | `PRCHCON1.m:42` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10227` | `PRCH PC DIRECT DELIVERY1` | R | `S PRCHPC=3` | `EN5^PRCHE` | `EN5^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10228` | `PRCH PC DIRECT DELIVERY2` | R | `S PRCHPC=3` | `EN6^PRCHE` | `EN6^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10230` | `PRCH UNAPPROVED REC` | R | (empty) | `START^PRCHURP` | `START^PRCHURP` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10232` | `PRCH CREATE PURCHASE CARD` | R | `S PRCHPC=2` | `S2^PRCH442` | `S2^PRCH442` | Writing | `PRCH442.m:115` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10233` | `PRCH REC PURCHASE CARD ORDER` | R | `S (PRCHAUTH,PRCHAUT1)=1` | `PRCHREC` | `PRCHREC` | Writing | `PRCHREC.m:56` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10234` | `PRCH AMENDMENT TO P/C ORDER` | R | `S PRCHAUTH=1` | `PO^PRCHMA` | `PO^PRCHMA` | Writing | `PRCHMA.m:111` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10235` | `PRCH ADUST VOUCH TO P/C ORDER` | R | `S PRCHAUTH=1` | `EN14^PRCHE` | `EN14^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10237` | `PRCH CONVERT P/C ORDER TO 2237` | R | (empty) | `CAN^PRCHRP3` | `CAN^PRCHRP3` | Writing | `PRCHRP3.m:62` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10238` | `PRCH CONV P/C ORDER TO A DEL` | R | (empty) | `PCDO^PRCHCNV` | `PCDO^PRCHCNV` | Writing | `PRCHCNV.m:20` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10239` | `PRCH CREATE DEL ORDER` | R | `S PRCHDELV=1` | `S1^PRCH442` | `S1^PRCH442` | Writing | `PRCH442.m:115` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10240` | `PRCH RECEIVE DELIVERY ORDER` | R | `S PRCHAUTH=1` | `PRCHREC` | `PRCHREC` | Writing | `PRCHREC.m:56` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10241` | `PRCH AMEND DELIVERY ORDER` | R | `S PRCHAUTH=2` | `PO^PRCHMA` | `PO^PRCHMA` | Writing | `PRCHMA.m:111` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10242` | `PRCH ADJUSTMENT TO DEL ORDER` | R | `S PRCHAUTH=2` | `EN14^PRCHE` | `EN14^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10243` | `PRCH DEL ORDER TO 2237` | R | (empty) | `CANDEL^PRCHRP3` | `CANDEL^PRCHRP3` | Writing | `PRCHRP3.m:62` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10244` | `PRCH DEL ORDER TO P/C ORDER` | R | (empty) | `DOPC^PRCHCNV` | `DOPC^PRCHCNV` | Writing | `PRCHCNV.m:20` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10246` | `PRCH P.C.O. RECONCILIATION` | R | (empty) | `EN^PRCH1A` | `EN^PRCH1A` | Writing | `PRCSUT1.m:59` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `10247` | `PRCH P.C.O. APPROVE RECONCILE` | R | (empty) | `EN^PRCH1B` | `EN^PRCH1B` | Writing | `PRCHFPNT.m:24` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `10248` | `PRCH INQUIRE PURCHASE CARD` | R | (empty) | `INQ^PRCHINQ` | `INQ^PRCHINQ` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10249` | `PRCH P/C REP1` | R | (empty) | `OBL^PRCHRP1` | `OBL^PRCHRP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10250` | `PRCH P/C REP2` | R | (empty) | `START^PRCHRP2` | `START^PRCHRP2` | Writing | `ZISFM.m:31` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `10251` | `PRCH P/C REP4` | R | (empty) | `START^PRCHRP4` | `START^PRCHRP4` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10252` | `PRCH P/C REP5` | R | (empty) | `START1^PRCHRP5` | `START1^PRCHRP5` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10253` | `PRCH P/C REP51` | R | (empty) | `START^PRCHRP5` | `START^PRCHRP5` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10254` | `PRCH P/C REP6` | R | (empty) | `START^PRCHRP6` | `START^PRCHRP6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10255` | `PRCH P/C REP7` | R | (empty) | `START^PRCHRP7` | `START^PRCHRP7` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10256` | `PRCH P/C REP8` | R | (empty) | `START^PRCHRP8` | `START^PRCHRP8` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10257` | `PRCH P/C REP9` | R | (empty) | `START^PRCHRP9` | `START^PRCHRP9` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10258` | `PRCH P/C REP3` | R | (empty) | `UNPAID^PRCHRP3` | `UNPAID^PRCHRP3` | Writing | `PRCHRP3.m:62` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10259` | `PRCH P/C REP10` | R | (empty) | `START^PRCHRP10` | `START^PRCHRP10` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10260` | `PRCH ENTER SIMPLIFIED ORDER` | R | `S PRCHPC=1 D MSG^PRCHNPO` | `EN5^PRCHE` | `EN5^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10261` | `PRCH EDIT SIMPLIFIED ORDER` | R | `S PRCHPC=1 D MSG^PRCHNPO` | `EN6^PRCHE` | `EN6^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10262` | `PRCH ENTER DETAILED ORDER` | R | `S PRCHPC=2` | `EN5^PRCHE` | `EN5^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10263` | `PRCH EDIT DETAILED ORDER` | R | `S PRCHPC=2` | `EN6^PRCHE` | `EN6^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10264` | `PRCH ENTER DELIVERY ORDER` | R | `S PRCHDELV=1` | `EN5^PRCHE` | `EN5^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10265` | `PRCH EDIT DELIVERY ORDER` | R | `S PRCHDELV=1` | `EN6^PRCHE` | `EN6^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10266` | `PRCH P/C REP12` | R | (empty) | `R1^PRCHRP3` | `R1^PRCHRP3` | Writing | `PRCHRP3.m:62` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10267` | `PRCH P/C REP13` | R | (empty) | `UR1^PRCHRP3` | `UR1^PRCHRP3` | Writing | `PRCHRP3.m:62` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10268` | `PRCH INCOMPLETE PC ORDERS` | R | (empty) | `INCOM^PRCH442A` | `INCOM^PRCH442A` | Writing | `PRCH442A.m:33` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10269` | `PRCH REPRINT PC ORDER` | R | `S PRCHPC=1` | `EN^PRCHRPT` | `EN^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10270` | `PRCH DISPLAY DELIVERY ORDER` | R | `S PRCHDELV=1` | `EN3^PRCHRPT` | `EN3^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10272` | `PRCH CANCEL PC ORDER` | R | (empty) | `CANPC^PRCHPCAR` | `CANPC^PRCHPCAR` | Writing | `PRCH442A.m:33` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10273` | `PRCH CANCEL DO ORDER` | R | (empty) | `CANDO^PRCHPCAR` | `CANDO^PRCHPCAR` | Writing | `PRCH442A.m:33` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10274` | `PRCH P/C REP121` | R | (empty) | `R2^PRCHRP3` | `R2^PRCHRP3` | Writing | `PRCHRP3.m:62` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10275` | `PRCH P/C REP131` | R | (empty) | `UR2^PRCHRP3` | `UR2^PRCHRP3` | Writing | `PRCHRP3.m:62` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10276` | `PRCH P/C REP101` | R | (empty) | `STR1^PRCHRP10` | `STR1^PRCHRP10` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10277` | `PRCH P/C REP102` | R | (empty) | `STR2^PRCHRP10` | `STR2^PRCHRP10` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10278` | `PRCH P/C REP91` | R | (empty) | `STRT^PRCHRP9` | `STRT^PRCHRP9` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10279` | `PRCH P.C.O. ED/REMO RECONCILE` | R | (empty) | `EN^PRCH1D` | `EN^PRCH1D` | Writing | `PRCHFPNT.m:24` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `10280` | `PRCH ZERO MONTHLY PURCHASE` | R | (empty) | `ZERO^PRCHCD0` | `ZERO^PRCHCD0` | Writing | `PRCHCD0.m:9` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10281` | `PRCH ET-FMS DOCUMENT REBUILD` | R | (empty) | `EN1^PRCH1C` | `EN1^PRCH1C` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `10282` | `PRCH ET-FMS DOCUMENT DISPLAY` | R | (empty) | `EN^PRCH1C` | `EN^PRCH1C` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `10283` | `PRCH INCOMPLETE PC ORDERS-OFF` | R | (empty) | `INCOM2^PRCH442A` | `INCOM2^PRCH442A` | Writing | `PRCH442A.m:33` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10284` | `PRCH INCOMPLETE PC ORDERS-BUY` | R | (empty) | `INCOM1^PRCH442A` | `INCOM1^PRCH442A` | Writing | `PRCH442A.m:33` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10285` | `PRCH P/C REP71` | R | (empty) | `STRT^PRCHRP7` | `STRT^PRCHRP7` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10287` | `PRCH ENTER PHARMACY ORDER` | R | `S (PRCHPHAM,PRCHDELV)=1` | `EN5^PRCHE` | `EN5^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10288` | `PRCH EDIT PHARMACY ORDER` | R | `S (PRCHPHAM,PRCHDELV)=1` | `EN6^PRCHE` | `EN6^PRCHE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10290` | `PRCH P/C REP72` | R | (empty) | `STRT1^PRCHRP7` | `STRT1^PRCHRP7` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10295` | `PRCHQ1` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `EN2^PRCHQ2` | `EN2^PRCHQ2` | Writing | `PRCHQ2.m:51` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10296` | `PRCHQ2` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `PRCHQ3` | `PRCHQ3` | Writing | `PRCHQ3.m:64` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10298` | `PRCHQ3` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `PRCHQ5` | `PRCHQ5` | Writing | `PRCHQ5.m:19` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10299` | `PRCHQ4` | R | (empty) | `RETRANS^PRCHQ8` | `RETRANS^PRCHQ8` | Writing | `PRCHQ4A.m:48` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10300` | `PRCHQ5` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `EN^PRCHQ9` | `EN^PRCHQ9` | Writing | `PRCHQ9.m:29` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10301` | `PRCHQ6` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `EN^PRCHQ10` | `EN^PRCHQ10` | Writing | `PRCHQ10.m:31` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10302` | `PRCHQ7` | R | (empty) | `EN^PRCHQ11` | `EN^PRCHQ11` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `10303` | `PRCHQ8` | R | (empty) | `PRTMSG^PRCHQ11` | `PRTMSG^PRCHQ11` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `10304` | `PRCHQ9` | R | (empty) | `QUOTEVU^PRCHQ12` | `QUOTEVU^PRCHQ12` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `10305` | `PRCHQ MANUAL` | R | (empty) | `START^PRCHQM1` | `START^PRCHQM1` | Writing | `PRCHQM1.m:96` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10306` | `PRCHQRP3` | R | (empty) | `START^PRCHQRP3` | `START^PRCHQRP3` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `10307` | `PRCHQRP4` | R | (empty) | `START^PRCHQRP4` | `START^PRCHQRP4` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `10308` | `PRCHQRP6` | R | (empty) | `START^PRCHQRP6` | `START^PRCHQRP6` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `10310` | `PRCHQRP2` | R | (empty) | `NOTIFY^PRCHQRP5` | `NOTIFY^PRCHQRP5` | Writing | `PRCSUT1.m:59` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `10311` | `PRCHQ10` | R | (empty) | `RSND864^PRCHQ8` | `RSND864^PRCHQ8` | Writing | `PRCHQ4A.m:48` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10312` | `PRCHQ11` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `EN^PRCHQ13` | `EN^PRCHQ13` | Writing | `DDSVAL.m:72` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `10313` | `PRCHQ12` | R | (empty) | `BKGND^PRCHQ10` | `BKGND^PRCHQ10` | Writing | `PRCHQ10.m:31` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10314` | `PRCHQ13` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `ENT^PRCHQ14` | `ENT^PRCHQ14` | Writing | `PRCHQ14.m:44` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10315` | `PRCHQ14` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `EN^PRCHQ2` | `EN^PRCHQ2` | Writing | `PRCHQ2.m:51` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10316` | `PRCHQ15` | R | (empty) | `PRTRFQ^PRCHQ11` | `PRTRFQ^PRCHQ11` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `10318` | `PRCHQ17` | R | `S:'$$ESIG^PRCHQ1(DUZ) XQUIT=""` | `EN^PRCHQ13A` | `EN^PRCHQ13A` | Writing | `PRCHQ15.m:38` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10319` | `PRCHQ19` | R | (empty) | `PREF^PRCHQ1C` | `PREF^PRCHQ1C` | Writing | `PRCHQ1C.m:8` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10463` | `PRCH DAILY PC CHARGE STATEMENT` | R | (empty) | `EN^PRCH2A` | `EN^PRCH2A` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10524` | `PRCH CARD HOLDER DAILY CHARGES` | R | (empty) | `EN1^PRCH2A` | `EN1^PRCH2A` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10614` | `PRCH PRINT UNREG. CC CHARGES` | R | (empty) | `EN2^PRCH2A` | `EN2^PRCH2A` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10615` | `PRCH RETRIEVE UNREG CC CHARGES` | R | (empty) | `EN^PRCH1E` | `EN^PRCH1E` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10623` | `PRCH DELIN APP` | R | (empty) | `PRCHDAR` | `PRCHDAR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `11187` | `PRCH CHARGE CARD REG. EXCEPT` | R | (empty) | `EN3^PRCH2A` | `EN3^PRCH2A` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `11188` | `PRCH INACTIVATE EXP CHAR CARD` | R | (empty) | `EN^PRCH3A` | `EN^PRCH3A` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `11910` | `PRCHOUT DEL` | R | (empty) | `PRCHDPO` | `PRCHDPO` | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 2 of the closure | VERIFIED |
| `13144` | `PRCH NIF UPDATE REPORT` | R | (empty) | `PRT^PRCHITM2` | `PRT^PRCHITM2` | Writing | `XUPARAM.m:18` sets `^XTV`: non-PRC global, depth 1 of the closure | VERIFIED |
| `13174` | `PRCHLO CLO PROCUREMENT` | R | (empty) | `ENT^PRCHLO5` | `ENT^PRCHLO5` | Writing | `XUPROD.m:24` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `13589` | `PRCHPM CS PURGE ALL` | R | (empty) | `PURGE2^PRCFALOG` | `PURGE2^PRCFALOG` | Writing | `PRCFAC.m:13` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `13594` | `PRCH AO CANCEL INCOM PC ORDER` | R | (empty) | `AOCANPC^PRCHPCAR` | `AOCANPC^PRCHPCAR` | Writing | `PRCH442A.m:33` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `13676` | `PRCH PURCHASE CARD EXCEPTIONS` | R | (empty) | `PRCH4RPT` | `PRCH4RPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `14196` | `PRCHJ RETRANS 2237` | R | `S:'$$ENTACT^PRCHJS07(DUZ) XQUIT=1` | `RETRANS^PRCHJS07` | `RETRANS^PRCHJS07` | Writing | `PRCHJTA.m:49` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `14197` | `PRCHJ TRANS REPORT` | R | (empty) | `EN^PRCHJRP5` | `EN^PRCHJRP5` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `14198` | `PRCHJ TRANS REPORT2` | R | (empty) | `EN^PRCHJRP5` | `EN^PRCHJRP5` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `14440` | `PRCHJ TRANS REPORT3` | R | (empty) | `EN^PRCHJRP5` | `EN^PRCHJRP5` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `14806` | `PRCHUSER ROLE COUNTS` | R | (empty) | `POST^PRC5129` | `POST^PRC5129` | Writing | `XUPROD.m:24` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `14826` | `PRCHITEM_BULK_LOAD_VIA_HFS` | R | (empty) | `ST^PRCHITM3` | `ST^PRCHITM3` | Writing | `PRCHITM5.m:140` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `14829` | `PRCHITEM MANUFACTURER LOAD` | R | (empty) | `ST^PRCHITM6` | `ST^PRCHITM6` | Writing | `PRCHITM6.m:67` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |


#### Namespace `PRCA` — `166` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `3540` | `PRCAD R 3RD` | A | `D EN3^PRCAREPT K DTOUT` | (empty) | `PRCAREPT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3541` | `PRCAD R INT RATE` | A | `D INT^RCMSITE K DTOUT` | (empty) | `RCMSITE` (node 20) | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `3545` | `PRCAD RDL 90` | A | `D EN1^PRCADEL K DTOUT` | (empty) | `PRCADEL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3546` | `PRCAD RDL 180` | A | `D EN2^PRCADEL K DTOUT` | (empty) | `PRCADEL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3547` | `PRCAD RDL 365` | A | `D EN3^PRCADEL K DTOUT` | (empty) | `PRCADEL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3548` | `PRCAD RDL OVER 365` | A | `D EN4^PRCADEL K DTOUT` | (empty) | `PRCADEL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3549` | `PRCAD RDL ALL` | A | `D EN5^PRCADEL K DTOUT` | (empty) | `PRCADEL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3553` | `PRCAA SETUP BILL` | A | `N PRC D SETBIL^PRCASET K DTOUT` | (empty) | `PRCASET` (node 20) | Writing | `PRCABIL4.m:18` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3558` | `PRCAC TR ADM` | A | `N PRC D EN1^PRCAWO1 K DTOUT` | (empty) | `PRCAWO1` (node 20) | Writing | `PRCAWO1.m:14` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3559` | `PRCAC DCDOJ REFER` | A | `D EN^RCRCRT1(34)` | (empty) | `RCRCRT1` (node 20) | Writing | `RCRCRT1.m:76` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3560` | `PRCAC PROFILE` | A | `D ^PRCAPRO K DTOUT` | (empty) | `PRCAPRO` (node 20) | Writing | `PRCARFD.m:58` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3561` | `PRCAE L HOLD` | A | `D HOLD^PRCAHOL K DTOUT` | (empty) | `PRCAHOL` (node 20) | Writing | `PRCAHOL.m:15` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3562` | `PRCAE LET REL` | A | `D RELHOLD^PRCAHOL K DTOUT` | (empty) | `PRCAHOL` (node 20) | Writing | `PRCAHOL.m:15` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3563` | `PRCAE LIST HOLD` | A | `D LISTHOL^PRCAHOL K DTOUT` | (empty) | `PRCAHOL` (node 20) | Writing | `PRCAHOL.m:15` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3564` | `PRCAE PR LETTERS` | A | `D PRDT^PRCAG K DTOUT` | (empty) | `PRCAG` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3570` | `PRCAA INCOMPLETE` | A | `N PRC D ^PRCAEIN K DTOUT` | (empty) | `PRCAEIN` (node 20) | Writing | `PRCAEIN.m:52` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3571` | `PRCAF U ADMIN.RATE` | A | `D UPINT^RCMSITE K DTOUT` | (empty) | `RCMSITE` (node 20) | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `3573` | `PRCAF U FORM ED` | A | `D ^RCAMLET K DTOUT` | (empty) | `RCAMLET` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `3584` | `PRCAC LOCATE DEBTOR` | A | `D LOCATE^PRCAUPD K DTOUT` | (empty) | `PRCAUPD` (node 20) | Writing | `PRCAUTL.m:7` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3585` | `PRCAA AUDIT` | A | `N PRC D ^PRCAUDT K DTOUT` | (empty) | `PRCAUDT` (node 20) | Writing | `PRCAUDT.m:57` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3587` | `PRCA BIL ENTER` | A | `N PRCA D EN1^PRCABIL1 K DTOUT` | (empty) | `PRCABIL1` (node 20) | Writing | `PRCABIL1.m:7` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3588` | `PRCA BIL EDIT` | A | `N PRC D EN2^PRCABIL1 K DTOUT` | (empty) | `PRCABIL1` (node 20) | Writing | `PRCABIL1.m:7` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3589` | `PRCA BIL CANCEL` | A | `D EN4^PRCABIL1 K DTOUT` | (empty) | `PRCABIL1` (node 20) | Writing | `PRCABIL1.m:7` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3590` | `PRCA BIL APPROVE` | A | `D APPRV^PRCABIL3 K DTOUT` | (empty) | `PRCABIL3` (node 20) | Writing | `PRCABIL3.m:25` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3591` | `PRCA BIL PRNT` | A | `D EN1^PRCABD K DTOUT` | (empty) | `PRCABD` (node 20) | Writing | `PRCABIL.m:16` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3598` | `PRCAD RECON MAS` | A | `D EN2^PRCAREPT K DTOUT` | (empty) | `PRCAREPT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3602` | `PRCAL REFER DC` | A | `D RC^PRCALST K DTOUT` | (empty) | `PRCALST` (node 20) | Writing | `PRCABIL.m:16` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3603` | `PRCAL REFER DOJ` | A | `D DOJ^PRCALST K DTOUT` | (empty) | `PRCALST` (node 20) | Writing | `PRCABIL.m:16` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3604` | `PRCAD R DC` | A | `D EN4^PRCAREPT K DTOUT` | (empty) | `PRCAREPT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3605` | `PRCAD R DOJ` | A | `D EN5^PRCAREPT K DTOUT` | (empty) | `PRCAREPT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3608` | `PRCAF ADJ ADMIN` | A | `D ^PRCAEXM K DTOUT` | (empty) | `PRCAEXM` (node 20) | Writing | `PRCAEXM.m:44` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |
| `3609` | `PRCAE REPRINT LETTERS` | A | `D REB^PRCAG K DTOUT` | (empty) | `PRCAG` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3610` | `PRCAC PROFILE REPAYMENT` | A | `D PROFILE^PRCAREP K DTOUT` | (empty) | `PRCAREP` (node 20) | Writing | `PRCAREP.m:11` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3613` | `PRCAC PRINT STATEMENT` | A | `D PRINTST^PRCARPS K DTOUT` | (empty) | `PRCARPS` (node 20) | Writing | `PRCARPS.m:21` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3617` | `PRCAC REPRINT STATEMENT` | A | `D EN1^PRCARPS K DTOUT` | (empty) | `PRCARPS` (node 20) | Writing | `PRCARPS.m:21` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3618` | `PRCAC WAIVED PART` | R | (empty) | `PARTIAL^RCWROFF1` | `PARTIAL^RCWROFF1` | Writing | `RCWROFF1.m:67` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3619` | `PRCAC WAIVED FULL` | R | (empty) | `10^RCWROFF` | `RCWROFF` | Writing | `RCBEUBIL.m:95` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3622` | `PRCAC 3RD DATA` | A | `D INSURN^PRCAUPD K DTOUT` | (empty) | `PRCAUPD` (node 20) | Writing | `PRCAUTL.m:7` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3624` | `PRCAC TR TERM-FISCAL` | R | (empty) | `8^RCWROFF` | `RCWROFF` | Writing | `RCBEUBIL.m:95` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3625` | `PRCAC TR TERM-COMPROMISE` | R | (empty) | `9^RCWROFF` | `RCWROFF` | Writing | `RCBEUBIL.m:95` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3627` | `PRCAB PRINT OTHER BILLS` | A | `D EN2^PRCABPF K DTOUT` | (empty) | `PRCABPF` (node 20) | Writing | `PRCAUTL.m:7` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3630` | `PRCAA OLD SETUP` | A | `N PRCA D ^PRCAOLD K DTOUT` | (empty) | `PRCAOLD` (node 20) | Writing | `PRCAOLD.m:32` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `3631` | `PRCAA OLD EDIT` | A | `N PRCA D ^PRCAEOL K DTOUT` | (empty) | `PRCAEOL` (node 20) | Writing | `PRCAEOL.m:43` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3638` | `PRCAC DCDOJ TERM` | A | `D EN3^PRCAWO K DTOUT` | (empty) | `PRCAWO` (node 20) | Writing | `PRCAWO.m:25` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3639` | `PRCAC DCDOJ REREFER` | A | `D EN^RCRCRT1(5)` | (empty) | `RCRCRT1` (node 20) | Writing | `RCRCRT1.m:76` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3641` | `PRCAC DCDOJ WAIVER` | A | `D EN4^PRCAWO K DTOUT` | (empty) | `PRCAWO` (node 20) | Writing | `PRCAWO.m:25` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3642` | `PRCAC DCDOJ COMPROMISE` | A | `D EN5^PRCAWO K DTOUT` | (empty) | `PRCAWO` (node 20) | Writing | `PRCAWO.m:25` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3645` | `PRCAC DCDOJ RETURNED` | A | `D EN^RCRCRT1(6)` | (empty) | `RCRCRT1` (node 20) | Writing | `RCRCRT1.m:76` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3646` | `PRCAD DC COLLECT` | A | `D EN8^PRCAREPT K DTOUT` | (empty) | `PRCAREPT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3647` | `PRCAD DOJ COLLECTION` | A | `D EN9^PRCAREPT K DTOUT` | (empty) | `PRCAREPT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3649` | `PRCAC COWC REFER` | A | `D COWC^PRCAUPD K DTOUT` | (empty) | `PRCAUPD` (node 20) | Writing | `PRCAUTL.m:7` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3650` | `PRCAD COWC LIST` | A | `D COWC^PRCALST K DTOUT` | (empty) | `PRCALST` (node 20) | Writing | `PRCABIL.m:16` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3651` | `PRCA BIL AGENCY` | A | `D GRP^RCMSITE K DTOUT` | (empty) | `RCMSITE` (node 20) | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `3652` | `PRCAF U PRINT FORM` | A | `D ^PRCALET K DTOUT` | (empty) | `PRCALET` (node 20) | Writing | `PRCABIL.m:16` sets `^PRCA`: PRC business global, depth 3 of the closure | VERIFIED |
| `3653` | `PRCAC TR DECREASE` | R | (empty) | `DECREASE^RCBEADJ` | `DECREASE^RCBEADJ` | Writing | `RCBEADJ.m:82` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |
| `3654` | `PRCAC TR INCREASE` | A | `S PRCA("INCADJ")="",PRCA("ADJ")=$O(^PRCA(430.3,"AC",1,"")) D ^PRCADJ K PRCA("INCADJ"),PRCA("ADJ"),DTOUT Q` | `INCREASE^RCBEADJ` | `INCREASE^RCBEADJ` | Writing | `RCBEADJ.m:82` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |
| `3656` | `PRCAF RETURN BILL` | A | `D RETN^PRCARETN K DTOUT` | (empty) | `PRCARETN` (node 20) | Writing | `PRCARETN.m:14` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3657` | `PRCAA AMEND AUDIT` | A | `D AMEND^PRCARETN K DTOUT` | (empty) | `PRCARETN` (node 20) | Writing | `PRCARETN.m:14` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3658` | `PRCA BIL AMEND` | A | `D EN8^PRCABIL2 K DTOUT` | (empty) | `PRCABIL2` (node 20) | Writing | `PRCABIL2.m:15` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `3660` | `PRCAD CONTINGENT 3RD` | A | `D EN10^PRCAREPT K DTOUT` | (empty) | `PRCAREPT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `3664` | `PRCAC TRANS PROFILE` | A | `D TRANSPR^PRCAPRO K DTOUT` | (empty) | `PRCAPRO` (node 20) | Writing | `PRCARFD.m:58` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `3666` | `PRCAL OTHER LIST` | A | `D EN^PRCALST1 K DTOUT` | (empty) | `PRCALST1` (node 20) | Writing | `RCRCUTL.m:105` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `3670` | `PRCAD MAS INCOMPLETE` | A | `D INCOMPL^PRCAMAS K DTOUT` | (empty) | `PRCAMAS` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `3671` | `PRCAD MAS COMPLETE` | A | `D COMPL^PRCAMAS K DTOUT` | (empty) | `PRCAMAS` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `3675` | `PRCAB REPRINT OTHER BILL` | A | `D EN3^PRCABPF K DTOUT` | (empty) | `PRCABPF` (node 20) | Writing | `PRCAUTL.m:7` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `4628` | `PRCA GECS READY FOR BATCHING L` | A | (empty) | (empty) | unresolved | Read-only | no entry point: nodes 20 and 25 of the option are both empty, so the option enters no code | NOT VERIFIED |
| `5351` | `PRCAL STATUS LIST` | A | `D STAT^PRCAPCL() K DTOUT` | (empty) | `PRCAPCL` (node 20) | Writing | `RCRCUTL.m:105` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `5488` | `PRCA VEN BIL` | A | `D EDT^RCAM K DTOUT` | (empty) | `RCAM` (node 20) | Writing | `RCAM.m:68` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `5907` | `PRCAD REV CODE TOTALS` | A | `D ^IBOAMS K DTOUT` | (empty) | `IBOAMS` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `6206` | `PRCAY RELEASE HOLDS` | A | `D ^IBRREL` | (empty) | `IBRREL` (node 20) | Writing | `BPSBUTL.m:208` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `6308` | `PRCAY ACCOUNT PROFILE` | A | `D EN^PRCAAPR("113,112,102,107") K DTOUT` | (empty) | `PRCAAPR` (node 20) | Writing | `RCTCSPU.m:42` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `6313` | `PRCAC TR RE-ESTABLISH BILL` | A | `N PRC D ^PRCAWREA K DTOUT` | (empty) | `PRCAWREA` (node 20) | Writing | `PRCAWREA.m:27` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `6314` | `PRCA PAYMENTS WITH WRITE-OFFS` | A | `D ^PRCAWOF K DTOUT` | (empty) | `PRCAWOF` (node 20) | Writing | `XMA32A.m:36` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `6315` | `PRCA REFUND REVIEW` | A | `D ^PRCARFD K DTOUT` | (empty) | `PRCARFD` (node 20) | Writing | `PRCARFD.m:58` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `6316` | `PRCA PREPAY POST` | A | `D ^PRCARFP K DTOUT` | (empty) | `PRCARFP` (node 20) | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 2 of the closure | VERIFIED |
| `7065` | `PRCAX CO-PAY EXEMPTION REPORT` | R | (empty) | `PRCAXP` | `PRCAXP` | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 2 of the closure | VERIFIED |
| `7707` | `PRCA ACCOUNT INFORMATION` | A | `D ^RCAM K DTOUT` | (empty) | `RCAM` (node 20) | Writing | `RCAM.m:68` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `7710` | `PRCA NOTIFICATION PARAMETERS` | A | `D STAT^RCMSITE K DTOUT` | (empty) | `RCMSITE` (node 20) | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `7711` | `PRCA BILL STATUS LISTING` | A | `D SVC^PRCABIL I $D(PRCAP("S")) D STAT^PRCAPCL(PRCAP("S")) K PRCAP("S")` | (empty) | `PRCAPCL` (node 20) | Writing | `RCRCUTL.m:105` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `7714` | `PRCA VIEW A BILL` | A | `D ^PRCAFOR K DTOUT` | (empty) | `PRCAFOR` (node 20) | Writing | `PRCABIL.m:16` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `7715` | `PRCA LIST ALL BILLS` | A | `D DIP^PRCABIL1 K DTOUT` | (empty) | `PRCABIL1` (node 20) | Writing | `PRCABIL1.m:7` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `7719` | `PRCA DEBTOR COMMENT` | A | `D EN^RCEVGEN($O(^RC(341.1,"AC",1,0))) K DTOUT` | (empty) | `RC` (node 20) | Read-only | closure is the single routine `RC`, which the export does not carry (`data/closures.csv` `root_exists` no), so there is no source to scan | NOT VERIFIED |
| `7720` | `PRCA BILL COMMENT` | A | `D ^PRCACM K DTOUT` | (empty) | `PRCACM` (node 20) | Writing | `PRCADJ.m:40` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `7721` | `PRCA FOLLOW-UP REPORTS` | A | `D RPT^PRCACM` | (empty) | `PRCACM` (node 20) | Writing | `PRCADJ.m:40` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `7723` | `PRCAK ARCHIVE MARK PRINT` | A | `D ST^PRCAKMR` | (empty) | `PRCAKMR` (node 20) | Writing | `XMA32A.m:36` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `7724` | `PRCAK UNMARK ARCHIVE` | A | `D ^PRCAKUN` | (empty) | `PRCAKUN` (node 20) | Writing | `PRCAKUN.m:35` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `7725` | `PRCAC TR SUSPENDED` | R | (empty) | `47^RCWROFF` | `RCWROFF` | Writing | `RCBEUBIL.m:95` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `7726` | `PRCAK MARK FOR ARCHIVE` | A | `D ^PRCAKM` | (empty) | `PRCAKM` (node 20) | Writing | `PRCAKS.m:31` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `7727` | `PRCAK BUILD TEMP` | A | `D ^PRCAKBT` | (empty) | `PRCAKBT` (node 20) | Writing | `PRCAKBT1.m:9` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `7728` | `PRCAK PURGE TEMP` | A | `D ^PRCAKTP` | (empty) | `PRCAKTP` (node 20) | Writing | `PRCAKTP.m:16` sets `^PRCAK`: PRC business global, the option's entry routine | VERIFIED |
| `7729` | `PRCAK REMOVE AR RECORD` | A | `D ^PRCAKS` | (empty) | `PRCAKS` (node 20) | Writing | `PRCAKS.m:31` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `7730` | `PRCAE PR STATEMENT` | A | `D REP^PRCAG K DTOUT` | (empty) | `PRCAG` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `7731` | `PRCA NIGHTLY PROCESS` | A | `D ^PRCABJ` | (empty) | `PRCABJ` (node 20) | Writing | `PRCABJ.m:40` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `7732` | `PRCA PAYMENT TRANS HISTORY` | A | `D ^PRCACOL` | (empty) | `PRCACOL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `7733` | `PRCAE REPRINT UB` | A | `D UB^PRCAG K DTOUT` | (empty) | `PRCAG` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `7734` | `PRCAY FULL ACCOUNT PROFILE` | A | `D EN^PRCAAPR("ALL") K DTOUT` | (empty) | `PRCAAPR` (node 20) | Writing | `RCTCSPU.m:42` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `7735` | `PRCA LAST ACTIVITY` | A | `D LAST^PRCADEL K DTOUT` | (empty) | `PRCADEL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `7737` | `PRCA TRANS HISTORY` | A | `D ^PRCAHIS` | (empty) | `PRCAHIS` (node 20) | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 2 of the closure | VERIFIED |
| `7738` | `PRCA ACCOUNT CHECK` | A | `D ^PRCAGDR` | (empty) | `PRCAGDR` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `7739` | `PRCA DISC LIST` | A | `D SE^PRCAMARK` | (empty) | `PRCAMARK` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `8107` | `PRCA CO-PAY WAIVER REPORT` | R | (empty) | `RCCPW` | `RCCPW` | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, depth 1 of the closure | VERIFIED |
| `8514` | `PRCA TRAN TYPE HISTORY` | A | `D ^RCTRAN` | (empty) | `RCTRAN` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9583` | `PRCA FMS-CONV SETUP BILL` | A | `N PRC S RCONVERT="" D SETBIL^PRCASET K DTOUT,RCONVERT` | (empty) | `PRCASET` (node 20) | Writing | `PRCABIL4.m:18` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `9587` | `PRCA REFUND REVIEW LIST` | A | `D ^PRCARFD3` | (empty) | `PRCARFD3` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `9589` | `PRCA FMS BD REGEN` | A | `D BDGEN^PRCAFBDU` | (empty) | `PRCAFBDU` (node 20) | Writing | `PRCSREC2.m:33` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9590` | `PRCA FMS MBD REGEN` | A | `D BDMGEN^PRCAFBDU` | (empty) | `PRCAFBDU` (node 20) | Writing | `PRCSREC2.m:33` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9592` | `PRCAT FMS OP REGEN` | A | `D TRANS^PRCARFD2` | (empty) | `PRCARFD2` (node 20) | Writing | `PRCARFD1.m:10` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `9601` | `PRCA  AGENCY LOCATION` | A | `D ALC^RCMSITE K DTOUT` | (empty) | `RCMSITE` (node 20) | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `9603` | `PRCA FMS ACCT EDIT` | A | `D ACCT^PRCAFBDU` | (empty) | `PRCAFBDU` (node 20) | Writing | `PRCSREC2.m:33` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9608` | `PRCA FMS BILL INQ` | A | `D BILL^PRCAFDCT` | (empty) | `PRCAFDCT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9610` | `PRCA FMS TRANS INQ` | A | `D TRANS^PRCAFDCT` | (empty) | `PRCAFDCT` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9611` | `PRCA FMS SBOC` | A | `D SBOC^PRCAFBDU` | (empty) | `PRCAFBDU` (node 20) | Writing | `PRCSREC2.m:33` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9612` | `PRCA FMS UNPROCESSED LIST` | A | `D EN2^RCFMUDL K DTOUT` | (empty) | `RCFMUDL` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9613` | `PRCA FMS-CONV ACCOUNTING` | A | `S RCONVERT="" D ACCT^PRCAFBDU` | (empty) | `PRCAFBDU` (node 20) | Writing | `PRCSREC2.m:33` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9614` | `PRCA FMS WRITE-OFF` | R | (empty) | `REGENWR^RCXFMSW1` | `REGENWR^RCXFMSW1` | Writing | `RCXFMSW1.m:84` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `9615` | `PRCA FMS OBR MANUAL TRANS` | A | `D EN2^RCFMOBR K DTOUT` | (empty) | `RCFMOBR` (node 20) | Writing | `DIK.m:35` sets `^DD`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9617` | `PRCA DEACTIVATE GROUP` | A | `D DEA^RCMSITE K DTOUT` | (empty) | `RCMSITE` (node 20) | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `9618` | `PRCA FMS CAF LIST` | A | `D EN^RCFMCAF K DTOUT` | (empty) | `RCFMCAF` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9620` | `PRCA NRNR BAD DEBT ACCR. EDIT` | R | (empty) | `EDIT^RCRJRBDE` | `EDIT^RCRJRBDE` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9622` | `PRCAF PURGE UNPROC` | A | `D PURGE^RCFMOBR` | (empty) | `RCFMOBR` (node 20) | Writing | `DIK.m:35` sets `^DD`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9624` | `PRCA FMS-CONV BILL TYPE` | A | `S RCONVERT="" D EDT^PRCAFBD1` | (empty) | `PRCAFBD1` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9627` | `PRCA NR BAD DEBT ACCR. REPORT` | R | (empty) | `PRINT^RCRJRBDR` | `PRINT^RCRJRBDR` | Writing | `XMA32A.m:36` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9628` | `PRCA FMS BDE REGEN` | R | (empty) | `RCRJRBDT` | `RCRJRBDT` | Writing | `XMA32A.m:36` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `10203` | `PRCAC RC RRR` | R | (empty) | `RRR^RCRCRR` | `RRR^RCRCRR` | Writing | `RCRCUTL.m:105` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `10212` | `PRCA REPT AR TRANSACTION LIST` | R | (empty) | `RCRJRTRA` | `RCRJRTRA` | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 2 of the closure | VERIFIED |
| `10628` | `PRCA FMS RSC REPORT` | R | (empty) | `RCXFMSPR` | `RCXFMSPR` | Writing | `ZISFM.m:31` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `10638` | `PRCA RCDMC 90 DAY REPORT` | R | (empty) | `REPORT^RCDMC90U` | `REPORT^RCDMC90U` | Writing | `RCDMC90U.m:102` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `10639` | `PRCA RCDMC CANCEL` | R | (empty) | `CANC^RCDMC90U` | `CANC^RCDMC90U` | Writing | `RCDMC90U.m:102` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `10640` | `PRCA RCDMC LESSER WITHHOLDING` | R | (empty) | `LESSW^RCDMC90U` | `LESSW^RCDMC90U` | Writing | `RCDMC90U.m:102` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `10643` | `PRCA FMS NDB,SV,WR REGEN` | R | (empty) | `RCRJRCO` | `RCRJRCO` | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, depth 1 of the closure | VERIFIED |
| `10655` | `PRCAD DATE SORTED` | A | `D ^RCYPAY` | (empty) | `RCYPAY` (node 20) | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 2 of the closure | VERIFIED |
| `10747` | `PRCAC RC REVIEW/REFER` | A | `D OPT^RCRCVL` | (empty) | `RCRCVL` (node 20) | Writing | `RCRCUTL.m:105` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `10748` | `PRCAC RC RRR TASK` | R | (empty) | `BKTSK^RCRCRR("RR1")` | `RCRCRR` | Writing | `RCRCUTL.m:105` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `10749` | `PRCAC RC ACTION MENU` | A | `D OPT^RCRCAL` | (empty) | `RCRCAL` (node 20) | Writing | `RCRCUTL.m:105` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `10750` | `PRCA RC PARAMETERS` | R | (empty) | `SITE^RCRCXMS` | `SITE^RCRCXMS` | Writing | `RCRCACP.m:47` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `10751` | `PRCAC RC TRANSMISSION` | R | (empty) | `EN^RCRCEL` | `EN^RCRCEL` | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 3 of the closure | VERIFIED |
| `10753` | `PRCA DEPOSIT RECON REPORT` | R | (empty) | `RCRJRDEP` | `RCRJRDEP` | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, depth 1 of the closure | VERIFIED |
| `10754` | `PRCA FMS RSC ENTER/EDIT` | R | (empty) | `ADDEDIT^RCXFMSUR` | `ADDEDIT^RCXFMSUR` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `10755` | `PRCA FMS RSC CALCULATE` | R | (empty) | `SHOW^RCXFMSUR` | `SHOW^RCXFMSUR` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `11111` | `PRCA RCDMC REFERRED RPT` | R | (empty) | `EN11^PRCAREPT` | `EN11^PRCAREPT` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `11176` | `PRCA VENDOR LINK` | R | (empty) | `LINKASK^RCXFMSUV` | `LINKASK^RCXFMSUV` | Writing | `PRCHUTL.m:26` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `12658` | `PRCAY PRINT 215` | R | (empty) | `RCY215A` | `RCY215A` | Writing | `PRCAFUT.m:68` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `12659` | `PRCA DEPOSIT MONEY` | R | (empty) | `RCDPDEPT` | `RCDPDEPT` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `12660` | `PRCA FMS CASH RECEIPT` | R | (empty) | `RCXFMSCR` | `RCXFMSCR` | Writing | `RCBEUTRA.m:50` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `12662` | `PRCAC DCDOJ DEBIT` | A | `D DEBITV^PRCAWO K DTOUT` | (empty) | `PRCAWO` (node 20) | Writing | `PRCAWO.m:25` sets `^PRCA`: PRC business global, the option's entry routine | VERIFIED |
| `12769` | `PRCA CBO PARAMETERS` | R | (empty) | `EN^RCXVPARM` | `EN^RCXVPARM` | Writing | `RCXVPARM.m:14` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |
| `14083` | `PRCA MDA WORKLIST` | R | (empty) | `EN^PRCAMDA1` | `EN^PRCAMDA1` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `14607` | `PRCA ARDC REPORT` | R | (empty) | `START^RCRJRCOU` | `START^RCRJRCOU` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `14663` | `PRCA ARDC MONTHLY REPORT` | R | (empty) | `EN^RCRJRCOU` | `EN^RCRJRCOU` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `14675` | `PRCAC ENTER EDIT REPAYMENT` | A | `D ^PRCARPM` | (empty) | `PRCARPM` (node 20) | Writing | `PRCARPU.m:154` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `14822` | `PRCA STOP SITE` | R | (empty) | `TCSP^RCMSITE` | `TCSP^RCMSITE` | Writing | `RCMSITE.m:37` sets `^RC`: non-PRC global, the option's entry routine | VERIFIED |
| `14824` | `PRCA CD EXEMPT COPAY CHRG RPT` | R | (empty) | `PRCACDRP` | `PRCACDRP` | Writing | `XPDUTL.m:68` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `14918` | `PRCA FP VETERAN CHRG RPT` | R | (empty) | `START^RCVCR1` | `START^RCVCR1` | Writing | `PSO52API.m:157` sets `^PSRX`: non-PRC global, depth 1 of the closure | VERIFIED |
| `14941` | `PRCAC PLAN INQUIRY` | R | (empty) | `EN^RCRPINQ` | `EN^RCRPINQ` | Writing | `RCRPU1.m:43` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `14958` | `PRCAC PLAN STATUS REPORT` | R | (empty) | `EN^RCRPSTR` | `EN^RCRPSTR` | Writing | `RCRPU.m:499` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `14959` | `PRCAC REPAY ADD` | R | (empty) | `MAIN^RCRPADD` | `MAIN^RCRPADD` | Writing | `RCRPU.m:499` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `14972` | `PRCA HRFS RECONCILIATION RPT` | R | (empty) | `MAIN^RCHRFS` | `MAIN^RCHRFS` | Writing | `DICD.m:18` sets `^DD`: non-PRC global, depth 1 of the closure | VERIFIED |
| `15035` | `PRCAC TERM LENGTH REPORT` | R | (empty) | `EN^RCRPTLR` | `EN^RCRPTLR` | Writing | `RCRPU.m:499` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `15036` | `PRCAC DEL LETTER REPORT` | R | (empty) | `EN^RCRPDR(0)` | `RCRPDR` | Writing | `RCRPDR.m:165` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |
| `15037` | `PRCAC DEF LETTER REPORT` | R | (empty) | `EN^RCRPDR(1)` | `RCRPDR` | Writing | `RCRPDR.m:165` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |
| `15038` | `PRCAC GRANT FORBEARANCE` | R | (empty) | `MAIN^RCRPFB` | `MAIN^RCRPFB` | Writing | `RCRPU.m:499` sets `^PRCA`: PRC business global, depth 1 of the closure | VERIFIED |
| `15046` | `PRCA ADDR DISCREPANCY REPORT` | R | (empty) | `EN^PRCABARP` | `EN^PRCABARP` | Writing | `DGUTL3.m:110` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `15111` | `PRCAE LOCAL STATEMENT PRINT` | R | (empty) | `STATMNT^RCCPCPS` | `STATMNT^RCCPCPS` | Writing | `RCCPCPS.m:140` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, the option's entry routine | VERIFIED |
| `15112` | `PRCAE CLEAR LOCAL STMNT QUEUE` | R | (empty) | `CLRSTMTQ^RCCPCPS` | `CLRSTMTQ^RCCPCPS` | Writing | `RCCPCPS.m:140` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, the option's entry routine | VERIFIED |
| `15128` | `PRCAC RPP WORKLIST` | R | (empty) | `EN^RCRPWL` | `EN^RCRPWL` | Writing | `RCRPU.m:499` sets `^PRCA`: PRC business global, depth 2 of the closure | VERIFIED |
| `15169` | `PRCAC MULT REF RPT` | R | (empty) | `EN^RCRFRPT` | `EN^RCRFRPT` | Writing | `DGPFAA.m:214` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 2 of the closure | VERIFIED |


#### Namespace `PRCP` — `100` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `7539` | `PRCP PURGE AUTOMATIC RUN` | R | (empty) | `DQ^PRCPXALL` | `DQ^PRCPXALL` | Writing | `PRCPXDIS.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `7542` | `PRCP OPEN BALANCES TASKMAN SET` | R | (empty) | `TASKSET^PRCPUBAL` | `TASKSET^PRCPUBAL` | Writing | `PRCPUBAL.m:52` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9379` | `PRCP EDIT INVENTORY ITEMS` | R | (empty) | `PRCPEILM` | `PRCPEILM` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9380` | `PRCP DISPLAY ITEM` | R | (empty) | `PRCPRIT0` | `PRCPRIT0` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9381` | `PRCP COMPREHENSIVE ITEM REPORT` | R | (empty) | `PRCPRCOM` | `PRCPRCOM` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9382` | `PRCP CATALOG/ORDER FORM PRINT` | R | (empty) | `PRCPRCAT` | `PRCPRCAT` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9383` | `PRCP PRINT ITEM ON DISTR INV` | R | (empty) | `DISTPT^PRCPRCOM` | `DISTPT^PRCPRCOM` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9385` | `PRCP RECEIVE PURCHASE ORDER` | R | (empty) | `PRCPPOLM` | `PRCPPOLM` | Writing | `PRCPULOC.m:34` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9387` | `PRCP PURGE TRANS REGISTER` | R | (empty) | `PRCPXTRA` | `PRCPXTRA` | Writing | `PRCPXTRA.m:15` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9388` | `PRCP EMERGENCY STOCK REPORT` | R | (empty) | `PRCPREME` | `PRCPREME` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9389` | `PRCP PURGE USAGE/DISTRIBUTION` | R | (empty) | `PRCPXUSE` | `PRCPXUSE` | Writing | `PRCPXUSE.m:16` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9390` | `PRCP PURGE DISTRIBUTION HIST` | R | (empty) | `PRCPXDIS` | `PRCPXDIS` | Writing | `PRCPXDIS.m:15` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9391` | `PRCP INVPT PARAM ENTER/EDIT` | R | (empty) | `PRCPENLM` | `PRCPENLM` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9393` | `PRCP WHERE ITEM STOCKED REPORT` | R | (empty) | `PRCPRSTK` | `PRCPRSTK` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9395` | `PRCP INV CONTROL PARAM PRINT` | R | (empty) | `PRCPRINV` | `PRCPRINV` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9396` | `PRCP POSTED STOCK ITEMS REPORT` | R | (empty) | `PRCPRPOS` | `PRCPRPOS` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9397` | `PRCP LAST PROC SOURCE REPORT` | R | (empty) | `PRCPRLAS` | `PRCPRLAS` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9398` | `PRCP TRANSACTION REG REPORT` | R | (empty) | `PRCPRTRA` | `PRCPRTRA` | Writing | `PRCPUBAL.m:52` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9402` | `PRCP PURGE RECEIPTS HISTORY` | R | (empty) | `PRCPXREC` | `PRCPXREC` | Writing | `PRCPXREC.m:16` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9404` | `PRCP INACTIVE ITEMS REPORT` | R | (empty) | `PRCPRIIR` | `PRCPRIIR` | Writing | `PRCPUDUE.m:20` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9405` | `PRCP USAGE DEMAND ITEM REPORT` | R | (empty) | `PRCPRUSE` | `PRCPRUSE` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9406` | `PRCP USAGE DEMAND ANALYSIS` | R | (empty) | `PRCPRUS1` | `PRCPRUS1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9407` | `PRCP RECEIVE ISSUE BOOK ORDER` | R | (empty) | `PRCPWPPL` | `PRCPWPPL` | Writing | `PRCPULOC.m:34` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9409` | `PRCP EDIT DISTR PT ITEMS` | R | (empty) | `PRCPEITD` | `PRCPEITD` | Writing | `PRCPEITD.m:29` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9410` | `PRCP POST ISSUE BOOK ORDER` | R | (empty) | `PRCPWPLM` | `PRCPWPLM` | Writing | `PRCPWPLM.m:27` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9414` | `PRCP DIST ORDER SECOND DUEINS` | R | (empty) | `PRCPRDOR` | `PRCPRDOR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9415` | `PRCP NIGHTLY EMER STK LVL` | R | (empty) | `PRCPUEMS` | `PRCPUEMS` | Writing | `PRCPUEMS.m:6` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9416` | `PRCP COPY PRIMARY TO SECONDARY` | R | (empty) | `PRCPECPP` | `PRCPECPP` | Writing | `PRCPECPP.m:82` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9417` | `PRCP COPY SECOND TO SECOND` | R | (empty) | `PRCPECPS` | `PRCPECPS` | Writing | `PRCPECPS.m:96` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9418` | `PRCP DUEIN CALCULATE/UPDATE` | R | (empty) | `PRCPRDI0` | `PRCPRDI0` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9419` | `PRCP DUEOUT/OUTST TRAN CLEAN` | R | (empty) | `PRCPWDOU` | `PRCPWDOU` | Writing | `PRCPWDOU.m:27` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9420` | `PRCP DUEOUT/OUTST TRAN REPORT` | R | (empty) | `PRCPWDOR` | `PRCPWDOR` | Writing | `PRCPUDUE.m:20` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9422` | `PRCP KWZ REPORT` | R | (empty) | `PRCPRKWZ` | `PRCPRKWZ` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9424` | `PRCP DUE-IN ITEM REPORT` | R | (empty) | `PRCPRDIN` | `PRCPRDIN` | Writing | `PRCPUDUE.m:20` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9426` | `PRCP PACKAGING DISCREP PRINT` | R | (empty) | `PRCPRPKG` | `PRCPRPKG` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9427` | `PRCP2 AUTOGENERATE SECONDARY` | R | (empty) | `PRCPAGS0` | `PRCPAGS0` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9428` | `PRCP PICK TKT REPRINT (POSTED)` | R | (empty) | `PRCPRPIT` | `PRCPRPIT` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9429` | `PRCP UNIT COSTING REPORT` | R | (empty) | `PRCPRCOS` | `PRCPRCOS` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9430` | `PRCP DIST HISTORY REPORT` | R | (empty) | `PRCPRPDH` | `PRCPRPDH` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9431` | `PRCPW ADJUST QUANTITY` | R | (empty) | `PRCPAWA0` | `PRCPAWA0` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9432` | `PRCPW ADJUST APPROVAL` | R | (empty) | `PRCPAWAP` | `PRCPAWAP` | Writing | `PRCPAWAP.m:45` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9433` | `PRCPW ADJUST UNAPPROVE REPORT` | R | (empty) | `PRCPAWR0` | `PRCPAWR0` | Writing | `PRCPAWAP.m:45` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9434` | `PRCPW ADJUST NONISSUE REPORT` | R | (empty) | `PRCPRNON` | `PRCPRNON` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9437` | `PRCP VOUCHER SUMMARY REPORT` | R | (empty) | `PRCPRVSR` | `PRCPRVSR` | Writing | `PRCPUBAL.m:52` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9438` | `PRCP DIST ORDER PRIM DUEOUTS` | R | (empty) | `PRCPRDOR` | `PRCPRDOR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9439` | `PRCP DIST COST EDIT` | R | (empty) | `EDIT^PRCPUCC` | `EDIT^PRCPUCC` | Writing | `PRCPUCC.m:20` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9440` | `PRCP ISMS BALANCE UPDATE` | R | (empty) | `PRCPSMB0` | `PRCPSMB0` | Writing | `XMD.m:145` sets `^XMB`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9441` | `PRCP AUTOGENERATE PRIM/WHSE` | R | (empty) | `PRCPAGP0` | `PRCPAGP0` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9442` | `PRCP GROUP CATEGORY EDIT` | R | (empty) | `PRCPEGRP` | `PRCPEGRP` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9443` | `PRCP STORAGE LOCATION EDIT` | R | (empty) | `PRCPESTO` | `PRCPESTO` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9444` | `PRCPW PHYSICAL COUNT FORM` | R | (empty) | `PRCPRPHW` | `PRCPRPHW` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9445` | `PRCP PHYSICAL COUNT FORM` | R | (empty) | `PRCPRPHP` | `PRCPRPHP` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9446` | `PRCP ISMS BALANCE TASKMAN` | R | (empty) | `TASKMAN^PRCPSMB0` | `TASKMAN^PRCPSMB0` | Writing | `XMD.m:145` sets `^XMB`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9447` | `PRCP CC ENTER/EDIT DEFINITION` | R | (empty) | `CASECART^PRCPCED0` | `CASECART^PRCPCED0` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9448` | `PRCP CC ASSEMBLE` | R | (empty) | `PRCPCASC` | `PRCPCASC` | Writing | `PRCPCASC.m:50` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9449` | `PRCP CC DISASSEMBLE` | R | (empty) | `PRCPCDIC` | `PRCPCDIC` | Writing | `PRCPCDIC.m:51` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9450` | `PRCP CC DEFINITION REPORT` | R | (empty) | `PRCPCRDC` | `PRCPCRDC` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9453` | `PRCP IK ENTER/EDIT` | R | (empty) | `INSTRKIT^PRCPCED0` | `INSTRKIT^PRCPCED0` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9454` | `PRCP IK DEFINITION REPORT` | R | (empty) | `PRCPCRDK` | `PRCPCRDK` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9455` | `PRCP IK ASSEMBLE` | R | (empty) | `PRCPCASK` | `PRCPCASK` | Writing | `PRCPCASK.m:55` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `9456` | `PRCP IK DISASSEMBLE` | R | (empty) | `PRCPCDIK` | `PRCPCDIK` | Writing | `PRCPULOC.m:34` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9457` | `PRCP CC/IK LOCATOR REPORT` | R | (empty) | `PRCPCRLO` | `PRCPCRLO` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9459` | `PRCP SURGERY ORDER` | R | (empty) | `PRCPCSOR` | `PRCPCSOR` | Writing | `PRCPOPR.m:29` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9460` | `PRCP AVAILABILITY LISTING` | R | (empty) | `PRCPRAVL` | `PRCPRAVL` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9461` | `PRCP INVENTORY SALES REPORT` | R | (empty) | `PRCPRISR` | `PRCPRISR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9462` | `PRCP ADJUSTMENT VOUCHER RECAP` | R | (empty) | `PRCPRADJ` | `PRCPRADJ` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9463` | `PRCP COST TREND ANALYSIS` | R | (empty) | `PRCPRCTA` | `PRCPRCTA` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9464` | `PRCP DIETETIC COST REPORT` | R | (empty) | `PRCPRDCR` | `PRCPRDCR` | Writing | `PRCPUINV.m:67` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9465` | `PRCP SUBSTITUTE LISTING` | R | (empty) | `PRCPRSUB` | `PRCPRSUB` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9466` | `PRCP ABBREVIATED ITEM REPORT` | R | (empty) | `PRCPRAIR` | `PRCPRAIR` | Writing | `PRCPESTO.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9467` | `PRCP CONVERSION FACTOR REPORT` | R | (empty) | `PRCPRCFR` | `PRCPRCFR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9468` | `PRCP QUANTITY DISTRIBUTION` | R | (empty) | `PRCPRQDR` | `PRCPRQDR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9469` | `PRCP STOCK STATUS REPORT` | R | (empty) | `PRCPRSSR` | `PRCPRSSR` | Writing | `PRCPUBAL.m:52` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9470` | `PRCP DAYS STOCK ON HAND REPORT` | R | (empty) | `PRCPRSOH` | `PRCPRSOH` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9471` | `PRCP CC LINK OPCODES` | R | (empty) | `OPCODES^PRCPCED0` | `OPCODES^PRCPCED0` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9472` | `PRCP CC OPCODE-CC LINK REPORT` | R | (empty) | `PRCPCROC` | `PRCPCROC` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9473` | `PRCP DIST ORDER PROCESSING` | R | (empty) | `PRCPOPL` | `PRCPOPL` | Writing | `PRCPOPUS.m:23` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9474` | `PRCP AUTOMATIC LEVEL SETTER` | R | (empty) | `PRCPRALS` | `PRCPRALS` | Writing | `PRCPRAL1.m:59` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9475` | `PRCP EDIT MASTER ITEM FILE` | R | (empty) | `PRCPE441` | `PRCPE441` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9476` | `PRCP INQUIRE FILE ENTRIES` | R | (empty) | `PRCPRINQ` | `PRCPRINQ` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `9479` | `PRCP GRAPH USAGE` | R | (empty) | `PRCPRGRA` | `PRCPRGRA` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9480` | `PRCP PATIENT DISTR COST REPORT` | R | (empty) | `PRCPRPCR` | `PRCPRPCR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9481` | `PRCP PPM INVPT PARAM E/E` | R | (empty) | `ADDNEW^PRCPENLM` | `ADDNEW^PRCPENLM` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9482` | `PRCP DIST ORDER LIST TO/FROM` | R | (empty) | `PRCPRLDO` | `PRCPRLDO` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9483` | `PRCP FMS REBUILD/RETRANSMIT` | R | (empty) | `PRCPSFR0` | `PRCPSFR0` | Writing | `GECSSTAA.m:17` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `11776` | `PRCP CONVERT SECONDARY` | R | (empty) | `PRCPCSP` | `PRCPCSP` | Writing | `PRCPCSP1.m:11` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `11777` | `PRCP UNDO CONVERSION` | R | (empty) | `EN^PRCPCSPX` | `EN^PRCPCSPX` | Writing | `PRCPCSPX.m:31` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `11832` | `PRCP REMOVE SS FROM DIST ORD` | R | (empty) | `REMFLAG^PRCPOPR` | `REMFLAG^PRCPOPR` | Writing | `PRCPOPR.m:29` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `11833` | `PRCP SS QTY DISCREPANCIES` | R | (empty) | `PRCPRDIS` | `PRCPRDIS` | Writing | `PRCPHLQU.m:90` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `11834` | `PRCP2 SUPPLY STATION TXN RUN` | R | (empty) | `NEWMSG^PRCPHL70` | `NEWMSG^PRCPHL70` | Writing | `PRCPHLPO.m:70` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `11835` | `PRCP SUPPLY STA ORDER BUILDER` | R | (empty) | `SSS^PRCPAGSS` | `SSS^PRCPAGSS` | Writing | `PRCPXTRM.m:54` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `11836` | `PRCP NON-SS ORDER BUILDER` | R | (empty) | `NSS^PRCPAGSS` | `NSS^PRCPAGSS` | Writing | `PRCPXTRM.m:54` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `11837` | `PRCP UPDATE SUPPLY STA ITEMS` | R | (empty) | `INIT^PRCPHLFM` | `INIT^PRCPHLFM` | Writing | `PRCPUINV.m:67` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `11964` | `PRCP LET STAFF REPLACE QOH` | R | (empty) | `AC^PRCPSSQA` | `AC^PRCPSSQA` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `11965` | `PRCP REPLACE ON-HAND INVENTORY` | R | (empty) | `PRCPSSQT` | `PRCPSSQT` | Writing | `PRCPSSQT.m:113` sets `^PRCP`: PRC business global, the option's entry routine | VERIFIED |
| `13172` | `PRCPLO CLO GIP OPTION` | R | (empty) | `ENT^PRCPLO3` | `ENT^PRCPLO3` | Writing | `XMD.m:145` sets `^XMB`: non-PRC global, depth 1 of the closure | VERIFIED |
| `13173` | `PRCPLO CLO SYSTEM PARAM` | R | (empty) | `ENT^PRCPLO4` | `ENT^PRCPLO4` | Writing | `XPAR2.m:12` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `13428` | `PRCP ON-DEMAND USERS` | R | (empty) | `ENT^PRCPAODI` | `ENT^PRCPAODI` | Writing | `PRCPAODI.m:107` calls the FileMan filing engine `UPDATE^DIE`: FileMan filing call, the option's entry routine | VERIFIED |
| `13429` | `PRCP ON-DEMAND AUDIT REPORT` | R | (empty) | `PRIMARY^PRCPRODA` | `PRIMARY^PRCPRODA` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |
| `13430` | `PRCP ON-DEMAND CONFLICT REPORT` | R | (empty) | `PRIM^PRCPRODM` | `PRIM^PRCPRODM` | Writing | `PRCPEGRP.m:15` sets `^PRCP`: PRC business global, depth 1 of the closure | VERIFIED |


#### Namespace `PRCF` — `66` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `1836` | `PRCFA OBLIGATION PROCESSING` | R | (empty) | `PRCFFMO` | `PRCFFMO` | Writing | `PRCFFU.m:128` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1837` | `PRCFA RECEIVING REPORT` | R | (empty) | `EN8^PRCFA8` | `EN8^PRCFA8` | Writing | `PRCFAC1.m:23` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1839` | `PRCFA BATCH & PRINT CS` | R | (empty) | `PRCFACP` | `PRCFACP` | Writing | `PRCFACP.m:13` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `1840` | `PRCFA VENDOR FILE EDIT` | R | (empty) | `E10^PRCFAC3` | `E10^PRCFAC3` | Writing | `PRCFAC3.m:23` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1841` | `PRCFA VENDOR ID LOOKUP` | A | `D E11^PRCFAC3` | (empty) | `PRCFAC3` (node 20) | Writing | `PRCFAC3.m:23` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1846` | `PRCFA HISTORY CODE SHEET/ORDER` | R | (empty) | `PRCFAC4` | `PRCFAC4` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1849` | `PRCFA AMENDMENT PROCESSING` | R | (empty) | `PRCFFMOM` | `PRCFFMOM` | Writing | `PRCFFM1M.m:53` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1899` | `PRCFA RETURN TO SUPPLY` | R | (empty) | `EN73^PRCFAC1` | `EN73^PRCFAC1` | Writing | `PRCFAC1.m:23` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1911` | `PRCFA PO BUILD LIST` | R | (empty) | `EN3^PRCHRPT5` | `EN3^PRCHRPT5` | Writing | `PRCHRPT5.m:53` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1913` | `PRCFA PO PRINT FROM LIST` | R | (empty) | `EN3^PRCHRPT6` | `EN3^PRCHRPT6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1922` | `PRCFA TRANSMIT CODE SHEETS` | R | (empty) | `PRCFACR` | `PRCFACR` | Writing | `PRCFACR.m:19` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `1923` | `PRCFA RETRANSMIT BATCH` | R | `S PRCFASYS="FEEFENIRSCLICLM" D RT^PRCFACR5` | `RT^PRCFACR5` | `RT^PRCFACR5` | Writing | `PRCFACR5.m:9` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `1932` | `PRCFPC PO BLD LST` | R | (empty) | `EN3^PRCHRPT5` | `EN3^PRCHRPT5` | Writing | `PRCHRPT5.m:53` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1933` | `PRCFPC PO PRNT FROM LIST` | R | (empty) | `EN3^PRCHRPT6` | `EN3^PRCHRPT6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1934` | `PRCFPC 1358 BLD LST` | R | (empty) | `EN2^PRCHRPT5` | `EN2^PRCHRPT5` | Writing | `PRCHRPT5.m:53` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1935` | `PRCFPC 1358 PRNT FROM LIST` | R | (empty) | `EN2^PRCHRPT6` | `EN2^PRCHRPT6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `1948` | `PRCFA UPDATE STATUS OF FUNDS` | R | (empty) | `EN4^PRCFAC1` | `EN4^PRCFAC1` | Writing | `PRCFAC1.m:23` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `2760` | `PRCFA REPRINT RECEIVING REPORT` | R | (empty) | `EN4^PRCFAC4` | `EN4^PRCFAC4` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4402` | `PRCFA PO PRNT FISCAL` | R | (empty) | `EN1^PRCHRPT` | `EN1^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4403` | `PRCFPC PO PRNT S` | R | (empty) | `EN^PRCHRPT` | `EN^PRCHRPT` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4413` | `PRCFA CLEAR LOCK` | R | (empty) | `CLEAR^PRCFALCK` | `CLEAR^PRCFALCK` | Writing | `PRCFALCK.m:6` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4415` | `PRCFA REBUILD CODE SHEET MAP` | R | (empty) | `PRCFACX5` | `PRCFACX5` | Writing | `PRCFACX5.m:13` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `4416` | `PRCFA RR TRANSMIT` | R | (empty) | `PRCFARRA` | `PRCFARRA` | Writing | `PRCFARRA.m:22` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4417` | `PRCFA RR DELETE FROM LIST` | R | (empty) | `DELETE^PRCFARRA` | `DELETE^PRCFARRA` | Writing | `PRCFARRA.m:22` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4418` | `PRCFA RR CHANGE TRANS DATE` | R | (empty) | `CHANGE^PRCFARRA` | `CHANGE^PRCFARRA` | Writing | `PRCFARRA.m:22` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4419` | `PRCFA RR RETRANS SINGLE` | R | (empty) | `RETRANS^PRCFARRQ` | `RETRANS^PRCFARRQ` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4420` | `PRCFA RR QUEUE SINGLE` | R | (empty) | `SINGLE^PRCFARRQ` | `SINGLE^PRCFARRQ` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4422` | `PRCFA RR PRINT BATCH LIST` | R | (empty) | `PRINT^PRCFARRA` | `PRINT^PRCFARRA` | Writing | `PRCFARRA.m:22` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4424` | `PRCFA RR BLD LST` | R | (empty) | `EN5^PRCHRPT5` | `EN5^PRCHRPT5` | Writing | `PRCHRPT5.m:53` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4425` | `PRCFA RR PRNT FROM LIST` | R | (empty) | `EN5^PRCHRPT6` | `EN5^PRCHRPT6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4426` | `PRCFUO` | R | (empty) | `PRCFUOM` | `PRCFUOM` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4427` | `PRCFA GPF REQUEST PROCESSING` | R | (empty) | `EN^PRCFGPF` | `EN^PRCFGPF` | Writing | `PRCFGPF.m:26` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `4431` | `PRCFUOMS` | R | (empty) | `PRCFUOMS` | `PRCFUOMS` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `4432` | `PRCFD VENDOR EDIT` | R | (empty) | `E10^PRCFAC3` | `E10^PRCFAC3` | Writing | `PRCFAC3.m:23` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4433` | `PRCFD LATE PAYMENT REPORT` | R | (empty) | `QUE^PRCFDCIP` | `QUE^PRCFDCIP` | Writing | `PRCFDCIP.m:40` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4434` | `PRCFD PROCESS PAYMENT IN ACCTG` | R | (empty) | `PRCFDA` | `PRCFDA` | Writing | `PRCFDA.m:65` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4436` | `PRCFD CHECKIN INVOICE` | R | (empty) | `LOGIN^PRCFDE3` | `LOGIN^PRCFDE3` | Writing | `PRCFDE.m:27` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4437` | `PRCFD APPROVE PAYMENT` | R | (empty) | `CERT^PRCFDCI1` | `CERT^PRCFDCI1` | Writing | `PRCFDCI1.m:37` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4438` | `PRCFD ADD NEW INVOICE` | R | (empty) | `NEW^PRCFDE` | `NEW^PRCFDE` | Writing | `PRCFDE.m:27` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4439` | `PRCFD EDIT INCOMPLETE INVOICE` | R | (empty) | `EDIT^PRCFDE1` | `EDIT^PRCFDE1` | Writing | `PRCFDE1.m:73` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4440` | `PRCFD RECHARGE AN INVOICE` | R | (empty) | `RECHARGE^PRCFDE3` | `RECHARGE^PRCFDE3` | Writing | `PRCFDE.m:27` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4441` | `PRCFD CREATE SUSPENSION LETTER` | R | (empty) | `REP^PRCFDSUS` | `REP^PRCFDSUS` | Writing | `PRCFDSUS.m:43` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4448` | `PRCFD RETURN INV TO AUDIT` | R | (empty) | `PRCFDRET` | `PRCFDRET` | Writing | `PRCFDE1.m:73` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4449` | `PRCFD VIEW CERTIFIED INVOICE` | R | (empty) | `VIEW^PRCFDCI1` | `VIEW^PRCFDCI1` | Writing | `PRCFDCI1.m:37` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4450` | `PRCFA RR HISTORY REPORT` | R | (empty) | `PRINT^PRCFARRT` | `PRINT^PRCFARRT` | Writing | `PRCFARRT.m:27` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `5606` | `PRCFD OVERDUE BULLETINS` | R | (empty) | `EN^PRCFDBL2` | `EN^PRCFDBL2` | Writing | `PRCFDBL2.m:40` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `5629` | `PRCF INQ 410` | R | (empty) | `EN1^PRCFINQ` | `EN1^PRCFINQ` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `5631` | `PRCF INQ 442` | R | (empty) | `EN3^PRCFINQ` | `EN3^PRCFINQ` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `5632` | `PRCFD DELETE CI` | R | (empty) | `DE^PRCFDE` | `DE^PRCFDE` | Writing | `PRCFDE.m:27` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `5633` | `PRCFD BULLETIN DUE` | R | (empty) | `PRCFDBL` | `PRCFDBL` | Writing | `PRCFDBL.m:41` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `6685` | `PRCFUO AUTO` | R | (empty) | `PRCFUOA` | `PRCFUOA` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `7568` | `PRCF 2237 PRINT` | R | (empty) | `ALLCP^PRCSP1` | `ALLCP^PRCSP1` | Writing | `PRCS58OB.m:25` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `7575` | `PRCFA STACK DOCUMENTS PRINT` | R | (empty) | `PRCFPR1` | `PRCFPR1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7576` | `PRCFA STACK DOCUMENTS DELETE` | R | (empty) | `PURGE^PRCFPR2` | `PURGE^PRCFPR2` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7577` | `PRCFA STACK DOC QUEUED PURGE` | R | (empty) | `QD^PRCFPR2` | `QD^PRCFPR2` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9493` | `PRCFA BOC EDIT` | R | (empty) | `EN5^PRCHEA` | `EN5^PRCHEA` | Writing | `PRCHEA.m:13` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `9494` | `PRCFD FMS ERROR PROCESSING` | R | (empty) | `TPVR^PRCFDPV` | `TPVR^PRCFDPV` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9519` | `PRCFA RETURN AMEND TO SUPPLY` | R | (empty) | `EN2^PRCFRET` | `EN2^PRCFRET` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9524` | `PRCFA FMS PO (MO/SO) INQUIRY` | R | (empty) | `TPOI^PRCFFER` | `TPOI^PRCFFER` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9525` | `PRCFA FMS 1358 (SO) INQUIRY` | R | (empty) | `T1358I^PRCFFER` | `T1358I^PRCFFER` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9526` | `PRCFA PO (MO/SO) REBUILD/TRANS` | R | (empty) | `TPOR^PRCFFER` | `TPOR^PRCFFER` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9527` | `PRCFA 1358 (SO) REBUILD/TRANS` | R | (empty) | `T1358R^PRCFFER` | `T1358R^PRCFFER` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9529` | `PRCFD FMS PV INQUIRY` | R | (empty) | `TPVI^PRCFDPV` | `TPVI^PRCFDPV` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `11461` | `PRCFA PO/1358 (AR) REBLD/TRANS` | R | (empty) | `TARR^PRCFFER` | `TARR^PRCFFER` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `11462` | `PRCFA FMS PO/1358 (AR) INQUIRY` | R | (empty) | `TARI^PRCFFER` | `TARI^PRCFFER` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `14028` | `PRCFD INVOICE CERT SOD RPT` | R | (empty) | `PRCFSDR` | `PRCFSDR` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |


#### Namespace `PRCS` — `59` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `1773` | `PRCSENRS` | R | (empty) | `ENRS^PRCSEA` | `ENRS^PRCSEA` | Writing | `PRCSEA.m:40` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1774` | `PRCSEDRS` | R | (empty) | `EDRS^PRCSEA` | `EDRS^PRCSEA` | Writing | `PRCSEA.m:40` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1775` | `PRCSENRB` | R | (empty) | `ENRB^PRCSEB` | `ENRB^PRCSEB` | Writing | `PRCSEB.m:32` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1776` | `PRCSEDTD` | R | (empty) | `EDTD^PRCSEB0` | `EDTD^PRCSEB0` | Writing | `PRCSEB0.m:33` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1779` | `PRCSCT` | R | (empty) | `CT^PRCSEA` | `CT^PRCSEA` | Writing | `PRCSEA.m:40` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1780` | `PRCSDT` | R | (empty) | `DT^PRCSEA` | `DT^PRCSEA` | Writing | `PRCSEA.m:40` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1781` | `PRCSANTN` | R | (empty) | `ANTN^PRCSUT2` | `ANTN^PRCSUT2` | Writing | `PRCSUT2.m:52` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1782` | `PRCSENA` | R | (empty) | `ENA^PRCSEB1` | `ENA^PRCSEB1` | Writing | `PRCSEB1.m:18` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1783` | `PRCSCPB` | R | (empty) | `CPB^PRCSP1A` | `CPB^PRCSP1A` | Writing | `PRCSES1.m:11` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1784` | `PRCSCTR` | R | (empty) | `CTR^PRCSP1A` | `CTR^PRCSP1A` | Writing | `PRCSES1.m:11` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1785` | `PRCSOTR` | R | (empty) | `OTR^PRCSP1` | `OTR^PRCSP1` | Writing | `PRCS58OB.m:25` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1786` | `PRCSTS` | R | (empty) | `TS^PRCSP1` | `TS^PRCSP1` | Writing | `PRCS58OB.m:25` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1787` | `PRCSCPT` | R | (empty) | `CPT^PRCSP1A1` | `CPT^PRCSP1A1` | Writing | `PRCEN.m:44` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `1788` | `PRCSCPOQR` | R | (empty) | `START^PRCSQR` | `START^PRCSQR` | Writing | `PRCEN.m:44` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `1789` | `PRCSPRF` | R | (empty) | `PRF^PRCSP1` | `PRF^PRCSP1` | Writing | `PRCS58OB.m:25` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1790` | `PRCSFACPT` | R | (empty) | `FACPT^PRCSP1E` | `FACPT^PRCSP1E` | Writing | `PRCEN.m:44` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `1791` | `PRCSLTT` | R | (empty) | `TEMPT^PRCSP1B` | `TEMPT^PRCSP1B` | Writing | `PRCFPR.m:18` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `1792` | `PRCSPNR` | R | (empty) | `PROJ^PRCSP1B` | `PROJ^PRCSP1B` | Writing | `PRCFPR.m:18` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `1793` | `PRCSAPP` | R | (empty) | `PRCSAPP` | `PRCSAPP` | Writing | `PRCSAPP2.m:53` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1795` | `PRCSPCCT` | R | (empty) | `CCT^PRCSP1C` | `CCT^PRCSP1C` | Writing | `PRCSUT1.m:59` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `1797` | `PRCSREP` | R | (empty) | `REP^PRCSED` | `REP^PRCSED` | Writing | `PRCSCK.m:101` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1798` | `PRCSNREP` | R | (empty) | `NREP^PRCSED` | `NREP^PRCSED` | Writing | `PRCSCK.m:101` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1810` | `PRCSSUB RPT` | R | (empty) | `SUB^PRCSP1C1` | `SUB^PRCSP1C1` | Writing | `PRCEN.m:44` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `1850` | `PRCSPITEMH` | R | (empty) | `ITEMH^PRCSP1A` | `ITEMH^PRCSP1A` | Writing | `PRCSES1.m:11` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1851` | `PRCSPOS` | R | (empty) | `POS^PRCSP1B` | `POS^PRCSP1B` | Writing | `PRCFPR.m:18` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `1864` | `PRCSRI ENTER` | R | (empty) | `PRCSRIE` | `PRCSRIE` | Writing | `PRCSRIE.m:25` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1865` | `PRCSRI EDIT` | R | (empty) | `EDIT^PRCSRIE1` | `EDIT^PRCSRIE1` | Writing | `PRCSRIE1.m:24` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1866` | `PRCSRI PRINT/DISPLAY` | R | (empty) | `PRCSRIP` | `PRCSRIP` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `1867` | `PRCSRI GENERATE` | R | (empty) | `PRCSRIG` | `PRCSRIG` | Writing | `PRCSRIG.m:16` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1890` | `PRCSSCP` | R | (empty) | `ACSCP^PRCSED` | `ACSCP^PRCSED` | Writing | `PRCSCK.m:101` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1891` | `PRCSSCPR` | R | (empty) | `SUBCP^PRCSP1B` | `SUBCP^PRCSP1B` | Writing | `PRCFPR.m:18` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `1892` | `PRCSRI DELETE` | R | (empty) | `DEL^PRCSRIE1` | `DEL^PRCSRIE1` | Writing | `PRCSRIE1.m:24` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1893` | `PRCSRI REPLACE` | R | (empty) | `REPL^PRCSRIE1` | `REPL^PRCSRIE1` | Writing | `PRCSRIE1.m:24` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `1930` | `PRCSTSS` | R | (empty) | `TSS^PRCSP1` | `TSS^PRCSP1` | Writing | `PRCS58OB.m:25` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `1936` | `PRCSRBCP` | R | (empty) | `ONECP^PRCSP1D` | `ONECP^PRCSP1D` | Writing | `PRCSP1D.m:26` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `1944` | `PRCSTOR` | R | (empty) | `TOR^PRCSP1D` | `TOR^PRCSP1D` | Writing | `PRCSP1D.m:26` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `4177` | `PRCS REC.DATE SINGLE` | R | (empty) | `EN2^PRCSRCD` | `EN2^PRCSRCD` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `4178` | `PRCS REC.DATE ALL` | R | (empty) | `EN1^PRCSRCD` | `EN1^PRCSRCD` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `4182` | `PRCSECP` | R | (empty) | `PRCSECP` | `PRCSECP` | Writing | `PRCSECP.m:70` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `4215` | `PRCSCPO REQUEST LIST` | R | (empty) | `PRT^PRCSUT1` | `PRT^PRCSUT1` | Writing | `PRCSUT1.m:59` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `4273` | `PRCSESCP` | R | (empty) | `PRCSED1` | `PRCSED1` | Writing | `PRCSED1.m:19` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `4274` | `PRCSCSCP` | R | (empty) | `PRCSP1F` | `PRCSP1F` | Writing | `PRCSEB0.m:33` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `4277` | `PRCSENMDR` | R | (empty) | `PRCSEM` | `PRCSEM` | Writing | `PRCSC2.m:37` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `4287` | `PRCSMDL` | R | (empty) | `MDL^PRCSP1F` | `MDL^PRCSP1F` | Writing | `PRCSEB0.m:33` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `5352` | `PRCSOAR` | R | (empty) | `PRCSOUT` | `PRCSOUT` | Writing | `PRCSES.m:88` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `6787` | `PRCSPRFT` | R | (empty) | `PRNT^PRCSP1` | `PRNT^PRCSP1` | Writing | `PRCS58OB.m:25` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9503` | `PRCSSDT` | R | (empty) | `SUBTOT^PRCSP1A1` | `SUBTOT^PRCSP1A1` | Writing | `PRCEN.m:44` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `9504` | `PRCSPPM` | R | (empty) | `PRCSP1A2` | `PRCSP1A2` | Writing | `PRCSES.m:88` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9505` | `PRCSCPY` | R | (empty) | `PRCSCPY` | `PRCSCPY` | Writing | `PRCSCPY.m:50` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9508` | `PRCS EXCEPTION REPORT` | R | (empty) | `EXCEPT^PRCSREC1` | `EXCEPT^PRCSREC1` | Writing | `DIK.m:35` sets `^DD`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9528` | `PRCSFMS` | R | (empty) | `FMSRPT^PRCSREC1` | `FMSRPT^PRCSREC1` | Writing | `DIK.m:35` sets `^DD`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9551` | `PRCS1358` | R | (empty) | `EN^PRCSEA1` | `EN^PRCSEA1` | Writing | `PRCSEA1.m:27` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9552` | `PRCS1358A` | R | (empty) | `ED^PRCSEA1` | `ED^PRCSEA1` | Writing | `PRCSEA1.m:27` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9558` | `PRCS EXCEPTION CLEAR` | R | (empty) | `CLEAR^PRCSREC1` | `CLEAR^PRCSREC1` | Writing | `DIK.m:35` sets `^DD`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9562` | `PRCS REPOST` | R | (empty) | `START^PRCSREC4` | `START^PRCSREC4` | Writing | `PRCSREC4.m:43` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9651` | `PRCS RPT ENTERED, NOT APP REQS` | R | (empty) | `EN0^PRCB2B` | `EN0^PRCB2B` | Writing | `PRCSEZ.m:30` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `9652` | `PRCS REINSTATE` | R | (empty) | `USERIN^PRCSUT41` | `USERIN^PRCSUT41` | Writing | `PRCSUT41.m:11` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `10085` | `PRCSENA FISCAL` | R | (empty) | `ENFIS^PRCSEB1` | `ENFIS^PRCSEB1` | Writing | `PRCSEB1.m:18` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `11826` | `PRCS TERMINATE` | A | `S DA=XUIFN DO USEROUT^PRCSUT41` | (empty) | `PRCSUT41` (node 20) | Writing | `PRCSUT41.m:11` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |


#### Namespace `PRCB` — `53` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `4347` | `PRCB PRINT RANGE OF TRANS` | R | (empty) | `EN1^PRCBP` | `EN1^PRCBP` | Writing | `PRCBP.m:94` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4348` | `PRCB PRINT SELECTED FCP` | R | (empty) | `EN2^PRCBP` | `EN2^PRCBP` | Writing | `PRCBP.m:94` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4349` | `PRCB PRINT TDA` | R | (empty) | `EN3^PRCBP` | `EN3^PRCBP` | Writing | `PRCBP.m:94` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4350` | `PRCB APPROP SUMMARY (DETAIL)` | R | (empty) | `EN5^PRCBP` | `EN5^PRCBP` | Writing | `PRCBP.m:94` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4351` | `PRCB ADD NEW TRANSACTION` | R | (empty) | `EN1^PRCBE` | `EN1^PRCBE` | Writing | `PRCBE.m:11` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4352` | `PRCB EDIT UNRELEASED TRANS` | R | (empty) | `EN2^PRCBE` | `EN2^PRCBE` | Writing | `PRCBE.m:11` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4354` | `PRCB FCP ADD/EDIT` | R | (empty) | `EN^PRCB1A` | `EN^PRCB1A` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4355` | `PRCB RELEASE TRANSACTIONS` | R | (empty) | `PRCBR` | `PRCBR` | Writing | `PRCBR.m:30` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4356` | `PRCB APPROP SUMMARY (TOTALS)` | R | (empty) | `EN6^PRCBP` | `EN6^PRCBP` | Writing | `PRCBP.m:94` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4357` | `PRCB DELETE UNRELEASED TRANS` | R | (empty) | `EN3^PRCBE` | `EN3^PRCBE` | Writing | `PRCBE.m:11` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4358` | `PRCB FTEE SUM BY APPRO` | R | (empty) | `EN4^PRCBP` | `EN4^PRCBP` | Writing | `PRCBP.m:94` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4360` | `PRCB RECALCULATE ALL FCP` | R | (empty) | `PRCBRCP` | `PRCBRCP` | Writing | `PRCSP1D.m:26` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4361` | `PRCB CPA RUNNING BALANCE` | R | (empty) | `PRCBRBR` | `PRCBRBR` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `4362` | `PRCB ENTER CEILING TRANS` | R | (empty) | `PRCBR2` | `PRCBR2` | Writing | `PRCBR.m:30` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4368` | `PRCB CC REACTIVATE` | R | (empty) | `REA^PRCBCC` | `REA^PRCBCC` | Writing | `PRCBCC.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `4369` | `PRCB CC DEACTIVATE` | R | (empty) | `DEA^PRCBCC` | `DEA^PRCBCC` | Writing | `PRCBCC.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `4374` | `PRCB CC LISTING` | R | (empty) | `PRT1^PRCBCC` | `PRT1^PRCBCC` | Writing | `PRCBCC.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `4378` | `PRCB FCP REACTIVATE` | R | (empty) | `REA^PRCB1A2` | `REA^PRCB1A2` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4379` | `PRCB FCP DEACTIVATE` | R | (empty) | `DEA^PRCB1A2` | `DEA^PRCB1A2` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4380` | `PRCB CLEAR LOCK` | R | (empty) | `CLEAR^PRCFALCK` | `CLEAR^PRCFALCK` | Writing | `PRCFALCK.m:6` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4381` | `PRCB GENERATE CODE SHEETS` | R | (empty) | `V^PRCBCS` | `V^PRCBCS` | Writing | `PRCBCS.m:5` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4382` | `PRCB MULTIPLE CREATE/POST` | R | (empty) | `PRCBMT` | `PRCBMT` | Writing | `PRCBMT1.m:42` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4383` | `PRCB MULTIPLE POST/EDIT` | R | (empty) | `POST^PRCBMT` | `POST^PRCBMT` | Writing | `PRCBMT1.m:42` sets `^PRCF`: PRC business global, depth 1 of the closure | VERIFIED |
| `4385` | `PRCB SINGLE TRANSFER` | R | (empty) | `GETTRAN^PRCBSTF` | `GETTRAN^PRCBSTF` | Writing | `PRCBSTF.m:37` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `4390` | `PRCB CC ADD/EDIT` | R | (empty) | `ADD^PRCBCC` | `ADD^PRCBCC` | Writing | `PRCBCC.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `4391` | `PRCB BUDGET 1ST QTR` | R | (empty) | `EN1^PRCBP1` | `EN1^PRCBP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4392` | `PRCB BUDGET 2ND QTR` | R | (empty) | `EN2^PRCBP1` | `EN2^PRCBP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4393` | `PRCB BUDGET 3RD QTR` | R | (empty) | `EN3^PRCBP1` | `EN3^PRCBP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4394` | `PRCB BUDGET 4TH QTR` | R | (empty) | `EN4^PRCBP1` | `EN4^PRCBP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4395` | `PRCB BUDGET OCT - MARCH` | R | (empty) | `EN5^PRCBP1` | `EN5^PRCBP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4396` | `PRCB BUDGET APR - SEP` | R | (empty) | `EN6^PRCBP1` | `EN6^PRCBP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4397` | `PRCB BUDGET COMPLETE YEAR` | R | (empty) | `EN7^PRCBP1` | `EN7^PRCBP1` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `4399` | `PRCB BUDGET DISTRIBUTION` | R | (empty) | `EN4^PRCBE0` | `EN4^PRCBE0` | Writing | `PRCBE0.m:22` sets `^PRCF`: PRC business global, the option's entry routine | VERIFIED |
| `7569` | `PRCB 826 PRINT` | R | (empty) | `PRCF826` | `PRCF826` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9486` | `PRCB BOC ADD/EDIT` | R | (empty) | `ADD^PRCBSA` | `ADD^PRCBSA` | Writing | `PRCBSA.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `9487` | `PRCB BOC DEACTIVATE` | R | (empty) | `DEA^PRCBSA` | `DEA^PRCBSA` | Writing | `PRCBSA.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `9488` | `PRCB BOC REACTIVATE` | R | (empty) | `REA^PRCBSA` | `REA^PRCBSA` | Writing | `PRCBSA.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `9489` | `PRCB CC LISTING/W BOC` | R | (empty) | `PRT2^PRCBCC` | `PRT2^PRCBCC` | Writing | `PRCBCC.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `9490` | `PRCB BOCT LISTING` | R | (empty) | `PRT1^PRCBSA` | `PRT1^PRCBSA` | Writing | `PRCBSA.m:8` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `9509` | `PRCB ROLLOVER FCP BALANCE` | R | (empty) | `EN^PRCB1B` | `EN^PRCB1B` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9518` | `PRCB COMMIT` | R | (empty) | `COMMIT^PRCBBUL` | `COMMIT^PRCBBUL` | Writing | `PRCSES.m:88` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9521` | `PRCB FMS DOCUMENT INQUIRY` | R | (empty) | `EN^PRCB1C` | `EN^PRCB1C` | Writing | `PRC0F.m:63` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9522` | `PRCB FMS REJECTED DOC PROCESS` | R | (empty) | `EN1^PRCB1C` | `EN1^PRCB1C` | Writing | `PRC0F.m:63` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9559` | `PRCB FCP RESET YEARLY ACC ELE.` | R | (empty) | `EN^PRCB1D` | `EN^PRCB1D` | Writing | `PRCB1D.m:71` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `9648` | `PRCB CARRY FORWARD QUARTERLY` | R | (empty) | `EN^PRCB1E` | `EN^PRCB1E` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9649` | `PRCB RPT FISCAL PENDING ACTION` | R | (empty) | `EN^PRCB2A` | `EN^PRCB2A` | Writing | `ZISFM.m:31` calls the FileMan filing engine `FILE^DIE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `9650` | `PRCB RPT ENTERED, NOT APP REQS` | R | (empty) | `EN^PRCB2B` | `EN^PRCB2B` | Writing | `PRCSEZ.m:30` sets `^PRC`: PRC business global, depth 2 of the closure | VERIFIED |
| `10084` | `PRCB MONTHLY ACCRUAL` | R | (empty) | `EN^PRCB1F` | `EN^PRCB1F` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10647` | `PRCB YEAR TO DATE ACCRUAL` | R | (empty) | `EN^PRCB1G` | `EN^PRCB1G` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `12699` | `PRCB FCP LIST CC` | R | (empty) | `EN1^PRCB1A3` | `EN1^PRCB1A3` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `12700` | `PRCB FCP LIST EXCP` | R | (empty) | `EN2^PRCB1A3` | `EN2^PRCB1A3` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `12701` | `PRCB FCP USER COPY` | R | (empty) | `EN^PRCB1A4` | `EN^PRCB1A4` | Writing | `PRCB1A4.m:62` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `15020` | `PRCB YTD ACCRUAL EXTRACT` | R | (empty) | `EN^PRCB1GE` | `EN^PRCB1GE` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |


#### Namespace `PRCN` — `35` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `9940` | `PRCN NX NEW` | R | (empty) | `EN^PRCNREQN` | `EN^PRCNREQN` | Writing | `PRCNREQN.m:35` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9941` | `PRCN NX EDIT` | R | (empty) | `EN^PRCNREQE` | `EN^PRCNREQE` | Writing | `PRCNREQE.m:9` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9942` | `PRCN NX CANCEL` | R | `D REQ^PRCNCNCL` | `EN^PRCNCNCL` | `EN^PRCNCNCL` | Writing | `PRCNCNCL.m:34` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9943` | `PRCN NX STATUS` | R | (empty) | `USR^PRCNSTAT` | `USR^PRCNSTAT` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9944` | `PRCN TURN ENTER` | R | (empty) | `PRCNTIRQ` | `PRCNTIRQ` | Writing | `PRCNTIRQ.m:20` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9946` | `PRCN NX CMR APP` | R | (empty) | `PRCNCMR` | `PRCNCMR` | Writing | `PRCNCMR.m:20` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9947` | `PRCN TURN CANCEL` | R | (empty) | `PRCNTICN` | `PRCNTICN` | Writing | `PRCNTICN.m:28` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9948` | `PRCN NX PPM` | R | (empty) | `PRCNPPM` | `PRCNPPM` | Writing | `PRCNTIPP.m:44` sets `^PRCN`: PRC business global, depth 1 of the closure | VERIFIED |
| `9949` | `PRCN TURN EDIT` | R | (empty) | `PRCNTIED` | `PRCNTIED` | Writing | `PRCNTIED.m:11` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9950` | `PRCN TURN CMR APP` | R | (empty) | `PRCNTICM` | `PRCNTICM` | Writing | `PRCNCMR.m:20` sets `^PRCN`: PRC business global, depth 1 of the closure | VERIFIED |
| `9951` | `PRCN TURN DISP` | R | `S PRCNUSR=2` | `SELECT^PRCNTIPP` | `SELECT^PRCNTIPP` | Writing | `PRCNTIPP.m:44` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9952` | `PRCN NX PPM 2237` | R | (empty) | `EN^PRCN2237` | `EN^PRCN2237` | Writing | `PRCN2237.m:15` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `9956` | `PRCN NX CMR STATUS` | R | (empty) | `CMR^PRCNSTAT` | `CMR^PRCNSTAT` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9958` | `PRCN NX SERVICE REPORT` | R | (empty) | `EN^PRCNSERP` | `EN^PRCNSERP` | Writing | `PRCNSERP.m:27` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9960` | `PRCN NX TURN BY CMR` | R | (empty) | `CMR^PRCNRPT` | `CMR^PRCNRPT` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9961` | `PRCN NX TURN BY SERVICE` | R | (empty) | `SER^PRCNRPT` | `SER^PRCNRPT` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9964` | `PRCN NX ENG` | R | (empty) | `PRCNENG` | `PRCNENG` | Writing | `PRCNUTL.m:8` sets `^PRCN`: PRC business global, depth 1 of the closure | VERIFIED |
| `9965` | `PRCN TURN PPM` | R | `S PRCNUSR=1` | `SELECT^PRCNTIPP` | `SELECT^PRCNTIPP` | Writing | `PRCNTIPP.m:44` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9966` | `PRCN TURN WHSE` | R | (empty) | `EN^PRCNTIWH` | `EN^PRCNTIWH` | Writing | `PRCNTIWH.m:16` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9968` | `PRCN NX EQ COMM COST` | R | (empty) | `PRCNCOST` | `PRCNCOST` | Writing | `DIALOGZ.m:34` sets `^DIC`: non-PRC global, depth 2 of the closure | VERIFIED |
| `9969` | `PRCN NX EQ COMM APPROVE` | R | (empty) | `EN^PRCNEQAP` | `EN^PRCNEQAP` | Writing | `PRCNEQAP.m:30` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9970` | `PRCN NX CONCUR` | R | (empty) | `CON^PRCNOTHR` | `CON^PRCNOTHR` | Writing | `PRCNOTHR.m:17` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9971` | `PRCN NX EQ RANK` | R | (empty) | `PRCNRNK` | `PRCNRNK` | Writing | `PRCNRNK.m:29` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9972` | `PRCN NX DISPLAY` | R | `S DIC("S")="I $P(^(0),U,2)=DUZ"` | `PRCNPRNT` | `PRCNPRNT` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9973` | `PRCN NX RESUBMIT` | R | (empty) | `EN^PRCNRSMT` | `EN^PRCNRSMT` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9974` | `PRCNPURGE` | R | (empty) | `PRCNPURG` | `PRCNPURG` | Writing | `DIK.m:35` sets `^DD`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9975` | `PRCN NX SPLIT` | R | (empty) | `PRCNSPL` | `PRCNSPL` | Writing | `PRCNSPL.m:22` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9976` | `PRCN NX PPM STATUS` | R | (empty) | `PPM^PRCNSTAT` | `PPM^PRCNSTAT` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9977` | `PRCN NX CMR DISPLAY` | R | (empty) | `CMR^PRCNDISP` | `CMR^PRCNDISP` | Writing | `PRCNCMR.m:20` sets `^PRCN`: PRC business global, depth 1 of the closure | VERIFIED |
| `9978` | `PRCN NX PPM DISPLAY` | R | (empty) | `PRT^PRCNDISP` | `PRT^PRCNDISP` | Writing | `PRCNCMR.m:20` sets `^PRCN`: PRC business global, depth 1 of the closure | VERIFIED |
| `9979` | `PRCN NX PPM CANCEL` | R | `D PPM^PRCNCNCL` | `EN^PRCNCNCL` | `EN^PRCNCNCL` | Writing | `PRCNCNCL.m:34` sets `^PRCN`: PRC business global, the option's entry routine | VERIFIED |
| `9980` | `PRCN TURN PRINT` | R | `D UCK^PRCNUTL1` | `EN^PRCNTIPR` | `EN^PRCNTIPR` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 3 of the closure | VERIFIED |
| `9981` | `PRCN TURN PPM EDIT` | R | (empty) | `TRV^PRCNPEDT` | `TRV^PRCNPEDT` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9982` | `PRCN NX PPM EDIT` | R | (empty) | `RRV^PRCNPEDT` | `RRV^PRCNPEDT` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `9983` | `PRCN NX CMR RESUBMIT` | R | `S PRCNCMF=1` | `EN^PRCNRSMT` | `EN^PRCNRSMT` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |


#### Namespace `PRCE` — `20` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `7550` | `PRCEF BUILD LIST` | R | (empty) | `EN2^PRCHRPT5` | `EN2^PRCHRPT5` | Writing | `PRCHRPT5.m:53` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `7551` | `PRCEF PRINT FROM LIST` | R | (empty) | `EN2^PRCHRPT6` | `EN2^PRCHRPT6` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7552` | `PRCEF RETURN TO SERVICE` | R | (empty) | `PRCEFIS1` | `PRCEFIS1` | Writing | `PRCEFIS1.m:18` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `7555` | `PRCEF OBLIGATE` | R | (empty) | `PRCESOE` | `PRCESOE` | Writing | `PRCESOE.m:183` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `7556` | `PRCEF ADJUST` | R | (empty) | `PRCEADJ1` | `PRCEADJ1` | Writing | `PRCEADJ.m:111` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `7557` | `PRCEF LIQUIDATE` | R | (empty) | `PRCELIQ` | `PRCELIQ` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7559` | `PRCEC NEW` | R | (empty) | `EN^PRCEN` | `EN^PRCEN` | Writing | `PRCEN.m:44` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `7560` | `PRCEC EDIT` | R | (empty) | `ED^PRCEN` | `ED^PRCEN` | Writing | `PRCEN.m:44` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `7561` | `PRCEC AUTHORIZATION` | R | (empty) | `PRCEAU` | `PRCEAU` | Writing | `PRCEADJ.m:111` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `7562` | `PRCEC DAILY ACTIVITY` | R | (empty) | `PRCEDRE` | `PRCEDRE` | Writing | `PRCEDRE.m:52` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `7563` | `PRCEC ADJUST` | R | (empty) | `PRCEADJ` | `PRCEADJ` | Writing | `PRCEADJ.m:111` sets `^PRCS`: PRC business global, the option's entry routine | VERIFIED |
| `7564` | `PRCEF CLOSE 1358` | R | (empty) | `CLOSE^PRCEFIS` | `CLOSE^PRCEFIS` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7565` | `PRCEF REOPEN 1358` | R | (empty) | `REOPEN^PRCEFIS` | `REOPEN^PRCEFIS` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7567` | `PRCEF DISPLAY/PRINT 1358` | R | (empty) | `PRINT^PRCEFIS4` | `PRINT^PRCEFIS4` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7570` | `PRCEF RECALC 1358 BALANCE` | A | `D FISCAL^PRCECAL` | (empty) | `PRCECAL` (node 20) | Writing | `PRCECAL.m:37` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `7571` | `PRCEC RECALC 1358 BALANCE` | A | `D FCP^PRCECAL` | (empty) | `PRCECAL` (node 20) | Writing | `PRCECAL.m:37` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `7572` | `PRCEF DISPLAY 1358 BALANCE` | A | `D FISCAL^PRCEBAL` | (empty) | `PRCEBAL` (node 20) | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7573` | `PRCEC DISPLAY 1358 BALANCE` | A | `D FCP^PRCEBAL` | (empty) | `PRCEBAL` (node 20) | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `7578` | `PRCEC OPEN 1358S` | R | (empty) | `PRCEOPN` | `PRCEOPN` | Writing | `PRCSUT1.m:59` sets `^PRCS`: PRC business global, depth 2 of the closure | VERIFIED |
| `7579` | `PRCEC PRINT 1358` | R | (empty) | `PRCE58P` | `PRCE58P` | Writing | `PRCS58OB.m:25` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |


#### Namespace `PRC` — `14` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `9507` | `PRC RPT DOC REQUIRED DATA` | R | (empty) | `EN1^PRCD1D` | `EN1^PRCD1D` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9510` | `PRC GECS CODE EDIT` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D EDITCOD^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9511` | `PRC GECS CREATE` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D CREATE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9512` | `PRC GECS DELETE` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D DELCODE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9513` | `PRC GECS PURGE` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D PURGE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9514` | `PRC GECS REVIEW CODE SHEET` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D REVCODE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9516` | `PRC GECS STACK RETRANSMIT` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D STACRETR^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9517` | `PRC GECS STACK REPORT` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D STACSTAT^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9553` | `PRC GECS STACK USER COMMENTS` | A | `S GECSSYS="FINANCIAL MANAGEMENT" D COMMENT^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `9931` | `PRC REVIEW OF VOUCHERS` | R | (empty) | `PRCRIA` | `PRCRIA` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `10536` | `PRC SO TO AR` | R | (empty) | `SOAR^PRCFD8L` | `SOAR^PRCFD8L` | Writing | `PRCFD8L.m:88` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `13767` | `PRC 1358 MONITORING` | R | (empty) | `IN1^PRC1358C` | `IN1^PRC1358C` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `13768` | `PRC 1358 SEPARATION VIOL` | R | (empty) | `IN3^PRC1358C` | `IN3^PRC1358C` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `15146` | `PRC DELETE SITE/FCP=0` | R | (empty) | `EN^PRC229` | `EN^PRC229` | Writing | `PRC229.m:39` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |


#### Namespace `PRCC` — `14` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `4676` | `PRCC GECS BATCH` | A | `S GECSSYS="CONSULTING/ATTENDING" D BATCH^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4677` | `PRCC GECS BATCH EDIT` | A | `S GECSSYS="CONSULTING/ATTENDING" D EDITBAT^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4678` | `PRCC GECS BATCHES STATUS` | A | `S GECSSYS="CONSULTING/ATTENDING" D RSTATUS^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4679` | `PRCC GECS BATCHES WAITING TRAN` | A | `S GECSSYS="CONSULTING/ATTENDING" D RBATWA^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4680` | `PRCC GECS CODE EDIT` | A | `S GECSSYS="CONSULTING/ATTENDING" D EDITCOD^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4681` | `PRCC GECS CREATE` | A | `S GECSSYS="CONSULTING/ATTENDING" D CREATE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4682` | `PRCC GECS DELETE` | A | `S GECSSYS="CONSULTING/ATTENDING" D DELCODE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4683` | `PRCC GECS KEYPUNCH` | A | `S GECSSYS="CONSULTING/ATTENDING" D KEY^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4684` | `PRCC GECS PURGE` | A | `S GECSSYS="CONSULTING/ATTENDING" D PURGE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4685` | `PRCC GECS READY FOR BATCHING L` | A | `S GECSSYS="CONSULTING/ATTENDING" D RCODEBA^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4686` | `PRCC GECS REBATCH` | A | `S GECSSYS="CONSULTING/ATTENDING" D REBAT^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4687` | `PRCC GECS RETRANSMIT` | A | `S GECSSYS="CONSULTING/ATTENDING" D RETRAN^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4688` | `PRCC GECS REVIEW CODE SHEET` | A | `S GECSSYS="CONSULTING/ATTENDING" D REVCODE^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |
| `4689` | `PRCC GECS TRANSMIT` | A | `S GECSSYS="CONSULTING/ATTENDING" D TRANS^GECSCALL` | (empty) | `GECSCALL` (node 20) | Writing | `GECSMUT2.m:21` sets `^GECS`: non-PRC global, depth 1 of the closure | VERIFIED |


#### Namespace `PRCT` — `12` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `5608` | `PRCT COMMENT ALIGNMENT` | R | (empty) | `COM^PRCTBAR` | `COM^PRCTBAR` | Writing | `PRCTBAR.m:42` sets `^PRCT`: PRC business global, the option's entry routine | VERIFIED |
| `5609` | `PRCT DOWNLOAD BARCODE PROGRAM` | R | (empty) | `PRCTBAR` | `PRCTBAR` | Writing | `PRCTBAR.m:42` sets `^PRCT`: PRC business global, the option's entry routine | VERIFIED |
| `5611` | `PRCT STATUS OF DATA` | A | `S DIC="^PRCT(446.4,",BY="[PRCT DATA UPLOAD STATUS]",FLDS=BY,L=0 D EN1^DIP K %DT,DP` | (empty) | `DIP` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `5612` | `PRCT SCHEDULE DATA TO PROCESS` | R | (empty) | `PRCTMAN` | `PRCTMAN` | Writing | `PRCTMAN.m:11` sets `^PRCT`: PRC business global, the option's entry routine | VERIFIED |
| `5615` | `PRCT PROGRAM ENTER/EDIT` | R | (empty) | `PRO^PRCTUTL` | `PRO^PRCTUTL` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `5616` | `PRCT ENTER/EDIT/VIEW` | R | (empty) | `DATA^PRCTUTL` | `DATA^PRCTUTL` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `5617` | `PRCT UPLOAD BARCODE DATA` | R | (empty) | `PRCTREAD` | `PRCTREAD` | Writing | `PRCTREAD.m:22` sets `^PRCT`: PRC business global, the option's entry routine | VERIFIED |
| `5618` | `PRCT PARAMETER ENTER/EDIT` | R | (empty) | `PARAM^PRCTUTL` | `PARAM^PRCTUTL` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `5619` | `PRCT DESIGN LABEL` | R | (empty) | `PRCTRED` | `PRCTRED` | Writing | `PRCTRED.m:7` sets `^PRCT`: PRC business global, the option's entry routine | VERIFIED |
| `5620` | `PRCT PRINT LABELS` | R | (empty) | `PRCTLAB` | `PRCTLAB` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `5622` | `PRCT INQUIRE LABEL` | R | (empty) | `INQ^PRCTUTL` | `INQ^PRCTUTL` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 1 of the closure | VERIFIED |
| `5623` | `PRCT SPECIALITY COMMANDS` | A | `F X=0:0 S DIC="^PRCT(446.6,",DIC(0)="QEAML",DLAYGO=446.6 D ^DIC Q:Y<0  S DIE=DIC,DA=+Y,DR="[PRCT SPECIALITY COMMANDS]" D ^DIE K DIE,DIC,%DT,%X,D0,DA,DLAYGO,DQ,DR,J` | (empty) | `DIE` (node 20) | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, the option's entry routine | VERIFIED |


#### Namespace `PRCD` — `11` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `9497` | `PRCD LOAD STANDARD DICTIONARY` | R | (empty) | `EN^PRCD1B` | `EN^PRCD1B` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9498` | `PRCD RPT STANDARD DIC LIST` | R | (empty) | `EN1^PRCD1B` | `EN1^PRCD1B` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9499` | `PRCD RPT DEFINED STANDARD DIC` | R | (empty) | `EN1^PRCD1A` | `EN1^PRCD1A` | Writing | `PRCD1A.m:58` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `9500` | `PRCD DEFINE STANDARD DIC` | R | (empty) | `EN^PRCD1A` | `EN^PRCD1A` | Writing | `PRCD1A.m:58` sets `^PRCD`: PRC business global, the option's entry routine | VERIFIED |
| `9501` | `PRCD FUND ENTER/EDIT` | R | (empty) | `EN^PRCD1C` | `EN^PRCD1C` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9502` | `PRCD RPT FUND LIST` | R | (empty) | `EN1^PRCD1C` | `EN1^PRCD1C` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9506` | `PRCD DOC REQUIRED DATA` | R | (empty) | `EN^PRCD1D` | `EN^PRCD1D` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9554` | `PRCD FUND/APPROP ENTER/EDIT` | R | (empty) | `EN^PRCD1E` | `EN^PRCD1E` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9555` | `PRCD RPT FUND/APPROPRI LIST` | R | (empty) | `EN1^PRCD1E` | `EN1^PRCD1E` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `9561` | `PRCD MNT GEN FUND/REQUIRED TAB` | R | (empty) | `EN^PRCD3A` | `EN^PRCD3A` | Writing | `PRC0F.m:63` sets `^PRCS`: PRC business global, depth 1 of the closure | VERIFIED |
| `9564` | `PRCD SUBSTATION ENTER/EDIT` | R | (empty) | `EN^PRCD1F` | `EN^PRCD1F` | Writing | `DIE.m:76` calls the FileMan filing engine `DIEN^DIWE`: FileMan filing call, depth 2 of the closure | VERIFIED |


#### Namespace `PRCG` — `8` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `10096` | `PRCG PURGEMASTER (TASKMANAGER)` | R | (empty) | `PRCGPM` | `PRCGPM` | Writing | `PRCGPM1.m:18` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10097` | `PRCG ARCHIVE FIND` | R | (empty) | `PRCGARCF` | `PRCGARCF` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10098` | `PRCG ARCHIVE IFCAP RECORDS` | R | (empty) | `PRCGARC` | `PRCGARC` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `10099` | `PRCG LOAD PURGEMASTER` | R | (empty) | `PRCGARP` | `PRCGARP` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `11746` | `PRCG LOAD 442 PURGEMASTER` | R | (empty) | `PRCG237Q` | `PRCG237Q` | Writing | `PRCG237Q.m:90` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `11775` | `PRCG LOAD 410 PURGEMASTER` | R | (empty) | `PRCG238Q` | `PRCG238Q` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `13375` | `PRCG LOAD 417 PURGMASTER` | R | (empty) | `PRCG239Q` | `PRCG239Q` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `13684` | `PRCG CLEAN 424/424.1 FILES` | R | (empty) | `CHK^PRCGF424` | `CHK^PRCGF424` | Writing | `PRCGF424.m:39` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |


#### Namespace `PRCU` — `6` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `2528` | `PRCU FPDS CONTRACT` | A | `S DIC="^PRC(442,",L=0,FLDS="[PRCU FPDS CONTRACT # PRINT]",BY="[PRCU FPDS CONTRACT #]",FR="?,,,"_PRC("SITE")_"-",TO="?,,,"_PRC("SITE")_"z" D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `2529` | `PRCU FPDS LI` | A | `S DIC="^PRC(442,",L=0,FLDS="[PRCU FPDS LI PRINT]",BY="[PRCU FPDS LI]",FR="?,"_PRC("SITE")_",9,",TO="?,"_PRC("SITE")_"z,," D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `2756` | `PRCU FPDS DATA EDIT` | R | (empty) | `EN1^PRCHFPDE` | `EN1^PRCHFPDE` | Writing | `PRCHFPDE.m:34` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `2757` | `PRCU FPDS <25K` | R | (empty) | `FPD^PRCHFPD` | `FPD^PRCHFPD` | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `2758` | `PRCU >25K` | A | `S DIC="^PRC(442,",DHD="Greater Than 25K Without FPDS Data",L=0,FLDS="[PRCU W/O FPDS]",BY="[PRCU W/O FPDS]",FR="?,"_PRC("SITE")_"-,9,25000.01,1",TO="?,"_PRC("SITE")_"z,,,1" D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |
| `2759` | `PRCU <25K W/O FPDS` | A | `S DIC="^PRC(442,",DHD="Less Than 25K W/O FPDS Data",L=0,FLDS="[PRCU W/O FPDS]",BY="[PRCU W/O FPDS]",FR="?,"_PRC("SITE")_"-,9,0,1",TO="?,"_PRC("SITE")_"z,,25000,1" D EN1^DIP,K^PRCHFPD` | (empty) | `PRCHFPD` (node 20) | Writing | `DII.m:18` calls the FileMan filing engine `IXALL^DIK`: FileMan filing call, depth 2 of the closure | VERIFIED |


#### Namespace `PRCO` — `5` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `7036` | `PRCO EDI RETRAN` | R | (empty) | `START^PRCOPHA` | `START^PRCOPHA` | Writing | `PRCFSITE.m:53` sets `^PRC`: PRC business global, depth 1 of the closure | VERIFIED |
| `9689` | `PRCO VRQ REVIEW` | R | (empty) | `PRCORV` | `PRCORV` | Writing | `PRCORV.m:31` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `10286` | `PRCO EDI REPORTS` | R | `D ^PRCODJM` | `PRCOER` | `PRCOER` | Writing | `PRCOER.m:35` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `11174` | `PRCO AR VENDOR EDIT` | R | `D FIND^PRCHUTL S:STN411'=1 XQUIT="" K STN411 S LOCAT="F"` | `PRCOVL` | `PRCOVL` | Writing | `PRCOVL.m:38` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |
| `11175` | `PRCO AR SUPPLY VENDOR EDIT` | R | `S LOCAT="S"` | `PRCOVL` | `PRCOVL` | Writing | `PRCOVL.m:38` sets `^PRC`: PRC business global, the option's entry routine | VERIFIED |


#### Namespace `PRCM` — `4` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `3094` | `PRCM DISPLAY` | R | (empty) | `PRCMDOC` | `PRCMDOC` | Read-only | closure is the single routine `PRCMDOC`, which the export does not carry (`data/closures.csv` `root_exists` no), so there is no source to scan | NOT VERIFIED |
| `3095` | `PRCM DT SAVE` | R | (empty) | `PRCMTR` | `PRCMTR` | Read-only | closure is the single routine `PRCMTR`, which the export does not carry (`data/closures.csv` `root_exists` no), so there is no source to scan | NOT VERIFIED |
| `3096` | `PRCM DT BREAK` | R | (empty) | `PRCMRD` | `PRCMRD` | Read-only | closure is the single routine `PRCMRD`, which the export does not carry (`data/closures.csv` `root_exists` no), so there is no source to scan | NOT VERIFIED |
| `3098` | `PRCM MS CHECK` | R | (empty) | `TESTN^PRCMTR` | `TESTN^PRCMTR` | Read-only | closure is the single routine `PRCMTR`, which the export does not carry (`data/closures.csv` `root_exists` no), so there is no source to scan | NOT VERIFIED |


#### Namespace `PRCV` — `2` options


| IEN | Option name | Type | Entry action | Action | Entry point | Read-only or Writing | Evidence | Tag |
|---|---|---|---|---|---|---|---|---|
| `13346` | `PRCV ITEM UPDATE TO DYNAMED` | R | (empty) | `NITECHK^PRCVIT` | `NITECHK^PRCVIT` | Writing | `PRCVIT.m:25` sets `^PRCV`: PRC business global, the option's entry routine | VERIFIED |
| `13347` | `PRCV VENDOR UPDATE TO DYNAMED` | R | (empty) | `NITECHK^PRCVNDR` | `NITECHK^PRCVNDR` | Writing | `PRCVNDR.m:17` sets `^PRCV`: PRC business global, the option's entry routine | VERIFIED |

### 3.5 The rule applied: five worked examples

Two read-only rows and three writing rows, each traced from the option record through the closure to the line the Evidence column cites, so that a reader can see the rule decide rather than assert.

**Read-only, closure scanned.** Option `1900` `PRCHPM 2237 DEL` is type R with action `DEL2237^PRCHRPT3` (`Packages/Kernel/Globals/19+OPTION.zwr:14678` and `Packages/Kernel/Globals/19+OPTION.zwr:14685`). Its closure is the single routine `PRCHRPT3`, `53` lines, `root_exists` yes at `blueprint/understand/data/closures.csv`. The scan finds four writes in it, all to `^TMP`, the first at `Packages/IFCAP/Routines/PRCHRPT3.m:4`, and no FileMan filing call; `^TMP` is one of the scratch roots the rule sets aside, so the row is `Read-only` and tagged `INFERRED`, because the marking rests on the absence of any site the rule counts. — VERIFIED

**Read-only, closure unavailable.** Option `3094` `PRCM DISPLAY` is type R with action `PRCMDOC`, a bare routine name (`Packages/Kernel/Globals/19+OPTION.zwr:21560` and `Packages/Kernel/Globals/19+OPTION.zwr:21561`). Its closure is the single routine `PRCMDOC` with `root_exists` no, and no file named `PRCMDOC.m` exists anywhere under `Packages/`, so the option's code is not in this checkout and there is nothing to scan. The row is `Read-only` and tagged `NOT VERIFIED`, which is the tag the rule gives an absence it cannot measure; four further options share this state, and the fifth exception is option `4628`, which holds no entry action and no action at all (`Packages/Kernel/Globals/19+OPTION.zwr:33602` and `Packages/Kernel/Globals/19+OPTION.zwr:33606`). — VERIFIED

**Writing in the option's own code.** Option `10280` `PRCH ZERO MONTHLY PURCHASE` is type R with action `ZERO^PRCHCD0` (`Packages/Kernel/Globals/19+OPTION.zwr:81232` and `Packages/Kernel/Globals/19+OPTION.zwr:81236`), and its entry tag is where the write is: `Packages/IFCAP/Routines/PRCHCD0.m:9` walks `^PRC(440.5,N)` and sets the purchase-card limit piece to zero. The site is the entry routine's own line, so the evidence needs no inference at all: the option's code zeroes a business global. — VERIFIED

**Writing through a routine the entry routine calls.** Option `1756` `PRCHPC PO ADD` is type R with an empty entry action and action `EN5^PRCHE` (`Packages/Kernel/Globals/19+OPTION.zwr:13661`, `Packages/Kernel/Globals/19+OPTION.zwr:13672` and `Packages/Kernel/Globals/19+OPTION.zwr:13673`). `PRCHE` is the closure's root and writes nothing itself; the nearest site is one call out, at `Packages/IFCAP/Routines/PRCFSITE.m:53`, which kills the `^PRC(411,"AC","Y",…)` nodes and clears the primary-station flag. The row is `Writing` with that site and its distance stated, and the reader can see from the citation that the write belongs to a routine the option calls rather than to the option's own line. — VERIFIED

**Writing, and the one option whose exercised path is documented.** Option `1901` `PRCH DISPLAY PO` is type R with an empty entry action and action `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14693`), and the rule marks it `Writing` on the same site as option `1756`. Its own section 4.1 states what that marking does and does not say about the ported option, whose exercised path writes nothing.

### 3.6 The calibration: what a Writing marking does not say

One option in this population has a documented exercised path, and it is the ported one. The source contract's contract set at `rust/ifcap-po-inquiry/SPEC.md:249` covers the five routines the option's `EN3` entry exercises — `PRCHRPT`, `PRCFSITE`, `PRCHPAT`, `PRCHDP1` and `PRCHDP2` — and the scope statement at `rust/ifcap-po-inquiry/SPEC.md:1266` records the port as read-only in one line: "the port has no write path". The rule of section 3.1 nevertheless marks option `1901` `Writing`, and the two statements are both true because they answer different questions.

The site the rule cites for option `1901` is `Packages/IFCAP/Routines/PRCFSITE.m:53`, and three facts place it outside the exercised branch. The line sits under the tag `PRIMARY`, whose own line at `Packages/IFCAP/Routines/PRCFSITE.m:47` declares it `INPUT TRANSFORM FOR FILE 411 FIELD 21 "PRIMARY STATION"`, so the line runs when FileMan edits that field and not when the routine is called. The exercised path enters the routine at `Packages/IFCAP/Routines/PRCHRPT.m:6` and takes the site-context tags; the contract records both entries as stubs, `^PRCFSITE` for the station prompt and `DUZ^PRCFSITE` for the user context, at `rust/ifcap-po-inquiry/SPEC.md:82` and `rust/ifcap-po-inquiry/SPEC.md:83`, and the stubs' section at `rust/ifcap-po-inquiry/SPEC.md:1062` records what a stub reproduces. And the routine's other write, the `^VA(200,…)` name fill at `Packages/IFCAP/Routines/PRCFSITE.m:34`, is equally outside the display path.

Three consequences are worth stating plainly, because they bound every `Writing` row in section 3.

- A `Writing` marking means the option's closure contains a write site. It does not mean the option's own line writes, and section 3.3's distance column separates those `255` rows from the `512` that reach a site through a routine they call. — VERIFIED
- A `Writing` marking does not locate the write on the exercised branch. The scan is tag-blind and routine-level, so a site under an input transform, a create tag or a print formatter counts exactly as a site on the entry tag counts. The `169` options that share `PRCFSITE.m:53` are the clearest measure of that: all `169` carry one site, and the site is a statement about the routines those options reach rather than about any of the options' own lines. — VERIFIED
- The exercised-path question is answered for one option and by other evidence. For option `1901` it is `rust/ifcap-po-inquiry/SPEC.md:1266` that settles it; for the other `773` no exercised path is recorded in this checkout, so no row of section 3 claims one. — VERIFIED

This is the calibration the rule was checked against, and it does not reproduce the reference option's read-only status. Two courses were open: narrow the rule until option `1901` came out `Read-only`, or state the rule the population supports and record the disagreement. The second was taken, because a rule tuned to one option's exercised branch would need that branch's contract for all `774` options, and no such contract exists for the other `773`; the disagreement is recorded here rather than smoothed away, in the form the measurement supports.

## 4 The ported option and the gated option

Two options of the `774` carry more than their row, and each has a subsection here. One is ported, and its contract is the only exercised-path evidence in the repository. The other exists in the register, and the index the branch it adds selects — the `APCD` cross-reference — has no definition in the dictionary export while the field it screens on does; both facts are recorded without recording a behaviour for it.

### 4.1 OPTION 1901 `PRCH DISPLAY PO`

| Field | Value and evidence | Tag |
|---|---|---|
| Record | `^DIC(19,1901,0)="PRCH DISPLAY PO^Purchase Order Display^^R^11740^^^^^^^"` at `Packages/Kernel/Globals/19+OPTION.zwr:14687` | VERIFIED |
| Menu text | `Purchase Order Display`; the description node reads `Display Purchase Order information on the current device` at `Packages/Kernel/Globals/19+OPTION.zwr:14689` | VERIFIED |
| Type | `R`, piece 4 of the zero node | VERIFIED |
| Entry action | empty: `^DIC(19,1901,20)=""` at `Packages/Kernel/Globals/19+OPTION.zwr:14690` | VERIFIED |
| Action | `EN3^PRCHRPT` at `Packages/Kernel/Globals/19+OPTION.zwr:14691` | VERIFIED |
| Unique name | `PURCHASE ORDER DISPLAY` at `Packages/Kernel/Globals/19+OPTION.zwr:14693` | VERIFIED |
| Menu placement | entry `1` of menu `1813` at `Packages/Kernel/Globals/19+OPTION.zwr:14455`, and entry `6` of the Purchase Orders Menu `1883` at `Packages/Kernel/Globals/19+OPTION.zwr:14462` | VERIFIED |
| Census row | `blueprint/understand/data/options.csv:95` | VERIFIED |
| Closure | `207` routines and `21,534` lines at `depth_limit` `3`, `root_exists` yes, at `blueprint/understand/data/closures.csv:86` | VERIFIED |
| Access marking | `Writing`, site `Packages/IFCAP/Routines/PRCFSITE.m:53`, one routine reference from the entry routine | VERIFIED |

The option's prompts and display are the contract set of `rust/ifcap-po-inquiry/SPEC.md:249`, contract `PO-01` through `PO-41`, and its exit input is `^` at `rust/ifcap-po-inquiry/SPEC.md:1277`; this document does not re-derive either, and artifact 03 draws one session of the option from the menu to that input. What this document adds to that picture is the option's place in the register and the two figures the closure gives it.

The port is read-only, and the evidence is the contract rather than this document's column. The scope statement at `rust/ifcap-po-inquiry/SPEC.md:1266` records that "the port has no write path", and lists the original's own non-business writes — `^DISV`, the device handler's scratch under `^XUTL`, the DEVICE file's open count, and the word-wrap scratch under `^UTILITY` and `^TMP` — as documented and not reproduced. `PRCFSITE` is a stub on that path — `^PRCFSITE` for the station context at `rust/ifcap-po-inquiry/SPEC.md:82` and `DUZ^PRCFSITE` for the user context at `rust/ifcap-po-inquiry/SPEC.md:83`, with the stub rules at `rust/ifcap-po-inquiry/SPEC.md:1062` — and the other writes the scan finds in the exercised routines sit under tags the display path does not enter: the input transform at `Packages/IFCAP/Routines/PRCFSITE.m:47` and the create tag at `Packages/IFCAP/Routines/PRCHPAT.m:24`. Section 3.6 sets the `Writing` marking beside that record and states why they do not conflict.

### 4.2 OPTION 10270 `PRCH DISPLAY DELIVERY ORDER`

| Field | Value and evidence | Tag |
|---|---|---|
| Record | `^DIC(19,10270,0)="PRCH DISPLAY DELIVERY ORDER^Display Delivery Order^^R^11740^^^^^^^^^1^1"` at `Packages/Kernel/Globals/19+OPTION.zwr:81148` | VERIFIED |
| Description | `This option is to display delivery orders.` at `Packages/Kernel/Globals/19+OPTION.zwr:81150` | VERIFIED |
| Type | `R`, piece 4 of the zero node | VERIFIED |
| Exit action | `K PRCHDELV` at `Packages/Kernel/Globals/19+OPTION.zwr:81151` | VERIFIED |
| Entry action | `S PRCHDELV=1` at `Packages/Kernel/Globals/19+OPTION.zwr:81152` | VERIFIED |
| Action | `EN3^PRCHRPT` at `Packages/Kernel/Globals/19+OPTION.zwr:81153` | VERIFIED |
| Unique name | `DISPLAY DELIVERY ORDER` at `Packages/Kernel/Globals/19+OPTION.zwr:81154` | VERIFIED |
| Census row | `blueprint/understand/data/options.csv:838` | VERIFIED |
| Access marking | `Writing`, site `Packages/IFCAP/Routines/PRCFSITE.m:53`, one routine reference from the entry routine, on the same closure as option 1901 | VERIFIED |

The variant the option sets is two lines of source. With `PRCHDELV` set, the lookup screen narrows to piece 11 of the order's node 23 at `Packages/IFCAP/Routines/PRCHRPT.m:11`, and the index the lookup selects becomes `APCD` instead of `C` at `Packages/IFCAP/Routines/PRCHPAT.m:80`. The index the lookup selects has no definition in this checkout, while the field the screen reads is defined as `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`, and the searches below settle both points. Each is a command a reader can run at `3c2d7157`.

| Check | Command | Result | Tag |
|---|---|---|---|
| `APCD` in the file 442 cross-reference list | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0` | VERIFIED |
| `APCD` anywhere in the dictionary export | `grep -c 'APCD' "Packages/VA FileMan/Globals/DD.zwr"` | `50`, every one a field of another file | VERIFIED |
| `APCD` in the INDEX export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The fields at node 23 of file 442 | `grep -c '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` and `sed -n '514968p' "Packages/VA FileMan/Globals/DD.zwr"` | `8` nodes at `Packages/VA FileMan/Globals/DD.zwr:514835-514842`, the first `^DD(442,23,0)="LAST DIGIT OF FISCAL YEAR^CJ1^^ ; ^S X=…"`, which are the self-nodes of the computed field 23 itself, while `^DD(442,48,0)` at `Packages/VA FileMan/Globals/DD.zwr:514968` places field `48` `TYPE OF ORDER` at node 23 piece 11 | VERIFIED |
| `APCD` nodes in the 442 data export | `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` | `0`, in an export of `5` lines that holds no order record | VERIFIED |
| Where `APCD` is named in the slice | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m` only, at line `80` | VERIFIED |

Three readings of those results complete the record. The cross-reference list the first row searches is the list of `27` index nodes at `Packages/VA FileMan/Globals/DD.zwr:514205-514231`; the export carries the file's node-0 block twice, so the same list reappears at `Packages/VA FileMan/Globals/DD.zwr:514261-514287`, with `29` non-index nodes between the two copies. The list names the indexes `AB`, `AC`, `AD`, `AE`, `AF`, `AG`, `AH`, `AI`, `AJ`, `AM`, `AM1`, `APC`, `B`, `C`, `D`, `E`, `F`, `G`, `H`, `I`, `J`, `K`, `L`, `M`, `MAPP`, `MCH` and `ST`; `APC` at `Packages/VA FileMan/Globals/DD.zwr:514216` is a distinct index on field `48` and is not `APCD`. Field `23` is declared computed — the second piece of its zero node at `Packages/VA FileMan/Globals/DD.zwr:514835` reads `CJ1`, the field's computed-field node at `Packages/VA FileMan/Globals/DD.zwr:514836` holds only `^`, and the computed M code itself is at `Packages/VA FileMan/Globals/DD.zwr:514838` — so that field holds one computed scalar of its own, which is not the piece the screen reads, and field `23` itself produces no piece `11`, while node `23` is a storage node shared by the file-442 fields whose zero nodes name `^23;`, and its piece `11` is where field `442,48` `TYPE OF ORDER` is stored, `^DD(442,48,0)="TYPE OF ORDER^S^D:DELIVERY ORDER;P:DETAILED PURCHASE CARD ORDER;S:SIMPLIFED PURCHASE CARD ORDER;^23;11^Q"` at `Packages/VA FileMan/Globals/DD.zwr:514968`, whose value set `D:DELIVERY ORDER;` carries the `D` the screen tests, with the `APC` index on that field at `Packages/VA FileMan/Globals/DD.zwr:514216` and its MUMPS cross-reference keyed on `$P($G(^PRC(442,DA,23)),U,11)` at `Packages/VA FileMan/Globals/DD.zwr:514971`. Both readings are declarations of the export: the screen can therefore test the piece, and what the export lacks is the `APCD` index the lookup selects, so the conclusion that the variant's screen is establishable from this dictionary while the index it would search is not follows from them; that the lookup cannot be built without that index is the inference those readings support, and it is tagged as the inference it is. — INFERRED

No behaviour is recorded for the delivery-order variant. The option's identity is recorded above, the two lines that would carry the variant are cited, and the index definition the variant's lookup selects is absent — the field it screens on is present as `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` — so the row of section 3 carries the marking its closure supports and nothing more. Whether that index definition exists at the patch level these routines were written for is an open question above; in this checkout the searches are decisive.

## 5 Checks applied to this document

The document carries its own evidence, and seven of its properties are checkable without reading it in full. Each was checked, and the check and its result are stated here so that a later reader can repeat them.

| Property | How it was checked | Result | Tag |
|---|---|---|---|
| Title and opening block | the title line and the five headings, read against the wording the set fixes | title and all five headings present, verbatim and in order | VERIFIED |
| Option coverage | `python3 blueprint/tools/understand/check_docs.py <repository-root>`, check 6, which compares every option of type `R` or `A` in `blueprint/understand/data/options.csv` with the document | `774` options examined, `774` rows with a read-only or writing marker, none missing and none repeated; the independent recount of the tables gives `774` rows, `774` distinct IENs | VERIFIED |
| Package coverage | the row count of section 2 against the `205` registered rows of `blueprint/understand/data/packages.csv` | `205` rows for `205` registered packages | VERIFIED |
| Citation liveness | the same checker's check 3, which resolves every `routine.m:line` and `path:line` citation to a file and a non-empty line | `1,055` citations, every one resolving, derivation: the check-3 rows of the `check_docs.py` report | VERIFIED |
| Tag vocabulary | the same checker's check 4, which reads every table with a `Tag` column | `30` tables, every data row `VERIFIED`, `INFERRED` or `NOT VERIFIED` | VERIFIED |
| Figures | the same checker's check 7, which requires every figure of four digits or more to appear in a committed measurement CSV or in a row naming the CSV that holds it, to sit in a citation, a link target, a version form, a fenced block or a code span holding more than a bare quantity, or to carry its derivation or an `INFERRED` or `NOT VERIFIED` tag on the same line | `1,195` figures examined, every one backed or exempt, derivation: the check-7 figure count of that same report | VERIFIED |
| Placeholder text | a search of the whole document for a to-do marker, for the abbreviation of "to be determined", and for any sentence fragment that promises a later completion of the work | no match | VERIFIED |

`check_docs.py` is the single document checker for the whole blueprint set and its report sits beside it; it grades the `32` artifacts rather than this one, so its report also states the state of the sibling artifacts, and the rows for this file are all `PASS`.

## 6 What this specification does not cover

Five subjects are another artifact's, and none of them is anticipated here. The business rules are artifact 07's, and this document cites no rule identifier: a row states what an option's code does with a global or a FileMan engine, not why the rule that governs it exists. The dependencies are artifact 05's — the routine-to-routine edges, the package rollups and the closure of every entry point are its census, and this document quotes the closure figures rather than deriving them. The interfaces are artifact 06's: a package row names the files a package owns and one routine header, and no row states a remote procedure, an HL7 message type or a web-service contract. The security review is artifact 08's: no finding, no severity and no crossing of a trust boundary appears here, and the write sites this document cites are cited as behaviour and not as weaknesses. The target state and everything that follows from it — the target architecture, the gap analysis, the requirements, the parity matrix, the work breakdown and the estimates — belong to the plan artifacts under `blueprint/plan/`, and no row of this document proposes a port, an order of work or a price. What remains outside all five is deliberate as well: no routine is described beyond the one line cited for it, no option is described beyond its register record and its closure, and no session of any option is described at all — the one session this set draws is artifact 03's, for the ported option, and the behaviour of the other `773` is recorded here only as the register and the closure show it.
