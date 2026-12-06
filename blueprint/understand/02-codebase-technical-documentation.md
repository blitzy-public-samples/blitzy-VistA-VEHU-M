# 02 Codebase technical documentation (P1-02)

This document records how the code in the checkout is organised. It sets out the M export's routine layout, the eighteen IFCAP routine-name namespaces, the entry-point and tag conventions that bind a menu option to a routine label, the FileMan and Kernel calls the IFCAP routines make, and the modules of the Rust port crate. It is carried over rather than continued — no earlier Understand run produced it, so its carry-over reason is "No Understand run: written in this run" — and it states the code as it stands at base commit `3c2d7157` and gives no instruction.

## Purpose and scope

Artifact 02 is the structural record of the Step 2 set. It answers five questions about the code as written: where a routine lives and what names it carries, what each IFCAP routine-name namespace holds, how a routine exposes entry points and how the option register binds an option to one, which FileMan and Kernel routines the IFCAP code calls, and how the Rust crate is divided into modules and test targets. Its unit of account is the routine file on the M side and the source module on the Rust side.

Three statements describe the numbers here. Every repository-wide total is copied from `blueprint/understand/data/packages.csv`, and every notice, indirection, XECUTE and RPC-context count from `blueprint/understand/data/notices.csv`; both were written once by the measurement batch under `blueprint/tools/understand/`, so a second reading cannot produce a second answer. The dimensions no committed CSV holds — the line count distribution of a routine, the four-character prefix census, the per-prefix label census, the call-form census and the FileMan and Kernel pattern census — are measured in this run and carry, beside each figure, the command that reproduces it. Every remaining statement is a `routine.m:line` or `path:line` citation that opens to a non-empty line of the file it names.

The behaviour the code implements is artifact 07's subject, the routine-to-routine dependency graph is artifact 05's, the interfaces are artifact 06's, and the target state belongs to the plan set. "What this document does not cover" states that boundary once more for the reader who arrives at the end of the file.

## Sources read

Every source in this table was read directly in the checkout. "Selected lines" means the citation lines only, read with `sed -n`; no figure in this document is quoted second-hand from a summary.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The M routine corpus | `Packages/*/Routines/*.m` | read directly: a walk of all `39,621` files, a newline count per file, and the first three lines of each | the size distribution, the header convention, the prefix census, the label census | VERIFIED |
| The IFCAP routines | `Packages/IFCAP/Routines/*.m` | read directly: pattern search over all `1,640` files; selected files line by line | the namespace census, the call-form census, the pattern census, every quoted header | VERIFIED |
| Package registry | `Packages.csv` | read directly: the header row and the line count | the registry's seven columns | VERIFIED |
| Package inventory CSV | `blueprint/understand/data/packages.csv` | read directly: all 247 lines | every repository total in "Repository totals" | VERIFIED |
| Notice census CSV | `blueprint/understand/data/notices.csv` | read directly: all 14 lines | the line-3 notice, whole-file notice, indirection, XECUTE and RPC-context counts | VERIFIED |
| Call-edge CSV | `blueprint/understand/data/call-edges.csv` | read directly: the header and the rows naming the callees cited here | the caller of a tag and the caller's line number | VERIFIED |
| Option-closure CSV | `blueprint/understand/data/closures.csv` | read directly: the header and the rows for options 1803, 1901 and 10270 | the depth-limited closure figures of the three options that enter `PRCHRPT` | VERIFIED |
| Option census CSV | `blueprint/understand/data/options.csv` | read directly: the header, the rows for options 1901 and 10270, and a per-prefix count of `entry_routine` | the option-to-entry-point binding and the per-namespace option counts | VERIFIED |
| Crate root | `rust/ifcap-po-inquiry/src/lib.rs` | read directly: all 21 lines | the crate lint attribute, the module list, the re-exports, the private `mumps` module | VERIFIED |
| Crate modules | the eight other files under `rust/ifcap-po-inquiry/src/` | read directly at the citation lines and by identifier search | each module's line count and one line that demonstrates its responsibility | VERIFIED |
| Crate manifest | `rust/ifcap-po-inquiry/Cargo.toml` | read directly: all 20 lines | the package name, the edition, the pinned `rust-version`, the empty `[dependencies]` table, the `bridge` binary target | VERIFIED |
| Integration tests | `rust/ifcap-po-inquiry/tests/bridge.rs`, `tests/corpus.rs`, `tests/equivalence.rs` | read directly: the line counts and the verdict-vocabulary block | what each test target covers and the verdict vocabulary it applies | VERIFIED |
| Source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly at `rust/ifcap-po-inquiry/SPEC.md:70-104` and `rust/ifcap-po-inquiry/SPEC.md:1051-1060`; the remaining sections by heading only | the call tree as the contract restates it, and the port rules that fix the session's write semantics | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14693` and `Packages/Kernel/Globals/19+OPTION.zwr:81148-81154` | the node-20 entry action and node-25 action of options 1901 and 10270 | VERIFIED |
| The ported display's routines | `PRCHRPT.m`, `PRCHPAT.m`, `PRCHDP1.m`, `PRCHDP2.m`, `PRCFSITE.m` | read directly: line counts and the cited lines | the exercised call tree of the one ported option | VERIFIED |
| Artifact 01 | `blueprint/understand/01-application-inventory.md` | read directly: lines 1-60, the heading list, and `blueprint/understand/01-application-inventory.md:406` | the component framing this document's last section defers to | VERIFIED |

## How produced

The measurement batch under `blueprint/tools/understand/` ran once and wrote the five CSVs under `blueprint/understand/data/`. This artifact summarizes those CSVs and re-measures nothing they already hold: the `39,621` routines, the `4,192,997` lines of M, the 177 package directories, the 175 `Routines/` folders, the `1,640` IFCAP routines and the notice counts are quoted from `packages.csv` and `notices.csv` and appear here once, never recomputed. The pattern and prefix censuses of sections 1 to 4 are the dimensions no CSV owns, and each is measured once, here, with its command.

| Fresh measurement | Command, run from the repository root | Result | Tag |
|---|---|---|---|
| Size distribution of a routine | `python3 -B -c "import pathlib;c=sorted(p.read_bytes().count(b'\n') for p in pathlib.Path('Packages').glob('*/Routines/*.m'));print(len(c),c[0],c[len(c)//2],c[-1])"` | `39621 1 87 1596` | VERIFIED |
| Header convention census | the same walk, testing line 1 against the file's basename, line 2 against `^\s*V?\s*;;`, and line 3 for the directive notice | `39201 37236 8084` | VERIFIED |
| Four-character prefix census | `for p in Packages/IFCAP/Routines/*.m; do basename "$p" .m \| cut -c1-4; done \| sort \| uniq -c \| sort -rn` | 33 prefixes, the 18 of section 2 and 15 others over 32 routines | VERIFIED |
| Label census per prefix | `for t in EN EN1 EN2 EN3 D X ENT; do printf '%s %s\n' "$t" "$(grep -lE "^$t[ ;(]" Packages/IFCAP/Routines/*.m \| wc -l)"; done` | `EN 172`, `EN1 108`, `EN2 76`, `EN3 42`, `D 208`, `X 216`, `ENT 15` | VERIFIED |
| Call-form and pattern censuses | the pattern of each row is stated in the row itself, in section 3 and in section 4 | carried row by row | VERIFIED |

