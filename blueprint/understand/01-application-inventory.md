# 01 Application inventory (P1-01)

This document inventories the two systems that stand at base commit `3c2d71573`: the VistA file-based MUMPS export under `Packages/` and the standard-library-only Rust port crate `rust/ifcap-po-inquiry`. It records every package the registry declares, the components of both systems with the seam each one owns, and the two runtime versions the migrated code and its recordings depend on. It is carried over rather than continued — no earlier Understand run produced it, so its carry-over reason is "No Understand run: written in this run" — and it does not assess behaviour, dependency edges, interfaces, security or any target state.

## Purpose and scope

Artifact 01 is the inventory of record of the Step 2 set: later artifacts cite the counts and component lists written here rather than measuring them again. Its unit of account is the package as `Packages.csv` registers it, plus the crate's own modules, and its evidence is the checkout read at base commit `3c2d71573` — 39,621 routines in 175 `Routines/` folders, 3,155 `.zwr` global exports, 205 registered packages in 177 directories, and a crate of nine source files.

Three statements describe what the numbers here are. Every repository total in "Repository totals" is measured in this run by the command printed beside it, so a reader repeats it and gets the same value. Every per-package figure is copied from `data/packages.csv`, the CSV that `measure_inventory.py` wrote in the same batch, and is never recomputed here, so a second reading cannot produce a second answer. Every remaining statement is either cited to a path and line in the checkout or tagged `INFERRED` together with the evidence the inference rests on.

This inventory does not cover behaviour (artifacts 04 and 07), routine-to-routine dependencies (artifact 05), interfaces (artifact 06) or security findings (artifact 08), and it describes no target state; "Scope boundaries of this inventory" states that boundary once more for the reader who arrives at the end of the file.

## Sources read

Every source in this table was read directly in the checkout; none is quoted second-hand. The four `blitzy/documentation/Project Guide - ….md` files are the one family read selectively: `Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md` carries both the 209-test composition this document attributes in "Verification surface" and the VEHU image tag, `Project Guide - 9dacbb0d-90ca-4191-95da-8021b1d2c3d1.md` carries the 209-test record and no image tag, `Project Guide - d3cd5e06-5ae1-42c7-8b11-7bb911fc681f.md` carries the image tag and no 209-test record, and `Project Guide - cba44d3a-fb41-4a16-9c11-e135b780df6e.md` carries neither.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| Package registry | `Packages.csv` | read directly: line 1 header, the IFCAP group at lines 971-974, the line count | the registry's seven columns, the IFCAP group's cells, the registered-package total | VERIFIED |
| The VistA export | `Packages/` | read directly: directory walks, `wc -l` over routine files and `ls` over export files | every repository total, the 177-directory count, the two directories without a `Routines/` folder | VERIFIED |
| Package inventory CSV | `blueprint/understand/data/packages.csv` | read directly: all 247 lines | every per-package figure in "Package inventory" | VERIFIED |
| Notice census CSV | `blueprint/understand/data/notices.csv` | read directly: rows N-01 to N-13 | the 8,084 line-3 notice count and the 8,117 whole-file count | VERIFIED |
| Crate manifest | `rust/ifcap-po-inquiry/Cargo.toml` | read directly: all 20 lines | crate name, version, edition, `rust-version`, the empty `[dependencies]` table, the `bridge` binary target | VERIFIED |
| Toolchain pin | `rust/ifcap-po-inquiry/rust-toolchain.toml` | read directly: both lines | the pinned channel `1.99.1` | VERIFIED |
| Crate public surface | `rust/ifcap-po-inquiry/src/lib.rs` | read directly: all 21 lines | `#![forbid(unsafe_code)]` at line 9, the module list and re-exports at lines 13-21, the private `mumps` module at lines 11-12 | VERIFIED |
| Recorded session context | `rust/ifcap-po-inquiry/src/inquiry.rs:117-122` | read directly | `STUB_CONTEXT` and its four values | VERIFIED |
| Five golden captures | `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01` to `GC-05`, seven files each, `meta.txt` lines 1-8 | read directly | image digest, snapshot id, source revision, recorded context | VERIFIED |
| Corpus recording | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/meta.txt` lines 1-5 | read directly | the corpus image digest, its own snapshot id and start command | VERIFIED |
| Corpus manifest | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` | read directly: header and 231 data rows | the case count and the class census | VERIFIED |
| Source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly at `rust/ifcap-po-inquiry/SPEC.md:9-16`, `rust/ifcap-po-inquiry/SPEC.md:1281-1306` and `rust/ifcap-po-inquiry/SPEC.md:4084-4098` | image digest and snapshot, world A, the acceptance record | VERIFIED |
| Parity report | `rust/ifcap-po-inquiry/REPORT.md:2146` | read directly | the `MATCHED` line | VERIFIED |
| Project Guides | `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md:195`, `blitzy/documentation/Project Guide - 9dacbb0d-90ca-4191-95da-8021b1d2c3d1.md:338` and `blitzy/documentation/Project Guide - d3cd5e06-5ae1-42c7-8b11-7bb911fc681f.md:53` | read directly at those lines | the 209-test composition, the `worldvista/vehu:202609` tag | VERIFIED |

## How produced

The inventory rests on one measurement batch, run once. Four scripts under `blueprint/tools/understand/` — `measure_inventory.py`, `measure_options.py`, `measure_callgraph.py` and `measure_notices.py` — were each invoked once with the repository root as their only argument, and each wrote its CSV under `blueprint/understand/data/`; those CSVs are committed beside the scripts. The scripts read `Packages/`, `Packages.csv` and the `.zwr` exports read-only and write nothing outside `blueprint/`; nothing in the batch writes an M global, and no Docker command and no recording script ran.

| Script | Dimension it owns | Output committed beside it | Tag |
|---|---|---|---|
| `measure_inventory.py` | per-package inventory and repository totals | `blueprint/understand/data/packages.csv`, 247 lines: header, 206 `PACKAGE`, 30 `DISCREPANCY`, 10 `TOTAL` | VERIFIED |
| `measure_options.py` | IFCAP menu-option census | `blueprint/understand/data/options.csv` | VERIFIED |
| `measure_callgraph.py` | routine call edges and option closures | `blueprint/understand/data/call-edges.csv`, `blueprint/understand/data/closures.csv` | VERIFIED |
| `measure_notices.py` | notice and hard-MUMPS pattern census | `blueprint/understand/data/notices.csv` | VERIFIED |

This artifact summarizes `data/packages.csv` and does not re-measure it. The 206 `PACKAGE` rows of that file are copied into "Package inventory" cell for cell, its 30 `DISCREPANCY` rows and 10 `TOTAL` rows are summarized where that section cites them, and the only figures recomputed in this document are the nine repository totals of "Repository totals" plus the two IFCAP shares derived from them, which the document checker recounts. The other two scripts feed artifacts 04, 05 and 08 and contribute nothing here beyond the notice census.

## Assumptions

- The export under `Packages/` is the whole of the M source in the checkout: `find . -name '*.m' -not -path './Packages/*' -not -path './.git/*'` returns nothing, so no routine lives outside a package directory. — VERIFIED
- `Packages.csv` is the only cross-package index in the checkout: it is the only `.csv` at the repository root (`ls *.csv`). — VERIFIED
- A package's routine count and lines of M are the `.m` files directly under its `Routines/` folder and the `\n` bytes of those files; the rule reproduces `cat Packages/IFCAP/Routines/*.m | wc -l` = 118,645. — VERIFIED
- The crate's source surface is the nine files under `src/`: seven library modules and two binaries. — VERIFIED
- A registry row with `on_disk=no` is a package the registry declares whose directory this export does not carry, not a package at a known path with zero routines; `data/packages.csv` states it as `registered directory absent on disk`. — VERIFIED
- The two capture sets' snapshot ids differ because two different container snapshots of the same image were frozen: line 7 of `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/meta.txt` records the throwaway container "frozen as vehu-snap:gc-base", and `rust/ifcap-po-inquiry/SPEC.md:1289` records each corpus restore from `vehu-snap:corpus-base`, while line 1 of each of the six recordings' `meta.txt` carries the same image digest. — INFERRED
- The 209-test figure attributed in "Verification surface" is a figure of the crate's own record, not a run made while writing this file. — INFERRED
- Nothing in the checkout records a YottaDB release string, so this inventory treats the release behind the recording image as unknown rather than inferring one; the gap is `DG-04`, which carries the restore step that would name the release. — VERIFIED

## Open questions

- Which YottaDB release the recording image carries. No release string exists in the repository, and no Docker command runs in this project's evidence chain, so the release is named in no row of this file; it is `DG-04`'s question, and the `YottaDB release` row of the recording-runtime table below records it `NOT VERIFIED` for the same reason. — NOT VERIFIED
- Which VistA patch level the image corresponds to, beyond the source revision `dd3fd0f3124c8178657d9fff4173c324da30f7ae` that `meta.txt` records on line 2 of each of the five capture recordings and on line 3 of the corpus recording. The checkout carries the revision and no statement of the patch level it corresponds to. — NOT VERIFIED
- Which package the on-disk directory `Uncategorized` belongs to. It holds 702 routines, 40,926 lines of M and 36 global exports, and no row of `Packages.csv` names a package for it, so the registry leaves its ownership open. — VERIFIED
- Why the crate's acceptance record states 191 passed where the Project Guides and the request's baseline statement give 209. The two figures describe runs at different commits, and neither run happened while writing this file. — INFERRED
- Which globals IFCAP owns. The `Globals` cell of every IFCAP registry row is empty, so the registry names none, and the 144 exports counted on disk are the only record this inventory holds. — VERIFIED

## Repository totals

Each row is measured by the command printed in it, run at base commit `3c2d71573` on a clean tree, and each agrees with the corresponding `TOTAL` row of `data/packages.csv`.

| Measure | Value | Command | Tag |
|---|---|---|---|
| `.m` routines under a `Routines/` folder | 39,621 | `find Packages -path '*/Routines/*.m' \| wc -l` | VERIFIED |
| `Routines/` folders | 175 | `find Packages -type d -name Routines \| wc -l` | VERIFIED |
| Lines of M | 4,192,997 | `find Packages -path '*/Routines/*.m' -print0 \| xargs -0 cat \| wc -l` | VERIFIED |
| `.zwr` global exports | 3,155 | `find Packages -path '*/Globals/*.zwr' \| wc -l` | VERIFIED |
| Registered packages: `Packages.csv` rows with a `Package Name` | 205 | `awk -F, 'NR>1 && $1!=""' Packages.csv \| wc -l` | VERIFIED |
| Top-level `Packages/` directories | 177 | `find Packages -maxdepth 1 -mindepth 1 -type d \| wc -l` | VERIFIED |
| IFCAP routines | 1,640 | `ls Packages/IFCAP/Routines/*.m \| wc -l` | VERIFIED |
| IFCAP lines of M | 118,645 | `cat Packages/IFCAP/Routines/*.m \| wc -l` | VERIFIED |
| IFCAP global exports | 144 | `ls Packages/IFCAP/Globals \| wc -l` | VERIFIED |
| IFCAP share of the routine count | 4.14% | derivation: 1,640 / 39,621 = 0.041392 = 4.14%, from the IFCAP-routines and routines rows above | VERIFIED |
| IFCAP share of the lines of M | 2.83% | derivation: 118,645 / 4,192,997 = 0.028295 = 2.83%, from the IFCAP-lines and lines rows above | VERIFIED |

The 4.14% routine share is the figure the request describes as "about 4.1%": IFCAP is 1,640 of the export's 39,621 routines. Its share of the lines of M is smaller, 2.83%, because IFCAP routines are on average shorter than the export's.

**Why 205 registered packages and 177 directories are both right.** `Packages.csv` registers 205 package names in 205 directory names. Twenty-nine of those directory names are absent from this export — `data/packages.csv` carries them as `registration=REGISTERED, on_disk=no` — and one on-disk directory, `Uncategorized`, is named by no registry row, which `data/packages.csv` carries as `registration=UNREGISTERED`. The directories on disk are therefore 205 − 29 + 1 = 177, of which 175 hold a `Routines/` folder. — VERIFIED

The 29 registered directories the export does not carry are `Bed Management Solutions`, `Clinical Workstation`, `Communications Service Library`, `Community Viewer`, `CPRS Plugins`, `Direct Secure Messaging`, `DSS vxVistA Enhancement`, `Fee Basis Claims System`, `FileMan Delphi Components`, `Health Data Repository`, `Integrated Home Telehealth`, `MCCR National Database - Field`, `Medication Order Check Healthcare Application`, `National Utilization Management Integration`, `Occupational Health Record-Keeping System`, `ODS-MAS`, `Patch Module`, `Patient-Centered Management Module`, `Pharmacy Enterprise Customization System`, `Pharmacy Product System - National`, `Sea Island Systems Registration`, `TBI - Traumatic Brain Injury`, `Temporary Globals`, `Veterans Authorization and Preferences`, `Veterans Health Identification Card`, `VISN 20`, `VistA Package Sizing Utility`, `Voluntary Service System` and `Wireless Medication Administration`. Each carries zero routines, zero lines of M and zero global exports in every count of this document. — VERIFIED

