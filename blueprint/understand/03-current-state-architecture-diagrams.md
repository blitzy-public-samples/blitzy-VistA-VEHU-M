# 03 Current-state architecture diagrams (P1-03)

This document draws the checkout as it stands at base commit `3c2d7157`: the VistA export in six layers, the IFCAP slice that carries the one ported option, and one session of that option from the menu to the exit input. It is carried over rather than continued — no earlier Understand run produced it, so its carry-over reason is "No Understand run: written in this run" — and it records what the system is, with no instruction, no target-state design and no judgement about what is worth building. Every node and every arrow carries, in the table that follows its diagram, the evidence that supports it.

## Purpose and scope

Artifact 03 is the picture of the Step 2 set. Its unit of account is the node: a node is a directory, a CSV row, an export, an option record, a routine tag or a crate module, each named in the evidence table beside the diagram that draws it, and each carrying the measured size of what it stands for where the measurement exists. An arrow is a dependence the sources state — registry to package directory, package to routine, option to entry point, tag to tag, tag to the global it reads — and an arrow is drawn only where a citation or a CSV column shows it. The three diagrams answer three questions in that order: how the export is layered and where the ported option sits inside it, what the IFCAP slice that carries the option is made of, and what one session of the option does from the menu to the exit input.

The boundary is fixed by the other artifacts of the set. The routine text and the namespace convention are artifact 02's, cited here and not repeated; the routine-to-routine call graph and the option closures are artifact 05's, and the closure figures quoted here are the measurement batch's, cited not recomputed; the per-interface catalogue is artifact 06's, and diagram 1 draws the interface layer and links there rather than enumerating 34 exports a second time; the business rules are artifact 07's and the security review is artifact 08's. A target-state architecture, a deployment topology, a performance characteristic and the session of any option other than the ported one are outside this document, and section 5 states each of them once as a deliberate omission.

## Sources read

Every source in this table was read directly in the checkout during this run. "Selected lines" means the citation lines only, re-read with `sed -n` before they were written down; the two artifacts named in the last two rows were read for their headings and for the sections that settle the interface and routine layers.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The package registry | `Packages.csv` | read directly: the header row and a count of the rows with a non-empty first field | the registry node of diagram 1 and the registered-package total | VERIFIED |
| The package inventory CSV | `blueprint/understand/data/packages.csv` | read directly: the header, the rows for the seven named packages and the `TOTAL` rows at `blueprint/understand/data/packages.csv:238-247` | every repository total in diagram 1 and the IFCAP totals in diagram 2 | VERIFIED |
| The option census CSV | `blueprint/understand/data/options.csv` | read directly: the header, the row for option 1901 at `blueprint/understand/data/options.csv:95` and the row for option 10270 at `blueprint/understand/data/options.csv:838` | the option layer of diagram 2 | VERIFIED |
| The option-closure CSV | `blueprint/understand/data/closures.csv` | read directly: the header and the row for option 1901 at `blueprint/understand/data/closures.csv:86` | the closure figures quoted for the ported option | VERIFIED |
| The call-edge CSV | `blueprint/understand/data/call-edges.csv` | read directly: the header and the rows whose caller is one of the five ported routines | the routine-to-routine arrows of diagram 2 | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly: selected lines at `Packages/Kernel/Globals/19+OPTION.zwr:14462`, `Packages/Kernel/Globals/19+OPTION.zwr:14687-14693` and `Packages/Kernel/Globals/19+OPTION.zwr:81148-81154` | the menu row and the two option records of diagram 2 | VERIFIED |
| The ported option's routines | `Packages/IFCAP/Routines/PRCHRPT.m`, `Packages/IFCAP/Routines/PRCHPAT.m`, `Packages/IFCAP/Routines/PRCHDP1.m`, `Packages/IFCAP/Routines/PRCHDP2.m`, `Packages/IFCAP/Routines/PRCFSITE.m` | read directly: the five line counts and every cited line | every arrow of diagram 3 and every file read of diagram 2 | VERIFIED |
| The loopback bridge | `rust/ifcap-po-inquiry/src/bridge.rs` | read directly: selected lines at `rust/ifcap-po-inquiry/src/bridge.rs:1205`, `rust/ifcap-po-inquiry/src/bridge.rs:1213`, `rust/ifcap-po-inquiry/src/bridge.rs:1223-1227` and `rust/ifcap-po-inquiry/src/bridge.rs:1268-1281` | the bridge and static-file nodes of diagram 1 | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly: selected lines at `rust/ifcap-po-inquiry/SPEC.md:70-104`, `rust/ifcap-po-inquiry/SPEC.md:249` and `rust/ifcap-po-inquiry/SPEC.md:981` | the call tree diagram 3 restates and the fixture provenance of diagram 1 | VERIFIED |
| The crate root | `rust/ifcap-po-inquiry/src/lib.rs` | read directly: `rust/ifcap-po-inquiry/src/lib.rs:13-18` and `rust/ifcap-po-inquiry/src/lib.rs:20-21` | the module list and the public re-exports of the modernisation node | VERIFIED |
| The data dictionary export | `Packages/VA FileMan/Globals/DD.zwr` | read directly: the line count and `Packages/VA FileMan/Globals/DD.zwr:1` | the dictionary node of diagram 1 | VERIFIED |
| Artifact 06, the interface catalogue | `blueprint/understand/06-api-and-integration-catalog.md` | read directly: the heading list and sections 1.1 to 1.3 | which interface families have a registry export behind them, and where each registry sits | VERIFIED |
| Artifact 02, the codebase technical documentation | `blueprint/understand/02-codebase-technical-documentation.md` | read directly: the heading list and sections 1.1 to 3.3 | the routine layout and the namespace convention of the routine layer | VERIFIED |

## How produced

The node sets come from the measurement batch's CSVs and from citations, and no diagram asserts a node that the CSVs or a live citation does not support. Each layer's size is quoted from `blueprint/understand/data/packages.csv`'s `TOTAL` rows rather than recounted; each option record is quoted from `blueprint/understand/data/options.csv`; the closure of the ported option is quoted from `blueprint/understand/data/closures.csv`; and each arrow that is not a CSV relationship is a `routine.m:line` or `path:line` citation that opens to a non-empty line. A node with no evidence was removed rather than footnoted, which is why diagram 2 draws six file nodes and not the `137` files the registry lists for the package (`blueprint/understand/data/packages.csv:77`).

