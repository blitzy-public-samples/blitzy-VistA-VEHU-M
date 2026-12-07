# 06 API and integration catalog (P1-08)

This document catalogues every interface the checkout exposes or consumes: the Remote Procedure registry and the Broker that executes it, the HL7 message layer with its logical links, application parameters and transport types, the web-service client registries, the VistALink message layer, and the one network service the Rust port crate provides, the loopback bridge. Each interface carries five facts — its name, the contract that crosses the boundary, its direction, the code that invokes it and the code that implements it — and each registry is recorded as present or absent only after the checkout was listed for it. It states the system as it stands at base commit `3c2d7157` and gives no instruction.

## Purpose and scope

Artifact 06 is the interface record of the Step 2 set. Its unit of account is the boundary: an RPC that a client invokes, an HL7 message that leaves or enters the system over a logical link, an HTTP call to a registered web service, a VistALink message, and an HTTP request to the crate's loopback bridge. For each it answers the same five questions — what the interface is called, what crosses it and in which direction, which code invokes it, which code implements it, and whether the registry that declares it exists in this checkout.

Inside one system, a routine calling another routine is not an interface: that graph is artifact 05's subject, and the business rules the code enforces are artifact 07's. The target-state interfaces belong to the plan set (plan artifact 03). This document finishes with "What this catalog does not cover", which states that boundary once more for a reader who arrives at the end of the file.

Two statements describe the numbers here. A registry's size is the count of `^GLOBAL(<file>,<ien>,0)="…"` nodes under its file number, the zero node every FileMan entry carries, measured once in this run with the command shown beside it. Every other figure is a `routine.m:line` or `path:line` citation that opens to a non-empty line of the file it names, and each was opened with `sed -n` before it was written here.

## Sources read

Every path below was opened in the checkout. "Listed" marks a registry whose presence was established by a directory listing while its rows were not read; no statement in this document rests on a listed-only file.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| Remote Procedure registry | `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr` | read directly: the zero node, a count of the entry nodes, the availability and return-type fields of every entry, and the entries whose routine field begins `PRC` | the population size, the field census and the four IFCAP entries | VERIFIED |
| RPC Broker site parameters and transport global | `Packages/RPC Broker/Globals/8994.1+RPC BROKER SITE PARAMETERS.zwr`, `Packages/RPC Broker/Globals/XWB.zwr` | read directly: the zero node of each and the first rows | the site-parameter row count and the transport global's shape | VERIFIED |
| Remote application registry | `Packages/Kernel/Globals/8994.5+REMOTE APPLICATION.zwr` | read directly: the zero node and the first rows | the application count and the fields each row carries | VERIFIED |
| HL7 logical links | `Packages/Health Level Seven/Globals/870+HL LOGICAL LINK.zwr` | read directly: the zero node, the entry count, and every entry's device-type and transport-type pieces | the link count and the device-type census | VERIFIED |
| HL7 application parameters | `Packages/Health Level Seven/Globals/771+HL7 APPLICATION PARAMETER.zwr`, `Packages/Health Level Seven/Globals/770+HL7 NON-DHCP APPLICATION PARAMETER.zwr` | read directly: the zero nodes, the entry counts, every active/inactive value and the first rows | the parameter counts and the active/inactive census | VERIFIED |
| HL7 message layer | `Packages/Health Level Seven/Globals/772+HL7 MESSAGE TEXT.zwr`, `773+HL7 MESSAGE ADMINISTRATION.zwr` | read directly: the zero node and the first rows of each | the message store's count and the one administered message | VERIFIED |
| HL7 transport types | `Packages/Health Level Seven/Globals/869.1+HL LOWER LEVEL PROTOCOL TYPE.zwr` | read directly: all 15 lines | the four transport types and the driver tag each names | VERIFIED |
| HL7 field, segment and code tables | `771.1+HL7 FIELD.zwr`, `771.2+HL7 MESSAGE TYPE.zwr`, `771.3+HL7 SEGMENT TYPE.zwr`, `771.4+HL7 DATA TYPE.zwr`, `771.5+HL7 VERSION.zwr`, `771.6+HL7 MESSAGE STATUS.zwr`, `771.7+HL7 ERROR MESSAGE.zwr`, `771.8+HL7 STANDARD.zwr`, `771.9+HL7 DEGREE.zwr`, `774+SUBSCRIPTION CONTROL.zwr`, `776*`, `777+HLO MESSAGE BODY.zwr`, `778+HLO MESSAGES.zwr`, `779*`, `869.2`, `869.3`, `HL.zwr`, `HLC.zwr`, `HL7TMP.zwr`, `HLSTATS.zwr` | listed only | the message layer's file families and their presence | VERIFIED |
| Web-service registries | `Packages/Web Services Client/Globals/18.02+WEB SERVICE.zwr`, `18.12+WEB SERVER.zwr`, `18.13+WEB SERVER LOOKUP KEY.zwr` | read directly: every entry node and every contract field of 18.02, the zero node and first rows of 18.12, all of 18.13 | 22 services with their context roots, 19 servers, 2 lookup keys | VERIFIED |
| VistALink registries | `Packages/VistALink/Globals/18.03+VISTALINK LISTENER CONFIGURATION.zwr`, `18.04+VISTALINK LISTENER STARTUP LOG.zwr`, `18.05+VISTALINK MESSAGE TYPE.zwr` | read directly: all of 18.03, all of 18.05, the zero node of 18.04 | the listener's port, the three message types and their handlers, and the empty startup log | VERIFIED |
| Data dictionary | `Packages/VA FileMan/Globals/DD.zwr` | read directly at the cited lines: the field definitions of files 8994, 870, 771, 18.02, 18.05 and 18.12 | each registry field's name, subscript and value set | VERIFIED |
| The M routine corpus | `Packages/**/Routines/*.m` | pattern search across every package, then the cited routines read at the cited lines | every caller and every implementer named in section 2 and section 4 | VERIFIED |
| The loopback bridge | `rust/ifcap-po-inquiry/src/bridge.rs` | read directly: the module comment, the constant block, the routing functions, the session backends and the routing test block | the route set, the host rule, the size limits and the 502 causes | VERIFIED |
| The bridge binary | `rust/ifcap-po-inquiry/src/bin/bridge.rs` | read directly: all 141 lines | the bound address, the configuration variables and the three startup lines | VERIFIED |
| The crate's public API | `rust/ifcap-po-inquiry/src/lib.rs` | read directly: all 21 lines | the five public modules, the private module and the two re-exports | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly at the cited lines and by heading | the scope statement, the Rust-only infrastructure list and the HL7-domain finding | VERIFIED |
| Option closures | `blueprint/understand/data/closures.csv` | read directly: the header and the row for option 1901 | the closure size behind the ported option's entry point | VERIFIED |
| Artifact 02 | `blueprint/understand/02-codebase-technical-documentation.md` | read directly: lines 1-100 | the RPC registry's presence and its four IFCAP entries, which section 1 and section 4 record | VERIFIED |

## How produced

The interface inventory was established by listing the export's registry files and then searching the routines for the call patterns each registry implies. No interface is listed without either a registry file that exists or a live routine citation: every name, contract and direction in section 2 traces to a line of a registry export, to the data dictionary that defines the field, or to an M routine, and every implementer is a `routine.m:line` citation that opens, or the crate path for the bridge. Where a registry could not answer a question, the row says so rather than filling the gap, and where a stored value contradicts the dictionary's value set the value is recorded as stored.

The registries were listed rather than assumed. Two findings of the planning input for this artifact did not survive that listing — the file-8994 registry and the VistALink package are both present in this checkout — and section 1 reports what the checkout holds, with the commands whose output proves it, because a catalog that records an absent registry as present, or a present one as absent, is wrong in the one dimension it exists to settle.

## Assumptions

- An interface is a boundary across which data leaves or enters the M system or the crate: a remote procedure invocation, an HL7 message on a logical link, an HTTP request to a registered web service, a VistALink message, and an HTTP request to the loopback bridge. A call from one routine to another inside the same system is artifact 05's subject, not an interface. — VERIFIED
- A registry file is present when a directory listing of the checkout returns it, at base commit `3c2d7157`; its file name is not evidence of its presence, and its absence from one directory is not evidence of its absence from the checkout. — VERIFIED
- A registry's size is the number of `^GLOBAL(<file>,<ien>,0)="…"` nodes under its file number. The three-digit piece of a FileMan zero node is the file's most recent internal entry number and the fourth is its entry count; the two agree for 8994, 8994.5, 771 and 870 except where an entry was deleted, so the counted nodes are the figure used throughout. — VERIFIED
- A registry field's meaning, subscript and value set are taken from the file's `^DD(<file>,<field>,0)` node in the data dictionary, not from the shape of the stored value. — VERIFIED
- The direction a logical link carries is inferred from its `DEVICE TYPE` value set, which names two client types, two server types, the MailMan queue and two serial types; the dictionary states the type and this document reads the direction from it. — INFERRED
- Where a registry entry names no routine of its own, the implementing code is the family's dispatcher, named in the row with the citation that shows the dispatch. — VERIFIED
- A route is a path the routing function matches. A path the crate's test module asserts is a 404 is not a route, and section 3 records the two names that appear only in that form. — VERIFIED
- A stored value that lies outside its field's value set is recorded as stored and is not corrected, interpreted or excluded from the census. — VERIFIED

