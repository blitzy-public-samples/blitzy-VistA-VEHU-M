# Target design

## Executive summary

The target is one common Rust application for the in-scope VistA purchasing functions, adopted facility by facility. VistA is the VA's health information system, and Rust is the memory-safe language of the common application. The design exists so that you can decide whether to buy it, and see what it commits you to.

- **One application, not one per facility.** Every facility runs the same code. A legitimate local need becomes a configuration value, never a code fork (FBR-01). A facility moves across only when its own recorded cases match, so a cut-over rests on evidence rather than on a promise (FBR-05).
- **Almost nothing changes.** Of the 206 packages in the export, 205 are retained unchanged and one is modified. That one is IFCAP, the VistA package for purchasing and funds control. Nothing is added and nothing is retired. Inside IFCAP, 617 of the 619 classified options stay in M, the language VistA is written in, and 2 are modified.
- **Every interface stays where it is.** Seven of the nine interfaces that touch migrated code stay served by M. One is served by Rust, and it is the loopback bridge, a local web connection that joins the two sides. One is served by both sides while M stays the source of truth.
- **The method is proved once.** One read-only option is ported, and on the pinned image worldvista/vehu:202609 it matches 213 of 213 in-scope recorded cases. The other 18 cases are 13 boundary cases and 5 crash-recovery cases, counted apart from that claim. A corpus is the fixed set of recorded cases one option is compared against. This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.
- **Three rules add behaviour rather than reproduce it.** Common catalog entry, the order process steps and the split-purchase flag change what the system does. They do not copy what it already does (FBR-08 to FBR-10). They are marked for your confirmation.

**Next step.** Confirm the scope of facility configuration. It carries every legitimate local difference, and the whole facility-by-facility model rests on it. It is the one part with no counterpart in the running system.

## Target-state architecture

The target keeps every VistA function where it is and adds one Rust application beside it, moving one read-only option at a time. The single joint between the two sides is a local loopback bridge, and it carries no business logic. A facility joins the common application through evidence: its version is ingested, compared, classified and proved before any cut-over.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
    USER["User at a<br/>VistA menu (both)"]
    subgraph mSide["M side (M)"]
        OPT["Menu option<br/>(M)"]
        ROUT["Routine and its<br/>exercised closure (M)"]
        GLOB["FileMan<br/>globals (M)"]
    end
    subgraph rSide["Rust side (Rust)"]
        PORTED["Ported option<br/>group (Rust)"]
        RUNTIME["Shared<br/>runtime (Rust)"]
        CONFIG["Facility<br/>configuration (Rust, new)"]
    end
    JOINT["Local loopback<br/>bridge (Rust)"]
    USER --> mSide
    OPT --> ROUT
    ROUT --> GLOB
    USER --> JOINT
    JOINT --> PORTED
    PORTED --> RUNTIME
    PORTED --> CONFIG
    GLOB -.->|"read-only<br/>ZWR export"| RUNTIME
    classDef mNode stroke:#E69F00,fill:#FFFFFF
    classDef rustNode stroke:#0072B2,fill:#FFFFFF
    classDef newComp stroke:#0072B2,fill:#FFFFFF,stroke-dasharray: 6 4
    class OPT,ROUT,GLOB mNode
    class PORTED,RUNTIME,JOINT rustNode
    class CONFIG newComp
```

*Eight parts, one of them the joint. The menu option, its routine and the data stay in M. One ported option group, the shared runtime and the facility configuration sit on the Rust side, and the local loopback bridge joins the two. Flowchart, Mermaid.*

| Name | What it is | What it does | M or Rust side | Phase |
|--------------------------------|-------------------------|-----------------------------|----------------|--------------------------|
| User at a VistA menu | a person signed in to a VistA session | chooses a menu option | both | exists today |
| Menu option | the entry the user picks | runs the routine the option names | M | exists today |
| Routine and its exercised closure | the M code one option reaches | produces the transcript the user sees | M | exists today |
| FileMan globals | the stored records, held in VistA's database | supply the data a display reads | M | exists today |
| Local loopback bridge | a web server on the loopback address only | serves the ported option's page, status and session routes | Rust | exists today |
| Ported option group | one module group per work-package family | reproduces a ported option's read-only behaviour | Rust | exists today for OPTION 1901 |
| Shared runtime | the session model, the store, the evidence reader and the report writer | carries every behaviour two families would otherwise copy | Rust | exists today |
| Facility configuration | the settings that express a facility's legitimate local needs | replaces a per-facility code fork | Rust | designed; no wave yet |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
    ING["Facility version<br/>ingest (Rust, new)"]
    BASE["Common application<br/>baseline (Rust)"]
    CMP["Compare the facility<br/>version with the baseline (Rust)"]
    REG["Difference register<br/>(Rust, new)"]
    CFG["Facility configuration<br/>(Rust, new)"]
    PROOF["Facility parity<br/>proof (Rust)"]
    OK{{"Every in-scope case matches,<br/>or each difference is signed off?<br/>(Rust)"}}
    CUT["Cut-over control<br/>(Rust, new)"]
    APP["Common application<br/>code base (Rust)"]
    ING --> CMP
    BASE --> CMP
    CMP --> REG
    REG --> CFG
    CFG --> PROOF
    PROOF --> OK
    OK -->|"yes"| CUT
    OK -->|"no"| REG
    CUT --> APP
    classDef rustNode stroke:#0072B2,fill:#FFFFFF
    classDef newComp stroke:#0072B2,fill:#FFFFFF,stroke-dasharray: 6 4
    class BASE,CMP,PROOF,OK,APP rustNode
    class ING,REG,CFG,CUT newComp
```

*Nine parts: a facility is ingested, compared, classified, configured and proved. The parity gate ends that sequence, and the cut-over control enables the code base that runs the ported option. Flowchart, Mermaid.*

| Name | What it is | What it does | M or Rust side | Phase |
|-------------------------------|----------------------------|----------------------------|----------------|-------------------------|
| Facility version ingest | loads one facility's routines and settings | brings that facility's own version into the comparison (FBR-03) | Rust | designed; no wave yet |
| Common application baseline | the shared behaviour the common code already reproduces | supplies the reference the facility version is measured against | Rust | exists today for one option |
| Compare the facility version with the baseline | a comparison of routine and setting against routine and setting | reports every place the facility differs | Rust | designed; no wave yet |
| Difference register | the record of each difference and its class | gives every difference exactly one handling | Rust | designed; no wave yet |
| Facility configuration | the settings a facility's legitimate local needs become | turns a local need into a value rather than a fork | Rust | designed; no wave yet |
| Facility parity proof | the golden-capture reader and harness, run on that facility's own recordings | shows whether the common application reproduces that facility's behaviour | Rust | the method exists for one option on one image |
| Every in-scope case matches, or each difference is signed off? | the condition that ends the onboarding | passes only on a full match or a signed-off difference | Rust | designed; no wave yet |
| Cut-over control | holds each facility's state and the rollback path | enables the ported option's code base for that facility, and can move it back | Rust | designed; no wave yet |
| Common application code base | the Rust code every facility runs | delivers the ported behaviour the facility now uses | Rust | exists today for one option |

Six of these nine parts are enforcing components. Three of them carry their rating in the component table of the high-level design. The other three are rated here. The common application code base carries Medium confidence, the facility version ingest Low and the facility parity proof Medium.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", noteBkgColor: "#FFFFFF", noteBorderColor: "#0072B2", noteTextColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
stateDiagram-v2
    [*] --> OnVistA
    OnVistA: On VistA (M serves)
    Coexisting: Coexisting (M serves, Rust compared)
    CutOver: Cut over (Rust serves the ported option)
    OnVistA --> Coexisting: the facility version is ingested and compared
    note right of Coexisting: a difference is classified and handled there
    Coexisting --> CutOver: parity is accepted for every in-scope case
    CutOver --> Coexisting: rollback inside the review window
    CutOver --> [*]