| Step | Method | Result | Tag |
|---|---|---|---|
| Node set | every node named in a diagram is a path, an option record, a CSV row or a crate item | each layered diagram's evidence table has one row per node it draws, the session diagram's table has one row per step, and the counts are stated in section 4 | VERIFIED |
| Layer sizes | quoted from the `TOTAL` rows of `blueprint/understand/data/packages.csv` and from the per-package rows of the seven named packages | `177` package directories, `175` with a `Routines/` folder, `39,621` routine files, `4,192,997` lines of M, `3,155` global exports | VERIFIED |
| Option rows | quoted from `blueprint/understand/data/options.csv`, columns `ien`, `name`, `type`, `entry_action`, `action`, `entry_routine`, `entry_tag` | two option records drawn, menu 1883 above option 1901 | VERIFIED |
| Arrows | each arrow traced to a citation, a CSV column or an option field, and labelled where its direction is not self-evident | every relationship a diagram draws appears in its edge table, with the arrows it covers named in the row | VERIFIED |
| Render | each `mermaid` block rendered with `mmdc` 12.2.0 against the host's Chrome before it was committed | three blocks, three successes, recorded in section 4 | VERIFIED |

## Assumptions

- A package directory under `Packages/` is the unit of the package layer, and the diagram groups the directories it does not name rather than drawing each one: `177` directories exist on disk, `205` package names are registered, and a drawing of `177` boxes would carry no information a reader could use. — VERIFIED
- The registered-package count is the number of rows of `Packages.csv` whose first field is non-empty: `awk -F, 'NR>1 && $1!=""' Packages.csv | wc -l` returns `205`, and the same command on the first field alone returns `205` distinct names, although the file itself is `3216` lines long because a package's file and prefix lists wrap across rows. — INFERRED
- The closure figures `blueprint/understand/data/closures.csv` gives for option 1901 — `207` routines and `21,534` lines at `depth_limit` `3` — are a depth-limited mechanical closure over called routines, not the exercised call tree; the exercised tree is the contract set of `rust/ifcap-po-inquiry/SPEC.md:249`, five routines and `455` lines of M, and diagram 2 draws that tree. — VERIFIED
- The interface layer is drawn as four surfaces because artifact 06 lists the families and finds a registry export behind each: the RPC Broker registry and its transport global, the HL7 exports, the Web Services Client exports and the VistALink listener exports. A family with no export behind it would not be drawn. — VERIFIED
- The node labelled `file 410` rests on one read of `^PRCS(410,` inside the display at `Packages/IFCAP/Routines/PRCHDP2.m:22`; it is not one of the files the order lookup reads, and the diagram places it under the display tag for that reason. — VERIFIED
- The crate's six modules are the declarations at `rust/ifcap-po-inquiry/src/lib.rs:13-18`, five of them public and `mumps` private, and the crate's public surface is the two re-export lines at `rust/ifcap-po-inquiry/src/lib.rs:20-21`. — VERIFIED
- Rendering is Mermaid 11 syntax as `mmdc` 12.2.0 implements it on this host; a block that renders there can still render differently in another Mermaid version, so section 4 names the version that was used. — INFERRED
- The figures in the diagrams are the layer sizes, not per-node inventories: a node's label carries the count of what it stands for, and artifact 01 holds the per-package rows that make up each count. — VERIFIED

## Open questions

- Which global roots the IFCAP routines write. `blueprint/understand/data/call-edges.csv` records routine-to-routine edges in seven columns and holds no global column, so diagram 2 marks a file node read only where a citation shows the read and makes no claim about writes anywhere in the slice; the read-and-written classification of global roots is artifact 05's subject, and this document does not anticipate it. — NOT VERIFIED
- Whether any IFCAP entry point is reachable through the RPC Broker. No routine under `Packages/IFCAP/Routines/` names `^XWB` (`grep -l '\^XWB' Packages/IFCAP/Routines/*.m | wc -l` returns `0`), so the interface layer shows the Broker surface and no IFCAP edge into it, which is an absence of evidence rather than proof that no Broker entry exists. — NOT VERIFIED
- Whether the delivery-order variant of option 10270 has a path in this tree. The option record is drawn, because it exists at `Packages/Kernel/Globals/19+OPTION.zwr:81148-81154`, but the branch it adds selects the index named at `Packages/IFCAP/Routines/PRCHPAT.m:80` and no such cross-reference is defined on file 442 in the dictionary export (`grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" | grep -c 'APCD'` returns `0`), so the variant's own branch is not drawn as a path. — VERIFIED
- Whether every package directory's `Globals/` folder is complete against the file numbers the registry lists for it. `Packages.csv` lists file numbers and `blueprint/understand/data/packages.csv` counts the exports beside each directory, and the two are not reconciled here; artifact 01 records the per-package counts and artifact 05 the dependencies. — NOT VERIFIED
- Which routine reaches a given global root first on a path outside the ported option. Only the five routines of the ported option were read line by line in this run, and every file read drawn in diagram 2 comes from those five. — VERIFIED

## 1 Diagram 1 — the VistA export in six layers

The export is a file tree, and its layers are the folders that hold it: a registry that names the packages, one directory per package, one routine file per routine, the dictionary and the global exports beside the routines, the interfaces those routines are entered through, and the Rust crate that reads a copy of this tree. The diagram draws one box per package the rest of the blueprint leans on and groups the remainder, because the package layer's content is its count and not its list; artifact 01 holds the list. The interface layer is drawn and labelled here as one layer; [artifact 06](06-api-and-integration-catalog.md) enumerates every interface, its registry export and its direction, and this document does not repeat that enumeration.