The two on-disk directories with no `Routines/` folder are `Altoona VA`, which holds only `Packages/Altoona VA/Globals/ABS.zwr`, and `VA-DOD Sharing`, which holds only `Packages/VA-DOD Sharing/Globals/25002.1+FEDERAL GRADES-RANKS.zwr`. Both carry zero routines, zero lines of M and one global export in `data/packages.csv`. The 702 routines, 40,926 lines of M and 36 global exports under `Packages/Uncategorized/` are inside the 39,621 routine total and inside the 4,192,997 line total. — VERIFIED

### The line-3 directive notice census

The notice census is `data/notices.csv`, written by `measure_notices.py`; this document cites it and does not re-grep for a count of its own.

| ID | Census | Files matched | Lines matched | Tag |
|---|---|---|---|---|
| N-01 | routines scanned: every `Packages/*/Routines/*.m` file, sorted by path | 39,621 | 4,192,997 | VERIFIED |
| N-02 | line-3 VA directive notice: line index 2 of the routine holds the directive phrase | 8,084 | 8,084 | VERIFIED |
| N-03 | the same phrase on any line of the file | 8,117 | 8,122 | VERIFIED |
| N-04 | routines whose third line does not carry the notice | 31,537 | 31,537 | VERIFIED |

One correction follows from that census. An earlier figure of 5,860 for the line-3 notice count, carried in the request that commissioned this set, is superseded by N-02's measured 8,084 — the earlier figure is `NOT VERIFIED`, since no committed output reproduces it, and the measured values of N-02 and N-03 are the ones every artifact of this set uses. N-02 and N-03 differ because a routine that carries the phrase below line 3 counts in N-03 and not in N-02, and a routine that carries it twice adds two lines to N-03's line count.

## Package inventory

`data/packages.csv` is the source of every figure in the table below: [data/packages.csv](data/packages.csv), written by `blueprint/tools/understand/measure_inventory.py`. The table copies its `PACKAGE` rows cell for cell in the CSV's own order, which sorts by directory name case-insensitively, and its row count equals the CSV's 206 `PACKAGE` rows: the 205 packages the registry declares, each with `registration=REGISTERED`, followed by the position of the one on-disk directory the registry does not name, carried as `registration=UNREGISTERED`. The `Globals` column lists the global names the registry row declares, so an empty cell means the registry records no global there. `Routines` and `Lines of M` count the package's `Routines/*.m` files; `Globals on disk` counts its `Globals/*.zwr` exports.