```

*Three states and one way back: a facility moves from VistA to coexistence to cut-over. A rollback returns it to coexistence inside its review window. State diagram, Mermaid.*

| State | Meaning | Entered when | Left when |
|-------------------------------|--------------------------------|------------------------------|-----------------------------------|
| On VistA | the facility runs only its current VistA | the facility is in normal service | its version has been ingested and compared |
| Coexisting | M still serves the facility while the common application is compared beside it | the facility version has been ingested and compared | parity is accepted for every in-scope case, or the facility stands down |
| Cut over | the common application serves the ported options for that facility | parity is accepted for every in-scope case | a rollback returns it to coexistence inside the review window |

The crate layout follows one rule: every ported option lives in the module group of its work-package family. Eighteen families partition the 619 classified options, and their tier cells sum to 71 Tier 1, 218 Tier 2 and 330 Tier 3 options. Sixteen families carry at least one Tier 1 or Tier 2 option, so sixteen carry a module group. Two carry none, because every one of their options is Tier 3. No Tier 3 option is ported at all.

| Family | Options | Tier 1 / Tier 2 / Tier 3 | Module group in the target | Confidence |
|----------------------|-------------------------|----------------|-------------------------------|----------------------------------|
| `WP-IFCAP-PRCH` | 193 | 14 / 58 / 121 | its own group, `src/prch.rs`, met today by the existing inquiry module for OPTION 1901 | High |
| `WP-IFCAP-PRCP` | 100 | 5 / 46 / 49 | its own group, `src/prcp.rs` | Medium |
| `WP-IFCAP-PRCF` | 71 | 18 / 14 / 39 | its own group, `src/prcf.rs` | Medium |
| `WP-IFCAP-PRCS` | 58 | 7 / 23 / 28 | its own group, `src/prcs.rs` | Medium |
| `WP-IFCAP-PRCB` | 52 | 5 / 28 / 19 | its own group, `src/prcb.rs` | Medium |
| `WP-IFCAP-PRCA` | 50 | 11 / 22 / 17 | its own group, `src/prca.rs` | High |
| `WP-IFCAP-PRCN` | 35 | 1 / 11 / 23 | its own group, `src/prcn.rs` | High |
| `WP-IFCAP-PRCE` | 14 | 1 / 2 / 11 | its own group, `src/prce.rs` | Medium |
| `WP-IFCAP-PRCD` | 12 | 1 / 5 / 6 | its own group, `src/prcd.rs` | Medium |
| `WP-IFCAP-PRCT` | 10 | 2 / 1 / 7 | its own group, `src/prct.rs` | Medium |
| `WP-IFCAP-PRCG` | 8 | 1 / 1 / 6 | its own group, `src/prcg.rs` | Medium |
| `WP-IFCAP-PRCO` | 5 | 0 / 4 / 1 | its own group, `src/prco.rs` | Medium |
| `WP-IFCAP-PRCM` | 4 | 4 / 0 / 0 | `src/prcm.rs`, which holds no ported code yet: its entry routines sit in no package directory | Low |
| `WP-IFCAP-PRC1` | 2 | 0 / 2 / 0 | its own group, `src/prc1.rs` | Medium |
| `WP-IFCAP-PRCV` | 2 | 0 / 0 / 2 | none: every option is Tier 3 | High |
| `WP-IFCAP-PRC5` | 1 | 1 / 0 / 0 | its own group, `src/prc5.rs` | Medium |
| `WP-IFCAP-PRC2` | 1 | 0 / 0 / 1 | none: every option is Tier 3 | High |
| `WP-IFCAP-PRCR` | 1 | 0 / 1 / 0 | its own group, `src/prcr.rs` | Medium |

The reference family keeps the module name the crate was built with. Renaming it would move the crate's public surface without changing a single behaviour. Each of the other fifteen families takes a group named after its family key. A family gets that group only when its first option is ported. A family group holds ported options and nothing shared.

Coexistence follows the option's class. The class populations are the three tier rows: 71 options are Tier 1, 218 are Tier 2 and 330 are Tier 3.

| Option class | Population | What runs in M | What runs in Rust | When the Rust side becomes authoritative |
|-------------------------|-------------------------|---------------------------|-----------------------|----------------------------|
| Tier 1, read-only screen dialogue | 71 | the option's routine, unmodified, for every live session | a read-only port over an immutable store, for the recorded cases | when that option's parity evidence is accepted |
| Tier 2, template, date prompt, queue or screen | 218 | the option and the facility it needs, unmodified | nothing yet: no Tier 2 option is ported, because each needs a facility Rust lacks | not before that facility exists in Rust and the evidence is accepted |
| Tier 3, write path, a remote procedure call (RPC) to another system, an HL7 health-data message or a background job | 330 | the option, unmodified, permanently | nothing, and nothing planned | never in this plan: the port has no write path |

The transcript belongs to the side it was recorded from, and M owns every live transcript. Rust owns a ported case's transcript, and only for comparison. So M owns the Tier 2 and Tier 3 transcripts, and its Tier 1 output is never a specification.

Seven behaviours are needed by more than one family, and each has exactly one owner. A second copy is not a refactor. It is a second answer to the same question, and the two answers disagree at the first recording that exercises the difference.

| Behaviour | Single owner | What a second copy would break | Confidence |
|---------------------------------|----------------------------|--------------------------------|-----------------------------------|
| The session: the screen position, the form feed, the transcript cut | the session model | two notions of the screen position produce two transcripts for one input | High |
| The data: an immutable store read through two doors | the store | a second reader settles a malformed node differently, so one session succeeds where another fails | High |
| The evidence: the only reader of a capture or corpus file | the capture and corpus reader | a second reader would pass a recording the first rejects | High |
| The corpus world and the case model | the corpus model and gate | two world builders produce two corpora from one seed, so a case identifier stops meaning one input | High |
| The report | the harness and report writer | a second writer appends a second report or overwrites the first | High |
| The public surface | the crate root | a copy of a shared type makes two store types the compiler refuses to unify | High |
| The one Rust-only interface | the loopback bridge | a second server binds a second port, and the two disagree about replay mode | High |

Later families need facilities the crate does not have. Each is a data-driven interpreter in M. The decision is the same for every one of them. The facility is served in M, and the option that needs it stays on the M side. No port attempts the facility until a decision is taken to build it.

| Facility | Where IFCAP calls it | Reach over the IFCAP routines | What the target does | Confidence |
|-------------------------|------------------------|---------------------------|--------------------------|--------------------------|
| FileMan print templates | the Due-In and Emergency Stock reports | 77 routine files, 107 occurrences | served in M; an option that enters the template engine is not ported | High |
| FileMan sort templates | the same two reports, which set a sort beside the print | the same 77 routine files | served in M with the print template, and never separately | High |
| Kernel date prompts | the stock status report's month and year prompt | 477 routine files, 878 occurrences, 145 direct | served in M; a date prompt in Rust would be a partial re-implementation | High |
| TaskMan queueing | the queued stock status report and its re-entry | 222 routine files, 305 occurrences | stays in M permanently | High |
| List Manager | a list screen an IFCAP routine paints | 54 routine files, 174 occurrences | served in M; a list screen option is not ported | High |
| ScreenMan | a form over a purchasing file | 7 routine files, 56 occurrences | served in M, and the forms that edit a file stay in M as write paths too | High |
| The device open | the queued report and the ported display's own device open | 227 routine files, 604 occurrences | already answered for the ported case as a fixed rule; every other use stays in M | High |

What stays in M is a short and closed list.

- Every write path. The port holds an immutable store. A write would need a mutable store, an audit of what was written, and a rollback that does not exist.
- Every remote procedure entry point: the four registry entries the slice implements sit outside the ported option's exercised closure.
- Every HL7 interface. Ten call sites in nine routines generate messages, five routines assemble segments, and eight extract fields.
- Every queued entry point. A queued entry needs the scheduler that queued it, and there is no Rust scheduler.
- Every list screen and every form: the session model does not carry their state, and the forms are write paths too.
- Every Tier 3 option outright: 330 options, 551 routines and 46,034 distinct lines of M.
- The data. FileMan globals stay where they are, and the port reads an export and writes nothing.
- The original of every ported option. M keeps the routine and keeps running it, and the port adds a comparison rather than a replacement.

A ported option's authoritative Rust path is a claim about read-only behaviour for recorded inputs. Nothing in this design makes the Rust side the only implementation of anything, and no routine is deleted.

Two limits belong with this picture. No Tier 2 or Tier 3 option is ported, so every statement here about porting one rests on the design and carries Low confidence. Every statement about a facility version other than the one pinned image is design intent. It carries Low or Medium confidence, because no second facility version has been measured. So the share of differences in each class is unknown, and no figure here states one.

## High-level design

Every component has one responsibility and at least one prohibition, and the prohibitions are what keep a second answer from appearing. A caller outside the crate names only the public surface, and a module inside it calls an owner rather than wrapping one. A component that does not exist is added to one of the owners or to none.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
  # page-fit layout: keeps labels above the 8 pt print floor and connectors clear of the boxes
  flowchart: { padding: 2, nodeSpacing: 10, rankSpacing: 15, subGraphTitleMargin: { top: 0, bottom: 16 }, useMaxWidth: false }
---
flowchart LR
    subgraph entry["Entry (M and Rust)"]
        U["User at a<br/>VistA menu<br/>(both)"]
        B["Browser<br/>(Rust)"]
    end
    subgraph rust["Rust common<br/>application (Rust)"]
        APP["Common<br/>application<br/>code base<br/>(Rust)"]
        FAM["Ported<br/>option<br/>groups (Rust)"]
        CONF["Facility<br/>configuration<br/>(new)"]
        DIFF["Difference<br/>register (new)"]
        CUT["Cut-over<br/>control (new)"]
        CAT["Common<br/>catalog<br/>entry (new)"]
        GUARD["Process<br/>step guards<br/>(new)"]
        SPLIT["Split-purchase<br/>flag (new)"]
        INV["Inventory<br/>status<br/>record (new)"]
        ROLL["Facility<br/>rollout plan<br/>(new)"]
        MIC["Module<br/>interface<br/>contracts<br/>(new)"]
    end
    subgraph rt["Shared<br/>runtime (Rust)"]
        STORE["Store<br/>(Rust)"]
        SESS["Session<br/>model (Rust)"]
        EVID["Capture and<br/>corpus<br/>reader (Rust)"]
        HARN["Harness and<br/>report writer<br/>(Rust)"]
        BRIDGE["Loopback<br/>bridge (Rust)"]
    end
    subgraph mside["Remaining M<br/>(M)"]
        MREM["Menu options,<br/>routines and<br/>closures (M)"]
    end
    subgraph data["Data (M)"]
        GLOB["FileMan<br/>globals (M)"]
    end
    subgraph iface["Interfaces<br/>(M)"]
        RPC["RPC Broker<br/>(M)"]
        HL7["HL7 (M)"]
        VL["VistALink<br/>(M)"]
        WS["Web<br/>services (M)"]
        TASK["TaskMan<br/>entry points<br/>(M)"]
    end
    U --> FAM
    U --> MREM
    B --> BRIDGE
    BRIDGE --> FAM
    APP --> FAM
    FAM --> STORE
    FAM --> SESS
    FAM --> CONF
    FAM --> CAT
    FAM --> GUARD
    FAM --> SPLIT
    FAM --> INV
    MIC --> FAM
    DIFF --> CONF
    CUT --> FAM
    ROLL --> CUT
    STORE --> GLOB
    EVID --> HARN
    MREM --> GLOB
    MREM --> RPC
    MREM --> HL7
    MREM --> VL
    MREM --> WS
    MREM --> TASK
    %% layout-only links: they force a compact rank order and draw no relation
    U ~~~ B
    RPC ~~~ HL7
    HL7 ~~~ VL
    WS ~~~ TASK
    CUT ~~~ MREM
    BRIDGE ~~~ SESS
    BRIDGE ~~~ HARN
    classDef mNode stroke:#E69F00,fill:#FFFFFF
    classDef rustNode stroke:#0072B2,fill:#FFFFFF
    classDef newComp stroke:#0072B2,fill:#FFFFFF,stroke-dasharray: 6 4
    class U,MREM,GLOB,RPC,HL7,VL,WS,TASK mNode
    class B,APP,FAM,STORE,SESS,EVID,HARN,BRIDGE rustNode
    class CONF,DIFF,CUT,CAT,GUARD,SPLIT,INV,ROLL,MIC newComp
```