```mermaid
flowchart TB
    subgraph L1["1 Registry"]
        REG["Packages.csv — 205 registered package rows"]
    end
    subgraph L2["2 Package layer — directories under Packages/"]
        PKG_IFCAP["Packages/IFCAP"]
        PKG_KERNEL["Packages/Kernel"]
        PKG_FM["Packages/VA FileMan"]
        PKG_HL7["Packages/Health Level Seven"]
        PKG_WSC["Packages/Web Services Client"]
        PKG_BROKER["Packages/RPC Broker"]
        PKG_VL["Packages/VistALink"]
        PKG_REST["the package directories this diagram does not name, grouped"]
    end
    subgraph L3["3 Routine layer — Routines/ folders"]
        RTN["39621 routine files and 4192997 lines of M, named by namespace prefix"]
        RTN_IFCAP["Packages/IFCAP/Routines — 1640 files and 118645 lines"]
    end
    subgraph L4["4 Data dictionary and globals"]
        DICT["DD.zwr — the data dictionary, 864261 lines"]
        OPT["19+OPTION.zwr — the option register"]
        GLOB["3155 global exports under the Globals/ folders"]
    end
    subgraph L5["5 Interface layer — enumerated in artifact 06"]
        IF_RPC["RPC Broker — registry and transport global"]
        IF_HL7["HL7 — logical links and the 771 table family"]
        IF_WS["Web services — 18.02, 18.12 and 18.13"]
        IF_VL["VistALink — listener configuration and message types"]
    end
    subgraph L6["6 Modernisation component — rust/ifcap-po-inquiry"]
        RUST["the crate's six modules"]
        FIXT["ZWR fixture worlds under tests/fixtures/"]
        EVID["evidence corpus under tests/golden/ifcap/"]
        BRIDGE["loopback HTTP bridge"]
        FRONT["frontend/ static files"]
    end
    REG -->|registers a directory| PKG_IFCAP
    REG -->|registers a directory| PKG_KERNEL
    REG -->|registers a directory| PKG_FM
    REG -->|registers a directory| PKG_HL7
    REG -->|registers a directory| PKG_WSC
    REG -->|registers a directory| PKG_BROKER
    REG -->|registers a directory| PKG_VL
    REG -->|registers a directory| PKG_REST
    PKG_IFCAP -->|holds its routines| RTN_IFCAP
    PKG_KERNEL -->|holds its routines| RTN
    PKG_FM -->|holds its routines| RTN
    PKG_HL7 -->|holds its routines| RTN
    PKG_WSC -->|holds its routines| RTN
    PKG_BROKER -->|holds its routines| RTN
    PKG_VL -->|holds its routines| RTN
    PKG_REST -->|holds its routines| RTN
    RTN_IFCAP -->|its tags are called from other packages| RTN
    OPT -->|names an entry point that lives in a routine| RTN
    RTN -->|reads and writes the globals its package registers| GLOB
    RTN_IFCAP -->|reads the files the dictionary defines| GLOB
    DICT -->|defines every file whose data an export holds| GLOB
    GLOB -->|copied into the fixtures the crate loads| FIXT
    RUST -->|loads through src/store.rs| FIXT
    RUST -->|its transcripts are compared against the captures| EVID
    BRIDGE -->|serves sessions through| RUST
    BRIDGE -->|serves| FRONT
    IF_RPC -->|invokes a tagged entry point that lives in a routine| RTN
    IF_HL7 -->|messages are processed by| RTN
    IF_WS -->|requests are handled by| RTN
    IF_VL -->|requests are handled by| RTN
    IF_RPC -->|its registry is itself an export| GLOB
    RUST -->|reproduces one option of| RTN_IFCAP
```

### 1.1 Nodes of diagram 1 and the evidence behind each one