## Open questions

- Which component invokes each of the 22 registered web services. The client library resolves a service by name at run time (`rust` side apart, the lookup is `Packages/Web Services Client/Routines/XOBWLIB.m:158`), so the export records no per-service caller; only a routine that looks the entry up by name can be named, and the two that do name entries the registry does not hold (`Packages/Integrated Billing/Routines/IBY770PO.m:132` asks for `IBACC VIRR WEB SERVICE`, `Packages/Master Patient Index VistA/Routines/MPIFWSC.m:68` for `MPI_PSIM_NEW EXECUTE`). Which package owns each remaining service is therefore unestablished. — NOT VERIFIED
- Whether the SOAP client path can execute on the recording image. The proxy factory refuses any operating system whose `^%ZOSF("OS")` does not contain `OpenM` and then calls an object-script class (`Packages/Web Services Client/Routines/XOBWLIB.m:15`, `:16`); the effect of that refusal on a YottaDB image follows from the two lines but was not observed. — INFERRED
- Whether the VistALink listener has ever started on this system. The startup log holds no rows, so the export records the listener's configuration and none of its runs. — NOT VERIFIED
- What the value `N` and the value `Y` mean in the device-type piece of two logical links, since neither is in the dictionary's value set for the field. The stored values are recorded in section 2.3 and their meaning is unestablished. — NOT VERIFIED
- Which interfaces the IFCAP slice's HL7 families reach at run time, since a protocol name passed to the message generator is data rather than a citation: the ten call sites are established and the protocol behind four of them is a compile-time literal. — NOT VERIFIED

## 1 What the export contains — and what it does not

### 1.1 The listing that settles presence

Every presence claim in this section is a listing of the checkout, run from the repository root. The listings below are the output as it was returned.

```text
$ ls "Packages/Web Services Client/Globals/"
18.02+WEB SERVICE.zwr
18.12+WEB SERVER.zwr
18.13+WEB SERVER LOOKUP KEY.zwr

$ ls Packages/Kernel/Globals/ | grep 8994
8994.5+REMOTE APPLICATION.zwr

$ find Packages -name '8994*'
Packages/Kernel/Globals/8994.5+REMOTE APPLICATION.zwr
Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr
Packages/RPC Broker/Globals/8994.1+RPC BROKER SITE PARAMETERS.zwr

$ ls -d Packages/XOB*
ls: cannot access 'Packages/XOB*': No such file or directory

$ ls -d Packages/VistALink*
Packages/VistALink
Packages/VistALink Security

$ ls "Packages/VistALink/Globals/"
18.03+VISTALINK LISTENER CONFIGURATION.zwr
18.04+VISTALINK LISTENER STARTUP LOG.zwr
18.05+VISTALINK MESSAGE TYPE.zwr

$ grep -n 'RPC Broker\|Health Level\|Web Services' Packages.csv
2792:RPC BROKER,RPC Broker,XWB,8994,REMOTE PROCEDURE,,23
888:HEALTH LEVEL SEVEN,Health Level Seven,HL,770,HL7 NON-DHCP APPLICATION PARAMETER,,8
3177:WEB SERVICES CLIENT,Web Services Client,XOBW,18.02,WEB SERVICE,,180
3123:VISTALINK,VistALink,XOBV,18.03,VISTALINK LISTENER CONFIGURATION,,163
3124:,,,18.04,VISTALINK LISTENER STARTUP LOG,,
3125:,,,18.05,VISTALINK MESSAGE TYPE,,
3126:VISTALINK SECURITY,VistALink Security,XOBS,,,,163
```

The three `8994*` files and the four VistALink files are the registries the planning input for this artifact recorded as absent. They are present: the Remote Procedure registry is `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr`, held by the package the registry declares as `RPC BROKER` with prefix `XWB` and file number `8994` (`blueprint/understand/data/packages.csv:157`), and VistALink is two package directories, `Packages/VistALink` with 18 routines and `Packages/VistALink Security` with 7, whose registries are the file-18.03, 18.04 and 18.05 exports. What is absent is a package directory literally named `XOB*`: the packages are named `VistALink` and `VistALink Security`, and their routines carry the `XOBV` and `XOBS` prefixes.

### 1.2 The families and where each registry stands

The 34 data exports below were listed; the `Entry nodes` column counts the entries each one holds, measured with the command in section 1.1's second block and in section 2 where a row needs it.

| Interface family | Registry file | Present? | Evidence | Tag |
|---|---|---|---|---|
| Remote Procedure (RPC) registry | `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr` | present | `find` output above; `4558` entry nodes (derivation: the entry nodes the `find` of section 1.1 lists in this export) | VERIFIED |
| RPC Broker site parameters | `Packages/RPC Broker/Globals/8994.1+RPC BROKER SITE PARAMETERS.zwr` | present | `find` output above; one site entry | VERIFIED |
| RPC Broker transport global | `Packages/RPC Broker/Globals/XWB.zwr` | present | `ls` of the package's `Globals/` folder | VERIFIED |
| RPC remote applications | `Packages/Kernel/Globals/8994.5+REMOTE APPLICATION.zwr` | present | `ls` and `find` output above; 42 entry nodes | VERIFIED |
| HL7 logical links | `Packages/Health Level Seven/Globals/870+HL LOGICAL LINK.zwr` | present | `ls` of the package's `Globals/` folder; 156 entry nodes | VERIFIED |
| HL7 application parameters | `Packages/Health Level Seven/Globals/771+HL7 APPLICATION PARAMETER.zwr` | present | `ls`; 276 entry nodes | VERIFIED |
| HL7 non-DHCP application parameters | `Packages/Health Level Seven/Globals/770+HL7 NON-DHCP APPLICATION PARAMETER.zwr` | present | `ls`; 3 entry nodes | VERIFIED |
| HL7 field, message-type, segment-type, data-type, version, status, error, standard and degree tables | `771.1`-`771.9` exports | present | `ls` of the package's `Globals/` folder | VERIFIED |
| HL7 message text and message administration | `772+HL7 MESSAGE TEXT.zwr`, `773+HL7 MESSAGE ADMINISTRATION.zwr` | present | `ls`; 772's zero node reads a count of `4589`, 773 holds one message (derivation: the first piece of the file-772 zero node, which is its entry count) | VERIFIED |
| HL7 subscription, monitor and HLO tables | `774`, `776*`, `777`, `778`, `779*` exports | present | `ls` of the package's `Globals/` folder | VERIFIED |
| HL7 transport types and parameters | `869.1+HL LOWER LEVEL PROTOCOL TYPE.zwr`, `869.2`, `869.3` exports | present | `ls`; 869.1 holds four types | VERIFIED |
| HL7 scratch globals | `HL.zwr`, `HLC.zwr`, `HL7TMP.zwr`, `HLSTATS.zwr` | present | `ls` of the package's `Globals/` folder | VERIFIED |
| Web services | `Packages/Web Services Client/Globals/18.02+WEB SERVICE.zwr` | present | `ls` above; 22 entry nodes | VERIFIED |
| Web servers | `Packages/Web Services Client/Globals/18.12+WEB SERVER.zwr` | present | `ls` above; 19 entry nodes | VERIFIED |
| Web server lookup keys | `Packages/Web Services Client/Globals/18.13+WEB SERVER LOOKUP KEY.zwr` | present | `ls` above; 2 entry nodes | VERIFIED |
| VistALink listener configuration | `Packages/VistALink/Globals/18.03+VISTALINK LISTENER CONFIGURATION.zwr` | present | `ls` above; one listener, port `8000` (derivation: the one entry the 18.03 export holds, and its port field) | VERIFIED |
| VistALink listener startup log | `Packages/VistALink/Globals/18.04+VISTALINK LISTENER STARTUP LOG.zwr` | present, no rows | `ls` above; the export holds its zero node and nothing else | VERIFIED |
| VistALink message types | `Packages/VistALink/Globals/18.05+VISTALINK MESSAGE TYPE.zwr` | present | `ls` above; 3 entry nodes | VERIFIED |
| Loopback HTTP bridge (the modernisation component) | `rust/ifcap-po-inquiry/src/bridge.rs` | present | the crate's source tree; the module is declared at `rust/ifcap-po-inquiry/src/lib.rs:13` | VERIFIED |
| A package directory named `XOB*` | — | absent | `ls -d Packages/XOB*` returns "No such file or directory" | VERIFIED |
| The file-8994 export under `Packages/Kernel/Globals/` | — | absent there, present under `Packages/RPC Broker/Globals/` | `ls Packages/Kernel/Globals/ \| grep 8994` returns only the 8994.5 export | VERIFIED |
| A VistALink startup record | — | absent | 18.04 holds no row | VERIFIED |