*Twenty-five parts: the remaining M routines, every M interface and all the data stay in M. The Rust common application brings its ported option groups, the shared runtime and nine new components. Flowchart, Mermaid.*

| Name | What it is | What it does | M or Rust side | Phase |
|------------------------------|-------------------------------|----------------------------|---------------|------------------------|
| User at a VistA menu | a person signed in to a VistA session | chooses a menu option | both | exists today |
| Browser | a page that reaches the bridge | drives a ported option from a browser | Rust | exists today |
| Common application code base | the Rust code every facility runs | holds one module group per ported family | Rust | exists today for one option |
| Ported option groups | one module per work-package family | reproduce a ported option's read-only behaviour | Rust | exists today for OPTION 1901 |
| Facility configuration | the settings a facility's local needs become | removes the need for a per-facility fork | Rust | designed; no wave yet |
| Difference register | the record of each facility difference and its class | gives every difference exactly one handling | Rust | designed; no wave yet |
| Cut-over control | each facility's state and its rollback path | enables the ported option code for that facility, and keeps its way back | Rust | designed; no wave yet |
| Common catalog entry | coded or selected values for new item, vendor and order entries | replaces free text on new records | Rust | designed; no wave yet |
| Process step guards | the funds check, the approval thresholds and the receipt reconciliation | keeps the order steps in the right order | Rust | designed; no wave yet |
| Split-purchase flag | a test for repeated small purchases of one item | raises a review flag under a card threshold | Rust | designed; no wave yet |
| Inventory status record | a read-only, common status record per facility | lets a facility publish the status regional views would read | Rust | designed; no wave yet |
| Facility rollout plan | the five facility groups, each with a pilot and a reference site (FBR-06, FBR-07) | sequences wide rollout after a pilot per group | Rust | designed; no wave yet |
| Module interface contracts | the published contracts modules exchange data through | lets a module be modernised without changing its neighbours | Rust | designed; no wave yet |
| Store | the immutable data the ported code reads | supplies the records a session reads | Rust | exists today |
| Session model | the writes, the screen position and the transcript cut | produces the transcript a case is judged on | Rust | exists today |
| Capture and corpus reader | the only reader of a recorded case | fails closed rather than returning a pass | Rust | exists today |
| Harness and report writer | the parity check and the single report | compares a case and writes its verdict | Rust | exists today |
| Loopback bridge | the crate's only server | serves the page, the status and the session routes | Rust | exists today |
| Menu options, routines and closures | every option, routine and closure no port reaches | keeps serving every live session | M | exists today |
| FileMan globals | the stored records | hold the data no migration moves | M | exists today |
| RPC Broker | the inbound remote procedure surface | serves the four IFCAP registry entries | M | exists today |
| HL7 | the outbound message path | generates, assembles and parses messages | M | exists today |
| VistALink | the second inbound message surface | resolves a message name in the same registry | M | exists today |
| Web services | the outbound service registries | reaches services outside VistA | M | exists today |
| TaskMan entry points | the queued entry points | run work the scheduler queued | M | exists today |

Ten of these parts are enforcing components. Seven of them carry their rating in the component table of the high-level design. The other three are rated here. The common application code base carries Medium confidence, the inventory status record Low and the facility rollout plan Low.

Cut-over control has one dependency: it enables the ported option's code. Each picture draws that same dependency from the component it shows. This one draws it to the option groups. The one-option picture draws it to the code base, and the component picture draws it to the ported workflow.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart LR
    LIB["Crate root<br/>(Rust)"]
    INQ["Ported<br/>workflow<br/>(Rust)"]
    SESS["Session<br/>model<br/>(Rust)"]
    STORE["Store<br/>(Rust)"]
    GOLD["Capture<br/>and corpus<br/>reader<br/>(Rust)"]
    CORP["Corpus<br/>model and<br/>gate<br/>(Rust)"]
    BRIDGE["Loopback<br/>bridge<br/>(Rust)"]
    HARN["Harness<br/>and report<br/>writer<br/>(Rust)"]
    CONF["Facility<br/>configuration<br/>(new)"]
    DIFF["Difference<br/>register<br/>(new)"]
    CUT["Cut-over<br/>control<br/>(new)"]
    MIC["Module<br/>interface<br/>contracts<br/>(new)"]
    CAT["Common<br/>catalog<br/>entry (new)"]
    GUARD["Process<br/>step guards<br/>(new)"]
    SPLIT["Split-<br/>purchase<br/>flag (new)"]
    LIB --> INQ
    LIB --> SESS
    LIB --> STORE
    LIB --> BRIDGE
    INQ --> SESS
    INQ --> STORE
    INQ --> CONF
    INQ --> CAT
    INQ --> GUARD
    INQ --> SPLIT
    HARN --> GOLD
    HARN --> INQ
    CORP --> INQ
    GOLD --> STORE
    BRIDGE --> INQ
    DIFF --> CONF
    CUT --> INQ
    MIC --> INQ
    %% layout-only: they draw no relation
    CORP ~~~ GOLD
    CAT ~~~ STORE
    classDef rustNode stroke:#0072B2,fill:#FFFFFF
    classDef newComp stroke:#0072B2,fill:#FFFFFF,stroke-dasharray: 6 4
    class LIB,INQ,SESS,STORE,GOLD,CORP,BRIDGE,HARN rustNode
    class CONF,DIFF,CUT,MIC,CAT,GUARD,SPLIT newComp
