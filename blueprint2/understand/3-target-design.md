# Target design

## Executive summary

Document 3 of 5; document 1 is the Technical Specification.

The project modernises all of VistA, about 4.2 million lines of M in 39,621 routines, from MUMPS to Rust and retires M; IFCAP, 118,645 lines in 1,640 routines, is the representative sample chosen in consultation with the client (see Implementation plan, Defined scope of delivery).

The design uses one configurable Rust application for all VistA functions. It moves one functional area at a time, starting with IFCAP, and ends with M retired at each facility.

- **One code base, proof at each facility.** Legitimate local needs become configuration, not forks. Each facility's own proof governs adoption (Target design, Target-state architecture; FBR-01 and FBR-05).
- **Coexistence preserves service.** The proposed bridge serves each package on the authorised side, while packages awaiting their phase remain available through M (Target design, Target-state architecture).
- **Interface authority is separate.** Each entry point switches behind its accepted Rust provider or migrating caller. IFCAP has a catalogue; the wider export has an inventory (Target design, Target integration architecture).
- **Recorded read-only proof.** The IFCAP purchase-order inquiry (OPTION 1901, EN3^PRCHRPT) is ported to Rust and matches 213 of 213 in-scope recorded cases (see Requirements and acceptance, Functional parity matrix).
- **The target needs shared capabilities.** The gaps are a Rust facility layer, the coexistence bridge and its adapters, write-path parity proof and a Rust-owned store (Target design, Current-to-future-state gap analysis).

**Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned image, recorded on one host; process sign-off items remain open, and it makes no claim about other VistA instances.