## Assumptions

- A routine is one file, and its name is the file name without `.m`: for `39,201` of the `39,621` routine files the label on line 1 equals the file's basename, and the remaining 420 files carry a line 1 that does not repeat the name in that form. — VERIFIED
- A routine's line count is its number of newline bytes, the quantity `wc -l` reports and the quantity `notices.csv` uses for `lines_of_m`. — VERIFIED
- The median of the size distribution is the middle value of the sorted per-file counts: `39,621` counts are sorted ascending and the element at index `len(c)//2` is taken, which for an odd count is the exact middle one. — VERIFIED
- The `1,640` IFCAP routines are the files directly under `Packages/IFCAP/Routines/`; a routine whose name is `PRC`-prefixed and lives in another package's folder is counted in that other package, which is why 32 of the export's `PRC`-prefixed routines sit outside `Packages/IFCAP/Routines/`. — VERIFIED
- The Rust toolchain is present on this host — `rustc --version` and `cargo --version` both answer `1.99.1` — so the crate's test suite can be built here; no run of that suite is reported in this document, because the suite is run at the batch integration step and the test descriptions of section 5 are read from the test sources rather than from a run. — VERIFIED
- The composition attributed to the crate's test suite in "Verification surface" of artifact 01 is that document's record, not a run made while writing this file. — INFERRED
- A namespace's purpose is established from the identifying comment on line 1 of a routine in it; where that comment carries no description, the purpose of the namespace is not established and is tagged `NOT VERIFIED` rather than inferred from the letters of the prefix. — VERIFIED

## Open questions

- Whether IFCAP registers any Remote Procedure entry point. `^XWB` appears in `0` of the `1,640` IFCAP routines (`grep -l '\^XWB' Packages/IFCAP/Routines/*.m | wc -l` = `0`), and the export carries `Packages/Kernel/Globals/8994.5+REMOTE APPLICATION.zwr` but not the file-8994 registry itself, so the RPC registry cannot be read from this tree and the absence of an IFCAP RPC entry point is unconfirmed. — NOT VERIFIED
- What the `PRXA` and `PRXK` namespaces' routines are invoked by. No routine under `Packages/` carries a tagged call into either namespace, and their identifying comments carry no description for the `PRXAI###` and `PRXKO###` families; the invocation is therefore outside this export. — NOT VERIFIED

## 1 Routine layout

### 1.1 Where a routine lives and what it is called

The export lays every package out in the same two directories: `Packages/<Package Name>/Routines/<ROUTINE>.m` holds the routine's source, and `Packages/<Package Name>/Globals/<FILE NUMBER>+<FILE NAME>.zwr` holds a FileMan global's data in ZWR form. A routine is one file, and the routine name is the file name without the `.m` suffix, so `Packages/IFCAP/Routines/PRCHRPT.m` holds the routine `PRCHRPT`. — VERIFIED

The layout holds for the whole export, not only for IFCAP:

| Quantity | Value | Source | Tag |
|---|---|---|---|
| Package directories on disk | 177 | `packages.csv`, `TOTAL` row `package_dirs_on_disk` | VERIFIED |
| Directories holding a `Routines/` folder | 175 | `packages.csv`, `TOTAL` row `routines_dirs_on_disk` | VERIFIED |
| Registered package names | 205 | `packages.csv`, `TOTAL` row `package_names_registered` | VERIFIED |
| `.m` routine files | 39,621 | `packages.csv`, `TOTAL` row `routine_files`; equal to `find Packages -path '*/Routines/*.m' \| wc -l` | VERIFIED |
| Lines of M | 4,192,997 | `packages.csv`, `TOTAL` row `lines_of_m`; equal to `notices.csv` row `N-01` | VERIFIED |
| `.zwr` global exports | 3,155 | `packages.csv`, `TOTAL` row `global_exports` | VERIFIED |
| On-disk directories the registry does not declare | 1 | `packages.csv`, `TOTAL` row `directories_unregistered_on_disk` | VERIFIED |
| IFCAP routine files | 1,640 | `packages.csv`, `TOTAL` row `ifcap_routine_files` | VERIFIED |
| IFCAP lines of M | 118,645 | `packages.csv`, `TOTAL` row `ifcap_lines_of_m` | VERIFIED |

The two directories without a `Routines/` folder are why the directory count and the routine-folder count differ; artifact 01 records which ones they are and this document does not restate the list. — VERIFIED

### 1.2 The routine header convention

Three lines open most routines, and each line has a job. Line 1 is the routine's label followed by a semicolon and an identifying comment carrying the developing site's initials and the routine's purpose; line 2 is the package and patch line, introduced by `;;`; line 3 may carry the VA directive notice. `PRCHRPT.m` is one instance of all three, quoted here exactly as the file holds it:

```text
PRCHRPT ;WIRMFO/RSD/REW,RHD-PRINT OPTIONS ;11/13/00 4:27pm
 ;;5.1;IFCAP;**7**;Oct 20, 2000
 ;Per VHA Directive 10-93-142, this routine should not be modified.
```

The three lines above are `Packages/IFCAP/Routines/PRCHRPT.m:1`, `:2` and `:3`, and each opens to the text quoted. — VERIFIED

Three counts describe how faithfully the convention is followed across the export, measured once in this run and cross-checked against the notice census:

| Feature | Routines | Command or source | Tag |
|---|---|---|---|
| Line 1's label equals the file's basename | `39,201` of `39,621` | the header census of "How produced" | VERIFIED |
| Line 2 matches the build line `^\s*V?\s*;;` | `37,236` | the header census of "How produced" | VERIFIED |
| Line 3 carries the directive notice | 8,084 | `notices.csv` row `N-02`, `files_matched`; the header census returns the same figure | VERIFIED |
| The notice phrase appears somewhere in the file | 8,117 files, 8,122 lines | `notices.csv` row `N-03` | VERIFIED |
| No line-3 notice | 31,537 | `notices.csv` row `N-04` | VERIFIED |

The directive notice matters beyond typography: it is the marker the export uses to say a routine is not to be modified, so the 8,084 figure bounds the routine set a migration can rewrite without an explicit directive decision. Artifact 08 carries that reading of the census; this document records only the count and where it comes from. — VERIFIED

### 1.3 Size distribution

A routine's size is the number of lines it holds. Sorted ascending over the `39,621` routine files, the distribution is:

| Statistic | Lines | How obtained | Tag |
|---|---|---|---|
| Minimum | 1 | first element of the sorted counts | VERIFIED |
| 25th percentile | 44 | element at index `len(c)//4` | VERIFIED |
| Median | 87 | element at index `len(c)//2`, the exact middle of an odd count | VERIFIED |
| Mean | 105.8 | `sum(counts)/len(counts)` | VERIFIED |
| 75th percentile | 143 | element at index `3*len(c)//4` | VERIFIED |
| Maximum | `1,596` | last element of the sorted counts | VERIFIED |

The smallest routine files hold one line each — `Packages/Registration/Routines/DGX43.m` is one — and the largest is `Packages/Scheduling/Routines/SCANTYPEDEFS.m` at `1,596` lines. The right tail is long: half the export's routines are under 87 lines while the largest is over eighteen times the median, which is why a line count alone does not describe a routine's cost. — VERIFIED

