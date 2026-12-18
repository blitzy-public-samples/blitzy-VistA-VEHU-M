# Target design

## Executive summary

Document 3 of 5; document 1 is the Technical Specification.

The project modernises all of VistA, about 4.2 million lines of M in 39,621 routines, from MUMPS to Rust and retires M; IFCAP, 118,645 lines in 1,640 routines, is the representative sample chosen in consultation with the client (see Implementation plan, Defined scope of delivery).

The design uses one configurable Rust application for all VistA functions. It moves one functional area at a time, starting with IFCAP, and ends with M retired at each facility.

- **One code base, proof at each facility.** Legitimate local needs become configuration, not forks. Each facility's own proof governs adoption (Target design, Target-state architecture; FBR-01 and FBR-05).
- **Coexistence preserves service.** The proposed coexistence bridge routes each facility's package paths to the authorised M or Rust side. M keeps serving packages awaiting their phase (Target design, Target-state architecture).
- **Interface authority is separate.** Inbound entry points follow their Rust provider; outbound routes follow their migrating caller. Implementation plan, Implementation sequencing, defines the interface switch order. IFCAP has an interface catalogue; the wider export has an inventory (Target design, Target integration architecture).
- **Recorded read-only proof.** The IFCAP purchase-order inquiry (OPTION 1901, EN3^PRCHRPT) is ported to Rust and matches 213 of 213 in-scope recorded cases on its read-only engineering path. The result appears in Requirements and acceptance, Functional parity matrix.
- **The target needs shared capabilities.** The gaps are a Rust facility layer, the coexistence bridge and its adapters, the write-path parity method and a Rust-owned store. Target design, Current-to-future-state gap analysis, details the work still needed.

**Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned image, recorded on one host; process sign-off items remain open, and it makes no claim about other VistA instances.