| Node | What it represents | Evidence | Tag |
|---|---|---|---|
| `REG` | the package registry: `205` registered package names in `Packages.csv` | `Packages.csv:1` is the seven-column header, and `awk -F, 'NR>1 && $1!=""' Packages.csv \| wc -l` returns `205`; `blueprint/understand/data/packages.csv:244` records the metric `package_dirs_registered` | VERIFIED |
| `PKG_IFCAP` | the IFCAP package directory, which is the whole of diagram 2 | `blueprint/understand/data/packages.csv:77`, the `PACKAGE,IFCAP` row | VERIFIED |
| `PKG_KERNEL` | the Kernel package directory, which holds the option register | `blueprint/understand/data/packages.csv:89`, the `PACKAGE,KERNEL` row | VERIFIED |
| `PKG_FM` | the VA FileMan directory, which holds the data dictionary | `blueprint/understand/data/packages.csv:178`, the `PACKAGE,VA FILEMAN` row; `Packages/VA FileMan/Globals/DD.zwr:1` | VERIFIED |
| `PKG_HL7` | the Health Level Seven package directory, whose prefix is `HL` | `blueprint/understand/data/packages.csv:70`, the `PACKAGE,HEALTH LEVEL SEVEN` row | VERIFIED |
| `PKG_WSC` | the Web Services Client package directory, whose prefix is `XOBW` | `blueprint/understand/data/packages.csv:202`, the `PACKAGE,WEB SERVICES CLIENT` row | VERIFIED |
| `PKG_BROKER` | the RPC Broker package directory, whose prefix is `XWB` and whose registry files are `8994` and `8994.1` | `blueprint/understand/data/packages.csv:157`, the `PACKAGE,RPC BROKER` row | VERIFIED |
| `PKG_VL` | the VistALink package directory, whose prefix is `XOBV` and whose registry files are `18.03` to `18.05` | `blueprint/understand/data/packages.csv:195`, the `PACKAGE,VISTALINK` row | VERIFIED |
| `PKG_REST` | the package directories the diagram does not name | `blueprint/understand/data/packages.csv:243` records the metric `package_dirs_on_disk`, and `ls -d Packages/*/ \| wc -l` returns the same count | VERIFIED |
| `RTN` | the routine layer as a whole, whose routines are named by namespace prefix | `blueprint/understand/data/packages.csv:246` records `routine_files`, `:242` records `lines_of_m`; the namespace census is [artifact 02](02-codebase-technical-documentation.md)'s section 2 | VERIFIED |
| `RTN_IFCAP` | the IFCAP `Routines/` folder | `blueprint/understand/data/packages.csv:241` records `ifcap_routine_files`, `:240` records `ifcap_lines_of_m`, and `cat Packages/IFCAP/Routines/*.m \| wc -l` returns the same line count | VERIFIED |
| `DICT` | the FileMan data dictionary export | `wc -l "Packages/VA FileMan/Globals/DD.zwr"` returns `864261` (derivation: that `wc -l` count), and `Packages/VA FileMan/Globals/DD.zwr:1` carries the export header | VERIFIED |
| `OPT` | the option register global | `Packages/Kernel/Globals/19+OPTION.zwr:1` carries the export header, and option 1901 is the record at `Packages/Kernel/Globals/19+OPTION.zwr:14687-14693` | VERIFIED |
| `GLOB` | every global export in the tree | `blueprint/understand/data/packages.csv:239` records the metric `global_exports`, and `find Packages -path "*/Globals/*.zwr" \| wc -l` returns the same count | VERIFIED |
| `IF_RPC` | the RPC Broker surface | `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr:1` and `Packages/RPC Broker/Globals/8994.5+REMOTE APPLICATION.zwr` are present; the families and their entry counts are artifact 06's section 1.2 | VERIFIED |
| `IF_HL7` | the HL7 surface | `Packages/Health Level Seven/Globals/870+HL LOGICAL LINK.zwr` and `Packages/Health Level Seven/Globals/771+HL7 APPLICATION PARAMETER.zwr` are present; artifact 06's section 1.2 counts them | VERIFIED |
| `IF_WS` | the web-service surface | `Packages/Web Services Client/Globals/18.02+WEB SERVICE.zwr` is present, beside the `18.12` and `18.13` exports of the same folder | VERIFIED |
| `IF_VL` | the VistALink surface | `Packages/VistALink/Globals/18.03+VISTALINK LISTENER CONFIGURATION.zwr:1` carries the export header, beside the `18.04` and `18.05` exports | VERIFIED |
| `RUST` | the crate's six modules, five of them public | `rust/ifcap-po-inquiry/src/lib.rs:13-18` declares `bridge`, `corpus`, `golden`, `inquiry`, `mumps` and `store`, and `rust/ifcap-po-inquiry/src/lib.rs:20-21` is its public surface | VERIFIED |
| `FIXT` | the fixture worlds the crate loads | `ls rust/ifcap-po-inquiry/tests/fixtures/ifcap/` lists the twelve supporting export copies and `cases.zwr`, which `rust/ifcap-po-inquiry/SPEC.md:981` describes | VERIFIED |
| `EVID` | the captured evidence the crate is compared against | `ls rust/ifcap-po-inquiry/tests/golden/ifcap/` lists `GC-01` to `GC-05`, `corpus`, `state` and `README.md` | VERIFIED |
| `BRIDGE` | the loopback HTTP bridge | `rust/ifcap-po-inquiry/src/bridge.rs:1205` is the request router; the loopback refusal is the same file's `parse_head` | VERIFIED |
| `FRONT` | the static files the bridge serves | `rust/ifcap-po-inquiry/src/bridge.rs:1223-1227` is the exact-match list of `index.html`, `style.css` and `app.js` | VERIFIED |

### 1.2 What each direction in diagram 1 means

| Arrows | What the direction means | Evidence | Tag |
|---|---|---|---|
| `REG` to the eight package nodes | the registry names a directory; the reverse direction is the discrepancy the CSV records for a registered package with no directory on disk | `blueprint/understand/data/packages.csv:238` records the metric `directories_unregistered_on_disk` | VERIFIED |
| package nodes to `RTN` and `RTN_IFCAP` | a package directory holds its own `Routines/` folder | `blueprint/understand/data/packages.csv:247` records `routines_dirs_on_disk`; `:243` records `package_dirs_on_disk` | VERIFIED |
| `RTN_IFCAP` to `RTN` | an IFCAP routine's tags are called from routines filed under other packages | `blueprint/understand/data/call-edges.csv`, columns `caller_package` and `callee_package` | VERIFIED |
| `OPT` to `RTN` | an option record's node 25 names a `TAG^ROUTINE` entry point, and the tag lives in a routine file | `Packages/Kernel/Globals/19+OPTION.zwr:14691` carries `EN3^PRCHRPT` for option 1901 | VERIFIED |
| `RTN` and `RTN_IFCAP` to `GLOB` | a routine reads and writes the globals its package registers | `blueprint/understand/data/packages.csv`, column `globals_registered`; `Packages/IFCAP/Routines/PRCHDP1.m:4` is a read of `^PRC(442,` | VERIFIED |
| `DICT` to `GLOB` | the dictionary defines the files whose data the exports hold, so the export names follow the dictionary | `Packages/VA FileMan/Globals/DD.zwr:1`, and the export file names carry the file number and the file's name | VERIFIED |
| `GLOB` to `FIXT` | the fixtures are copies of export files | `rust/ifcap-po-inquiry/SPEC.md:981` names the twelve supporting fixtures as eleven export copies and `200.zwr` | VERIFIED |
| `RUST` to `FIXT` | the crate loads ZWR files through one module and no other | `rust/ifcap-po-inquiry/src/lib.rs:18` declares `store`, and the crate's module list carries no second loader | VERIFIED |
| `RUST` to `EVID` | the harness compares the crate's transcripts with the captures | `ls rust/ifcap-po-inquiry/tests/` lists `equivalence.rs`, the target that writes `REPORT.md` | VERIFIED |
| `BRIDGE` to `RUST` | the bridge's session routes call the crate's inquiry | `rust/ifcap-po-inquiry/src/bridge.rs:1280` maps the `rust` backend to `rust_session` | VERIFIED |
| `BRIDGE` to `FRONT` | the bridge serves three static files and refuses every other path | `rust/ifcap-po-inquiry/src/bridge.rs:1223-1227` | VERIFIED |
| the four `IF_*` nodes to `RTN` | an interface surface's entry point is a `TAG^ROUTINE` in a routine file | `grep -l '\^XWB' Packages/IFCAP/Routines/*.m \| wc -l` returns `0`, so this diagram draws the surface and no IFCAP edge into it | VERIFIED |
| `IF_RPC` to `GLOB` | the RPC registry is itself a global export | `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr:1` | VERIFIED |
| `RUST` to `RTN_IFCAP` | the crate reproduces one option's entry chain and nothing else | `rust/ifcap-po-inquiry/src/lib.rs:1-2` names the ported option and its action `EN3^PRCHRPT` | VERIFIED |