### 1.3 The consequence

Because both registries this checkout was reported to lack are present, the catalog enumerates them as data rather than describing them from routine text alone: the Remote Procedure registry's `4558` entries are counted and censused by field in section 2.1, the `42` remote applications and `156` logical links are counted in section 2.2 and section 2.3, and VistALink's three message types are read from their own export in section 2.6. The limits that remain are not the absence of a registry but the reach of the export: no profile of the client that connects to a logical link, no startup record of the VistALink listener, and no per-service caller for the registered web services whose names the code never looks up. The registered procedure list, which the planning input expected to be missing, is the one enumeration this document can make without a routine citation, and section 2.1 makes it. Derivation: the entry nodes of the `8994+REMOTE PROCEDURE.zwr` export, counted once and censused by field in section 2.1. Artifact 02 records the registry as present, and section 4 names the four entries in it that implement IFCAP routines.

## 2 The interface catalogue

Every row in this section carries the same five facts. That pattern is the section's whole method: a row exists where a name can be resolved to a registry line and an implementer to a citation that opens.

### 2.1 The Remote Procedure registry as data

The registry is `^XWB(8994,…)` and its export holds `4558` entries. Its fields are the dictionary's, and the census below is measured over every entry, so the distribution is the registry's own answer to what kind of interface this is: most entries are restricted, and most return an array. Derivation: the entry nodes of that export, counted once over the whole file.

| Field | Dictionary definition and value set | Census over `4558` entries (derivation: the entry nodes of the `8994+REMOTE PROCEDURE.zwr` export) | Tag |
|---|---|---|---|
| `.01 NAME` | `^DD(8994,.01,0)`, 3-30 characters, unique | one entry per name | VERIFIED |
| `.02 TAG` | `^DD(8994,.02,0)`, the entry point's tag, 1-16 characters, may be empty | the tag each call enters | VERIFIED |
| `.03 ROUTINE` | `^DD(8994,.03,0)`, the routine the tag lives in | one routine per entry | VERIFIED |
| `.04 RETURN VALUE TYPE` | `^DD(8994,.04,0)`, 1 SINGLE VALUE, 2 ARRAY, 3 WORD PROCESSING, 4 GLOBAL ARRAY, 5 GLOBAL INSTANCE | `2038` array, `1546` single value, `944` global array, `22` word processing, `7` empty, `1` global instance (derivation: the `.04` piece of every one of those entry nodes, counted per value) | VERIFIED |
| `.05 AVAILABILITY` | `^DD(8994,.05,0)`, P PUBLIC, S SUBSCRIPTION, A AGREEMENT, R RESTRICTED | `1643` restricted, `1446` empty, `606` subscription, `467` agreement, `396` public (derivation: the `.05` piece of every one of those entry nodes, counted per value) | VERIFIED |
| `.06 INACTIVE` | `^DD(8994,.06,0)`, active, inactive, local inactive, remote inactive | the entry's availability to a caller | VERIFIED |
| `.07 CLIENT MANAGER`, `.08 WORD WRAP ON`, `.09 VERSION`, `.11 APP PROXY ALLOWED` | `^DD(8994,.07,0)` onward | per-entry call options | VERIFIED |

Exactly four entries name a routine of the IFCAP slice, which is the entry point section 4 records. Each row below is one of them, read from the registry and resolved to the routine's own tag.

| Name | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| `RMPR CHECK FUND CONTROL POINT` | RPC with four parameters `RESULTS,DUZ,PRCSITE,PRCFCP`, return type `2` ARRAY, availability `P` PUBLIC | inbound | the broker client, through the dispatch at `Packages/RPC Broker/Routines/XWBRPC.m:102` | `Packages/IFCAP/Routines/PRCH7PA4.m:74`, tag `END` | VERIFIED |
| `PRCHL LIST` | RPC with five parameters `RESULT,DATE1,DATE2,FLEXF,FLEX2,FLEX3`, return type `4` GLOBAL ARRAY, availability `A` AGREEMENT | inbound | the same dispatch | `Packages/IFCAP/Routines/PRCHL4.m:31`, tag `EN` | VERIFIED |
| `PRCHL LIST X` | RPC with two parameters `RESULT,RMPRFLD`, return type `4` GLOBAL ARRAY, availability `A` AGREEMENT | inbound | the same dispatch | `Packages/IFCAP/Routines/PRCHL5.m:12`, tag `EN` | VERIFIED |
| `PRCHL ITEM DET` | RPC with two parameters `RESULTS,IEN`, return type `2` ARRAY, availability `R` RESTRICTED | inbound | the same dispatch | `Packages/IFCAP/Routines/PRCHL6.m:24`, tag `EN` | VERIFIED |

Three further registry entries contain the letters `PRC` but implement no IFCAP routine, recorded here so that the count of four is auditable: `ORWPT1 PRCARE`, whose routine is `ORWPT1`, at `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr:4931`; `DGWPT1 PRCARE`, whose routine is `DGWPT1`, at `:14916`; and `MAGGPATPROC`, whose routine is `MAGGTMC`, at `:8951`. A search of the export for the string `PRC` returns seven lines; a search for entries whose routine field begins `PRC` returns four, and they are the four above.

### 2.2 The Broker: the transport and the client side

The registry says what may be invoked; the Broker's routines say how a call travels. Both directions exist in this checkout, and the rows below are the ones a routine invokes with a citation rather than through the dispatcher.

| Interface | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| Remote procedure dispatch | a registry entry's `TAG^ROUTINE` with the client's parameters, after the entry's availability check | inbound | the Broker's message handler, which calls the registry's method signature at `Packages/RPC Broker/Routines/XWBRPC.m:102` | `Packages/RPC Broker/Routines/XWBRPC.m:7` (the message request handler) | VERIFIED |
| RPC permission check | the entry's name, answered with an empty string when the call may run | inbound | the handler, before the dispatch | `Packages/RPC Broker/Routines/XWBSEC.m:5`, tag `CHKPRMIT` | VERIFIED |
| Deferred RPC | an entry name plus one to ten parameters, queued and answered by a handle; the caller reads the result with `RTNDATA` and releases it with `CLEAR` | outbound, from this system as the client | `Packages/Order Entry Results Reporting/Routines/ORWRPL.m:98`, `Packages/Integrated Billing/Routines/IBMHPMPY3.m:78` | `Packages/RPC Broker/Routines/XWBDRPC.m:5`, tag `EN1` | VERIFIED |
| Remote procedure over HL7 | an entry name plus parameters, pushed to a remote site over an HL7 link, answered asynchronously | outbound | `Packages/Integrated Billing/Routines/IBECEA37.m:106`, `Packages/Integrated Billing/Routines/IBOMTLTC.m:39` | `Packages/RPC Broker/Routines/XWB2HL7.m:15`, tag `EN1` | VERIFIED |
| Broker client library | the entry lookup by name, the availability test, and whether the code runs under the Broker | both | `Packages/Imaging/Routines/MAGBVAL.m:90` | `Packages/RPC Broker/Routines/XWBLIB.m:7` (`BROKER`), `:77` (`RPCIEN`), `:83` (`RPCAVAIL`) | VERIFIED |

The deferred-RPC row is why `CALL^XWBDRPC` appears nowhere: the entry point is `EN1`, and no routine in the export invokes a tag named `CALL` in that routine. The client side of the Broker is present and used; the three entries whose routine field is not an IFCAP routine are the ones section 2.1 excludes.

### 2.3 HL7: logical links, transports and application parameters

An HL7 message leaves through a logical link, whose transport type decides the driver routine. The four transport types are registry rows in their own right, and each row of `869.1` names the tag that moves the message.

| Transport type | Registry row | Driver entry point | Contract | Direction | Tag |
|---|---|---|---|---|---|
| `MAILMAN` | `Packages/Health Level Seven/Globals/869.1+HL LOWER LEVEL PROTOCOL TYPE.zwr:4` | `D ^HLCSMM1` at `:5` | a message queued to a MailMan domain | both, as a store-and-forward queue | INFERRED |
| `HLLP` | `869.1+HL LOWER LEVEL PROTOCOL TYPE.zwr:6` | `D ^HLCSDR` at `:7` | a lower-level protocol frame over a TCP connection | both | INFERRED |
| `X3.28` | `869.1+HL LOWER LEVEL PROTOCOL TYPE.zwr:8` | `D EN^HLCSDL` at `:9` | a serial X3.28 exchange | both | INFERRED |
| `TCP` | `869.1+HL LOWER LEVEL PROTOCOL TYPE.zwr:10` | `D ^HLCSTCP` at `:11` | a raw TCP connection | both | INFERRED |

The registry holds `156` logical links. Each carries a transport type in field 2 (a pointer to `869.1`) and a device type in field 3, and the device type is what implies the direction: the dictionary names two client types, two server types, the MailMan queue and two serial types.