**Next technical decision.** Confirm which facility settings the common application must support. The difference classification in [Current-to-future-state gap analysis](#current-to-future-state-gap-analysis) determines which local needs become configuration.

## Target-state architecture

VistA functions remain available as their packages move into the common application. The proposed production boundary is design intent at Low confidence. The Technical Specification describes the existing system.

```mermaid
flowchart TB
    users["Facility users<br/>(M and Rust)"]
    external["`External systems
    GUI clients via
    RPC Broker (inbound)
    VistALink clients
    (inbound)
    HL7 partners
    (both directions)
    Remote MailMan
    domains
    (both directions)
    Web-service servers
    (outbound)`"]
    bridge["Coexistence bridge (M and Rust, new)"]
    vista["`VistA packages
    (M)
    Revenue, Billing
    & Supply
    Clinical Care
    & Orders
    Infrastructure
    & Integration
    Pharmacy
    & Diagnostics`"]
    app["`Common
    application
    (Rust, new)
    Revenue, Billing
    & Supply
    Clinical Care
    & Orders
    Infrastructure
    & Integration
    Pharmacy
    & Diagnostics`"]
    store[("Rust-owned<br/>store<br/>(Rust, new)")]
    retired(["M retired,<br/>per facility<br/>(Rust)"])

    users --> bridge
    external <--> bridge
    bridge -->|M-served paths| vista
    bridge -->|Authorised Rust paths| app
    app -->|Writer switch| store
    app -.->|"M retirement<br/>entry gate"| retired

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef neutral fill:#FFFFFF,stroke:#333333,color:#333333
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef rustNode fill:#FFFFFF,stroke:#0072B2,color:#333333
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    class users sharedSide
    class external neutral
    class bridge proposedShared
    class vista mSide
    class retired rustNode
    class app,store proposedRust
```

*The coexistence bridge routes requests across VistA’s domains, with M retirement decided separately at each facility.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Facility users | People using VistA functions | Reach the side authorised to serve their option | M and Rust | All phases |
| External systems | GUI clients via RPC Broker, VistALink clients, HL7 partners, remote MailMan domains and web-service servers | GUI and VistALink clients call in; HL7 and MailMan exchange in both directions; web-service servers receive outbound requests | Outside VistA | Cross-phase: before and after applicable interface switches |
| Coexistence bridge | Proposed boundary between implementations | Sends each request to its authorised side | M and Rust, new | Cross-phase: during facility coexistence |
| VistA packages | Existing modules in Revenue, Billing & Supply; Clinical Care & Orders; Infrastructure & Integration; Pharmacy & Diagnostics | Serve paths that have not moved | M | Retained paths: until they switch or retire |
| Common application | Shared Rust modules for Revenue, Billing & Supply; Clinical Care & Orders; Infrastructure & Integration; Pharmacy & Diagnostics | Serves paths authorised for Rust at the facility | Rust, new | Cross-phase: after a path switches to Rust |
| Rust-owned store | Proposed data store | Becomes the writer of record for files whose writer has switched | Rust, new | Data off M |
| M retired, per facility | Terminal facility state | Leaves Rust serving the functions that remain in use | Rust | M retirement |

A domain groups packages for delivery; it is not a service boundary. The customer's ranking governs the domain order (Implementation plan, Implementation sequencing). Package dependencies guide coexistence without changing that order (Implementation plan, Work dependency matrix).

**Facility onboarding.** The baseline defines the reference behaviour and settings for the proposed application. Ingest and comparison make local differences visible before the facility's proof is reviewed.

```mermaid
flowchart TB
    ING["Facility version<br/>ingest (Rust, new)"]
    CMP["Compare the facility<br/>version with the baseline<br/>(Rust, new)"]
    BASE["Reference behaviour<br/>and settings (new)"]
    CFG["Facility configuration<br/>(Rust, new)"]
    REG["Difference register<br/>(Rust, new)"]
    APP["Common application<br/>code base (Rust, new)"]
    PROOF["Facility parity proof<br/>(Rust, new)"]
    OK{{"Match or sign-off?<br/>(Rust, new)"}}
    CUT["Cut-over control<br/>(Rust, new)"]

    ING --> CMP
    BASE --> CMP
    CMP --> REG
    REG --> CFG
    CFG --> PROOF
    PROOF -- "FBR-05: FR-CLASS-01<br/>or FR-CLASS-07" --> OK
    OK -- "Proof passes;<br/>named reviewer accepts" --> CUT
    OK -- "Proof does not pass" --> REG
    CUT -- "Authorised user routing" --> APP

    classDef designReference fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    class BASE designReference
    class ING,CMP,REG,CFG,PROOF,OK,CUT,APP proposedRust
```

*Facility onboarding requires accepted parity proof before user routing changes.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Facility version ingest | Intake of a facility's routines and settings | Records the inputs to its baseline comparison | Rust, new | Cross-phase: facility onboarding |
| Reference behaviour and settings | Baseline for the proposed application | Gives the comparison a common basis | Design reference, not code | Cross-phase: facility onboarding |
| Compare the facility version with the baseline | Comparison of routines and settings | Identifies what the facility does differently | Rust, new | Cross-phase: facility onboarding |
| Difference register | Record of differences and decisions | Records the handling defined in [Target design, Current-to-future-state gap analysis](#current-to-future-state-gap-analysis) | Rust, new | Cross-phase: facility onboarding |
| Facility configuration | Settings for one facility | Expresses approved local needs without changing shared code | Rust, new | Cross-phase: facility onboarding and operation |
| Facility parity proof | Evidence for the configured facility | Applies FR-CLASS-01 or FR-CLASS-07 under FBR-05 | Rust, new | Cross-phase: facility parity proof |
| Match or sign-off? | Proof decision | Sends a non-passing proof back to the difference register. A passing proof needs the named reviewer's acceptance | Rust, new | Cross-phase: before user routing switches |
| Cut-over control | Authority record for the facility and package | Enables the authorised change in user routing; the other authorities have separate gates | Rust, new | Cross-phase: authorised package cut-over |
| Common application code base | Proposed implementation shared by facilities | Serves the authorised user paths under the facility's configuration | Rust, new | Cross-phase: after user routing switches |

<div class="figure-opening facility-states">

**Facility authorities.** User routing decides which side answers the user. Interface authority decides which side serves an entry point. Writer authority decides which store may take changes to a file.

```mermaid
stateDiagram-v2
    direction TB
    state "<b>On VistA</b><br/><nobr>Users, entry points and writer (M)</nobr>" as OnVistA
    state "<b>Coexisting</b><br/><nobr>Users, entry points and writer (M);</nobr><br/><nobr>common application compared (Rust)</nobr>" as Coexisting
    state "<b>Package cut over</b><br/><nobr>User paths: accepted (Rust), residual (M) ·</nobr><br/><nobr>Entry points and writer (M)</nobr>" as PackageCutOver
    state "<nobr><b>Interfaces switched</b></nobr><br/><nobr>User paths: accepted (Rust), residual (M) ·</nobr><br/><nobr>Writer (M)</nobr><br/><nobr>Entry points: switched (Rust), others (M)</nobr>" as InterfacesSwitched
    state "<b>Data moved</b><br/><nobr>Accepted user paths</nobr><br/><nobr>and switched entry points (Rust);</nobr><br/><nobr>residual paths and other entry points (M)</nobr><br/><nobr>Writer: switched files in</nobr><br/><nobr>Rust-owned store (Rust); other files (M)</nobr>" as DataMoved
    state "<b>M retired</b><br/><nobr>Users, entry points and writer (Rust) ·</nobr><br/><nobr>Residual M scope is empty</nobr>" as MRetired

    OnVistA --> Coexisting: <nobr>Facility version ingested and compared</nobr>
    Coexisting --> PackageCutOver: <nobr>Residual scope approved</nobr><br/><nobr>and facility proof accepted,</nobr><br/><nobr>then user routing switches to Rust</nobr>
    PackageCutOver --> InterfacesSwitched: <nobr>After the facility authorises</nobr><br/><nobr>each entry-point switch,</nobr><br/><nobr>the bridge switches service to Rust</nobr>
    InterfacesSwitched --> DataMoved: <nobr>Writer switches under data-phase gate</nobr>
    DataMoved --> MRetired: <nobr>Residual M scope is empty and</nobr><br/><nobr>the facility records retirement</nobr>

    PackageCutOver --> Coexisting: <nobr>Checkpoint only</nobr>
    InterfacesSwitched --> PackageCutOver: <nobr>Checkpoint only</nobr>
    DataMoved --> InterfacesSwitched: <nobr>Checkpoint only</nobr><br/><nobr>Not a rollback to M</nobr>

    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef rustNode fill:#FFFFFF,stroke:#0072B2,color:#333333
    class OnVistA mSide
    class Coexisting,PackageCutOver,InterfacesSwitched,DataMoved sharedSide
    class MRetired rustNode
```

*Facility states distinguish user routing, interface authority and writer authority. For coordinated restoration to M, see Implementation plan, Migration strategy.*

</div>

| State | Meaning | Entered when | Left when |
|---|---|---|---|
| On VistA | M holds all three authorities | The facility serves its current VistA | Its routines and settings are ingested and compared |
| Coexisting | Rust is compared beside M; M holds all three authorities | The facility version is ingested and compared without a switch | User routing switches to Rust after residual M scope approval and facility proof acceptance |
| Package cut over | Rust answers users for accepted options. Residual paths, interfaces and the writer stay with M | User routing switches for accepted options | The bridge performs authorised entry-point switches. The reverse arrow marks the Coexisting checkpoint only |
| Interfaces switched | Rust serves switched entry points and accepted user paths. M still serves unswitched paths and is the writer | The bridge switches the entry points to Rust after facility authorisation | The writer switches under the data-phase gate. The reverse arrow marks the Package cut over checkpoint only |
| Data moved | Rust serves accepted user paths and switched entry points; M serves the rest. The Rust-owned store writes switched files; M writes the rest | The writer switches for the applicable files under the data-phase gate | The facility records retirement after meeting its gate. The reverse arrow marks the Interfaces switched checkpoint only |
| M retired | The residual M scope is empty; Rust holds the authorities for functions still in use | The facility records its retirement decision with no residual M scope | Terminal state |

The entry column follows the forward path. Implementation plan, Implementation sequencing, defines residual M scope and the applicable gates.

**Coexistence by option class.** An option stays on M until its applicable gate is met. This is design intent for unported options; the tier populations are in Implementation plan, Defined scope of delivery.

| IFCAP class | Rust capability used | Evidence for Rust authority |
|---|---|---|
| Tier 1 | Read-only dialogue over the shared runtime | The option is accepted under FR-CLASS-01 |
| Tier 2 | Shared Rust facility layer, with TaskMan queueing available where needed | The relevant facilities pass contract tests and the option is accepted under FR-CLASS-01 |
| Tier 3 | An accepted write-path method and the option's required interface and service capabilities | The option is accepted under FR-CLASS-07, with interface switches governed separately |

Other packages follow the applicable gates in their own waves. The design does not assign them IFCAP tiers. Hosting remains with the customer; for context see Business rules and security, Evidence appendix, and for exclusions see Implementation plan, Defined scope of delivery.

**One owner per shared behaviour.** IFCAP family modules call the shared owner directly rather than wrap it or reproduce its behaviour. Missing shared behaviour goes into the designated owner, or the family that needs it waits. The same ownership rule guides later packages, without claiming their ports exist.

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

<div class="figure-opening target-containers">

The proposed common application separates domain behaviour from facilities shared by packages. The production routing and data components are design intent at Low confidence. The read-only engineering path is separate.

```mermaid
flowchart TB
    subgraph Access["Facility access"]
        direction TB
        Users["Users (M and Rust)"]
        Bridge["Coexistence bridge (new)"]
        Adapters["<nobr>Interface adapters (new)</nobr><br/><nobr>RPC Broker adapter · HL7 adapter</nobr><br/><nobr>VistALink adapter · web-services adapter</nobr><br/><nobr>MailMan adapter · TaskMan adapter</nobr>"]
        Users --> Bridge
        Bridge --- Adapters
    end

    subgraph Application["<nobr>Common application code base (Rust, new)</nobr>"]
        direction TB
        Domains["<nobr>Domain module groups (new)</nobr><br/><nobr>Revenue, Billing & Supply</nobr><br/><nobr>Clinical Care & Orders</nobr><br/><nobr>Infrastructure & Integration</nobr><br/><nobr>Pharmacy & Diagnostics</nobr>"]
        Facility["<nobr>Shared facility layer (new)</nobr><br/><nobr>FileMan print templates</nobr><br/><nobr>FileMan sort templates</nobr><br/><nobr>Kernel date prompts</nobr><br/><nobr>TaskMan queueing ·</nobr><br/><nobr>List Manager</nobr><br/><nobr>ScreenMan · Device open</nobr>"]
        Onboarding["<nobr>Facility onboarding (new)</nobr><br/><nobr>Facility version ingest</nobr><br/><nobr>Difference register</nobr><br/><nobr>Facility configuration</nobr><br/><nobr>Facility parity proof</nobr><br/><nobr>Facility rollout plan ·</nobr><br/><nobr>Cut-over control</nobr>"]
        Purchasing["<nobr>Process rule components (new)</nobr><br/><nobr>Common catalog entry</nobr><br/><nobr>Process step guards</nobr><br/><nobr>Split-purchase flag</nobr>"]
        Contracts["Module interface contracts (new)"]
        Inventory["Inventory status record (new)"]
        Domains ~~~ Facility ~~~ Onboarding ~~~ Purchasing ~~~ Contracts ~~~ Inventory
    end

    subgraph Legacy["Remaining VistA (M)"]
        direction TB
        Routines["Remaining routines (M)"]
        Interfaces["<nobr>Shared interface<br/>families (M)</nobr><br/><nobr>RPC Broker · HL7 ·</nobr><br/><nobr>VistALink</nobr><br/><nobr>Web Services Client ·</nobr><br/><nobr>MailMan</nobr><br/><nobr>Kernel TaskMan</nobr>"]
        Routines --- Interfaces
    end

    subgraph Writers[" "]
        direction TB
        Writable["Writable globals<br/>adapter (new)"]
        Writer["FileMan writer (M)"]
        Globals["FileMan globals (M)"]
        Writable --> Writer --> Globals
    end

    Store["Rust-owned store<br/>(Rust, new)"]

    subgraph Engineering["<nobr>Engineering comparison (Rust)</nobr>"]
        direction TB
        Loopback["Loopback bridge<br/><nobr>(Rust, engineering only)</nobr>"]
        Inquiry["<nobr>IFCAP purchase-order</nobr><br/>inquiry (Rust)"]
        Runtime["<nobr>Shared read-only runtime (Rust)</nobr><br/><nobr>Session model · Read-only store</nobr><br/><nobr>Capture and corpus reader</nobr><br/><nobr>Harness and report writer</nobr>"]
        Loopback --> Inquiry --> Runtime
    end

    Access -->|Rust-served paths| Application
    Access -->|M-served paths| Legacy
    Application -->|"Before this file's<br/>authorised writer<br/>switch"| Writable
    Application -->|"After this file's<br/>authorised writer<br/>switch"| Store
    Routines -->|"Writes to<br/>M-held files"| Writer
    Application ~~~ Engineering
    Application ~~~ Legacy
    Legacy ~~~ Store ~~~ Writable
    Globals ~~~ Engineering
    Interfaces ~~~ Store

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef rustNode fill:#FFFFFF,stroke:#0072B2,color:#333333
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef groupFrame stroke-width:3px,filter:none
    class Access,Users,Writers sharedSide
    class Legacy,Routines,Interfaces,Writer,Globals mSide
    class Engineering,Loopback,Inquiry,Runtime rustNode
    class Application,Domains,Facility,Onboarding,Purchasing,Contracts,Inventory,Store proposedRust
    class Bridge,Adapters,Writable proposedShared
    class Access,Engineering,Application,Legacy,Writers groupFrame
```

*The common Rust application serves accepted paths through the coexistence bridge, while the loopback bridge remains an engineering tool for the read-only IFCAP inquiry.*

</div>

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Users | People at a facility | Use approved M or Rust paths | M and Rust | Cross-phase: authorised paths |
| Coexistence bridge | Proposed production routing boundary | Routes by facility, package and entry point | M and Rust, new | Cross-phase: facility coexistence |
| Interface adapters | RPC Broker adapter; HL7 adapter; VistALink adapter; web-services adapter; MailMan adapter; TaskMan adapter | Each adapter is built only when a moving package needs it. Construction neither establishes contract readiness nor grants facility authorisation or serving authority. See Implementation plan, Implementation sequencing, for the interface switch order | M and Rust, new | Interfaces |
| Domain module groups | Revenue, Billing & Supply; Clinical Care & Orders; Infrastructure & Integration; Pharmacy & Diagnostics | Hold package workflows. IFCAP, including Generic Inventory Package (GIP) functions, sits in Revenue, Billing & Supply | Rust, new | IFCAP sample, read paths; IFCAP sample, remaining tiers; Domain waves |
| Shared facility layer | FileMan print templates; FileMan sort templates; Kernel date prompts; TaskMan queueing; List Manager; ScreenMan; device open | Supplies common runtime capabilities to moving packages | Rust, new | IFCAP sample, remaining tiers; Domain waves |
| Facility onboarding | Facility version ingest; difference register; facility configuration; facility parity proof; facility rollout plan; cut-over control | Prepares each facility to adopt the common application | Rust, new | Cross-phase: facility onboarding |
| Process rule components | Common catalog entry; process step guards; split-purchase flag | Apply customer-confirmed rules to authorised write paths | Rust, new | Cross-phase: package write-path gate |
| Module interface contracts | Shared definitions for module exchanges | Specify the inputs, outputs and applicable side effects. Publication does not switch an entry point | Rust, new | Cross-phase: contract readiness |
| Inventory status record | Common read-only record of facility inventory | Supports publication; the regional and national views are follow-on work | Rust, new | IFCAP pilot and domain waves (EP-X-12 in Implementation plan, Engineering backlog) |
| Remaining routines | Existing M workflows | Serve paths that have not switched or retired | M | Cross-phase: paths still served by M |
| Shared interface families | RPC Broker; HL7; VistALink; Web Services Client; MailMan; Kernel TaskMan | Carry exchanges or hold shared registries independently of package entry-point switches | M | Cross-phase: until the owning package moves |
| Writable globals adapter | Data access boundary within the coexistence bridge | Passes authorised Rust writes to the FileMan writer for files still held by M | M and Rust, new | Cross-phase: before each file's writer switch |
| FileMan writer | M writer of record for unswitched files | Writes to FileMan globals. See Implementation plan, Migration strategy, for the writer switch and fallback | M | Cross-phase: before each file's writer switch |
| FileMan globals | Existing M data store | Holds the records written by FileMan | M | Cross-phase: before each file's writer switch |
| Rust-owned store | Proposed writer of record for switched files | Takes writes directly from Rust after each file's authorised writer switch | Rust, new | Data off M |
| Loopback bridge | Existing local engineering server | Serves read-only inquiry requests without production routing or write authority | Rust | Thin slice |
| IFCAP purchase-order inquiry | Ported read-only option | Executes the display workflow over the read-only runtime | Rust | Thin slice |
| Shared read-only runtime | Session model; read-only store; capture and corpus reader; harness and report writer | Supplies shared dialogue, data access and comparison evidence | Rust | Thin slice |

**Component boundaries.** Domain modules implement workflows and do not duplicate shared facilities. The facility layer implements common capabilities and does not decide what a package's business rules require. Interface adapters transport approved exchanges; they do not implement the rules or authorise a switch.

The writable globals adapter sends approved Rust writes through the M writer to FileMan globals; it does not carry interface traffic. The Rust-owned store takes production writes only for files it owns. See Implementation plan, Migration strategy, for writer-switch conditions.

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
| FBR-08 | Common catalog entry | Accepts only valid coded or selected values from the common catalog for new item, vendor and order entries | Rewrite existing free-text records ahead of the data phase |
| FBR-09 | Process step guards | Require a confirmed funds check before an order and route approval by value threshold using facility settings. Compare receipts against expected deliveries and flag over-deliveries | Set the facility's thresholds or waive a required step |
| FBR-10 | Split-purchase flag | Flags repeated purchases of the same item below the configured card limit for review | Treat a flag as a finding against a buyer |
| FBR-11 | Module interface contracts | Define the inputs, outputs and applicable side effects at module boundaries | Let a module exchange data through another module's private implementation |
| FBR-12 | Inventory status record | Publishes a common read-only description of facility inventory | Build regional or national views |

**Deliberate exclusions.** The thin slice uses a shared runtime and one public surface. It excludes a second crate or workspace, external dependencies, unsafe Rust, foreign bindings and an asynchronous runtime. It uses neither an M interpreter nor an M parser. Hard features flagged for a runtime shim remain unconverted. If execution reaches an unexercised branch, the session ends at the last written prompt.

Captures cannot override the fixed context. The local service and identity restrictions are set out in Target design, Target integration architecture. The inquiry stays read-only. A production write path waits for its package's write-path gate. A data move waits for its package's data phase.

**IFCAP component example.** The inquiry crate and the proposed controls serve different paths. The dotted connection from the reader denotes recorded inputs, not a direct import by the inquiry.

```mermaid
flowchart TB
    subgraph existing["IFCAP inquiry crate (Rust)"]
        direction TB
        LIB["Crate root<br/>(Rust)"]
        INQ["Ported inquiry<br/>(Rust)"]
        SESS["Session model<br/>(Rust)"]
        STORE["Read-only store<br/>(Rust)"]
        GOLD["Capture and<br/>corpus reader<br/>(Rust)"]
        CORP["Corpus model<br/>and gate (Rust)"]
        BRIDGE["Loopback bridge<br/>(Rust,<br/>engineering only)"]
        HARN["Harness and<br/>report writer<br/>(Rust)"]

        LIB -->|exposes store type| STORE
        CORP -->|case model| HARN
        BRIDGE --> INQ
        HARN --> INQ
        GOLD -.->|recorded inputs| INQ
        INQ --> SESS
        INQ --> STORE
        BRIDGE ~~~ GOLD ~~~ CORP
        SESS ~~~ STORE
    end

    subgraph proposed["<nobr>Proposed IFCAP components (Rust, new)</nobr>"]
        direction TB
        DIFF["Difference<br/>register (new)"]
        CONF["Facility<br/>configuration (new)"]
        CUT["Cut-over<br/>control (new)"]
        MIC["Module interface<br/>contracts (new)"]
        DIFF -->|local needs| CONF

        subgraph writePaths["<nobr>Future write-path</nobr><br/><nobr>option group (Rust, new)</nobr>"]
            direction TB
            CAT["Common catalog<br/>entry (new)"]
            GUARD["Process step<br/>guards (new)"]
            SPLIT["Split-purchase<br/>flag (new)"]
            CAT ~~~ GUARD ~~~ SPLIT
        end

        CONF ~~~ CUT ~~~ MIC ~~~ writePaths
    end

    existing ~~~ proposed
    classDef rustNode fill:#FFFFFF,stroke:#0072B2,color:#333333
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    classDef groupFrame stroke-width:2px,filter:none
    class existing rustNode
    class LIB,INQ,SESS,STORE,GOLD,CORP,BRIDGE,HARN rustNode
    class proposed,DIFF,CONF,CUT,MIC,writePaths,CAT,GUARD,SPLIT proposedRust
    class existing,proposed,writePaths groupFrame
```

*The IFCAP inquiry uses existing Rust components; proposed process controls belong to the future write-path option group.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Crate root | Public API boundary | Exposes the inquiry and shared store types without implementing workflow | Rust | Thin slice |
| Ported inquiry | Read-only workflow | Runs the display with the session model and store; it does not write records | Rust | Thin slice |
| Session model | Private dialogue runtime | Tracks dialogue position and composes bounded output without echoing input | Rust | Thin slice |
| Read-only store | Immutable view of export or fixture data | Answers lookups without opening a writer | Rust | Thin slice |
| Capture and corpus reader | Evidence loader | Supplies validated recorded inputs without changing them | Rust | Thin slice |
| Corpus model and gate | Deterministic case model | Gives the harness consistent case definitions without deciding equivalence | Rust | Thin slice |
| Loopback bridge | Engineering-only caller | Invokes the workflow through its public contract | Rust | Thin slice |
| Harness and report writer | Comparison caller and evidence owner | Records comparison outcomes without changing the expected output | Rust | Thin slice |
| Difference register | Facility decision record | Passes approved local needs to configuration | Rust, new | Cross-phase: facility onboarding |
| Facility configuration | Facility settings | Applies the selected local values | Rust, new | Cross-phase: facility onboarding and operation |
| Cut-over control | Facility switching control | Applies approved routing decisions without taking writer authority | Rust, new | IFCAP sample, remaining tiers |
| Module interface contracts | Proposed exchange definitions | Set the boundary for future IFCAP module exchanges | Rust, new | IFCAP sample, remaining tiers; Interfaces |
| Common catalog entry | Proposed write-path entry control | Applies coded entry only to the future write-path option group | Rust, new | IFCAP sample, remaining tiers |
| Process step guards | Proposed purchasing workflow guards | Apply FBR-09 in the future write-path option group | Rust, new | IFCAP sample, remaining tiers |
| Split-purchase flag | Proposed purchasing review signal | Applies FBR-10 in the future write-path option group | Rust, new | IFCAP sample, remaining tiers |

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

<div class="figure-opening">

**Inquiry request and replay.** The option record supplies the entry contract but makes no runtime call. The loopback bridge and harness invoke the same public inquiry operation independently. The replay shown uses a usable golden capture.

```mermaid
flowchart TB
    subgraph SERVED["Served inquiry (read-only)"]
        direction TB
        MO["Menu option (M)<br/><nobr>Supplies the entry contract;</nobr><br/><nobr>makes no runtime call</nobr>"]
        BR["<nobr>Loopback bridge (Rust)</nobr><br/><nobr>Sends the inquiry session request</nobr>"]
        WF["<nobr>Ported workflow (Rust)</nobr><br/><nobr>Runs the inquiry and returns</nobr><br/><nobr>the transcript and return value</nobr><br/><nobr>to the loopback bridge</nobr>"]
        MO ~~~ BR
        BR --> WF
    end
    subgraph PREP["<nobr>Recorded replay: preparation</nobr>"]
        direction TB
        HA["<nobr>Harness and report writer (Rust)</nobr><br/><nobr>1. Load the golden capture</nobr>"]
        CR["<nobr>Capture reader (Rust)</nobr><br/><nobr>2. Supply recorded inputs, outputs,</nobr><br/><nobr>context and readiness</nobr>"]
        READY["<nobr>3. Check readiness; compare</nobr><br/><nobr>recorded and fixed contexts.</nobr><br/><nobr>Then clone the fixture store.</nobr>"]
        HA --> CR --> READY
    end
    subgraph CHECK["<nobr>Recorded replay: execution and checks</nobr>"]
        direction TB
        RUN["<nobr>4. Replay recorded inputs over</nobr><br/><nobr>the fixture store through the same</nobr><br/><nobr>ported workflow. Collect the</nobr><br/><nobr>transcript and return value.</nobr>"]
        COMPARE["<nobr>5. Compare transcript bytes.</nobr><br/><nobr>Check the return value and</nobr><br/><nobr>confirm the store is unchanged</nobr><br/><nobr>from its clone.</nobr>"]
        VERDICT["<nobr>6. Record the case verdict.</nobr><br/><nobr>Write the outcome to</nobr><br/><nobr>the comparison report.</nobr><br/><nobr>See Requirements and acceptance,</nobr><br/><nobr>Functional requirements</nobr><br/><nobr>(FR-CLASS-01).</nobr>"]
        RUN --> COMPARE --> VERDICT
    end
    SERVED ~~~ PREP
    PREP --> CHECK

    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef rustNode fill:#FFFFFF,stroke:#0072B2,color:#333333
    classDef neutral fill:#FFFFFF,stroke:#333333,color:#333333
    classDef flat filter:none
    class MO mSide
    class BR,WF,HA,CR rustNode
    class READY,RUN,COMPARE,VERDICT,SERVED,PREP,CHECK neutral
    class MO,BR,WF,HA,CR,READY,RUN,COMPARE,VERDICT,SERVED,PREP,CHECK flat

    classDef adaptiveSurface fill:Canvas,color:CanvasText
    class MO,BR,WF,HA,CR,READY,RUN,COMPARE,VERDICT,SERVED,PREP,CHECK adaptiveSurface
    classDef adaptiveNeutral stroke:CanvasText
    class READY,RUN,COMPARE,VERDICT,SERVED,PREP,CHECK adaptiveNeutral
    linkStyle 1,2,3,4,5,7 stroke:CanvasText
```

*The loopback bridge serves the read-only inquiry; the harness separately replays one golden capture and checks parity.*

</div>

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Menu option | M option record | Establishes the entry contract | M | Thin slice |
| Loopback bridge | Request handler | Invokes the workflow and returns its transcript and return value to the caller | Rust | Thin slice |
| Ported workflow | Inquiry operation | Runs the supplied inputs over a borrowed read-only store | Rust | Thin slice |
| Harness and report writer | Independent replay and comparison | Loads the golden capture and runs the parity check separately from the served request | Rust | Thin slice |
| Capture reader | Shared evidence reader for this replay | Supplies capture inputs, outputs, context and the readiness result | Rust | Thin slice |
| 3. Check readiness; compare recorded and fixed contexts | Replay precondition | Validates the recorded context against the fixed context, then clones the fixture store before replay | Rust | Thin slice |
| 4. Replay recorded inputs | Recorded execution | Runs the same ported workflow over the fixture store and collects the transcript and return value | Rust | Thin slice |
| 5. Compare transcript bytes | Evidence comparison | Compares transcript bytes, checks the return value and confirms the store is unchanged from its clone | Rust | Thin slice |
| 6. Record the case verdict | Comparison outcome | The harness records the outcome in the comparison report under FR-CLASS-01 | Rust | Thin slice |

The harness can apply capture-specific normalisation rules. See Requirements and acceptance, Functional requirements (FR-CLASS-01), for the acceptance predicate.

Implementation plan, Master test strategy, defines the compared elements and verdict rules. See Requirements and acceptance, Functional parity matrix, for the recorded evidence.

**Engineering interface.** The loopback bridge binds to `127.0.0.1:8080` and refuses non-loopback hosts. It offers no authentication or TLS. It has MUMPS, Rust and compare session modes, a status route and four static paths backed by three files. The root and `/index.html` serve the same file. Optional live mode reaches a test container. This surface carries no production RPC, HL7 or TaskMan traffic, holds no facility authority and cannot write FileMan data.

## Target integration architecture

<div class="figure-opening interface-map">

VistA's shared transports carry exchanges; package entry points implement them. An entry point can change serving side without moving the shared transport, registry or data it uses. The adapter design is Low confidence.

```mermaid
flowchart TB
    PARTIES["<nobr>External parties</nobr>"]
    subgraph SHARED["<nobr>Shared transports and registries (M)</nobr>"]
        direction TB
        RPC["<nobr>RPC Broker (M)</nobr><br/><nobr>Both directions</nobr>"]
        HL7["HL7 (M)<br/><nobr>Both directions</nobr>"]
        LINK["<nobr>VistALink (M)</nobr><br/>Inbound"]
        WEB["<nobr>Web Services</nobr><br/>Client (M)<br/>Outbound"]
        MAIL["MailMan (M)<br/><nobr>Domain exchange</nobr>"]
        TASK["<nobr>Kernel TaskMan (M)</nobr><br/><nobr>Local queue only</nobr>"]
        RPC ~~~ HL7 ~~~ LINK ~~~ WEB ~~~ MAIL ~~~ TASK
    end
    ADAPTERS["<nobr>Coexistence bridge</nobr><br/>adapters<br/><nobr>(M and Rust, new)</nobr>"]
    LEGACY["<nobr>M runtime</nobr><br/><nobr>entry points (M)</nobr><br/><nobr>Unswitched at</nobr><br/>the facility"]
    RUST_ENTRY["<nobr>Rust runtime</nobr><br/><nobr>entry points</nobr><br/>(Rust, new)<br/><nobr>Serve after the facility-</nobr><br/><nobr>authorised switch</nobr>"]
    CONTRACTS["<nobr>Module interface</nobr><br/>contracts<br/>(Rust, new)<br/><nobr>FBR-11 contract</nobr><br/>published<br/><nobr>Contract tests pass</nobr><br/><nobr>Readiness only;</nobr><br/><b>no switch</b>"]
    APP["<nobr>Common application</nobr><br/>(Rust, new)<br/><nobr>Accepted inbound</nobr><br/>provider<br/><nobr>Accepted migrating</nobr><br/><nobr>outbound caller</nobr>"]

    PARTIES <--> SHARED
    SHARED --- ADAPTERS
    LEGACY <--> ADAPTERS
    ADAPTERS <--> RUST_ENTRY
    APP <--> RUST_ENTRY
    RUST_ENTRY -. "<b>Requires contract evidence</b>" .-> CONTRACTS
    SHARED ~~~ APP
    SHARED ~~~ LEGACY
    ADAPTERS ~~~ APP

    classDef neutral fill:#FFFFFF,stroke:#333333,color:#333333
    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    classDef groupFrame stroke-width:2px,filter:none
    classDef labelSize font-size:20px
    class PARTIES neutral
    class SHARED,RPC,HL7,LINK,WEB,MAIL,TASK,LEGACY mSide
    class ADAPTERS proposedShared
    class RUST_ENTRY,CONTRACTS,APP proposedRust
    class SHARED groupFrame
    class PARTIES,SHARED,RPC,HL7,LINK,WEB,MAIL,TASK,ADAPTERS,LEGACY,RUST_ENTRY,CONTRACTS,APP labelSize

    classDef adaptiveSurface fill:Canvas,color:CanvasText
    class PARTIES,SHARED,RPC,HL7,LINK,WEB,MAIL,TASK,ADAPTERS,LEGACY,RUST_ENTRY,CONTRACTS,APP adaptiveSurface
    classDef adaptiveNeutral stroke:CanvasText
    class PARTIES,ADAPTERS adaptiveNeutral
    linkStyle 5,6,7,8,9,10 stroke:CanvasText
```

*VistA’s shared transports and registries are separate from the entry points that each facility authorises the coexistence bridge to switch.*

</div>

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| External parties | GUI clients, remote RPC providers, HL7 partners, VistALink clients, web-service servers and MailMan domains | Send or receive exchanges through VistA's transports | Outside VistA | Cross-phase: existing and target exchanges |
| Shared transports and registries | RPC Broker, HL7, VistALink, Web Services Client, MailMan and Kernel TaskMan | Carry exchanges and hold the shared definitions that routing depends on | M | Awaiting each owning package's phase |
| RPC Broker | Remote procedure transport and registry | Dispatches inbound procedures and carries outbound requests | M | Existing baseline: awaiting owner's phase |
| HL7 | Health Level Seven links and protocol registries | Carries health messages in both directions | M | Existing baseline: awaiting owner's phase |
| VistALink | Message listener and registry | Dispatches inbound requests | M | Existing baseline: awaiting owner's phase |
| Web Services Client | Client and service registries | Makes outbound requests to configured servers | M | Existing baseline: awaiting owner's phase |
| MailMan | Domain messaging service and registry | Exchanges submissions with remote domains | M | Existing baseline: awaiting owner's phase |
| Kernel TaskMan | Local task scheduler | Queues local work; it is not an external network transport | M | Existing baseline: awaiting owner's phase |
| Coexistence bridge adapters | Proposed transport boundaries | Route each exchange to the serving side for that entry point at that facility | M and Rust, new | Interfaces |
| M runtime entry points | Unswitched callable operations | Serve exchanges on M until the entry point switches at the facility | M | Interfaces (before switch) |
| Rust runtime entry points | Proposed callable operations | Carry exchanges for the accepted provider or caller after the facility-authorised switch | Rust, new | Interfaces (after switch) |
| Module interface contracts | FBR-11 boundary definitions | Publication and passing tests establish readiness. Contracts carry no traffic and switch nothing | Rust, new | Interfaces (before switch) |
| Common application | Proposed shared Rust code | Implements inbound providers and runs outbound callers. Each switch requires acceptance of its Rust provider (inbound) or migrating caller (outbound) | Rust, new | Interfaces |

**Whole-export inventory.** The counts describe registry entries or static references, not calls in service. They do not establish which package uses each entry or whether a route is active. Each transport owner is outside the ranking (Implementation plan, Defined scope of delivery).

| Transport or registry | Owning package | Direction and entry points | Recorded inventory |
|---|---|---|---|
| RPC Broker | RPC Broker | Inbound remote procedures; outbound deferred RPC and remote procedures over HL7 | 4,558 registered remote procedures cover the inbound registry, not the whole Broker surface. The inbound listener is configured for TCP 9210; the inventory does not establish whether it is active |
| HL7 | Health Level Seven | Inbound and outbound message processing | 156 logical links and 684 protocols: 321 event drivers and 363 subscribers |
| VistALink | VistALink | Inbound message entry points; the facility starts the listener | Three registered message types and one listener entry configured for TCP 8000. The inventory counts configured entries, not active listeners |
| Web services | Web Services Client | Outbound service calls | 22 client definitions calling 19 servers |
| MailMan | MailMan | Inbound and outbound domain exchanges | 66 domains |
| TaskMan | Kernel | Local queue submissions from package callers | 3,952 routine files call `^%ZTLOAD` |

**IFCAP interface catalogue.** The callable surface and the registries it uses move under different gates. The proposed serving sides below apply only to the paths the facility authorises. They are not results for the read-only engineering path.

<div class="interface-catalogue">

| Interface or data | Kind | Direction | Owning package | Serving side before switch | Proposed adapter and serving side | Moving gate |
|----------------|-----------|------------|------------|-----------|------------------|-------------|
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
| Loopback bridge page, stylesheet, script and status routes | Engineering interface | Inbound local requests | Rust engineering crate | Rust | Rust-only; no coexistence adapter | No production switch |
| Loopback bridge session routes | Engineering interface | Inbound local requests | Rust engineering crate | Rust | Rust-only; no coexistence adapter | No production switch |
| FBR-11 module interfaces | Callable interface | Depends on the exchange | Providing and consuming modules | M for unswitched paths | Rust through the coexistence bridge after the facility-authorised switch | Interface switch order |

</div>

The RPC rows are the inbound IFCAP catalogue; their registry entries do not move with the provider. The export shows no IFCAP outbound Broker, VistALink or web-service route and no inbound HL7 processing driver. The generating HL7 application is recorded inactive; the catalogue establishes no link for it. A separate IFCAP MailMan interface is not stated in the plan (Low confidence).

The TaskMan interface governs calls from IFCAP into Kernel and the effects of the tasks they queue. See Implementation plan, Master test strategy, for write-path parity. Rust facility-layer queueing is a separate Tier 2 capability for queued report options. Target design, Current-to-future-state gap analysis, records IFCAP's TaskMan reach.

```mermaid
flowchart TB
    KEY["<b>Authority key</b> · Read down: programme phases (left), interface families (right)<br/>R: user routing · I: entry-point service · W: writer of record<br/>M until each switch, then Rust · R and W follow phases for all families<br/>Shared owners: no assigned phase"]
    THIN["<b>Thin slice (M)</b><br/>R, I, W: M · Rust inquiry comparison only"]
    RPC["<b>RPC Broker (M)</b> · I: IFCAP inbound provider (Rust) at M-06<br/>RPC Broker gates: phase for transport,<br/>data for registry writer"]
    READ["<b>IFCAP sample, read paths (M)</b><br/>R, I, W: M · Rust read-path comparison only"]
    HL7["<b>HL7 (M)</b> · I: IFCAP outbound caller (Rust) at M-06<br/>Health Level Seven gates: phase for transport,<br/>data for M registry and data"]
    PILOT["<b>IFCAP sample, remaining tiers</b><br/>M-05: contracts only, R, I, W: M<br/>M-06 per pilot: R then I to Rust (accepted options), W: M"]
    VLINK["<b>VistALink (M)</b><br/>I: Inbound provider (Rust) at switch<br/>VistALink gates: phase for listener,<br/>data for registry writer"]
    WAVES["<b>Domain waves</b> · R: Rust for cut-over user paths<br/>I and W switch separately<br/>Domain waves entry and exit gates"]
    WEB["<b>Web services (M)</b><br/>I: Outbound caller (Rust) at switch<br/>Web Services Client gates: phase for client,<br/>data for registry writer"]
    INTERFACES["<b>Interfaces</b> · I: Rust at each switch, R and W unchanged<br/>Gate: interface switch order"]
    MAIL["<b>MailMan (M)</b><br/>I: Rust serves switched exchanges<br/>MailMan gates: phase for service,<br/>data for registry writer"]
    DATA["<b>Data off M</b><br/>W: Rust for switched files · R and I: unchanged<br/>IFCAP first; other data by owner"]
    TASK["<b>TaskMan (M)</b> · I: IFCAP outbound caller (Rust) at M-06<br/>Kernel gates: phase (scheduler), data (shared writer)<br/>Rust Tier 2 queueing is separate"]
    RETIRE["<b>M retirement (Rust)</b><br/>R, I, W: Rust for retained paths<br/>Decision per facility"]

    KEY ~~~ THIN ~~~ READ ~~~ PILOT ~~~ WAVES ~~~ INTERFACES ~~~ DATA ~~~ RETIRE
    KEY ~~~ RPC ~~~ HL7 ~~~ VLINK ~~~ WEB ~~~ MAIL ~~~ TASK

    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef rustNode fill:#FFFFFF,stroke:#0072B2,color:#333333
    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    class THIN,READ mSide
    class RETIRE rustNode
    class KEY,RPC,HL7,VLINK,WEB,MAIL,TASK,PILOT,WAVES,INTERFACES,DATA sharedSide

    classDef adaptiveSurface fill:Canvas,color:CanvasText
    class KEY,THIN,RPC,READ,HL7,PILOT,VLINK,WAVES,WEB,INTERFACES,MAIL,DATA,TASK,RETIRE adaptiveSurface
    classDef adaptiveNeutral stroke:CanvasText
    class KEY,RPC,HL7,VLINK,WEB,MAIL,TASK,PILOT,WAVES,INTERFACES,DATA adaptiveNeutral
```

*At each facility, user routing, entry-point service and writer authority can move separately.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| Authority key | R: user routing; I: entry-point service; W: writer of record | For every family, routing and package writes follow the phase view. Shared owners have no assigned phase | M before each switch; Rust afterwards | All seven phases |
| Thin slice | Inquiry comparison | Runs the Rust inquiry without switching production authority | R, I and W: M | Thin slice |
| IFCAP sample, read paths | Tier 1 comparison | Compares read paths without switching production authority | R, I and W: M | IFCAP sample, read paths |
| IFCAP sample, remaining tiers | IFCAP contract evidence and pilot switches | M-05 leaves service unchanged. At M-06, user routing switches first, then the authorised IFCAP entry points switch at each pilot | R and I: Rust for switched paths of accepted options, M otherwise; W: M | IFCAP sample, remaining tiers |
| Domain waves | Package cut-over by ranked wave | See Implementation plan, Implementation sequencing, for the Domain waves entry and exit gates | R: Rust for switched user paths, M otherwise; I and W: separate switches | Domain waves |
| Interfaces | Per-entry-point authority | The phase overlaps IFCAP pilots and domain waves. See Implementation plan, Implementation sequencing, for the interface switch order | I: Rust for switched entry points, M otherwise; R and W: unchanged | Interfaces |
| Data off M | Package file authority | Writer authority moves file by file, IFCAP first. Shared data follows its owner's data gate. See Implementation plan, Implementation sequencing, for the data-phase gates, residual M scope and writer authority | W: Rust-owned store for switched files, M otherwise; R and I: unchanged | Data off M |
| M retirement | Facility decision | Ends M service for that facility | R, I and W: Rust for retained paths | M retirement |
| RPC Broker | Inbound IFCAP RPCs and shared Broker | IFCAP's Rust provider serves switched RPCs at M-06. The Broker transport follows RPC Broker's phase gate; its registry follows RPC Broker's data gate | Shared Broker: M until owner gates. Entry points: Rust after switch, M otherwise | Interfaces; shared owner unassigned |
| HL7 | Outbound IFCAP routes and shared Health Level Seven transport | IFCAP switches as caller at M-06. The shared transport follows Health Level Seven's phase gate; its M-owned registry and message data follow its data gate | Shared transport and data: M until owner gates. Routes: Rust after switch, M otherwise | Interfaces; shared owner unassigned |
| VistALink | Inbound listener and registry. See the IFCAP interface catalogue for applicability | Inbound entry points follow their providers. The listener follows VistALink's phase gate; the registry follows VistALink's data gate | Shared listener and registry: M until owner gates. Entry points: Rust after switch, M otherwise | Interfaces; shared owner unassigned |
| Web services | Outbound client and registry. See the IFCAP interface catalogue for applicability | Outbound routes follow their callers. The client follows Web Services Client's phase gate; the registry follows its data gate | Shared client and registry: M until owner gates. Routes: Rust after switch, M otherwise | Interfaces; shared owner unassigned |
| MailMan | Domain exchanges and shared messaging service | Entry points follow the interface switch order. The service follows MailMan's phase gate; the registry follows MailMan's data gate. For MailMan's applicability to the sample, see the IFCAP interface catalogue | Shared service and registry: M until owner gates. Entry points: Rust after switch, M otherwise | Interfaces; shared owner unassigned |
| TaskMan | Outbound calls to Kernel's local scheduler | IFCAP switches as caller at M-06. The scheduler follows Kernel's phase gate; any shared data follows Kernel's data gate. Rust facility-layer queueing is separate | Shared scheduler and data: M until owner gates. Routes: Rust after switch, M otherwise | Interfaces; shared owner unassigned |

**IFCAP pilot authority.** M-05 accepts IFCAP's interface contract evidence; no authority switches. At M-06 each pilot switches user routing for accepted options. The facility then authorises the eligible IFCAP entry-point switches, and the coexistence bridge performs them. This is not whole-package acceptance. See Implementation plan, Implementation sequencing, for the interface switch order. Implementation plan, Transformation roadmap, owns the milestone evidence.

**Engineering obligations.** These obligations bind the read-only port and the loopback bridge. Sessions use a fixed stub context, not a caller-supplied identity. The engineering contract rejects missing, unverified or wrong-context captures as unusable for parity. A diagnostic replay cannot qualify rejected evidence for parity comparison. The port writes nothing and uses an immutable store. Only the store's export and fixture loaders may read exported FileMan global data directly.

One shared evidence reader handles captures and corpus entries. It fails closed on missing files or inconsistent recordings. For the corpus, it also requires a digest list and matching digests.

The loopback bridge remains the only network service on this path. Its loopback-only binding and lack of authentication or transport security are described in Target design, High-level design. Its Rust routes need no move, even when they display recorded M output.

The bridge owns the limits on the request head, body and JSON nesting depth. The session model owns the transcript output limit (Requirements and acceptance, Functional parity matrix). These bounds are part of the engineering contract; changing them changes what the caller can expect.

**Production obligations.** Each coexistence adapter requires FBR-11 contract evidence and the facility's switch authorisation. The package uses the writable globals adapter for controlled FileMan data access until its writer switches in the package's data phase. M remains the writer of record for unswitched files. No interface gains a write path before its package's write-path gate. Implementation plan, Migration strategy, owns the switches and rollback.

## Current-to-future-state gap analysis

<div class="figure-opening">

The inventory locates the work by domain. A phase assignment reflects the customer's order, not readiness to switch. The recorded inquiry comparisons are evidence, not acceptance or permission to switch (Requirements and acceptance, Functional parity matrix). The customer's named reviewer decides acceptance (Requirements and acceptance, Acceptance criteria you sign off on). Residual M scope approval and facility authorisation to switch are separate gates (Implementation plan, Implementation sequencing).

![The ranked population comprises the IFCAP sample and domain-wave packages; packages waiting for ranking have no assigned phase.](charts/3-packages-by-domain-and-phase.svg)

*The ranked population comprises the IFCAP sample and domain-wave packages; packages waiting for ranking have no assigned phase.*

</div>

| Bar | Value | Unit | What it means |
|---|---|---|---|
| Revenue, Billing & Supply — IFCAP sample | 1 | Packages | IFCAP is the sample |
| Revenue, Billing & Supply — Ranked, in the domain’s wave | 4 | Packages | Ranked for Wave 1 |
| Revenue, Billing & Supply — Waiting for ranking | 16 | Packages | No phase assigned |
| Clinical Care & Orders — IFCAP sample | 0 | Packages | No sample package in this domain |
| Clinical Care & Orders — Ranked, in the domain’s wave | 6 | Packages | Ranked for Wave 2 |
| Clinical Care & Orders — Waiting for ranking | 49 | Packages | No phase assigned |
| Infrastructure & Integration — IFCAP sample | 0 | Packages | No sample package in this domain |
| Infrastructure & Integration — Ranked, in the domain’s wave | 3 | Packages | Ranked for Wave 3 |
| Infrastructure & Integration — Waiting for ranking | 106 | Packages | No phase assigned |
| Pharmacy & Diagnostics — IFCAP sample | 0 | Packages | No sample package in this domain |
| Pharmacy & Diagnostics — Ranked, in the domain’s wave | 2 | Packages | Ranked for Wave 4 |
| Pharmacy & Diagnostics — Waiting for ranking | 19 | Packages | No phase assigned |

The domain counts are derived from the export's package rows and the customer's ranking (Medium confidence). Implementation plan, Defined scope of delivery, owns package sizes and placement. No waiting package acquires a phase through this grouping.

<div class="domain-gaps">

| Domain or example | What exists in Rust | What the target still needs | What the evidence measures |
|---------|---------|--------------|---------------|
| Revenue, Billing & Supply | The IFCAP engineering path below, not a domain service | Package workflows, shared purchasing controls and cut-over evidence per package | Package inventory; <span class="unbroken">IFCAP-specific</span> option and interface evidence |
| Clinical Care & Orders | No package port evidenced | Package behaviour and facility proof, including interface contracts before any authorised switch | Package inventory and whole-export interface inventory, not a <span class="unbroken">per-package</span> interface catalogue |
| Infrastructure & Integration | The inquiry's engineering runtime, not the shared VistA infrastructure | The Rust facility layer, coexistence bridge and adapters, contracts and withdrawal of M serving paths | Package and transport inventory; an inventory does not establish reach for each package |
| Pharmacy & Diagnostics | No package port evidenced | Package workflows with accepted read and write evidence, including diagnostic and pharmacy exchanges | Package and whole-export interface inventory, not parity evidence |
| IFCAP, including GIP | The ported read-only inquiry and its runtime | Inventory and purchasing paths, shared facilities, the write-path parity method (Implementation plan, Master test strategy), interface moves, facility version ingest and a Rust-owned store | IFCAP facility reach below; interface evidence in Target design, Target integration architecture; inquiry evidence in Requirements and acceptance, Functional parity matrix |

</div>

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

**Packages without routines in the export.** The 29 registered packages with no folder on disk have neither routines nor global exports in this export. Their disposition is not stated in the plan; no port or data move is inferred. Altoona VA and VA-DOD Sharing are globals-only folders with one global export each. Each global export moves under its owning package's data gate. Alternatively, the owning package is retired as obsolete under FBR-04 only with explicit facility sign-off. Both dispositions are design intent (Low confidence).

**Facility differences.** The common application treats each difference as a decision about behaviour, configuration, correction or retirement. The following proposed handling applies to every domain as a facility is onboarded.

```mermaid
flowchart TB
    FOUND["A facility difference<br/>is found<br/>(M and Rust)"]
    REG{"Difference register<br/>(Rust, new)"}
    C1["The same job done<br/>another way<br/>(Rust, new)"]
    C2["A legitimate local<br/>need<br/>(Rust, new)"]
    C3["A defect<br/>(Rust, new)"]
    C4["Obsolete<br/>(M and Rust, new)"]
    H1["Map it to the<br/>common behaviour<br/>(Rust, new)"]
    H2["Make it a<br/>configuration option<br/>(Rust, new)"]
    H3["Fix it in the<br/>common application<br/>(Rust, new)"]
    H4["Retire it with<br/>the facility's sign-off<br/>(M and Rust, new)"]

    FOUND -->|"Choose one<br/>class (FBR-04)"| REG
    REG --> C1
    REG --> C2
    REG --> C3
    REG --> C4
    C1 --> H1
    C2 --> H2
    C3 --> H3
    C4 --> H4

    H1 ~~~ C2
    H2 ~~~ C3
    H3 ~~~ C4

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    class FOUND sharedSide
    class C4,H4 proposedShared
    class REG,C1,C2,C3,H1,H2,H3 proposedRust

    classDef adaptiveSurface fill:Canvas,color:CanvasText
    class FOUND,REG,C1,C2,C3,C4,H1,H2,H3,H4 adaptiveSurface
    classDef adaptiveNeutral stroke:CanvasText
    class FOUND,C4,H4 adaptiveNeutral
    linkStyle 0,1,2,3,4,5,6,7,8 stroke:CanvasText
```

*Under FBR-04, each facility difference takes exactly one class and its corresponding handling.*

| Name | What it is | What it does | M or Rust side | Phase |
|---|---|---|---|---|
| A facility difference is found | A difference in the facility comparison | Enters the difference register under FBR-04 | M and Rust | Cross-phase: facility onboarding |
| Difference register | Record of differences and decisions | Requires one class per difference | Rust, new | Cross-phase: facility onboarding |
| The same job done another way | A difference with the same purpose | Selects common behaviour as the handling | Rust, new | Cross-phase: facility onboarding |
| A legitimate local need | An approved reason for different behaviour | Selects configuration as the handling | Rust, new | Cross-phase: facility onboarding |
| A defect | Behaviour that should be corrected | Selects a common fix as the handling | Rust, new | Cross-phase: facility onboarding |
| Obsolete | Behaviour the facility does not need to retain | Selects retirement subject to sign-off | M and Rust, new | Cross-phase: facility onboarding |
| Map it to the common behaviour | Handling for the same job done another way | Uses the shared behaviour without a new local variant | Rust, new | Cross-phase: before facility parity proof |
| Make it a configuration option | Handling for a legitimate local need | Expresses the need through facility settings | Rust, new | Cross-phase: before facility parity proof |
| Fix it in the common application | Handling for a defect | Corrects shared behaviour without a code fork | Rust, new | Cross-phase: before facility parity proof |
| Retire it with the facility's sign-off | Handling for obsolete behaviour | Records the facility's decision before withdrawal | M and Rust, new | Cross-phase: facility sign-off before path withdrawal |

The design excludes new scanning capability (Implementation plan, Defined scope of delivery, Explicitly out of scope). For customer context, see VA supply chain stakeholder input in Business rules and security, Evidence appendix. The FileMan data dictionary describes the existing file structures, not the target data model.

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

<div class="evidence-citations">

| Where it is used | What it backs | Citation | Tag |
|-----------------|---------------------|------------------------------------------------|----------|
| Target-state architecture; High-level design; Target integration architecture | Current baseline, capability domains, engineering binding and mode, HL7 protocols, MailMan domains, TaskMan inventory and RPC Broker listener configuration | the Technical Specification §§1.2.1.2, 1.2.2.1, 6.3.1 and 6.3.3.2 | VERIFIED |
| Target integration architecture | Inbound RPC registry and outbound Broker reach; HL7 logical links and IFCAP exchanges; web services; VistALink message types and listener configuration | `blueprint/understand/`<wbr>`06-api-and-integration-catalog.md:`<wbr>`113,117,146–179,194,440,679,710–718,719,720–722,775–793` | VERIFIED |
| Current-to-future-state gap analysis; Target integration architecture | Package population, folder and routine-directory status, global export counts, transport and registry ownership | `blueprint/understand/data/packages.csv:2–207,238–247` | VERIFIED |
| High-level design | Purchase-order option record and entry | `blueprint/understand/data/options.csv:95` | VERIFIED |
| Target-state architecture; High-level design; Current-to-future-state gap analysis | Family placement and the seven shared owners; measured facility reach | `blueprint/plan/`<wbr>`01-target-state-architecture.md:71–113,145–177` | VERIFIED |
| High-level design | Component boundaries, inquiry call, replay and engineering exclusions | `blueprint/plan/`<wbr>`02-high-level-design.md:68–115,160–198,204–218` | VERIFIED |
| Target integration architecture | IFCAP entry contracts and obligations scoped to the read-only engineering path | `blueprint/plan/`<wbr>`03-target-integration-architecture.md:87–127,159–190` | VERIFIED |
| Current-to-future-state gap analysis | IFCAP dependencies on the M facilities; absence of a wider Rust port | `blueprint/plan/`<wbr>`04-current-to-future-gap-analysis.md:335–368,410–418` | VERIFIED |
| Target-state architecture; Target integration architecture | Recorded read and write classification and examples of queued IFCAP paths | `blueprint/tools/plan/tiers.csv:486–492,621–623,632` | VERIFIED |
| Current-to-future-state gap analysis | Existing FileMan file definitions | `Packages/VA FileMan/Globals/DD.zwr:514968,690258` | VERIFIED |
| High-level design; Target integration architecture | Engineering-only session, status and static routes, host check and served Rust session | `rust/ifcap-po-inquiry/src/`<wbr>`bridge.rs:7–22,1007–1015,1205–1226,1933–1939` | VERIFIED |
| Executive summary | Recorded inquiry result and evidence boundary | Requirements and acceptance, Functional parity matrix | VERIFIED |
| Target-state architecture; Current-to-future-state gap analysis | Customer ordering and domain assignment method | Implementation plan, Evidence appendix; Implementation plan, Project and representative sample | INFERRED |
| Current-to-future-state gap analysis | Customer context | VA supply chain stakeholder input, <span class="unbroken">Business rules and security, Evidence appendix</span> | NOT VERIFIED |
| Target-state architecture; High-level design; Target integration architecture | Planned authority switches, proposed adapters and writer gates | Implementation plan, Implementation sequencing; Implementation plan, Migration strategy | NOT VERIFIED |

</div>

**How each figure was measured**

| Figure type | Method |
|---|---|
| Interface inventory | Uses the catalogue's registry counts for RPC Broker, HL7 logical links, VistALink and web services. Uses the Technical Specification for the other inventory counts. These are not counts of active routes |
| Package counts by domain and phase | Groups package rows by directory identifier. The customer's ranking assigns the sample and the domain waves; the domain rule groups other rows without assigning phases. See Implementation plan, Evidence appendix, for the joins and domain rule |
| IFCAP facility reach | Uses the file and occurrence counts from the IFCAP facility inventory in the cited architecture evidence. A routine can match more than one pattern. These counts do not imply option coverage |

The architecture, onboarding and authority figures show relationships and gates, not measured throughput or completed moves.

**Assumptions and open questions**

- No Tier 2 or Tier 3 port is demonstrated. The shared facility layer and write-path extension are design intent at Low confidence.
- The recorded baseline is the pinned VEHU image. No other facility version is measured. Expected differences at other facilities are design intent. They carry Medium confidence where supported by VA supply chain stakeholder input (Business rules and security, Evidence appendix), and Low confidence otherwise. Definitive facility settings are not stated in the plan (Low confidence).
- FBR-11 contracts are unpublished. Open questions (Low confidence) concern the logical link for IFCAP's generating HL7 application and a separate IFCAP MailMan interface. See the IFCAP interface catalogue in [Target design, Target integration architecture](#target-integration-architecture).
- The per-package interface catalogue beyond IFCAP and a per-package breakdown of the whole-export inventory are not stated in the plan (Low confidence). Per-facility option counts for the shared facilities are not stated in the plan (Low confidence).
- The disposition of the registered packages with no folder on disk is not stated in the plan (Low confidence). The target data model is not stated in the plan (Low confidence). It remains a data-phase follow-on (Implementation plan, Defined scope of delivery, Explicitly out of scope).
- The customer confirms the reference facilities and the scope of local configuration. These decisions are not stated in the plan (Low confidence). See Business rules and security, Evidence appendix, for unverified customer context.

**Data files**

| Data extract | Columns |
|---|---|
| This document has no separate data extract | The figure breakdowns give the values used here |