| # | Package Name | Directory Name | Registration | Prefixes | File Numbers | Globals | VDL ID | Routines | Lines of M | Globals on disk | Tag |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | A1BF RESPONSE TIME | A1BF Response Time | REGISTERED | A1BF |  |  |  | 26 | 1235 | 0 | VERIFIED |
| 2 | A4AR REGISTRATION | A4AR Registration | REGISTERED | A4AR |  |  |  | 18 | 1076 | 0 | VERIFIED |
| 3 | ACCOUNTS RECEIVABLE | Accounts Receivable | REGISTERED | PRCA;PRY;RC | 340;340.5;340.501;340.7;341;341.1;342;342.1;342.2;342.3;343;344;344.1;344.2;344.3;344.31;344.4;344.49;344.5;344.6;344.61;344.62;344.7;344.71;344.72;344.73;344.74;344.81;344.82;344.9;344.91;345;345.1;346;347;347.1;347.3;347.4;348;348.1;348.2;348.4;348.5;348.6;348.7;349;349.1;349.2;349.3;349.4;349.7;349.8;349.9;430;430.2;430.3;430.5;430.6;430.7;430.8;433;433.001;436.1 |  | 29 | 789 | 104356 | 65 | VERIFIED |
| 4 | ADVANCED MEDICATION PLATFORM | Advanced Medication Platform | REGISTERED | PREA |  |  | 237 | 2 | 302 | 0 | VERIFIED |
| 5 | ADVERSE REACTION TRACKING | Adverse Reaction Tracking | REGISTERED | GMA;GMRA | 120.8;120.82;120.83;120.84;120.85;120.86;120.87;120.88 |  | 57 | 171 | 12366 | 8 | VERIFIED |
| 6 | ALBANY OIFO | Albany OIFO | REGISTERED | !A1AE;!A1AX;!A1B2;!A1BF;!A1BM;!A1VS;A1 |  |  |  | 85 | 3711 | 0 | VERIFIED |
| 7 | ALTOONA VA | Altoona VA | REGISTERED | ABS |  |  |  | 0 | 0 | 1 | VERIFIED |
| 8 | ASISTS | Asists | REGISTERED | OOPS | 2260;2261;2261.1;2261.2;2261.21;2261.22;2261.24;2261.3;2261.4;2261.5;2261.6;2261.7;2261.8;2261.9;2262;2262.1;2262.2;2262.3;2262.4;2262.5;2262.6;2262.7;2262.8;2263;2263.1;2263.2;2263.3;2263.5;2263.6;2263.7;2263.8;2264 |  | 56 | 89 | 10397 | 32 | VERIFIED |
| 9 | AUTHORIZATION/SUBSCRIPTION | Authorization Subscription | REGISTERED | USR | 8930;8930.1;8930.2;8930.3;8930.4;8930.6;8930.8 |  | 58 | 36 | 2199 | 7 | VERIFIED |
| 10 | AUTO REPLENISHMENT/WARD STOCK | Auto Replenishment Ward Stock | REGISTERED | PSGW | 58.1;58.16;58.17;58.19;58.2;58.3;58.4;58.41;58.42;58.5;58.6;58.601;58.63;58.64;58.7;58.71;58.72;59.4 | PSI | 83 | 105 | 3560 | 19 | VERIFIED |
| 11 | AUTOMATED INFO COLLECTION SYS | Automated Information Collection System | REGISTERED | IBD | 357;357.08;357.09;357.1;357.2;357.3;357.4;357.5;357.6;357.69;357.7;357.8;357.91;357.92;357.93;357.94;357.95;357.96;357.97;357.98;357.99;358;358.1;358.2;358.3;358.4;358.5;358.6;358.7;358.8;358.91;358.93;358.94;358.98;358.99;359;359.1;359.2;359.3;359.94 |  | 30 | 3147 | 410451 | 41 | VERIFIED |
| 12 | AUTOMATED LAB INSTRUMENTS | Automated Lab Instruments | REGISTERED | LA | 61.39;62.48;62.485;62.487;62.49;62.8;62.85;62.9;62.91;62.92;62.93 |  | 71 | 396 | 38526 | 16 | VERIFIED |
| 13 | AUTOMATED MED INFO EXCHANGE | Automated Medical Information Exchange | REGISTERED | DVBA;DVBC | 396;396.1;396.15;396.17;396.18;396.195;396.2;396.21;396.25;396.27;396.3;396.33;396.4;396.45;396.5;396.55;396.6;396.7;396.9;396.918;396.94;396.95;396.999;396.9991;396.9992 |  | 31 | 1011 | 92808 | 25 | VERIFIED |
| 14 | BAR CODE MED ADMIN | Barcode Medication Administration | REGISTERED | ALPB;PSB | 53.66;53.68;53.69;53.7;53.71;53.77;53.78;53.79 |  | 84 | 132 | 20593 | 9 | VERIFIED |
| 15 | BED MANAGEMENT SOLUTIONS | Bed Management Solutions | REGISTERED | WEBB |  |  |  | 0 | 0 | 0 | VERIFIED |
| 16 | BENEFICIARY TRAVEL | Beneficiary Travel | REGISTERED | DGBT | 392;392.1;392.2;392.3;392.31;392.4;392.41;392.42;392.43;392.5;392.51;392.6;392.7;392.8;392.9 |  | 123 | 67 | 6920 | 15 | VERIFIED |
| 17 | BIRMINGHAM CIOFO | Birmingham CIOFO | REGISTERED | A3 |  |  |  | 20 | 624 | 0 | VERIFIED |
| 18 | CAPACITY MANAGEMENT | Capacity Management | REGISTERED | A1B5;KMP | 8971.1;8969;8969.02;8969.03;8970.1;8972.1;8972.3;8973;8973.1;8973.2;8973.3 | KMPTMP | 129 | 111 | 16234 | 10 | VERIFIED |
| 19 | CARE MANAGEMENT | Care Management | REGISTERED | ORRC | 102.21;102.3;102.4 |  | 138 | 3 | 254 | 3 | VERIFIED |
| 20 | CLINICAL CASE REGISTRIES | Clinical Case Registries | REGISTERED | IMR;ROR | 798;798.1;798.2;798.3;798.4;798.5;798.6;798.7;798.8;798.9;799.1;799.2;799.31;799.33;799.34;799.4;799.49;799.51;799.53;799.6 |  | 126 | 247 | 46386 | 20 | VERIFIED |
| 21 | CLINICAL INFO RESOURCE NETWORK | Clinical Information Resource Network | REGISTERED | !RGED;!RGUT;!RGWB;MRF;RG | 990.8;991.1;991.11;991.8;995;995.1;995.2 |  | 16 | 125 | 11076 | 9 | VERIFIED |
| 22 | CLINICAL MONITORING SYSTEM | Clinical Monitoring System | REGISTERED | QAM | 743;743.1;743.2;743.3;743.4;743.5;743.6;743.91;743.92 |  | 32 | 79 | 3264 | 9 | VERIFIED |
| 23 | CLINICAL PROCEDURES | Clinical Procedures | REGISTERED | MD | 702;702.001;702.01;702.09;703.1;703.9;704.001;704.002;704.004;704.005;704.006;704.007;704.008;704.101;704.102;704.103;704.104;704.105;704.106;704.107;704.108;704.109;704.111;704.1111;704.1112;704.112;704.1121;704.1122;704.1123;704.113;704.1131;704.115;704.116;704.1161;704.117;704.118;704.119;704.121;704.1211;704.1212;704.201;704.202;704.209 |  | 139 | 142 | 15216 | 43 | VERIFIED |
| 24 | CLINICAL REMINDERS | Clinical Reminders | REGISTERED | PXRM | 800;801.41;801.42;801.43;801.45;801.46;801.47;801.48;801.5;801.55;801.9;801.95;802.1;802.2;802.3;802.4;809;810.1;810.2;810.3;810.4;810.5;810.7;810.8;810.9;811.2;811.3;811.4;811.5;811.6;811.7;811.8;811.9 |  | 60 | 523 | 75737 | 33 | VERIFIED |
| 25 | CLINICAL WORKSTATION | Clinical Workstation | REGISTERED | !CWMA;CW |  |  |  | 0 | 0 | 0 | VERIFIED |
| 26 | CMOP | CMOP | REGISTERED | PSX | 550;550.1;550.2;552;552.1;552.2;552.3;552.4;552.5;553;553.1;554;555 |  | 85 | 143 | 11307 | 3 | VERIFIED |
| 27 | COMMUNICATIONS SERVICE LIBRARY | Communications Service Library | REGISTERED | CSL |  |  |  | 0 | 0 | 0 | VERIFIED |
| 28 | COMMUNITY VIEWER | Community Viewer | REGISTERED | WEBE |  |  |  | 0 | 0 | 0 | VERIFIED |
| 29 | CONSULT/REQUEST TRACKING | Consult Request Tracking | REGISTERED | GMRC;GMRS;GMRT | 123;123.033;123.1;123.3;123.5;123.6;123.7;123.9 |  | 62 | 227 | 26770 | 8 | VERIFIED |
| 30 | CONTROLLED SUBSTANCES | Controlled Substances | REGISTERED | PSD | 58.82;58.83;58.85;58.86;58.87;58.88;58.89 |  | 86 | 299 | 15553 | 8 | VERIFIED |
| 31 | CORBA SERVICES | CORBA Services | REGISTERED | OMG |  |  |  | 2 | 805 | 0 | VERIFIED |
| 32 | CPRS PLUGINS | CPRS Plugins | REGISTERED | ORRJ |  |  |  | 0 | 0 | 0 | VERIFIED |
| 33 | CPT/HCPCS CODES | CPT HCPCS Codes | REGISTERED | DGYA;ICPT | 81;81.1;81.2;81.3 |  | 33 | 55 | 10243 | 2 | VERIFIED |
| 34 | CREDENTIALS TRACKING | Credentials Tracking | REGISTERED | QAR |  |  |  | 2 | 25 | 0 | VERIFIED |
| 35 | CW GUIMAIL | CW GUIMAIL | REGISTERED | CWMA |  |  |  | 16 | 1351 | 0 | VERIFIED |
| 36 | DENTAL | Dental | REGISTERED | DENB;DENC;DENT | 220;220.1;220.2;220.3;220.4;220.5;220.51;220.52;220.6;221;222;223;224;225;226;227;228;228.1;228.25;228.2;228.3;228.42;228.4;228.5;228.6;228.7;228.8 |  | 66 | 147 | 12561 | 28 | VERIFIED |
| 37 | DIETETICS | Dietetics | REGISTERED | FH | 111;111.1;112;112.2;112.6;113;113.1;113.2;114;114.1;114.2;114.3;114.4;115;115.2;115.3;115.4;115.5;115.6;115.7;116;116.1;116.2;116.3;117;117.024;117.0241;117.0243;117.1;117.2;117.3;117.4;118;118.1;118.2;118.3;119;119.1;119.4;119.5;119.6;119.71;119.72;119.73;119.74;119.8;119.9 |  | 67 | 636 | 64678 | 48 | VERIFIED |
| 38 | DIRECT SECURE MESSAGING | Direct Secure Messaging | REGISTERED | WEBD |  |  |  | 0 | 0 | 0 | VERIFIED |
| 39 | DRG GROUPER | DRG Grouper | REGISTERED | !ICPT;IC;ICD | 80;80.1;80.2;80.3;80.4;80.5;80.6;80.7;80.8;80.9;82;82.1;82.11;82.12;82.13;83;83.1;83.11;83.2;83.3;83.5;83.51;83.6;83.61;83.7;83.71 |  | 36 | 508 | 66375 | 38 | VERIFIED |
| 40 | DRUG ACCOUNTABILITY | Drug Accountability | REGISTERED | PSA | 58.35;58.36;58.8;58.81;58.811;58.812;58.84 |  | 87 | 202 | 14807 | 7 | VERIFIED |
| 41 | DSS EXTRACTS | DSS Extracts | REGISTERED | ECX | 727;727.1;727.2;727.29;727.3;727.4;727.5;727.7;727.802;727.804;727.805;727.806;727.808;727.809;727.81;727.811;727.812;727.813;727.814;727.815;727.816;727.817;727.818;727.819;727.82;727.821;727.822;727.823;727.824;727.825;727.826;727.827;727.829;727.831;727.832;727.833;728;728.113;728.44;728.441;728.442;728.45;728.46;728.506;728.904;729 |  | 35 | 307 | 31301 | 37 | VERIFIED |
| 42 | DSS VXVISTA ENHANCEMENT | DSS vxVistA Enhancement | REGISTERED | VFD | 21602;21603;21603.1;21604;21605;21608.1;21610;21610.1;21610.2;21611;21612;21613;21613.1;21614;21614.1;21614.2;21615;21615.1;21619;21630.001;21630.01;21631;21640.01;21650;21651;21692;21692.1;21695;21699 |  |  | 0 | 0 | 0 | VERIFIED |
| 43 | E CLAIMS MGMT ENGINE | E Claims Management Engine | REGISTERED | BPS | 9002313.02;9002313.03;9002313.12;9002313.15;9002313.19;9002313.2;9002313.21;9002313.22;9002313.23;9002313.24;9002313.25;9002313.26;9002313.27;9002313.28;9002313.29;9002313.31;9002313.32;9002313.34;9002313.35;9002313.36;9002313.37;9002313.38;9002313.39;9002313.4;9002313.41;9002313.42;9002313.43;9002313.44;9002313.45;9002313.511;9002313.56;9002313.57;9002313.58;9002313.59;9002313.77;9002313.78;9002313.83;9002313.89;9002313.9;9002313.91;9002313.92;9002313.93;9002313.94;9002313.99 |  | 141 | 220 | 35964 | 44 | VERIFIED |
| 44 | EEO COMPLAINT TRACKING | EEO Complaint Tracking | REGISTERED | EEO | 785;785.1;785.2;785.5;786;787.5;789.5 |  |  | 29 | 1743 | 7 | VERIFIED |
| 45 | ELECTRONIC HEALTH MODERNIZATION | Electronic Health Modernization | REGISTERED | EHM | 1609;1609.1;1610 |  | 439 | 23 | 4526 | 3 | VERIFIED |
| 46 | ELECTRONIC SIGNATURE | Electronic Signature | REGISTERED | XOBE |  |  | 171 | 1 | 204 | 0 | VERIFIED |
| 47 | EMERGENCY DEPARTMENT INTEGRATION SOFTWARE | Emergency Department Integration Software | REGISTERED | EDP | 230;230.1;231.6;231.7;231.8;231.9;232.1;232.11;232.73;232.74;232.5;232.6;232.71;232.72;233.1;233.2;233.8;233.81;233.82;234 |  | 179 | 81 | 8533 | 20 | VERIFIED |
| 48 | ENGINEERING | Engineering | REGISTERED | EN | 6910;6910.1;6910.2;6910.3;6910.5;6910.9;6911;6912;6913;6914;6914.1;6914.2;6914.3;6914.4;6914.6;6914.7;6914.8;6914.9;6915.1;6915.11;6915.2;6915.3;6915.4;6915.5;6915.6;6915.9;6916;6916.2;6916.3;6917;6918;6918.1;6919;6919.1;6919.2;6920;6920.1;6920.5;6921;6922;6924;6924.1;6924.2;6924.3;6925;6925.2;6925.3;6926;6927;6928;6928.1;6928.2;6928.3;6929;6930;7335.7;7336.3;7336.6;7336.8;7336.9 | OFM | 37 | 419 | 29332 | 62 | VERIFIED |
| 49 | ENROLLMENT APPLICATION SYSTEM | Enrollment Application System | REGISTERED | EAS | 408.21;408.22;408.31;408.32;408.33;711;712;712.5;712.6;713;713.1;713.2;713.3;714.1;714.5 |  | 121 | 195 | 22863 | 15 | VERIFIED |
| 50 | ENTERPRISE HEALTH MANAGEMENT PLATFORM | Enterprise Health Management Platform | REGISTERED | HMP | 800000;800000.1;800000.11;800000.2;800000.21;800000.22;800001;800001.2;800001.5;800003 |  |  | 128 | 18191 | 10 | VERIFIED |
| 51 | ENTERPRISE SUPPORT SOLUTION | Enterprise Support Solution | REGISTERED | FSES | 163.99 |  |  | 2 | 405 | 1 | VERIFIED |
| 52 | ENTERPRISE TERMINOLOGY SERVICES | Enterprise Terminology Services | REGISTERED | ETS | 129.1;129.11;129.12;129.13;129.14;129.2;129.21;129.22;129.23;129.24 |  |  | 10 | 2070 | 23 | VERIFIED |
| 53 | EQUIPMENT/TURN-IN REQUIEST | Equipment Turn-In Request | REGISTERED | PRCN | 413;413.1;413.2;413.3;413.4;413.5;413.7 |  | 113 | 61 | 3260 | 7 | VERIFIED |
| 54 | EVENT CAPTURE | Event Capture | REGISTERED | !ECT;!ECX;EC | 720;720.1;720.2;720.3;720.4;720.5;721;722;723;724;725;726 |  | 39 | 353 | 39018 | 10 | VERIFIED |
| 55 | EVENT DRIVEN REPORTING | Event Driven Reporting | REGISTERED | EDR | 705 |  |  | 8 | 267 | 2 | VERIFIED |
| 56 | EXT REV TRACK | Ext Rev Track | REGISTERED | A1AX |  |  |  | 64 | 2470 | 0 | VERIFIED |
| 57 | FEE BASIS | Fee Basis | REGISTERED | FB | 161;161.2;161.21;161.22;161.23;161.25;161.26;161.27;161.3;161.35;161.4;161.43;161.45;161.5;161.6;161.7;161.8;161.81;161.82;161.83;161.9;161.91;161.92;161.93;161.94;161.95;161.96;161.99;162;162.1;162.2;162.3;162.4;162.5;162.6;162.7;162.8;162.91;162.92;162.93;162.94;162.95;162.96;162.97;162.98;162.99;163.5;163.7;163.85;163.98 |  | 40 | 469 | 42939 | 53 | VERIFIED |
| 58 | FEE BASIS CLAIMS SYSTEM | Fee Basis Claims System | REGISTERED | DSIF | 19655 |  |  | 0 | 0 | 0 | VERIFIED |
| 59 | FILEMAN DELPHI COMPONENTS | FileMan Delphi Components | REGISTERED | FMDC |  |  | 6 | 0 | 0 | 0 | VERIFIED |
| 60 | FOUNDATIONS | Foundations | REGISTERED | XOBU | 18.01 |  | 163 | 8 | 1155 | 1 | VERIFIED |
| 61 | FUNCTIONAL INDEPENDENCE | Functional Independence | REGISTERED | RMIM | 783;783.9 |  | 134 | 7 | 709 | 2 | VERIFIED |
| 62 | GEN. MED. REC. - GENERATOR | General Medical Record - Generator | REGISTERED | GMRG | 124.1;124.2;124.25;124.3 |  |  | 44 | 1847 | 4 | VERIFIED |
| 63 | GEN. MED. REC. - I/O | General Medical Record - IO | REGISTERED | GMRD;GMRY | 126;126.56;126.58;126.6;126.7;126.72;126.74;126.76;126.8;126.9;126.95 |  | 70 | 49 | 1956 | 11 | VERIFIED |
| 64 | GEN. MED. REC. - VITALS | General Medical Record - Vitals | REGISTERED | GMRV;GMV | 120.5;120.51;120.52;120.53;120.55;120.57 |  | 107 | 287 | 16700 | 6 | VERIFIED |
| 65 | GENERIC CODE SHEET | Generic Code Sheet | REGISTERED | GEC | 2100;2100.1;2101.1;2101.2;2101.3;2101.4;2101.5;2101.6;2101.7 |  | 7 | 50 | 2866 | 10 | VERIFIED |
| 66 | GRAPHICS | Graphics | REGISTERED | GR |  |  |  | 29 | 1390 | 0 | VERIFIED |
| 67 | HEALTH DATA & INFORMATICS | Health Data and Informatics | REGISTERED | HDI | 7115.1;7115.3;7115.5;7115.6;7118.11;7118.21;7118.22;7118.25;7118.27;7118.29 |  | 148 | 71 | 9438 | 10 | VERIFIED |
| 68 | HEALTH DATA REPOSITORY | Health Data Repository | REGISTERED | HDS |  |  |  | 0 | 0 | 0 | VERIFIED |
| 69 | HEALTH LEVEL SEVEN | Health Level Seven | REGISTERED | HL | 770;771;771.1;771.2;771.3;771.4;771.5;771.6;771.7;771.8;771.9;772;773;774;776;776.1;776.2;776.3;776.4;776.5;776.999;777;778;779.001;779.002;779.003;779.004;779.005;779.1;779.11;779.2;779.3;779.4;779.5;779.9;869.1;869.2;869.3;870 |  | 8 | 268 | 42259 | 43 | VERIFIED |
| 70 | HEALTH SUMMARY | Health Summary | REGISTERED | GMTS | 142;142.1;142.5;142.98;142.99 | GMT | 63 | 294 | 27226 | 6 | VERIFIED |
| 71 | HEALTHEVET DESKTOP | HealtheVet Desktop | REGISTERED | XHD |  |  | 138 | 13 | 1150 | 0 | VERIFIED |
| 72 | HINES OIFO | Hines OIFO | REGISTERED | !A4AR;A4 |  |  |  | 38 | 4231 | 0 | VERIFIED |
| 73 | HINQ | HINQ | REGISTERED | !DVBA;!DVBC;!DVBE;DVB | 31;395;395.1;395.2;395.3;395.4;395.5;395.7 |  | 41 | 136 | 11532 | 10 | VERIFIED |
| 74 | HOSPITAL BASED HOME CARE | Hospital Based Home Care | REGISTERED | HBH | 631;631.1;631.2;631.3;631.4;631.5;631.6;631.7;631.8;631.9;632;633;633.1;633.2;634;634.1;634.2;634.3;634.4;634.5;634.6;634.7 |  | 68 | 81 | 5501 | 23 | VERIFIED |
| 75 | HOUSTON VAMC | Houston VAMC | REGISTERED | AJJ;AJK | 580950.1;580950.2;580950.3;580950.4;580950.5;580950.6;580950.7;580950.8 |  |  | 23 | 1947 | 8 | VERIFIED |
| 76 | IFCAP | IFCAP | REGISTERED | !PRCA;!PRCN;PRC;PRX | 410;410.1;410.2;410.3;410.4;410.5;410.6;410.7;410.8;410.9;411;411.2;411.3;411.4;411.5;414.02;414.03;414.04;414.06;414.07;417;417.1;420;420.1;420.13;420.131;420.132;420.133;420.134;420.135;420.136;420.137;420.138;420.14;420.141;420.15;420.16;420.17;420.18;420.19;420.1999;420.2;420.3;420.4;420.5;420.51;420.52;420.53;420.54;420.55;420.6;420.7;420.8;420.9;420.92;420.96;420.97;420.98;420.99;420.9999;421;421.1;421.2;421.3;421.4;421.5;421.6;421.7;421.8;421.9;422;422.2;423;423.4;423.5;423.6;423.9;424;424.1;440;440.2;440.3;440.4;440.45;440.5;440.6;440.7;440.8;441;441.2;441.3;441.4;441.6;441.7;442;442.2;442.3;442.4;442.5;442.6;442.7;442.8;442.9;443;443.1;443.2;443.3;443.4;443.5;443.6;443.75;443.76;443.8;443.9;444;444.1;444.2;444.21;444.3;444.4;445;445.1;445.2;445.3;445.4;445.5;445.6;445.7;445.8;446;446.1;446.4;446.5;446.6;446.7;447;447.1 |  | 42 | 1640 | 118645 | 144 | VERIFIED |
| 77 | IMAGING | Imaging | REGISTERED | MAG;ZMAG | 2005;2005.001;2005.002;2005.003;2005.02;2005.021;2005.03;2005.1;2005.2;2005.4;2005.41;2005.42;2005.43;2005.6;2005.61;2005.62;2005.63;2005.632;2005.633;2005.6361;2005.6362;2005.6366;2005.64;2005.65;2005.66;2005.67;2005.71;2005.8;2005.81;2005.82;2005.83;2005.84;2005.85;2005.86;2005.87;2005.872;2005.88;2005.99;2006.03;2006.031;2006.033;2006.034;2006.035;2006.036;2006.04;2006.041;2006.1;2006.13;2006.15;2006.17;2006.171;2006.172;2006.18;2006.19;2006.5;2006.51;2006.511;2006.52;2006.53;2006.531;2006.532;2006.539;2006.54;2006.541;2006.542;2006.543;2006.55;2006.56;2006.563;2006.564;2006.5641;2006.565;2006.57;2006.571;2006.5711;2006.5712;2006.5713;2006.5714;2006.5715;2006.5719;2006.572;2006.573;2006.5732;2006.5733;2006.574;2006.575;2006.5751;2006.5752;2006.5757;2006.5758;2006.5759;2006.5761;2006.5762;2006.5763;2006.5764;2006.577;2006.58;2006.581;2006.582;2006.5821;2006.583;2006.5831;2006.5838;2006.5839;2006.584;2006.5841;2006.5842;2006.5843;2006.5849;2006.585;2006.586;2006.587;2006.588;2006.59;2006.5906;2006.596;2006.598;2006.599;2006.59935;2006.621;2006.623;2006.63;2006.631;2006.634;2006.65;2006.67;2006.671;2006.672;2006.68;2006.69;2006.8;2006.81;2006.82;2006.83;2006.911;2006.912;2006.913;2006.914;2006.915;2006.916;2006.917;2006.918;2006.9191;2006.9192;2006.9193;2006.921;2006.922;2006.923;2006.924;2006.925;2006.926;2006.927;2006.928;2006.93;2006.931;2006.941;2006.9412;2006.9413;2006.9414;2006.9421;2006.9422;2006.9423;2006.95;2006.96;2006.961 |  | 105 | 580 | 85908 | 167 | VERIFIED |
| 78 | INCIDENT REPORTING | Incident Reporting | REGISTERED | QAN | 742;742.1;742.13;742.14;742.4;742.5;742.6 |  | 43 | 4 | 136 | 0 | VERIFIED |
| 79 | INCOME VERIFICATION MATCH | Income Verification Match | REGISTERED | IVM | 301.5;301.6;301.61;301.62;301.63;301.7;301.9;301.91;301.92;301.93;301.94;408.34 |  | 44 | 197 | 22624 | 12 | VERIFIED |
| 80 | INCOMPLETE RECORDS TRACKING | Incomplete Records Tracking | REGISTERED | DGJ | 393;393.1;393.2;393.3;393.41 |  | 124 | 78 | 5029 | 5 | VERIFIED |
| 81 | INPATIENT MEDICATIONS | Inpatient Medications | REGISTERED | !PSGW;PSG;PSIV;PSJ | 50.2;50.3;50.35;50.8;51.15;53.1;53.2;53.3;53.4;53.41;53.42;53.43;53.44;53.45;53.46;53.47;53.5;53.55;57.1;57.5;57.6;57.7;57.8;59.5;59.6 |  | 88 | 581 | 56410 | 25 | VERIFIED |
| 82 | INSURANCE CAPTURE BUFFER | Insurance Capture Buffer | REGISTERED | DSIV | 19621;19625.1;19625.2;19625.3;19625 |  |  | 41 | 5467 | 5 | VERIFIED |
| 83 | INTEGRATED BILLING | Integrated Billing | REGISTERED | !IBD;!IBQ;!PRQS;IB;PRQ | 36;350;350.1;350.2;350.21;350.3;350.4;350.41;350.5;350.6;350.7;350.71;350.8;350.9;351;351.1;351.2;351.3;351.5;351.51;351.52;351.53;351.6;351.61;351.62;351.67;351.7;351.701;351.71;351.73;351.81;351.82;351.83;351.9;351.91;352.1;352.2;352.3;352.4;352.5;353;353.1;353.2;353.3;353.4;353.5;354;354.1;354.2;354.3;354.4;354.5;354.6;354.7;354.71;354.75;355.1;355.12;355.13;355.2;355.3;355.31;355.32;355.33;355.34;355.35;355.351;355.36;355.4;355.5;355.6;355.7;355.8;355.81;355.82;355.9;355.91;355.92;355.93;355.95;355.96;355.97;355.98;355.99;356;356.001;356.002;356.003;356.004;356.005;356.006;356.007;356.008;356.009;356.01;356.011;356.012;356.013;356.014;356.015;356.016;356.017;356.018;356.019;356.02;356.021;356.022;356.023;356.1;356.11;356.19;356.2;356.21;356.22;356.25;356.26;356.3;356.399;356.4;356.5;356.6;356.7;356.8;356.85;356.9;356.91;356.93;356.94;360;361;361.1;361.2;361.3;361.4;362.1;362.3;362.4;362.5;363;363.1;363.2;363.21;363.3;363.31;363.32;363.33;363.34;364;364.1;364.2;364.3;364.4;364.5;364.6;364.7;364.8;364.9;364.91;364.92;364.99;364.991;365;365.011;365.012;365.013;365.014;365.015;365.016;365.017;365.018;365.021;365.022;365.023;365.024;365.025;365.026;365.027;365.028;365.029;365.031;365.032;365.033;365.034;365.035;365.036;365.037;365.038;365.039;365.041;365.042;365.043;365.044;365.045;365.046;365.1;365.11;365.12;365.13;365.14;365.15;365.18;365.19;365.2;365.3;366;366.01;366.02;366.03;366.1;366.2;366.11;366.12;366.13;366.14;366.15;366.16;366.17;367;367.1;367.11;368;368.001;368.002;372;373;375;399;399.1;399.2;399.3;399.4;399.5;399.6 |  | 45 | 2515 | 311431 | 230 | VERIFIED |
| 84 | INTEGRATED HOME TELEHEALTH | Integrated Home Telehealth | REGISTERED | WEBI |  |  | 154 | 0 | 0 | 0 | VERIFIED |
| 85 | INTEGRATED PATIENT FUNDS | Integrated Patient Fund | REGISTERED | !PRC;!PRCA;!PRQS;!PRX;!PRY;PFXI;PRPF | 470;470.1;470.2;470.3;470.4;470.5;470.6;470.9 |  | 46 | 46 | 2758 | 8 | VERIFIED |
| 86 | INTERIM MANAGEMENT SUPPORT | Interim Management Support | REGISTERED | ECT | 730;731;731.5;731.7 |  |  | 49 | 1305 | 4 | VERIFIED |
| 87 | JOINT LEGACY VIEWER | Joint Legacy Viewer | REGISTERED | JLV |  |  |  | 2 | 43 | 0 | VERIFIED |
| 88 | KERNEL | Kernel | REGISTERED | !XQAB;!XUCS;!XUR;!ZIN;!ZTED;%Z;A4A7;USC;XG;XIP;XLF;XNOA;XPD;XQ;XU;XVIR;ZI;ZOSF;ZOSV;ZT;ZU | 3.05;3.07;3.075;3.076;3.077;3.081;3.083;3.084;3.1;3.2;3.22;3.23;3.4;3.5;3.51;3.519;3.52;3.54;4;4.001;4.005;4.009;4.05;4.1;4.11;5;5.11;5.12;5.13;6.666;7;7.1;9.2;9.4;9.6;9.7;9.8;14.4;14.5;14.6;14.7;14.71;14.72;14.8;19;19.081;19.1;19.2;19.8;20;20.11;40.5;49;101;200;201;8932.1;8932.2;8933.1;8935.91;8980.2;8980.22;8989.2;8989.3;8991.5;8991.6;8991.7;8991.8;8991.9;8992;8992.1;8992.2;8992.3;8993;8993.1;8993.2;8994.5 | HOLIDAY | 10 | 940 | 91029 | 86 | VERIFIED |
| 89 | LAB SERVICE | Lab Service | REGISTERED | LR;LS | 60;61;61.1;61.2;61.3;61.38;61.4;61.5;61.6;62;62.05;62.06;62.07;62.1;62.2;62.3;62.4;62.47;62.5;62.55;62.6;63;63.9999;64;64.03;64.036;64.05;64.061;64.062;64.1;64.19999;64.2;64.21;64.22;64.3;64.5;64.6;64.7;64.81;64.9178;65;65.4;65.5;65.9;66;66.2;66.3;66.4;66.5;66.9;67;67.1;67.11;67.2;67.3;67.4;67.9;67.99999;68;68.2;68.4;69;69.1;69.2;69.4;69.5;69.51;69.6;69.71;69.73;69.86;69.87;69.9;69.91;95;95.11;95.3;95.31;95.4;6000;6001 |  | 71 | 1370 | 121593 | 84 | VERIFIED |
| 90 | LEXICON UTILITY | Lexicon Utility | REGISTERED | !GMPL;GMP;LEX | 757;757.001;757.01;757.011;757.014;757.018;757.02;757.03;757.033;757.04;757.041;757.05;757.06;757.07;757.071;757.1;757.11;757.12;757.13;757.14;757.2;757.21;757.3;757.31;757.32;757.33;757.4;757.41;757.5 |  | 76 | 545 | 84493 | 72 | VERIFIED |
| 91 | LIBRARY | Library | REGISTERED | LBR;LBRS | 680;680.1;680.2;680.3;680.4;680.5;680.6;680.7;680.8;680.9;681;681.1;682;682.1 |  | 47 | 1 | 84 | 1 | VERIFIED |
| 92 | LIGHTHOUSE | Lighthouse | REGISTERED | LHS |  |  | 240 | 1 | 38 | 0 | VERIFIED |
| 93 | LIST MANAGER | List Manager | REGISTERED | VALM | 409.61 |  | 14 | 48 | 3064 | 1 | VERIFIED |
| 94 | M XML PARSER | M XML Parser | REGISTERED | MXML |  |  | 137 | 6 | 998 | 0 | VERIFIED |
| 95 | MAILMAN | MailMan | REGISTERED | XM | 3.6;3.7;3.73;3.8;3.816;3.9;4.2;4.281;4.2995;4.2996;4.2997;4.2998;4.2999;4.3;4.4;4.5;4.501;4.6 |  | 15 | 253 | 26955 | 20 | VERIFIED |
| 96 | MASH UTILITIES | MASH Utilities | REGISTERED | %ut;ZZUT;ut |  |  |  | 13 | 2540 | 0 | VERIFIED |
| 97 | MASTER PATIENT INDEX VISTA | Master Patient Index VistA | REGISTERED | MPIF;MPIP | 984.1;984.5;984.8;984.9 |  | 16 | 72 | 8133 | 4 | VERIFIED |
| 98 | MCCR BACKBILLING | MCCR Backbilling | REGISTERED | A1BM |  |  |  | 2 | 92 | 0 | VERIFIED |
| 99 | MCCR NATIONAL DATABASE - FIELD | MCCR National Database - Field | REGISTERED | PRQS |  |  |  | 0 | 0 | 0 | VERIFIED |
| 100 | MEDICAL HEALTH ESCREENING | Medical Health E-Screening | REGISTERED | MHE |  |  |  | 1 | 48 | 0 | VERIFIED |
| 101 | MEDICATION ORDER CHECK HEALTHCARE APPLICATION | Medication Order Check Healthcare Application | REGISTERED | PREM |  |  | 201 | 0 | 0 | 0 | VERIFIED |
| 102 | MEDICINE | Medicine | REGISTERED | MC | 690;690.1;690.2;690.5;690.7;690.97;690.99;691;691.1;691.5;691.6;691.7;691.8;691.9;692;693;693.2;693.3;693.5;693.6;694;694.1;694.5;694.8;695;695.1;695.3;695.4;695.5;695.6;695.8;695.9;696;696.1;696.2;696.3;696.4;696.5;696.7;696.9;697;697.1;697.2;697.3;697.5;698;698.1;698.2;698.3;698.4;698.6;698.9;699;699.48;699.5;699.55;699.57;699.6;699.7;699.81;699.82;699.83;699.84;699.85;699.86;699.88;700;700.1;700.2;700.5;701 |  | 77 | 361 | 23652 | 72 | VERIFIED |
| 103 | MENTAL HEALTH | Mental Health | REGISTERED | RUCL;YI;YS;YT | 90;99;600.7;601;601.2;601.3;601.4;601.6;601.71;601.712;601.72;601.73;601.74;601.75;601.751;601.76;601.77;601.78;601.781;601.79;601.81;601.82;601.83;601.84;601.844;601.85;601.86;601.87;601.88;601.89;601.91;601.92;601.93;601.94;601.95;601.96;601.97;602;603.01;603.02;603.03;603.04;603.05;604;604.26;604.3;604.4;604.45;604.48;604.5;604.55;604.66;604.68;604.77;604.8;605;615;605.1;615.2;615.5;615.6;615.7;615.8;615.9;617;618;618.2;618.4;620;624;625;627;627.5;627.7;627.8;627.9;627.99;628 | MR;PTX | 78 | 646 | 56892 | 83 | VERIFIED |
| 104 | MRSA INITIATIVE REPORTS | Methicillin Resistant Staph Aurerus Initiative Reports | REGISTERED | MMRS | 104;104.1;104.2;104.3 |  | 189 | 16 | 3397 | 4 | VERIFIED |
| 105 | MICOM | Micom | REGISTERED | CUAA | 105;106;107.1;107.2;107.3;107;108 |  |  | 11 | 143 | 7 | VERIFIED |
| 106 | MOBILE MENTAL HEALTH PROGRAM | Mobile Mental Health Program | REGISTERED | MBAD |  |  | 78 | 1 | 33 | 0 | VERIFIED |
| 107 | MOBILE SCHEDULING APPLICATIONS SUITE | Mobile Scheduling Applications Suite | REGISTERED | MBAA |  |  | 220 | 29 | 4192 | 0 | VERIFIED |
| 108 | MY HEALTHEVET | My HealtheVet | REGISTERED | EVET;MHV | 2275;2275.3;2275.4;2276;2276.1;2276.3;2276.999 |  | 153 | 98 | 12001 | 7 | VERIFIED |
| 109 | NATIONAL DRUG FILE | National Drug File | REGISTERED | PSN | 50.6;50.605;50.60699;50.607;50.608;50.609;50.612;50.621;50.622;50.623;50.624;50.625;50.626;50.627;50.64;50.67;50.68;51.2;55.95;56;57.23 |  | 89 | 140 | 11795 | 33 | VERIFIED |
| 110 | NATIONAL HEALTH INFORMATION NETWORK | National Health Information Network | REGISTERED | NHIN |  |  | 195 | 20 | 2551 | 0 | VERIFIED |
| 111 | NATIONAL LABORATORY TEST | National Laboratory Test | REGISTERED | NLT |  |  | 119 | 4 | 174 | 0 | VERIFIED |
| 112 | NATIONAL ONLINE INFORMATION SHARING | National Online Information Sharing | REGISTERED | FSC | 7100;7100.1;7100.2;7100.3;7100.4;7100.5;7100.6;7100.7;7101;7101.1;7101.2;7101.3;7101.4;7102;7103;7103.1;7103.2;7103.3;7103.5;7104;7104.3;7105.1;7105.2;7105.3;7105.4;7105.5;7105.6;7105.7;7105.8;7105.9;7106.1;7106.2;7106.3;7106.4;7106.5;7106.6;7106.7;7106.8;7107.1;7107.2;7107.4;7107.5;7107.6;7107.7;7109 |  | 18 | 217 | 13616 | 0 | VERIFIED |
| 113 | NATIONAL UTILIZATION MANAGEMENT INTEGRATION | National Utilization Management Integration | REGISTERED | WEBN |  |  |  | 0 | 0 | 0 | VERIFIED |
| 114 | NATIONAL VISTA SUPPORT | National VistA Support | REGISTERED | NVS |  |  |  | 2 | 266 | 0 | VERIFIED |
| 115 | NDBI | NDBI | REGISTERED | A7R |  |  |  | 3 | 211 | 0 | VERIFIED |
| 116 | NETWORK HEALTH EXCHANGE | Network Health Exchange | REGISTERED | AFJX | 537000;537010;537015;537025 | AFJ | 79 | 19 | 1200 | 4 | VERIFIED |
| 117 | NEW MEXICO HCS | New Mexico HCS | REGISTERED | ABM |  |  |  | 1 | 23 | 0 | VERIFIED |
| 118 | NURSING SERVICE | Nursing Service | REGISTERED | NUR | 210;211.1;211.2;211.3;211.4;211.5;211.6;211.7;211.8;211.9;212.1;212.2;212.3;212.4;212.42;212.6;212.7;212.8;213.2;213.3;213.4;213.5;213.9;214;214.6;214.7;216.8;217;217.1;217.2;217.3;219.7 |  | 80 | 922 | 76940 | 33 | VERIFIED |
| 119 | OCCUPATIONAL HEALTH RECORD-KEEPING SYSTEM | Occupational Health Record-Keeping System | REGISTERED | OHRS |  |  | 186 | 0 | 0 | 0 | VERIFIED |
| 120 | OCCURRENCE SCREEN | Occurrence Screen | REGISTERED | QAO | 741;741.1;741.2;741.3;741.4;741.5;741.6;741.7;741.8;741.9;741.93;741.95;741.97;741.99 |  | 49 | 90 | 4884 | 14 | VERIFIED |
| 121 | ODS | ODS | REGISTERED | A1B2 | 11500.1;11500.2;11500.3;11500.4;11500.5;11500.61;11500.62;11500.63;11500.64 |  |  | 30 | 1548 | 10 | VERIFIED |
| 122 | ODS-MAS | ODS-MAS | REGISTERED | A1B2 |  |  |  | 0 | 0 | 0 | VERIFIED |
| 123 | OLD DMMS | Old DMMS | REGISTERED | PRM |  |  |  | 21 | 765 | 0 | VERIFIED |
| 124 | ONCOLOGY | Oncology | REGISTERED | ONC | 5.1;160;160.1;160.12;160.14;160.15;160.16;160.17;160.19;160.2;160.3;160.4;160.6;160.9;164;164.08;164.1;164.14;164.15;164.17;164.18;164.2;164.3;164.33;164.4;164.42;164.43;164.44;164.45;164.46;164.47;164.5;164.52;164.6;164.7;164.8;164.81;164.82;164.83;164.84;164.9;165;165.1;165.2;165.3;165.5;165.55;165.59;165.7;165.8;165.9;166;166.12;166.13;166.3;167;167.1;167.2;167.3;167.4;167.5;167.6;167.7;168;169;169.3;169.99 |  | 81 | 502 | 56426 | 68 | VERIFIED |
| 125 | ORDER ENTRY/RESULTS REPORTING | Order Entry Results Reporting | REGISTERED | !ORRC;!ORRJ;OCX;OR | 100;100.01;100.02;100.03;100.04;100.05;100.1;100.2;100.3;100.21;100.22;100.23;100.24;100.4;100.5;100.6;100.7;100.8;100.9;100.95;100.953;100.97;100.98;100.99;101.13;101.15;101.22;101.24;101.3;101.41;101.42;101.43;101.44;101.45;101.51;101.52;101.62;101.71;101.73;101.74;101.75;101.76;101.77;102.22;102.23;102.24;102.91;103;860.1;860.2;860.3;860.4;860.5;860.6;860.7;860.8;860.9;861;863;863.1;863.2;863.3;863.4;863.5;863.6;863.7;863.8;863.9;864;864.1 |  | 61 | 1433 | 195629 | 74 | VERIFIED |
| 126 | OUTPATIENT PHARMACY | Outpatient Pharmacy | REGISTERED | APSP;PSIN;PSO;PSR | 50.073;50.0731;50.0732;50.0733;50.9;51.1;51.5;52;52.11;52.35;52.4;52.41;52.43;52.444;52.45;52.46;52.47;52.48;52.49;52.5;52.51;52.52;52.54;52.75;52.8;52.85;52.86;52.87;52.9;52.91;52.92;53;53.8;59;59.1;59.12;59.2;59.3;59.8 | PSCST;PSRX | 90 | 907 | 119977 | 39 | VERIFIED |
| 127 | PAID | PAID | REGISTERED | PRS | 450;401;450.11;450.12;451;451.1;451.4;451.5;451.6;451.7;452;452.1;452.2;452.3;452.4;452.5;452.51;452.6;452.7;452.8;452.9;453;454;454.1;455.1;455.5;456;457.1;457.2;457.3;457.4;457.5;457.6;458;458.1;458.2;458.3;458.4;458.5;458.6;458.7;458.8;459 |  | 51 | 462 | 43339 | 48 | VERIFIED |
| 128 | PALO ALTO HCS | Palo Alto HCS | REGISTERED | AOV |  |  |  | 10 | 1148 | 0 | VERIFIED |
| 129 | PATCH MODULE | Patch Module | REGISTERED | A1AE | 11005;11005.1;11005.5;11006;11007 |  | 20 | 0 | 0 | 0 | VERIFIED |
| 130 | PATIENT ASSESSMENT DOCUMENTATION | Patient Assessment Documentation | REGISTERED | NUPA | 1927.09;1927.2;1927.23;1927.24;1927.3;1927.32;1927.4;1927.401;1927.4011;1927.402;1927.403;1927.41;1927.5;1927.6 |  | 193 | 8 | 1607 | 14 | VERIFIED |
| 131 | PATIENT DATA EXCHANGE | Patient Data Exchange | REGISTERED | VAQ | 394;394.1;394.2;394.3;394.4;394.61;394.62;394.71;394.72;394.73;394.81;394.82;394.83;394.84;394.85;394.86;394.87;394.88 |  | 22 | 188 | 16372 | 18 | VERIFIED |
| 132 | PATIENT REPRESENTATIVE | Patient Representative | REGISTERED | QAC | 745.1;745.2;745.3;745.4;745.5;745.55;745.6 |  | 50 | 1 | 119 | 0 | VERIFIED |
| 133 | PATIENT-CENTERED MANAGEMENT MODULE | Patient-Centered Management Module | REGISTERED | WEBP |  |  |  | 0 | 0 | 0 | VERIFIED |
| 134 | PCE PATIENT CARE ENCOUNTER | PCE Patient Care Encounter | REGISTERED | !PXRM;AUPN;AUTN;AUTT;EFDP;PX;VSIT | 150.1;150.2;150.9;801;801.1;811.1;812;815;818;820;839.01;839.7;920;920.05;920.1;920.2;920.3;920.4;920.5;920.6;920.71;920.75;920.76;920.77;9000001;9000010;9000010.06;9000010.07;9000010.11;9000010.12;9000010.13;9000010.15;9000010.16;9000010.18;9000010.23;9000010.707;9000010.71;9000080.11;9999999.04;9999999.06;9999999.09;9999999.14;9999999.15;9999999.17;9999999.27;9999999.28;9999999.41;9999999.64 |  | 82 | 477 | 56129 | 51 | VERIFIED |
| 135 | PHARMACY BENEFITS MANAGEMENT | Pharmacy Benefits Management | REGISTERED | PSU | 59.9 |  | 91 | 121 | 14288 | 1 | VERIFIED |
| 136 | PHARMACY DATA MANAGEMENT | Pharmacy Data Management | REGISTERED | PSS | 50;50.4;50.5;50.416;50.606;50.7;51;51.23;51.24;51.25;51.7;51.26;51.28;51.29;52.09;52.53;52.6;52.7;54;55;57;58;59.7;59.73;59.74;9009032.3;9009032.4;9009032.5 |  | 93 | 381 | 42260 | 28 | VERIFIED |
| 137 | PHARMACY ENTERPRISE CUSTOMIZATION SYSTEM | Pharmacy Enterprise Customization System | REGISTERED | PREC |  |  | 204 | 0 | 0 | 0 | VERIFIED |
| 138 | PHARMACY PRESCRIPTION PRACTICE | Pharmacy Prescription Practice | REGISTERED | PPP |  |  | 94 | 1 | 79 | 0 | VERIFIED |
| 139 | PHARMACY PRODUCT SYSTEM-NATIONAL | Pharmacy Product System - National | REGISTERED | PREN |  |  | 202 | 0 | 0 | 0 | VERIFIED |
| 140 | PHOENIX VAMC | Phoenix VAMC | REGISTERED | APG |  |  |  | 12 | 1415 | 0 | VERIFIED |
| 141 | POLICE & SECURITY | Police and Security | REGISTERED | ES | 910;910.1;910.2;910.7;910.8;911;911.2;912;912.3;912.4;912.5;912.7;912.8;912.9;913;914;915;916 |  | 52 | 106 | 5733 | 18 | VERIFIED |
| 142 | PROBLEM LIST | Problem List | REGISTERED | GMPL | 125;125.1;125.11;125.12;125.8;125.99;9000011 |  | 64 | 95 | 10835 | 8 | VERIFIED |
| 143 | PROGRESS NOTES | Progress Notes | REGISTERED | GMN |  |  |  | 8 | 248 | 0 | VERIFIED |
| 144 | PROSTHETICS | Prosthetics | REGISTERED | RMPO;RMPR;RMPS | 660;660.1;660.2;661;661.1;661.11;661.2;661.3;661.4;661.41;661.5;661.6;661.63;661.69;661.7;661.8;661.9;662;663;663.2;663.3;663.4;664;664.1;664.2;664.3;664.4;665;665.1;665.2;665.4;665.72;667;667.1;667.2;667.3;668;669.1;669.9 |  | 96 | 488 | 47943 | 40 | VERIFIED |
| 145 | PROSTHETICS VISION 4 SIGHT II | Prosthetics Vision 4 Sight II | REGISTERED | RMPV |  |  |  | 18 | 2267 | 0 | VERIFIED |
| 146 | PROVIDENCE VAMC | Providence VAMC | REGISTERED | AQA |  |  |  | 5 | 507 | 0 | VERIFIED |
| 147 | QUALITY ASSURANCE INTEGRATION | Quality Assurance Integration | REGISTERED | QAQ | 740;740.1;740.5 |  | 117 | 22 | 1174 | 3 | VERIFIED |
| 148 | QUASAR | Quasar | REGISTERED | ACKQ | 509850;509850.1;509850.2;509850.3;509850.4;509850.5;509850.6;509850.7;509850.8;509850.9 | ACK | 97 | 110 | 13937 | 10 | VERIFIED |
| 149 | RADIOLOGY/NUCLEAR MEDICINE | Radiology Nuclear Medicine | REGISTERED | RA | 34;70;70.2;70.3;71;71.1;71.11;71.1235;71.2;71.3;71.4;71.5;71.6;71.7;71.8;71.9;71.98;71.99;72;73.1;73.2;74;74.1;74.2;74.3;74.4;75.1;75.2;75.3;78.1;78.2;78.3;78.4;78.6;78.7;79;79.1;79.2;79.3;79.7 |  | 98 | 516 | 55689 | 44 | VERIFIED |
| 150 | REAL TIME LOCATION SYSTEM | Real Time Location System | REGISTERED | VIAA | 6930 |  |  | 12 | 1172 | 0 | VERIFIED |
| 151 | RECORD TRACKING | Record Tracking | REGISTERED | RT | 190;190.1;190.2;190.3;194.2;194.3;194.4;194.5;195.1;195.2;195.3;195.4;195.6;195.9 |  | 53 | 154 | 8189 | 15 | VERIFIED |
| 152 | REGISTRATION | Registration | REGISTERED | !DGBT;!DGJ;!DGYA;!VALM;DG;DGQE;DPT;VA;VIC | 2;8;8.1;8.2;10;10.2;10.3;10.99;11;11.99;12;12.11;12.12;13;13.99;21;22;23;24;25;25.11;26;26.11;26.12;26.13;26.14;26.15;26.16;26.17;26.18;26.19;26.21;26.22;27.11;27.12;27.14;27.15;27.16;27.17;27.18;28.11;29.11;30;33;33.1;33.3;35;35.1;35.2;37;38.1;38.5;38.6;39.1;39.2;39.3;39.4;39.6;39.7;40.1;40.15;40.8;41.1;41.2;41.41;41.42;41.43;41.9;42;42.4;42.5;42.55;42.6;42.7;42.8;43;43.1;43.11;43.4;43.5;43.61;43.7;45;45.00046;45.1;45.2;45.3;45.4;45.5;45.6;45.61;45.62;45.64;45.68;45.7;45.81;45.82;45.83;45.84;45.85;45.86;45.87;45.88;45.89;45.9;45.91;46;46.1;46.11;46.12;46.13;46.14;46.3;46.4;46.5;47;47.75;47.76;47.77;47.78;47.761;48;48.5;389.9;390;390.01;390.02;390.03;390.04;391;391.1;391.23;391.31;391.71;391.72;391.91;391.92;391.98;391.919;391.984;391.99;405;405.1;405.2;405.3;405.4;405.5;405.6;406.41;407.7;408;408.11;408.12;408.13;408.41;408.42;408.43 |  | 55 | 2184 | 220202 | 167 | VERIFIED |
| 153 | RELEASE OF INFORMATION | Release Of Information | REGISTERED | DSIR | 19620.12;19620.13;19620.14;19620.15;19620.16;19620.1;19620.21;19620.29;19620.2;19620.31;19620.35;19620.3;19620.41;19620.4;19620.51;19620.5;19620.61;19620.6;19620.71;19620.7;19620.871;19620.87;19620.8;19620.91;19620.92;19620.94;19620.95;19620.96;19620.98;19620 |  |  | 29 | 5761 | 28 | VERIFIED |
| 154 | REMOTE ORDER/ENTRY SYSTEM | Remote Order Entry System | REGISTERED | RMPC;RMPF;RMPG;RMPJ | 791810;791810.1;791810.2;791810.3;791810.4;791810.5;791810.6;791811;791811.1;791811.2;791811.3;791811.4;791812;791813;791814 |  | 99 | 140 | 8332 | 15 | VERIFIED |
| 155 | RICHMOND VAMC | Richmond VAMC | REGISTERED | AQD |  |  |  | 2 | 106 | 0 | VERIFIED |
| 156 | RPC BROKER | RPC Broker | REGISTERED | XWB | 8994;8994.1 |  | 23 | 40 | 5230 | 3 | VERIFIED |
| 157 | RUN TIME LIBRARY | Run Time Library | REGISTERED | RGUT |  |  |  | 30 | 2462 | 0 | VERIFIED |
| 158 | SALT LAKE OIFO | Salt Lake OIFO | REGISTERED | A5 |  |  |  | 5 | 375 | 0 | VERIFIED |
| 159 | SCHEDULING | Scheduling | REGISTERED | SC;SD | 40.6;40.7;40.9;44;44.3;44.9;403.35;403.43;403.44;403.46;403.47;403.5;403.51;403.52;403.53;403.54;403.55;403.56;404.41;404.42;404.43;404.44;404.45;404.46;404.54;404.471;404.472;404.48;404.49;404.51;404.52;404.53;404.56;404.57;404.58;404.59;404.61;404.91;404.92;404.93;404.94;404.95;404.98;407.5;407.6;409.1;409.2;409.3;409.31;409.32;409.35;409.36;409.39;409.41;409.42;409.43;409.44;409.45;409.48;409.5;409.55;409.6;409.62;409.63;409.64;409.65;409.66;409.67;409.68;409.73;409.74;409.75;409.76;409.77;409.81;409.822;409.823;409.824;409.831;409.832;409.833;409.834;409.84;409.842;409.845;409.853;409.85;409.86;409.87;409.88;409.89;409.91;409.92;409.93;409.94;409.95;409.96;409.97;409.98 |  | 100 | 1830 | 225049 | 102 | VERIFIED |
| 160 | SCREEN HANDLER FOR FILEMAN | Screen Handler for Fileman | REGISTERED | DJ | 2000;2001 |  |  | 20 | 741 | 2 | VERIFIED |
| 161 | SEA ISLAND SYSTEM REGISTRATION | Sea Island Systems Registration | REGISTERED | SIS |  |  |  | 0 | 0 | 0 | VERIFIED |
| 162 | SHIFT HANDOFF TOOL | Shift Handoff Tool | REGISTERED | CRHD | 183;183.2;183.3;183.4 |  | 175 | 19 | 2102 | 4 | VERIFIED |
| 163 | SILVER SPRING OIFO | Silver Sprint OIFO Applications | REGISTERED | A2 | 1200036 |  |  | 6 | 337 | 1 | VERIFIED |
| 164 | SOCIAL WORK | Social Work | REGISTERED | SOW;SWBH;SWFG | 650;650.1;651;652;653;655;655.2;655.201;655.202;655.203;656 |  | 101 | 1 | 84 | 1 | VERIFIED |
| 165 | SPINAL CORD DYSFUNCTION | Spinal Cord Dysfunction | REGISTERED | SPN | 154;154.01;154.03;154.1;154.11;154.12;154.2;154.3;154.7;154.8;154.91;154.92;154.991 |  | 102 | 4 | 172 | 0 | VERIFIED |
| 166 | SUICIDE HOTLINE | Suicide Hotline | REGISTERED | SH |  |  |  | 4 | 235 | 0 | VERIFIED |
| 167 | SURGERY | Surgery | REGISTERED | SR | 130;130.4;131;131.01;131.02;131.04;131.06;131.25;131.3;131.4;131.5;131.6;131.7;131.8;131.9;132;132.05;132.4;132.8;132.9;132.95;133;133.2;133.4;133.6;133.7;133.8;134;135;135.1;135.2;135.3;135.4;136;136.5;137;137.45;138;139.2;139.5 |  | 103 | 694 | 37682 | 41 | VERIFIED |
| 168 | SURVEY GENERATOR | Survey Generator | REGISTERED | QAP | 748;748.2;748.25;748.3 |  | 27 | 39 | 1611 | 4 | VERIFIED |
| 169 | TBI - TRAUMATIC BRAIN INJURY | TBI - Traumatic Brain Injury | REGISTERED | TBI |  |  |  | 0 | 0 | 0 | VERIFIED |
| 170 | TEMPORARY GLOBALS | Temporary Globals | REGISTERED |  |  | TEMP;TMP;UTILITY;XTMP;XUTL |  | 0 | 0 | 0 | VERIFIED |
| 171 | TEXT INTEGRATION UTILITIES | Text Integration Utility | REGISTERED | GMRP;TIU | 8925;8925.1;8925.2;8925.3;8925.4;8925.5;8925.6;8925.7;8925.71;8925.8;8925.9;8925.91;8925.93;8925.94;8925.95;8925.97;8925.98;8925.99;8926;8926.1;8926.2;8926.3;8926.4;8926.5;8926.6;8926.72;8926.73;8926.74;8926.75;8926.76;8927;8927.1;8927.9;8928 |  | 65 | 548 | 58842 | 34 | VERIFIED |
| 172 | TOOLKIT | Toolkit | REGISTERED | AWCM;RD;XD;XIN;XPAR;XQAB;XT;XUCS;XUR;ZIN;ZTED | 9.9;9.95;15;15.1;15.2;15.3;15.4;950;8980;8984.1;8984.2;8984.3;8984.4;8985.1;8987.1;8987.2;8989.5;8989.51;8989.518;8989.52;8991;8991.19;8991.2;177100.12;177100.13 | AWC | 12 | 288 | 29281 | 26 | VERIFIED |
| 173 |  | Uncategorized | UNREGISTERED |  |  |  |  | 702 | 40926 | 36 | VERIFIED |
| 174 | UTILIZATION MANAGEMENT ROLLUP | Utilization Management Rollup | REGISTERED | IBQ | 538 |  |  | 39 | 2169 | 1 | VERIFIED |
| 175 | UTILIZATION REVIEW | Utilization Review | REGISTERED | PRMQ | 513.85;513.8 |  |  | 38 | 1729 | 3 | VERIFIED |
| 176 | VA CERTIFIED COMPONENTS - DSSI | VA Certified Components - DSSI | REGISTERED | DSIC |  |  |  | 66 | 8276 | 0 | VERIFIED |
| 177 | VA FILEMAN | VA FileMan | REGISTERED | DD;DI;DM | 0.11;0.2;0.31;0.4;0.401;0.402;0.403;0.404;0.44;0.46;0.5;0.6;0.7;0.81;0.83;0.84;0.85;0.86;0.87;0.9;1;1.1;1.11;1.12;1.13;1.2;1.5;1.521;1.52101;1.5211;1.5212;1.5213;1.5214;1.5215;1.5216;1.5217;1.5218;1.5219;1.52191;1.52192;1.6;1.61;1.62;1.71;1.72 | DISV;DOPT;DOSV | 5 | 861 | 95215 | 50 | VERIFIED |
| 178 | VA POINT OF SERVICE | VA Point of Service | REGISTERED | VPS | 853;853.1;853.3;853.5;853.7;853.8;853.85;853.875;853.9 |  |  | 48 | 8503 | 9 | VERIFIED |
| 179 | VA-DOD SHARING | VA-DOD Sharing | REGISTERED | ID | 25002.1 |  |  | 0 | 0 | 1 | VERIFIED |
| 180 | VBECS | VBECS | REGISTERED | VBEC | 6002.01;6002.03;6002.04;6003;6005;6007;6009 |  | 182 | 63 | 7629 | 7 | VERIFIED |
| 181 | VDEF | VDEF | REGISTERED | VDEF | 577;577.4;579.1;579.2;579.3;579.5;579.6 |  | 144 | 12 | 1300 | 7 | VERIFIED |
| 182 | VENDOR - AUDIOFAX INC. | Vendor - Audiofax Inc | REGISTERED | VEX |  |  |  | 1 | 177 | 0 | VERIFIED |
| 183 | VENDOR - DOCUMENT STORAGE SYS | Vendor - Document Storage Systems | REGISTERED | VEJD |  |  |  | 128 | 12324 | 0 | VERIFIED |
| 184 | VENDOR - ISI | Vendor - ISI | REGISTERED | ISI | 9001;23450;23451;23453 |  |  | 61 | 7615 | 4 | VERIFIED |
| 185 | VENDOR - PIONEER | Vendor - Pioneer | REGISTERED | VEC;VEGK |  |  |  | 30 | 1129 | 2 | VERIFIED |
| 186 | VETERANS AUTHORIZATION AND PREFERENCES | Veterans Authorization and Preferences | REGISTERED | WEBA |  |  |  | 0 | 0 | 0 | VERIFIED |
| 187 | VETERANS DATA INTEGRATION AND FEDERATION | Veterans Data Integration and Federation | REGISTERED | VDI |  |  |  | 1 | 55 | 0 | VERIFIED |
| 188 | VETERANS HEALTH IDENTIFICATION CARD | Veterans Health Identification Card | REGISTERED | WEBC |  |  |  | 0 | 0 | 0 | VERIFIED |
| 189 | VIRTUAL PATIENT RECORD | Virtual Patient Record | REGISTERED | VPR | 560;560.1 |  | 197 | 105 | 13554 | 2 | VERIFIED |
| 190 | VISN 20 | VISN 20 | REGISTERED | AXV |  |  |  | 0 | 0 | 0 | VERIFIED |
| 191 | VISTA INTEGRATION ADAPTER | VistA Integration Adapter | REGISTERED | VIAB |  |  |  | 16 | 2778 | 0 | VERIFIED |
| 192 | VISTA PACKAGE SIZING UTILITY | VistA Package Sizing Utility | REGISTERED | A1VS |  |  |  | 0 | 0 | 0 | VERIFIED |
| 193 | VISTA WEB | VistA Web | REGISTERED | WEBV |  |  | 147 | 1 | 71 | 0 | VERIFIED |
| 194 | VISTALINK | VistALink | REGISTERED | XOBV | 18.03;18.04;18.05 |  | 163 | 18 | 2494 | 3 | VERIFIED |
| 195 | VISTALINK SECURITY | VistALink Security | REGISTERED | XOBS |  |  | 163 | 7 | 1118 | 0 | VERIFIED |
| 196 | VISUAL IMPAIRMENT SERVICE TEAM | Visual Impairment Service Team | REGISTERED | ANRV | 2040;2041;2041.5;2041.6;2041.7;2042;2042.5;2043;2043.5;2044;2048;2048.1 |  | 164 | 32 | 1964 | 12 | VERIFIED |
| 197 | VOLUNTARY SERVICE SYSTEM | Voluntary Service System | REGISTERED | VSS |  |  |  | 0 | 0 | 0 | VERIFIED |
| 198 | VOLUNTARY TIMEKEEPING | Voluntary Timekeeping | REGISTERED | ABSV | 503330;503330.1;503330.2;503331;503332;503333;503334;503334.1;503335;503336;503337;503338;503338.1;503339;503339.1;503339.2;503339.3;503339.5;503339.9;503340;503340.1;503341;503342;503343;503344;503345;503346.1;503347 | ABS | 135 | 1 | 105 | 0 | VERIFIED |
| 199 | VPE SHELL | VPE Shell | REGISTERED | VEEM;XV;ZVEM | 19200.11;19200.111;19200.112;19200.113;19200.114 |  |  | 339 | 27782 | 6 | VERIFIED |
| 200 | WASHINGTON VAMC | Washington VAMC | REGISTERED | ATS;ATT |  |  |  | 2 | 118 | 0 | VERIFIED |
| 201 | WEB SERVICES CLIENT | Web Services Client | REGISTERED | XOBW | 18.02;18.12;18.13 |  | 180 | 19 | 3317 | 3 | VERIFIED |
| 202 | WEBVRAM | WEBVRAM | REGISTERED | WEBG |  |  |  | 7 | 575 | 0 | VERIFIED |
| 203 | WEST PALM BEACH VAMC | West Palm Beach VAMC | REGISTERED | AXA | 548071;548260.1;548260;548261;548270 |  |  | 21 | 2448 | 5 | VERIFIED |
| 204 | WIRELESS MEDICATION ADMIN | Wireless Medication Administration | REGISTERED | WMA |  |  |  | 0 | 0 | 0 | VERIFIED |
| 205 | WOMEN'S HEALTH | Womens Health | REGISTERED | WV | 790;790.01;790.011;790.02;790.03;790.04;790.05;790.07;790.08;790.1;790.2;790.3;790.31;790.32;790.4;790.403;790.404;790.405;790.5;790.51;790.6;790.8;790.9;790.71;790.72;791 |  | 109 | 128 | 15967 | 25 | VERIFIED |
| 206 | WOUNDED INJURED & ILL WARRIORS | Wounded Injured and Ill Warriors | REGISTERED | WII | 987.5;987.6 |  | 178 | 10 | 708 | 2 | VERIFIED |

