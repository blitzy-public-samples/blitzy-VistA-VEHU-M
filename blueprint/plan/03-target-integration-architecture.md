# 03 Target integration architecture (P3-09)

This document answers one question for the interfaces the migration actually touches: which side serves each of them while both sides exist, what has to happen before that can change, and what its contract may never do. Everything that does not touch migrated code is outside it by definition, and the present state of every interface is [06 API and integration catalog](../understand/06-api-and-integration-catalog.md)'s subject rather than this document's.

## Purpose and scope

Six things, and nothing else. It reproduces the five-field interface row that artifact 06 defines, so the two documents can be diffed rather than merely compared (section 1). It gives one row to every interface that touches migrated code, with the five fields copied from artifact 06's own row of that interface (section 2). It gives each interface a coexistence stance — `M`, `Rust` or `both during the transition` — with the condition that ends the transition (section 3). It states each interface's future contract as three classes of obligation: what stays byte-compatible while both sides exist, what may change only after acceptance, and what may never change (section 4). It names the interfaces deliberately not migrated, with a reason for each (section 5), and draws the migration boundary in one table (section 6). Section 7 says what it does not decide.

Its unit is the interface, not the option: a row here binds every option whose closure crosses it. Artifact 06's own answers choose the rows, and the test behind them is stated once: an interface touches migrated code when its caller or its implementer sits inside the migration boundary, which is the IFCAP slice `Packages/IFCAP/Routines/` and the crate `rust/ifcap-po-inquiry`. On the Rust side of that boundary there is exactly one interface, the loopback bridge, and the crate has nothing beside it (`rust/ifcap-po-inquiry/SPEC.md:1273` names any other network service as out of scope).

Out of scope here, and named so that no reader takes this file for more than it is. It states no order of work: [13 Implementation sequencing](13-implementation-sequencing.md) (P4-05) does. It estimates no effort and states no price: [10 Effort estimation](10-effort-estimation.md) (P4-04) and [24 Pricing](24-pricing.md) (P5-06) do. It designs no component and traces no entry point through one: [02 High-level design](02-high-level-design.md) (P3-06) does, and it is present in this tree at that path, which the Missing list now records. It gives no package a retain, modify, add or retire verdict (P3-04), states no switch-over procedure and no rollback (P4-07), records no parity case and no test procedure (P4-10) and performs no acceptance act (P5-05). It changes no code: not one line under `rust/ifcap-po-inquiry/src/` or `frontend/` moves to produce it.

## Sources read