```

*Fifteen components and one owner each: eight exist in the crate today, and seven are the new runtime components the future-state rules need. Flowchart, Mermaid.*

| Name | What it is | What it does | M or Rust side | Phase |
|------------------------------|------------------------------|-----------------------------|---------------|------------------------|
| Crate root | the module list and the public surface | declares the modules and re-exports what a caller may name | Rust | exists today |
| Ported workflow | the one inquiry operation and its contracts | runs a ported option's session in the original's order | Rust | exists today |
| Session model | the principal device of one session | tracks the screen position and cuts the transcript at the last prompt | Rust | exists today |
| Store | the immutable ZWR store | supplies the data through two doors only | Rust | exists today |
| Capture and corpus reader | the only reader of a recorded case or corpus file | returns a non-pass state rather than a pass when a check fails | Rust | exists today |
| Corpus model and gate | the deterministic corpus and its offline check | proves the committed cases reproducible | Rust | exists today |
| Loopback bridge | the crate's only server | serves the page, the status and the session routes | Rust | exists today |
| Harness and report writer | the parity check and the only writer of the report | compares a case and writes its verdict | Rust | exists today |
| Facility configuration | the per-facility settings | carries a local need without a code fork | Rust | designed; no wave yet |
| Difference register | the per-difference record and its class | gives each facility difference exactly one outcome | Rust | designed; no wave yet |
| Cut-over control | each facility's state and rollback path | enables the ported option code for that facility, and holds its way back | Rust | designed; no wave yet |
| Module interface contracts | the contracts modules exchange data through | keeps a change inside one module | Rust | designed; no wave yet |
| Common catalog entry | coded or selected values for new entries | replaces free text on new records | Rust | designed; no wave yet |
| Process step guards | funds check, approval thresholds, receipt reconciliation | keeps the order steps in the right order | Rust | designed; no wave yet |
| Split-purchase flag | a test for repeated small purchases | raises a review flag under a card threshold | Rust | designed; no wave yet |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
sequenceDiagram
%%{init: {"themeCSS": "rect.actor[name=\"MO\"], line.actor-line[name=\"MO\"] { stroke: #E69F00; }"}}%%
    participant MO as Menu option<br/>(M)
    participant BR as Loopback<br/>bridge (Rust)
    participant WF as Ported<br/>workflow (Rust)
    participant HA as Harness and<br/>report writer (Rust)
    Note over MO: the option record,<br/>read at design time<br/>to derive the contract
    BR->>WF: the browser's<br/>session request<br/>on the page route
    WF-->>BR: the transcript, cut<br/>at the last prompt,<br/>and the return value
    HA->>WF: run the same<br/>option over<br/>the same store
    WF-->>HA: the transcript and<br/>the return value
    Note over HA: load the recording,<br/>compare the two<br/>transcripts byte<br/>for byte, write<br/>the verdict
```

*One served call and one proved call. The browser reaches the ported workflow through the bridge's page route. The harness runs the same option over the same store and compares the two transcripts. The option record is read once at design time, so the menu option itself calls nothing. Sequence diagram, Mermaid.*

| Participant | What it is | What it does | M or Rust side | Phase |
|---------------------------------|------------------------|-------------------------------|------------------|----------------------|
| Menu option | the entry the user picks | its record is read once at design time to derive the contract; the browser is the run-time caller on the bridge's page route | M | exists today |
| Loopback bridge | the crate's only server | answers the session route on the loopback address | Rust | exists today |
| Ported workflow | the ported option's own code | runs the option's tags in the original's order | Rust | exists today |
| Harness and report writer | the parity check | loads the recording through the one reader, compares the two transcripts and writes the one report | Rust | exists today |

An option is entered as a record and run as a session, on the same path for every ported option. The caller enters through the public surface with the ordered answers to the option's prompts and a borrowed store. The session opens under the fixed identity, which no caller can set. The workflow runs the original's tags in the original's order. A branch no case exercises ends the session after the last prompt written. The harness then loads the recorded case, runs the same option over the same store and compares.

Parity is a claim about four things and nothing else. Anything outside them is not parity, such as an internal data structure, a routine's line count or a log line. A case that differs there is not a mismatch.

| Element | What is compared | Confidence |
|-------------------------------------|---------------------------------------------|----------------------------------------------|
| The transcript | the bytes the original wrote, with no echo of input, compared exactly and cut at the last prompt | High |
| The return value | the entry point's return value, which is absent for the ported option because the routine quits without one | High |
| The identity the session ran under | the recorded context against the fixed context, key by key, with every key present and no other | High |
| The store | unchanged, because the harness clones the store before the session and compares it after | High |

What a verdict can be is fixed, and the vocabulary has five values. MATCH is a case whose recorded transcript equals the Rust transcript byte for byte. MISMATCH is any other comparison, reported with its first differing line. BOUNDARY is a boundary-class case, outside the equivalence the port claims. QUARANTINED is a case whose recording was set aside when it was made. NOT COMPARED is a case with no usable recording, and it is never a pass.

The design deliberately excludes several things, and each is a decision rather than an absence of code.

- No second crate and no workspace. A second port adds a module rather than a second architecture.
- No external dependency, so the build stays offline and the dependency table stays empty.
- No asynchronous runtime and no network service beyond the loopback bridge, which refuses any host that is not a loopback address.
- No foreign function interface: the crate forbids unsafe code outright.
- No caller-supplied identity, and no recorded value that overrides a fixed one.
- No interpreter and no parser for M. A branch whose operand depends on run-time state is not implemented.
- No conversion of a hard feature. Every indirection, execute and lock site on the call tree stays flagged as requiring a run-time shim.
- No write path and no data migration. The store is borrowed and immutable.
- No branch that no case exercises. The design says where such a branch ends the session rather than what it would have written.

The seven new runtime components each trace to one or more future-state rules, and each carries the confidence its support deserves.

| Component | Rule | What the design commits it to | Confidence |
|---------------------------------------|-------------------|---------------------------------|-------------------------------------|
| Facility configuration | FBR-01, FBR-04 | every legitimate local difference becomes a value, and no facility gets a code branch | Medium |
| Difference register | FBR-04 | each difference takes exactly one class and one handling, and the register is the record | Low |
| Cut-over control | FBR-02, FBR-05 | one facility moves at a time, only on parity, and keeps a way back | Medium |
| Module interface contracts | FBR-11 | modules exchange data only through published contracts | Medium |
| Common catalog entry | FBR-08 | new item, vendor and order entries take coded or selected values; existing free text is untouched | Low |
| Process step guards | FBR-09 | no order without a confirmed funds check, approval by dollar threshold, and receipt reconciled against the expected delivery | Low |
| Split-purchase flag | FBR-10 | repeated small purchases of one item under a card threshold are flagged for review | Low |

Five further parts are not drawn on the component diagram. The source contract is documentation rather than code. Facility version ingest (FBR-03) and facility parity proof (FBR-05) are steps of the onboarding sequence that opened this section. Drawing them again would show the same thing twice. The facility rollout plan and the inventory status record appear on the whole-target diagram instead.

Three components rest on customer statements rather than on anything measured. They are the common catalog entry and the split-purchase flag from the table above, and the inventory status record the whole-target diagram draws. The statements behind them are free-text item and vendor descriptions, purchases made with cards outside the system, and inventory that is visible only locally. All three come from VA supply chain stakeholder input, and all three are stated by the customer and not verified.

## Target integration architecture

Nine interfaces touch migrated code, and seven of them stay exactly where they are. Each interface has one named serving side at every phase, so a reader can always say who answers. Today's interfaces are kept as they are, and defined module interfaces are added between modules as each module is modernised.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart LR
    CLIENT["RPC client<br/>(M)"]
    HL7P["Message<br/>partner (M)"]
    VLINK["VistALink<br/>client (M)"]
    WSVC["Web<br/>service (M)"]
    SCHED["Task<br/>scheduler (M)"]
    BROWSER["Browser<br/>(Rust)"]
    RPC["RPC Broker<br/>(M)"]
    HL7N["HL7 links and<br/>registries (M)"]
    VLR["VistALink<br/>registries (M)"]
    WSR["Web service<br/>client and<br/>registries (M)"]
    TM["Queued entry<br/>points (M)"]
    BRIDGE["Loopback<br/>bridge (Rust)"]
    PORTG["Ported option<br/>group (Rust)"]
    MOD["Module<br/>interface<br/>contracts<br/>(Rust, new)"]
    RUNTIME["Shared<br/>runtime (Rust)"]
    CLIENT -->|"inbound<br/>procedure"| RPC
    HL7P <-->|"messages<br/>out<br/>and in"| HL7N
    VLINK -->|"inbound<br/>message"| VLR
    WSR -->|"outbound<br/>service"| WSVC
    SCHED -->|"queued<br/>entry<br/>point"| TM
    BRIDGE --> PORTG
    PORTG <-->|"module<br/>contract"| MOD
    MOD <--> RUNTIME
    BRIDGE <-->|"page,<br/>status,<br/>session<br/>routes"| BROWSER
    classDef mNode stroke:#E69F00,fill:#FFFFFF
    classDef rustNode stroke:#0072B2,fill:#FFFFFF
    classDef newComp stroke:#0072B2,fill:#FFFFFF,stroke-dasharray: 6 4
    class CLIENT,HL7P,VLINK,WSVC,SCHED,RPC,HL7N,VLR,WSR,TM mNode
    class BROWSER,BRIDGE,PORTG,RUNTIME rustNode
    class MOD newComp