### 1.4 A namespace is not confined to its package folder

The routine-name prefix a package's namespace uses is registered in `Packages.csv` and is a naming convention, not a directory: routines whose names begin `PRC` also live in other packages' `Routines/` folders. `Packages/Equipment Turn-In Request/Routines/PRCNTICM.m` is one — `Packages/Equipment Turn-In Request/Routines/PRCNTICM.m:1` reads `PRCNTICM ;SSI/SEB-CMR Official Review/Approval for Turnin ;[ 03/13/97 10:28 AM ]` and its build line at `Packages/Equipment Turn-In Request/Routines/PRCNTICM.m:2` names the package `PRCN`, not `PRC`. A `PRC` prefix therefore says which family of routines a file belongs to, while the build line says which package owns it. — VERIFIED

The consequence for this document is a counting rule. Section 2 counts the `1,640` files directly under `Packages/IFCAP/Routines/`, and a `PRC`-prefixed routine that sits in another package's folder is counted there, not here; `Packages/Equipment Turn-In Request/Routines/PRCNTICM.m` is therefore outside section 2's totals. — VERIFIED

## 2 IFCAP routine-name namespaces

The `1,640` routines of `Packages/IFCAP/Routines/` sort into 33 four-character prefixes, of which the 18 below account for `1,608` routines and the remaining 15 prefixes for 32. Each subsection states the count with its command, the namespace's subject as the source states it, one entry point of the form `TAG^ROUTINE` with a live citation, and the tag conventions the namespace's routines actually carry.

| Namespace | Routines | Share of IFCAP | Subject, in the representative comment's own words | Tag |
|---|---|---|---|---|
| `PRCH` | 538 | 32.8% | "PRINT OPTIONS" | VERIFIED |
| `PRCP` | 384 | 23.4% | "days of stock on hand report" | VERIFIED |
| `PRCF` | 193 | 11.8% | "IFCAP/OLCS INTERFACE" | VERIFIED |
| `PRCS` | 152 | 9.3% | "CONTROL POINT ACTIVITY EDITS" | VERIFIED |
| `PRCO` | 57 | 3.5% | "IFCAP X-REF ROUTINE FOR FILE 443.75" | VERIFIED |
| `PRCB` | 55 | 3.4% | "PRINT OPTIONS FOR PRCB" | VERIFIED |
| `PRCU` | 37 | 2.3% | "ENTRY ROUTINE FOR IFCAP/FMS CONVERSION" | VERIFIED |
| `PRCE` | 36 | 2.2% | "1358 OBLIGATION" | VERIFIED |
| `PRCV` | 31 | 1.9% | "Monitor subscriptions" | VERIFIED |
| `PRXA` | 27 | 1.6% | "POSTINIT FOR PRC4*27" | VERIFIED |
| `PRC5` | 25 | 1.5% | "Extract IFCAP user counts" | VERIFIED |
| `PRCG` | 21 | 1.3% | "IFCAP PURGEMASTER ROUTINE FOR FILE 442" | VERIFIED |
| `PRCT` | 13 | 0.8% | "MESSAGE TEXT" | VERIFIED |
| `PRCX` | 10 | 0.6% | "FIX FILE 442 BBFY AND APPROPRIATION" | VERIFIED |
| `PRC0` | 9 | 0.5% | "UTILITY" | VERIFIED |
| `PRCD` | 7 | 0.4% | "DOCUMENT REQUIRED DATA ELEMENT" | VERIFIED |
| `PRC1` | 7 | 0.4% | "PRC*5.1*153 INSTALL UTILITIES" | VERIFIED |
| `PRXK` | 6 | 0.4% | "KERNEL - Package checksum checker" | VERIFIED |

The 15 prefixes outside that list, with their counts, are `PRC4` 6, `PRC2` 5, `PRC7` 4, `PRCI` 4, `PRCR` 3, and one each of `PRCC`, `PRCZ`, `PRX4`, `PRX5`, `PRX7`, `PRX9`, `PRXF`, `PRXJ`, `PRXM` and `PRXO`, which together hold 32 routines; `1,608` plus 32 is the `1,640` of the IFCAP folder. — VERIFIED

### 2.1 `PRCH` — 538 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCH*.m | wc -l` = `538`, 32.8% of the `1,640` IFCAP routines and the largest namespace in the package. — VERIFIED
- **What it covers.** Requisition and purchase-order processing, entered through the menus: the representative routine's identifying comment at `Packages/IFCAP/Routines/PRCHRPT.m:1` reads `PRCHRPT ;WIRMFO/RSD/REW,RHD-PRINT OPTIONS ;11/13/00 4:27pm`, and the same namespace holds the order-entry and extraction routines, `PRCHLO4 ;WOIFO/RLL/DAP-EXTRACT ROUTINE CLO REPORT SERVER` at `Packages/IFCAP/Routines/PRCHLO4.m:1`. — VERIFIED
- **Entry point.** `EN3^PRCHRPT` is the node-25 action of option 1901 [19+OPTION.zwr:14691], and the same routine's `PO` tag is called in-tree as `PO^PRCHRPT` from the purchase-card display at `Packages/IFCAP/Routines/PRCFAC4.m:31`. — VERIFIED
- **Tags observed.** `EN` in 64 routines, `EN1` in 50, `EN2` in 51, `EN3` in 31, `D` in 158, `X` in 158, `EN4` in 21, `EN5` in 20, `EN0` in 11, `ENT` in 2, and `$$`-returning code in 170. — VERIFIED
- **The ported option's call tree.** Five routines of this namespace carry OPTION `PRCH DISPLAY PO` (1901): `PRCHRPT` 139 lines, `PRCHPAT` 88, `PRCHDP1` 72, `PRCHDP2` 102 and `PRCFSITE` 54, `455` lines in all (`wc -l` on the five files). The entry tag is `EN3 ;DISPLAY P.O.` at `Packages/IFCAP/Routines/PRCHRPT.m:70`, and the tag's block runs to `G EN30` at `Packages/IFCAP/Routines/PRCHRPT.m:75`, calling `EN3^PRCHPAT` at `Packages/IFCAP/Routines/PRCHRPT.m:13` and `^PRCHDP1` at `Packages/IFCAP/Routines/PRCHRPT.m:74`. `SPEC.md` restates the same tree contract by contract at `rust/ifcap-po-inquiry/SPEC.md:70`. — VERIFIED
- **Closure, as distinct from the call tree.** `measure_callgraph.py`'s depth-3 closure of option 1901 reaches 207 routines and `21,534` lines, with 6 routines missing from the export and 118 nodes left at the depth limit (`closures.csv`, row for option 1901). The exercised tree above is the five routines a session actually enters; the closure is every routine reachable within three calls. — VERIFIED

### 2.2 `PRCP` — 384 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCP*.m | wc -l` = `384`, 23.4% of IFCAP. — VERIFIED
- **What it covers.** Supply and stock reporting: the representative comment at `Packages/IFCAP/Routines/PRCPLO.m:1` reads `PRCPLO ;WOIFO/RLL/VAC/DAP-days of stock on hand report ; 2/26/07 1:53pm`, and the namespace's largest routine carries the same subject at `Packages/IFCAP/Routines/PRCPLO2A.m:1`. — VERIFIED
- **Entry point.** `EN1^PRCPLO`, called at `Packages/IFCAP/Routines/PRCPLO1.m:59`, where the days-of-stock report is invoked. — VERIFIED
- **Tags observed.** `EN` in 4 routines, `EN1` in 2, `EN2` in 1, `EN3` in 1, `ENT` in 7, and `$$`-returning code in 309; the namespace's entry points are predominantly `$$` helpers rather than `EN`-style menus. — VERIFIED