| Device type | Dictionary meaning at `Packages/VA FileMan/Globals/DD.zwr:690258` | Links | Tag |
|---|---|---|---|
| `NC` | Non-Persistent Client | `18` | VERIFIED |
| `MM` | MailMan | `10` | VERIFIED |
| empty | no device type recorded | `112` | VERIFIED |
| `N` | not in the field's value set | `4` | VERIFIED |
| `SS` | Single-threaded Server | `3` | VERIFIED |
| `PC` | Persistent Client | `3` | VERIFIED |
| `MS` | Multi-threaded Server | `3` | VERIFIED |
| `SX` | Serial X3.28 | `1` | VERIFIED |
| `SH` | Serial HLLP | `1` | VERIFIED |
| `Y` | not in the field's value set | `1` | VERIFIED |

The `N` and `Y` values and the `112` links with no device type are recorded as the export stores them; their meaning is open question 4. Every link's name and the device-type piece as stored follows, so that the census above is checkable row by row and no link is left unlisted.

```text

AMB-CARE (MM)
EPI-LAB (MM)
PSD X3.28 (SX)
PSD MM (MM)
PSD HLLP (N)
VIC (SH)
VAFH-SEND (MM)
VAFC-SEND (MM)
LR NCH-LAB (MM)
PSO LLP1 (N)
NPTF (MM)
YS GAF-SND (MM)
RA-MED (PC)
MED-RA (N)
LA7V  (N)
LA7V 500 (SS)
LA7V 499 (Y)
DGMST-SEND (MM)
PCMM (MM)
GMRC IFC1 (NC)
RA-PSCRIBE (PC)
PSCRIBE-RA (SS)
TALK-RA (SS)
RA-TALK (PC)
VACPA (NC)
VACPB (NC)
MPI TCP (NC)
MPI DIRECT (NC)
VAREM (NC)
GMRC IFC4 (NC)
MPIVA DIR ()
VANAS ()
MCAR INST ()
PRCPSSOMNI ()
PRCPSSPYXS ()
PRCPFRPYXS ()
PRCPFROMNI ()
GMRC IFC0 (NC)
GMRC IFC5 ()
GMRC IFC6 ()
YSCL-NCCC ()
IBARXCVDF ()
XUMF FORUM ()
EASLLZ09 (NC)
IBECEC-QRY ()
GMRC IFC2 (NC)
GMRC IFC3 (NC)
IBECEC-DFT ()
IBECEC-DSR ()
IBECEC-ACK ()
VACIO ()
DGHT 200TD ()
VASMA (NC)
XUMF TEST ()
HUI PROV ()
LL23VISN (NC)
LL500PAVAMC (MS)
PSO LLPO ()
LLEDBOUT (NC)
LLEDBIN (MS)
ROR SEND ()
XUOAA ()
PCMM WORK ()
PSOTPBAAC ()
PSBCOTS1 ()
FBFEE-FPPS ()
RMIM LINK ()
IIV EC ()
SR AAIS ()
SR SURGERY ()
SD-PAIT ()
PSO DISP ()
EPHARM OUT (NC)
DENTVHLAAC ()
DENTVHLHDR ()
SDPM ()
MCAR OUT ()
PXRM7-RECO ()
PSU SEND ()
CCCTEST5 ()
LA7POC1 ()
LA7POC2 ()
LA7POC3 ()
LA7POC4 ()
LA7POC5 ()
LA7POC1A ()
LA7POC2A ()
LA7POC3A ()
LA7POC4A ()
LA7POC5A ()
VDEFVIE1 ()
VDEFVIE2 ()
VDEFVIE3 ()
VDEFVIE4 ()
BPS NCPDP ()
TIUHL7 EX ()
PRCVDYNA ()
IFCAP_FPDS ()
ORHDR ()
VAFHIE (NC)
MPIVA (NC)
VAELP (MS)
LLESROUT (NC)
YS MHAT ()
DG HTH ()
DG HT HH ()
DG HT AMD ()
DG HT ATI ()
DG HT VN ()
DG HT VIT ()
RA-SCIMAGE ()
MHVVA ()
LA7UI2 ()
LA7UI1 ()
LA7UI3 ()
LA7UI4 ()
LA7UI5 ()
LA7UI6 ()
LA7UI7 ()
LA7UI8 ()
LA7UI9 ()
LA7UI10 ()
NPI OUT ()
VBECS-OERR ()
VBECSPTU ()
VBECSPTM ()
OERR-VBECS ()
VA-VIE ()
VAORL ()
VAVCB ()
MAG CPACS ()
DG HT CC ()
DG HT AD ()
MDHL IN ()
PRCHJ_ECMS ()
IB NIF TCP ()
AITC_VTS ()
GMRCHCP ()
MAG DPS ()
HCSR OUT ()
IBTUPD OUT ()
PSJ PADE ()
PSORRXSEND ()
DGHT 200TA ()
DGHT 200TB ()
GMRCCCRA ()
CCRA-NAK ()
TIUCCRA ()
TMP_SEND ()
DGVDFRR11 ()
DGVDFRR12 ()
DGVDFRR2 ()
DGVDFRR3 ()
DGVDFRR41 ()
DGVDFRR42 ()
DGVDFRR0 ()
```

Each line above is the link's `NODE` value and, in parentheses, the device-type piece as stored, one line per entry of `Packages/Health Level Seven/Globals/870+HL LOGICAL LINK.zwr`. The five fields of a link row are then fixed by two lookups this section has already made: its contract and implementer are the row of its transport type in the `869.1` table, and its direction is the row of its device type in the census table. The queueing side of a message that leaves is the transaction processor's call into `Packages/Health Level Seven/Routines/HLCS.m:27`, tag `SEND`, which the routine's own comment records as invoked by the transaction processor.

An HL7 application parameter is the application identity a message names in its header, and the registry holds `276` of them: `262` active, `13` inactive and one with no status recorded. Field `.01` is the name and field `2` the active/inactive flag, both from `Packages/VA FileMan/Globals/DD.zwr:648615` and `:648636`; fields `100` and `101` hold the field separator and the encoding characters, and the country code in field `7` points at `779.004`.

| Interface | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| HL7 application parameter (file 771, `276` entries) | the application name, its facility name, its message and segment selections, its field separator and encoding characters, and its country code | both, since the same registry names the sending and receiving side | the message builder and the transaction processor at `Packages/Health Level Seven/Routines/HLMA.m:4` and `Packages/Health Level Seven/Routines/HLCS.m:27` | `Packages/Health Level Seven/Routines/HLMA.m:4`, tag `GENERATE` | VERIFIED |
| HL7 non-DHCP application parameter (file 770, `3` entries) | a legacy application's name, its site, its mail group and its ports | both | the DHCP-era message path, read by the same routines | `Packages/Health Level Seven/Routines/HLOAPI.m:91`, tag `SET` | VERIFIED |

Every application parameter, with its status as stored, follows.