## 2 Diagram 2 — the IFCAP slice and the one ported option

The IFCAP slice is one package directory with `1,640` routines in `118,645` lines of M and `144` global exports (`blueprint/understand/data/packages.csv:77`). Onto that slice the diagram places the option layer the register holds, the entry chain of the one option this run's port covers, and the six files that chain reads. The chain is the exercised one: `rust/ifcap-po-inquiry/SPEC.md:249` gives one contract per `TAG^ROUTINE` reached from `EN3^PRCHRPT`, five routines and `455` lines of M, and that is what the diagram draws. The mechanical closure in `blueprint/understand/data/closures.csv:86` is a different measurement — `207` routines and `21,534` lines at its depth limit — and it is quoted here rather than drawn, because a closure is a count and a call tree is a path.

```mermaid
flowchart TB
    subgraph M1["Option layer — the Kernel option register"]
        MENU1883["menu 1883 PRCH PURCHASE, type M"]
        OPT1901["option 1901 PRCH DISPLAY PO, type R"]
        OPT10270["option 10270 PRCH DISPLAY DELIVERY ORDER, type R, entry action S PRCHDELV=1"]
    end
    subgraph S1["Packages/IFCAP"]
        RTN_IFCAP["Routines/ — 1640 files and 118645 lines"]
        GEXP["Globals/ — 144 exports"]
    end
    subgraph P1["The ported option's exercised entry chain"]
        EN3["EN3^PRCHRPT — option entry and display loop"]
        ST["ST^PRCHRPT — site context"]
        SITE["^PRCFSITE — station prompt"]
        LOOKUP["EN3^PRCHPAT — order lookup set-up"]
        DIC["IX^DIC on the C index of file 442"]
        DP1["^PRCHDP1 — page-one header"]
        DP2["^PRCHDP2 — halt prompt and item loop"]
    end
    subgraph F1["Files the entry chain reads"]
        F442["file 442 — ^PRC(442,)"]
        F440["file 440 — ^PRC(440,)"]
        F4423["file 442.3 — ^PRCD(442.3,)"]
        F4425["file 442.5 — ^PRCD(442.5,)"]
        F410["file 410 — ^PRCS(410,)"]
        F411["file 411 — ^PRC(411,)"]
    end
    MENU1883 -->|"holds option 1901 as a menu item"| OPT1901
    OPT1901 -->|"its node 25 action"| EN3
    OPT10270 -->|"its node 25 action, the same entry point"| EN3
    EN3 -->|"runs ST first"| ST
    ST -->|"D ^PRCFSITE"| SITE
    SITE -->|"returns to the display loop"| EN3
    EN3 -->|"EN30 calls PO"| LOOKUP
    LOOKUP -->|"D IX^DIC"| DIC
    DIC -->|"returns PRCHPO"| LOOKUP
    EN3 -->|"S D0=PRCHPO"| DP1
    DP1 -->|"G ^PRCHDP2"| DP2
    DP2 -->|"the exit input returns to the order prompt"| EN3
    LOOKUP --> F4423
    LOOKUP --> F442
    DP1 --> F442
    DP1 --> F440
    DP1 --> F411
    DP1 --> F4425
    DP2 --> F410
    RTN_IFCAP -->|"contains"| EN3
    RTN_IFCAP -->|"contains"| ST
    RTN_IFCAP -->|"contains"| SITE
    RTN_IFCAP -->|"contains"| LOOKUP
    RTN_IFCAP -->|"contains"| DP1
    RTN_IFCAP -->|"contains"| DP2
    GEXP -->|"exports the globals of"| F442
    GEXP -->|"exports the globals of"| F440
    GEXP -->|"exports the globals of"| F4423
    GEXP -->|"exports the globals of"| F4425
    GEXP -->|"exports the globals of"| F411
    GEXP -->|"exports the globals of"| F410
```

### 2.1 Nodes of diagram 2 and the evidence behind each one