### 2.3 `PRCF` — 193 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCF*.m | wc -l` = `193`, 11.8% of IFCAP. — VERIFIED
- **What it covers.** Fiscal and fund processing and the OLCS interface: `Packages/IFCAP/Routines/PRCFDO.m:1` reads `PRCFDO ;WOIFO/KCL,MM - IFCAP/OLCS INTERFACE ;2/24/2011`. — VERIFIED
- **Entry point.** `OLCSMSG^PRCFDO`, called from the 1358 retransmission path at `Packages/IFCAP/Routines/PRCESOE.m:191`. — VERIFIED
- **Tags observed.** `EN` in 20 routines, `EN1` in 8, `EN2` in 6, `EN3` in 2, `EN4` in 3, `EN5` in 2, `EN0` in 1, `D` in 5, `X` in 12, and `$$`-returning code in 67. — VERIFIED

### 2.4 `PRCS` — 152 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCS*.m | wc -l` = `152`, 9.3% of IFCAP. — VERIFIED
- **What it covers.** Transaction and control-point entry: `Packages/IFCAP/Routines/PRCSEA.m:1` reads `PRCSEA ;WISC/SAW/DXH/BM/SC/DAP - CONTROL POINT ACTIVITY EDITS ;5/8/13  15:31`, and the routine enters requisitions at its `ENRS` tag, `Packages/IFCAP/Routines/PRCSEA.m:21`. — VERIFIED
- **Entry point.** `EN1F^PRCSUT`, called at `Packages/IFCAP/Routines/PRCSEA.m:23`, which the line's own comment describes as asking site, fiscal year, quarter and control point and setting the `PRC` array. — VERIFIED
- **Tags observed.** `EN` in 10 routines, `EN1` in 12, `EN2` in 4, `EN3` in 3, `EN4` in 1, `EN5` in 1, `ENT` in 1, `D` in 41, `X` in 40, and `$$`-returning code in 76; the `D`/`X` count above the `EN` count marks a namespace of driver routines that other tags call. — VERIFIED

### 2.5 `PRCO` — 57 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCO*.m | wc -l` = `57`, 3.5% of IFCAP. — VERIFIED
- **What it covers.** EDI and outbound interface processing: `Packages/IFCAP/Routines/PRCOEDI1.m:1` reads `PRCOEDI1 ;WISC/DJM-IFCAP X-REF ROUTINE FOR FILE 443.75 ; [8/27/98 11:11am]`, and the same namespace holds the POA server interface, `PRCOESE ;WISC/DJM-IFCAP EDI POA Server Interface ; [8/31/98 1:55pm]` at `Packages/IFCAP/Routines/PRCOESE.m:1`. — VERIFIED
- **Entry point.** `KILL^PRCOSRV3`, called at `Packages/IFCAP/Routines/PRCOESE.m:15`. — VERIFIED
- **Tags observed.** `EN` in 4 routines, `EN1` in 4, `EN2` in 1, and `$$`-returning code in 21; the namespace carries no `D` or `X` entry labels. — VERIFIED

### 2.6 `PRCB` — 55 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCB*.m | wc -l` = `55`, 3.4% of IFCAP. — VERIFIED
- **What it covers.** Budget and fund-control-point routines: `Packages/IFCAP/Routines/PRCBP.m:1` reads `PRCBP ;WISC/CTB-PRINT OPTIONS FOR PRCB ;10/31/01 12:50pm`, and the routine's own guard at `Packages/IFCAP/Routines/PRCBP.m:4` refuses entry except through the menu or driver that calls it. — VERIFIED
- **Entry point.** `LKUP^PRCB1A`, called at `Packages/IFCAP/Routines/PRCB1A2.m:18`. — VERIFIED
- **Tags observed.** `EN` in 14 routines, `EN1` in 8, `EN2` in 6, `EN3` in 3, `EN4` in 3, `EN5` in 2, `EN0` in 1, `D` in 4, `X` in 2, and `$$`-returning code in 35. — VERIFIED

### 2.7 `PRCU` — 37 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCU*.m | wc -l` = `37`, 2.3% of IFCAP. — VERIFIED
- **What it covers.** The IFCAP-to-FMS conversion utilities: `Packages/IFCAP/Routines/PRCUFC0.m:1` reads `PRCUFC0 ;WISC/SJG-ENTRY ROUTINE FOR IFCAP/FMS CONVERSION ;12/20/93  11:25`, and its `EN(LOOP,SCP,POSTAT,ND0,ND1)` tag at `Packages/IFCAP/Routines/PRCUFC0.m:6` is described on the line as the Supply Fund and General Post Fund conversion. — VERIFIED
- **Entry point.** `AMTS^PRCUFCU`, called at `Packages/IFCAP/Routines/PRCUFC0.m:28`. — VERIFIED
- **Tags observed.** `EN` in 2 routines, `EN1` in 3, `EN2` in 2, `X` in 1, and `$$`-returning code in 11. — VERIFIED

### 2.8 `PRCE` — 36 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCE*.m | wc -l` = `36`, 2.2% of IFCAP. — VERIFIED
- **What it covers.** 1358 obligation and adjustment processing: `Packages/IFCAP/Routines/PRCESOE.m:1` reads `PRCESOE ;WISC/CLH/CTB/SJG/ASU - 1358 OBLIGATION ; 08/22/94  5:11 PM`, and the same routine's `SC` tag at `Packages/IFCAP/Routines/PRCESOE.m:13` is commented as the entry point for rebuild and retransmit. — VERIFIED
- **Entry point.** `SC^PRCESOE`, called at `Packages/IFCAP/Routines/PRCFFERT.m:87`. — VERIFIED
- **Tags observed.** `EN` in 6 routines, `EN1` in 6, `EN2` in 2, `EN0` in 2, `X` in 1, and `$$`-returning code in 21. — VERIFIED

### 2.9 `PRCV` — 31 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCV*.m | wc -l` = `31`, 1.9% of IFCAP. — VERIFIED
- **What it covers.** Subscription and DynaMed interfaces: `Packages/IFCAP/Routines/PRCVMON.m:1` reads `PRCVMON ;ISC-SF/GJW;Monitor subscriptions ; 6/6/05 3:48pm`, and the routine's `INIT` tag at `Packages/IFCAP/Routines/PRCVMON.m:6` is commented as creating the initial set of FCP balances. — VERIFIED
- **Entry point.** `$$GETFY^PRCVMON` and `$$FY4^PRCVMON`, both called at `Packages/IFCAP/Routines/PRCVSUB.m:56`; the namespace's entry points are value-returning functions, not menu actions. — VERIFIED
- **Tags observed.** `EN` in 9 routines, `ENT` in 4, no `D` or `X` labels, and `$$`-returning code in 26. — VERIFIED

### 2.10 `PRXA` — 27 routines