```text
DVBA AMIE (ACTIVE)
IVM (ACTIVE)
RADIOLOGY (INACTIVE)
AMIE (ACTIVE)
IVM CENTER (ACTIVE)
IPDB-PL (ACTIVE)
PACS-RAD-DHCP (INACTIVE)
LA AUTO INST (ACTIVE)
AMBCARE-DH441 (ACTIVE)
NPCD-AAC (ACTIVE)
EPI-LAB (ACTIVE)
RA-SERVER-IMG (ACTIVE)
RA-CLIENT-IMG (ACTIVE)
PSD-CS (ACTIVE)
PSD-NDES (ACTIVE)
VAFC PIMS (ACTIVE)
VAFH PIMS (ACTIVE)
VAFHL7 TEMPLATE (ACTIVE)
VAFCHL7TEMPLATE (ACTIVE)
SR SURGERY (INACTIVE)
SR AAIS-DHCP (INACTIVE)
NCH-LAB (ACTIVE)
NCH-AAC (ACTIVE)
SR AAIS (ACTIVE)
PSO HLSERVER1 (ACTIVE)
PSO HLCLIENT1 (ACTIVE)
NPTF-508 (ACTIVE)
YS GAF (ACTIVE)
RA-CLIENT-TCP (ACTIVE)
LA7V HOST 500 (ACTIVE)
LA7V REMOTE 499 (ACTIVE)
DGMST HL7 EVENT (ACTIVE)
PCMM-212 (ACTIVE)
RA-VOICE-SERVER (ACTIVE)
RA-PSCRIBE-TCP (ACTIVE)
RA-TALKLINK-TCP (ACTIVE)
RG CIRN (ACTIVE)
RG SUBSCRIPTION (ACTIVE)
MPIF-STARTUP (ACTIVE)
MPIF MPI (ACTIVE)
MPIF CMOR COMP (ACTIVE)
MPIF CMOR RSLT (ACTIVE)
MPIF LOC/MIS (ACTIVE)
MPIF A29 SERVER (ACTIVE)
MPIF A30 SERVER (ACTIVE)
XWB SENDER (ACTIVE)
XWB RECEIVER (ACTIVE)
RG CIRN ADT (ACTIVE)
MAGD-CLIENT (ACTIVE)
MPIF CMOR CHNG (ACTIVE)
DHCP CARELIFE (ACTIVE)
MRTS CARELIFE (ACTIVE)
RG SITE MERGE (ACTIVE)
DGRU RAI EVENTS (ACTIVE)
DGRU RAI CLIENT (ACTIVE)
MCAR-INST (ACTIVE)
INST-MCAR (ACTIVE)
PRCP_SS_VISTA (INACTIVE)
PRCP_SSTATION (INACTIVE)
XUMF MFN (ACTIVE)
XUMF MFK (ACTIVE)
XUMF MFR (ACTIVE)
XUMF MFQ (ACTIVE)
GMRC IF CONSULT (ACTIVE)
GMRC IF TEST (ACTIVE)
MAGJ-CLIENT (ACTIVE)
XUMF IMF MFN (ACTIVE)
XUMF IMF MFK (ACTIVE)
XUHUI MFN (ACTIVE)
XUHUI MFK (ACTIVE)
VAFC TRIGGER (ACTIVE)
RG ADT (ACTIVE)
VAMC 500PA (ACTIVE)
HEC 500PA (ACTIVE)
PSO RECEIVE (ACTIVE)
PSS/PDM (ACTIVE)
EAS EDB (ACTIVE)
EDB eGate (ACTIVE)
ROR SITE (ACTIVE)
ROR AAC (ACTIVE)
XUOAA PMU (ACTIVE)
XUOAA ACK (ACTIVE)
PCMM (ACTIVE)
PRF-SEND (ACTIVE)
PRF-RECV (ACTIVE)
PRF-QRY (ACTIVE)
PRF-QRYRESP (ACTIVE)
PSO TPB-AAC (ACTIVE)
PSO TPB-PHARM (ACTIVE)
PSB BCBU SERVER (ACTIVE)
PSB BCBU CLIENT (ACTIVE)
PSB PMU SEND (ACTIVE)
PSB PMU RECV (ACTIVE)
PSB HL7 SUB (ACTIVE)
PSB HL7 SRV (ACTIVE)
MPIF TRIGGER (ACTIVE)
DGRO-QRY (ACTIVE)
DGRO-QRYRESP (ACTIVE)
FB FEE-FPPS (ACTIVE)
FB CPE FPPS (ACTIVE)
RMIM AAC (ACTIVE)
RMIM SITE (ACTIVE)
IIV VISTA (ACTIVE)
IIV EC (ACTIVE)
PCMM-293 (ACTIVE)
SD-SITE-PAIT (INACTIVE)
SD-AAC-PAIT (INACTIVE)
VIC NCMD SEND (ACTIVE)
VIC NCMD RECV (ACTIVE)
PSO VISTA (ACTIVE)
PSO DISPENSE (ACTIVE)
PSS DISPENSE (ACTIVE)
PSS VISTA (ACTIVE)
E-PHARM VITRIA (ACTIVE)
E-PHARM VISTA (ACTIVE)
DENTV-C (ACTIVE)
DENTV-AAC-C (ACTIVE)
DENTV-HDR-C (INACTIVE)
DENTV-F (ACTIVE)
DENTV-AAC-F (ACTIVE)
SD ENC PERF MON (ACTIVE)
AAC (ACTIVE)
PXRM7-REM-COM (ACTIVE)
PSU-SITE (ACTIVE)
PSU NAT SITE (ACTIVE)
XUMFX SERVER (ACTIVE)
XUMF MFP MFR (ACTIVE)
XUMF MFP MFQ (ACTIVE)
XUMF MFS (ACTIVE)
XUMFX MFQ (ACTIVE)
XUMFX MFR (ACTIVE)
DS Pub Man~~L (ACTIVE)
DTS Term Srv~~L (ACTIVE)
LA7LAB (ACTIVE)
LA7POC1 (ACTIVE)
LA7POC2 (ACTIVE)
LA7POC3 (ACTIVE)
LA7POC4 (ACTIVE)
LA7POC5 (ACTIVE)
MHV VISTA (ACTIVE)
MHV EVAULT (ACTIVE)
HDRVTLS (ACTIVE)
GMRV VDEF IE SIDE (ACTIVE)
VDEF ALERTS (ACTIVE)
IBB PFSS SENDING (ACTIVE)
IBB PFSS RECV (ACTIVE)
PSO VDEF IE SIDE (ACTIVE)
HDRPRES (ACTIVE)
HDRPPAR (ACTIVE)
HDRPREF (ACTIVE)
GMRA VDEF IE SIDE (ACTIVE)
HDRADRA (ACTIVE)
HDRALGY (ACTIVE)
HDRADAS (ACTIVE)
ECME VISTA (ACTIVE)
VITRIA NC (ACTIVE)
TIUHL7 EX RECEIVING APP (INACTIVE)
TIUHL7 EX SENDING APP (INACTIVE)
IB PFSS SENDING (ACTIVE)
IB PFSS RECV (ACTIVE)
PRCV_DYNAMED (ACTIVE)
PRCV_IFCAP_REQ (ACTIVE)
PRCV_IFCAP_PO (ACTIVE)
PRCV_IFCAP_RECV (ACTIVE)
PRCV_IFCAP_2237 (ACTIVE)
PRCV_IFCAP_FSUB (ACTIVE)
PRCV_IFCAP_FCAN (ACTIVE)
PRCV_IFCAP_FBAL (ACTIVE)
PRCV_IFCAP_IVSV (ACTIVE)
PRCV_IFCAP_VEN (ACTIVE)
PRCV_IFCAP_IT (ACTIVE)
VETS DATA (ACTIVE)
XUMF DATA (ACTIVE)
VETS MD5 (ACTIVE)
XUMF MD5 (ACTIVE)
XUMF UPDATE (ACTIVE)
VETS UPDATE (ACTIVE)
VISTA_IFCAP (ACTIVE)
AAC_FPDS (ACTIVE)
OR RDI RECEIVER (ACTIVE)
OR RDI SENDER (ACTIVE)
PCMM-515 (ACTIVE)
ESR (ACTIVE)
YS MHA (ACTIVE)
DG HOME TELEHEALTH (ACTIVE)
HTAPPL ((no status))
RA-SCIMAGE-TCP (ACTIVE)
LA7UI3 (ACTIVE)
LA7UI2 (ACTIVE)
LA7UI1 (ACTIVE)
LA7UI4 (ACTIVE)
LA7UI5 (ACTIVE)
LA7UI6 (ACTIVE)
LA7UI7 (ACTIVE)
LA7UI8 (ACTIVE)
LA7UI9 (ACTIVE)
LA7UI10 (ACTIVE)
NPI VISTA (ACTIVE)
NPI FSC (ACTIVE)
MHV SM (ACTIVE)
MHV TIU (ACTIVE)
VBECS (ACTIVE)
VBECS ADT (ACTIVE)
VBECS TRIGGER (ACTIVE)
OERR (ACTIVE)
LA7HDR (ACTIVE)
XUMF 04 MFK (ACTIVE)
XUMF 04 MFN (ACTIVE)
XUMF 04 MFR (ACTIVE)
XUMF 04 MFQ (ACTIVE)
XUPS APP (ACTIVE)
MAG COMRCL PACS (ACTIVE)
MAG VISTA IMGNG (ACTIVE)
MDHL-IN (ACTIVE)
MDHL-OUT (ACTIVE)
MDC ADT OUTBOUND GE (ACTIVE)
MDC CPAN (ACTIVE)
MDC ADT OUTBOUND SPL (ACTIVE)
MDC ADT OUTBOUND PHL (ACTIVE)
MDC CPTP (ACTIVE)
MDC CPDE (ACTIVE)
MDC CPUPI (ACTIVE)
MDC CPCAN (ACTIVE)
MDC CPCT (ACTIVE)
MDC CPCDE (ACTIVE)
MDC ADT OUTBOUND (ACTIVE)
MDC ADT OUTBOUND PIC (ACTIVE)
NIF VISTA (ACTIVE)
NIF FSC (ACTIVE)
VISTA_VTS (ACTIVE)
AITC_VTS (ACTIVE)
GMRC HCP SEND (INACTIVE)
GMRC HCP RECEIVE (INACTIVE)
HMP HL7 (ACTIVE)
IB RFAI VISTA (ACTIVE)
RFAI FSC (ACTIVE)
IB HCSR VISTA (ACTIVE)
IB HCSR EC (ACTIVE)
IB TABLE UPDATE VISTA (ACTIVE)
IB TABLE UPDATE FSC (ACTIVE)
PSJ VISTA (ACTIVE)
PSJ PADE SERVER (ACTIVE)
PSO VISTA PHARM (ACTIVE)
PSO EMI PHARM (ACTIVE)
VPR HL7 (ACTIVE)
GMRC CCRA RECEIVE (ACTIVE)
GMRC CCRA SEND (ACTIVE)
PRF-TRANS-REQ (ACTIVE)
PRF-TRANS-RESP (ACTIVE)
MAG PRECACHE CLIENT (ACTIVE)
SD-CCRA-HSRM (ACTIVE)
SD-CCRA-VISTA (ACTIVE)
GMRC HSRM-CCRA RECEIVE (ACTIVE)
GMRC HSRM-CCRA SEND (ACTIVE)
TIU CCRA SEND (ACTIVE)
TIU HSRM RECEIVE (ACTIVE)
TMP GET CONSULTS (ACTIVE)
TMP SEND CONSULTS (ACTIVE)
SD-TMP-OUT (ACTIVE)
SD-TMP-IN (ACTIVE)
SD TMP APPT RECEIVE (ACTIVE)
SD TMP APPT SEND (ACTIVE)
SD TMP IFS SEND (ACTIVE)
SD TMP IFS RECEIVE (ACTIVE)
SD TMP SEND INTRAFACILITY (ACTIVE)
SD TMP RECEIVE INTRAFACILITY (ACTIVE)
SD TMP SEND CANCEL INTRA (ACTIVE)
SD TMP RECEIVE CANCEL INTRA (ACTIVE)
TIU CCRA RECEIVE (ACTIVE)
TIU HSRM SEND (ACTIVE)
IBCNIU-PIN (ACTIVE)
IBCNIU-PINRESP (ACTIVE)
PSO HOST DISP (ACTIVE)
PSO DISP DISP (ACTIVE)
AVATAR-TIU (ACTIVE)
TIU-AVATAR (ACTIVE)
```