| Node | What it represents | Evidence | Tag |
|---|---|---|---|
| `MENU1883` | the `PRCH PURCHASE` menu, option 1883 of type `M` | `Packages/Kernel/Globals/19+OPTION.zwr:14455` is its zero node, whose type piece is `M`; `blueprint/understand/data/options.csv:1` gives the columns the row is read by | VERIFIED |
| `OPT1901` | option 1901 `PRCH DISPLAY PO`, type `R`, action `EN3^PRCHRPT`, empty entry action | `Packages/Kernel/Globals/19+OPTION.zwr:14687-14693`; `blueprint/understand/data/options.csv:95` carries the same seven fields | VERIFIED |
| `OPT10270` | option 10270 `PRCH DISPLAY DELIVERY ORDER`, type `R`, entry action `S PRCHDELV=1`, action `EN3^PRCHRPT` | `Packages/Kernel/Globals/19+OPTION.zwr:81148-81154`; `blueprint/understand/data/options.csv:838` | VERIFIED |
| `RTN_IFCAP` | the IFCAP `Routines/` folder | `blueprint/understand/data/packages.csv:77`, columns `routine_count` and `lines_of_m` | VERIFIED |
| `GEXP` | the IFCAP `Globals/` folder | `blueprint/understand/data/packages.csv:77`, column `globals_export_count`; `ls Packages/IFCAP/Globals/ \| wc -l` returns the same count | VERIFIED |
| `EN3` | `EN3^PRCHRPT`, the option entry and the display loop that re-asks the order prompt | `Packages/IFCAP/Routines/PRCHRPT.m:70-75` | VERIFIED |
| `ST` | `ST^PRCHRPT`, which sets `PRCF("X")` and calls the site routine | `Packages/IFCAP/Routines/PRCHRPT.m:5-7` | VERIFIED |
| `SITE` | `^PRCFSITE`, which resolves the station and fiscal year and prompts for a station when the site has divisions | `Packages/IFCAP/Routines/PRCFSITE.m:18` | VERIFIED |
| `LOOKUP` | `EN3^PRCHPAT`, the order lookup set-up: the `DIC` open on file 442, the index choice and the screen | `Packages/IFCAP/Routines/PRCHPAT.m:78-83` | VERIFIED |
| `DIC` | `IX^DIC`, the FileMan lookup the slice calls | `Packages/IFCAP/Routines/PRCHPAT.m:83` | VERIFIED |
| `DP1` | `^PRCHDP1`, the page-one header: order number, status, vendor, ship-to and the three FCP rows | `Packages/IFCAP/Routines/PRCHDP1.m:4` | VERIFIED |
| `DP2` | `^PRCHDP2`, the halt prompt, the column header and the item loop | `Packages/IFCAP/Routines/PRCHDP2.m:10-11` | VERIFIED |
| `F442` | file 442, the procurement and accounting transaction record | `Packages/IFCAP/Routines/PRCHDP1.m:4`; the export `Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr` is present | VERIFIED |
| `F440` | file 440, the vendor record | `Packages/IFCAP/Routines/PRCHDP1.m:18`; `Packages/IFCAP/Globals/440+VENDOR.zwr` is present | VERIFIED |
| `F4423` | file 442.3, the purchase-order status record whose name field the display prints | `Packages/IFCAP/Routines/PRCHPAT.m:83`; `Packages/IFCAP/Globals/442.3+PURCHASE ORDER STATUS.zwr` is present | VERIFIED |
| `F4425` | file 442.5, the method-of-payment record | `Packages/IFCAP/Routines/PRCHDP1.m:16`; `Packages/IFCAP/Globals/442.5+PAT TYPE.zwr` is present | VERIFIED |
| `F410` | file 410, the transaction record the display reads for its transaction-number line | `Packages/IFCAP/Routines/PRCHDP2.m:22`; `Packages/IFCAP/Globals/410+CONTROL POINT ACTIVITY.zwr` is present | VERIFIED |
| `F411` | file 411, the site parameter and receiving-location records | `Packages/IFCAP/Routines/PRCFSITE.m:14` and `Packages/IFCAP/Routines/PRCHDP1.m:12`; `Packages/IFCAP/Globals/411+ADMIN. ACTIVITY SITE PARAMETER.zwr` is present | VERIFIED |

### 2.2 What each direction in diagram 2 means

| Arrows | What the direction means | Evidence | Tag |
|---|---|---|---|
| `MENU1883` to `OPT1901` | a menu holds its items as numbered children of node 10, and this one holds option 1901 | `Packages/Kernel/Globals/19+OPTION.zwr:14462` is `^DIC(19,1883,10,6,0)="1901^^7"` | VERIFIED |
| `OPT1901` and `OPT10270` to `EN3` | an option's node 25 names the `TAG^ROUTINE` the menu system transfers control to | `Packages/Kernel/Globals/19+OPTION.zwr:14691` and `Packages/Kernel/Globals/19+OPTION.zwr:81153` both read `EN3^PRCHRPT` | VERIFIED |
| `EN3` to `ST`, `ST` to `SITE`, `SITE` to `EN3` | the entry tag runs the site routine first and the display loop then begins | `Packages/IFCAP/Routines/PRCHRPT.m:71` calls `D ^PRCFSITE` through the `ST` label at `Packages/IFCAP/Routines/PRCHRPT.m:5-6`, and `Packages/IFCAP/Routines/PRCHRPT.m:72` is the loop `EN30 D PO` | VERIFIED |
| `EN3` to `LOOKUP`, `LOOKUP` to `DIC`, `DIC` to `LOOKUP` | the prompt tag hands the lookup to `EN3^PRCHPAT`, which opens the file and calls `IX^DIC`, and the lookup's `Y` becomes `PRCHPO` | `Packages/IFCAP/Routines/PRCHRPT.m:13`; `Packages/IFCAP/Routines/PRCHPAT.m:83` | VERIFIED |
| `EN3` to `DP1` and `DP1` to `DP2` | a found order is displayed, page one first and the item list through `G ^PRCHDP2` | `Packages/IFCAP/Routines/PRCHRPT.m:74`; `Packages/IFCAP/Routines/PRCHDP1.m:64` | VERIFIED |
| `DP2` to `EN3` | the exit input ends the item loop and the display loop asks for another order | `Packages/IFCAP/Routines/PRCHDP2.m:41` reads the exit input; `Packages/IFCAP/Routines/PRCHRPT.m:75` is `G EN30` | VERIFIED |
| `LOOKUP` to `F442` and `F4423` | the lookup screens and searches file 442, and reads the status name of the record it found | `Packages/IFCAP/Routines/PRCHPAT.m:79` and `Packages/IFCAP/Routines/PRCHPAT.m:83` | VERIFIED |
| `DP1` to `F442`, `F440`, `F411`, `F4425` | the page-one header reads the order, the vendor, the site and the payment record | `Packages/IFCAP/Routines/PRCHDP1.m:4`, `Packages/IFCAP/Routines/PRCHDP1.m:18`, `Packages/IFCAP/Routines/PRCHDP1.m:12` and `Packages/IFCAP/Routines/PRCHDP1.m:16` | VERIFIED |
| `DP2` to `F410` | the transaction-number line reads file 410 through `^PRCS(410,` | `Packages/IFCAP/Routines/PRCHDP2.m:22` | VERIFIED |
| `RTN_IFCAP` to the six IFCAP chain nodes | the six IFCAP routines of the chain are files in the `Routines/` folder, and `IX^DIC` is FileMan's own, called rather than held | `ls Packages/IFCAP/Routines/PRCHRPT.m Packages/IFCAP/Routines/PRCFSITE.m Packages/IFCAP/Routines/PRCHPAT.m Packages/IFCAP/Routines/PRCHDP1.m Packages/IFCAP/Routines/PRCHDP2.m` | VERIFIED |
| `GEXP` to the six file nodes | each file the chain reads has an export in `Packages/IFCAP/Globals/` named after its number and name | `ls Packages/IFCAP/Globals/` lists `410`, `411`, `440`, `442`, `442.3` and `442.5` exports | VERIFIED |