```

*Fifteen parts and seven labelled connections. Each of the seven interface types has one of its own, and five interface families stay on the M side. The Rust side carries only the bridge's routes and one new contract between modules. Flowchart, Mermaid.*

| Name | Type | Direction | Callers | Contract or message shape | Serving side now | Serving side in target | Phase of change |
|--------------------|---------------|---------------|-----------------|------------------|-------------|-------------|-----------------|
| Inbound remote procedure dispatch through the four IFCAP registry entries | remote procedure | inbound | the Broker's message handler; the four entries are `RMPR CHECK FUND CONTROL POINT`, `PRCHL LIST`, `PRCHL LIST X` and `PRCHL ITEM DET` | a registry entry's tag and routine, invoked with the client's parameters after an availability check, answered in the entry's return type | M | M | none |
| Message generation | message | outbound, queueing on a link | ten call sites in nine IFCAP routines | a protocol name, an array type, a format flag, a message pointer and an options array, answered in one to three pieces | M | M | none |
| Message and segment assembly | message | outbound, building the body | five IFCAP routines | a message state array and one segment component value per call | M | M | none |
| Field extraction from a message | message | inbound, reading a message handed to the routine | eight IFCAP routines | a message node and a field number, answered with the field's value | M | M | none |
| Application parameter registry | registry data | both | the message generator; IFCAP names two parameters, both recorded inactive | application name, facility name, message and segment selections, separators and encoding characters | M | M | none |
| Logical link registry | registry data | both | the message transmitter; IFCAP names seven links | the link a message travels on, with its transport type and a device type that implies direction | M | M | none |
| Message text store and message administration | registry data | both | the generator and the transmitter | the message tree both read and write, and one administered message with its header segment and status indexes | M | M | none |
| The bridge's page, stylesheet, script and status routes | web route | inbound | a browser, and the page's one status request on load | four static paths with their own content types, and a status body with four keys; any other target is a 404 | Rust | Rust | none |
| The bridge's three session routes | web route | inbound | the page's session selections | a JSON body holding the ordered input lines, answered with the transcript and the return value, or the error's status | Rust | Rust | ends on acceptance for the option |
| Outbound remote procedures through the Broker | remote procedure | outbound | no IFCAP routine | a client call to another system's procedure | M | M | none |
| The remote-application registry | registry data | inbound | no IFCAP routine | the applications a client may present, 42 entries | M | M | none |
| VistALink | message | inbound | no IFCAP routine | three message types, a listener configuration and a startup log | M | M | none |
| Web services | web service | outbound | no IFCAP routine | 22 services, 19 servers and 2 lookup keys | M | M | none |
| The inbound message processing driver | message | inbound | no IFCAP routine | the driver that receives and routes an inbound message | M | M | none |
| TaskMan entry points | entry point | inbound | the scheduler | entry points rather than boundaries, with no contract to preserve | M | M | none |
| The FBR-11 module interfaces | module contract | both | modules of the common application | to be published | Rust | Rust | designed; no wave yet |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
    subgraph target["Target"]
        G1["Menu option<br/>(M)"]
        G2["Ported<br/>module<br/>group (Rust)"]
        G3["Module<br/>interface<br/>contracts<br/>(Rust, new)"]
        G4["Another<br/>module<br/>group (Rust)"]
        G5["Store (Rust)"]
        G6["Remote<br/>procedure,<br/>message and<br/>queued entry<br/>points (M)"]
    end
    subgraph today["Today"]
        T1["Menu option<br/>(M)"]
        T2["Routine A<br/>(M)"]
        T3["Routine B<br/>(M)"]
        T4["FileMan global<br/>(M)"]
        T5["Remote<br/>procedure,<br/>message and<br/>queued entry<br/>points (M)"]
    end
    T1 --> T2
    T2 --> T3
    T3 --> T4
    T5 --> T2
    G1 --> G2
    G2 --> G3
    G3 --> G4
    G4 --> G5
    %% layout-only: they draw no relation
    T5 ~~~ G6
    classDef mNode stroke:#E69F00,fill:#FFFFFF
    classDef rustNode stroke:#0072B2,fill:#FFFFFF
    classDef newComp stroke:#0072B2,fill:#FFFFFF,stroke-dasharray: 6 4
    class T1,T2,T3,T4,T5,G1,G6 mNode
    class G2,G4,G5 rustNode
    class G3 newComp
```

*Eleven parts in two states. Today one routine calls another directly. In the target two modules meet at a published contract, and every existing interface stays in M. Flowchart, Mermaid.*

| Name | What it is | What it does | M or Rust side | Phase |
|----------------------------|------------------------------|----------------------------|----------------|--------------------------|
| Menu option, today | the entry the user picks | runs routine A | M | exists today |
| Routine A, today | the first routine in the path | calls routine B directly and reaches the interface entry points | M | exists today |
| Routine B, today | the second routine in the path | reads the FileMan global | M | exists today |
| FileMan global, today | the stored record | supplies the data | M | exists today |
| Remote procedure, message and queued entry points, today | remote procedures, messages and queued entry points | are served from inside routine A | M | exists today |
| Menu option, target | the entry the user picks | runs the ported module group | M | exists today |
| Ported module group | the ported option's code | reaches another module only through a contract | Rust | exists today for OPTION 1901 |
| Module interface contracts | the published contracts between the two modules | carries the data, and keeps each module's internals private | Rust | designed; no wave yet |
| Another module group | a second modernised module | reads the store the way the first one does | Rust | designed; no wave yet |
| Store | the immutable data | supplies the records | Rust | exists today |
| Remote procedure, message and queued entry points, target | remote procedures, messages and queued entry points | are still served by M, unchanged | M | exists today |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
    subgraph p1["Today"]
        direction LR
        A1["Seven M interfaces:<br/>served by M (M)"]
        A2["Bridge page and<br/>status routes:<br/>served by Rust (Rust)"]
        A3["Session routes on the Rust bridge:<br/>M's recording, the port's output,<br/>and a compare route with a match<br/>flag; M stays the source of truth<br/>(Rust)"]
    end
    subgraph p2["While an option<br/>coexists"]
        direction LR
        B1["Seven M interfaces:<br/>served by M (M)"]
        B2["Bridge page and<br/>status routes:<br/>served by Rust (Rust)"]
        B3["Session routes on the Rust bridge:<br/>M's recording and the port's output<br/>served beside each other, and M<br/>still the source of truth<br/>(Rust)"]
    end
    subgraph p3["After acceptance<br/>for that option"]
        direction LR
        C1["Seven M interfaces:<br/>served by M (M)"]
        C2["Bridge page and<br/>status routes:<br/>served by Rust (Rust)"]
        C3["Session routes on the Rust bridge:<br/>the port's output, now the source of<br/>truth for that option once its parity<br/>evidence is accepted<br/>(Rust)"]
    end
    A3 --> B3
    B3 --> C3
    classDef mNode stroke:#E69F00,fill:#FFFFFF
    classDef rustNode stroke:#0072B2,fill:#FFFFFF
    class A1,B1,C1 mNode
    class A2,A3,B2,B3,C2,C3 rustNode