One parameter in that registry is the one the IFCAP slice's HL7 messages name, and the chain from the message the code builds to the application identity it carries is verifiable in four steps. The event protocol `PRCP EV ITEM UPDATE` is `Packages/Kernel/Globals/101+PROTOCOL.zwr:37253`, type `E`; its subscriber is entry `4533`, recorded at `:37259`; that subscriber, `PRCP SU ITEM UPDATE` at `:37261`, carries application `66` in its node `770` at `:37262`; field `770.1 SENDING APPLICATION` of the protocol file is a pointer to file 771 (`Packages/VA FileMan/Globals/DD.zwr:231627`); and entry `66` of the application-parameter registry is `PRCP_SSTATION`, recorded as `i`, INACTIVE, at `Packages/Health Level Seven/Globals/771+HL7 APPLICATION PARAMETER.zwr:452`, with its encoding characters and field separator at `:453` and `:454`. Which logical link carries a message for that application is not determinable from this export: the out-queue application fields of `870` are stored empty in it, which is the reason the link is recorded as `NOT VERIFIED` in section 4. Derivation: `4533` is the subscriber entry number the protocol export records at the cited line, not a count computed here.

### 2.4 HL7: the message layer

Behind the links sit the routines that build, queue and process a message. They are the interfaces an M routine actually calls, and each row below is a tag a routine in this export invokes with a citation.

| Interface | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| Message generation | a protocol name, an array type (`LM` or `GM`), a format flag, a message-pointer parameter and an options array; answered in a result variable of one to three pieces | outbound, queueing the message for a link | `Packages/IFCAP/Routines/PRCPHLFM.m:109`, `Packages/IFCAP/Routines/PRCPHLSO.m:72`, `Packages/IFCAP/Routines/PRCHAAC1.m:106`, `Packages/IFCAP/Routines/PRCPHLQU.m:36` | `Packages/Health Level Seven/Routines/HLMA.m:4`, tag `GENERATE` | VERIFIED |
| Message and segment assembly | a message state array and one segment component value per call; `SET` writes a component, `ADDSEG` appends the segment, `NEWMSG` starts a message | outbound, building the body before generation | `Packages/IFCAP/Routines/PRCHJS06.m:42`, `Packages/IFCAP/Routines/PRCHJS06.m:35` | `Packages/Health Level Seven/Routines/HLOAPI.m:5` (`NEWMSG`), `:91` (`SET`), `:117` (`ADDSEG`) | VERIFIED |
| Message transmission | a message text entry, an event protocol and a result variable; the routine's own comment records that the transaction processor invokes it | outbound | the transaction processor, as `Packages/Health Level Seven/Routines/HLCS.m:5` states | `Packages/Health Level Seven/Routines/HLCS.m:27`, tag `SEND` | VERIFIED |
| Inbound message processing | a message text entry, a logical link and two link parameters; answered in a result variable | inbound | `Packages/Health Level Seven/Routines/HLCS.m:84` | `Packages/Health Level Seven/Routines/HLTP0.m:3`, tag `PROCESS` | VERIFIED |
| Message text store (file 772) | the message text tree the generator and the transmitter read and write; the export's zero node counts `4589` entries (derivation: the entry count the export's zero node records) | both | the generator and the transmitter above | the same two routines; the store is data, not an entry point | VERIFIED |
| Message administration (file 773) | one administered message, with its `BHS` header segment at node `"MSH"` and its status indexes | inbound, as the record of a received or sent message | no routine in this export is cited for writing it | not established | NOT VERIFIED |

### 2.5 Web services

The `18.02` export holds `22` registered web services. Field `.02` is the type (`1` SOAP, `2` REST), field `100` the proxy class name, field `200` the context root and field `201` the availability resource (`Packages/VA FileMan/Globals/DD.zwr:55580`, `:55606`, `:55619`). The direction is outbound for every row: the package is the web-services *client*, and the servers it calls are the separate `18.12` table, which holds `19` servers each with a port (`Packages/VA FileMan/Globals/DD.zwr:55989`), a host (`:55994`) and a status (`:56013`). The caller and implementer are therefore the same pair for every row — the client library's name lookup at `Packages/Web Services Client/Routines/XOBWLIB.m:158` and its proxy factory at `:12` — and only the contract differs, which is why the table carries it per entry.

| Name | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| `CDS WEB SERVICE` | REST, context root `cds-wsclient/cds-service`, availability resource `/isAlive` | outbound | the client library's name lookup | `Packages/Web Services Client/Routines/XOBWLIB.m:12` | VERIFIED |
| `ORDER_CHECKS` | REST, context root `/cstools/`, resource `ordercheck` | outbound | the same lookup | the same factory | VERIFIED |
| `DRUG_INFO` | REST, context root `/cstools/`, resource `druginfo` | outbound | the same lookup | the same factory | VERIFIED |
| `DOSING_INFO` | REST, context root `/cstools/`, resource `dosinginfo` | outbound | the same lookup | the same factory | VERIFIED |
| `MPI_PSIM_EXECUTE` | SOAP, proxy class `MPIPSIM.PSIMWebServicePort`, context root `psim_webservice/PSIMWebService`, resource `?wsdl`, with a stored WSDL definition at node `300` | outbound | the same lookup | the same factory | VERIFIED |
| `PCMM-R GET PC INFO REST` | REST, context root `pcmmr_web/ws/patientSummary`, no resource | outbound | the same lookup | the same factory | VERIFIED |
| `VIAA VISTA TRIGGER SERVICE` | REST, context root `esb/assettrax/services/vistatrigger` | outbound | the same lookup | the same factory | VERIFIED |
| `PSO ERX WEB SERVICE` | REST, context root `/INB-ERX/` | outbound | the same lookup | the same factory | VERIFIED |
| `UPDATE_STATUS` | REST, context root `/PRE/ndf/update/`, resource `status` | outbound | the same lookup | the same factory | VERIFIED |
| `DST GET ID SERVICE` | REST, context root `vs/v2/consultFactor` | outbound | the same lookup | the same factory | VERIFIED |
| `PDMP WEB SERVICE` | REST, context root `csp/resthsb/pdmp/PDMP.API.REST` | outbound | the same lookup | the same factory | VERIFIED |
| `DG UAM AV CANDIDATE` | REST, context root `services/address_validation/v2/candidate` | outbound | the same lookup | the same factory | VERIFIED |
| `DG UAM AV VALIDATE` | REST, context root `services/address_validation/v1/validate` | outbound | the same lookup | the same factory | VERIFIED |
| `PSO DOJ/DEA WEB SERVICE` | REST, context root `/deaInfo/` | outbound | the same lookup | the same factory | VERIFIED |
| `DG VAS WEB SERVICE` | REST, context root `/vsr/` | outbound | the same lookup | the same factory | VERIFIED |
| `ONCO VACCR WEB SERVICE` | REST, no context root or resource recorded in the export | outbound | the same lookup | the same factory | VERIFIED |
| `CCRA WEB SERVICE` | REST, context root `csp/healthshare/ccraint/rest/rdc` | outbound | the same lookup | the same factory | VERIFIED |
| `SD VVS WEB SERVICE` | REST, context root `/vvs/v3/vista/appointments/cancellations/` | outbound | the same lookup | the same factory | VERIFIED |
| `SD VVS WEB SERVICE TEST` | REST, context root `/vvs/v3/vista/appointments/cancellations/` | outbound | the same lookup | the same factory | VERIFIED |
| `PSS PGX-HDR SERVICE` | REST, context root `cds-wsclient/cds-service`, resource `/isAlive` | outbound | the same lookup | the same factory | VERIFIED |
| `CCRA NPI SERVICE` | REST, context root `csp/healthshare/ppms/rest/PPMS/Locations` | outbound | the same lookup | the same factory | VERIFIED |
| `DG RTAU CONTACTINFO` | REST, context root `/ves-contact-brk/contact-info` | outbound | the same lookup | the same factory | VERIFIED |