### 2.3 The two records the option layer and the display rest on

The option node is the register's own record, and the display node is the routine's own block. Both are quoted as they stand, because the diagram's shape rests on them.

`Packages/Kernel/Globals/19+OPTION.zwr:14687-14693`, option 1901:

```text
^DIC(19,1901,0)="PRCH DISPLAY PO^Purchase Order Display^^R^11740^^^^^^^"
^DIC(19,1901,1,0)="^^1^1^2870324^^"
^DIC(19,1901,1,1,0)="Display Purchase Order information on the current device"
^DIC(19,1901,20)=""
^DIC(19,1901,25)="EN3^PRCHRPT"
^DIC(19,1901,99)="55602,37743"
^DIC(19,1901,"U")="PURCHASE ORDER DISPLAY"
```

The fourth piece of the zero node is the type `R`, node 20 is empty, so the option carries no entry action, and node 25 is the action `EN3^PRCHRPT` — the facts the `OPT1901` row and the `OPT1901`-to-`EN3` arrow rest on. — VERIFIED

`Packages/IFCAP/Routines/PRCHRPT.m:70-75`, the display entry:

```text
EN3 ;DISPLAY P.O.
 D ST
EN30 D PO Q:'$D(PRCHPO)
 I X<10 W $C(7),">>> Status makes this record non-specifiable here."
 S D0=PRCHPO D ^PRCHDP1,K
 G EN30
```

The block is the whole of the entry tag: it sets the site context through `ST`, prompts and looks up through `PO`, refuses a status below 10 with the bell and its message, displays through `^PRCHDP1`, and returns to the prompt — the facts the `EN3`, `EN3`-to-`ST`, `EN3`-to-`LOOKUP`, `EN3`-to-`DP1` and `DP2`-to-`EN3` rows rest on. — VERIFIED

`Packages/Kernel/Globals/19+OPTION.zwr:81148-81154`, option 10270:

```text
^DIC(19,10270,0)="PRCH DISPLAY DELIVERY ORDER^Display Delivery Order^^R^11740^^^^^^^^^1^1"
^DIC(19,10270,1,0)="^^1^1^2960829^^^"
^DIC(19,10270,1,1,0)="This option is to display delivery orders."
^DIC(19,10270,15)="K PRCHDELV"
^DIC(19,10270,20)="S PRCHDELV=1"
^DIC(19,10270,25)="EN3^PRCHRPT"
^DIC(19,10270,"U")="DISPLAY DELIVERY ORDER"
```

Option 10270 is drawn as an option record because the record exists: node 20 sets `PRCHDELV` and node 25 names the same entry point as option 1901. The branch those two facts switch on — the `D` screen on node 23 piece 11 at `Packages/IFCAP/Routines/PRCHRPT.m:11` and the index named at `Packages/IFCAP/Routines/PRCHPAT.m:80` — is not drawn as a path, because the index it selects has no definition on file 442 in the dictionary export (`grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" | grep -c 'APCD'` returns `0`). The absence is recorded in the open questions above, and the branch is the subject of the plan set rather than of this drawing. — VERIFIED

## 3 Diagram 3 — one session of the ported option

Diagram 3 walks one session of option 1901 from the menu to the exit input, and it is drawn from the M source and not from the Rust port: the entry tag, the site routine, the prompt tag, the lookup set-up, the FileMan lookup, the page-one display and the item list, in that order. `rust/ifcap-po-inquiry/SPEC.md:70-104` restates the same call order as a contract table, one row per `TAG^ROUTINE`, and diagram 3 draws the order that table gives.

```mermaid
sequenceDiagram
    autonumber
    participant MENU as Menu 1883 PRCH PURCHASE
    participant EN3 as EN3^PRCHRPT
    participant ST as ST^PRCHRPT
    participant SITE as ^PRCFSITE
    participant PO as PO^PRCHRPT
    participant PAT as EN3^PRCHPAT
    participant DIC as IX^DIC
    participant DP1 as ^PRCHDP1
    participant DP2 as ^PRCHDP2
    MENU->>EN3: select option 1901, whose node 25 action is EN3^PRCHRPT
    EN3->>ST: the entry tag runs ST
    ST->>SITE: D ^PRCFSITE
    SITE->>SITE: write the station prompt when the site has divisions
    SITE-->>ST: PRC of SITE and PRC of FY resolved from file 411
    ST-->>EN3: return
    EN3->>PO: EN30 D PO
    PO->>PAT: the prompt text is passed on and the lookup runs
    PAT->>DIC: D IX^DIC on the C index of file 442
    DIC-->>PAT: Y and its zero node
    PAT-->>PO: PRCHPO set from Y
    PO->>DP1: S D0=PRCHPO D ^PRCHDP1
    DP1->>DP1: open the HOME device and write the page-one header
    DP1->>DP2: G ^PRCHDP2
    DP2->>DP2: write the column header and one line per item
    DP2->>DP2: read the exit input at the halt prompt
    DP2-->>PO: the exit input ends the item loop
    PO-->>EN3: the order prompt is written again
```

### 3.1 Steps of diagram 3 and the evidence behind each one