- **Count.** `ls Packages/IFCAP/Routines/PRXA*.m | wc -l` = `27`, 1.6% of IFCAP. — VERIFIED
- **What it covers.** Install-time work: `Packages/IFCAP/Routines/PRXAPST.m:1` reads `PRXAPST ;WISC/DJM/DMK-POSTINIT FOR PRC4*27 ;11/9/94  11:37 AM`, and the `PRXAI###` family's bodies walk in-line data statements that write dictionary nodes — `Packages/IFCAP/Routines/PRXAI004.m:5` is ` ;;^DD(440,15,21,1,0)`, the first of a run of such lines under the routine's `Q` tag at `Packages/IFCAP/Routines/PRXAI004.m:4`. That the namespace is IFCAP's installation namespace is a reading of that structure, not a statement any comment makes. — INFERRED
- **What it does not state.** 26 of the namespace's 27 routines carry no description on line 1: `PRXAI001 ; ; 03-APR-1995` at `Packages/IFCAP/Routines/PRXAI001.m:1` is the form the whole `PRXAI###` and `PRXAINI#` families take, so their individual subjects are not established here. — NOT VERIFIED
- **Entry point.** `EN^PRXAINI4`, called at `Packages/IFCAP/Routines/PRXAINI3.m:10`, the only tagged call between routines inside the namespace. — VERIFIED
- **Tags observed.** `EN` in 1 routine and `$$`-returning code in 3; the namespace defines almost no labels, which is what an install-time data routine looks like. — VERIFIED

### 2.11 `PRC5` — 25 routines

- **Count.** `ls Packages/IFCAP/Routines/PRC5*.m | wc -l` = `25`, 1.5% of IFCAP. — VERIFIED
- **What it covers.** Extract and reporting routines: `Packages/IFCAP/Routines/PRC5129.m:1` reads `PRC5129 ;(WOIFO)/SU-Extract IFCAP user counts ; 04/09/2001  03:30 PM`, and the namespace names a continued member after the routine it continues, `PRC5CON1 ;WISC/PLT-PRC5CON CONTINUE ; 08/22/95  3:18 PM` at `Packages/IFCAP/Routines/PRC5CON1.m:1`. — VERIFIED
- **Entry point.** `EN^PRC5CON1` and `EN1^PRC5CON1`, both called at `Packages/IFCAP/Routines/PRC5CON.m:30`, where the dispatch chooses between them on `$P(PRCOPT,"^",2)`. — VERIFIED
- **Tags observed.** `EN` in 16 routines, `EN1` in 8, `EN2` in 3, `EN3` in 2, `EN4` in 1, and `$$`-returning code in 21. — VERIFIED

### 2.12 `PRCG` — 21 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCG*.m | wc -l` = `21`, 1.3% of IFCAP. — VERIFIED
- **What it covers.** Purging and archiving: `Packages/IFCAP/Routines/PRCGARP1.m:1` reads `PRCGARP1 ;WIRMFO/CTB/BGJ-IFCAP PURGEMASTER ROUTINE FOR FILE 442 ;12/10/97  9:07 AM`. — VERIFIED
- **Entry point.** `REMOVE^PRCGARCH`, called at `Packages/IFCAP/Routines/PRCGARP1.m:14`. — VERIFIED
- **Tags observed.** `X` in 2 routines, no `EN` labels, and `$$`-returning code in 11. — VERIFIED

### 2.13 `PRCT` — 13 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCT*.m | wc -l` = `13`, 0.8% of IFCAP. — VERIFIED
- **What it covers.** The bar-code reader interface and its message text: `Packages/IFCAP/Routines/PRCTMES1.m:1` reads `PRCTMES1 ;WISC@ALTOONA/RGY-MESSAGE TEXT ;12.9.97`, and the namespace reads data from the reader at `PRCTREAD ;WISC@ALTOONA/RGY,RFJ-READ DATA FROM BAR CODE READER ;6.29.98` at `Packages/IFCAP/Routines/PRCTREAD.m:1`. — VERIFIED
- **Entry point.** `WARN^PRCTMES1`, called at `Packages/IFCAP/Routines/PRCTBAR.m:10`. — VERIFIED
- **Tags observed.** `EN` in 1 routine and no `$$`-returning code at all. — VERIFIED

### 2.14 `PRCX` — 10 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCX*.m | wc -l` = `10`, 0.6% of IFCAP. — VERIFIED
- **What it covers.** One-off file repairs, named for the field or file each fixes: `Packages/IFCAP/Routines/PRCX1P1.m:1` reads `PRCX1P1 ;WISC/PLT-FIX FILE 442 BBFY AND APPROPRIATION ; 10/17/95  3:10 PM`. — VERIFIED
- **Entry point.** `EDIT^PRC0B`, called at `Packages/IFCAP/Routines/PRCX1P1.m:47` with the field list `28.5;28;28.1` of file 410. — VERIFIED
- **Tags observed.** `EN` in 7 routines, `EN1` in 1, and `$$`-returning code in 5. — VERIFIED

### 2.15 `PRC0` — 9 routines

- **Count.** `ls Packages/IFCAP/Routines/PRC0*.m | wc -l` = `9`, 0.5% of IFCAP. — VERIFIED
- **What it covers.** General-purpose utilities shared by the other namespaces: `Packages/IFCAP/Routines/PRC0B.m:1` reads `PRC0B ;WISC/PLT-UTILITY ; 02/03/94  8:36 AM`, and the routine exposes the labelled helpers `LOOKUP(X,Y,PRCA,PRCB,PRCC)` at `Packages/IFCAP/Routines/PRC0B.m:13` and `EDIT(X,PRCA,PRCB,PRCC)` at `Packages/IFCAP/Routines/PRC0B.m:35`. — VERIFIED
- **Entry point.** `PTR^PRC0A`, called at `Packages/IFCAP/Routines/PRCD1D.m:11` to prompt for a pointer value. — VERIFIED
- **Tags observed.** `EN` in 1 routine and `$$`-returning code in 7; the namespace's reusable helpers are the labelled `LOOKUP`/`EDIT`/`PTR`/`DD`/`EOP` family rather than `EN` menu entries. — VERIFIED

### 2.16 `PRCD` — 7 routines

- **Count.** `ls Packages/IFCAP/Routines/PRCD*.m | wc -l` = `7`, 0.4% of IFCAP. — VERIFIED
- **What it covers.** Fund and required-data-element entry: `Packages/IFCAP/Routines/PRCD1D.m:1` reads `PRCD1D ;WISC/PLT-DOCUMENT REQUIRED DATA ELEMENT ; 02/17/94  9:12 AM`, and the routine enters and edits the fund table at `Packages/IFCAP/Routines/PRCD1C.m:1`, `PRCD1C ;WISC/PLT-FUND ENTER/EDIT ; 02/08/94  12:06 PM`. — VERIFIED
- **Entry point.** `FCP^PRCD3A`, called at `Packages/IFCAP/Routines/PRCB1A1.m:26` when a new fund control point needs its current fiscal year's FMS records initialised. — VERIFIED
- **Tags observed.** `EN` in 7 routines, `EN1` in 6, and `$$`-returning code in 7: every routine in the namespace defines an `EN` label. — VERIFIED

### 2.17 `PRC1` — 7 routines