Two facts qualify that table. First, the proxy factory refuses to construct under an operating system whose `%ZOSF("OS")` value does not contain `OpenM` and then calls an object-script class (`Packages/Web Services Client/Routines/XOBWLIB.m:15`, `:16`), so the SOAP and REST paths this registry declares are written against a host whose object script is present (open question 2). Second, the code that looks a service up by name names two services the registry does not hold, `IBACC VIRR WEB SERVICE` at `Packages/Integrated Billing/Routines/IBY770PO.m:132` and `MPI_PSIM_NEW EXECUTE` at `Packages/Master Patient Index VistA/Routines/MPIFWSC.m:68`, so the registry and the code do not agree on the full set of names.

Two further registries govern a web-service call rather than name a service. `18.13 WEB SERVER LOOKUP KEY` holds `2` keys, `PCMMR SERVER` and `PCMMR TEST SERVER`, which are the names a caller may use in place of a server entry (`Packages/Web Services Client/Globals/18.13+WEB SERVER LOOKUP KEY.zwr:4`, `:5`). The client library resolves the authorization chain at `Packages/Web Services Client/Routines/XOBWLIB.m:170` and `:174`, which is where a service that is not subscribed on a server, or is disabled there, is refused; and the login flag and the password a server carries are that sub-file's own fields at `Packages/VA FileMan/Globals/DD.zwr:56027` and `:56032`, recorded here by location and type with no value.

### 2.6 VistALink

VistALink is a second inbound message interface, with its own message-type registry. File `18.05` holds `3` message types; field `.02` is the message type's namespace, `.03` its category (`1` REQUEST, `2` RESPONSE, `9` OTHER), `.04` whether it requires authentication and `.05` the handler routine (`Packages/VA FileMan/Globals/DD.zwr:55823` onward).

| Name | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| `XOBV RPC REQUEST` | namespace `gov.va.med.foundations.rpc.request`, category REQUEST, authentication required, handler `XOBVRPCI`; the message carries an RPC name that the handler resolves in the file-8994 registry | inbound | the listener's message handler at `Packages/VistALink/Routines/XOBVRPC.m:10` | `Packages/VistALink/Routines/XOBVRPC.m:18`, which looks the RPC name up in `^XWB(8994,"B",…)` | VERIFIED |
| `XOBS REQUEST` | namespace `gov.va.med.foundations.security.request`, category REQUEST, no authentication recorded, handler `XOBSCI` | inbound | the same handler | `Packages/VistALink Security/Routines/XOBSCI.m:1` | VERIFIED |
| `XOBV SYSTEM REQUEST` | namespace `gov.va.med.foundations.vistalink.system.request`, category REQUEST, no authentication recorded, handler `XOBVSYSI` | inbound | the same handler | `Packages/VistALink/Routines/XOBVSYSI.m:1` | VERIFIED |
| VistALink listener | a TCP listener on the port the configuration records, `8000`, with a login handshake before any message (derivation: the port entry of the 18.03 configuration export cited in the row below) | inbound | started by the site, not by a routine in this export | `Packages/VistALink/Routines/XOBVTCPL.m:7`, tag `LISTENER` | VERIFIED |
| VistALink listener configuration | one configuration named `DEFAULT` with one port entry | local | the listener above | `Packages/VistALink/Globals/18.03+VISTALINK LISTENER CONFIGURATION.zwr:4`, `:5` | VERIFIED |

The three message types share the RPC dispatch: the `XOBV RPC REQUEST` handler reads the registry entry for the name the client sent and checks its availability before running it (`Packages/VistALink/Routines/XOBVRPC.m:21`, `:24`), which is why the file-8994 registry governs both the Broker and VistALink. The startup log beside the configuration holds no rows, so nothing in this export records a listener run.

## 3 The loopback bridge

The crate provides exactly one network service, and this section records it as it stands. It is Rust-only infrastructure with no MUMPS counterpart (`rust/ifcap-po-inquiry/SPEC.md:1033`), and it is the interface a person uses to run one input sequence against the original and against the port from one screen.

### 3.1 What it is, and where it binds

It is an HTTP/1.1 server that serves a single-page front-end and three session endpoints, and its module comment states the trust boundary in the same breath as the absence of the usual machinery: "There is no authentication, TLS or session state: the trust boundary is the loopback address the caller binds" (`rust/ifcap-po-inquiry/src/bridge.rs:18`). The library takes the listener as an argument rather than binding one — `pub fn serve(listener: TcpListener, mumps: MumpsMode)` at `rust/ifcap-po-inquiry/src/bridge.rs:169` — and the binary is what chooses the address, `const ADDRESS: &str = "127.0.0.1:8080"` at `rust/ifcap-po-inquiry/src/bin/bridge.rs:42`, bound at `:63`, with a refused bind reported as `port 8080 on 127.0.0.1 is already in use` at `:68`.

A request must also name a loopback host, which is a separate check from the bind. `parse_head` rejects an absolute-form authority that is not loopback with `HOST NOT ALLOWED` (`rust/ifcap-po-inquiry/src/bridge.rs:814`), repeats the check on the single `Host` header (`:842`), and `is_loopback_host` at `:1007` accepts exactly `127.0.0.1`, `localhost` in any case and `[::1]`, each with any port or none (`:1014`). The module comment at `:19` gives the reason: a page whose own name an attacker resolves to the loopback address reaches nothing of the bridge.

### 3.2 The route set

Seven matching rules cover every request; anything else is a 404. The routing entry point is `route` at `rust/ifcap-po-inquiry/src/bridge.rs:1205`, which tries a static file first (`:1207`), then the `/api/` prefix (`:1213`), then answers `NOT_FOUND` (`:1217`).

| Route and method | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| `GET /` and `GET /index.html`, and `HEAD` of each | the front-end page, `text/html; charset=utf-8`, read from `frontend/` at request time; a file that cannot be read is a 404 | inbound | a browser | `rust/ifcap-po-inquiry/src/bridge.rs:1224`, served at `:1233` | VERIFIED |
| `GET /style.css` | the stylesheet, `text/css; charset=utf-8`, read at request time | inbound | the page above | `rust/ifcap-po-inquiry/src/bridge.rs:1225` | VERIFIED |
| `GET /app.js` | the front-end script, `text/javascript; charset=utf-8`, read at request time | inbound | the page above | `rust/ifcap-po-inquiry/src/bridge.rs:1226` | VERIFIED |
| `GET /api/status` | JSON `mumps_mode`, `recorded`, `ready` and `incomplete`, read afresh on every request | inbound | the front-end's one status request on load | `rust/ifcap-po-inquiry/src/bridge.rs:1266`, body from `:1268` | VERIFIED |
| `POST /api/rust/session` | request `{"inputs": [string, …]}` with `Content-Type: application/json`; answer 200 with the transcript and a return value, or the inquiry error's status | inbound | the front-end's `SEND` | `rust/ifcap-po-inquiry/src/bridge.rs:1280`, running `:1933` | VERIFIED |
| `POST /api/mumps/session` | the same request; answer 200 with the recording's raw transcript and return value, or 502 with the cause | inbound | the front-end's MUMPS selection | `rust/ifcap-po-inquiry/src/bridge.rs:1279`, running `:1946` | VERIFIED |
| `POST /api/compare/session` | the same request; answer 200 with both raw outputs and the boolean `match`, or 502 `MUMPS: <cause>`/`RUST: <error>` | inbound | the front-end's compare selection | `rust/ifcap-po-inquiry/src/bridge.rs:1281`, running `:1958` | VERIFIED |
| any other target | 404 `{"error": "NOT FOUND"}`, a query string included | — | — | `rust/ifcap-po-inquiry/src/bridge.rs:1217` | VERIFIED |

Two route names that a reader of an earlier plan may expect are not routes, and the crate's own tests are where the distinction is pinned: `POST /api/java/session` answers 404 `UNKNOWN BACKEND` because the backend names the match accepts are `mumps`, `rust` and `compare` (`rust/ifcap-po-inquiry/src/bridge.rs:1282`), and `POST /api/rust/other` answers 404 `NOT FOUND` because only `session` follows a backend name (`:1275`). Both assertions are in the test module, at `rust/ifcap-po-inquiry/src/bridge.rs:5312` and `:5317`.

### 3.3 Limits, refusals and the 502