```

*Nine phase-and-interface pairs. The seven M interfaces never change side, and the bridge's two route groups are Rust throughout. Only the session routes change, as the source of truth passes from M's recording to the port. Flowchart, Mermaid.*

| Name | What it is | What it does | M or Rust side | Phase |
|----------------------------|---------------------------|-----------------------------|----------------|----------------------------|
| Seven M interfaces: served by M, today | the remote procedure, message, link, registry and queued interfaces | serve every live session | M | exists today |
| Bridge page and status routes: served by Rust, today | four static paths and one status route | serve the page and report readiness | Rust | exists today |
| Session routes on the Rust bridge: M's recording, the port's output, and a compare route with a match flag; M stays the source of truth, today | three routes the bridge already serves | answer from M's recording, from the port, or with both compared under a match flag, with M still the source of truth | Rust | exists today |
| Seven M interfaces: served by M, coexisting | the same seven interfaces | serve every live session, unchanged | M | exists today |
| Bridge page and status routes: served by Rust, coexisting | the same five routes | serve the page and report readiness | Rust | exists today |
| Session routes on the Rust bridge: M's recording and the port's output served beside each other, and M still the source of truth, coexisting | the same three routes | put M's recording and the port's output beside each other, with M still the source of truth | Rust | exists today |
| Seven M interfaces: served by M, after acceptance | the same seven interfaces | serve every live session, unchanged | M | exists today |
| Bridge page and status routes: served by Rust, after acceptance | the same five routes | serve the page and report readiness | Rust | exists today |
| Session routes on the Rust bridge: the port's output, now the source of truth for that option once its parity evidence is accepted, after acceptance | the same three routes | keep carrying the port's transcript, which is now authoritative for that option | Rust | ends on acceptance for that option |

Of the sixteen interfaces, the first nine touch migrated code and the next five are deliberately not migrated. The fifteenth is a set of entry points rather than a boundary, and the sixteenth is the module contract the future-state rules add.

The map draws fifteen nodes, and each is listed once. They are the systems outside VistA that open the connections and the M system that answers them. The last is the Rust side that serves the one joint.

| Name | What it is | What it does | M or Rust side | Phase |
|--------------------------|--------------------------------|-----------------------------|----------------|-------------------------|
| RPC client | a client that calls a registered procedure | sends a request and receives the answer the entry shapes | M | exists today |
| Message partner | a system that exchanges messages | sends and receives messages over a logical link | M | exists today |
| VistALink client | a system reaching VistA through the VistALink message surface | presents a message name to the VistALink listener | M | exists today |
| Web service | the service outside VistA that the M client calls | receives the published call and answers it | M | exists today |
| Task scheduler | the scheduler that queues work | runs a queued entry point when its time comes | M | exists today |
| Browser | the page that reaches the bridge | drives a ported option | Rust | exists today |
| RPC Broker | the inbound remote procedure surface | dispatches a request to the registered tag and routine | M | exists today |
| HL7 links and registries | the message registries, links and the message store | carries a message out and hands an inbound message to the routine | M | exists today |
| VistALink registries | the message types, the listener configuration and the startup log | resolves a message name in the same registry the RPC surface uses | M | exists today |
| Web service client and registries | the web-service client package, with the service, server and lookup-key registries it resolves a call in | calls a service outside VistA and receives its answer | M | exists today |
| Queued entry points | the entry points the scheduler runs | run work in the background | M | exists today |
| Loopback bridge | the crate's only server | answers the page, the status and the session routes on the loopback address | Rust | exists today |
| Ported option group | the ported option's own code | produces the transcript the comparison uses | Rust | exists today for OPTION 1901 |
| Module interface contracts | the published contract between two modules | carries data between modules without a shared internal structure | Rust | designed; no wave yet |
| Shared runtime | the session model, the store and the evidence reader | supplies what every ported family needs | Rust | exists today |

Only one interface changes side: the bridge's session routes are served by both sides while M remains the source of truth.

Six further catalogue rows are accounted for inside the rows above rather than given a row of their own.

| Catalogue row | What it covers |
|------------------------------------|--------------------------------------------------|
| The permission check on the remote procedure dispatch | a control inside the dispatch's own contract, so it needs no boundary of its own |
| The four transport types of the logical link registry | what decides a link's transport driver |
| The device-type count of the logical link registry | what decides a link's direction |
| The transmission tag that drives a link | the driver recorded as the link's caller |
| The bridge's catch-all 404 | one obligation of the page and status routes rather than a route of its own |
| The application parameter file the message builder does not read | no row: no IFCAP caller is recorded for it, and an older path reads it instead of the builder the slice calls |

Seven obligations bind every interface, and each is a prohibition on a later change rather than a description.

- No interface lets a caller supply an identity. Every session runs under the fixed context, and a recording made under another identity is unusable rather than comparable.
- No interface gains a write path. The ported code reads an immutable store and writes nothing.
- No interface opens a FileMan global itself. The store's two loaders are the only doors to the data.
- No interface reads a recording except through the one evidence reader. It fails closed on a missing file, a missing digest list, a hash disagreement or two runs that disagree.
- The bridge stays loopback-only. A request must name a loopback host, and anything else is refused.
- No network service beyond the bridge is introduced, and no authentication and no transport security is added.
- The bridge's limits are part of its contract rather than tuning. A head, a body, a nesting depth and a transcript length are all answers a caller receives. A change to one changes what the interface promises.

The module interfaces of FBR-11 are design intent and carry Medium confidence. They extend obligations that already exist for the interfaces the ported option touches. They have no published contract yet, so the contract cell reads "to be published" rather than naming one.

Three things bound the migration without being interfaces, so they get no row either. They are every write path, every list screen and every form, and the original of each ported option. A port that reached one would need a subsystem the Rust side does not have.

## Current-to-future-state gap analysis

Every package in the inventory takes one verdict: retain, modify, add or retire. The package is the unit of the verdict, and the work-package family is the unit of the port. The two are not the same partition, because all eighteen families sit inside the one IFCAP package row. The full list is in [data/2-package-verdicts.csv](data/2-package-verdicts.csv): 207 rows, one per package plus the crate component row, and the chart groups them by role class.

![Only IFCAP changes among the 206 packages: 205 are retained and one is modified, and nothing is added or retired. Packages are grouped by role class because a chart of 206 packages would break the readability limit. The per-package verdicts are in data/2-package-verdicts.csv. Stacked bar, Vega-Lite.](charts/2-gap-verdicts-by-role.svg)

*Only IFCAP changes among the 206 packages: 205 are retained and one is modified, and nothing is added or retired. Packages are grouped by role class because a chart of 206 packages would break the readability limit. The per-package verdicts are in data/2-package-verdicts.csv. Stacked bar, Vega-Lite.*

| Role class | What it is | Retain | Modify | Add | Retire |
|------------------------------|------------------------|--------------------|--------------------|---------------|-------------------|
| unchanged | a package with no call edge to or from IFCAP in either direction | 153 | 0 | 0 | 0 |
| service | a package whose callers reach into IFCAP, or that IFCAP reaches | 20 | 0 | 0 | 0 |
| registry-only | a registry row with no package directory in this export | 29 | 0 | 0 | 0 |
| globals-only | a directory that holds exported globals and no routines | 2 | 0 | 0 | 0 |
| unregistered | a directory present on disk with no registry row | 1 | 0 | 0 | 0 |
| under-port | the package the port reaches, which is IFCAP | 0 | 1 | 0 | 0 |
| Total | every package in the inventory | 205 | 1 | 0 | 0 |

Chart data and spec: [charts/2-gap-verdicts-by-role.vl.json](charts/2-gap-verdicts-by-role.vl.json)

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
    FOUND["A facility<br/>difference<br/>is found (both)"]
    REG["Difference<br/>register<br/>(Rust, new)"]
    C1["The same job<br/>done another<br/>way (Rust, new)"]
    C2["A legitimate<br/>local need<br/>(Rust, new)"]
    C3["A defect<br/>(Rust, new)"]
    C4["Obsolete<br/>(both, new)"]
    H1["Map it to the<br/>common behaviour<br/>(Rust, new)"]
    H2["Make it a<br/>configuration<br/>option (Rust, new)"]
    H3["Fix it in the<br/>common<br/>application<br/>(Rust, new)"]
    H4["Retire it with<br/>the facility's<br/>sign-off (both, new)"]
    FOUND --> REG
    REG --> C1
    REG --> C2
    REG --> C3
    REG --> C4
    C1 --> H1
    C2 --> H2
    C3 --> H3
    C4 --> H4
    classDef newComp stroke:#0072B2,fill:#FFFFFF,stroke-dasharray: 6 4
    classDef bothNode stroke:#333333,fill:#FFFFFF
    classDef bothNew stroke:#333333,fill:#FFFFFF,stroke-dasharray: 6 4
    class FOUND bothNode
    class C4,H4 bothNew
    class REG,C1,C2,C3,H1,H2,H3 newComp
```

*Four classes and one outcome each: every facility difference lands in exactly one class, and each class has exactly one handling. Flowchart, Mermaid.*

| Name | What it is | What it does | M or Rust side | Phase |
|-------------------------------|-------------------------|-------------------------------|----------------|-------------------------|
| A facility difference is found | one place a facility's version departs from the common baseline | starts the classification | both | designed; no wave yet |
| Difference register | the record of each difference and its single class | gives every difference exactly one outcome | Rust | designed; no wave yet |
| The same job done another way | a difference that is a mapping question, not a behaviour question | is mapped to the common behaviour | Rust | designed; no wave yet |
| A legitimate local need | a difference the facility is entitled to have | becomes a configuration option | Rust | designed; no wave yet |
| A defect | a difference that is wrong | is fixed once in the common application, for every facility | Rust | designed; no wave yet |
| Obsolete | a difference nobody needs any more | is retired with the facility's sign-off | both | designed; no wave yet |
| Map it to the common behaviour | the handling for the first class | keeps one behaviour for every facility | Rust | designed; no wave yet |
| Make it a configuration option | the handling for the second class | keeps the local need without a code fork | Rust | designed; no wave yet |
| Fix it in the common application | the handling for the third class | removes the defect once rather than per facility | Rust | designed; no wave yet |
| Retire it with the facility's sign-off | the handling for the fourth class | removes dead behaviour only with the facility's agreement | both | designed; no wave yet |