- **Count.** `ls Packages/IFCAP/Routines/PRC1*.m | wc -l` = `7`, 0.4% of IFCAP. — VERIFIED
- **What it covers.** Patch installation utilities: `Packages/IFCAP/Routines/PRC153P.m:1` reads `PRC153P ;WOIFO/KCL - PRC*5.1*153 INSTALL UTILITIES ;2/24/2011`, and the routine names its own entry labels `ENV ;Main entry point for Environment check items` at `Packages/IFCAP/Routines/PRC153P.m:9` and `PRE ;Main entry point for Pre-init items` at `Packages/IFCAP/Routines/PRC153P.m:35`. — VERIFIED
- **Entry point.** `BMES^XPDUTL`, the Kernel installation message entry, called at `Packages/IFCAP/Routines/PRC153P.m:45`; the routine's own `ENV` label at `Packages/IFCAP/Routines/PRC153P.m:9` is the label a KIDS environment check invokes. — VERIFIED
- **Tags observed.** `EN` in 1 routine and `$$`-returning code in 2. — VERIFIED

### 2.18 `PRXK` — 6 routines

- **Count.** `ls Packages/IFCAP/Routines/PRXK*.m | wc -l` = `6`, 0.4% of IFCAP. — VERIFIED
- **What it covers.** Kernel checksum and install routines: `Packages/IFCAP/Routines/PRXKNTEG.m:1` reads `PRXKNTEG ;ISC/XTSUMBLD KERNEL - Package checksum checker ;JAN 13, 1995@14:29:49`, and the `PRXKO###` family writes dictionary nodes from in-line data, as `Packages/IFCAP/Routines/PRXKO001.m:3` shows. — VERIFIED
- **Entry point.** The routine label `ONE` at `Packages/IFCAP/Routines/PRXKNTEG.m:8`, reachable as `ONE^PRXKNTEG`; the namespace's only cross-routine call is untagged, `D ^PRXKONI1` at `Packages/IFCAP/Routines/PRXKONIT.m:7`. — VERIFIED
- **What it does not state.** No routine under `Packages/` carries a tagged call into the namespace, so what invokes these routines is outside this export. — NOT VERIFIED
- **Tags observed.** No `EN` or `D` entry labels and no `$$`-returning code in any of the 6 routines. — VERIFIED


## 3 Entry points and tags

### 3.1 The call forms a reader meets

M binds routines to each other through a few syntactic forms, and each form's meaning decides what a port has to reproduce: a call that returns, a call that does not, a function call that yields a value, and the two forms that step outside the compile-time text. The counts below are routines of `Packages/IFCAP/Routines/` that contain the form at least once, and occurrences are the number of matching sites.

| Call form | Meaning | IFCAP routines | Occurrences | Live citation | Tag |
|---|---|---|---|---|---|
| `D TAG^RTN` | call a labelled entry point in another routine and return to the next command | `1,397` | `9,028` | `Packages/IFCAP/Routines/PRCHRPT.m:13` calls `EN3^PRCHPAT` | VERIFIED |
| `DO TAG^RTN` | the spelled-out form of the same command | `2` | `4` | `Packages/IFCAP/Routines/PRCFARR.m:78` calls `EN^DDIOL` | VERIFIED |
| `D ^RTN` | call the routine's first label, the entry point a routine exposes by its name | `1,078` | `4,035` | `Packages/IFCAP/Routines/PRCHRPT.m:6` calls `^PRCFSITE` | VERIFIED |
| `$$TAG^RTN` | extrinsic function: call the tag and use the value it returns | `748` | `3,543` | `Packages/IFCAP/Routines/PRCVSUB.m:56` calls `$$GETFY^PRCVMON` | VERIFIED |
| `G TAG^RTN` | jump to a labelled entry point in another routine, with no return | `275` | `1,622` | `Packages/IFCAP/Routines/PRC5B1.m:76` jumps to `PAC^PRC5B3` | VERIFIED |
| `G ^RTN` | jump to another routine's first label, with no return | `229` | `371` | `Packages/IFCAP/Routines/PRCFAC0.m:20` jumps to `^PRCFAC01` | VERIFIED |
| `JOB` | start a background job, detached from the current process | not measurable | not measurable | — | NOT VERIFIED |
| `XECUTE` and the `X` command | execute a string of M held in a variable or a literal | `896` | `4,593` | `Packages/IFCAP/Routines/PRC4ICST.m:15` executes `^%ZOSF("UCI")`; the spelled keyword appears at `Packages/IFCAP/Routines/PRCTLAB.m:15` | VERIFIED |
| indirection `@` | evaluate a name at run time, so the target is not in the text | `892` | `4,443` | `Packages/IFCAP/Routines/PRXAINI1.m:11` calls a routine named by `@(DN_$$B36(R))` | VERIFIED |

Three of those rows carry a limit worth stating. The `JOB` row is `NOT VERIFIED` because no pattern distinguishes the command from a variable named `J` — `S J=0` and `J ^PRCFAC01` differ by one character — so this document states no count for it; the measurable form of background work in IFCAP is TaskMan queueing, and section 4 counts the 222 routines that reach `^%ZTLOAD` or `^%ZTSK`. The `XECUTE` and indirection rows use the same patterns as the committed notice census, so `notices.csv` row `N-06` holds the whole-export figure for the first (15,495 routines, 41,958 lines) and row `N-05` the figure for the second (24,079 routines, 106,459 lines); like those rows, the patterns count a line holding the letter `X` followed by whitespace, which a variable named `X` can also satisfy. — VERIFIED

### 3.2 Tags inside a routine

A routine exposes every entry point it needs by placing a label in column 1. The label is a name, optionally followed by a formal parameter list, optionally followed by a comment; the first label of the file repeats the routine name, as it does in `39,201` of the `39,621` files, and every other label is reached by a `DO`, a `GOTO` or an extrinsic call from inside or outside the routine. `PRCHRPT.m` shows the pattern: `ST` at `Packages/IFCAP/Routines/PRCHRPT.m:5`, `PO` at `:9`, `EN` at `:17`, `EN3` at `:70`, `EN4` at `:77` and `EN5` at `:84`, each a separate entry point into the same file. — VERIFIED

The `EN` family is the load-bearing convention, and the source states what it means rather than leaving it to be guessed:

| Convention | Evidence | Tag |
|---|---|---|
| `EN` is the routine's principal entry point | `Packages/IFCAP/Routines/PRCUFC0.m:6` is `EN(LOOP,SCP,POSTAT,ND0,ND1) ; Supply Fund and General Post Fund Conversion`, and `Packages/IFCAP/Routines/PRCD1D.m:7` opens the edit with `EN` | VERIFIED |
| A numbered suffix adds a further entry point rather than replacing the first | `EN` and `EN0` through `EN8` all appear as labels in `Packages/IFCAP/Routines/PRCHRPT.m`, among them `EN1 ;REPRINTS PO IN FISCAL` at `Packages/IFCAP/Routines/PRCHRPT.m:51` and `EN6 ;PRINT SF18 QUOTATION FOR BID` at `Packages/IFCAP/Routines/PRCHRPT.m:93` | VERIFIED |
| A comment beside the label states the tag's job | `Packages/IFCAP/Routines/PRCPLO.m:8` is `ENT ; Entry Point to run Program`; `Packages/IFCAP/Routines/PRCSEA.m:21` is `ENRS ;ENTER REQ`; `Packages/IFCAP/Routines/PRC153P.m:9` is `ENV ;Main entry point for Environment check items` | VERIFIED |
| A label carrying a parameter list can be called as a function | `Packages/IFCAP/Routines/PRC0B.m:13` is `LOOKUP(X,Y,PRCA,PRCB,PRCC) ;entry look-up`, and the same routine's `Packages/IFCAP/Routines/PRC0B.m:35` is `EDIT(X,PRCA,PRCB,PRCC) ;edit entry in file` | VERIFIED |
| Some routines carry letter labels rather than `EN` | `D` in 208 of the `1,640` IFCAP routines and `X` in 216, per the label census of "How produced" | VERIFIED |