Every source below was opened in this checkout while this document was written. A registry's presence is a directory listing, never a file name, which is the rule artifact 06 established and this document re-checks rather than inherits.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The interface catalogue | `blueprint/understand/06-api-and-integration-catalog.md` | read directly: the presence listing at `:63-138`, the catalogue from `:140`, the bridge from `:724`, the IFCAP reach table at `:775-793` | the interface set, the five fields of every row, and which interface the slice reaches | VERIFIED |
| The target-state architecture | `blueprint/plan/01-target-state-architecture.md` | read directly: the coexistence rule at `:114-133`, what stays in M at `:180-195`, and the deferral of interface contracts to this file at `:217` | the interfaces that stay in M, and the coexistence rule this document's stances follow | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | read directly: the parity reference at `:171-210`, the degraded-mode rules at `:212-241` | the three elements parity is defined on, and the rule that a case with no recording is never a pass | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly: the Rust-only infrastructure list at `:1033`, the port rules at `:1051`, the scope statement at `:1266`, the out-of-scope list at `:1273`, the corpus verdicts at `:1455-1461`, the delivery-order gate at `:4100` | the obligations that may never change | VERIFIED |
| The bridge | `rust/ifcap-po-inquiry/src/bridge.rs` | read directly: the module comment at `:18`, `serve` at `:169`, `route` at `:1205`, the static path table at `:1222-1229`, `route_api` at `:1257`, the status route at `:1266`, the backend match at `:1278-1283`, the limits at `:69`, `:71` and `:98`, the refusal constant at `:1840`, the session functions at `:1933` and `:1946` | the crate's only network surface: its route set, its status set, its limits and its refusals | VERIFIED |
| The bridge binary | `rust/ifcap-po-inquiry/src/bin/bridge.rs` | read directly: the address constant at `:42` | the one address the crate binds, which the library never chooses for itself | VERIFIED |
| The crate root | `rust/ifcap-po-inquiry/src/lib.rs` | read directly: `#![forbid(unsafe_code)]` at `:9`, the module list at `:13-18`, the private `mumps` module at `:17`, the re-exports at `:20-21` | the public surface of which the bridge is one module | VERIFIED |
| The session identity | `rust/ifcap-po-inquiry/src/inquiry.rs` | read directly: `InquiryOutput` at `:46-60`, `STUB_CONTEXT` at `:117-122` | the fixed identity no interface may let a caller supply, and the transcript-and-returned pair a contract keeps | VERIFIED |
| The capture reader | `rust/ifcap-po-inquiry/src/golden.rs` | read directly: the exit input at `:89`, `validate_context` at `:516` | the one reader of every capture, and the context check that makes a mismatched capture unusable rather than comparable | VERIFIED |
| The store | `rust/ifcap-po-inquiry/src/store.rs` | read directly: `Store::from_zwr` at `:198`, `load_fixtures` at `:345` | the only two doors to the data, which no interface may open again | VERIFIED |
| The verdicts | `rust/ifcap-po-inquiry/tests/equivalence.rs` | read directly: `NOT_COMPARED` at `:93`, the four verdict constants at `:621-624` | the vocabulary the transition's evidence is graded in | VERIFIED |
| The RPC registry | `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr` | read directly: the zero node count, `4558` entries (derivation: the count the export's zero node records); the four entries naming an IFCAP routine at `:31980`, `:41829`, `:41842` and `:41851` | the inbound RPC surface the slice implements, which stays in M | VERIFIED |
| The remote-application registry | `Packages/Kernel/Globals/8994.5+REMOTE APPLICATION.zwr` | read directly: the zero node count, `42` entry nodes, and the first row's fields without its values | the registry that is present and that no IFCAP routine reads | VERIFIED |
| The web-service registries | `Packages/Web Services Client/Globals/18.02+WEB SERVICE.zwr`, `18.12+WEB SERVER.zwr`, `18.13+WEB SERVER LOOKUP KEY.zwr` | read directly: the zero node counts, `22`, `19` and `2` entry nodes | the outbound registries that are present and that no IFCAP routine reaches | VERIFIED |
| The HL7 registries | `Packages/Health Level Seven/Globals/870+HL LOGICAL LINK.zwr`, `771+HL7 APPLICATION PARAMETER.zwr`, `773+HL7 MESSAGE ADMINISTRATION.zwr` | read directly: the zero node counts `156` and `276`, the one administered message the file-773 export holds at `Packages/Health Level Seven/Globals/773+HL7 MESSAGE ADMINISTRATION.zwr:4`, and the IFCAP-named links and parameters artifact 06 lists | the HL7 surface the slice names as data rather than calls | VERIFIED |
| The VistALink registries | `Packages/VistALink/Globals/18.05+VISTALINK MESSAGE TYPE.zwr`, `18.03+VISTALINK LISTENER CONFIGURATION.zwr`, `18.04+VISTALINK LISTENER STARTUP LOG.zwr` | read directly: `3` entry nodes in 18.05, the listener configuration, and the startup log's absence of rows; `ls -d Packages/XOB*` answers "No such file or directory" | the second inbound message interface, present as two packages, that no IFCAP routine reaches | VERIFIED |
| The scope of delivery | `blueprint/plan/19-defined-scope-of-delivery.md` | read directly: the "must not be built" row at `:120`, the infrastructure exclusion at `:131` | the two lists that fix what may never change | VERIFIED |
| The migration strategy | `blueprint/plan/15-migration-strategy.md` | read directly: the switch-over rule and its five conditions at `:149` | the condition that ends an interface's transition, stated as one recorded and deliberate acceptance for the option | VERIFIED |

## How produced

| Step | Method | Result | Tag |
|---|---|---|---|
| The interface set | artifact 06's IFCAP reach table read row by row, its "yes" answers taken as touching migrated code and its "no" answers as not, then the bridge added because the crate implements it | `7` M-side interface rows and `2` bridge rows in section 2; `5` families in section 5 | VERIFIED |
| The row fields | the five fields copied from artifact 06's row of the same interface, with the artifact's own names for the interface unchanged and no field of this document's added to them | every row of section 2 diffable against its artifact 06 counterpart | VERIFIED |
| The presence facts | quoted from artifact 06 and re-checked here by listing each registry, in the same way artifact 06 checked its own planning input | `18.02`, `18.12`, `18.13`, `8994`, `8994.1`, `8994.5`, `870`, `771`, `770`, `773`, `18.03`, `18.04`, `18.05` and the bridge present; a directory named `XOB*` absent; the file-`8994` registry present under `Packages/RPC Broker/Globals/` rather than under `Packages/Kernel/Globals/` | VERIFIED |
| The crate facts | each claim traced to a line opened in this checkout, with a full path wherever the basename occurs more than once in the tree | every path and line cited in sections 2 to 6 opened at the line given | VERIFIED |
| The stances | each interface placed by three questions: does the crate implement it, does the slice reach it, and does a write cross it | `7` `M`, `1` `Rust` and `1` `both during the transition` | INFERRED |
| The obligations | each stated as a prohibition on a later change and cited to the line that fixes it | `3` classes of obligation per interface in section 4 | INFERRED |
| Text checks | searches of this file for the three placeholder strings, for a calendar date, for a currency amount and for a credential value | no match in any of the four; the one export row whose fields carry an access-code-shaped value is cited by line and its value is never quoted | VERIFIED |

## Assumptions

- An interface touches migrated code when either its caller or its implementer is inside the migration boundary, the IFCAP slice and the crate. Artifact 06's reach table gives that test its answers interface by interface, and a routine calling another routine inside one system is not an interface at all. — VERIFIED
- The five fields of an interface row are artifact 06's and this document adds none of its own to them; the plan attributes — the coexistence stance, the condition that ends the transition, the artifact that owns the future contract — sit in a separate table keyed by the same interface names, so section 2 stays diffable against artifact 06 row for row. — INFERRED
- Coexistence ends for an option only when that option's parity evidence is accepted, a deliberate act no artifact of this set has performed; until then M is the source of truth and the Rust side is a claim about it. — VERIFIED
- No interface is added by this document. The crate's only network surface is the bridge, the plan introduces no second one, and no row of section 2 proposes an endpoint, a port, a protocol or an authentication scheme that the tree does not already carry. — VERIFIED
- A registry's presence is settled by a directory listing of the checkout at the base commit, not by a file name and not by an earlier document's expectation; where a listing contradicted the planning input this artifact was briefed with, the listing is what this document records. — VERIFIED
- A claim whose owning artifact is absent from the tree is tagged `NOT VERIFIED` and named under Missing, and no row is filled from the shape of the data. — VERIFIED

## Open questions

- Where a generated HL7 message actually travels. Artifact 06 records the chain ending at application parameter `PRCP_SSTATION`, which is recorded inactive, with the out-queue application fields empty, so the generation interface's contract is stated at the routine boundary and not at the link boundary. — NOT VERIFIED
- Which artifact states the procedure that carries the acceptance act out. The rule the act applies belongs to `15-migration-strategy.md` (P4-07) and is cited at `blueprint/plan/15-migration-strategy.md:149`; the procedure itself belongs to `23-validation-and-acceptance-framework.md` (P5-05), which is present in this tree at `blueprint/plan/23-validation-and-acceptance-framework.md`, and this document states the obligation in its own terms without quoting a row of it. — NOT VERIFIED
- Whether a future increment will need an interface this document does not name. Increment 1 is closed by its gate and delivers no code, no later increment is built, and the plan names no option that crosses an interface outside the rows below. — INFERRED
- Whether the bridge's MUMPS and COMPARE routes change once an option's parity evidence is accepted. Nothing in this plan removes a route, and whether a later round does is that round's decision rather than this artifact's. — INFERRED
- Which YottaDB release the recording image carries, since no release string exists anywhere in the checkout. The obligation that a re-record precedes any parity claim resting on the release is stated without a version, and `blueprint/plan/DEGRADATION-LOG.md:186` records the gap. — NOT VERIFIED

## Missing

- `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05) is present in this tree, delivered after this artifact was written. It states the procedure that carries out the acceptance act section 3 turns on: section 3 cites the rule at `blueprint/plan/15-migration-strategy.md:149` and names `23` for the procedure, which this document states as a precondition of its own rather than quoting, and that is what the open questions carry as `NOT VERIFIED`.
- `blueprint/plan/02-high-level-design.md` (P3-06), `04-current-to-future-gap-analysis.md` (P3-04), `05-functional-requirements.md` (P3-02), `06-functional-parity-matrix.md` (P3-11), `07-requirements-traceability-matrix.md` (P3-12), `16-master-test-strategy.md` (P4-10) and `22-customer-responsibilities.md` (P5-04) are all present in this tree at their `blueprint/plan/` paths. This document names `04`, `16` and `23` as the owners of obligations it states, and it depends on none of the seven for a statement of its own.
- No interface in this document is evidenced by a recording made in this run. No Docker command and no recording script runs here, so every capture-dependent claim about an interface quotes a committed artifact and none is re-measured.

## 1 The interface row contract, quoted from artifact 06

Artifact 06 fixes the row and this document uses it unchanged: five facts plus the artifact's own `Tag` column, which `blueprint/understand/06-api-and-integration-catalog.md:142` calls the section's whole method. Artifact 06 heads the first column `Name` in its Remote Procedure table and `Route and method` in its bridge table (`blueprint/understand/06-api-and-integration-catalog.md:160` and `:738`); those are the same field, and this document writes `Interface` throughout, which is the heading artifact 06 uses in every other table.

| Field | What the field states | Where artifact 06 fixes it | Tag |
|---|---|---|---|
| `Interface` | the name the boundary is invoked or declared by: a registry entry's own name, a tag a routine calls, or a route a caller requests | the five-field header at `blueprint/understand/06-api-and-integration-catalog.md:160`, and its bridge form at `:738` | VERIFIED |
| `Contract` | what crosses the boundary: the parameters in order, the shape of the answer, and the value set the registry or the dictionary imposes on it | the same header's second column, `blueprint/understand/06-api-and-integration-catalog.md:160` | VERIFIED |
| `Direction` | inbound, outbound or both, as the registry's value set implies; for a logical link it is read from the device type, which artifact 06 records as an inference | the same header's third column, `blueprint/understand/06-api-and-integration-catalog.md:160`, with the device-type rule at `:194` | VERIFIED |
| `Callers` | the code that invokes the interface, cited to a line, or the client that reaches it where no routine in the export does | the same header's fourth column, `blueprint/understand/06-api-and-integration-catalog.md:160` | VERIFIED |
| `Implementing routine` | the routine and tag that carries the interface, cited, or the crate path where the crate is what implements it | the same header's fifth column, `blueprint/understand/06-api-and-integration-catalog.md:160`, and the crate-path form at `:740` | VERIFIED |

Two attributes of an interface row this field set does not carry are stated separately rather than added as a sixth field, because neither is a fact about the interface. A stance is the plan's decision about which side serves the interface, and an owning artifact is an allocation this document makes; both belong in section 3, keyed by the interface name section 2 gives, so that every row of section 2 can still be diffed against artifact 06's row of the same interface without a column this document invented.

## 2 A row per interface that touches migrated code

Artifact 06's IFCAP reach table decides membership (`blueprint/understand/06-api-and-integration-catalog.md:779-791`): its "yes" answers are the interfaces the slice reaches, and its "no" answers are the section 5 set. To those this document adds the crate's own bridge, because the crate is what implements it. The nine rows below are therefore the whole interface surface the migration touches, and every one of them is a subset of an artifact 06 row rather than a discovery of this document's.

| Interface | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| I-01 Remote procedure dispatch, inbound, through the four IFCAP registry entries | a registry entry's `TAG^ROUTINE` invoked with the client's parameters after the entry's availability check, the answer shaped by the entry's return type | inbound | the Broker's message handler at `Packages/RPC Broker/Routines/XWBRPC.m:102` | `Packages/RPC Broker/Routines/XWBRPC.m:7`, the request handler; the four IFCAP entries implement it at the tags section 2.1 lists | VERIFIED |
| I-02 HL7 message generation | a protocol name, an array type `LM` or `GM`, a format flag, a message-pointer parameter and an options array, answered in a result of one to three pieces | outbound, queueing the message for a link | `Packages/IFCAP/Routines/PRCPHLFM.m:109`, one of `10` call sites in `9` IFCAP routines (`blueprint/understand/06-api-and-integration-catalog.md:783`) | `Packages/Health Level Seven/Routines/HLMA.m:4`, tag `GENERATE` | VERIFIED |
| I-03 HL7 message and segment assembly | a message state array and one segment component value per call; `NEWMSG` starts a message, `SET` writes a component, `ADDSEG` appends a segment | outbound, building the body before generation | `Packages/IFCAP/Routines/PRCHJS06.m:42` and `:35`, with `PRCHJS05.m`, `PRCHJS04.m`, `PRCHJR01.m` and `PRCHJR02.m` in the same family, `5` IFCAP routines in all (`blueprint/understand/06-api-and-integration-catalog.md:784`) | `Packages/Health Level Seven/Routines/HLOAPI.m:5`, `:91` and `:117` | VERIFIED |
| I-04 HL7 field extraction from a message | a message node and a field number, answered with the field's value | inbound, reading a message handed to the routine | `Packages/IFCAP/Routines/PRCVRCG.m:35`, one of `8` IFCAP routines (`blueprint/understand/06-api-and-integration-catalog.md:785`) | `Packages/Health Level Seven/Routines/HLCSUTL.m:55`, tag `FLD` | VERIFIED |
| I-05 HL7 application parameter, file `771`, `276` entries | the application name, its facility name, its message and segment selections, its field separator and encoding characters, and its country code | both, since one registry names the sending and the receiving side | the message builder at `Packages/Health Level Seven/Routines/HLMA.m:4`; IFCAP names `PRCP_SS_VISTA` and `PRCP_SSTATION`, both recorded inactive (`blueprint/understand/06-api-and-integration-catalog.md:440`) | `Packages/Health Level Seven/Routines/HLMA.m:4`, tag `GENERATE` | VERIFIED |
| I-06 HL7 logical link, file `870`, `156` entries | the link a message travels on, carrying its transport type as a pointer to file `869.1` and a device type that implies the direction | both, as a store-and-forward path | the message transmitter at `Packages/Health Level Seven/Routines/HLCS.m:27`; IFCAP names the links `PRCPSSOMNI`, `PRCPSSPYXS`, `PRCPFRPYXS`, `PRCPFROMNI`, `PRCVDYNA`, `IFCAP_FPDS` and `PRCHJ_ECMS` among them (`blueprint/understand/06-api-and-integration-catalog.md:246-249`) | the transport driver the link's type names, at `blueprint/understand/06-api-and-integration-catalog.md:187` | VERIFIED |
| I-07 HL7 message text store, file `772`, and message administration, file `773` | the message tree the generator and the transmitter read and write, and one administered message with its `MSH` header segment and status indexes | both | the generator and the transmitter above | the store is data rather than an entry point, and no routine in the export is cited for writing the file-`773` entry (`blueprint/understand/06-api-and-integration-catalog.md:675`) | NOT VERIFIED |
| I-08 The loopback bridge's page, stylesheet, script and status routes | `GET /` and `GET /index.html` and `HEAD` of each answered as `text/html; charset=utf-8`, `GET /style.css` and `GET /app.js` with their own types, and `GET /api/status` answered with the JSON keys `mumps_mode`, `recorded`, `ready` and `incomplete`; each file read from `frontend/` at request time, an unreadable one a 404 | inbound | a browser, and the page's one status request on load | `rust/ifcap-po-inquiry/src/bridge.rs:1222` for the path table, `:1233` for the read, `:1266` for the status route | VERIFIED |
| I-09 The loopback bridge's three session routes | `{"inputs": [string, "..."]}` as JSON with `Content-Type: application/json`, answered 200 with the transcript and the return value, or the inquiry error's status, or 502 with the cause prefixed by the side that produced it | inbound | the front-end's `SEND`, MUMPS and compare selections, in `frontend/app.js` | `rust/ifcap-po-inquiry/src/bridge.rs:1257`, running `:1933`, `:1946` and the compare arm at `:1961` | VERIFIED |

Six artifact 06 rows are accounted for here without being given an interface row of their own, and naming each of them is what makes "every interface that touches migrated code has a row" a checkable claim rather than a summary.

| Artifact 06 row | Where this document accounts for it | Tag |
|---|---|---|
| RPC permission check, tag `CHKPRMIT` | a control applied to I-01's dispatch rather than a boundary the slice crosses, named in I-01's contract; `Packages/RPC Broker/Routines/XWBSEC.m:5` | VERIFIED |
| The four transport types of file `869.1` | what decides I-06's driver and its direction, at `blueprint/understand/06-api-and-integration-catalog.md:187` | VERIFIED |
| The device-type census of file `870` | what decides I-06's direction, at `blueprint/understand/06-api-and-integration-catalog.md:194` | VERIFIED |
| Message transmission, tag `SEND` | the driver of I-06's link, recorded as that row's caller; `Packages/Health Level Seven/Routines/HLCS.m:27` | VERIFIED |
| The bridge's catch-all `404` | an obligation of I-08 rather than a route of its own: the seven matching rules split four and three between I-08 and I-09 (`blueprint/understand/06-api-and-integration-catalog.md:736`) | VERIFIED |
| HL7 non-DHCP application parameter, file `770` | no row, because artifact 06 cites no IFCAP caller for it and the export is read by the DHCP-era path rather than by the message builder the slice calls | VERIFIED |

One row of section 2 is `NOT VERIFIED` and stays that way: the file-`773` entry has no implementing routine cited anywhere in the export, so its contract is recorded at the store rather than at a writer. Nothing fills it.

### 2.1 The four registry entries behind I-01

The inbound RPC surface the slice implements is exactly these four entries of the `4558` the registry holds (derivation: the zero node count of that export), and each is resolved to the tag its routine carries. The names, contracts and tags are artifact 06's rows, reproduced so that the count is auditable rather than asserted.

| Registry entry | Contract | Direction | Callers | Implementing routine | Tag |
|---|---|---|---|---|---|
| `RMPR CHECK FUND CONTROL POINT` | four parameters `RESULTS,DUZ,PRCSITE,PRCFCP`, return type `2` ARRAY, availability `P` PUBLIC (`Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr:31980`) | inbound | the dispatch of I-01 | `Packages/IFCAP/Routines/PRCH7PA4.m:74`, tag `END` | VERIFIED |
| `PRCHL LIST` | five parameters `RESULT,DATE1,DATE2,FLEXF,FLEX2,FLEX3`, return type `4` GLOBAL ARRAY, availability `A` AGREEMENT (`Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr:41829`) | inbound | the dispatch of I-01 | `Packages/IFCAP/Routines/PRCHL4.m:31`, tag `EN` | VERIFIED |
| `PRCHL LIST X` | two parameters `RESULT,RMPRFLD`, return type `4` GLOBAL ARRAY, availability `A` AGREEMENT (`Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr:41842`) | inbound | the dispatch of I-01 | `Packages/IFCAP/Routines/PRCHL5.m:12`, tag `EN` | VERIFIED |
| `PRCHL ITEM DET` | two parameters `RESULTS,IEN`, return type `2` ARRAY, availability `R` RESTRICTED (`Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr:41851`) | inbound | the dispatch of I-01 | `Packages/IFCAP/Routines/PRCHL6.m:24`, tag `EN` | VERIFIED |

None of the four is on the ported option's exercised closure. OPTION `1901` enters `EN3^PRCHRPT` and its exercised closure is five routines, none of which is one of the four above (`blueprint/understand/06-api-and-integration-catalog.md:793`), so the port's read-only surface and the slice's inbound RPC surface are disjoint — and that disjointness, not the presence or absence of a registry, is what keeps every RPC entry point in M for the life of this plan.

## 3 The coexistence stance per interface

Three stances are available and each row takes exactly one: `M`, meaning only the M side serves it; `Rust`, meaning only the crate does; and `both during the transition`, meaning one interface carries both sides' output while the M source remains the truth. The stance is this document's decision, so its `Tag` is `INFERRED` wherever nothing in the tree fixes the answer and `VERIFIED` wherever a crate line or a plan artifact does.

| Interface | Coexistence stance | What fixes that stance | Tag |
|---|---|---|---|
| I-01 | `M` | an RPC entry point needs an RPC server and the crate has none: its one network surface is the loopback bridge, and the plan introduces no other (`rust/ifcap-po-inquiry/SPEC.md:1273`) | VERIFIED |
| I-02 | `M` | an HL7 path is a Tier 3 interface by the plan's own classification, and every HL7 interface stays in M (`blueprint/plan/01-target-state-architecture.md:188`) | VERIFIED |
| I-03 | `M` | as I-02: the assembly calls are on the same HL7 path and the same Tier 3 closure | VERIFIED |
| I-04 | `M` | as I-02, on the reading side: IFCAP parses a message handed to it rather than driving the processor | VERIFIED |
| I-05 | `M` | the registry is data the M side reads, and the migration adds nothing to it: no crate path opens a FileMan global except through the store (`rust/ifcap-po-inquiry/src/store.rs:345`) | VERIFIED |
| I-06 | `M` | as I-05: a link is registry data, and a message crossing it is M traffic | VERIFIED |
| I-07 | `M` | as I-05; the interface's own evidence is the row section 2 marks `NOT VERIFIED`, and the stance does not depend on it | VERIFIED |
| I-08 | `Rust` | the crate implements it and no M code has a counterpart: the bridge is Rust-only infrastructure (`rust/ifcap-po-inquiry/SPEC.md:1033`) | VERIFIED |
| I-09 | `both during the transition` | one interface serves both sides at once — `/api/mumps/session` the recording's transcript, `/api/rust/session` the port's, and `/api/compare/session` both with a `match` flag (`rust/ifcap-po-inquiry/src/bridge.rs:1278-1283`) — for as long as M is the source of truth | INFERRED |

### 3.1 When the transition ends, and who owns the future contract

| Interface | When the transition ends | The artifact that owns the future contract | Tag |
|---|---|---|---|
| I-01 to I-07 | never in this plan: nothing here changes any of the seven, and artifact 01 keeps them in M for the life of the plan (`blueprint/plan/01-target-state-architecture.md:180-195`) | none: no change is planned, so no artifact needs to own one | VERIFIED |
| I-08 | never: the route set is fixed, no increment adds a route, and this plan changes no bridge file (`blueprint/understand/06-api-and-integration-catalog.md:773`) | none: no change is planned | VERIFIED |
| I-09 | on acceptance of the ported option's parity evidence — one recorded, deliberate acceptance for that option, which is the switch-over rule at `blueprint/plan/15-migration-strategy.md:149` | `15-migration-strategy.md` (P4-07) states the rule; the procedure that carries the acceptance out is `23-validation-and-acceptance-framework.md` (P5-05), present in this tree at `blueprint/plan/23-validation-and-acceptance-framework.md` | VERIFIED |

Only one interface has a transition at all, and its ending condition is the same one artifact 01 sets for an option becoming authoritative on the Rust side: a deliberate, recorded act of acceptance, never an accumulation of matching cases. The rule that states it now exists and is cited above, so the row is `VERIFIED`; the procedure that performs the act belongs to a different artifact, `23-validation-and-acceptance-framework.md`, present in this tree, which this document names for the procedure rather than quoting, and the Missing list records that. The other eight interfaces are `VERIFIED` precisely because they claim no transition: an interface that never changes needs no owner, and saying so is more useful than naming an artifact that would have nothing to decide.

## 4 The future contracts, stated as obligations

An obligation is written here as a prohibition on a later change, because that is the form a builder can be held to and the only form that reads the same to a person and to a compiler. Three classes, and each row carries a duty in every one: what stays byte-compatible while both sides exist, what may change only after acceptance, and what may never change at all.

### 4.1 Per interface

| Interface | Stays byte-compatible while both sides exist | May change only after acceptance | May never change | Tag |
|---|---|---|---|---|
| I-01 to I-07, the seven M-side interfaces | everything observable, because the migration adds nothing to any of them: no crate path opens a registry or a link, and no increment names one of them | nothing is planned. A change to one of them would be an M-side change governed by its own package's process and not by this plan | the four RPC entries' names, tags, routines and availability values; the message shapes the IFCAP callers depend on; the link and application-parameter names IFCAP names — a change to any of them breaks the original for every M caller, ported or not | VERIFIED |
| I-08, the bridge's static and status routes | the four static paths and their content types, the status body's four keys, and a 404 for any other target, a query string included | nothing in this plan | the loopback-only host check, and the absence of authentication and of TLS | VERIFIED |
| I-09, the bridge's session routes | the request shape, the status set, the transcript bytes and the returned value | nothing in this plan | the three route names, the loopback-only constraint, and the rule that no request field supplies an identity | VERIFIED |

The middle column is empty twice over, and that is a result rather than an omission: this plan changes no interface, so no interface has a change that acceptance would gate. What acceptance gates is who is authoritative for a ported option's output, which is artifact 01's subject, `15-migration-strategy.md`'s (P4-07) rule and `23-validation-and-acceptance-framework.md`'s (P5-05) procedure.

### 4.2 The three things a session keeps byte-compatible

What a comparison reads is fixed, and an interface that carries a session is bound by all three. The definitions are the ones the case record's parity reference already fixes, rather than a fourth set made here.

| Element | What must not move | Where it is fixed | Tag |
|---|---|---|---|
| The transcript | the bytes the original wrote, with no echo of the input, cut at the last prompt written when a session ends early | `rust/ifcap-po-inquiry/src/inquiry.rs:46` and the parity reference's output row at `blueprint/plan/CASE.md:178` | VERIFIED |
| The return value | `None` for this option: `EN3^PRCHRPT` is entered by `DO` and quits without a value, so a port that returned a string would differ on every case at once | `rust/ifcap-po-inquiry/src/inquiry.rs:56` and `blueprint/plan/CASE.md:178` | VERIFIED |
| The status set of a bridge session | exactly `200`, `400`, `404` and `502`: the `200` of a served status or session, the `404` of an unknown backend, the `400` of a refused session and the `502` of an absent MUMPS side. No `413` and no `422` exists | `rust/ifcap-po-inquiry/src/bridge.rs:1268` for the `200`, and `:1282`, `:1288` and `:1961` in the same file for the other three | VERIFIED |

A new status would be a contract change even where it looked like an improvement, which is why the set is stated as a set: a caller that handles four answers and receives a fifth has no branch for it, and the front-end has none either.

### 4.3 Obligations that bind every interface

- No interface lets a caller supply an identity. Every session runs under the fixed `STUB_CONTEXT` — `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` — declared at `rust/ifcap-po-inquiry/src/inquiry.rs:117` and checked against each capture's recorded context key by key at `rust/ifcap-po-inquiry/src/golden.rs:516`, so a capture recorded under another identity is unusable rather than comparable. — VERIFIED
- No interface this plan defines gains a write path. The ported code reads an immutable store and writes nothing, and the original's own non-business writes are documented and not reproduced (`rust/ifcap-po-inquiry/SPEC.md:1266`). — VERIFIED
- No interface opens a FileMan global itself. `Store::from_zwr` at `rust/ifcap-po-inquiry/src/store.rs:198` and `load_fixtures` at `:345` are the only two doors, and a second reader would settle a malformed node differently from the first. — VERIFIED
- No interface reads a capture or a corpus file except through `rust/ifcap-po-inquiry/src/golden.rs`, which fails closed: a missing file, a missing digest list, a hash disagreement or two runs that disagree is an error and never a pass (`blueprint/plan/CASE.md:229`). — VERIFIED
- The bridge stays loopback-only. A request must name a loopback host — `127.0.0.1`, `localhost` in any case, or `[::1]`, each with any port or none — and anything else is refused as `HOST NOT ALLOWED` (`rust/ifcap-po-inquiry/src/bridge.rs:1007`). That check is separate from the address the binary binds (`rust/ifcap-po-inquiry/src/bin/bridge.rs:42`), which is why closing one would not close the other. — VERIFIED
- No network service beyond the bridge is introduced, and no authentication and no TLS is added. Both are named out of scope in the source contract (`rust/ifcap-po-inquiry/SPEC.md:1273`) and again as the delivery's own boundary (`blueprint/plan/19-defined-scope-of-delivery.md:120`). — VERIFIED
- The bridge's limits are part of its contract rather than tuning: a head beyond `MAX_HEAD` at `rust/ifcap-po-inquiry/src/bridge.rs:69`, a body beyond `MAX_BODY` at `:71`, a JSON body nested deeper than `MAX_JSON_DEPTH` at `:98` and a session whose transcript reaches the session model's own limit at `rust/ifcap-po-inquiry/src/mumps.rs:544` are answers a caller receives, and a change to one is a change to what the interface promises. — VERIFIED

## 5 Interfaces deliberately not migrated

Five interfaces artifact 06 names that the IFCAP slice does not reach, then the entry points and facilities that stay in M without being interfaces of artifact 06 at all, then the one premise this artifact was briefed with that the tree does not support.

| Interface | Why it is not migrated | Evidence | Tag |
|---|---|---|---|
| N-01 Remote procedure, outbound through the Broker: the deferred-RPC path, RPC over HL7, and the client library | no IFCAP routine invokes the Broker as a client, so the slice has no outbound RPC to reproduce; an outbound call would also need a Broker client the crate neither has nor may gain | the reach table's row at `blueprint/understand/06-api-and-integration-catalog.md:782` records the answer `0` for the IFCAP routines | VERIFIED |
| N-02 The remote-application registry, file `8994.5`, `42` entries | the registry is present and no IFCAP routine reads it: it names the applications a client may present, which is a Broker-side concern rather than a slice concern | `grep -rl` for `8994.5` over `Packages/IFCAP/Routines` answers `0`; the export's first row is at `Packages/Kernel/Globals/8994.5+REMOTE APPLICATION.zwr:4` | VERIFIED |
| N-03 VistALink: the three message types of file `18.05`, the listener configuration of `18.03` and the startup log of `18.04` | present as two packages and not reached. VistALink is a second inbound message interface whose dispatch resolves an RPC name in the same file-`8994` registry, so it rides the surface I-01 already keeps in M rather than adding one | the reach table's row at `blueprint/understand/06-api-and-integration-catalog.md:788` records the answer `0`; the message types are at `Packages/VistALink/Globals/18.05+VISTALINK MESSAGE TYPE.zwr:4` | VERIFIED |
| N-04 The web services: the `22` services of file `18.02`, the `19` servers of `18.12` and the `2` lookup keys of `18.13` | present and not reached. The package is a web-service client, so a ported path there would be a new outbound integration rather than a port of one | the reach table's row at `blueprint/understand/06-api-and-integration-catalog.md:789` records the answer `0`; the first service is at `Packages/Web Services Client/Globals/18.02+WEB SERVICE.zwr:4` | VERIFIED |
| N-05 The HL7 inbound processing driver | not reached: IFCAP parses a message handed to it rather than driving the processor, so the inbound driver has no IFCAP caller and no ported option could enter it | the reach table's row at `blueprint/understand/06-api-and-integration-catalog.md:786` records the answer `0`; the driver's entry point is `Packages/Health Level Seven/Routines/HLTP0.m:3` | VERIFIED |

### 5.1 What stays in M without being an interface of artifact 06

These are entry points and facilities rather than boundaries, so they have no row in artifact 06 and no contract to preserve. They belong here because they bound the migration exactly as an interface does: a port that reached one would need a subsystem the crate does not have.

| What stays in M | Why it does not move | Evidence | Tag |
|---|---|---|---|
| Every TaskMan-scheduled entry point | a queued entry point needs the scheduler that queued it, and there is no Rust scheduler and no decision to build one | `222` routine files call `^%ZTLOAD`, and the worked example re-enters at `Packages/IFCAP/Routines/PRCPRSSR.m:36` (`blueprint/plan/01-target-state-architecture.md:173`) | VERIFIED |
| Every write path | the port holds an immutable store and has no write path; a write would need a mutable store, an audit of what was written and a rollback that does not exist | the `290` Tier 3 options and `rust/ifcap-po-inquiry/SPEC.md:1266` (`blueprint/plan/01-target-state-architecture.md:186`) | VERIFIED |
| Every List Manager and ScreenMan option | both are screen subsystems whose state the port's session model does not carry, and the ScreenMan family is a write path as well | `54` routine files call `^VALM` and `7` call `^DDS` (`blueprint/plan/01-target-state-architecture.md:190`) | VERIFIED |
| The original of every ported option | M keeps the routine and keeps running it; the port adds a comparison and never a replacement, so no interface here ever loses its M implementation | `blueprint/plan/01-target-state-architecture.md:193` | VERIFIED |

### 5.2 The premise this artifact was briefed with, and what the listing says instead

The planning input for this artifact held that no RPC entry point can be reimplemented in Rust for this slice because the file-`8994` registry is absent. The registry is not absent. It is `Packages/RPC Broker/Globals/8994+REMOTE PROCEDURE.zwr` with `4558` entries (derivation: the count that export's zero node records), and it sits under `Packages/RPC Broker/Globals/` rather than under `Packages/Kernel/Globals/`, which is where a listing of the Kernel package alone would miss it (`blueprint/understand/06-api-and-integration-catalog.md:105`). The same input held that there is no VistALink package; VistALink is two packages whose routines carry the `XOBV` and `XOBS` prefixes, and what is genuinely absent is a package directory literally named `XOB*`.

The conclusion survives the correction and its reason does not. Three facts keep every RPC entry point in M, and all three are stated above rather than inferred from an absence: the four IFCAP entries implement routines outside the ported option's exercised closure (section 2.1); an RPC entry point is a Tier 3 interface by the plan's own classification; and the crate serves no RPC at all, its only network surface being the loopback bridge, which is not an RPC endpoint (`rust/ifcap-po-inquiry/SPEC.md:1273`). A plan built on the absent-registry premise would have had to invent the registry it thought was missing; a plan built on the corrected one finds that there is nothing to port, which is the stronger position because it rests on four cited registry lines instead of on a directory that is not there.

## 6 The migration boundary in one table

One row per interface, and four questions of it: whether the Rust side serves it today, whether it serves it after the increment this plan names, whether it serves it after the increments that follow, and whether it ever will.

| Interface | Served by the Rust side today | After Increment 1 | After later increments | Ever | Evidence | Tag |
|---|---|---|---|---|---|---|
| I-01 | no | no | no | never: `M` for the life of the plan | `blueprint/plan/01-target-state-architecture.md:187` | VERIFIED |
| I-02 | no | no | no | never: `M` | `blueprint/plan/01-target-state-architecture.md:188` | VERIFIED |
| I-03 | no | no | no | never: `M` | `blueprint/plan/01-target-state-architecture.md:188` | VERIFIED |
| I-04 | no | no | no | never: `M` | `blueprint/plan/01-target-state-architecture.md:188` | VERIFIED |
| I-05 | no | no | no | never: `M` | `blueprint/plan/01-target-state-architecture.md:188` | VERIFIED |
| I-06 | no | no | no | never: `M` | `blueprint/plan/01-target-state-architecture.md:188` | VERIFIED |
| I-07 | no | no | no | never: `M`, and its own contract is the row section 2 marks `NOT VERIFIED` | `blueprint/plan/01-target-state-architecture.md:188` | VERIFIED |
| I-08 | yes: the page, stylesheet, script and status routes | unchanged | unchanged | yes: it is the Rust side, and its loopback-only constraint never relaxes | `rust/ifcap-po-inquiry/src/bridge.rs:1222` | VERIFIED |
| I-09 | yes: the three session routes, carrying both sides' output | unchanged | unchanged | yes, with the three route names and the status set of section 4.2 intact | `rust/ifcap-po-inquiry/src/bridge.rs:1257` | VERIFIED |

Two columns of that table carry the same value in every row, and both are results worth stating rather than padding. Nothing changes after Increment 1 because Increment 1 was closed by its gate: OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` needed the file-442 `APCD` cross-reference, which is absent from `Packages/` while the node-23 piece-11 field it screens on is present as field `442,48` `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`, and the record of that absence is `rust/ifcap-po-inquiry/SPEC.md:4100` while the ledger marks the increment `NOT STARTED` (`blueprint/plan/STATUS.md:102`). Nothing changes after the increments that follow within the 5% build either, because each of those steps ports a Tier 1 option that reads the store the way `inquire` does, and a Tier 1 option introduces no interface; the options that would need one are Tier 2 and Tier 3, and neither class is a step of that build (`blueprint/plan/13-implementation-sequencing.md:163`).

## 7 What this document does not decide

- The order in which increments are built, the streams that carry them and the critical path between them: `13-implementation-sequencing.md` (P4-05). Section 6 states what each increment leaves unchanged and deliberately states no sequence.
- Any effort, duration or price, and any contingency behind one: `10-effort-estimation.md` (P4-04), `21-delivery-timeline.md` (P5-03) and `24-pricing.md` (P5-06). An interface count here is an input to those artifacts, not an estimate.
- Component responsibilities and interactions on the Rust side, and the trace from an entry point to a shared owner to a parity check: `02-high-level-design.md` (P3-06), present in this tree.
- The retain, modify, add or retire verdict on any package, and any follow-on outside the plan's pricing: `04-current-to-future-gap-analysis.md` (P3-04), present in this tree.
- The switch-over and the rollback a later round would perform, and the waves that carry them: `15-migration-strategy.md` (P4-07), whose rule at `blueprint/plan/15-migration-strategy.md:149` moves authority for an option only on one recorded, deliberate acceptance. Section 3 states which interface has a transition and when it ends; it prescribes no procedure for performing one.
- The parity cases, the recording ownership and the verdict handling: `16-master-test-strategy.md` (P4-10), present in this tree. Section 4 states what stays byte-compatible; it specifies no case and no test.
- The acceptance act itself, and the review windows around it: `23-validation-and-acceptance-framework.md` (P5-05), present in this tree. Every row above that turns on it is tagged `NOT VERIFIED`.
- Any change to the crate's own shape: no new dependency, no second crate, no workspace, no feature flag. The crate stays standard-library-only with an empty dependency table (`rust/ifcap-po-inquiry/Cargo.toml:20`), and not one line under `rust/ifcap-po-inquiry/src/` or `frontend/` changes to produce this document.