The IFCAP row is 76 of the table and the package the first build increment draws from: Package Name `IFCAP`, Directory Name `IFCAP`, Prefixes `!PRCA;!PRCN;PRC;PRX`, File Numbers `410` through `447.1` in 137 numbers, VDL ID `42`, 1,640 routines, 118,645 lines of M and 144 global exports, with no global recorded in the registry row. The registry entry behind that row is a group: `Packages.csv:971` reads `IFCAP,IFCAP,PRC,410,CONTROL POINT ACTIVITY,,42`, and the continuation rows 972 to 974 add the prefixes `PRX`, `!PRCA` and `!PRCN` to the same package, which is why the aggregate cell holds four prefixes where the group's first row holds one. The three prefixes flagged with `!` are declared against IFCAP's part of the namespace rather than owned by it. — VERIFIED

The other two row kinds of `data/packages.csv` are not repeated above: its 30 `DISCREPANCY` rows carry the 29 registered directories absent from disk, named in "Repository totals", and the one on-disk directory the registry does not name; its 10 `TOTAL` rows carry the repository totals of "Repository totals".

## Component inventory

| Component | Path | What it owns | Where the seam lies | Tag |
|---|---|---|---|---|
| The VistA export | `Packages/` | 177 package directories, 175 of them holding a `Routines/` folder, each package owning its `Routines/` and `Globals/` subdirectories; 39,621 routines, 4,192,997 lines of M, 3,155 `.zwr` global exports | read-only source of truth for every other component in this document | VERIFIED |
| The registry | `Packages.csv` | the only cross-package index: 3,216 lines by `wc -l Packages.csv`, in seven columns, one group of rows per package | keys a package by the Package Name and Directory Name columns, and carries its Prefixes, File Numbers, File Names, Globals and VDL ID | VERIFIED |
| The FileMan data dictionary | `Packages/VA FileMan/Globals/DD.zwr` | 864,261 lines (derivation: `wc -l "Packages/VA FileMan/Globals/DD.zwr"`), the field, cross-reference and index definitions the FileMan calls resolve against | read by the port's contract work and written by nothing here | VERIFIED |
| The IFCAP package | `Packages/IFCAP/` | 1,640 routines, 118,645 lines of M, 144 global exports; holds the `PRC` namespace | the package the first build increment draws from, and the only package whose routines this document names | VERIFIED |
| The Rust port crate | `rust/ifcap-po-inquiry` | nine source files totalling 22,686 lines (derivation: `wc -l rust/ifcap-po-inquiry/src/*.rs rust/ifcap-po-inquiry/src/bin/*.rs`), plus `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, `SPEC.md`, `REPORT.md`, `RUNNING.md`, `frontend/` and `tests/` | reaches the export's data only through `src/store.rs`, whose `Store` is built from `.zwr` text by `Store::from_zwr` at `rust/ifcap-po-inquiry/src/store.rs:198` and by `load_fixtures` at `rust/ifcap-po-inquiry/src/store.rs:345` | VERIFIED |
| The front end | `rust/ifcap-po-inquiry/frontend/` | three static files served as they stand: `index.html` 2,306 bytes, `style.css` 9,790 bytes, `app.js` 15,916 bytes (derivation: `wc -c` over the three files); no build step | talks to the crate only through the loopback bridge's HTTP endpoints, which `rust/ifcap-po-inquiry/src/lib.rs:6` documents as the loopback front-end | VERIFIED |
| The evidence corpus | `rust/ifcap-po-inquiry/tests/golden/ifcap/` | five capture folders `GC-01` to `GC-05` of seven files each; the 231-folder parity corpus with `manifest.tsv` and the three recording scripts; the `state/` folder | a recording describes the original, and the crate reads every one of them through `src/golden.rs` | VERIFIED |
| The fixtures | `rust/ifcap-po-inquiry/tests/fixtures/ifcap/`, `rust/ifcap-po-inquiry/tests/fixtures/ifcap-corpus/` | world A in 13 `.zwr` files, world B in `corpus.zwr` | the only data the tests and the bridge load, and never written by the crate | VERIFIED |

Each figure in the three rows above is a `wc` derivation over files in the checkout: the byte counts of the front end are `wc -c` over its three files, the 22,686 lines are `wc -l` over the crate's `src/*.rs` and `src/bin/*.rs`, and the 864,261 lines of the dictionary are `wc -l` over `Packages/VA FileMan/Globals/DD.zwr`.

### Crate module inventory

| File under `rust/ifcap-po-inquiry/` | Lines | Responsibility | Tag |
|---|---|---|---|
| `src/lib.rs` | 21 | the crate's documentation, `#![forbid(unsafe_code)]` at line 9, the module declarations and the public re-exports at lines 13-21 | VERIFIED |
| `src/store.rs` | 1,305 (derivation: `wc -l rust/ifcap-po-inquiry/src/store.rs`) | the read-only global store: `Store` at line 176, ZWR parsing in `Store::from_zwr` at line 198, fixture loading in `load_fixtures` at line 345, with M collation | VERIFIED |
| `src/mumps.rs` | 1,299 (derivation: `wc -l rust/ifcap-po-inquiry/src/mumps.rs`) | the M session model behind the display: `$X`/`$Y`, the transcript and the output limit; the module is private, its items at most `pub(crate)`, as `rust/ifcap-po-inquiry/src/lib.rs:11-12` records | VERIFIED |
| `src/inquiry.rs` | 4,238 (derivation: `wc -l rust/ifcap-po-inquiry/src/inquiry.rs`) | the one inquiry operation: `inquire`, `InquiryError`, `InquiryOutput` and `STUB_CONTEXT` at lines 117-122 | VERIFIED |
| `src/golden.rs` | 4,803 (derivation: `wc -l rust/ifcap-po-inquiry/src/golden.rs`) | the only reader of any capture or corpus file, and the sha256 check the readers fail closed on | VERIFIED |
| `src/corpus.rs` | 4,062 (derivation: `wc -l rust/ifcap-po-inquiry/src/corpus.rs`) | the corpus model, generation, classification, rendering and world B, with no file I/O (`rust/ifcap-po-inquiry/SPEC.md:1285`) | VERIFIED |
| `src/bridge.rs` | 6,459 (derivation: `wc -l rust/ifcap-po-inquiry/src/bridge.rs`) | the loopback HTTP bridge and its MUMPS, RUST and COMPARE session endpoints (`rust/ifcap-po-inquiry/src/lib.rs:6-7`) | VERIFIED |
| `src/bin/bridge.rs` | 141 | the bridge server binary, declared as the `bridge` target at `rust/ifcap-po-inquiry/Cargo.toml:14-16` | VERIFIED |
| `src/bin/corpus_gen.rs` | 358 | the corpus generator's command line, which reads, writes and checks the corpus (`rust/ifcap-po-inquiry/SPEC.md:1285`) | VERIFIED |

The public surface those modules present is fixed at `rust/ifcap-po-inquiry/src/lib.rs:13-21`: `bridge`, `corpus`, `golden`, `inquiry` and `store` are public modules, `mumps` is private, and the crate re-exports `InquiryError`, `InquiryOutput`, `STUB_CONTEXT` and `inquire` from `inquiry` and `Store` and `StoreError` from `store`. `rust/ifcap-po-inquiry/src/lib.rs:9` holds `#![forbid(unsafe_code)]`, which forbids an unsafe block anywhere in the crate. — VERIFIED

### Component boundaries

Responsibility changes hands at five places, and each one is a seam a later artifact can rely on.

The M export under `Packages/` is the read-only source of truth. Every definition of behaviour in this project begins at a routine's line or at a FileMan dictionary node, and the export is where those lines live; nothing in the blueprint set or in the crate writes to it, and the measurement batch of "How produced" opened it read-only. — VERIFIED

The crate reaches the export's data only through `rust/ifcap-po-inquiry/src/store.rs`. A global arrives as a `Store` — declared at `rust/ifcap-po-inquiry/src/store.rs:176`, re-exported at `rust/ifcap-po-inquiry/src/lib.rs:21` — which `Store::from_zwr` at `rust/ifcap-po-inquiry/src/store.rs:198` builds from ZWR text and `load_fixtures` at `rust/ifcap-po-inquiry/src/store.rs:345` builds from a folder of fixtures; the crate performs no store write, and the sessions it runs take their identity from the recorded `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117-122` (`DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500`) rather than from a caller. — VERIFIED

A capture under `tests/golden/ifcap/` is evidence about the original, never a specification for Rust. The five `GC-0N` folders and the corpus record what the MUMPS routine wrote on `worldvista/vehu:202609`, while every contract in `SPEC.md` is cited to the M source: `rust/ifcap-po-inquiry/SPEC.md:9` opens the source verification from the routine's lines and the dictionary, and `rust/ifcap-po-inquiry/SPEC.md:1281` opens the parity corpus as a widening of the captures' evidence rather than as the source of the port's rules. — INFERRED

The bridge is a loopback-only adapter with no business logic. `rust/ifcap-po-inquiry/src/lib.rs:6` documents `bridge` as serving the loopback front-end, and the front end reaches the crate's sessions through the bridge's HTTP endpoints alone; the three static files carry no build step and no compiled form. — VERIFIED

The blueprint tooling reads the export read-only and writes only under `blueprint/`. `measure_inventory.py`, `measure_options.py`, `measure_callgraph.py` and `measure_notices.py` take the repository root as their argument, read `Packages/` and `Packages.csv`, and write their CSVs under `blueprint/understand/data/`; the working tree carries no change outside `blueprint/` from that batch. — VERIFIED

## Version records

The plan places the version upgrades of two runtimes in the plan's scope: the pinned Rust toolchain the crate builds with, and the YottaDB release the recordings were made on. Both are recorded here as the components they are, with their current version, the rule that chooses a target and the check that proves a move kept behaviour. Neither is executed in this run: nothing is installed, upgraded or replaced, and this section records versions rather than changing them.

### Rust toolchain

| Item | Value | Evidence | Tag |
|---|---|---|---|
| Pinned channel | `1.99.1` | `rust/ifcap-po-inquiry/rust-toolchain.toml:2` | VERIFIED |
| Minimum version the manifest accepts | `1.99.1` | `rust/ifcap-po-inquiry/Cargo.toml:5` | VERIFIED |
| Edition | `2024`, derivation: the edition pinned at `rust/ifcap-po-inquiry/Cargo.toml:4` | `rust/ifcap-po-inquiry/Cargo.toml:4` | VERIFIED |
| Crate version | `0.1.0` | `rust/ifcap-po-inquiry/Cargo.toml:3` | VERIFIED |
| Third-party dependencies | none: the `[dependencies]` table at `rust/ifcap-po-inquiry/Cargo.toml:20` is empty, and lines 18-19 record the intent — the standard library only, an offline `--locked` build and no registry access | `rust/ifcap-po-inquiry/Cargo.toml:18-20`; `Cargo.lock` lists the crate alone | VERIFIED |
| Toolchain present on this host | cargo `1.99.1`, rustc `1.99.1` | `cargo --version`, `rustc --version` | VERIFIED |

The target of an upgrade, and the rule that chooses it: the next stable release that keeps edition 2024 compiling and preserves the crate's zero-dependency, `--locked`, offline build. `rust-version = "1.99.1"` at `rust/ifcap-po-inquiry/Cargo.toml:5` fixes the floor, so no release below it is a candidate, and the rule adds no second criterion beyond that floor, edition 2024 and the empty dependency table. — INFERRED

The check that proves an upgrade kept behaviour: `cargo test --offline --locked --no-fail-fast -- --test-threads=1`, run from `rust/ifcap-po-inquiry`, exits 0 with the suite's counts unchanged, its golden verdicts still `PASS` for `GC-01` to `GC-05`, its corpus line still `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` at `rust/ifcap-po-inquiry/REPORT.md:2146`, and `Cargo.lock` differing from the pinned copy only in the version it records. — INFERRED

No upgrade is executed in this run, and the two files that pin the toolchain are byte-identical to base commit `3c2d71573`: `git diff --name-status 3c2d71573 -- rust/ifcap-po-inquiry/Cargo.lock rust/ifcap-po-inquiry/rust-toolchain.toml` produces no output. — VERIFIED

### Recording runtime

| Item | Value | Evidence | Tag |
|---|---|---|---|
| Image tag | `worldvista/vehu:202609` | `blitzy/documentation/Project Guide - d3cd5e06-5ae1-42c7-8b11-7bb911fc681f.md:53` | VERIFIED |
| Image digest | `worldvista/vehu@sha256:e0710df4ab487831ad84d0383637488da2baa37168ce8ac8e71e8cd039590622` | line 1 of `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/meta.txt`, the same line in `GC-02` to `GC-05` and in the corpus recording; `rust/ifcap-po-inquiry/SPEC.md:13` | VERIFIED |
| Snapshot behind the five captures | `sha256:a8089ad06fcca92d40659c2a1503cd6f4ef829f407df547d939275e6892bace4` | line 3 of `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/meta.txt`, the same line in `GC-02` to `GC-05`; `rust/ifcap-po-inquiry/SPEC.md:13` | VERIFIED |
| Snapshot behind the corpus | `sha256:3563214d993c7a392eba4bf158077d43f176a4f3a9da0f598326023023ccf4ae` | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/meta.txt:2` | VERIFIED |
| Why the two snapshot ids differ | the same image frozen as two container snapshots: the capture container frozen as `vehu-snap:gc-base` before the five sessions, and the corpus container restored from `vehu-snap:corpus-base` before each recorded run | `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/meta.txt:7`; `rust/ifcap-po-inquiry/SPEC.md:1289` | INFERRED |
| VistA source revision | `dd3fd0f3124c8178657d9fff4173c324da30f7ae` | line 2 of `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/meta.txt`, the same line in `GC-02` to `GC-05`, and `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/meta.txt:3` | VERIFIED |
| Recorded session context | `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` | `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/meta.txt:6`; `rust/ifcap-po-inquiry/src/inquiry.rs:117-122` | VERIFIED |
| YottaDB release | no release string is recorded anywhere in the checkout: the recordings name the image, its digest and a `yottadb -run %XCMD` command line, and no version; the gap is `DG-04`, whose restore step names it from the recording host | searched `Packages/`, `rust/ifcap-po-inquiry/**` and `blitzy/documentation/**` for a release string | NOT VERIFIED |
| Upgrade executed in this run | none | no Docker command ran, and the recordings are unchanged | VERIFIED |

The YottaDB release is the one version this inventory cannot state. The release lives inside the image, the repository records the image's tag and digest and the command that starts a session, and nothing else; reading a release number would take a command this project's evidence chain does not run and this run is not permitted to run. The field therefore stays `NOT VERIFIED` with that reason rather than carrying an inferred number, and the gap is `DG-04`, whose restore step names the release from the recording host rather than from this tree. — NOT VERIFIED

The upgrade path for that runtime is a customer-owned environment change, in the same class as the customer's Docker host. The rule that chooses the target release is the release the VEHU image publishes for the same VistA patch level, and the check that precedes any parity claim resting on it is a re-record of the five captures and the corpus on the new release, with the same verdicts and the same `MATCHED` line. No target release is named here, because naming one would be a version this inventory has not measured. — INFERRED

## Verification surface

What this run measured, and what it carries from the crate's own record.

The rows below carry the measurements of this run beside the values the plan records for the crate's own documentation: `SPEC.md`'s size, its four registers — the 41 contracts, the `R1`-`R6` resolution decisions, the `O-01`-`O-17` open items and the 39-entry conflict register — its 108-branch inventory, its run-evidence section and its acceptance record, and the size of `REPORT.md` and of `RUNNING.md`'s step list. Each of those figures carries the command that reproduces it on its row, so the documentation the port ships is described here by what it holds rather than by summary.

| Claim | Figure or state | Where it is recorded | Tag |
|---|---|---|---|
| Existing test suite | 209 tests: 169 library, 20 `tests/bridge.rs`, 8 `tests/corpus.rs`, 12 `tests/equivalence.rs` | `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md:195` ("Exactly 209 tests (lib 169, bridge 20, corpus 8, equivalence 12)"); `blitzy/documentation/Project Guide - 9dacbb0d-90ca-4191-95da-8021b1d2c3d1.md:338` ("209 passed"); the request's baseline statements | INFERRED |
| The suite run while writing this document | not run | no run of the crate's suite was made for this artifact; the figure above is attributed to the crate's record | NOT VERIFIED |
| Build toolchain on this host | cargo `1.99.1` and rustc `1.99.1` present | `cargo --version`; `rustc --version` | VERIFIED |
| Five golden captures | folders `GC-01` to `GC-05`, seven files each, five `PASS` verdicts | folders `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01` to `GC-05`; lines 2083, 2090, 2097, 2104 and 2111 of `rust/ifcap-po-inquiry/REPORT.md`, each reading `- Verdict: PASS` | VERIFIED |
| Parity corpus | 231 case folders: 200 `CP-`, 26 `CE-`, 5 `CR-` | `ls -d rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/CP-* …/CE-* …/CR-* \| wc -l` = 231; `manifest.tsv` header and 231 data rows | VERIFIED |
| Corpus class census | 200 `CP`, 13 `IN`, 13 `BOUNDARY`, 5 `CR` | the `class` column of `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` | VERIFIED |
| Corpus verdict line | `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` | `rust/ifcap-po-inquiry/REPORT.md:2146` | VERIFIED |
| World A | 13 `.zwr` fixtures holding 29,874 nodes, derivation: the node count `rust/ifcap-po-inquiry/SPEC.md:1303` records | `ls rust/ifcap-po-inquiry/tests/fixtures/ifcap/`; the node count as `rust/ifcap-po-inquiry/SPEC.md:1303` records it | VERIFIED |
| Acceptance record | `Not accepted.` | `rust/ifcap-po-inquiry/SPEC.md:4086` | VERIFIED |
| Suite size in the acceptance record | 191 passed, on the Linux build host, at the commit that record names | `rust/ifcap-po-inquiry/SPEC.md:4088` | VERIFIED |
| `SPEC.md` size | 4,098 lines at base commit `3c2d71573` and 4,200 at this branch's head, the 102 added lines being the appended "Delivery order variant" section whose heading stands at line 4100 (derivation: `git show 3c2d71573:rust/ifcap-po-inquiry/SPEC.md \| wc -l` = 4098; `wc -l rust/ifcap-po-inquiry/SPEC.md` = 4200) | `rust/ifcap-po-inquiry/SPEC.md` | VERIFIED |
| `SPEC.md` contracts | 41 contract IDs, `PO-01` to `PO-41` (derivation: `grep -oE 'PO-[0-9]{2}' rust/ifcap-po-inquiry/SPEC.md \| sort -u \| wc -l` = 41) | the "Contracts" section at `rust/ifcap-po-inquiry/SPEC.md:249` | VERIFIED |
| `SPEC.md` resolution decisions | the six decisions `R1` to `R6` (derivation: `grep -cE '^### R[1-6]' rust/ifcap-po-inquiry/SPEC.md` = 6) | "Resolution decisions binding src/inquiry.rs" at `rust/ifcap-po-inquiry/SPEC.md:864`, with `### R1` at `rust/ifcap-po-inquiry/SPEC.md:868` and `### R6` at `rust/ifcap-po-inquiry/SPEC.md:946` | VERIFIED |
| `SPEC.md` open items | the 17 items `O-01` to `O-17` (derivation: `grep -cE '^\| O-[0-9]{2} \|' rust/ifcap-po-inquiry/SPEC.md` = 17) | "Open items" at `rust/ifcap-po-inquiry/SPEC.md:1538`, whose first row `O-01` sits at `rust/ifcap-po-inquiry/SPEC.md:1542` | VERIFIED |
| `SPEC.md` conflict register | 39 entries: `C1` to `C18` and `K1` to `K21`, the `K` series being the register the plan calls the K-NN conflict register (derivation: `grep -cE '^\| C[0-9]+ \|' rust/ifcap-po-inquiry/SPEC.md` = 18; `grep -cE '^\| K[0-9]+ \|' rust/ifcap-po-inquiry/SPEC.md` = 21) | "Conflict register" at `rust/ifcap-po-inquiry/SPEC.md:1560` | VERIFIED |
| `SPEC.md` branch inventory | 108 branch IDs of the form `PO-NN.bM`, one row each (derivation: `grep -cE '^\| PO-[0-9]{2}\.b[0-9]+ \|' rust/ifcap-po-inquiry/SPEC.md` = 108) | "Branch inventory" at `rust/ifcap-po-inquiry/SPEC.md:1141`, under "Unexercised branches" at `rust/ifcap-po-inquiry/SPEC.md:1119` | VERIFIED |
| `SPEC.md` run evidence | the section running from line 2018 to line 4083, in 21 subsections (derivation: `grep -n '^## ' rust/ifcap-po-inquiry/SPEC.md` places "Run evidence" at 2018 and "Acceptance record" at 4084; `awk 'NR>=2018 && NR<=4083 && /^### /' rust/ifcap-po-inquiry/SPEC.md \| wc -l` = 21) | "Run evidence" at `rust/ifcap-po-inquiry/SPEC.md:2018` | VERIFIED |
| `REPORT.md` size | 2,710 lines carrying parts 1 to 3 (derivation: `wc -l rust/ifcap-po-inquiry/REPORT.md` = 2710) | "Part 1: Run evidence" at `rust/ifcap-po-inquiry/REPORT.md:7`, "Part 2: Case results" at `rust/ifcap-po-inquiry/REPORT.md:2079` and "Part 3: Capture readiness" at `rust/ifcap-po-inquiry/REPORT.md:2116` | VERIFIED |
| `RUNNING.md` steps | steps 1 to 8 (derivation: `grep -cE '^## Step [1-8]\.' rust/ifcap-po-inquiry/RUNNING.md` = 8) | `## Step 1. Prerequisites` at `rust/ifcap-po-inquiry/RUNNING.md:9` to `## Step 8. Parity corpus` at `rust/ifcap-po-inquiry/RUNNING.md:132` | VERIFIED |

The 209 figure and the 191 figure are two records of two runs at two commits, and this inventory reports both rather than choosing between them: the 209 belongs to the request's baseline statements and to the two Project Guides that state its composition, the 191 to the crate's acceptance record, and neither run was made while writing this document.

## Scope boundaries of this inventory

This inventory covers what `Packages.csv` registers and what the crate contains: the packages with their counts, the components of both systems with their seams, and the two runtime versions. It does not assess behaviour — artifacts 04 and 07 do — nor routine-to-routine dependencies (artifact 05), interfaces (artifact 06) or security (artifact 08), and it describes no target state, so no statement here is a plan for what the system becomes. A reader who needs a figure that is not in this file or in a CSV it links is looking for one of those artifacts, and not for a missing part of this one. — VERIFIED
