# 3. Target Design

## 3.1 Executive Summary

### 3.1.1 Overview

Document 3 of 5; document 1 is the Technical Specification. It sets out the target system from its context down to its components. It also covers the interfaces that join the two sides and every gap the design leaves open.

### 3.1.2 Key Findings

1. **One common application, adopted facility by facility.** Every facility runs the same Rust code base. A legitimate local need becomes configuration, never a code fork. A facility moves through three states, and only the last keeps a way back.
2. **Fifteen components and seventeen interfaces.** Eight components exist in the crate and seven are new. Seventeen interfaces carry every crossing between the common application, each facility's VistA (the VA's health information system) and the systems outside it.
3. **619 options by gap verdict.** `CLOSED` 1, `DATA PRECONDITION` 1, `PORT` 69, `FACILITY LAYER` 218 and `EVIDENCE METHOD` 330. Those counts map onto the four scope statuses of [Section 3.5.1](#options-by-gap-verdict).
4. **206 packages, one of them partitioned.** IFCAP, the VistA package for purchasing, is cut into 18 work packages. A further 174 packages sit in scope and are not yet tiered, and 31 hold no routines at all.
- **Evidence limits.** The evidence rests on one recorded corpus of one option, on one pinned VistA image, recorded on one machine. Process sign-off stays open, and it supports no claim about any other VistA instance. The VA supply chain stakeholder input listed in Section 2.4.3 is unverified.

### 3.1.3 Next Decision

The Tier 2 route is undecided. One option is a FileMan facility layer built inside the common application; FileMan is VistA's database manager. The other is coexistence, which leaves each Tier 2 option in M, the language VistA routines are written in. [Section 3.6.3](#evidence-and-references) records the choice as an open question.

## 3.2 Target-State Architecture

**Conventions.**

| Convention | Values and meaning |
|-----------------|-------------------------------------------------------------------------------------------------------|
| Interface identifiers | `I-01` to `I-17`, one per boundary in [Section 3.4.1](#interface-map). |
| Serving side | `M`, `Rust`, `Both`, or `Not present` where no side serves it yet. `Both` is one Rust interface carrying both sides' output, with M still authoritative. |
| Party estate | `M side`, `Rust side` or `External party`: where a party stands. An external party is outside both estates. The side that serves it is stated separately. The `Outside` group of [Section 3.3.1](#containers) holds the external parties. |
| Component status | `Existing`, in the crate today. `New`, designed here and not yet built. |
| Qualified component status | `Existing for one option`, working for that option alone. `Existing for the reference option` says the same of the reference family. |
| Module-group status | `Designed`, built when the family's first option is ported. `Empty`, holding no routine yet. |
| Part status | `Served by M until cut-over`, answered by M until the facility cuts over. |
| Package scope status | `In scope, not yet tiered`. `No routines present`. `Partitioned into 18 work packages`. |
| Facility states | On VistA, Coexisting, Cut over. Cut over carries the one rollback; the other two states carry none ([Section 3.2.3](#facility-states-and-rollback)). |
| Gap verdicts | `CLOSED`, `DATA PRECONDITION`, `PORT`, `FACILITY LAYER`, `EVIDENCE METHOD`. |
| Verdict to scope status (Section 5.2.3) | `CLOSED` is `Proven`. `PORT` and `DATA PRECONDITION` are `Served by M until cut-over`. `FACILITY LAYER` is `Awaiting Tier 2 gate`. `EVIDENCE METHOD` is `Awaiting Tier 3 gate`. |
| <span style="white-space:nowrap">Confidence</span> | High, measured in the repository. Medium, demonstrated on one ported option and inferred beyond it. Low, design intent or absent from the inputs. |

The architecture places one common application beside each facility's VistA, and every facility joins it on evidence rather than on a switch-over day.

### 3.2.1 System Context

The context names each party the common application meets and the boundary it crosses.

**Figure 3.2-1: The common application in context: users, a facility's VistA, outside parties**  
![Figure 3.2-1: The common application in context: users, a facility's VistA, outside parties](charts/3-system-context.png)

| Party | What it is | What crosses the boundary | <span style="white-space:nowrap">Side</span> | <span style="white-space:nowrap">Status</span> |
|----------------|----------------------------------------|--------------------------------------------|-----|---------------|
| Facility users | People signed in to a VistA session at a facility menu | The menu choices they already make, unchanged | M | <span style="white-space:nowrap">Existing</span> |
| Browser users | People who reach the bridge's page from a browser | A session request and the transcript that answers it | <span style="white-space:nowrap">Rust</span> | <span style="white-space:nowrap">Existing</span> |
| The common application | One code base, run for every facility | The ported option's behaviour, with each facility's configuration | <span style="white-space:nowrap">Rust</span> | Existing for one option |
| Each facility's VistA | That facility's routines and FileMan globals (the stored records) | A read-only export through the store, and nothing written back | M | <span style="white-space:nowrap">Existing</span> |
| HL7 partners | Systems that exchange health-data messages with the facility | Messages out and in, on a logical link | M | <span style="white-space:nowrap">Existing</span> |
| RPC clients | Systems that call a registered remote procedure | A registered procedure and its answer | M | <span style="white-space:nowrap">Existing</span> |
| Regional and national views | Reports above one facility | The published inventory status record, read only | <span style="white-space:nowrap">Rust</span> | New: the record only; the views themselves are out of scope |

**What the boundary admits and refuses.** Each row states one crossing and the limit the design puts on it. A later change that widens a crossing is therefore visible as a contract change.

| Crossing | What it admits | What it refuses | Reference |
|------------|----------------------------------------|--------------------------------------------|------------------------|
| Data | A read-only export read through the store's two loaders | Any write, any conversion of existing records | `FBR-08`; Technical Specification Section 3.5 |
| Requests | Browser session requests on the loopback bridge | Any second network service, and any inbound request from another host | [Section 3.4.3](#coexistence) |
| Outside systems | HL7 and RPC traffic reaching the facility's VistA | Any such traffic reaching the common application | [Section 3.4.1](#interface-map) |
| Published output | The facility's common inventory status record | The regional and national views themselves, which are out of scope | Section 5.2.4 |
| Identity | Nothing: every session runs under the fixed context | An identity supplied by a caller, at any layer | [Section 3.4.3](#coexistence) |
| Hosting and data | The hosts and the data as they stand | Any move of a host, a service or a data set | Section 5.2.4 |

### 3.2.2 Facility Onboarding

Onboarding is the evidence route a facility takes into the common application, and it ends in a recorded acceptance rather than an announcement.

**Figure 3.2-2: The eight steps a facility takes from its own version to a recorded cut-over**  
![Figure 3.2-2: The eight steps a facility takes from its own version to a recorded cut-over](charts/3-facility-onboarding.png)

| Step | What it does | Rule | <span style="white-space:nowrap">Confidence</span> |
|-----------------------------|---------------------------------------------------------------------|---------|-------------|
| 1 Ingest the facility's version | Loads that facility's routines and settings into the comparison | `FBR-03` | Low |
| 2 Compare it with the common baseline | Reports every place the facility departs from the shared behaviour | `FBR-03` | Low |
| 3 Classify every difference | Puts each difference into exactly one of the four classes of [Section 3.5.3](#difference-classification) | `FBR-04` | Low |
| 4 Handle each difference by its class | Maps it, makes it configuration, fixes it once, or retires it with the facility's sign-off | `FBR-04` | Low |
| 5 Record, then compare | Records the facility's own behaviour for the in-scope cases and compares the configured application against it | `FBR-05` | Medium |
| 6 Pilot at least one facility in the group | Proves the group's configuration before any wider rollout in it | `FBR-06` | Low |
| 7 Confirm the group's reference site | Names the best-performing facility as the reference for its group, once the customer confirms which one | `FBR-07` | Low |
| 8 Cut over on an acceptance record | Enables the ported option for the facility, or holds it back | `FBR-05` | Medium |

**What each rule obliges the flow to do.** The five facility groups of `FBR-06` are the unverified stakeholder taxonomy that Section 2.4.3 lists. They are joint DoD-VA hospitals, polytrauma hospitals, standard medical centres, community hospitals and multi-campus health systems.

| Rule | The obligation it places on the flow | <span style="white-space:nowrap">Step</span> | <span style="white-space:nowrap">Confidence</span> |
|---------|--------------------------------------------------------------------------------------------|-----|-------------|
| `FBR-03` | No facility is onboarded on a claimed version: its routines and settings are ingested and compared first | 1, 2 | Low |
| `FBR-06` | A pilot in each of the five groups precedes wider rollout, so a group's configuration is proved once before it is copied | 6 | Low |
| `FBR-07` | A group's reference behaviour comes from its best-performing facility, and only once the customer names that facility | 7 | Low |

**The flow stops where the evidence is absent.** A facility stays in Coexisting while any in-scope case is unmatched and that difference is unsigned. The gate reports that state rather than a partial credit.

### 3.2.3 Facility States and Rollback

Three states carry a facility's position, and only one transition runs backwards.

**Figure 3.2-3: The three facility states, with the rollback that returns a cut-over facility to coexistence**  
![Figure 3.2-3: The three facility states, with the rollback that returns a cut-over facility to coexistence](charts/3-facility-states.png)

| <span style="white-space:nowrap">State</span> | What runs | Entered when | Rollback |
|-----------|--------------------------------------------|-----------------------------------|------------------------------|
| On VistA | The facility's own routines serve every option, and nothing is compared | The facility is in normal service | None: nothing has changed yet |
| <span style="white-space:nowrap">Coexisting</span> | M serves every live session, and the ported option runs beside its original for comparison | The facility version has been ingested and compared | None needed: M is still the only authority |
| <span style="white-space:nowrap">Cut over</span> | The ported option answers for that facility, under its configuration | Every in-scope case matches, or each difference is signed off, on an acceptance record | One Rust commit is reverted inside the review window, and no routine changes |

**Rollback is a code change and never a data change.** Reverting the one commit restores the previous behaviour for that facility. Every facility's routines stay as they are throughout. The cut-over and rollback path for the delivery as a whole is Section 5.9.

## 3.3 High-Level Design

Components are assigned one responsibility and at least one prohibition, and the prohibitions are what stop a second answer to one question from appearing.

### 3.3.1 Containers

Five groups hold the parts: the M side, the Rust side, the bridge, the browser and the runtime. Two parties sit outside them: the facility users at a VistA menu, and the browser users. Every M part is served by M until cut-over.

**Figure 3.3-1: The containers of the target, with the twenty-five parts, two of them outside the groups**  
![Figure 3.3-1: The containers of the target, with the twenty-five parts, two of them outside the groups](charts/3-containers.png)

| Part | Group | What it is | <span style="white-space:nowrap">Status</span> |
|----------------------------|------------|---------------------------------------------------------------|-----------------|
| Facility users at a VistA menu | Outside | A person signed in to a facility session | <span style="white-space:nowrap">Existing</span> |
| Browser users | Outside | A person who opens the bridge's page | <span style="white-space:nowrap">Existing</span> |
| The page that reaches the bridge | <span style="white-space:nowrap">Browser</span> | A page that asks for a session and shows its transcript | <span style="white-space:nowrap">Existing</span> |
| Loopback bridge | Bridge | The crate's only server: the page, status and session routes | <span style="white-space:nowrap">Existing</span> |
| Crate root | Rust side | The module list and the public surface a caller may name | <span style="white-space:nowrap">Existing</span> |
| Ported workflow: the ported option groups | Rust side | One entry point per ported option, in its family's module group | Existing for one option |
| New: module interface contracts | Rust side | The published contracts modules exchange data through | <span style="white-space:nowrap">New</span> |
| New: cut-over control | Rust side | Each facility's state, and whether the ported option answers for it | <span style="white-space:nowrap">New</span> |
| New: difference register | Rust side | Every facility difference and the one class it holds | <span style="white-space:nowrap">New</span> |
| New: facility configuration | Rust side | The settings a facility's legitimate local needs become | <span style="white-space:nowrap">New</span> |
| New: common catalogue entry | Rust side | Coded or selected values for new records | <span style="white-space:nowrap">New</span> |
| New: process step guards | Rust side | The funds check, the approval thresholds and receipt reconciliation | <span style="white-space:nowrap">New</span> |
| New: split-purchase flag | Rust side | A test for repeated small purchases of one item | <span style="white-space:nowrap">New</span> |
| Store | <span style="white-space:nowrap">Runtime</span> | The immutable data a session reads, behind two loaders | <span style="white-space:nowrap">Existing</span> |
| Session model | <span style="white-space:nowrap">Runtime</span> | The device of one session and the transcript it cuts | <span style="white-space:nowrap">Existing</span> |
| Capture and corpus reader | <span style="white-space:nowrap">Runtime</span> | The only reader of a recorded case, failing closed | <span style="white-space:nowrap">Existing</span> |
| Corpus model and gate | <span style="white-space:nowrap">Runtime</span> | The deterministic worlds and the gate over the committed cases | <span style="white-space:nowrap">Existing</span> |
| Harness and report writer | <span style="white-space:nowrap">Runtime</span> | The parity check and the only writer of the report | <span style="white-space:nowrap">Existing</span> |
| Menu options, routines and closures | M side | Every option, routine and closure a port does not reach | Served by M until cut-over |
| FileMan globals | M side | The stored records, which no migration moves | Served by M until cut-over |
| RPC Broker | M side | The inbound remote procedure surface | Served by M until cut-over |
| HL7 message path | M side | Message generation, assembly and field extraction | Served by M until cut-over |
| VistALink | M side | The second inbound message surface | Served by M until cut-over |
| Web services | M side | The outbound service client and its registries | Served by M until cut-over |
| TaskMan entry points | M side | The queued entry points the scheduler runs | Served by M until cut-over |

**One side reads, the other answers.** The store is fed by a read-only export, so no arrow in the picture carries a write. The bridge is the single joint, and it holds no business logic.

### 3.3.2 Components

Fifteen components sit inside the common application, and each shared behaviour has exactly one owner among them. Eight exist in the crate today and seven are new. Only the new seven carry a detail table, because each one is the whole delivery of a future-state rule.

**Figure 3.3-2: The fifteen components inside the common application and the dependencies between them**  
![Figure 3.3-2: The fifteen components inside the common application and the dependencies between them](charts/3-components.png)

| Component | <span style="white-space:nowrap">Status</span> | Responsibility | What it owns |
|----------------------|----------|------------------------------------------------------------|----------------------------|
| Crate root | <span style="white-space:nowrap">Existing</span> | Declares the modules and re-exports the public surface | The symbols a caller outside the crate may name |
| Ported workflow | <span style="white-space:nowrap">Existing</span> | Runs a ported option's session in the original's order | The reference option's entry contract, and one entry point per later option |
| Session model | <span style="white-space:nowrap">Existing</span> | Tracks the screen position and cuts the transcript at the last prompt | `$X`, `$Y`, the form feed and the output limit |
| Store | <span style="white-space:nowrap">Existing</span> | Parses a ZWR export, the stored records written out as plain text, into an immutable store | The only two doors to the data |
| Capture and corpus reader | <span style="white-space:nowrap">Existing</span> | Reads a recorded case or corpus file and fails closed | Every piece of evidence the design uses |
| Corpus model and gate | <span style="white-space:nowrap">Existing</span> | Builds the deterministic worlds and checks the committed cases | The provenance of a generated case |
| Loopback bridge | <span style="white-space:nowrap">Existing</span> | Serves the page, the status route and the session routes | The crate's only server |
| Harness and report writer | <span style="white-space:nowrap">Existing</span> | Compares a case and writes the one report | Every verdict the design reports |
| Facility configuration | <span style="white-space:nowrap">New</span> | Holds a facility's legitimate local needs as values | `FBR-01` |
| Difference register | <span style="white-space:nowrap">New</span> | Records each facility difference with its single class | `FBR-04` |
| Cut-over control | <span style="white-space:nowrap">New</span> | Holds each facility's state and its way back | `FBR-05` |
| Module interface contracts | <span style="white-space:nowrap">New</span> | Publishes what two modules may exchange | `FBR-11` |
| Common catalogue entry | <span style="white-space:nowrap">New</span> | Supplies coded or selected values for new records | `FBR-08` |
| Process step guards | <span style="white-space:nowrap">New</span> | Holds the funds check, the approval thresholds and the receipt in their order | `FBR-09` |
| Split-purchase flag | <span style="white-space:nowrap">New</span> | Raises a review flag on repeated small purchases | `FBR-10` |

**Facility configuration.** It carries every legitimate local difference as a value, so no facility needs a code branch of its own.

| Attribute | Value |
|--------------------------|----------------------------------------------------------------------------------------------|
| Responsibility | Turn a legitimate local need into a setting the one code base reads |
| Future-state rule it enforces | `FBR-01`, one common application with configuration and never a fork |
| <span style="white-space:nowrap">Confidence</span> | Medium: the mechanism is demonstrated on one option, and no second facility has been measured |

**Difference register.** It gives every difference exactly one class and one handling, and it is the record that a cut-over review reads.

| Attribute | Value |
|-------------------------|-----------------------------------------------------------------------------------------------|
| Responsibility | Hold each facility difference with the class and the handling [Section 3.5.3](#difference-classification) assigns it |
| Future-state rule it enforces | `FBR-04`, the four-class classification of a facility difference |
| <span style="white-space:nowrap">Confidence</span> | Low: design intent, on the evidence limits of [Section 3.1.2](#key-findings) |

**Cut-over control.** It decides whether the ported option answers for a facility, and it holds the rollback path that [Section 3.2.3](#facility-states-and-rollback) describes.

| Attribute | Value |
|----------------------------|--------------------------------------------------------------------------------------------|
| Responsibility | Enable or withhold the ported option for one facility, and revert the one commit on rollback |
| Future-state rule it enforces | `FBR-05`, proof per facility before cut-over |
| <span style="white-space:nowrap">Confidence</span> | Medium: the state machine is fixed by the facility states, and no facility has crossed it |

**Module interface contracts.** They are the published surface two modules exchange data through, so one module can be modernised without changing its neighbours.

| Attribute | Value |
|----------------------------|--------------------------------------------------------------------------------------------|
| Responsibility | Publish what crosses between modules and keep each module's internals private |
| Future-state rule it enforces | `FBR-11`, defined interfaces between modules |
| <span style="white-space:nowrap">Confidence</span> | Low: no contract is published yet ([Section 3.6.3](#evidence-and-references)) |

**Common catalogue entry.** It replaces free text on new item, vendor and order records, and it leaves every existing record untouched.

| Attribute | Value |
|------------------------------|------------------------------------------------------------------------------------------|
| Responsibility | Offer coded or selected values from a common catalogue when a new record is created |
| Future-state rule it enforces | `FBR-08`, structured entry for new records only |
| <span style="white-space:nowrap">Confidence</span> | Low: the behaviour is new, and the customer has yet to confirm it |

**Process step guards.** They hold the order in which the order process steps run, from the funds check to the receipt.

| Attribute | Value |
|-----------------------|-------------------------------------------------------------------------------------------------|
| Responsibility | Refuse an order without a confirmed funds check, route approval by the customer's thresholds, and reconcile a receipt against the expected delivery |
| Future-state rule it enforces | `FBR-09`, the process steps in the right order |
| <span style="white-space:nowrap">Confidence</span> | Low: the behaviour is new, and the thresholds are the customer's to confirm |

**Split-purchase flag.** It raises a review flag when the same item is bought repeatedly in small amounts under a purchase card threshold.

| Attribute | Value |
|------------------------------|------------------------------------------------------------------------------------------|
| Responsibility | Detect repeated small purchases of one item and raise one flag for review |
| Future-state rule it enforces | `FBR-10`, split purchases flagged rather than blocked |
| <span style="white-space:nowrap">Confidence</span> | Low: the behaviour is new, and the customer has yet to confirm it |

**Where a family's ported code lives.** One module group per work-package family, and a group exists only once the family's first option is ported. The reference family keeps the module name the crate was built with.

| Module group | Families | <span style="white-space:nowrap">Status</span> |
|--------------------------------------------------------|-----------------------------|-----------------------------------|
| `src/inquiry.rs` | `WP-IFCAP-PRCH`, the reference family | Existing for the reference option |
| `src/prcf.rs`, `src/prcp.rs`, `src/prcs.rs`, `src/prcb.rs`, `src/prca.rs`, `src/prcn.rs`, `src/prce.rs`, `src/prcd.rs`, `src/prct.rs`, `src/prcg.rs`, `src/prco.rs`, `src/prc1.rs`, `src/prc5.rs`, `src/prcr.rs` | Fourteen further families, each named by its key | Designed: created when the family's first option is ported |
| `src/prcm.rs` | `WP-IFCAP-PRCM` | Empty: its entry routines sit in no package directory |
| None | `WP-IFCAP-PRCV`, `WP-IFCAP-PRC2` | Every option of both families awaits the Tier 3 gate |

**Each shared behaviour has exactly one owner.** A second copy is a second answer to one question. The two answers disagree at the first case that exercises the difference.

| Behaviour | Single owner | What a second copy breaks | <span style="white-space:nowrap">Confidence</span> |
|-------------------------|-----------------|------------------------------------------------------------------|-------------|
| The session position, form feed and transcript cut | Session model | Two notions of the screen position yield two transcripts for one input | High |
| The data, read through two doors only | Store | A second reader settles a malformed node differently, so one session succeeds where another fails | High |
| The evidence reader | Capture and corpus reader | A second reader would pass a recording the first rejects | High |
| The corpus worlds and case model | Corpus model and gate | Two world builders yield two corpora from one seed, so a case identifier stops meaning one input | High |
| The report | Harness and report writer | A second writer appends a second report or overwrites the first | High |
| The public surface | Crate root | A copied shared type makes two store types the compiler refuses to unify | High |
| The one Rust-only server | Loopback bridge | A second server binds a second port, and the two disagree about replay mode | High |

**Two layers are named and not designed.** One is a FileMan facility layer inside the common application. It would serve a template, a date prompt, a queue or a screen. The other is a mutable store for Tier 3 options. Neither is designed or drawn here, and [Section 3.6.3](#evidence-and-references) records both as open questions.

### 3.3.3 One Request Through a Ported Function

One request walks through the components above, and the same ported function then answers a second call that proves it.

**Figure 3.3-3: One request served through the ported workflow, followed by the parity check that proves it**  
![Figure 3.3-3: One request served through the ported workflow, followed by the parity check that proves it](charts/3-request-sequence.png)

| Participant | What it is | What it does in the request |
|----------------------|--------------------------|------------------------------------------------------------------------|
| Browser user | The caller | Asks for a session with its ordered input lines |
| Loopback bridge | The crate's only server | Accepts the request on the session route and answers with the transcript |
| Cut-over control | The facility's state holder | Says whether the ported option answers for this facility, or refuses the request |
| Ported workflow | The ported option's own code | Runs the option's tags in the original's order |
| Session model | The device of one session | Opens the session under the fixed identity and cuts the transcript |
| Store | The immutable data | Supplies the records the display reads, and takes no write |
| Capture and corpus reader | The only evidence reader | Loads the recorded case and validates its context in the replay |
| Harness and report writer | The parity check | Runs the same option over the same store and decides the verdict |

The ported workflow runs one option today: the purchase-order inquiry, OPTION `1901` at entry point `EN3^PRCHRPT`, which matches 213 of 213 recorded in-scope cases. Its 7 closure routines and 572 lines of M are reproduced throughout. That option's recorded result is stated in Section 4.3.

**The served call.** The bridge asks cut-over control whether the option answers for the facility, and a refusal ends the request there. The workflow opens a session, reads the store, and returns the transcript with the entry point's return value.

**The proved call.** The harness loads the recording through the one reader and runs the same option over the same store. It compares the recording and the port, and only the harness writes the verdict.

**What the comparison reads.** The compared elements are fixed by the test method, and Section 5.10 owns them. Nothing outside them is parity, so an internal data structure or a log line cannot make a case a mismatch.


## 3.4 Target Integration Architecture

Seventeen interfaces carry every crossing, and the side that answers each one today is named rather than implied.

### 3.4.1 Interface Map

Each interface is a labelled edge between two systems. The table lists all seventeen, with the side that answers today and the side that answers in the target.

**Figure 3.4-1: The seventeen interfaces as labelled connections between systems, with the side that answers each one**  
![Figure 3.4-1: The seventeen interfaces as labelled connections between systems, with the side that answers each one](charts/3-interface-map.png)

| Interface | Contract in brief | <span style="white-space:nowrap">Serving</span> side now | Serving side in target |
|--------------------------|------------------------------------------------|---------|-------------------------------------|
| `I-01` Inbound remote procedure dispatch through four IFCAP registry entries | A registry entry's tag and routine, invoked with the caller's parameters after an availability check, answered in the entry's return type | M | M until cut-over; the side beyond the Tier 2 and Tier 3 gates is not stated ([Section 3.6.3](#evidence-and-references)) |
| `I-02` HL7 message generation | A protocol name, an array type, a format flag, a message pointer and an options array, answered in one to three pieces | M | M until cut-over; the side beyond the gates is not stated |
| `I-03` HL7 message and segment assembly | A message state array and one segment component value per call | M | M until cut-over; the side beyond the gates is not stated |
| `I-04` HL7 field extraction from a message | A message node and a field number, answered with that field's value | M | M until cut-over; the side beyond the gates is not stated |
| `I-05` HL7 application parameter, file `771` | The application and facility names, the message and segment selections, the separators and the encoding characters | M | M until cut-over; the side beyond the gates is not stated |
| `I-06` HL7 logical link, file `870` | The link a message travels on, with its transport type and a device type that implies direction | M | M until cut-over; the side beyond the gates is not stated |
| `I-07` HL7 message text store, file `772`, and message administration, file `773` | The message tree both read and written, and one administered message with its header segment and status indexes | M | M until cut-over; the side beyond the gates is not stated |
| `I-08` The bridge's page, stylesheet, script and status routes | Four static paths with their own content types, a status body of four keys, and a 404 for any other target | <span style="white-space:nowrap">Rust</span> | Rust, unchanged |
| `I-09` The bridge's three session routes | A JSON body of ordered input lines, answered with the transcript and the return value, or the error's status | Both, <span style="white-space:nowrap">carrying</span> both sides' output | Rust for the ported option, once its parity evidence is accepted |
| `I-10` Outbound remote procedures through the Broker | A client call to another system's registered procedure | M | M until cut-over; no IFCAP routine calls it |
| `I-11` The remote-application registry, file `8994.5` | The applications a client may present, 42 entries | M | M until cut-over; no IFCAP routine reads it |
| `I-12` VistALink | Three message types, a listener configuration and a startup log | M | M until cut-over; the dispatch resolves a name in the same registry as `I-01` |
| `I-13` Web services | 22 services, 19 servers and 2 lookup keys | M | M until cut-over; the package is a service client |
| `I-14` Inbound message processing driver | The driver that receives an inbound message and routes it | M | M until cut-over; IFCAP parses a message handed to it rather than driving the processor |
| `I-15` TaskMan entry points | Entry points rather than boundaries, with no contract to preserve | M | M until cut-over; a queued entry needs the scheduler that queued it |
| `I-16` The `FBR-11` module interfaces | To be published: what two modules of the common application may exchange | Not <span style="white-space:nowrap">present</span> | Rust, once the contract is published ([Section 3.6.3](#evidence-and-references)) |
| `I-17` The `FBR-12` common inventory status record | One read-only record per facility, published for the views above the facility | Not <span style="white-space:nowrap">present</span> | Rust, once the record's shape is published ([Section 3.6.3](#evidence-and-references)) |

**Six further rows sit inside these interfaces.** The first is the RPC permission check, tag `CHKPRMIT`, which controls `I-01`'s dispatch. The second and third are the four transport types of file `869.1` and the device-type census of file `870`, which decide `I-06`'s direction. The fourth is message transmission, tag `SEND`, which drives `I-06`'s link. The fifth is the bridge's catch-all `404`, an obligation of `I-08`. The sixth is the HL7 application parameter, file `770`, which the message builder never reads.

**The serving side beyond a cut-over is not stated.** For `I-01` to `I-07`, the inputs fix the side up to a facility's cut-over. They say nothing about the side after a Tier 2 or Tier 3 option passes its gate. That absence is recorded as an open question in [Section 3.6.3](#evidence-and-references) rather than filled with a guess.

### 3.4.2 Before and After

Every party that calls a boundary today calls the same boundary after the change, and only one of them calls a different side.

**Figure 3.4-2: Each calling party's boundary before the change and after it**  
![Figure 3.4-2: Each calling party's boundary before the change and after it](charts/3-before-and-after.png)

| Part | Before | After |
|--------------------|-----------------------------------------------|-----------------------------------------------------|
| RPC procedure | A registered procedure answered by the Broker | The same procedure, still answered by the Broker |
| HL7 partner exchange | An HL7 partner exchanging messages with the facility | The same exchange, still answered by the facility's VistA |
| VistALink name | A message name resolved in the registry | The same name, resolved as it is today |
| Web service call | A published service outside VistA | The same call, unchanged |
| TaskMan entry | A TaskMan entry point | The same entry point, unchanged |
| Browser bridge | A bridge that compares the two sides | A bridge whose session route answers from the port for a cut-over facility |
| Module internals | Module internals only, with no published contract | A published contract, plus the facility's status record |

**What the parties call.** The table states the caller's own view. A caller that had to change would make the change an integration change rather than a port.

| Party | It calls before | It calls after |
|---------------------|------------------------------------------------|---------------------------------------------------|
| An RPC client | A registered procedure on the facility's VistA | The same entry, under the same name, tag and availability |
| An HL7 partner | A logical link and the application parameter that names it | The same link and the same parameter |
| A module of the common application | Another module's internals | A published contract (`I-16`) |
| A regional view | Nothing: no common record exists | The facility's status record (`I-17`), read only |
| A browser user | The bridge's session route, which compares both sides | The same route, answering from the port once the option is cut over |

### 3.4.3 Coexistence

Nine interfaces meet the change, and only the session routes change side.

**Figure 3.4-3: Which side answers each of the nine interfaces that meet the change, and the three pairs that depend on another interface**  
![Figure 3.4-3: Which side answers each of the nine interfaces that meet the change, and the three pairs that depend on another interface](charts/3-coexistence.png)

| Interface | <span style="white-space:nowrap">Stance</span> | Pair it draws |
|-------------------------------------------|------------|-----------------------------------------------------------------|
| `I-01` Inbound RPC dispatch | M | No pair: an RPC entry point and the HL7 path meet only at the facility's VistA |
| `I-02` HL7 message generation | M | No pair of its own: `I-03` and `I-05` depend on it |
| `I-03` HL7 message and segment assembly | M | Paired with `I-02`, whose message body it builds |
| `I-04` HL7 field extraction | M | No pair: it reads a message handed to it |
| `I-05` HL7 application parameter | M | Paired with `I-02`, which reads it |
| `I-06` HL7 logical link | M | No pair: a link is registry data the transmitter resolves |
| `I-07` HL7 message text store | M | No pair: a store the generator and the transmitter share |
| `I-08` Page, stylesheet, script and status routes | <span style="white-space:nowrap">Rust</span> | Paired with `I-09`, whose session calls the page's script makes |
| `I-09` Session routes | <span style="white-space:nowrap">Both</span> | No pair of its own: `I-08` calls it |

**Seven obligations bind every interface.** Each is a prohibition on a later change, because that is the form a builder can be held to.

- No interface lets a caller supply an identity: every session runs under the fixed context. A recording made under another identity is unusable rather than comparable.
- No interface gains a write path: the ported code reads an immutable store and writes nothing.
- No interface opens a FileMan global itself: the store's two loaders are the only doors to the data.
- No interface reads a recording except through the one evidence reader. That reader fails closed on a missing digest, a disagreeing hash or two runs that differ.
- The bridge stays bound to a loopback address, and a request that names any other host is refused.
- No network service beyond the bridge is added, and no authentication and no transport security is introduced with it.
- The bridge's limits are part of its contract rather than tuning. A change to a head, a body, a nesting depth or a transcript length changes what the interface promises.


## 3.5 Current-to-Future-State Gap Analysis

Every option carries one gap verdict, which decides whether it waits behind a gate or is served by M until a facility cuts over.

### 3.5.1 Options by Gap Verdict

The eighteen work packages are shown against the five verdicts, so each verdict's place is visible and not only its count.

**Figure 3.5-1: Options by gap verdict for each of the eighteen work packages**  
![Figure 3.5-1: Options by gap verdict for each of the eighteen work packages](charts/3-gap-verdicts-by-work-package.svg)

| Work package | `CLOSED` | `DATA PRECONDITION` | `PORT` | `FACILITY LAYER` | `EVIDENCE METHOD` | Options |
|---------------------|----------|-----------------------|----------|---------------------|----------------------|----------|
| `WP-IFCAP-PRCH` | 1 | 1 | 12 | 58 | 121 | 193 |
| `WP-IFCAP-PRCF` | 0 | 0 | 18 | 14 | 39 | 71 |
| `WP-IFCAP-PRCP` | 0 | 0 | 5 | 46 | 49 | 100 |
| `WP-IFCAP-PRCS` | 0 | 0 | 7 | 23 | 28 | 58 |
| `WP-IFCAP-PRCO` | 0 | 0 | 0 | 4 | 1 | 5 |
| `WP-IFCAP-PRCB` | 0 | 0 | 5 | 28 | 19 | 52 |
| `WP-IFCAP-PRCV` | 0 | 0 | 0 | 0 | 2 | 2 |
| `WP-IFCAP-PRCE` | 0 | 0 | 1 | 2 | 11 | 14 |
| `WP-IFCAP-PRCG` | 0 | 0 | 1 | 1 | 6 | 8 |
| `WP-IFCAP-PRC5` | 0 | 0 | 1 | 0 | 0 | 1 |
| `WP-IFCAP-PRCD` | 0 | 0 | 1 | 5 | 6 | 12 |
| `WP-IFCAP-PRCT` | 0 | 0 | 2 | 1 | 7 | 10 |
| `WP-IFCAP-PRC1` | 0 | 0 | 0 | 2 | 0 | 2 |
| `WP-IFCAP-PRC2` | 0 | 0 | 0 | 0 | 1 | 1 |
| `WP-IFCAP-PRCR` | 0 | 0 | 0 | 1 | 0 | 1 |
| `WP-IFCAP-PRCA` | 0 | 0 | 11 | 22 | 17 | 50 |
| `WP-IFCAP-PRCM` | 0 | 0 | 4 | 0 | 0 | 4 |
| `WP-IFCAP-PRCN` | 0 | 0 | 1 | 11 | 23 | 35 |
| Total | 1 | 1 | 69 | 218 | 330 | 619 |

**Each stack follows the legend from the top down.** A package's options stack from `CLOSED` at the top to `EVIDENCE METHOD` at the base, and a verdict with no options leaves no band. Each band is labelled with the verdict's initial and its option count, so `P12` is twelve `PORT` options. Where a band is too thin to hold that label, a leader line carries it above the stack.

**The verdicts map onto the four scope statuses.** One status is `Proven`, and three name the gate an option waits behind. The same 619 options therefore read as 1, 70, 218 and 330.

| Verdict | Options | Scope status (Section 5.2.3) |
|------------------------------------------|---------------|----------------------------------------------------------------|
| `CLOSED` | 1 | `Proven` |
| `DATA PRECONDITION` | 1 | `Served by M until cut-over` |
| `PORT` | 69 | `Served by M until cut-over` |
| `FACILITY LAYER` | 218 | `Awaiting Tier 2 gate` |
| `EVIDENCE METHOD` | 330 | `Awaiting Tier 3 gate` |
| Total | 619 | The four statuses count 1, 70, 218 and 330 |

**Seven facilities a later family needs and the crate lacks.** Six are data-driven interpreters in M. The seventh, the device open, is answered as a fixed rule for the ported case and lacks a general facility. No option that enters one of the six is served by the port until a Rust facility exists.

| Facility | Where IFCAP calls it | Reach over IFCAP's routines | What the target does |
|-----------------|-------------------------------------|----------------------------|---------------------------------------|
| FileMan print templates | The Due-In and Emergency Stock reports, through `EN1^DIP` | 77 routine files, 107 occurrences | Served by M until a Rust facility exists |
| FileMan sort templates | The same two reports, which set a sort beside the print | The same 77 routine files | Served by M with the print template, and never separately |
| Kernel (VistA's core package) date prompts | The stock status report's partial-date prompt | 477 routine files, 878 occurrences, 145 direct | Served by M until a Rust facility exists |
| TaskMan queueing | The queued stock status report and its re-entry | 222 routine files, 305 occurrences | Served by M until a Rust scheduler exists, and none is designed |
| List Manager | A list screen an IFCAP routine paints | 54 routine files, 174 occurrences | Served by M until a Rust facility exists |
| ScreenMan | A form over a purchasing file | 7 routine files, 56 occurrences | Served by M until a Rust facility exists |
| The device open | The queued report and the ported display's own device open | 227 routine files, 604 occurrences | Answered as a fixed rule for the ported case; every other use served by M until cut-over |

**The Tier 2 population, and what decides it.** All 218 options behind `FACILITY LAYER` name one of four facilities in their own evidence. 67 name a template call through `^DIP` and 140 a TaskMan queue block. 8 name a List Manager screen and 3 a template reference `FLDS=`. The 34 rows that cite `FLDS=` are not a fifth group, because 31 of them also call `^DIP` and sit inside the 67.

**No row of either table is an exclusion.** A facility the crate lacks is served by M until a Rust one exists. An option is served by M until it is cut over, so the gap closes from the ported side, not by leaving work behind.

### 3.5.2 Packages by Scope Status

The 206 packages are grouped by the role the call edges give them, and every one of them is in scope.

**Figure 3.5-2: The 206 packages by role class**  
![Figure 3.5-2: The 206 packages by role class](charts/3-packages-by-role-class.png)

| Role class | What it is | <span style="white-space:nowrap">Packages</span> | <span style="white-space:nowrap">Routines</span> | Scope status |
|----------------------|------------------------------------------------|------------|-----------|---------------------------|
| `unchanged` | A package with no call edge to or from IFCAP in either direction | 153 | 27,085 | In scope, not yet tiered |
| `service` | A package whose callers reach into IFCAP, or that IFCAP reaches | 20 | 10,194 | In scope, not yet tiered |
| `registry-only` | A registry row with no package directory in this export | 29 | 0 | No routines present |
| `globals-only` | A directory that holds exported globals and no routines | 2 | 0 | No routines present |
| `under-port` | The package the port reaches, which is IFCAP | 1 | 1,640 | Partitioned into 18 work packages |
| <span style="white-space:nowrap">`unregistered`</span> | A directory present on disk with no registry row | 1 | 702 | In scope, not yet tiered |
| Total | Every package in the inventory | 206 | 39,621 | 1 partitioned, 174 in scope, 31 without routines |

**The role class is a position in the call graph, not a verdict.** It says whether a package's routines can reach the ported code. It says nothing about whether its behaviour is modernised. The 153 packages with no call edge, the 20 services and the unregistered directory are in scope and not yet tiered. Their modernisation waits on the tier classification and on the partition of the rest of the export.

**The full list is the CSV.** One row per package sits in <span style="white-space:nowrap">[data/3-package-scope.csv](data/3-package-scope.csv)</span>. The six columns are package, directory, role class, routine count, lines of M and scope status. The unregistered directory is identified by directory name, because the export holds no registry row for it.

### 3.5.3 Difference Classification

A difference between a facility's version and the common baseline takes exactly one of four classes, and each class has exactly one handling.

**Figure 3.5-3: The four classes a facility difference takes, and the handling each one receives**  
![Figure 3.5-3: The four classes a facility difference takes, and the handling each one receives](charts/3-difference-classification.png)

| Class or stage | What it is | Handling | <span style="white-space:nowrap">Confidence</span> |
|-------------------------|-----------------------------------|-----------------------------------------------|-------------|
| Entry stage: a difference between a facility's version and the common baseline | One place the two depart, taken from the comparison of step 2 | Enters the register, which gives it exactly one class | Low |
| The same job done another way | A mapping question rather than a behaviour question | Mapped to the common behaviour, so every facility keeps one behaviour | Low |
| A legitimate local need | A difference the facility is entitled to have | Made a configuration value, so no facility needs a code fork | Low |
| A defect | A difference that is wrong | Fixed once in the common application, for every facility that carries it | Low |
| Obsolete | A difference nobody needs any more | Retired with the facility's sign-off, and never silently | Low |

**Every class is design intent and no share is known.** The evidence limits of [Section 3.1.2](#key-findings) leave the share between the four classes unstated.

**Findings in code the port already owns are verdict elsewhere.** The four security findings in migrated code are `SEC-06`, `SEC-11`, `SEC-12` and `SEC-13`. Section 2.3.3 states the verdict each one takes.


## 3.6 Appendices

### 3.6.1 Glossary

| Term | Definition | See |
|-----------|--------------------------------------------------------------|-----------------------------------------------|
| Bridge | A local web connection that joins the two sides on a loopback address | [Section 3.4.1](#interface-map) |
| <span style="white-space:nowrap">Coexisting</span> | The facility state in which M serves every session while the port is compared beside it | [Section 3.2.3](#facility-states-and-rollback) |
| <span style="white-space:nowrap">Cut over</span> | The recorded acceptance that lets the ported option answer for one facility | [Section 3.2.3](#facility-states-and-rollback) |
| Difference class | One of four classes a facility difference takes, each with one handling | [Section 3.5.3](#difference-classification) |
| Evidence reader | The one component that reads a recorded case, and that fails closed | [Section 3.3.2](#components) |
| Facility state | One of three positions a facility holds between its own VistA and the common application | [Section 3.2.3](#facility-states-and-rollback) |
| Fixed context | The identity every session runs under, which no caller supplies | [Section 3.4.3](#coexistence) |
| Gap verdict | The class an option takes, deciding what still stands between it and the port | [Section 3.5.1](#options-by-gap-verdict) |
| IFCAP | The VistA package for purchasing and funds control | [Section 3.5.2](#packages-by-scope-status) |
| Interface | A boundary a caller invokes or declares, with one named serving side | [Section 3.4.1](#interface-map) |
| Kernel | VistA's core infrastructure package, supplying sign-on, device handling and the date prompt | [Section 3.5.1](#options-by-gap-verdict) |
| Module group | The source file that holds one work-package family's ported options | [Section 3.3.2](#components) |
| M (MUMPS) | The language VistA routines are written in, and the system that serves them | Technical Specification Section 2.2 |
| Parity | The port producing the recording's bytes, case by case, for the recorded inputs | Section 5.10 |
| Ported option | An option whose read-only behaviour the common application reproduces | [Section 3.3.3](#one-request-through-a-ported-function) |
| Reference site | The best-performing facility in a group, whose behaviour its group is measured against | [Section 3.2.2](#facility-onboarding) |
| Rollback | The return of a cut-over facility to coexistence by reverting one Rust commit | [Section 3.2.3](#facility-states-and-rollback) |
| Tier | The class an option takes from the hardest feature in the closure it exercises | [Section 3.5.1](#options-by-gap-verdict) |
| Work package | One family of options ported, proved and accepted together | [Section 3.3.2](#components) |
| ZWR export | A plain-text export of stored records, which the store reads and never writes | Technical Specification Section 3.5 |

### 3.6.2 Acronyms

| Acronym | Expansion |
|-----------------------------|-------------------------------------------------------------------------------------------|
| `CSV` | Comma-separated values |
| `DoD` | Department of Defense |
| `FBR` | Future-state business rule, numbered `FBR-01` to `FBR-12` |
| FileMan | File Manager, VistA's database manager |
| HL7 | Health Level Seven, the messaging standard VistA exchanges messages on |
| IFCAP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement |
| `JSON` | JavaScript Object Notation |
| M (MUMPS) | Massachusetts General Hospital Utility Multi-Programming System |
| RPC | Remote procedure call |
| `RPC Broker` | The VistA package that dispatches an inbound remote procedure call |
| `SEC-nn` | The identifier of a security finding, as the register numbers it |
| TaskMan | The VistA scheduler that queues work and runs it |
| VA | Department of Veterans Affairs |
| VistA | Veterans Health Information Systems and Technology Architecture |
| VistALink | The second inbound message surface of VistA |
| `WP` | Work package, numbered `WP-IFCAP-<family>` |
| ZWR | The plain-text form a stored record is exported in |

### 3.6.3 Evidence and References

**Citations.** Every figure in this document is quoted from a committed file or a plan section, and nothing is measured again here.

| What it <span style="white-space:nowrap">establishes</span> | Where it is recorded | Tag |
|-------------------|-------------------------------------------------------------------------------------------|----------|
| The eighteen families, the sixteen that keep a module group and the two that do not | <span style="white-space:nowrap">`blueprint/plan/01-target-state-architecture.md:71-107`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The seven shared behaviours and what a second copy of each would break | <span style="white-space:nowrap">`blueprint/plan/01-target-state-architecture.md:145-159`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The seven facility rows, with the reach of each over IFCAP's routines | <span style="white-space:nowrap">`blueprint/plan/01-target-state-architecture.md:163-175`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| Which side answers an option class, and when the Rust side becomes <span style="white-space:nowrap">authoritative</span> | <span style="white-space:nowrap">`blueprint/plan/01-target-state-architecture.md:114-133`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The nine-row component table and the three entry traces | <span style="white-space:nowrap">`blueprint/plan/02-high-level-design.md:74-84`</span> and <span style="white-space:nowrap">`:93-203`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The parity definition, the compared elements and the verdict vocabulary | <span style="white-space:nowrap">`blueprint/plan/02-high-level-design.md:162-190`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The nine interfaces that touch migrated code, with their contracts | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md:87-113`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The four IFCAP registry entries behind the inbound dispatch | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md:116-125`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The coexistence stance of each interface, and what fixes it | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md:129-154`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The obligations that bind every interface | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md:155-189`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The five interfaces deliberately not migrated, and the entry points M serves until cut-over | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md:191-213`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The 218 Tier 2 options and the four facilities that decide them: 67, 140, 8 and 3 | <span style="white-space:nowrap">`blueprint/plan/17-transformation-feasibility-assessment.md:127`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The role classes of the 206 packages, and the roll-up they close to | <span style="white-space:nowrap">`blueprint/plan/04-current-to-future-gap-analysis.md:321-331`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The four migrated-code findings and the verdict each takes | <span style="white-space:nowrap">`blueprint/plan/04-current-to-future-gap-analysis.md:379-398`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The eighteen work packages, their tiers and their closures | <span style="white-space:nowrap">`blueprint/tools/plan/work.csv:621-639`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The three class populations and the population total of 619 | <span style="white-space:nowrap">`blueprint/tools/plan/tiers.csv:621-623`</span> and <span style="white-space:nowrap">`:636`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| IFCAP's own registry row and the repository totals | <span style="white-space:nowrap">`blueprint/understand/data/packages.csv:77`</span>, <span style="white-space:nowrap">`:242`</span> and <span style="white-space:nowrap">`:246`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| The gap verdict of every option, per work package | <span style="white-space:nowrap">`charts/3-gap-verdicts-by-work-package.vl.json`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| One row per package with its role class and scope status | <span style="white-space:nowrap">`data/3-package-scope.csv`</span> | <span style="white-space:nowrap">VERIFIED</span> |
| OPTION `1901`'s seven closure routines and 572 lines of M | <span style="white-space:nowrap">`blueprint/tools/plan/tiers.csv:69`</span> | <span style="white-space:nowrap">VERIFIED</span> |

**How each figure was measured.** Each figure quotes a committed file, and no measurement was repeated.

| <span style="white-space:nowrap">Figure</span> | Where its content comes from | How it was measured |
|-------|---------------------------------------------------------------------------------------|--------------------------|
| Figure 3.2-1 | <span style="white-space:nowrap">`blueprint/plan/01-target-state-architecture.md`</span> and the current-state architecture | The parties are the actors and systems the plan names, with the side each sits on; no count is drawn from a measurement |
| Figure 3.2-2 | `FBR-03` to `FBR-07` in Section 2.2.2 | The eight steps order those rules' obligations into one flow, which is the design's sequence rather than their own |
| Figure 3.2-3 | `FBR-02` and `FBR-05` in Section 2.2.2, and <span style="white-space:nowrap">`blueprint/plan/15-migration-strategy.md:150-230`</span> | The three states model those two rules, and the rollback reverts one Rust commit as that section 5 states |
| Figure 3.3-1 | <span style="white-space:nowrap">`blueprint/plan/02-high-level-design.md`</span> | Twenty-five parts counted from the component table and the M-side surface of the plan, two of them outside the groups |
| Figure 3.3-2 | <span style="white-space:nowrap">`blueprint/plan/02-high-level-design.md:74-84`</span> | Fifteen components: the eight in the crate and the seven new ones, counted from the component table |
| Figure 3.3-3 | <span style="white-space:nowrap">`blueprint/plan/02-high-level-design.md:93-203`</span> | One participant per component a trace step names, in the order the trace runs |
| Figure 3.4-1 | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md`</span> | Seventeen interfaces: nine that touch migrated code, five not migrated, the queued entry points, the module contracts and the status record |
| Figure 3.4-2 | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md`</span> | One row per calling party, before and after, taken from the stance of each interface |
| Figure 3.4-3 | <span style="white-space:nowrap">`blueprint/plan/03-target-integration-architecture.md:129-154`</span> | One row per interface that meets the change, with the stance the plan fixes |
| Figure 3.5-1 | The gap-verdict record of the option inventory | Eighteen work packages against five verdicts, summed to 619 options |
| Figure 3.5-2 | <span style="white-space:nowrap">`data/3-package-scope.csv`</span> | The 206 rows counted by role class: 153, 20, 29, 2, 1 and 1 |
| Figure 3.5-3 | The four classes of `FBR-04` | One row per stage or class, with the handling the rule gives each |

**Arithmetic a reader can check.** The verdict columns sum to 619 and to 1, 1, 69, 218 and 330. The four scope statuses read 1, 70, 218 and 330. The role classes sum to 206, and their routine counts close to the export's 39,621 routine files. The 4,192,997 lines of M are carried per package in <span style="white-space:nowrap">`data/3-package-scope.csv`</span>. The four evidence groups of the Tier 2 population carry 67, 140, 8 and 3 options, which sum to the verdict's 218 options. — VERIFIED

**Assumptions.** Each is a design intent this document adopts rather than a measurement.

- No Tier 2 or Tier 3 option is ported, so every statement about porting one rests on the design and carries Low confidence. — INFERRED
- The share of differences between the four classes rests on the limits of [Section 3.1.2](#key-findings), so it is design intent. — INFERRED
- A work-package family, not a package directory, is the unit the design is stated in, because the eighteen families partition the 619 classified options. — VERIFIED
- The reference family keeps the module name the crate was built with, because a rename would move the public surface without changing a behaviour. — INFERRED

**Open questions.** Each is a Low-confidence gap in the inputs, recorded rather than filled.

- The serving side of `I-01` to `I-07` after a Tier 3 option passes its gate is not stated in the plan. The side that answers after a facility cuts over is unstated as well. — Low
- The choice between a FileMan facility layer and coexistence for Tier 2 is not stated in the plan. The route of [Section 3.1.3](#next-decision) therefore stays open. — Low
- The Tier 3 mutable store is undesigned: no evidence method for comparing store state is stated in the plan. — Low
- The `FBR-11` module contracts are not published, so `I-16` has no contract to cite yet. — Low
- The `FBR-12` record shape is not published, so `I-17` has no field list to cite yet. — Low

**Data files.** One row per package, with the role class and scope status of [Section 3.5.2](#packages-by-scope-status): <span style="white-space:nowrap">[data/3-package-scope.csv](data/3-package-scope.csv)</span>.