| Step | What happens | Evidence | Tag |
|---|---|---|---|
| menu to entry | the menu transfers control to the action the option's node 25 names | `Packages/Kernel/Globals/19+OPTION.zwr:14691` | VERIFIED |
| entry to `ST` | the entry tag runs the site context block first | `Packages/IFCAP/Routines/PRCHRPT.m:71` is ` D ST`, and the `ST` label is at `Packages/IFCAP/Routines/PRCHRPT.m:5` | VERIFIED |
| `ST` to `^PRCFSITE` | the site routine is called and returns before the prompt | `Packages/IFCAP/Routines/PRCHRPT.m:6` is ` D ^PRCFSITE` and `Packages/IFCAP/Routines/PRCHRPT.m:7` is ` Q` | VERIFIED |
| station prompt | the station prompt is written only when the site has more than one division, and its answer is read through `^DIC` on file 411 | `Packages/IFCAP/Routines/PRCFSITE.m:18` | VERIFIED |
| site values | `PRC("SITE")` and `PRC("FY")` are resolved from file 411 before the order prompt | `Packages/IFCAP/Routines/PRCFSITE.m:14` and `Packages/IFCAP/Routines/PRCFSITE.m:15` | VERIFIED |
| entry to prompt | the display loop calls the prompt tag | `Packages/IFCAP/Routines/PRCHRPT.m:72` is `EN30 D PO` | VERIFIED |
| prompt to lookup | the prompt text `P.O./REQ.NO.: ` is set and the lookup is called | `Packages/IFCAP/Routines/PRCHRPT.m:12` and `Packages/IFCAP/Routines/PRCHRPT.m:13` | VERIFIED |
| lookup to `IX^DIC` | the lookup opens file 442, chooses its index and screens on the station | `Packages/IFCAP/Routines/PRCHPAT.m:79` and `Packages/IFCAP/Routines/PRCHPAT.m:83` | VERIFIED |
| `IX^DIC` to lookup | the chosen entry's `Y` becomes `PRCHPO`, and `X` is taken from the status record | `Packages/IFCAP/Routines/PRCHPAT.m:83` | VERIFIED |
| prompt to display | a found order is displayed | `Packages/IFCAP/Routines/PRCHRPT.m:74` | VERIFIED |
| page one | the HOME device is opened and the header written | `Packages/IFCAP/Routines/PRCHDP1.m:12` and `Packages/IFCAP/Routines/PRCHDP1.m:15` | VERIFIED |
| page one to item list | the item list runs through `^PRCHDP2` | `Packages/IFCAP/Routines/PRCHDP1.m:64` | VERIFIED |
| item lines | the halt prompt, the column header and one line per item | `Packages/IFCAP/Routines/PRCHDP2.m:10` and `Packages/IFCAP/Routines/PRCHDP2.m:11` | VERIFIED |
| exit input | the exit input ends the item loop and the end-of-display prompt reads the same character | `Packages/IFCAP/Routines/PRCHDP2.m:41` | VERIFIED |
| back to the prompt | the display loop asks for another order rather than leaving the option | `Packages/IFCAP/Routines/PRCHRPT.m:75` is ` G EN30` | VERIFIED |


## 4 Hygiene of the three diagrams and the checks that were made

A drawing that does not render is not a drawing, so each block was rendered before the file was committed rather than inspected only. The counts below are the counts of this file as it stands.

| Check | How it was made | Result | Tag |
|---|---|---|---|
| Fence pairing | a count of the fence markers and of the `mermaid` blocks | `12` fence markers around six blocks — the three diagrams and the three quoted source records — every block closed, none nested | VERIFIED |
| Subgraph balance | a count of the `subgraph` lines against the `end` lines in each block | diagram 1: `6` and `6`; diagram 2: `4` and `4`; diagram 3: `0` and `0`, because a sequence diagram carries no `subgraph`; `10` pairs in all, each closed | VERIFIED |
| Node identifiers | a script tested every identifier against `^[A-Za-z][A-Za-z0-9_]*$` | `23` identifiers in diagram 1, `18` in diagram 2 and `9` participants in diagram 3, none rejected: no parenthesis, slash, angle bracket, comma, `+` or caret appears in an identifier | VERIFIED |
| Label quoting | inspection of every label carrying punctuation | every punctuated label stands inside double quotes, as in `PKG_REST["the package directories this diagram does not name, grouped"]` and `F442["file 442 — ^PRC(442,)"]` | VERIFIED |
| Edge direction | inspection of every edge | every edge is `-->` in the two flowcharts and `->>` or `-->>` in the sequence diagram; no undirected edge is drawn and no `%%` comment carries a fact that prose does not also state | VERIFIED |
| Render | each block extracted to its own file and rendered with `mmdc` 12.2.0 against `/usr/bin/google-chrome` with `--no-sandbox` and `--disable-dev-shm-usage` | three blocks, three exits of `0`, and a non-empty SVG written for each: `265442`, `251720` and `209484` bytes (derivation: the byte size of each SVG the render step wrote) | VERIFIED |
| Citations | each `routine.m:line` and `path:line` citation opened, and the whole file graded by the document checker | every citation in this file opens to a non-empty line; the checker's own count is in `blueprint/tools/understand/check_docs-report.csv` | VERIFIED |

The three diagrams are sized as follows, and each size is the count its evidence table matches: diagram 1 draws `23` nodes inside `6` subgraphs and `32` arrows, and each node has one row in section 1.1; diagram 2 draws `18` nodes inside `4` subgraphs and `31` arrows, and each node has one row in section 2.1; diagram 3 draws `9` participants and `18` messages, and the `15` step rows of section 3.1 cover every one of them. — VERIFIED

## 5 What is deliberately not diagrammed

Five subjects are left out on purpose, and each of them is another artifact's or another step's work rather than an omission from this drawing. No target-state architecture is drawn: this document describes the checkout at `3c2d7157`, and a target architecture is Step 3's artifact 01 under `blueprint/plan/`. No deployment or hosting topology is drawn: the export is a file tree, the recordings are made on a container host outside this run, and the bridge binds a loopback address as `rust/ifcap-po-inquiry/src/bridge.rs:1205` shows, which is a property of the component and not a topology. No performance characteristic is drawn: the crate's measurable limits are stated and measured elsewhere, and no diagram of this set carries a timing. No session of any option other than 1901 is drawn: option 1901 is the one option the port covers, and the corpus of `tests/golden/ifcap/corpus/` grades that option's behaviour case by case. No IFCAP write path is drawn, because no write path is in the slice this document describes at the level its citations reach; whether one exists anywhere in the slice is an open question above and belongs to artifact 05. The per-interface catalogue lives in [artifact 06](06-api-and-integration-catalog.md), which enumerates every family and its registry export, and the routine call graph lives in artifact 05, `blueprint/understand/05-component-dependency-maps.md`, which owns the edge census and the option closures; neither is duplicated here, and the arrows this document draws are the ones its own citations settle.