Every statement here about a facility difference is design intent, carrying Low or Medium confidence. No facility version other than the pinned image has been measured, so the share of differences in each class is unknown.

Retain means the package's routines, its data and its registry row are unchanged. Modify means some of its behaviour is reproduced in Rust, and the port becomes the comparison partner for the cases its evidence covers. The M code keeps running. Add means a package the export does not hold is created. Retire means the package is removed from the target.

Two measured facts decide a package row. A package with no directory, or a directory with no routines, holds no code to port, so it can only be retained. A call edge to or from IFCAP makes the package a service the ported option keeps depending on. With no edge, no ported option reaches it. The classified options are IFCAP's, so no other package's behaviour is reproduced.

Inside IFCAP the split is stark: of the 619 classified options, 617 are retained and 2 are modified. The two are OPTION 1901 `PRCH DISPLAY PO`, entered at `EN3^PRCHRPT`, and OPTION 10270 `PRCH DISPLAY DELIVERY ORDER`. OPTION 1901 is ported, and it is the only option whose Rust side exists. OPTION 10270 is not started, because the cross-reference its variant selects is absent from the export. Both enter the same routine and differ in one recorded action, so the gate on the second leaves the first untouched.

The retained 617 split three ways. 218 are retained because a facility they need is missing from Rust. 330 are retained because the port has no write path. The remaining 69 are retained because no recorded case exercises them. An option enters the build only where its entry point resolves and a case exercises it.

Four findings sit in code the port already owns, and each takes a verdict from the same four words.

| Finding | Severity | What it is | Verdict | Confidence |
|---------------------|----------------------|--------------------------|-------------------------------|----------------------------|
| `SEC-06` | medium | the display authorises nobody in M, and the port reproduces that faithfully | modify: a checked principal at the boundary that creates a session, with the session still running under the fixed context | Medium |
| `SEC-11` | medium | a capture and its digest file edited together pass every check, so the trust root has to sit outside the capture folder | modify: hold the digests in a constant the test suite owns, and refuse a set whose digests disagree | Medium |
| `SEC-12` | low | an absent node reads as an empty string, which the parity cases depend on | modify: a completeness check ahead of the session, with the per-node behaviour unchanged | Medium |
| `SEC-13` | low | the bridge is bound to a literal loopback address and refuses a foreign host and a foreign origin | retain: keep the bind and keep both refusals under test | High |

Three verdicts are modify and one is retain. `SEC-13` keeps behaviour already present and already tested. The other three need code that does not exist. They are an authorisation guard, a trust root outside the capture folder, and a completeness check ahead of the session.

The gap is narrow in one direction and wide in another. The target removes no package, routine, global or data set. What it needs and does not have is a Rust facility for the five M facilities in the seven rows listed earlier. The device open among them is already answered for the ported case. It also needs a module group per ported family, the three migrated-code changes above and a recording of the second display option. What stays as it is: the data, the hosting, 205 of the 206 package rows and 617 of IFCAP's 619 options. So do the dependency table and every existing test and verdict.

Four capabilities sit beyond this design. Each is named once here, tied to the rule that would need it, and described no further.

| Follow-on | The rule that depends on it | Why it stays outside | Confidence |
|-----------------------------------|---------------------------|---------------------------------|---------------------------------|
| Data migration, which converts existing free-text records and any store | FBR-08 | converting records changes data rather than reproducing behaviour, and new records already take catalog values | High |
| Infrastructure and hosting moves | FBR-01 | the design runs the common application where the customer hosts it, and moves no host, service or platform | High |
| National data reconciliation across facilities | FBR-12 | it would need the data of more than the one station this export holds, or a data move the design excludes | High |
| Building the regional and national views, including aggregating inventory data across facilities | FBR-12 | it is new business logic rather than a reproduction of behaviour that already exists; the common record is in scope and the views are not | High |

## Evidence appendix

**Terms**

| Term | Plain-English meaning |
|------------------------------------------------------|--------------------------------------------------------------------------|
| VistA | The VA's health information system: about 39,621 routine files and 4,192,997 lines of M code in this copy |
| IFCAP | The VistA package for purchasing and funds control: purchase requests, orders, receiving and control-point accounting |
| GIP | Generic Inventory Package: the part of IFCAP that tracks stock held at inventory points |
| M (MUMPS) | The programming language and database VistA is written in |
| FileMan | VistA's database manager, which defines files and fields and the screens that edit them |
| Global | A stored M data structure; VistA's records live in globals |
| Routine | One file of M code; VistA's unit of program code |
| Menu option | An entry on a VistA menu that runs a routine; the unit the port moves one at a time |
| Golden capture | A byte-exact recording of what the VistA original printed for one input; the expected output the Rust version must reproduce |
| Corpus | The fixed set of 231 recorded cases the ported option is compared against |
| Parity | The Rust version prints exactly what the recording holds, case by case, after the documented normalisation |
| MATCH | Verdict: the Rust output equals the recording byte for byte |
| BOUNDARY | Verdict for a boundary-class case: outside the equivalence the port claims; its recording is kept for a later round and it never counts as a match |
| QUARANTINED | Verdict for a case whose recording was set aside when it was made, because the original paged its output; no comparison is made |
| NOT COMPARED | Verdict for a case with no usable recording; never a pass |
| MISMATCH | Verdict: the Rust output differs from the recording |
| Thin slice | The one VistA option already ported to Rust and compared: the read-only purchase-order inquiry |
| Rust | The memory-safe programming language of the common application |
| Bridge | The local loopback web connection that joins the M side and the Rust side |
| Coexistence | The period when an option or facility is served by M while the Rust version is compared beside it |
| Cut-over | The recorded decision that moves an option or a facility from M to Rust |
| Rollback | The return of an option or a facility to M inside its review window |
| Tier (T1, T2, T3) | Effort class of an option, set by the hardest feature on the path it runs: T1 is read-only screen dialogue; T2 adds FileMan print or sort templates, date prompts, queued jobs or full-screen forms; T3 writes data or drives an RPC, an HL7 interface or a background job |
| Work package | One family of options ported, proved and accepted together; 18 in all |
| Facility configuration | The settings that express a facility's legitimate local needs in the common application |
| Module group | The Rust source file that holds one work-package family's ported options |
| Shared runtime | The pieces whose behaviour more than one family needs, each with exactly one owner |
| Work-package family | The partition of the 619 classified options by entry-routine namespace; 18 families in all |
| Option class | The tier an option takes, set by the highest-tier feature in its exercised closure |
| ZWR export | A plain-text export of a set of globals, which the store reads and never writes |
| Remote procedure | A procedure registered under a name, called remotely and answered through the Broker |
| HL7 | The messaging standard VistA uses to send and receive messages on a logical link |
| VistALink | A second inbound message surface whose dispatch resolves a name in the same registry |
| TaskMan | The VistA scheduler that queues and runs work at a chosen time |
| List Manager | The VistA list-screen subsystem, which paints a paged list with a protocol menu |
| ScreenMan | The VistA form subsystem, which reads a form definition and commits an edit |
| Difference class | One of the four classes every facility difference takes: same job another way, legitimate local need, defect, or obsolete |
| Pinned image | A fixed, versioned copy of a VistA system used for every recording |
| Normalisation | The documented rules applied to output before comparison; for the five golden captures there are none |

**Citations**

All paths are relative to the repository root.

Executive summary

- `blueprint/plan/04-current-to-future-gap-analysis.md:321-331` — 205 packages retained, one modified, none added and none retired.
- `blueprint/plan/04-current-to-future-gap-analysis.md:337-357` — 617 of the 619 classified options retained and 2 modified.
- `blueprint/plan/03-target-integration-architecture.md:87-101` — the nine interfaces that touch migrated code, of which seven stay served by M.
- `rust/ifcap-po-inquiry/REPORT.md:2081-2114` and `:2139-2146` — the five capture verdicts and the corpus of 231 cases in classes of 200, 13, 13 and 5. They also hold the in-scope line `MATCHED 213 OF 213`.
- `rust/ifcap-po-inquiry/REPORT.md:2394-2396` — the 13 BOUNDARY cases and 5 crash-recovery cases counted apart from the in-scope line.
- `rust/ifcap-po-inquiry/REPORT.md:2687` — the scope statement naming `worldvista/vehu:202609` as the image the recording was made on.