**Next technical decision.** Confirm which facility settings the common application must support. The difference classification in [Current-to-future-state gap analysis](#current-to-future-state-gap-analysis) determines which local needs become configuration.

## Target-state architecture

VistA functions remain available as their packages move into the common application. The proposed production boundary is design intent at Low confidence. The Technical Specification describes the existing system.

![The coexistence bridge routes requests across VistA’s domains, with M retirement decided separately at each facility.](charts/3-system-context.png)

*The coexistence bridge routes requests across VistA’s domains, with M retirement decided separately at each facility.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Facility users | People using VistA functions | Reach the side authorised to serve their option | M and Rust | All phases |
| External systems | GUI clients via RPC Broker, VistALink clients, HL7 partners, remote MailMan domains and web-service servers | GUI and VistALink clients call in; HL7 and MailMan exchange in both directions; web-service servers receive outbound requests | Outside VistA | Existing and target |
| Coexistence bridge | Proposed boundary between implementations | Sends each request to its authorised side | M and Rust, new | From package coexistence |
| VistA packages | Existing modules in Revenue, Billing & Supply; Clinical Care & Orders; Infrastructure & Integration; Pharmacy & Diagnostics | Serve paths that have not moved | M | Until their paths move or retire |
| Common application | Shared Rust modules for Revenue, Billing & Supply; Clinical Care & Orders; Infrastructure & Integration; Pharmacy & Diagnostics | Serves paths authorised for Rust at the facility | Rust, new | Package cut-over onward |
| Rust-owned store | Proposed data store | Becomes the writer of record for files whose writer has switched | Rust, new | Data off M |
| M retired, per facility | Terminal facility state | Leaves Rust serving the functions that remain in use | Rust | M retirement |

A domain groups packages for delivery; it is not a service boundary. The customer's ranking governs the domain order (Implementation plan, Implementation sequencing). Package dependencies guide coexistence without changing that order (Implementation plan, Work dependency matrix).

**Facility onboarding.** The common baseline describes the behaviour supported by the shared application. Ingest and comparison make local differences visible before the facility's proof is reviewed.

![Facility onboarding requires accepted parity proof before user routing changes.](charts/3-facility-onboarding.png)

*Facility onboarding requires accepted parity proof before user routing changes.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Facility version ingest | Intake of a facility's routines and settings | Records the inputs to its baseline comparison | Rust, new | Onboarding |
| Common application baseline | Reference behaviour and settings | Gives the comparison a common basis | Rust | Onboarding |
| Compare the facility version with the baseline | Comparison of routines and settings | Identifies what the facility does differently | Rust, new | Onboarding |
| Difference register | Record of differences and decisions | Assigns each difference the handling in Current-to-future-state gap analysis | Rust, new | Onboarding |
| Facility configuration | Settings for one facility | Expresses approved local needs without changing shared code | Rust, new | Onboarding onward |
| Facility parity proof | Evidence for the configured facility | Applies FR-CLASS-01 or FR-CLASS-07 under FBR-05 | Rust, new | Coexisting |
| Match or sign-off? | Proof decision | Sends a non-passing proof back to the difference register. A passing proof needs the named reviewer's acceptance | Rust, new | Before package cut-over |
| Cut-over control | Authority record for the facility and package | Enables the authorised change in user routing; the other authorities have separate gates | Rust, new | Package cut-over |
| Common application code base | One implementation shared by facilities | Serves the authorised user paths under the facility's configuration | Rust | Package cut-over onward |

**Facility authorities.** User routing decides which side answers the user. Interface authority decides which side serves an entry point. Writer authority decides which store may take changes to a file.

![Facility states distinguish user routing, interface authority and writer authority. See Implementation plan, Migration strategy, for the conditions and scope of rollback.](charts/3-facility-states.png)

*Facility states distinguish user routing, interface authority and writer authority. See Implementation plan, Migration strategy, for the conditions and scope of rollback.*

| State | Meaning | Entered when | Left when |
|---|---|---|---|
| On VistA | M holds all three authorities | The facility serves its current VistA | Its routines and settings are ingested and compared |
| Coexisting | Rust is compared beside M; M still holds all three authorities | The facility comparison starts without switching service | The facility proof is accepted and its residual M scope approved |
| Package cut over | Rust answers users for accepted options. Residual paths, interfaces and the writer stay with M | Approved user paths switch to Rust | Authorised entry points switch, or the package rolls back |
| Interfaces switched | Rust serves switched entry points and accepted user paths. M still serves unswitched paths and is the writer | The facility authorises and makes the entry-point switches | The data-phase entry conditions are met and the writer switches, or the package rolls back |
| Data moved | Rust is the writer for switched files. M remains the writer for other files; routing and entry-point authorities are unchanged | The applicable files satisfy the data-phase gate and switch writer | The facility meets its retirement gate, or a reconciled rollback returns authority |
| M retired | The residual M scope is empty; Rust holds the authorities for functions still in use | The facility records its retirement decision | Terminal state |

Each reverse arrow identifies the state before a switch. It does not permit a partial rollback; Implementation plan, Migration strategy, governs which authorities return together and how data is reconciled. Implementation plan, Implementation sequencing, defines residual M scope and the gates that close it.

**Coexistence by option class.** An option stays on M until its applicable gate is met. This is design intent for unported options; the tier populations are in Implementation plan, Defined scope of delivery.

| IFCAP class | Rust capability used | Evidence for Rust authority |
|---|---|---|
| Tier 1 | Read-only dialogue over the shared runtime | The option is accepted under FR-CLASS-01 |
| Tier 2 | Shared Rust facility layer, with TaskMan queueing available where needed | The relevant facilities pass contract tests and the option is accepted under FR-CLASS-01 |
| Tier 3 | An accepted write-path method and the option's required interface and service capabilities | The option is accepted under FR-CLASS-07, with interface switches governed separately |

Other packages follow the applicable gates in their own waves. The design does not assign them IFCAP tiers. Hosting remains with the customer; for context see Business rules and security, Evidence appendix, and for exclusions see Implementation plan, Defined scope of delivery.

**One owner per shared behaviour.** IFCAP family modules call the shared owner rather than reproduce it. The same ownership rule guides later packages, without claiming their ports exist.

| Behaviour | Single owner | What stays out of family modules |
|---|---|---|
| Session dialogue | Session model | Separate rules for input, cursor movement, form feed or transcript bounds |
| Data reads | Read-only store | A separate interpretation of export nodes or fixture data |
| Evidence intake | Capture and corpus reader | Independent loaders or readiness checks for the same records |
| Corpus and case model | Corpus model and gate | A second world builder or competing case definitions |
| Comparison report | Harness and report writer | Parallel verdict writers or competing report records |
| Public surface | Crate root | Duplicate public types or access to private runtime internals |
| Engineering request interface | Loopback bridge | Another server with a competing recording or replay contract |

## High-level design

The proposed common application separates domain behaviour from facilities shared by packages. The production routing and data components are design intent at Low confidence. The read-only engineering path is separate.

![The common Rust application serves accepted paths through the coexistence bridge, while the loopback bridge remains an engineering tool for the read-only IFCAP inquiry.](charts/3-target-containers.png)

*The common Rust application serves accepted paths through the coexistence bridge, while the loopback bridge remains an engineering tool for the read-only IFCAP inquiry.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Users | People at a facility | Use approved M or Rust paths | M and Rust | All phases |
| Coexistence bridge | Production routing boundary | Routes by facility, package and entry point | M and Rust, new | Coexistence onward |
| Interface adapters | RPC Broker, HL7, VistALink, web services, MailMan and TaskMan adapters | Bind a moving package to each interface it needs | M and Rust, new | Interfaces |
| Domain module groups | Revenue, Billing & Supply; Clinical Care & Orders; Infrastructure & Integration; Pharmacy & Diagnostics | Hold the packages' workflows; IFCAP and Generic Inventory Package (GIP) inventory functions sit in Revenue, Billing & Supply | Rust, new | IFCAP sample and domain waves |
| Facility layer and onboarding | FileMan print and sort templates, Kernel date prompts, TaskMan queueing, List Manager, ScreenMan and device open | Provides shared facilities. Facility version ingest, difference register, facility configuration, facility parity proof, facility rollout plan and cut-over control support adoption | Rust, new | Onboarding and package phases |
| Module contracts and inventory record | Module interface contracts and inventory status record | Define exchange between modules and the shape of read-only inventory publication | Rust, new | Package phases |
| Purchasing write rules | Common catalog entry, process step guards and split-purchase flag | Apply customer-confirmed rules to authorised write paths | Rust, new | Write paths |
| Remaining routines and interfaces | M workflows and RPC Broker, HL7, VistALink, web services, MailMan and TaskMan surfaces | Continue to serve paths that have not switched | M | Until relevant gates close |
| FileMan globals | The existing M data store | Holds data for files whose writer has not switched | M | Before the file's writer switch |
| Writable globals adapter: M holds authority | Data access boundary within the coexistence bridge | Sends approved Rust writes through the M writer while that writer owns the file | M and Rust, new | Before the file's writer switch |
| Rust-owned store: Rust holds authority | Target store for accepted files | Takes writes after each file's writer switch | Rust, new | Data off M |
| Loopback bridge | Existing local engineering server | Serves read-only inquiry requests without production routing or write authority | Rust | Existing engineering path |
| IFCAP purchase-order inquiry | Ported read-only option | Executes the display workflow over the read-only runtime | Rust | Thin slice |
| Read-only runtime | Session model, read-only store, capture and corpus reader, and harness and report writer | Supplies shared dialogue, data access and comparison evidence | Rust | Existing engineering path |

**Component boundaries.** Domain modules implement workflows and do not duplicate shared facilities. The facility layer implements common capabilities and does not decide what a package's business rules require. Interface adapters transport approved exchanges; they do not implement the rules or authorise a switch.

The writable globals adapter is not an interface transport. It provides controlled write access before the data phase while keeping M as the sole writer. The Rust-owned store cannot accept production writes for a file whose writer authority remains with M.

**Engineering interface.** The loopback bridge binds to `127.0.0.1:8080` and refuses non-loopback hosts. It offers no authentication or TLS. It has MUMPS, Rust and compare session modes, a status route and four static paths backed by three files. The root and `/index.html` serve the same file. Optional live mode reaches a test container. This surface carries no production RPC, HL7 or TaskMan traffic, holds no facility authority and cannot write FileMan data.

**Rule enforcement.** Each proposed component has one responsibility and a boundary. Business rules and security, Future-state business rules, owns the rules. Requirements and acceptance, Requirements traceability matrix, names the evidence required for each one.

| Rule | Enforcing component | Responsibility | What it does not do |
|---|---|---|---|
| FBR-01 | Common application code base; facility configuration | The code base supplies shared behaviour. Facility configuration supplies approved settings for that behaviour | Maintain per-facility implementations |
| FBR-02 | Cut-over control | Records the authorised service changes for one facility and package | Cut over other facilities on that authority |
| FBR-03 | Facility version ingest | Brings the facility's routines and settings into the baseline comparison | Treat source intake as acceptance |
| FBR-04 | Difference register; facility configuration | The register records each class and decision. Configuration expresses approved local needs | Hide a difference or retain a defect as a local setting |
| FBR-05 | Facility parity proof; cut-over control | Produces evidence for the configured facility and enables user routing only after acceptance | Substitute another facility's proof |
| FBR-06 | Facility rollout plan | Groups facilities and records the pilot decision for each type | Extend rollout before the required pilots are accepted |
| FBR-07 | Facility rollout plan | Records the customer-confirmed reference facility and its behaviour as the group baseline | Choose a reference without confirmation |
| FBR-08 | Common catalog entry | Constrains entry of new item, vendor and order values | Rewrite existing free-text records ahead of the data phase |
| FBR-09 | Process step guards | Require the confirmed funds check, approval by value threshold and receipt reconciliation | Set the facility's thresholds or waive a required step |
| FBR-10 | Split-purchase flag | Identifies repeated purchases under the configured card limit for review | Treat a flag as a finding against a buyer |
| FBR-11 | Module interface contracts | Define the inputs, outputs and applicable side effects at module boundaries | Let a module exchange data through another module's private implementation |
| FBR-12 | Inventory status record | Publishes a common read-only description of facility inventory | Build regional or national views |

**Deliberate exclusions.** The inquiry crate shares one runtime and exposes one public surface. Its read-only engineering path has no M interpreter, foreign bindings, async runtime or network service beyond the loopback bridge. It does not trust a caller-supplied identity or invent behaviour for unexercised branches. A production write path waits for its write-path gate; a data move waits for its package's data phase.

**IFCAP component example.** The inquiry crate and the proposed controls serve different paths. The dotted connection from the reader denotes recorded inputs, not a direct import by the inquiry.

![The IFCAP inquiry uses existing Rust components; proposed process controls belong to the future write-path option group.](charts/3-ifcap-components.png)

*The IFCAP inquiry uses existing Rust components; proposed process controls belong to the future write-path option group.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Crate root | Public API boundary | Exposes the inquiry and shared store types without implementing workflow | Rust | Thin slice |
| Ported inquiry | Read-only workflow | Runs the display with the session model and store; it does not write records | Rust | Thin slice |
| Session model | Private dialogue runtime | Tracks dialogue position and composes bounded output without echoing input | Rust | Thin slice |
| Read-only store | Immutable view of export or fixture data | Answers lookups without opening a writer | Rust | Thin slice |
| Capture and corpus reader | Evidence loader | Supplies validated recorded inputs without changing them | Rust | Thin slice |
| Corpus model and gate | Deterministic case model | Gives the harness consistent case definitions without deciding equivalence | Rust | Thin slice |
| Loopback bridge | Engineering caller | Invokes the workflow through its public contract | Rust | Thin slice |
| Harness and report writer | Comparison caller and evidence owner | Records comparison outcomes without changing the expected output | Rust | Thin slice |
| Difference register | Facility decision record | Passes approved local needs to configuration | Rust, new | Facility onboarding |
| Facility configuration | Facility settings | Applies the selected local values | Rust, new | Facility onboarding |
| Cut-over control | Facility switching control | Applies approved routing decisions without taking writer authority | Rust, new | Pilot cut-over |
| Module interface contracts | Published exchange definitions | Set the boundary for future IFCAP module exchanges | Rust, new | IFCAP interfaces |
| Common catalog entry | Proposed write-path entry control | Applies coded entry only to the future write-path option group | Rust, new | IFCAP write paths |
| Process step guards | Proposed purchasing workflow guards | Apply FBR-09 in the future write-path option group | Rust, new | IFCAP write paths |
| Split-purchase flag | Proposed purchasing review signal | Applies FBR-10 in the future write-path option group | Rust, new | IFCAP write paths |

The inquiry uses the session model and read-only store. The reader supplies recorded inputs, and the harness and loopback bridge invoke the inquiry independently. None of the proposed components is on that path.

**IFCAP family placement.** A family group contains ported options, not copies of shared behaviour. The purchase-order family uses the existing inquiry module for the ported option. Other group names are design intent; they do not describe implemented code. Implementation plan, Work breakdown structure, owns work-package counts.

| Work package | Rust module group |
|---|---|
| `WP-IFCAP-PRCH` | `prch` (existing `inquiry` module for the ported option) |
| `WP-IFCAP-PRCP` | `prcp` (includes GIP) |
| `WP-IFCAP-PRCF` | `prcf` |
| `WP-IFCAP-PRCS` | `prcs` |
| `WP-IFCAP-PRCB` | `prcb` |
| `WP-IFCAP-PRCA` | `prca` |
| `WP-IFCAP-PRCN` | `prcn` |
| `WP-IFCAP-PRCE` | `prce` |
| `WP-IFCAP-PRCD` | `prcd` |
| `WP-IFCAP-PRCT` | `prct` |
| `WP-IFCAP-PRCG` | `prcg` |
| `WP-IFCAP-PRCO` | `prco` |
| `WP-IFCAP-PRCM` | `prcm` |
| `WP-IFCAP-PRC1` | `prc1` |
| `WP-IFCAP-PRCV` | `prcv` |
| `WP-IFCAP-PRC5` | `prc5` |
| `WP-IFCAP-PRC2` | `prc2` |
| `WP-IFCAP-PRCR` | `prcr` |

**Inquiry request and replay.** The option record supplies the contract but does not dispatch the Rust session into M. Serving and replay use the same inquiry operation through the crate's public surface.

![The loopback bridge serves the read-only inquiry; a separate replay checks parity against the recording.](charts/3-ported-request-parity.png)

*The loopback bridge serves the read-only inquiry; a separate replay checks parity against the recording.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Menu option | M option record | Establishes the entry contract. It makes no runtime call in this sequence | M | Thin slice |
| Loopback bridge | Request handler | Invokes the workflow and returns its transcript and return value to the caller | Rust | Thin slice |
| Ported workflow | Inquiry operation | Runs the supplied inputs over the borrowed read-only store | Rust | Thin slice |
| Harness and report writer | Independent replay and comparison | Replays the inputs over the same store, receives the two outputs and writes comparison evidence | Rust | Thin slice |

Implementation plan, Master test strategy, defines the compared elements and verdict vocabulary. Requirements and acceptance, Functional parity matrix, records the results.

## Target integration architecture

VistA's shared transports carry exchanges; package entry points implement them. An entry point can change serving side without moving the shared transport, registry or data it uses. The adapter design is Low confidence.

![VistA’s shared transports and registries are separate from the entry points that each facility authorises the coexistence bridge to switch.](charts/3-interface-map.png)

*VistA’s shared transports and registries are separate from the entry points that each facility authorises the coexistence bridge to switch.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| External parties | GUI clients, remote RPC providers, HL7 partners, VistALink clients, web-service servers and MailMan domains | Send or receive exchanges through VistA's transports | Outside VistA | Existing and target |
| Shared transports and registries | RPC Broker, HL7, VistALink, Web Services Client, MailMan and Kernel TaskMan | Carry exchanges and hold the shared definitions that routing depends on | M | Until each owner's phase |
| RPC Broker | Remote procedure transport and registry | Dispatches inbound procedures and carries outbound requests | M | Existing transport |
| HL7 | Health Level Seven links and protocol registries | Carries health messages in both directions | M | Existing transport |
| VistALink | Message listener and registry | Dispatches inbound requests | M | Existing transport |
| Web Services Client | Client and service registries | Makes outbound requests to configured servers | M | Existing transport |
| MailMan | Domain messaging service and registry | Exchanges submissions with remote domains | M | Existing transport |
| Kernel TaskMan | Local task scheduler | Queues local work; it is not an external network transport | M | Existing service |
| Coexistence bridge adapters | Proposed transport boundaries | Route each eligible exchange to its authorised serving side | M and Rust, new | Interfaces |
| Package entry points | Unswitched service entry points | Continue to serve requests through M | M | Before entry-point switch |
| Module interface contracts | FBR-11 boundary definitions | Describe the exchanges for facility-authorised Rust entry points | Rust, new | Interfaces |
| Common application | Accepted Rust code | Implements the inbound provider or constitutes the migrating outbound caller | Rust | After relevant acceptance |

**Whole-export inventory.** The counts describe registry entries or static references, not calls in service. They do not establish which package uses each entry or whether a route is active. Each transport owner is outside the ranking (Implementation plan, Defined scope of delivery).

| Transport or registry | Owning package | Direction and entry points | Recorded inventory |
|---|---|---|---|
| RPC Broker | RPC Broker | Inbound remote procedures; outbound deferred RPC and remote procedures over HL7 | 4,558 registered remote procedures. This is the inbound registry surface, not the whole Broker surface |
| HL7 | Health Level Seven | Inbound and outbound message processing | 156 logical links and 684 protocols: 321 event drivers and 363 subscribers |
| VistALink | VistALink | Inbound message entry points; the facility starts the listener | Three registered message types and one configured listener entry |
| Web services | Web Services Client | Outbound service calls | 22 client definitions calling 19 servers |
| MailMan | MailMan | Inbound and outbound domain exchanges | 66 domains |
| TaskMan | Kernel | Local queue submissions from package callers | 3,952 routine files call `^%ZTLOAD` |

**IFCAP interface catalogue.** The callable surface and the registries it uses move under different gates. The proposed serving sides below apply only to the paths the facility authorises. They are not results for the read-only engineering path.

| Interface or data | Kind | Direction | Owning package | Serving side before switch | Proposed adapter and serving side | Moving gate |
|---|---|---|---|---|---|---|
| `RMPR CHECK FUND CONTROL POINT` | Callable RPC | Inbound | IFCAP | M | RPC Broker adapter to Rust provider | IFCAP provider accepted; interface switch order |
| `PRCHL LIST` | Callable RPC | Inbound | IFCAP | M | RPC Broker adapter to Rust provider | IFCAP provider accepted; interface switch order |
| `PRCHL LIST X` | Callable RPC | Inbound | IFCAP | M | RPC Broker adapter to Rust provider | IFCAP provider accepted; interface switch order |
| `PRCHL ITEM DET` | Callable RPC | Inbound | IFCAP | M | RPC Broker adapter to Rust provider | IFCAP provider accepted; interface switch order |
| Remote Procedure, file 8994 | Registry | Supports inbound dispatch | RPC Broker | M | RPC Broker adapter uses registry in place; data moves with its owner | RPC Broker data gate |
| HL7 message generation | Callable interface, 10 sites in 9 routines | Outbound | IFCAP caller; Health Level Seven service | M | Rust caller through HL7 adapter; shared transport follows its owner | IFCAP caller accepted; interface switch order |
| HL7 message and segment assembly | Callable interface, 5 routines | Outbound preparation | IFCAP caller; Health Level Seven service | M | Rust caller under the HL7 adapter contract | IFCAP caller accepted; interface switch order for the outbound route |
| HL7 field extraction | Callable helper, 8 routines | Reads a message handed to it; not a network entry point | IFCAP reader; Health Level Seven helper | M | Rust with the migrated IFCAP reader; no separate transport switch | Acceptance of the IFCAP routine that reads the message |
| HL7 application parameter, file 771 | Registry | Supports both directions | Health Level Seven | M | HL7 adapter uses registry in place; data moves with its owner | Health Level Seven data gate |
| HL7 logical link, file 870 | Registry | Supports both directions | Health Level Seven | M | HL7 adapter uses registry in place; data moves with its owner | Health Level Seven data gate |
| HL7 message text and administration, files 772 and 773 | Data | Supports both directions | Health Level Seven | M | Data stays with its writer until the owner's switch; not a callable surface | Health Level Seven data gate |
| IFCAP TaskMan entry points | Callable interface | Outbound from the package to a local service | IFCAP caller; Kernel scheduler | M | TaskMan adapter connects accepted Rust callers to the authorised scheduler | Caller accepted; side-effect proof and interface switch order |
| Loopback bridge routes | Engineering interface | Inbound local requests | Rust engineering crate | Rust | No coexistence adapter; the routes are already Rust-only | No production switch |
| Module interface contracts | Callable boundaries under FBR-11 | Depends on the exchange | Providing and consuming modules | Existing M paths until switched | Rust at authorised module boundaries | Contract evidence and applicable provider or caller gate |

The RPC rows are the inbound IFCAP catalogue; their registry entries do not move with the provider. The export shows no IFCAP outbound Broker, VistALink or web-service route and no inbound HL7 processing driver. The generating HL7 application is recorded inactive; the catalogue establishes no link for it. A separate IFCAP MailMan interface is not stated in the plan (Low confidence).

The TaskMan interface governs calls from IFCAP into Kernel and the effects of the tasks they queue. See Implementation plan, Master test strategy, for write-path parity. Rust facility-layer queueing is a separate Tier 2 capability for queued report options. Current-to-future-state gap analysis records its IFCAP reach.

![The six interface families follow separate switches for user routing, entry point service and the writer of record at each facility.](charts/3-coexistence-by-phase.png)

*The six interface families follow separate switches for user routing, entry point service and the writer of record at each facility.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Interface families | RPC Broker, HL7, VistALink, web services, MailMan and TaskMan | Supply the exchanges whose entry points follow the interface switch order | M and Rust | Across package phases |
| Shared transports and registries | Infrastructure owned apart from the moving provider or caller | Move with the owning package. Registry data follows that package's data gate | M and Rust | Owning package's phase |
| Loopback bridge | Existing engineering route set | Remains Rust-served in each mode. It has no production serving-side switch | Rust | Thin slice |
| Compare beside VistA | Evidence gathering without authority changes | Keeps user routing, interface service and the writer with M | M | Coexisting |
| Contract evidence | Published and tested contract under FBR-11 | Establishes technical readiness without switching any authority | M | Before package cut-over |
| Package cut-over | User-routing switch for accepted options | Serves approved paths in Rust. Residual user paths, entry points and the writer remain with M | M and Rust, new | Package cut-over |
| Interface switch | Facility-authorised change through the coexistence bridge | Switches eligible entry points after package cut-over. Inbound requires an accepted Rust provider; outbound requires an accepted migrating caller | M and Rust, new | Interfaces |
| Data off M | File-by-file change of writer | Keeps M as the single writer through the writable globals adapter before the gate. Rust writes only the switched files afterwards | M and Rust, new | Data off M |
| M retirement | Final authority state for the facility | Applies the facility retirement gate, including an empty residual scope | Rust | M retirement |

**Switch order.** Publish the contract and pass its tests, cut over user routing, obtain the facility's authorisation, then switch the eligible entry point through the bridge. Inbound does not wait for an external caller to migrate. For IFCAP, M-05 accepts contract evidence without making a switch. M-06 is the IFCAP pilot cut-over of accepted options, not whole-package acceptance. Implementation plan, Implementation sequencing, owns those gates and the residual-write check. A residual M writer blocks its file's writer switch.

**Engineering obligations.** The read-only port uses an immutable store and a fixed recorded context. The loopback bridge is the only network service for that engineering path. Its Rust routes need no move, even when they display recorded M output.

**Production obligations.** The engineering restrictions do not define the proposed coexistence adapters. Those adapters require the facility's switch authorisation, FBR-11 contract evidence and controlled data access. No interface gains a write path before its package's write-path gate. Implementation plan, Migration strategy, owns the mechanics of the switches and rollback.

## Current-to-future-state gap analysis

The inventory locates the work by domain. A phase assignment expresses the customer's order, not evidence that a package can switch. That evidence exists only where Requirements and acceptance, Functional parity matrix, records it.

![The ranked population comprises the IFCAP sample and domain-wave packages; packages waiting for ranking have no assigned phase.](charts/3-packages-by-domain-and-phase.svg)

*The ranked population comprises the IFCAP sample and domain-wave packages; packages waiting for ranking have no assigned phase.*

| Bar | Value | Unit | What it means |
|---|---|---|---|
| Revenue, Billing & Supply | IFCAP sample: 1; Ranked, in the domain’s wave: 4; Waiting for ranking: 16 | Packages | The sample precedes the domain wave |
| Clinical Care & Orders | IFCAP sample: 0; Ranked, in the domain’s wave: 6; Waiting for ranking: 50 | Packages | Ranked packages await their domain wave |
| Infrastructure & Integration | IFCAP sample: 0; Ranked, in the domain’s wave: 3; Waiting for ranking: 105 | Packages | Shared owners outside the ranking await placement |
| Pharmacy & Diagnostics | IFCAP sample: 0; Ranked, in the domain’s wave: 2; Waiting for ranking: 19 | Packages | Ranked packages await their domain wave |

The domain counts are derived from the export's package rows and the customer's ranking (Medium confidence). Implementation plan, Defined scope of delivery, owns package sizes and placement. No waiting package acquires a phase through this grouping.

| Domain or example | What exists in Rust | What the target still needs | What the evidence measures |
|---|---|---|---|
| Revenue, Billing & Supply | The IFCAP engineering path below, not a domain service | Package workflows, shared purchasing controls and cut-over evidence per package | Package inventory; IFCAP-specific option and interface evidence |
| Clinical Care & Orders | No package port evidenced | Package behaviour and facility proof, including interface contracts before any authorised switch | Package inventory and whole-export interface inventory, not a per-package interface catalogue |
| Infrastructure & Integration | The inquiry's engineering runtime, not the shared VistA infrastructure | The Rust facility layer, coexistence bridge and adapters, contracts and withdrawal of M serving paths | Package and transport inventory; an inventory does not establish reach for each package |
| Pharmacy & Diagnostics | No package port evidenced | Package workflows with accepted read and write evidence, including diagnostic and pharmacy exchanges | Package and whole-export interface inventory, not parity evidence |
| IFCAP, including GIP | The ported read-only inquiry and its runtime | Inventory and purchasing paths, shared facilities, write-path proof, interface moves, facility version ingest and a Rust-owned store | IFCAP facility reach below and Target integration architecture; inquiry evidence in Requirements and acceptance, Functional parity matrix |

**IFCAP facility reach.** The recorded counts refer to static routine files and occurrences; they do not count options or activity in service. The proposed facilities must reproduce the behaviour each moving path uses. An option waits for that capability and its evidence rather than substituting case-specific behaviour for a shared facility.

| Facility | Example in IFCAP | Recorded reach | Rust gap |
|---|---|---|---|
| FileMan print templates | Due-In and Emergency Stock reports | 77 routine files; 107 occurrences | Print layout, headers, totals and report traversal |
| FileMan sort templates | Sort keys selected beside the print template | Same file population as print templates; not a separate count | Sorting and grouping that preserve the report's record order |
| Kernel date prompts | Stock status report's month and year prompt | 477 routine files; 878 occurrences; 145 files with a direct call | Date interpretation, defaults, bounds and prompt behaviour |
| TaskMan queueing | Queued stock status report with a re-entry point | 222 routine files; 305 occurrences | Task submission, device hand-off and re-entry under the correct context |
| List Manager | IFCAP list screens | 54 routine files; 174 occurrences | List state, paging and interaction |
| ScreenMan | Forms over purchasing records | 7 routine files; 56 occurrences | Form state, validation and acceptance of any resulting write |
| Device open | Queued output and the inquiry's device selection | 227 routine files; 604 occurrences | General device behaviour; the inquiry uses a fixed response for its recorded context |

**Packages without routines in the export.** The 29 registered packages with no folder on disk have neither routines nor global exports in this export. Their disposition is not stated in the plan; no port or data move is inferred. Altoona VA and VA-DOD Sharing are globals-only folders with one global export each. That data moves under its owning package's data gate or is retired under FBR-04 with facility sign-off (design intent, Low confidence).

**Facility differences.** The common application treats each difference as a decision about behaviour, configuration, correction or retirement. The following proposed handling applies to every domain as a facility is onboarded.

![Under FBR-04, each facility difference takes exactly one class and its corresponding handling.](charts/3-difference-classification.png)

*Under FBR-04, each facility difference takes exactly one class and its corresponding handling.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| A facility difference is found | A difference in the facility comparison | Enters the difference register under FBR-04 | M and Rust | Onboarding |
| Difference register | Record of differences and decisions | Requires one class per difference | Rust, new | Onboarding |
| The same job done another way | A difference with the same purpose | Selects common behaviour as the handling | Rust, new | Onboarding |
| A legitimate local need | An approved reason for different behaviour | Selects configuration as the handling | Rust, new | Onboarding |
| A defect | Behaviour that should be corrected | Selects a common fix as the handling | Rust, new | Onboarding |
| Obsolete | Behaviour the facility does not need to retain | Selects retirement subject to sign-off | M and Rust, new | Onboarding |
| Map it to the common behaviour | Handling for the same job done another way | Uses the shared behaviour without a new local variant | Rust, new | Before facility parity proof |
| Make it a configuration option | Handling for a legitimate local need | Expresses the need through facility settings | Rust, new | Before facility parity proof |
| Fix it in the common application | Handling for a defect | Corrects shared behaviour without a code fork | Rust, new | Before facility parity proof |
| Retire it with the facility's sign-off | Handling for obsolete behaviour | Records the facility's decision before withdrawal | M and Rust, new | Before the affected path is withdrawn |

Hand counting is part of the context in Business rules and security, Evidence appendix. New scanning capability is not part of this design (Implementation plan, Defined scope of delivery). The FileMan data dictionary describes the existing file structures, not the target data model.

## Evidence appendix

**Terms**

| Term | Meaning |
|---|---|
| VistA | The VA health information system, including clinical, administrative and infrastructure packages |
| M | MUMPS, the language from which VistA is being modernised |
| IFCAP and GIP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement, including the Generic Inventory Package as represented in the sample scope |
| Global | Persistent M data structure; FileMan uses globals to store records |
| Capture and corpus | A capture records an original session; a corpus is the collection of cases used for comparison |
| Facility layer | Shared application facilities such as templates, date prompts, task queues and screens; not a facility's settings |
| Loopback bridge | Existing Rust-only engineering interface for comparison; not a production routing boundary |
| Coexistence bridge | Proposed boundary that routes approved user and interface paths between M and Rust by facility and package |
| Entry point | Callable operation through which a user, service or another package reaches a function |
| Writer of record | Only implementation authorised to write a given file at a facility |
| High | Measured in the repository or a recorded run (VERIFIED) |
| Medium | Derived from measured data by a stated method, or stated by the customer (INFERRED) |
| Low | Design intent, extrapolation or a missing input (NOT VERIFIED) |

**Citations**

| Where it is used | What it backs | Citation | Tag |
|---|---|---|---|
| Target-state architecture; High-level design; Target integration architecture | Current baseline, capability domains, engineering binding and mode, HL7 protocols, MailMan domains and TaskMan inventory | the Technical Specification §§1.2.1.2, 1.2.2.1, 6.3.1 and 6.3.3.2 | VERIFIED |
| Target integration architecture | Inbound RPC registry and outbound Broker reach, HL7 logical links and IFCAP exchanges, web services and VistALink | `blueprint/understand/06-api-and-integration-catalog.md:113,117,146–179,194,440,679,710–722,775–793` | VERIFIED |
| Current-to-future-state gap analysis; Target integration architecture | Package population, folder and routine-directory status, global export counts, transport and registry ownership | `blueprint/understand/data/packages.csv:2–207,238–247` | VERIFIED |
| High-level design | Purchase-order option record and entry | `blueprint/understand/data/options.csv:95` | VERIFIED |
| Target-state architecture; High-level design; Current-to-future-state gap analysis | Family placement and the seven shared owners; measured facility reach | `blueprint/plan/01-target-state-architecture.md:71–113,145–177` | VERIFIED |
| High-level design | Component boundaries, inquiry call, replay and engineering exclusions | `blueprint/plan/02-high-level-design.md:68–115,160–198,204–218` | VERIFIED |
| Target integration architecture | IFCAP entry contracts and obligations scoped to the read-only engineering path | `blueprint/plan/03-target-integration-architecture.md:87–127,159–190` | VERIFIED |
| Current-to-future-state gap analysis | IFCAP dependencies on the M facilities; absence of a wider Rust port | `blueprint/plan/04-current-to-future-gap-analysis.md:335–368,410–418` | VERIFIED |
| Target-state architecture; Target integration architecture | Recorded read and write classification and examples of queued IFCAP paths | `blueprint/tools/plan/tiers.csv:486–492,621–623,632` | VERIFIED |
| Current-to-future-state gap analysis | Existing FileMan file definitions | `Packages/VA FileMan/Globals/DD.zwr:514968,690258` | VERIFIED |
| High-level design; Target integration architecture | Engineering-only session, status and static routes, host check and served Rust session | `rust/ifcap-po-inquiry/src/bridge.rs:7–22,1007–1015,1205–1226,1933–1939` | VERIFIED |
| Executive summary | Recorded inquiry result and evidence boundary | Requirements and acceptance, Functional parity matrix | VERIFIED |
| Target-state architecture; Current-to-future-state gap analysis | Customer ordering and domain assignment method | Implementation plan, Defined scope of delivery and Evidence appendix | INFERRED |
| Current-to-future-state gap analysis | Facility practice and differences between instances | VA supply chain stakeholder input, Business rules and security, Evidence appendix | NOT VERIFIED |
| Target-state architecture; High-level design; Target integration architecture | Planned authority switches, proposed adapters and writer gates | Implementation plan, Implementation sequencing and Migration strategy | NOT VERIFIED |

**How each figure was measured**

| Figure type | Method |
|---|---|
| Interface inventory | Uses the catalogue's registry counts for RPC Broker, HL7 logical links, VistALink and web services. Uses the Technical Specification for the other inventory counts. These are not counts of active routes |
| Package counts by domain and phase | Groups package rows by directory identifier. The customer's ranking assigns the sample and the domain waves; the domain rule groups other rows without assigning phases. See Implementation plan, Evidence appendix, for the joins and domain rule |
| IFCAP facility reach | Uses the file and occurrence counts from the IFCAP facility inventory in the cited architecture evidence. A routine can match more than one pattern. These counts do not imply option coverage |

The architecture, onboarding and authority figures show relationships and gates, not measured throughput or completed moves.

**Assumptions and open questions**

- No Tier 2 or Tier 3 port is demonstrated. The shared facility layer and write-path extension are design intent at Low confidence.
- The recorded baseline is the pinned VEHU image. No other facility version is measured. Expected facility differences are Medium where supported by VA supply chain stakeholder input, Low otherwise. The definitive settings for each facility are not stated in the plan.
- FBR-11 contracts are unpublished. The per-package interface catalogue beyond IFCAP is not stated in the plan. A separate IFCAP MailMan interface and the generating application's HL7 logical link are unresolved (Low confidence).
- Per-facility option counts for the shared facilities are not stated in the plan. The export-level interface inventory has no corresponding per-package census (Low confidence).
- The disposition of the registered packages with no folder on disk is not stated in the plan (Low confidence). The target data model remains a follow-on in Implementation plan, Defined scope of delivery.
- The customer supplies the reference facilities and the approved scope of local configuration. See Business rules and security, Evidence appendix, for unverified customer context.

**Data files**

| Data extract | Columns |
|---|---|
| This document has no separate data extract | The figure breakdowns give the values used here |