Across the `1,640` IFCAP routines the census is `EN` in 172, `EN1` in 108, `EN2` in 76, `EN3` in 42, `ENT` in 15, `EN0` in 15, `EN4` in 29, `EN5` in 25, `D` in 208 and `X` in 216. The `EN` family describes a minority of the routines and the `D`/`X` pair a slightly larger one, so a reader who treats every routine as menu-shaped over-reads the convention. — VERIFIED

### 3.3 The option record that binds an option to an entry point

The menu-to-routine binding lives in the OPTION file, global `^DIC(19,`. Node 0 carries the option's name, its menu text and, in piece 4, its type; node 20 carries the entry action, M code executed before the entry point; and node 25 carries the action, the `TAG^ROUTINE` the option runs. The two options this project has dealt with show all three pieces:

| Option | Node 0 | Node 20 entry action | Node 25 action | Citations | Tag |
|---|---|---|---|---|---|
| 1901 `PRCH DISPLAY PO` | `PRCH DISPLAY PO^Purchase Order Display^^R^11740^^^^^^^` | empty | `EN3^PRCHRPT` | `Packages/Kernel/Globals/19+OPTION.zwr:14687-14693` | VERIFIED |
| 10270 `PRCH DISPLAY DELIVERY ORDER` | `PRCH DISPLAY DELIVERY ORDER^Display Delivery Order^^R^11740^^^^^^^^^1^1` | `S PRCHDELV=1` | `EN3^PRCHRPT` | `Packages/Kernel/Globals/19+OPTION.zwr:81148-81154` | VERIFIED |

Both records are type `R` in piece 4 of node 0, and both run the same action, `EN3^PRCHRPT`. What separates them is the entry action: option 10270 sets the `PRCHDELV` variable before the action runs, and the routine reads it to narrow the lookup screen at `Packages/IFCAP/Routines/PRCHRPT.m:11` and to select the delivery-order cross-reference at `Packages/IFCAP/Routines/PRCHPAT.m:80`. Option 10270's node 15 at `Packages/Kernel/Globals/19+OPTION.zwr:81151` kills the same variable, so the flag does not survive the session. — VERIFIED

The option-to-entry-point binding is not confined to the IFCAP package's own options: `blueprint/understand/data/options.csv` holds 1,035 option rows, and 216 of them enter a `PRCH` routine, 118 a `PRCP` routine and 66 a `PRCS` routine — counts of the `entry_routine` column's first four characters, which is why an option can reach a namespace whose package does not own the menu. — VERIFIED

## 4 FileMan and Kernel call patterns

The IFCAP routines delegate their data access and their device, date, queue and screen handling to FileMan and Kernel routines rather than to their own code. The table states each pattern's job, the number of IFCAP routines that reference it, its occurrence count, and one line of the source that shows it.

| Pattern | What it does for the caller | IFCAP routines | Occurrences | Live citation | Tag |
|---|---|---|---|---|---|
| `^DIC` | FileMan lookup: prompts for and resolves a file entry | `597` | `1,166` | `Packages/IFCAP/Routines/PRC0B.m:22` | VERIFIED |
| `^DIE`, `FILE^DIE`, `UPDATE^DIE` | FileMan file update: writes a record from a `DR` string or an array | `319` | `826` | `Packages/IFCAP/Routines/PRC0B.m:45` calls `^DIE`; `Packages/IFCAP/Routines/PRCOESE.m:224` calls `UPDATE^DIE` | VERIFIED |
| `^%DT` | date input: validates a date and returns its FileMan internal form | `300` | `580` | `Packages/IFCAP/Routines/PRC0A.m:20` | VERIFIED |
| `^%ZIS` and `^%ZIS*` | device open: selects the device and opens it for output | `227` | `631` | `Packages/IFCAP/Routines/PRC7A.m:13` | VERIFIED |
| `^DIP*`, of which `EN1^DIP` | print or sort template: runs a FileMan print with a stored sort and format | `85` routines, `77` of them through `EN1^DIP` | `123`, `107` through `EN1^DIP` | `Packages/IFCAP/Routines/PRCPRDIN.m:8` | VERIFIED |
| `^%ZTLOAD` and `^%ZTSK` | TaskMan: queue a task, or read the task header of the running job | `222` | `305` | `Packages/IFCAP/Routines/PRC0B2.m:26` | VERIFIED |
| `^VALM*` | List Manager: build and drive a screen of selectable entries | `54` | `182` | `Packages/IFCAP/Routines/PRCOER.m:22` | VERIFIED |
| `^DDS*` and `^DDST` | ScreenMan: drive a form, or read a form's field value | `7` | `59` | `Packages/IFCAP/Routines/PRCHQ1.m:32` | VERIFIED |
| `^XWB*` | RPC: enter the remote-procedure broker from M | 0 | 0 | none: no IFCAP routine references `^XWB` | VERIFIED |
| `^HL*` | HL7: build, send or receive a health-level-seven message | `26` | `318` | `Packages/IFCAP/Routines/PRCHAAC1.m:11` | VERIFIED |
| `^(XWB\|XOB\|XUP\|XUS\|XQAL)` | any routine whose name starts with one of these broker or VistALink prefixes | `45` | `116` | `Packages/IFCAP/Routines/PRC153P.m:129` | VERIFIED |

Three routines carry the weight the plan's tier classification places on them, and each is verified line by line. `Packages/IFCAP/Routines/PRCPRDIN.m:8` sets the print's `DIC`, `FLDS` and `DIS(0)` variables and then calls `D EN1^DIP`, so the Due-In report prints through a stored FileMan template. `Packages/IFCAP/Routines/PRCPREME.m:7` does the same for the Emergency Stock report, setting `FLDS="[PRCP REPORT:EMERGENCY]"` and calling `D EN1^DIP`. `Packages/IFCAP/Routines/PRCPRSSR.m:17` reads today's date with `D NOW^%DTC`, converts it with `DD^%DT` and prompts for a month and year with `D ^%DT`, and `Packages/IFCAP/Routines/PRCPRSSR.m:30` opens the TaskMan variables `ZTDESC`, `ZTRTN` and `ZTSAVE` for a queued run. A template, a date prompt and a queue are exactly the facilities a standard-library-only Rust port does not have, which is why those three routines are the evidence behind the second tier. — VERIFIED

The `^XWB` row's zero is a measurement, not an omission: `grep -l '\^XWB' Packages/IFCAP/Routines/*.m | wc -l` answers `0`, while the wider broker-and-VistALink pattern matches 45 routines because it also counts a routine merely naming `^XUPROD` or `^XUS` in a comment. The committed census agrees at whole-export scale: `notices.csv` row `N-13` counts 3,226 routines naming a broker or VistALink routine anywhere in `Packages/`. — VERIFIED