| Limit | Value and where it is declared | Effect | Tag |
|---|---|---|---|
| Longest request line plus headers | 16 KiB, `MAX_HEAD` at `rust/ifcap-po-inquiry/src/bridge.rs:69` | a longer head is a 400 | VERIFIED |
| Longest request body | 1 MiB, `MAX_BODY` at `rust/ifcap-po-inquiry/src/bridge.rs:71` | `BODY TOO LARGE` at `:673` | VERIFIED |
| Concurrent connections | 64, `MAX_CONNECTIONS` at `rust/ifcap-po-inquiry/src/bridge.rs:82` | further connections wait in the backlog | VERIFIED |
| Time to read a request | 5 s, `REQUEST_TIME` at `rust/ifcap-po-inquiry/src/bridge.rs:67` | one deadline for the whole body | VERIFIED |
| Silent connection | 5 s, `IO_TIMEOUT` at `rust/ifcap-po-inquiry/src/bridge.rs:64` | the connection is closed | VERIFIED |
| JSON nesting depth | 64, `MAX_JSON_DEPTH` at `rust/ifcap-po-inquiry/src/bridge.rs:98` | a deeper body is `MALFORMED JSON` | VERIFIED |
| Decoded inputs held at once | `MAX_HELD_INPUTS` at `rust/ifcap-po-inquiry/src/bridge.rs:109`, free below `1024` inputs at `:102` | a heavier session waits for its charge | VERIFIED |
| Live-mode output and time | `LIVE_OUTPUT_LIMIT` at `rust/ifcap-po-inquiry/src/bridge.rs:116` and `LIVE_TIMEOUT` at `:115` | the `docker exec` child is bounded | VERIFIED |
| One session's transcript | `SESSION_OUTPUT_LIMIT` at `rust/ifcap-po-inquiry/src/mumps.rs:544` | the session stops at its first read past the limit | VERIFIED |

The MUMPS-side refusal is the one a reader meets first. `NOT_RECORDED` is a constant at `rust/ifcap-po-inquiry/src/bridge.rs:1840`, `mumps_session` answers 502 with its body at `:1949`, and a capture file that cannot be read becomes `NOT RECORDED (unreadable: <cause>)` at `:2025`. COMPARE prefixes the same cause with the side that produced it, `MUMPS: <cause>` at `:1961` and `RUST: <error>` at `:1965`. A case with no recording therefore reaches the browser as a 502 and is never a pass, which is the rule the parity corpus records for a case with no usable capture (`rust/ifcap-po-inquiry/SPEC.md:1459`).

### 3.4 The bridge holds no business logic

The bridge adapts requests and calls the crate's public API. `rust_session` calls `inquire` and maps its error, at `rust/ifcap-po-inquiry/src/bridge.rs:1934` and `:1939`; the capture content it serves is read only through `crate::golden`, which the module comment states at `:36` and which makes `src/golden.rs` the crate's only reader of any capture or corpus file. A request supplies only `inputs` and, through its path, the backend, as the module comment states at `rust/ifcap-po-inquiry/src/bridge.rs:30`; the session's identity is not a request field at all but the fixed recorded context `STUB_CONTEXT` — `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` — declared at `rust/ifcap-po-inquiry/src/inquiry.rs:117` and validated key by key against each capture's recorded context at `rust/ifcap-po-inquiry/src/inquiry.rs:114`. The store the session reads is loaded once, before anything is served, by `load_fixtures` (`rust/ifcap-po-inquiry/src/store.rs:345`) through `load_store` at `rust/ifcap-po-inquiry/src/bridge.rs:174`, and the bridge opens no `.zwr` file of its own. The crate's public surface is the five modules declared at `rust/ifcap-po-inquiry/src/lib.rs:13` to `:18` plus the two re-exports at `:20` and `:21`; the `mumps` module is private (`:17`), and `bridge` exposes only `MumpsMode` (`rust/ifcap-po-inquiry/src/bridge.rs:142`) and `serve` (`:169`).

It is also the crate's only network surface, and the crate has nothing beside it: the source contract's out-of-scope list names "any network service other than the loopback bridge, FFI or C bindings" and an async runtime (`rust/ifcap-po-inquiry/SPEC.md:1273`), and the crate declares an empty `[dependencies]` table, so no HTTP framework and no runtime could be linked in. The one command the bridge runs is `docker exec` in live mode, built with `Command::new(program)` at `rust/ifcap-po-inquiry/src/bridge.rs:2245`, and no request field reaches a command line (`:31` to `:34`).

This run changes no bridge file: `rust/ifcap-po-inquiry/src/bridge.rs`, `rust/ifcap-po-inquiry/src/bin/bridge.rs` and `rust/ifcap-po-inquiry/tests/bridge.rs` are read here and are byte-identical at the end of it.

## 4 Interfaces the IFCAP slice touches

The IFCAP slice is `Packages/IFCAP/Routines/`, and the question this section answers is which of the interfaces above an IFCAP option actually reaches. Every answer is a count of files or a citation, and where the answer is "none" that is the finding.

| Interface | Does the IFCAP slice reach it? | Evidence | Tag |
|---|---|---|---|
| Remote procedure, inbound | yes, four entries | the four registry entries of section 2.1 and their routines' tags | VERIFIED |
| Remote procedure, outbound through the Broker | no | `grep -l '\^XWB' Packages/IFCAP/Routines/*.m \| wc -l` answers `0` | VERIFIED |
| HL7 message generation | yes, `10` call sites in `9` routines | `Packages/IFCAP/Routines/PRCPHLFM.m:109`, `PRCPHLSO.m:72`, `PRCPHLQU.m:36`, `PRCHAAC1.m:106`, `PRCVIMF.m:22`, `PRCVEE1.m:106`, `PRCVPOSD.m:24`, `PRCVVMF.m:18`, `PRCVMON.m:189` and `:302` | VERIFIED |
| HL7 message and segment assembly | yes, `5` routines | `Packages/IFCAP/Routines/PRCHJS06.m:35` and `:42`, with `PRCHJS05.m`, `PRCHJS04.m`, `PRCHJR01.m` and `PRCHJR02.m` in the same family | VERIFIED |
| HL7 field extraction from a message | yes, `8` routines | `Packages/IFCAP/Routines/PRCVRCG.m:35` calls `$$FLD^HLCSUTL`, which is `Packages/Health Level Seven/Routines/HLCSUTL.m:55`; `PRCHAAC2.m`, `PRCPHLP.m`, `PRCPHLQ.m`, `PRCPHLU.m`, `PRCVIMF.m`, `PRCVPOSD.m` and `PRCVVMF.m` do the same | VERIFIED |
| HL7 inbound processing driver | no | `grep -l 'HLTP' Packages/IFCAP/Routines/*.m \| wc -l` answers `0`; IFCAP parses a message handed to it rather than driving the processor | VERIFIED |
| The link a generated message travels on | not established | section 2.3's chain ends at application parameter `PRCP_SSTATION`, recorded inactive, and the out-queue application fields are empty in the export | NOT VERIFIED |
| VistALink | no | `grep -l 'XOBV\|XOB(' Packages/IFCAP/Routines/*.m \| wc -l` answers `0` | VERIFIED |
| Web services | no | `grep -l 'XOBW' Packages/IFCAP/Routines/*.m \| wc -l` answers `0` | VERIFIED |
| The loopback bridge | no | the bridge is Rust-only with no MUMPS counterpart (`rust/ifcap-po-inquiry/SPEC.md:1033`), and no IFCAP routine names it | VERIFIED |
| Any interface on the ported option's own call tree | no | `grep -il "HLCS\|HL7\|DOMAIN"` over the ten routines of the ported option's call tree returns nothing (`rust/ifcap-po-inquiry/SPEC.md:2680`) | VERIFIED |

Two consequences follow for the ported option itself. Option `PRCH DISPLAY PO` enters `EN3^PRCHRPT` and its closure, at depth three, is `207` routines (`blueprint/understand/data/closures.csv:86`, the row for option 1901); none of the ten routines on its call tree references an HL7 or domain node, which is why the port needed no interface at all beyond the store it reads. And the four RPCs above enter routines that are not on that call tree, so the port's read-only surface and the slice's inbound RPC surface are disjoint: artifact 02 records the same four entries rather than an absence.

## 5 What this catalog does not cover

This catalog records interfaces and nothing about their security design: there is no authentication or authorisation scheme described, no TLS or transport-security design, and no key management, even though the records it cites carry authentication flags, an availability value per RPC, and credential fields whose location this document names while recording no value. It states no API versioning policy, because the export holds version and patch identifiers per registry rather than a policy. It describes no target-state interface: plan artifact 03 owns the target integration architecture, and nothing here is a plan for what an interface becomes. It lists no interface that could not be evidenced — an interface whose registry line could not be opened or whose implementer could not be cited is absent rather than footnoted, and the two table rows and the four open questions marked `NOT VERIFIED` above name what is missing instead of guessing at it. Two questions it deliberately leaves where it found them: which component invokes each registered web service, and which logical link carries a message generated for `PRCP_SSTATION`. Both are marked `NOT VERIFIED` above, and neither is answered by inference from the shape of the data.