Target-state architecture

- `blueprint/plan/01-target-state-architecture.md:71-107` — the placement rules, the eighteen-family table, the sixteen families with a module group and the two without one.
- `blueprint/plan/01-target-state-architecture.md:109-112` — what a module group never holds.
- `blueprint/plan/01-target-state-architecture.md:145-159` — the seven shared owners and what a second copy would break.
- `blueprint/plan/01-target-state-architecture.md:163-175` — the five facilities the crate lacks, set out in seven rows, with the call site and the reach of each.
- `blueprint/plan/01-target-state-architecture.md:179-194` — the closed list of what stays in M.
- `blueprint/plan/01-target-state-architecture.md:114-133` — coexistence per option class and the rule that decides which side answers.
- `blueprint/tools/plan/work.csv:621-639` — the eighteen family rows and the population row: 619 options, 787 closure routines, 66,894 lines of M.
- `blueprint/tools/plan/tiers.csv:621-623` and `:636` — the three class populations, 71 / 218 / 330, and the population total.
- `blueprint/understand/data/packages.csv:77`, `:242`, `:243` and `:246` — IFCAP's registry row at 1,640 routines and 118,645 lines, and the repository totals. The same file lists the 177 package directories on disk.

High-level design

- `blueprint/plan/02-high-level-design.md:74-84` — the nine-row component table, of which eight are code and tests and the ninth is the source contract.
- `blueprint/plan/02-high-level-design.md:93-203` — the three entry traces and the six links they share.
- `blueprint/plan/02-high-level-design.md:162-190` — the parity definition, the four compared elements and the verdict vocabulary.
- `blueprint/plan/02-high-level-design.md:204-218` — the nine deliberate exclusions.
- `blueprint/plan/02-high-level-design.md:192-196` — the recorded instance: five captures pass and the in-scope line reads 213 of 213.
- `rust/ifcap-po-inquiry/REPORT.md:2081-2114` and `:2141-2146` — the five capture verdicts, the class counts 200 / 13 / 13 / 5 and the in-scope line.
- `rust/ifcap-po-inquiry/src/lib.rs:9`, `:13-18` and `:20-21` — the crate-wide unsafe ban, the module list and the re-exports.
- `rust/ifcap-po-inquiry/src/mumps.rs:544` — the session output limit of 1,048,576 bytes.
- `rust/ifcap-po-inquiry/src/bridge.rs:1007` and `:1222` — the loopback host check and the static path table.

Target integration architecture

- `blueprint/plan/03-target-integration-architecture.md:87-101` — the nine interfaces that touch migrated code.
- `blueprint/plan/03-target-integration-architecture.md:116-124` — the four IFCAP registry entries inside the first interface.
- `blueprint/plan/03-target-integration-architecture.md:103-113` — the six catalogue rows accounted for inside other interfaces.
- `blueprint/plan/03-target-integration-architecture.md:129-154` — the three coexistence stances and the condition that ends a transition.
- `blueprint/plan/03-target-integration-architecture.md:155-189` — the three classes of obligation, and the obligations that bind every interface.
- `blueprint/plan/03-target-integration-architecture.md:191-213` — the five interfaces deliberately not migrated and the entry points that stay in M without being interfaces.
- `blueprint/understand/06-api-and-integration-catalog.md:775-793` — the IFCAP reach table behind the nine rows. It also carries the note that the four registry entries sit outside the ported option's closure.
- `rust/ifcap-po-inquiry/src/bridge.rs:1257`, `:1266` and `:1278-1283` — the session routes, the status route and the three session arms.

Current-to-future-state gap analysis

- `blueprint/plan/04-current-to-future-gap-analysis.md:105-332` — the 206 package rows in inventory order.
- `blueprint/plan/04-current-to-future-gap-analysis.md:321-331` — the roll-up: 205 retain, 1 modify, 0 add, 0 retire, and the six role classes.
- `blueprint/plan/04-current-to-future-gap-analysis.md:337-357` — the two modified options and the 617 / 2 split by class.
- `blueprint/plan/04-current-to-future-gap-analysis.md:379-398` — the four migrated-code findings, their verdicts and their remediations.
- `blueprint/plan/04-current-to-future-gap-analysis.md:400-427` — what the target removes, needs and leaves exactly as it is.
- `blueprint/plan/04-current-to-future-gap-analysis.md:429-431` — the follow-on stated in the source's own words, which is the fourth row of the follow-on table.
- `blueprint/understand/08-security-and-vulnerability-assessment.md:188-202` — the thirteen findings, the four in migrated code and their severities.
- `blueprint2/understand/data/2-package-verdicts.csv` — one row per package with its role class and verdict, 207 rows including the crate component row.
- `blueprint2/understand/charts/2-gap-verdicts-by-role.vl.json` — the inline values and the colour domain behind the stacked bar.

**How each figure was measured**

- `205` retained packages is `206` less the one modified package, and `205 + 1 + 0 + 0 = 206`.
- The six role classes sum to the same population: `153 + 20 + 29 + 2 + 1 + 1 = 206`.
- `617` retained options is `619` less the two modified options of OPTION 1901 and OPTION 10270.
- The retained 617 split as `218 + 330 + 69 = 617`. Of them, 218 are withheld for a missing facility and 330 have no write path. The other 69 are the 71 Tier 1 options less the 2 modified, which no case exercises.
- The three class populations `71 + 218 + 330 = 619`, quoted from the tier rows and not recomputed.
- The nine interfaces that touch migrated code split as `7 + 1 + 1 = 9`. Seven are served by M, one by Rust and one by both during the transition.
- The sixteen interface rows are `9 + 5 + 1 + 1 = 16`. They are the nine that touch migrated code, the five not migrated, the TaskMan entry points and the module interfaces.
- The eighteen families split as `16 + 2 = 18`. Sixteen carry at least one Tier 1 or Tier 2 option and two carry only Tier 3 options.
- The four follow-on rows are the four capabilities the design excludes, each tied to the future-state rule that would need it. No fifth row exists.
- The thin-slice figures are the recorded values of the crate's own report and are not measured again here. They are `213 of 213` in-scope cases against a corpus of 231 cases, in four classes of 200, 13, 13 and 5. The 18 cases outside the in-scope claim are the 13 boundary cases and the 5 crash-recovery cases. This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.
- Confidence ratings are not measured. A statement about the port, the plan's own measurements or a recorded decision carries High. A statement about a facility version other than the pinned image follows the same rule. So does a statement about onboarding a facility, or about a component that does not exist yet. Each carries Medium where a recorded obligation fixes the design, and Low where nothing does.

**Assumptions and open questions**

- No Tier 2 or Tier 3 option is ported. Every statement about porting one rests on the design rather than on a demonstration, and it carries Low confidence.
- No facility version other than the pinned image has been measured. Every statement about a facility's version is therefore design intent, and so is every statement that a component does not exist yet. Each carries Low or Medium confidence. The share of facility differences in each class is therefore unknown.
- The recording was made on one Apple Silicon host, with the amd64 image under emulation, over one recorded corpus on one pinned image. Three process sign-off items are still open, and the evidence makes no claim about other VistA instances.
- The module interfaces of FBR-11 have no published contract yet, and they carry Medium confidence.
- The fourteen future-state requirements derived from FBR-01 to FBR-12 have no backlog item and no acceptance criterion yet. The tracing of a rule to a piece of work stops at the rule, and that carries Low confidence.
- The 61 of 108 branches that the corpus does not exercise stay unimplemented. A session that reaches one ends after the last prompt written.
- Section names follow the Blueprint artifact list. The Blueprint Program Overview deck was not available to confirm them.
- These statements come from VA supply chain stakeholder input. Each is stated by the customer and not verified: the direction to configure rather than customise, with no one-off local versions. They also cover five facility groups, namely joint DoD-VA hospitals, polytrauma hospitals, standard medical centers, community hospitals of about 60, and multi-campus health systems. Item and vendor descriptions are mostly free text, so national figures cannot be trusted. Purchases are made with cards outside the system, with small repeated purchases staying under card limits. Inventory is visible only locally, which limits emergency response. Each carries Medium confidence where it describes structure or practice the customer is placed to know. It carries Low where it is an evaluation.
- Every facility named as a pilot candidate, a top performer or an innovation hub is an unverified stakeholder statement. No facility is committed by this design.

**Data files**

- [data/2-package-verdicts.csv](data/2-package-verdicts.csv)
- [charts/2-gap-verdicts-by-role.vl.json](charts/2-gap-verdicts-by-role.vl.json)