## 5 The Rust crate's modules

The crate `rust/ifcap-po-inquiry` is the migrated side of the one ported option. It declares an empty `[dependencies]` table at `rust/ifcap-po-inquiry/Cargo.toml:20`, so it builds from the standard library alone, offline and with `--locked`; its edition is `"2024"` and its `rust-version` is `"1.99.1"`, both at `rust/ifcap-po-inquiry/Cargo.toml:4`-`5`.

### 5.1 Source modules

| Module | Lines | Responsibility | Live line | Tag |
|---|---|---|---|---|
| `rust/ifcap-po-inquiry/src/lib.rs` | `21` | crate root: the lint attribute, the module list and the public re-exports | `rust/ifcap-po-inquiry/src/lib.rs:9` carries `#![forbid(unsafe_code)]` | VERIFIED |
| `rust/ifcap-po-inquiry/src/store.rs` | `1,305` | the immutable ZWR store, and the one way a global is read | `rust/ifcap-po-inquiry/src/store.rs:176` declares `pub struct Store` | VERIFIED |
| `rust/ifcap-po-inquiry/src/mumps.rs` | `1,299` | the session model: `$X` and `$Y`, READ and WRITE, and the transcript's byte limit | `rust/ifcap-po-inquiry/src/mumps.rs:544` declares `SESSION_OUTPUT_LIMIT` | VERIFIED |
| `rust/ifcap-po-inquiry/src/inquiry.rs` | `4,238` | the `inquire` operation, the fixed session context and the returned output type | `rust/ifcap-po-inquiry/src/inquiry.rs:156` declares `pub fn inquire` | VERIFIED |
| `rust/ifcap-po-inquiry/src/golden.rs` | `4,803` | the only reader of a capture or a corpus case, failing closed on every integrity defect | `rust/ifcap-po-inquiry/src/golden.rs:1348` declares `pub fn load_case` | VERIFIED |
| `rust/ifcap-po-inquiry/src/corpus.rs` | `4,062` | the world-B model, the deterministic generator and the case classification, with no file I/O | `rust/ifcap-po-inquiry/src/corpus.rs:220` declares `pub struct Xorshift64` | VERIFIED |
| `rust/ifcap-po-inquiry/src/bridge.rs` | `6,459` | the loopback HTTP bridge that serves the front end and its session endpoints | `rust/ifcap-po-inquiry/src/bridge.rs:169` declares `pub fn serve` | VERIFIED |
| `rust/ifcap-po-inquiry/src/bin/bridge.rs` | `141` | the bridge binary's command line | `rust/ifcap-po-inquiry/src/bin/bridge.rs:44` declares `fn main` | VERIFIED |
| `rust/ifcap-po-inquiry/src/bin/corpus_gen.rs` | `358` | the corpus generator's command line: generate, write and check | `rust/ifcap-po-inquiry/src/bin/corpus_gen.rs:86` declares `fn main` | VERIFIED |

The public surface is five modules and two re-export lines: `bridge`, `corpus`, `golden`, `inquiry` and `store` are declared `pub` at `rust/ifcap-po-inquiry/src/lib.rs:13`, `:14`, `:15`, `:16` and `:18`, and `rust/ifcap-po-inquiry/src/lib.rs:20`-`21` re-export `InquiryError`, `InquiryOutput`, `STUB_CONTEXT`, `inquire`, `Store` and `StoreError`. `mumps` is declared by the private `mod mumps;` at `rust/ifcap-po-inquiry/src/lib.rs:17` and its items are at most `pub(crate)`, so it forms no part of the public API: a caller reaches the session model only through `inquire`. — VERIFIED

The session's identity is fixed rather than supplied: `rust/ifcap-po-inquiry/src/inquiry.rs:117` declares `STUB_CONTEXT` as the four values `DUZ`, `IOF`, `IOSL` and `STATION`, and `rust/ifcap-po-inquiry/src/inquiry.rs:122` closes the array. No caller passes an identity into a session, and the values are constants of the crate rather than inputs. — VERIFIED

### 5.2 Integration tests

| Test target | Lines | Tests declared | What it covers | Tag |
|---|---|---|---|---|
| `rust/ifcap-po-inquiry/tests/bridge.rs` | `1,842` | `20` | the loopback bridge: a Rust session answered with status 200 and stopped at the output limit, MUMPS replay answered 200 when recorded and 502 when not, the compare endpoint's match and mismatch answers, the 400 and 404 texts, the refusal of a foreign host and a cross-origin post, and the status report | VERIFIED |
| `rust/ifcap-po-inquiry/tests/corpus.rs` | `2,638` | `8` | the offline corpus gate: every case meeting its class, the profile and reference rules, the `C` values and miss strings, the variation minimums, the absence of paging by computation, the generator's determinism, the generator's `--check` exit status, and world B keeping world A | VERIFIED |
| `rust/ifcap-po-inquiry/tests/equivalence.rs` | `7,356` | `12` | the corpus reader's five verdicts, the report's own sections, the report writer `equivalence_report`, the CR cases' world independence, and the SHA-256 known answers | VERIFIED |

The counts above are the `#[test]` functions each file declares, read from the source; the library target's own count and the suite's total are the crate's record and not a run reported here. — INFERRED

The verdict vocabulary the comparison applies is five values, and each has a fixed meaning:

| Verdict | Constant and where it is declared | Meaning | Tag |
|---|---|---|---|
| `MATCH` | `rust/ifcap-po-inquiry/tests/equivalence.rs:621` | the recorded transcript equals the Rust transcript byte for byte | VERIFIED |
| `MISMATCH` | `rust/ifcap-po-inquiry/tests/equivalence.rs:622` | the transcripts differ, and the first differing line is reported | VERIFIED |
| `BOUNDARY` | `rust/ifcap-po-inquiry/tests/equivalence.rs:623` | the case halts at a branch the port does not implement, which is its expected outcome | VERIFIED |
| `QUARANTINED` | `rust/ifcap-po-inquiry/tests/equivalence.rs:624` | the case is reported with review work attached, and is not a pass | VERIFIED |
| `NOT COMPARED` | `rust/ifcap-po-inquiry/tests/equivalence.rs:93` | no usable recording, or an integrity check failed | VERIFIED |

`SPEC.md` fixes who writes the report the verdicts land in: the corpus verdicts of `tests/equivalence.rs` are written into `REPORT.md` part 3 by its single writer `equivalence_report`, at `rust/ifcap-po-inquiry/SPEC.md:1287`. A second writer would produce a second report, which is why the document records the single writer as a property of the module rather than a detail. — VERIFIED

## 6 What this document does not cover

This document stops at structure. The behaviour the routines implement — the business rules, their inputs and their outputs — is artifact 07's subject; the routine-to-routine and package-level dependency graph, including the global roots each routine reads and writes, is artifact 05's; the interfaces a caller outside VistA can use, with direction and callers, are artifact 06's; and the Rust crate's internal behaviour, its contracts and its evidence chain are recorded in its own `SPEC.md`, which this document cites rather than restates. Nothing here describes the target state, the migration order, the effort, the risk or the price: those belong to the plan artifacts, and the component inventory this document's first section frames is artifact 01's. What this file states is only what the code is organised as, at base commit `3c2d7157`, with a citation for each statement.

