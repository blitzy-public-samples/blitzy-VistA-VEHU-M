# Implementation plan

## Executive summary

Document 5 of 5; document 1 is the Technical Specification.

The project modernises all of VistA, about 4.2 million lines of M in 39,621 routines, from MUMPS to Rust and retires M; IFCAP, 118,645 lines in 1,640 routines, is the representative sample chosen in consultation with the client (see Implementation plan, Defined scope of delivery).

This plan defines the delivery scope, sets the phase order and milestones, and identifies the risks that could prevent acceptance.

- **Retirement is the delivery boundary.** The whole export moves in phases until each facility can retire M ([Defined scope of delivery](#defined-scope-of-delivery); Implementation sequencing).
- **The customer's ranking sets the order.** IFCAP's domain goes first, and its work packages show how to break down a package (Implementation sequencing; Work breakdown structure).
- **Writes need their own proof.** The write-path comparison gates Tier 3 and interface side effects (Master test strategy; M-03).
- **High-severity risks drive scope decisions.** The write-path method is unproven, and packages outside the ranking still need an order (Risk register, R-17 and R-20).

The IFCAP purchase-order inquiry (OPTION 1901, EN3^PRCHRPT) is ported to Rust and matches 213 of 213 in-scope recorded cases in the published comparison. See Requirements and acceptance, Functional parity matrix.

**Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned image, recorded on one host; process sign-off items remain open, and it makes no claim about other VistA instances.

**Next technical decision.** Choose the IFCAP Tier 3 option that supplies the first write-path proof (M-03).

## Defined scope of delivery

The boundary is all VistA functions and their data, with migration or signed retirement of obsolete paths under FBR-04.

### Project and representative sample

![Measured routines in the VistA export, by domain and ranked package, with packages outside the ranking grouped within each domain.](charts/5-routines-by-domain.svg)

*Measured routines in the VistA export, by domain and ranked package, with packages outside the ranking grouped within each domain.*

| Bar| Value| Unit| What it means|
| -------------| ----:| ------| --------------------|
| Revenue, Billing & Supply| 1,640| Routines| IFCAP|
| Revenue, Billing & Supply| 789| Routines| Accounts Receivable|
| Revenue, Billing & Supply| 220| Routines| E Claims Management Engine|
| Revenue, Billing & Supply| 140| Routines| Remote Order Entry System|
| Revenue, Billing & Supply| 50| Routines| Generic Code Sheet|
| Revenue, Billing & Supply| 8,211| Routines| Outside the ranking|
| Clinical Care & Orders| 1,830| Routines| Scheduling|
| Clinical Care & Orders| 1,433| Routines| Order Entry / Results Reporting (CPRS)|
| Clinical Care & Orders| 287| Routines| General Medical Record - Vitals|
| Clinical Care & Orders| 147| Routines| Dental|
| Clinical Care & Orders| 90| Routines| Occurrence Screen|
| Clinical Care & Orders| 95| Routines| Problem List|
| Clinical Care & Orders| 9,591| Routines| Outside the ranking|
| Infrastructure & Integration| 188| Routines| Patient Data Exchange|
| Infrastructure & Integration| 125| Routines| Clinical Info Resource Network|
| Infrastructure & Integration| 48| Routines| List Manager|
| Infrastructure & Integration| 8,857| Routines| Outside the ranking|
| Pharmacy & Diagnostics| 143| Routines| CMOP|
| Pharmacy & Diagnostics| 121| Routines| Pharmacy Benefits Management|
| Pharmacy & Diagnostics| 5,616| Routines| Outside the ranking|

| Attribute| Value| Source|
| ---| ---| ---|
| Delivery| All VistA from MUMPS to Rust, ending with M retired| Programme design|
| Routine population| 4,192,997 lines of M in 39,621 routines across 175 `Routines/` folders| Plan scope inventory|
| Global exports| 3,155 exports in 125 `Globals/` folders| Plan scope inventory; the Technical Specification|
| Package inventory| 177 package folders and 205 registered packages| Package census; the Technical Specification|
| Package rows| 206 rows: 174 registered with routines, 29 registered without a folder, 2 registered with globals only, 1 unregistered (`Uncategorized`)| Package census|

The customer's ranking supplies the order and domains at Medium confidence. Package routines and lines are measured. Routine shares are derived from the export total at Medium confidence.

| Rank| Package| Namespaces| Domain| Routines| Lines of M| Share of routines|
| ------| ----------------------------| -------------| -------------------------| ----------| ---------| ---------|
| 1| Scheduling| SD\|SC| Clinical Care & Orders| 1,830| 225,049| 4.62%|
| 2| Order Entry / Results Reporting (CPRS)| OR\|OCX| Clinical Care & Orders| 1,433| 195,629| 3.62%|
| 3| IFCAP| PRC\|PRX| Revenue, Billing & Supply| 1,640| 118,645| 4.14%|
| 4| Accounts Receivable| PRCA\|RC| Revenue, Billing & Supply| 789| 104,356| 1.99%|
| 5| General Medical Record - Vitals| GMRV\|GMV| Clinical Care & Orders| 287| 16,700| 0.72%|
| 6| E Claims Management Engine| BPS| Revenue, Billing & Supply| 220| 35,964| 0.56%|
| 7| Patient Data Exchange| VAQ| Infrastructure & Integration| 188| 16,372| 0.47%|
| 8| CMOP| PSX| Pharmacy & Diagnostics| 143| 11,307| 0.36%|
| 9| Clinical Info Resource Network| RG| Infrastructure & Integration| 125| 11,076| 0.32%|
| 10| Dental| DENT| Clinical Care & Orders| 147| 12,561| 0.37%|
| 11| Pharmacy Benefits Management| PSU| Pharmacy & Diagnostics| 121| 14,288| 0.31%|
| 12| Remote Order Entry System| RMPF| Revenue, Billing & Supply| 140| 8,332| 0.35%|
| 13| Occurrence Screen| QAO| Clinical Care & Orders| 90| 4,884| 0.23%|
| 14| Problem List| GMPL| Clinical Care & Orders| 95| 10,835| 0.24%|
| 15| Generic Code Sheet| GEC| Revenue, Billing & Supply| 50| 2,866| 0.13%|
| 16| List Manager| VALM| Infrastructure & Integration| 48| 3,064| 0.12%|

The ranked population holds 7,346 routines and 791,928 lines of M. The chart covers that population and the measured routines outside the ranking.

The domain totals are derived from the package census at Medium confidence. Packages without a routine population have no measured size.

| Domain| Packages| Measured| No folder on disk| Globals only| Routines| Lines of M|
| --------------| ------| ------| --------| -------| ------| -------|
| Revenue, Billing & Supply| 16| 14| 2| 0| 8,211| 955,373|
| Clinical Care & Orders| 49| 40| 9| 0| 9,591| 950,003|
| Infrastructure & Integration| 106| 90| 14| 2| 8,857| 908,467|
| Pharmacy & Diagnostics| 19| 15| 4| 0| 5,616| 587,226|

The largest packages appear below, largest lines of M first; the CSV holds 190 rows ([data/5-packages-outside-ranking.csv](data/5-packages-outside-ranking.csv)).

| Package| Function| Domain| Routines| Lines of M|
| ----------------------------------| ----------------------------| -------------------| ----------| ---------|
| AUTOMATED INFO COLLECTION SYS| Automates information collection.| Revenue, Billing & Supply| 3,147| 410,451|
| INTEGRATED BILLING| Supports integrated billing.| Revenue, Billing & Supply| 2,515| 311,431|
| REGISTRATION| Registers patients.| Clinical Care & Orders| 2,184| 220,202|
| LAB SERVICE| Supports clinical laboratory services.| Pharmacy & Diagnostics| 1,370| 121,593|
| OUTPATIENT PHARMACY| Supports prescription workflows for outpatients.| Pharmacy & Diagnostics| 907| 119,977|
| VA FILEMAN| Provides database management for VistA.| Infrastructure & Integration| 861| 95,215|
| AUTOMATED MED INFO EXCHANGE| Automates exchange of medical information.| Infrastructure & Integration| 1,011| 92,808|
| KERNEL| Provides shared VistA platform services, including task queueing.| Infrastructure & Integration| 940| 91,029|
| IMAGING| Supports clinical imaging.| Pharmacy & Diagnostics| 580| 85,908|
| LEXICON UTILITY| Provides shared clinical terminology reference data.| Infrastructure & Integration| 545| 84,493|
| NURSING SERVICE| Supports nursing service workflows.| Clinical Care & Orders| 922| 76,940|
| CLINICAL REMINDERS| Provides reminders for clinical care.| Clinical Care & Orders| 523| 75,737|
| DRG GROUPER| Assigns diagnosis-related groups.| Infrastructure & Integration| 508| 66,375|
| DIETETICS| Supports dietetics workflows.| Clinical Care & Orders| 636| 64,678|
| TEXT INTEGRATION UTILITIES| Integrates text for clinical documentation.| Clinical Care & Orders| 548| 58,842|
| MENTAL HEALTH| Supports mental health care workflows.| Clinical Care & Orders| 646| 56,892|
| ONCOLOGY| Supports oncology workflows.| Clinical Care & Orders| 502| 56,426|
| INPATIENT MEDICATIONS| Supports medication workflows for inpatients.| Pharmacy & Diagnostics| 581| 56,410|
| PCE PATIENT CARE ENCOUNTER| Records patient care encounters.| Clinical Care & Orders| 477| 56,129|
| RADIOLOGY/NUCLEAR MEDICINE| Supports radiology and nuclear medicine workflows.| Pharmacy & Diagnostics| 516| 55,689|
| PROSTHETICS| Supports prosthetics workflows.| Revenue, Billing & Supply| 488| 47,943|
| CLINICAL CASE REGISTRIES| Maintains registries of clinical cases.| Clinical Care & Orders| 247| 46,386|
| PAID| not stated| Revenue, Billing & Supply| 462| 43,339|
| FEE BASIS| Supports fee-basis administration.| Revenue, Billing & Supply| 469| 42,939|
| PHARMACY DATA MANAGEMENT| Manages pharmacy data.| Pharmacy & Diagnostics| 381| 42,260|

IFCAP, the purchasing and stock-control package including the Generic Inventory Package (GIP), has 1,640 routines and 118,645 lines of M. Its planning population is distinct from its package inventory.

| Attribute| Value| Source|
| ---| ---| ---|
| Classified IFCAP options| 619 type-R options in 18 work packages| Plan work-package register|
| Classified population union| 787 distinct closure routines and 66,894 lines of M| Plan option and work-package registers|
| Outside classification| 416 non-type-R rows of 1,035 PRC-prefixed options: 155 action, 261 other types; no tier| Option inventory; plan tier reconciliation|

IFCAP was chosen as the representative sample in consultation with the client.

**What carries over.** Golden captures record original behaviour for comparison. The capture method and verdict vocabulary apply to later options. In IFCAP an option's tier comes from the hardest feature on its exercised path, not every feature in a named routine. Namespace families and dependencies show how to organise work within a package. These techniques do not establish parity for another option, package or facility. The Rust facility layer, write-path method, interface switches, data move and M retirement remain design intent at Low confidence.

### Basis of scope

The plan orders options by the behaviour each needs to reproduce. A tier is a class of option behaviour, not a package size.

| Attribute| Value| Source|
| --------| -------------------------------| ------------|
| Tier 1| 71 options; 104 distinct routines; 10,388 lines of M. Read-only dialogue is demonstrated on one option. Read paths go first.| Plan tier register; Requirements and acceptance, Functional parity matrix|
| Tier 2| 218 options; 297 distinct routines; 26,163 lines of M. Templates, date prompts, queues and screen control need the Rust facility layer. Not demonstrated; follows the read paths.| Plan tier register|
| Tier 3| 330 options; 551 distinct routines; 46,034 lines of M. Writes, remote procedures, HL7 drivers or background jobs need write-path proof. Rollout follows Tier 2 acceptance and M-03.| Plan tier register|

Tier closures overlap. See How each figure was measured for the distinction between these counts and the classified population union.

### Exhaustively in scope

| Phase| Domain| Ranked packages in customer order|
| ---| ---| ---|
| IFCAP sample| Revenue, Billing & Supply| IFCAP|
| Wave 1| Revenue, Billing & Supply| Accounts Receivable; E Claims Management Engine; Remote Order Entry System; Generic Code Sheet|
| Wave 2| Clinical Care & Orders| Scheduling; Order Entry / Results Reporting (CPRS); General Medical Record - Vitals; Dental; Occurrence Screen; Problem List|
| Wave 3| Infrastructure & Integration| Patient Data Exchange; Clinical Info Resource Network; List Manager|
| Wave 4| Pharmacy & Diagnostics| CMOP; Pharmacy Benefits Management|

Every package outside the ranking is in scope, whether or not the export contains a routine population for it. Project and representative sample owns the full inventory.

IFCAP includes GIP and the work packages named in Work breakdown structure. It also includes the unclassified options and routines no classified closure reaches. These paths and any approved set-asides form the residual M scope at pilot cut-over. M serves them until they are classified and accepted in Rust, or retired under FBR-04. No proof is claimed before that disposition.

**Done.** The named reviewer records acceptance of the moved package under FR-CLASS-01 and, for write paths, FR-CLASS-07. Its data has moved, its residual M scope is empty and M is retired for it. Obsolete packages follow the separate FBR-04 retirement path, with facility sign-off including signed data disposition.

### Served by M until its phase

| Phase| What M keeps serving|
| ---| ---|
| Thin slice| Live sessions, including the purchase-order inquiry. Comparison alone does not switch live routing.|
| IFCAP sample, read paths| Tier 1 read paths, including GIP, until user routing switches.|
| IFCAP sample, remaining tiers| IFCAP paths, including Tier 2 and Tier 3, until switched; residual M scope after pilot cut-over (Implementation sequencing).|
| Domain waves| Via the coexistence bridge: packages awaiting waves; VA FileMan, Kernel and others awaiting ranking; each package's residual M scope.|
| Interfaces| Unswitched entry points (Implementation sequencing, interface switch order).|
| Data off M| Each package's data until its writer switch (Migration strategy).|
| M retirement| None once the facility retires M.|

### Explicitly out of scope

| Exclusion| What it means| What a reader may not conclude|
| ---| ---| ---|
| Hosting moves| The programme changes the application, not its hosting platform.| A Rust cut-over does not approve a hosting change.|
| New capability or user-interface redesign| The application reproduces existing behaviour. FBR-08 to FBR-10 are conditional intended differences, in scope when the customer confirms them.| A port is not permission to redesign screens or introduce other capabilities, including barcode or RFID scanning.|
| Replacement by another VA programme| The customer decides the disposition of any overlapping package.| This plan does not decide what another programme replaces.|
| Regional and national views under FBR-12| The common inventory status record is in scope; the views are follow-on work.| Publishing the record does not deliver those views.|
| Data-phase follow-on artefacts| The data dictionary, entity-relationship diagram, data-flow diagram, target data model and data migration plan follow separately.| A defined data gate does not mean the data design is specified or the move approved.|

### Decisions that change scope

| Decision| Effect| Who decides|
| ---| ---| ---|
| First write-path proof| M-03 establishes which write behaviour the method can prove before Tier 3 rollout.| Customer's named reviewer|
| Intended behaviour differences| Confirm FBR-08 to FBR-10 before their acceptance evidence is used.| Customer|
| Obsolete package or path| Remove it from porting scope only through FBR-04 sign-off, including data disposition.| Facility|
| Domain order and later ranking| Change the domain order or place packages that are awaiting ranking.| Customer|
| Residual M scope| Approve the paths that stay on M at each pilot cut-over.| Customer's named reviewer per pilot facility|

## Engineering backlog

An epic groups work with one delivery outcome. Package epics sit alongside the shared work that makes facility adoption possible.

```mermaid
xychart-beta horizontal
    title "Programme backlog epics by area"
    accTitle: The programme backlog groups work into package delivery, cross-cutting work, interfaces and M retirement.
    x-axis "Epic area" ["Package epics (16)", "Cross-cutting epics (14)", "Interface epics (6)", "Retirement epic (1)"]
    y-axis "Epic count" 0 --> 16
    bar [16, 14, 6, 1]
```

*The programme backlog groups work into package delivery, cross-cutting work, interfaces and M retirement.*

| Bar| Value| Unit| What it means|
| ---| --:| ---| ---|
| Package epics| 16| epics| EP-PKG-01 to EP-PKG-16|
| Cross-cutting epics| 14| epics| EP-X-01 to EP-X-14|
| Interface epics| 6| epics| EP-IF-01 to EP-IF-06|
| Retirement epic| 1| epic| EP-RET-01|

The epics are design intent at Low confidence. Further package epics await ranking. Facility onboarding spans phases. EP-X-08 to EP-X-10 apply to write paths after customer confirmation.

| Epic| What it delivers| Phase| Domain or rule|
| ---| ---| ---| ---|
| EP-PKG-01| Scheduling in Rust| Domain wave 2| Clinical Care & Orders|
| EP-PKG-02| Order Entry / Results Reporting (CPRS) in Rust| Domain wave 2| Clinical Care & Orders|
| EP-PKG-03| IFCAP — decomposes into the 18 WP-IFCAP epics| IFCAP sample, read paths; IFCAP sample, remaining tiers| Revenue, Billing & Supply|
| EP-PKG-04| Accounts Receivable in Rust| Domain wave 1| Revenue, Billing & Supply|
| EP-PKG-05| General Medical Record - Vitals in Rust| Domain wave 2| Clinical Care & Orders|
| EP-PKG-06| E Claims Management Engine in Rust| Domain wave 1| Revenue, Billing & Supply|
| EP-PKG-07| Patient Data Exchange in Rust| Domain wave 3| Infrastructure & Integration|
| EP-PKG-08| CMOP in Rust| Domain wave 4| Pharmacy & Diagnostics|
| EP-PKG-09| Clinical Info Resource Network in Rust| Domain wave 3| Infrastructure & Integration|
| EP-PKG-10| Dental in Rust| Domain wave 2| Clinical Care & Orders|
| EP-PKG-11| Pharmacy Benefits Management in Rust| Domain wave 4| Pharmacy & Diagnostics|
| EP-PKG-12| Remote Order Entry System in Rust| Domain wave 1| Revenue, Billing & Supply|
| EP-PKG-13| Occurrence Screen in Rust| Domain wave 2| Clinical Care & Orders|
| EP-PKG-14| Problem List in Rust| Domain wave 2| Clinical Care & Orders|
| EP-PKG-15| Generic Code Sheet in Rust| Domain wave 1| Revenue, Billing & Supply|
| EP-PKG-16| List Manager in Rust| Domain wave 3| Infrastructure & Integration|
| EP-X-01| Write-path parity method| IFCAP sample, remaining tiers| FR-CLASS-07|
| EP-X-02| Common application code base and facility configuration| Cross-phase| FBR-01, FBR-04|
| EP-X-03| Facility version ingest| Cross-phase| FBR-03|
| EP-X-04| Difference register| Cross-phase| FBR-04|
| EP-X-05| Facility parity proof| Cross-phase| FBR-05|
| EP-X-06| Cut-over control; coexistence bridge switches for user routing, interface authority and writer authority| Cross-phase| FBR-02, FBR-05|
| EP-X-07| Facility rollout plan| Cross-phase| FBR-06, FBR-07|
| EP-X-08| Common catalog entry| IFCAP sample, remaining tiers; Domain waves| FBR-08|
| EP-X-09| Process step guards| IFCAP sample, remaining tiers; Domain waves| FBR-09|
| EP-X-10| Split-purchase flag| IFCAP sample, remaining tiers; Domain waves| FBR-10|
| EP-X-11| Module interface contracts| Interfaces| FBR-11|
| EP-X-12| Inventory status record| IFCAP sample, remaining tiers; Domain waves| FBR-12|
| EP-X-13| Rust facility layer, including TaskMan queueing| IFCAP sample, remaining tiers| Shared facilities|
| EP-X-14| Writable globals adapter during coexistence; Rust-owned store and data move| Cross-phase; Data off M| Writer authority|
| EP-IF-01| RPC Broker adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-02| HL7 adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-03| VistALink adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-04| Web services adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-05| MailMan adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-06| TaskMan adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-RET-01| M retirement per facility| M retirement| Programme|

**IFCAP stories.** Each classified option has one story. Of those stories, 618 use `ST-<family>-<IEN>`; only OPTION 10270 uses `INC-1`. The four security stories are not option rows.

| IFCAP wave| Tier 1| Tier 2| Tier 3| Option stories|
| ---| ---| ---| ---| ---|
| IFCAP wave 1| 14| 58| 121| 193|
| IFCAP wave 2| 30| 83| 116| 229|
| IFCAP wave 3| 9| 40| 45| 94|
| IFCAP wave 4| 2| 4| 8| 14|
| IFCAP wave 5| 16| 33| 40| 89|
| Total| [Basis of scope](#basis-of-scope)| [Basis of scope](#basis-of-scope)| [Basis of scope](#basis-of-scope)| 619|

Gate order; the CSV holds 623 stories ([data/5-backlog.csv](data/5-backlog.csv)).

| Story| Delivery gate| Criterion|
| ---| ---| ---|
| INC-1| Conditional delivery-order increment for OPTION 10270. Once the missing cross-reference is supplied, build the fixture, capture validator and inquiry, then record and compare its cases. The criterion records the closed baseline gate, not acceptance.| AC-INC-1-05|
| SEC-06| Prove the required key check on the display path.| AC-WP-IFCAP-PRCH|
| SEC-11| Prove recording integrity against an independent trust root.| AC-WP-IFCAP-PRCH|
| SEC-12| Check that the store has the required global roots.| AC-WP-IFCAP-PRCH|
| SEC-13| Retain the engineering boundary of the loopback bridge.| AC-WP-IFCAP-PRCH|

## Effort estimation

Only IFCAP work packages receive a relative size class. Other packages have inventory sizes in Defined scope of delivery, not delivery size classes.

```mermaid
xychart-beta horizontal
    title "IFCAP work packages by size class"
    accTitle: IFCAP work packages by size class.
    x-axis "Size class" ["XL (3)", "L (4)", "M (5)", "S (6)"]
    y-axis "IFCAP work packages" 0 --> 6
    bar [3, 4, 5, 6]
```

*IFCAP work packages by size class.*

| Bar| Value| Unit| What it means|
| ---| --:| ---| ---|
| XL| 3| IFCAP work packages| Largest relative band|
| L| 4| IFCAP work packages| Large relative band|
| M| 5| IFCAP work packages| Medium relative band|
| S| 6| IFCAP work packages| Small relative band|

The bands are derived from the plan’s base ranking at Medium confidence, calibrated on one record. `WP-IFCAP-PRCM` ranks S without a measured closure, at Low confidence. The Evidence appendix distinguishes the rank rule from its line-count check.

| Work package| Size class| Tier 1| Tier 2| Tier 3|
| ---| ---| ---| ---| ---|
| WP-IFCAP-PRC1| S| 0| 2| 0|
| WP-IFCAP-PRC2| S| 0| 0| 1|
| WP-IFCAP-PRC5| S| 1| 0| 0|
| WP-IFCAP-PRCA| XL| 11| 22| 17|
| WP-IFCAP-PRCB| L| 5| 28| 19|
| WP-IFCAP-PRCD| M| 1| 5| 6|
| WP-IFCAP-PRCE| L| 1| 2| 11|
| WP-IFCAP-PRCF| L| 18| 14| 39|
| WP-IFCAP-PRCG| M| 1| 1| 6|
| WP-IFCAP-PRCH| XL| 14| 58| 121|
| WP-IFCAP-PRCM| S| 4| 0| 0|
| WP-IFCAP-PRCN| M| 1| 11| 23|
| WP-IFCAP-PRCO| M| 0| 4| 1|
| WP-IFCAP-PRCP| XL| 5| 46| 49|
| WP-IFCAP-PRCR| S| 0| 1| 0|
| WP-IFCAP-PRCS| L| 7| 23| 28|
| WP-IFCAP-PRCT| S| 2| 1| 7|
| WP-IFCAP-PRCV| M| 0| 0| 2|

## Work breakdown structure

The work divides by domain and package. Interfaces, data, facility onboarding and retirement cross those package boundaries.

```mermaid
flowchart LR
    programme["<nobr>VistA modernisation<br/>programme (M→Rust)</nobr>"]
    programme --- sample["<nobr>IFCAP sample (M→Rust)</nobr>"]
    programme --- revenue["<nobr>Revenue, Billing & Supply<br/>(M→Rust)</nobr>"]
    programme --- clinical["<nobr>Clinical Care & Orders<br/>(M→Rust)</nobr>"]
    programme --- infrastructure["<nobr>Infrastructure & Integration<br/>(M→Rust)</nobr>"]
    programme --- pharmacy["<nobr>Pharmacy & Diagnostics<br/>(M→Rust)</nobr>"]
    programme --- unranked["<nobr>Packages outside the ranking (M)</nobr>"]
    programme --- interfaces["<nobr>Interfaces (M→Rust)</nobr>"]
    programme --- data["Data (M→Rust)"]
    programme --- onboarding["<nobr>Facility onboarding (new)</nobr>"]
    programme --- retirement["M retirement (M)"]

    revenue --- revenuePackages["<nobr>Ranked revenue packages (M→Rust)<br/>IFCAP<br/>Accounts Receivable<br/>E Claims Management Engine<br/>Remote Order Entry System<br/>Generic Code Sheet</nobr>"]
    clinical --- clinicalPackages["<nobr>Ranked clinical packages (M→Rust)<br/>Scheduling<br/>Order Entry / Results Reporting (CPRS)<br/>General Medical Record - Vitals<br/>Dental<br/>Occurrence Screen<br/>Problem List</nobr>"]
    infrastructure --- infrastructurePackages["<nobr>Ranked integration packages (M→Rust)<br/>Patient Data Exchange<br/>Clinical Info Resource Network<br/>List Manager</nobr>"]
    pharmacy --- pharmacyPackages["<nobr>Ranked pharmacy packages (M→Rust)<br/>CMOP<br/>Pharmacy Benefits Management</nobr>"]

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    classDef proposedM fill:#FFFFFF,stroke:#E69F00,color:#333333,stroke-dasharray:6 4
    class programme,sample,revenue,clinical,infrastructure,pharmacy,revenuePackages,clinicalPackages,infrastructurePackages,pharmacyPackages sharedSide
    class unranked mSide
    class interfaces,data proposedShared
    class onboarding proposedRust
    class retirement proposedM
```

*The programme groups ranked packages by domain, shows IFCAP as the sample and separates the work that crosses domains.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| VistA modernisation programme (M→Rust)| Delivery boundary| Moves or retires packages| M→Rust| All phases|
| IFCAP sample (M→Rust)| First package| Proves the method| M→Rust| IFCAP sample|
| Revenue, Billing & Supply (M→Rust)| Ranking domain| Groups ranked packages| M→Rust| Domain wave 1|
| Clinical Care & Orders (M→Rust)| Ranking domain| Groups ranked packages| M→Rust| Domain wave 2|
| Infrastructure & Integration (M→Rust)| Ranking domain| Groups ranked packages| M→Rust| Domain wave 3|
| Pharmacy & Diagnostics (M→Rust)| Ranking domain| Groups ranked packages| M→Rust| Domain wave 4|
| Packages outside the ranking (M)| Awaiting ranking| Moves or retires under the same gates| M until assigned| Not assigned|
| Interfaces (M→Rust)| Cross-cutting stream| Switches entry-point serving sides| M→Rust| Interfaces|
| Data (M→Rust)| Cross-cutting stream| Switches the writer of record| M→Rust| Data off M|
| Facility onboarding (new)| Cross-cutting stream| Prepares facility proof and configuration| Rust (new)| Cross-phase|
| M retirement (M)| Cross-cutting stream| Withdraws M service| M| M retirement|
| Ranked revenue packages (M→Rust)| Package group| IFCAP; Accounts Receivable; E Claims Management Engine; Remote Order Entry System; Generic Code Sheet| M→Rust| IFCAP sample; domain wave 1|
| Ranked clinical packages (M→Rust)| Package group| Scheduling; Order Entry / Results Reporting (CPRS); General Medical Record - Vitals; Dental; Occurrence Screen; Problem List| M→Rust| Domain wave 2|
| Ranked integration packages (M→Rust)| Package group| Patient Data Exchange; Clinical Info Resource Network; List Manager| M→Rust| Domain wave 3|
| Ranked pharmacy packages (M→Rust)| Package group| CMOP; Pharmacy Benefits Management| M→Rust| Domain wave 4|

```mermaid
flowchart LR
    accTitle: IFCAP work packages grouped by IFCAP waves 1 to 3.
    ifcap(["IFCAP (M→Rust)"])
    wave1(["IFCAP wave 1 (M→Rust)"])
    wave2(["IFCAP wave 2 (M→Rust)"])
    wave3(["IFCAP wave 3 (M→Rust)"])
    prch["WP-IFCAP-PRCH (M→Rust)"]
    prcf["WP-IFCAP-PRCF (M→Rust)"]
    prco["WP-IFCAP-PRCO (M→Rust)"]
    prcs["WP-IFCAP-PRCS (M→Rust)"]
    prcb["WP-IFCAP-PRCB (M→Rust)"]
    prcp["WP-IFCAP-PRCP (includes GIP)<br/>(M→Rust)"]
    prcv["WP-IFCAP-PRCV (M→Rust)"]
    prce["WP-IFCAP-PRCE (M→Rust)"]
    prcg["WP-IFCAP-PRCG (M→Rust)"]
    prc5["WP-IFCAP-PRC5 (M→Rust)"]
    prcd["WP-IFCAP-PRCD (M→Rust)"]

    ifcap --- wave1
    ifcap --- wave2
    ifcap --- wave3
    wave1 --- prch
    wave2 --- prcf
    wave2 --- prcs
    wave2 --- prcp
    wave3 --- prco
    wave3 --- prcb
    wave3 --- prcv
    wave3 --- prce
    wave3 --- prcg
    wave3 --- prc5
    wave3 --- prcd

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333;
    classDef grouping stroke-width:2px,font-weight:bold;
    class ifcap,wave1,wave2,wave3,prch,prcf,prco,prcs,prcb,prcp,prcv,prce,prcg,prc5,prcd sharedSide
    class ifcap,wave1,wave2,wave3 grouping
```

*IFCAP work packages grouped by IFCAP waves 1 to 3.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| IFCAP (M→Rust)| Sample package| Groups option families| M→Rust| IFCAP sample|
| IFCAP wave 1 (M→Rust)| Work-package group| Groups delivery families| M→Rust| IFCAP sample|
| IFCAP wave 2 (M→Rust)| Work-package group| Groups delivery families| M→Rust| IFCAP sample|
| IFCAP wave 3 (M→Rust)| Work-package group| Groups delivery families| M→Rust| IFCAP sample|
| WP-IFCAP-PRCH (M→Rust)| Option family| Purchasing and display| M→Rust| IFCAP wave 1|
| WP-IFCAP-PRCF (M→Rust)| Option family| Site context and prompts| M→Rust| IFCAP wave 2|
| WP-IFCAP-PRCS (M→Rust)| Option family| Control-point activity| M→Rust| IFCAP wave 2|
| WP-IFCAP-PRCP (includes GIP) (M→Rust)| Option family| Supply and inventory| M→Rust| IFCAP wave 2|
| WP-IFCAP-PRCO (M→Rust)| Option family| Grouped by entry prefix| M→Rust| IFCAP wave 3|
| WP-IFCAP-PRCB (M→Rust)| Option family| Grouped by entry prefix| M→Rust| IFCAP wave 3|
| WP-IFCAP-PRCV (M→Rust)| Option family| Grouped by entry prefix| M→Rust| IFCAP wave 3|
| WP-IFCAP-PRCE (M→Rust)| Option family| Consumer family| M→Rust| IFCAP wave 3|
| WP-IFCAP-PRCG (M→Rust)| Option family| Consumer family| M→Rust| IFCAP wave 3|
| WP-IFCAP-PRC5 (M→Rust)| Option family| Consumer family| M→Rust| IFCAP wave 3|
| WP-IFCAP-PRCD (M→Rust)| Option family| Consumer family| M→Rust| IFCAP wave 3|

```mermaid
flowchart LR
    ifcap["IFCAP (M→Rust)"]
    wave4["IFCAP wave 4 (M→Rust)"]
    wave5["IFCAP wave 5 (M→Rust)"]
    prct["WP-IFCAP-PRCT (M→Rust)"]
    prc1["WP-IFCAP-PRC1 (M→Rust)"]
    prc2["WP-IFCAP-PRC2 (M→Rust)"]
    prcr["WP-IFCAP-PRCR (M→Rust)"]
    prca["WP-IFCAP-PRCA (M→Rust)"]
    prcm["WP-IFCAP-PRCM (M→Rust)"]
    prcn["WP-IFCAP-PRCN (M→Rust)"]

    ifcap --- wave4
    ifcap --- wave5
    wave4 --- prct
    wave4 --- prc1
    wave4 --- prc2
    wave4 --- prcr
    wave5 --- prca
    wave5 --- prcm
    wave5 --- prcn

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef compactLabel font-size:14px
    class ifcap,wave4,wave5,prct,prc1,prc2,prcr,prca,prcm,prcn sharedSide
    class ifcap,wave4,wave5,prct,prc1,prc2,prcr,prca,prcm,prcn compactLabel
```

*IFCAP work packages grouped by IFCAP waves 4 and 5.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| IFCAP (M→Rust)| Sample package| Groups option families| M→Rust| IFCAP sample|
| IFCAP wave 4 (M→Rust)| Work-package group| Groups delivery families| M→Rust| IFCAP sample|
| IFCAP wave 5 (M→Rust)| Work-package group| Groups delivery families| M→Rust| IFCAP sample|
| WP-IFCAP-PRCT (M→Rust)| Option family| Serves PRCP| M→Rust| IFCAP wave 4|
| WP-IFCAP-PRC1 (M→Rust)| Option family| Self-contained family| M→Rust| IFCAP wave 4|
| WP-IFCAP-PRC2 (M→Rust)| Option family| Self-contained family| M→Rust| IFCAP wave 4|
| WP-IFCAP-PRCR (M→Rust)| Option family| Self-contained family| M→Rust| IFCAP wave 4|
| WP-IFCAP-PRCA (M→Rust)| Option family| Mapped by option name| M→Rust| IFCAP wave 5|
| WP-IFCAP-PRCM (M→Rust)| Option family| Unresolved entry routines| M→Rust| IFCAP wave 5|
| WP-IFCAP-PRCN (M→Rust)| Option family| Mapped by option name| M→Rust| IFCAP wave 5|

The closure is the routine set attributed to a family. Each row counts its own closure, so rows can share routines. Project and representative sample holds the deduplicated population.

| Work package| IFCAP wave| Options| Closure routines| Lines of M|
| ---| ---| ---| ---| ---|
| WP-IFCAP-PRCH| 1| 193| 243| 22,944|
| WP-IFCAP-PRCF| 2| 71| 138| 9,882|
| WP-IFCAP-PRCS| 2| 58| 85| 6,916|
| WP-IFCAP-PRCP| 2| 100| 208| 14,792|
| WP-IFCAP-PRCO| 3| 5| 15| 1,654|
| WP-IFCAP-PRCB| 3| 52| 56| 3,985|
| WP-IFCAP-PRCV| 3| 2| 4| 837|
| WP-IFCAP-PRCE| 3| 14| 65| 5,109|
| WP-IFCAP-PRCG| 3| 8| 17| 1,042|
| WP-IFCAP-PRC5| 3| 1| 1| 211|
| WP-IFCAP-PRCD| 3| 12| 11| 895|
| WP-IFCAP-PRCT| 4| 10| 11| 340|
| WP-IFCAP-PRC1| 4| 2| 1| 26|
| WP-IFCAP-PRC2| 4| 1| 1| 118|
| WP-IFCAP-PRCR| 4| 1| 3| 193|
| WP-IFCAP-PRCA| 5| 50| 74| 12,578|
| WP-IFCAP-PRCM| 5| 4| 0| 0|
| WP-IFCAP-PRCN| 5| 35| 35| 1,722|

**Partition rule.** In the measured IFCAP population, a four-character prefix beginning `PRC` or `PRX` sets the family. The registered entry routine places 574 options. Where its prefix does not qualify, the option name's first whitespace-delimited word places the other 45. If the registry cannot supply an entry routine, the first routine in the closure list is tested before the name. No measured option uses this fallback. Unmatched identified options go to `PRC-OTHER`; records without identifiers stay unassigned. Neither occurs here. Defined scope of delivery describes the unclassified option rows.

## Work dependency matrix

A static reference joins a caller to a routine its source names. Where an earlier package references a later one, the link informs coexistence, not order.

```mermaid
flowchart LR
    scheduling["Scheduling (M)"]
    orderEntry["Order Entry<br/>Results Reporting (M)"]
    ifcap["IFCAP (M)"]
    receivable["Accounts<br/>Receivable (M)"]
    vitals["General Medical<br/>Record - Vitals (M)"]
    claims["E Claims<br/>Management Engine (M)"]
    cmop["CMOP (M)"]
    problemList["Problem List (M)"]
    codeSheet["Generic Code<br/>Sheet (M)"]
    listManager["<br/><br/>List Manager (M)<br/><br/><br/>"]
    otherRanked["Other ranked<br/>packages (M)"]
    outsideRanking["<br/><br/><br/><br/>Packages outside<br/>the ranking (M)<br/><br/><br/><br/><br/>"]

    scheduling -->|228| listManager
    orderEntry -->|78| listManager
    ifcap -->|44| listManager
    ifcap -->|6| codeSheet
    ifcap -->|2| orderEntry
    receivable -->|159| listManager
    claims -->|61| listManager
    claims -->|1| cmop
    claims -->|1| vitals
    problemList -->|21| listManager

    scheduling ==>|4,514| outsideRanking
    orderEntry ==>|3,025| outsideRanking
    ifcap ==>|4,164| outsideRanking
    receivable ==>|2,230| outsideRanking
    vitals ==>|424| outsideRanking
    claims ==>|448| outsideRanking
    cmop ==>|527| outsideRanking
    problemList ==>|314| outsideRanking
    codeSheet ==>|51| outsideRanking
    listManager ==>|83| outsideRanking
    otherRanked ==>|1,630| outsideRanking

    listManager ~~~ otherRanked

    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    class scheduling,orderEntry,ifcap,receivable,vitals,claims,cmop,problemList,codeSheet,listManager,otherRanked,outsideRanking mSide
```

*Thin arrows name links into later waves; heavier arrows group links outside the ranking. Labels count static references, not runtime calls.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| Scheduling (M)| Ranked package| Grouped outgoing references: 4,514.| M| Wave 2|
| Order Entry Results Reporting (M)| Ranked package| Grouped outgoing references: 3,025.| M| Wave 2|
| IFCAP (M)| Ranked package| Grouped outgoing references: 4,164.| M| IFCAP sample|
| Accounts Receivable (M)| Ranked package| Grouped outgoing references: 2,230.| M| Wave 1|
| General Medical Record - Vitals (M)| Ranked package| Grouped outgoing references: 424.| M| Wave 2|
| E Claims Management Engine (M)| Ranked package| Grouped outgoing references: 448.| M| Wave 1|
| CMOP (M)| Ranked package| Grouped outgoing references: 527.| M| Wave 4|
| Problem List (M)| Ranked package| Grouped outgoing references: 314.| M| Wave 2|
| Generic Code Sheet (M)| Ranked package| Grouped outgoing references: 51.| M| Wave 1|
| List Manager (M)| Ranked package| Grouped outgoing references: 83. Receives earlier-wave links from six packages.| M| Wave 3|
| Other ranked packages (M)| Aggregate caller| Patient Data Exchange; Clinical Information Resource Network; Dental; Pharmacy Benefits Management; Remote Order Entry System; Occurrence Screen. Grouped outgoing references: 1,630.| M| Ranked phases|
| Packages outside the ranking (M)| Aggregate callee| 52 recipients: Adverse Reaction Tracking; Authorization Subscription; Automated Information Collection System; Automated Medical Information Exchange; CPT HCPCS Codes; Clinical Case Registries; Clinical Monitoring System; Clinical Procedures; Clinical Reminders; Consult Request Tracking; DRG Grouper; DSS Extracts; Dietetics; Drug Accountability; Engineering; Enrollment Application System; Fee Basis; General Medical Record - IO; Health Data and Informatics; Health Level Seven; Health Summary; Inpatient Medications; Integrated Billing; Kernel; Lab Service; Lexicon Utility; M XML Parser; MailMan; Master Patient Index VistA; Medicine; Mental Health; National Drug File; Nursing Service; ODS; Outpatient Pharmacy; PCE Patient Care Encounter; Pharmacy Data Management; Quality Assurance Integration; RPC Broker; Radiology Nuclear Medicine; Record Tracking; Registration; Run Time Library; Surgery; Text Integration Utility; Toolkit; VA Certified Components - DSSI; VA FileMan; VBECS; VDEF; Web Services Client; Womens Health.| M| Awaiting ranking|
| Scheduling → List Manager| Named link| 228 static references| M export| Later callee|
| Accounts Receivable → List Manager| Named link| 159 static references| M export| Later callee|
| Order Entry Results Reporting → List Manager| Named link| 78 static references| M export| Later callee|
| E Claims Management Engine → List Manager| Named link| 61 static references| M export| Later callee|
| IFCAP → List Manager| Named link| 44 static references| M export| Later callee|
| Problem List → List Manager| Named link| 21 static references| M export| Later callee|
| IFCAP → Generic Code Sheet| Named link| 6 static references| M export| Later callee|
| IFCAP → Order Entry Results Reporting| Named link| 2 static references| M export| Later callee|
| E Claims Management Engine → CMOP| Named link| 1 static reference| M export| Later callee|
| E Claims Management Engine → General Medical Record - Vitals| Named link| 1 static reference| M export| Later callee|

`call-edges.csv` records 193,183 distinct static references across VistA, 84,570 within packages. The [package dependency extract](data/5-package-dependencies.csv) groups 85,284 cross-package references into 1,497 directed pairs. Grouped counts are derived at Medium confidence.

| Caller phase| Callee phase| Static references|
| ---| ---| ---|
| IFCAP sample| Awaiting ranking| 4,164|
| IFCAP sample| Wave 1| 6|
| IFCAP sample| Wave 2| 2|
| IFCAP sample| Wave 3| 44|
| Wave 1| Awaiting ranking| 2,883|
| Wave 1| Wave 2| 1|
| Wave 1| Wave 3| 220|
| Wave 1| Wave 4| 1|
| Wave 2| Awaiting ranking| 8,969|
| Wave 2| Wave 3| 327|
| Wave 3| Awaiting ranking| 721|
| Wave 4| Awaiting ranking| 673|

**Earlier-to-later ranked links.** All ten links follow by reference count; 591 of the 601 references go to List Manager.

| Ranked caller| Ranked callee| Static references|
| ---| ---| ---|
| Scheduling| List Manager| 228|
| Accounts Receivable| List Manager| 159|
| Order Entry Results Reporting| List Manager| 78|
| E Claims Management Engine| List Manager| 61|
| IFCAP| List Manager| 44|
| Problem List| List Manager| 21|
| IFCAP| Generic Code Sheet| 6|
| IFCAP| Order Entry Results Reporting| 2|
| E Claims Management Engine| CMOP| 1|
| E Claims Management Engine| General Medical Record - Vitals| 1|

**Links into packages awaiting ranking.** Ranked packages make 17,410 references to the recipients in the outside-ranking node, led by VA FileMan and Kernel. The ten largest links follow, by reference count, with ties by caller and callee. M serves each callee through coexistence until it moves. No dependency changes the customer’s order.

| Ranked caller| Callee outside the ranking| Static references|
| ---| ---| ---|
| IFCAP| VA FileMan| 3,721|
| Scheduling| VA FileMan| 2,374|
| Accounts Receivable| VA FileMan| 1,310|
| Scheduling| Kernel| 1,147|
| Order Entry Results Reporting| Kernel| 1,086|
| Order Entry Results Reporting| VA FileMan| 1,045|
| Scheduling| Registration| 566|
| Accounts Receivable| Kernel| 557|
| CMOP| VA FileMan| 258|
| Occurrence Screen| VA FileMan| 243|

**IFCAP work-package dependencies.** Within the separate IFCAP family population, 705 references form 49 directed pairs among 12 work packages. The [IFCAP dependency extract](data/5-ifcap-dependency-matrix.csv) lists the pairs. The incoming weight sums references; the incoming degree counts distinct callers.

| Work package| Distinct incoming callers| Incoming references|
| ---| ---| ---|
| WP-IFCAP-PRCF| 9| 369|
| WP-IFCAP-PRCS| 9| 170|
| WP-IFCAP-PRCH| 8| 80|
| WP-IFCAP-PRCP| 6| 33|
| WP-IFCAP-PRCE| 4| 17|
| WP-IFCAP-PRCO| 4| 16|
| WP-IFCAP-PRCB| 4| 13|
| WP-IFCAP-PRCT| 1| 3|
| WP-IFCAP-PRC5| 2| 2|
| WP-IFCAP-PRCG| 1| 1|
| WP-IFCAP-PRCV| 1| 1|
| WP-IFCAP-PRCD| 0| 0|

By edge count; the CSV holds 49 rows.

| Calling work package| Referenced work package| References|
| ---| ---| ---|
| WP-IFCAP-PRCH| WP-IFCAP-PRCF| 146|
| WP-IFCAP-PRCE| WP-IFCAP-PRCF| 99|
| WP-IFCAP-PRCB| WP-IFCAP-PRCF| 72|
| WP-IFCAP-PRCH| WP-IFCAP-PRCS| 57|
| WP-IFCAP-PRCE| WP-IFCAP-PRCS| 40|
| WP-IFCAP-PRCF| WP-IFCAP-PRCH| 39|
| WP-IFCAP-PRCB| WP-IFCAP-PRCS| 30|
| WP-IFCAP-PRCH| WP-IFCAP-PRCP| 21|
| WP-IFCAP-PRCG| WP-IFCAP-PRCF| 18|
| WP-IFCAP-PRCF| WP-IFCAP-PRCS| 17|

Six work packages have no pair: `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` and `WP-IFCAP-PRCR`. A further 345 references into unowned namespaces do not form work-package pairs. The first work package that needs a shared utility ports it.

## Implementation sequencing

The whole VistA export moves in phases to per-facility M retirement. Domain waves group packages; interfaces and data move per package and facility. The IFCAP pilot precedes those waves.

```mermaid
flowchart TB
    accTitle: Package waves follow the IFCAP pilot, while each facility uses separate gates for interfaces, data and M retirement.
    THIN["<b>Thin slice (M / Rust)</b><br/>Accepted baseline: M-01"]
    READ["<b>IFCAP sample, read paths (M / Rust)</b><br/>Entry: M-01 and IM-02<br/>Exit: M-02, Tier 1 clauses<br/>for accepted options"]
    WAVES["<b>Domain waves (M / Rust)</b><br/>Wave 1 after M-05 and M-06<br/>Next wave after prior acceptance"]
    REMAIN["<b>IFCAP sample, remaining tiers (M / Rust)</b><br/>Tier 3 rollout: M-03 and M-04<br/>M-05: contract proof, no switch<br/>M-06: pilot routing, then<br/>authorised entry-point switches"]
    LATER["<b>Waves the later ranking sets (M)</b><br/>Conditional; same package gates"]
    INTERFACES["<b>Interfaces (M / Rust)</b><br/>As each later package qualifies,<br/>per entry point and facility,<br/>in interface switch order"]
    DATA["<b>Data off M (M / Rust)</b><br/>Per package and facility; IFCAP after M-06<br/>Data-phase entry gate:<br/>Code including writes and applicable<br/>interfaces accepted in Rust<br/>Follow-on data artefacts accepted<br/>No residual M writer for the file<br/>Prove residual M readers see<br/>authoritative data or defer the file"]
    RETIRE["<b>M retirement (Rust)</b><br/>Every package the facility runs is in Rust<br/>with data moved, or has signed FBR-04<br/>retirement and data disposition<br/>Residual M scope empty;<br/>then record facility decision"]

    THIN --> READ
    READ --> REMAIN
    REMAIN --> WAVES
    REMAIN --> DATA
    WAVES -.-> LATER
    WAVES --> INTERFACES
    LATER -.-> INTERFACES
    INTERFACES --> DATA
    DATA --> RETIRE

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef proposedM fill:#FFFFFF,stroke:#E69F00,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    class THIN sharedSide
    class READ,REMAIN,WAVES,INTERFACES,DATA proposedShared
    class LATER proposedM
    class RETIRE proposedRust
```

*Package waves follow the IFCAP pilot, while each facility uses separate gates for interfaces, data and M retirement.*

| Name| What it is| What it does| M or Rust side| Phase|
| ----------------------| ------------| ------------------------------------| --------------| ----------------|
| Thin slice (M / Rust)| Baseline| Acceptance at M-01| M serves; Rust compared| Thin slice|
| IFCAP sample, read paths (M / Rust)| Tier 1| M-01 and IM-02 to M-02| M serves during proof| IFCAP sample, read paths|
| IFCAP sample, remaining tiers (M / Rust)| Tiers 2 and 3| M-03/M-04 gate rollout; M-05 proves contracts; M-06 switches routing then authorised entry points| M to Rust| IFCAP sample, remaining tiers|
| Domain waves (M / Rust)| Ranked packages| Wave 1 after M-05/M-06; each next wave after prior acceptance| M to Rust| Domain waves|
| Waves the later ranking sets (M)| Conditional waves| Same package gates| M while waiting| Domain waves|
| Interfaces (M / Rust)| Later switches| Interface switch order per entry point, package and facility| M to Rust| Interfaces|
| Data off M (M / Rust)| File writers| Data-phase entry gate per package and facility; IFCAP first| M to Rust| Data off M|
| M retirement (Rust)| Facility exit| Complete retirement entry gate, then recorded facility decision| M withdrawn| M retirement|

No adjacent phases are merged. Gates without recorded evidence are design intent at Low confidence.

| Phase| Covers| Entry gate| Exit gate| Evidence that closes it| Evidence status today|
| -----------| ----------------| -------------------| -------------------------| -------------| ----------------|
| Thin slice| OPTION 1901 purchase-order inquiry| Pinned-image captures and corpus; two identical runs| Named reviewer records M-01 after signing the process points and file-listing rule| Capture and corpus verdicts, recorded suite, acceptance record| Comparison demonstrated; acceptance open|
| IFCAP sample, read paths| Tier 1, including GIP inventory in `WP-IFCAP-PRCP`| M-01, IM-02 and each option's recording before comparison| Every Tier 1 option disposed; reviewer accepts Tier 1 clauses for accepted options only (M-02)| Option verdicts, `AC-WP-IFCAP-*` Tier 1 clauses, set-aside records| Method proven on the inquiry only|
| IFCAP sample, remaining tiers| Tier 2, first Tier 3 write-path proof, Tier 3 rollout, IFCAP interface contracts and pilot cut-over| M-02 for Tier 2 and write-path proof; Tier 2 also needs Rust facility contract tests, including TaskMan queueing. Tier 3 rollout waits on M-03/M-04.| M-05 closes Tier 3 dispositions and accepts IFCAP contract evidence. M-06 covers one pilot per facility type: residual M scope approval, facility parity, routing, then authorised switches in the interface switch order.| Write-path verdicts, contract tests, facility proofs, residual-scope approval| Not demonstrated; needs write-path parity|
| Domain waves| Waves 1 to 4; later-ranked waves conditional and unassigned| Wave 1 needs M-05/M-06; each next wave needs prior acceptance. Each package needs recordings; M serves links into later waves through the coexistence bridge.| Each package accepted under the parity predicate at its pilots. Accept reads before writes, prove writes with FR-CLASS-07 and follow the interface switch order.| Package verdicts and acceptance records| Listed from packages.csv, not sized; customer order is design intent at Medium confidence. No tier assigned.|
| Interfaces| RPC Broker, HL7, VistALink, web services, MailMan and TaskMan entry points as providers and callers move| FBR-11 contract published; accepted Rust provider for inbound, accepted migrating caller for outbound| Passing contract tests and an authorised switch per facility in the interface switch order| Contract tests and compared exchanges| IFCAP catalogued; others at inventory level|
| Data off M| Package FileMan data to Rust-owned store, IFCAP first; shared registries under their owner’s gate; unranked packages after placement| Package code including writes and applicable interfaces accepted in Rust; follow-on data artefacts accepted; no residual M writer for the file. Apply the residual M reader check.| Writer authority switches under Migration strategy; named reviewer accepts and closes the rollback window| Paired checkpoint exports and acceptance record| Gates only; move not demonstrated|
| M retirement| Each facility| Every package it runs is in Rust with data moved, or retired with FBR-04 sign-off and data disposition. Residual M scope is empty.| Facility records M-12 decision| Facility decision record| Design intent|

**Shared gates.**

| Gate| Decision|
| ---| ---|
| Parity predicate| See FR-CLASS-01 and FR-CLASS-07 in Requirements and acceptance, Functional requirements.|
| Option disposition| Acceptance requires a usable recording, passing comparison under the parity predicate and named reviewer approval. The named reviewer records a set-aside only for missing source and names it. This closes the disposition and discharges only a dependent milestone's recording prerequisite. The reviewer still decides milestone acceptance for accepted options. A set-aside is neither acceptance nor MATCH; its work-package criterion clause stays NOT RUN. The option stays in IFCAP's population and residual M scope.|
| Residual M scope| The named reviewer approves paths remaining on M at each package’s pilot cut-over. List set-asides, unclassified options and unreached routines for IFCAP; apply the same method to later packages at their pilots. Only accepted options switch. Identify every residual write target. Block each file with a residual M writer until its path moves and is accepted or retires under FBR-04. Prove residual M readers see authoritative post-switch data or defer the file until they move or retire. Empty scope gates facility retirement.|
| Interface switch order| Per facility and entry point: publish the FBR-11 contract and pass its tests; switch user routing; obtain facility authorisation; switch via the coexistence bridge. Readiness switches nothing. Inbound requires the accepted Rust provider, not external caller migration; outbound requires the accepted migrating caller. Shared transports and registries follow their owner’s phase independently.|
| Writer authority| M is the sole writer until the package data phase; Rust writes through the writable globals adapter. Migration strategy owns the writer switch and fallback.|

**Missing source.** Tier 1 OPTION 10270 cannot be recorded without the file-442 cross-reference, blocking IM-03 and then IM-04. Four Tier 1 options in `WP-IFCAP-PRCM` have no entry-routine file in any package directory, blocking IM-06. Each milestone waits on the option disposition gate. The PRCM register result, “no entry point resolved”, stays distinct from a later accepted comparison or an authorised set-aside.

**Sequence steps.** IFCAP’s domain leads; other domains follow their highest-ranked package. Packages follow customer rank within each domain. See Defined scope of delivery for membership and Work dependency matrix for deferred links.

| Step| Active phases|
| ------| ----------------------------------------------------------------------------------------------|
| 1| Thin slice|
| 2| IFCAP sample, read paths|
| 3| IFCAP sample, remaining tiers: Tier 2 and first Tier 3 write-path proof|
| 4| IFCAP sample, remaining tiers: Tier 3 rollout, contracts and pilot cut-over; Interfaces|
| 5| Domain wave 1, Revenue, Billing & Supply; Interfaces; Data off M, IFCAP first|
| 6| Domain wave 2, Clinical Care & Orders; Interfaces; Data off M|
| 7| Domain wave 3, Infrastructure & Integration; Interfaces; Data off M|
| 8| Domain wave 4, Pharmacy & Diagnostics; Interfaces; Data off M|
| 9| Later-ranked waves (conditional): same code, interface and data gates; FBR-04 obsolete retirement|
| 10| Data off M completes for all moved packages|
| 11| M retirement per facility|

**IFCAP family order.** Step 1 is IM-01; step 2 is the thin slice. Steps 3–4 build and record OPTION 10270 only if its source is supplied (IM-03). In steps 5–14, a family waits for prerequisite families to close the tier, excluding families with no options in it.

| Family step| Families (WP-IFCAP)| Prerequisite|
| ---| ---| ---|
| 5| PRCH| Thin slice and IM-03; IM-02 re-confirms baseline|
| 6| PRCF| PRCH|
| 7| PRCS| PRCF|
| 8| PRCP, including GIP| PRCF and PRCS|
| 9| PRCO, PRCB, PRCV| PRCF, PRCS and PRCP|
| 10| PRCE| Step 9|
| 11| PRCG; PRC5; PRCD| PRCG waits on PRCE; PRC5 on steps 8 and 9; PRCD on PRCS|
| 12| PRCT| PRCP|
| 13| PRC1, PRC2, PRCR| Thin-slice baseline; no family prerequisite|
| 14| PRCA, PRCM, PRCN| No family prerequisite; PRCM follows the missing-source rule|

## Transformation roadmap

Milestones mark the evidence and decisions that unlock work. The shared gates remain in Implementation sequencing.

![Bars show phase order and overlap; diamonds mark programme milestones. The dashed bar marks waves that depend on a later ranking.](charts/5-milestones.svg)

*Bars show phase order and overlap; diamonds mark programme milestones. The dashed bar marks waves that depend on a later ranking.*

| Phase row| First step| Last step|
| ---| ---| ---|
| Thin slice| 1| 1|
| IFCAP read paths| 2| 2|
| IFCAP remaining tiers| 3| 4|
| Domain wave 1| 5| 5|
| Domain wave 2| 6| 6|
| Domain wave 3| 7| 7|
| Domain wave 4| 8| 8|
| Waves the later ranking sets| 9| 9|
| Interfaces| 4| 9|
| Data off M| 5| 10|
| M retirement| 11| 11|

| Milestone| Step| Slot| Phase row|
| ---| ---| ---| ---|
| M-01| 1| 1| Thin slice|
| M-02| 2| 1| IFCAP read paths|
| M-03| 3| 1| IFCAP remaining tiers|
| M-04| 3| 2| IFCAP remaining tiers|
| M-05| 4| 1| IFCAP remaining tiers|
| M-06| 4| 2| IFCAP remaining tiers|
| M-07| 5| 1| Domain wave 1|
| M-08| 6| 1| Domain wave 2|
| M-09| 7| 1| Domain wave 3|
| M-10| 8| 1| Domain wave 4|
| M-11| 5| 1| Data off M|
| M-12| 11| 1| M retirement|

**Programme milestones.** Evidence supports, but never replaces, the named reviewer’s decision.

| ID| Milestone| Evidence that completes it| Waits on| Accepting review| Unlocks|
| -------| ---------------------| -----------------------------------| -----------| --------------| ------------|
| M-01| Thin slice accepted| OPTION 1901 acceptance record| Three process points and file-listing rule signed| Customer's named reviewer| IM-02 and IFCAP read paths|
| M-02| IFCAP Tier 1 read paths closed, including GIP| The closure record covers every Tier 1 option and identifies accepted options and set-asides separately. The reviewer accepts Tier 1 `AC-WP-IFCAP-*` clauses only for accepted options; set-aside clauses stay NOT RUN.| M-01; IM-06| Customer's named reviewer for accepted options| Tier 2; write-path proof|
| M-03| Write-path proof accepted on one IFCAP Tier 3 option| Per-case transcript, return-value and after-state comparisons pass FR-CLASS-07| M-02; EP-X-01| Customer's named reviewer, on technical findings| Tier 3 rollout with M-04; scope decision|
| M-04| IFCAP Tier 2 closed| Every Tier 2 option has an option disposition; accepted ones pass FR-CLASS-01 over the Rust facility layer| M-02; IM-07| Customer's named reviewer| Tier 3 rollout with M-03|
| M-05| IFCAP Tier 3 closed and IFCAP’s interface contracts proven| Disposition for every Tier 3 option. Accepted options require a passing FR-CLASS-07 comparison and named acceptance; set-aside clauses stay NOT RUN. Accepted IFCAP entry-point contract evidence establishes readiness only; no serving-side switch.| M-03, M-04; IM-08| Customer's named reviewer| M-06|
| M-06| IFCAP cut over at one pilot facility per facility type| Per pilot, the named reviewer approves residual M scope. Facility parity proof then passes the parity predicate. User routing switches next, then each authorised entry point switches in the interface switch order. IFCAP is the Rust inbound provider and migrating outbound caller. Only accepted options move; package acceptance stays separate.| M-05| Customer's named reviewer for residual scope; each pilot signs its cut-over and interface switches| Wave 1; IFCAP data phase; wider IFCAP rollout|
| M-07| Wave 1, Revenue, Billing & Supply, accepted| Each wave package passes the parity predicate and is accepted at its pilot facilities| M-06| Customer's named reviewer| Wave 2|
| M-08| Wave 2, Clinical Care & Orders, accepted| Wave package acceptance under the parity predicate| M-07| Customer's named reviewer| Wave 3|
| M-09| Wave 3, Infrastructure & Integration, accepted| Wave package acceptance under the parity predicate| M-08| Customer's named reviewer| Wave 4|
| M-10| Wave 4, Pharmacy & Diagnostics, accepted| Wave package acceptance under the parity predicate| M-09| Customer's named reviewer| Waves the later ranking sets|
| M-11| IFCAP data served from the Rust-owned store at the pilot facilities| Data-phase exit gate: writer authority switches under Migration strategy and the rollback window closes.| M-06; data-phase entry gate, including residual writer check| Customer's named reviewer| Later packages' data phases|
| M-12| M retired at a first facility| Recorded facility retirement decision| M retirement entry gate, including empty residual M scope| Facility retirement decision| Retirement at further facilities|

**IFCAP milestones.** See Requirements and acceptance, Acceptance criteria you sign off on, for criterion states.

| ID| Milestone| Evidence that completes it| Waits on| Accepting review| Unlocks|
| -------| ----------------------| --------------------------------| -------------| --------------| ------------|
| IM-01| Delivery-order gate recorded: OPTION 10270 not started (reached)| Five gate checks and gate record| Nothing| Customer's named reviewer| IM-03|
| IM-02| Baseline re-confirmed| Crate suite, five capture verdicts and corpus verdict line unchanged| M-01| Customer's named reviewer| IM-04|
| IM-03| OPTION 10270 resolved| The file-442 cross-reference enables a usable original recording. Acceptance requires a passing comparison under the parity predicate. An authorised set-aside under the option disposition gate is the alternative.| IM-01; cross-reference or set-aside decision| Customer's named reviewer| IM-04|
| IM-04| WP-IFCAP-PRCH Tier 1 disposed (family step 5)| Option disposition for each option| IM-02, IM-03| Customer's named reviewer| IM-05|
| IM-05| Foundation families PRCF, PRCS and PRCP, including GIP, Tier 1 disposed (family steps 6 to 8)| Option disposition for each option| IM-04| Customer's named reviewer| IM-06|
| IM-06| Every Tier 1 option disposed (family steps 9 to 14)| Disposition for every Tier 1 option. For PRCM, a later accepted comparison once the missing source is supplied, or an authorised set-aside, stays distinct from the register result.| IM-05| Customer's named reviewer| M-02|
| IM-07| IFCAP Tier 2 disposed over Rust facility layer| Option dispositions and passing facility contracts, including TaskMan queueing| M-02; EP-X-13| Customer's named reviewer| M-04|
| IM-08| IFCAP Tier 3 disposed and IFCAP interface evidence recorded| All Tier 3 dispositions follow the M-05 rule: FR-CLASS-07 for accepted options only; set-aside clauses stay NOT RUN. IFCAP entry-point contract tests pass.| M-03, M-04, IM-07| Customer's named reviewer| M-05|

## Migration strategy

These Low-confidence configuration switches change authority per package and facility without reverting code.

```mermaid
flowchart TB
    accTitle: A facility switches accepted options to Rust and restores M service through authorised rollback.
    MServes("M serves (M)")
    Recorded("Recorded (M)")
    RolledBack("Rolled back (M, new)<br/>Configuration restores<br/>user routing and all switched<br/>entry points to M")
    Coexisting("Coexisting (M and Rust)")
    RustServes("Rust serves (Rust)<br/>Accepted options (Rust)<br/>Residual paths (M)<br/>until moved or retired<br/>Entry points switch later<br/>in interface switch order")
    Accepted("Accepted (new)<br/>Routing unchanged<br/>Per facility and package")

    MServes -- "Original behaviour<br/>recorded" --> Recorded
    Recorded -- "Capture published;<br/>Rust compared beside M" --> Coexisting
    Coexisting -- "Option comparison passes<br/>the parity predicate;<br/>named reviewer accepts" --> Accepted
    Accepted -- "1. Residual M scope<br/>approved<br/>2. Facility parity proof<br/>passes the parity predicate<br/>3. Pilot authorises cut-over<br/>4. User routing switches" --> RustServes
    RustServes -- "Review-window rollback<br/>authorised; if writer switched,<br/>data-phase fallback first" --> RolledBack
    RolledBack -- "M service confirmed" --> MServes

    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    classDef proposedM fill:#FFFFFF,stroke:#E69F00,color:#333333,stroke-dasharray:6 4
    classDef labelSpacing line-height:1.1
    class MServes,Recorded mSide
    class Coexisting sharedSide
    class RustServes proposedRust
    class Accepted proposedShared
    class RolledBack proposedM
    class MServes,Recorded,Coexisting,Accepted,RustServes,RolledBack labelSpacing
```

*A facility switches accepted options to Rust and restores M service through authorised rollback.*

| State| Meaning| Entered when| Left when|
| ---| ---| ---| ---|
| M serves (M)| M answers users| Default or restored| Original behaviour captured|
| Recorded (M)| M serves; capture exists| Original behaviour captured| Capture published; Rust comparison begins|
| Coexisting (M and Rust)| M serves during comparison| Published capture compared| Named reviewer accepts options under the parity predicate|
| Accepted (new)| Routing unchanged| Acceptance recorded per facility and package| In order: named reviewer approves residual M scope; facility parity proof passes the parity predicate; pilot authorises cut-over; user routing switches.|
| Rust serves (Rust)| Rust serves accepted options; M serves residual paths| Routing switches; pre-writer review opens| Authorised rollback; data-phase fallback first if writer switched|
| Rolled back (M, new)| M regains routing and all switched entry points| Configuration restored| M service confirmed|

```mermaid
stateDiagram-v2
    direction TB
    state "<nobr><b>M globals authoritative</b> (M)</nobr>" as M
    state "<nobr><b>Exported and loaded</b> (new)</nobr>" as Loaded
    state "<nobr><b>Compared</b> (new)</nobr>" as Compared
    state "<nobr><b>Rust store authoritative</b> (Rust)</nobr>" as Rust
    state "<nobr><b>Reconciled and rolled back</b><br/><b>to M globals</b> (M, new)</nobr>" as RolledBack

    M --> Loaded: <nobr><b>Data-phase entry gate</b><br/>Code including writes and applicable interfaces accepted in Rust<br/>Follow-on data artefacts accepted, no residual M writer for the file<br/>Pause and drain writes, export from M and load into Rust</nobr>
    Loaded --> Compared: <nobr>Paired scoped exports match at the protected switch checkpoint</nobr>
    Compared --> Rust: <nobr>Prove residual M readers see authoritative data or defer the file<br/>Switch the sole writer while writes stay paused<br/>Open the rollback window</nobr>
    Rust --> [*]: <nobr><b>Data-phase exit gate</b><br/>Named reviewer accepts<br/>and closes the window<br/>Rust remains authoritative</nobr>
    Rust --> RolledBack: <nobr><b>Authorised rollback while the window is open</b><br/>Quiesce writes, export Rust-written records and load into M<br/>Reconcile and validate paired checkpoint exports<br/>Return writer, interface and routing authority together</nobr>
    RolledBack --> M: <nobr>M service confirmed</nobr>

    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    classDef proposedM fill:#FFFFFF,stroke:#E69F00,color:#333333,stroke-dasharray:6 4
    class M mSide
    class Loaded,Compared proposedShared
    class Rust proposedRust
    class RolledBack proposedM
```

*The data move changes the sole writer only after scoped checkpoint comparison; fallback reconciles changes before M resumes.*

| State| Meaning| Entered when| Left when|
| ---| ---| ---| ---|
| M globals authoritative (M)| M is the sole writer| Coexistence starts or restored M service is confirmed| Data-phase entry gate: package code including writes and applicable interfaces accepted in Rust; follow-on data artefacts accepted; no residual M writer for switched files|
| Exported and loaded (new)| M export loaded into Rust| Entry gate passes; affected writes pause and drain| Paired exports match at the protected checkpoint|
| Compared (new)| Scoped records agree| Checkpoint comparison passes| Residual M readers proved to see authoritative data or file deferred; sole writer switches while writes stay paused|
| Rust store authoritative (Rust)| Rust is the sole writer| Writer switches; rollback window opens| Named reviewer accepts and closes the window (data-phase exit gate), keeping Rust authoritative; authorised rollback before closure takes the fallback|
| Reconciled and rolled back to M globals (M, new)| All three authorities return to M together| Writes quiesced, Rust-written records loaded into M and checkpoint reconciliation validated by paired exports| M service confirmed|

**Switches.** The coexistence bridge records each authorised configuration change per facility and package (Target design, High-level design). Implementation sequencing sets the shared gates, including the interface switch order. Target design, Target-state architecture, covers onboarding.

**Pre-writer review window.** Rust writes through the writable globals adapter to M, the sole writer. If a criterion fails, the named reviewer records the rollback decision on the engineering lead's recommendation. Restore routing and every switched entry point to M without data transfer. Recorded exit acceptance closes the window; later defects require remediation.

**At the writer switch.** Affected writes are paused and drained before the final export. They stay paused through checkpoint export comparison and the writer switch. File eligibility follows Implementation sequencing's residual M scope gate.

**After the writer switch.** On authorised rollback within the data-phase window, quiesce affected writes. Export Rust-written records, load them into M and validate reconciliation with paired checkpoint exports. Then return writer authority, all switched interfaces and user routing together, and confirm M service.

**Meaning of equal exports.** Equality proves scoped records match at the checkpoint, not store-wide equality or data quality. Existing free-text records stay unchanged until the data phase (FBR-08). Transformation needs separate authorisation in the follow-on data migration plan.

**One rule for every package.** IFCAP moves first (M-11); shared registries follow their owner's gate. For the data-phase entry gate, see Implementation sequencing. Contract evidence alone does not qualify. Unranked packages enter once placed.

| Move step| Record| Responsible role|
| ---| ---| ---|
| Contract| Behaviour contract with citations to the M source| Package engineering|
| Fixture world| Test state built from VistA exports, not expected output| Package engineering|
| Recording| Each original case recorded twice; digest list published last| Recording owner|
| Port| Rust transcript and return value produced from data taken by reference| Package engineering|
| Comparison| Per-case verdicts and supporting evidence| Comparison harness|
| Acceptance| Recorded decision on the option and applicable facility proof| Customer's named reviewer|
| Switch-over| Authorised routing switch or recorded refusal; separate interface decisions. Write paths switch only after the package's write-path gate (FR-CLASS-07).| Facility|
| Rollback| Configuration restoration record and paired checkpoint evidence when needed| Facility, on named reviewer's decision|

## Master test strategy

Read-only evidence does not prove writes or interface side effects.

```mermaid
flowchart TB
    accTitle: The proposed write-path proof starts each case from equivalent state and compares outputs, store changes and outbound effects.
    IMAGE["Pin the VistA image (M)"]
    CASE["Isolate each case (new)<br/>Restore the same snapshot<br/>before each M recording"]
    CAPTURE["Record the case twice (M)<br/>Transcript, return value,<br/>before and after exports,<br/>contracted outbound artefacts"]
    RUN["Run from the equivalent<br/>before-state (Rust)"]
    PUBLISH["Publish the digest list<br/>last (M)"]
    GATE{{"Usable in-scope recording?<br/>Runs and exports<br/>identical? (M)"}}
    BYTES["Compare byte for byte (new)<br/>Transcript, return value<br/>and after-state<br/>No normalisation"]
    EFFECTS["Compare contracted<br/>outbound artefacts (new)<br/>Queued HL7 messages,<br/>TaskMan tasks, MailMan messages"]
    VERDICT["Assign one verdict (new)"]
    REPORT["Write the report once (new)<br/>Record signed differences<br/>separately under FR-CLASS-01"]

    IMAGE --> CASE
    CASE --> CAPTURE
    CAPTURE --> GATE
    GATE -- "<font size='5'><b>Yes</b></font>" --> PUBLISH
    GATE -- "<font size='5'><b>No: not MATCH</b></font>" --> VERDICT
    PUBLISH --> RUN
    RUN --> BYTES
    BYTES --> EFFECTS
    EFFECTS --> VERDICT
    VERDICT --> REPORT

    classDef proposedM fill:#FFFFFF,stroke:#E69F00,color:#333333,stroke-dasharray:6 4
    classDef proposedRust fill:#FFFFFF,stroke:#0072B2,color:#333333,stroke-dasharray:6 4
    classDef proposedShared fill:#FFFFFF,stroke:#333333,color:#333333,stroke-dasharray:6 4
    class IMAGE,CAPTURE,GATE,PUBLISH proposedM
    class RUN proposedRust
    class CASE,BYTES,EFFECTS,VERDICT,REPORT proposedShared
```

*The proposed write-path proof starts each case from equivalent state and compares outputs, store changes and outbound effects.*

| Name| What it is| What it does| M or Rust side| Phase|
|---|---|---|---|---|
| Pin the VistA image (M)| Source baseline| Fixes the original for recording| M| Before comparison|
| Isolate each case (new)| Snapshot boundary| Restores the same snapshot before each of the two M recordings| Both| Before comparison|
| Record the case twice (M)| Original evidence| Records transcript, return value, before and after exports, and contracted outbound artefacts| M| Recording|
| Usable in-scope recording? Runs and exports identical? (M)| Evidence check| Checks recording eligibility under FR-CLASS-01 and verifies identical runs and exports| M| Recording|
| Publish the digest list last (M)| Integrity record| Marks the capture complete| M| Recording|
| Run from the equivalent before-state (Rust)| Replay| Uses the recorded inputs and equivalent starting data| Rust| Comparison|
| Compare byte for byte (new)| Output and state proof| Compares transcript, return value and after-state without normalisation| Both| Comparison|
| Compare contracted outbound artefacts (new)| Side-effect proof| Checks queued HL7 messages, TaskMan tasks and MailMan messages as required by the contract| Both| Comparison|
| Assign one verdict (new)| Case disposition| Sends rejected evidence directly to verdict handling without comparison| Both| Verdict|
| Write the report once (new)| Evidence record| Records the verdict and applies FR-CLASS-01 for signed differences| Both| Reporting|

**Recorded method.** Equal exports before and after the inquiry batch show no change to exported data, not parity for writes.

**Proposed write-path method.** This is design intent at Low confidence. Each M run starts from the same restored snapshot. Both must produce identical evidence. The M-source contract governs the port; Rust output never sets expectations.

**Compared elements.** Compare transcript and return value with fixed inputs and fixtures. Read-only tests check an unchanged store; write tests compare recorded after-state (FR-CLASS-01, FR-CLASS-07). The harness compares recorded and fixed execution contexts key by key, rejecting missing or extra keys or differing values. For future facilities, FR-CLASS-04 governs identity and context; FR-CLASS-05 governs capture rejection.

**Coverage limit.** Unexercised branches are outside the claim. For the session outcome, see FR-CLASS-02 in Requirements and acceptance, Functional requirements. See Requirements and acceptance, Functional parity matrix, for the recorded suite and coverage.

| Validation layer| Entry condition| What it proves| Disqualifying result|
| ---| ---| ---| ---|
| Functional parity| M-source contract, fixture world and usable committed recording for the inputs| Per-case output parity through the public interface; after-state and contracted effects where applicable| Unresolved mismatch, golden capture failure or failed recording integrity|
| Integration| Crate and test targets compile with the pinned toolchain; targets use only the public interface| Offline corpus model and generator; loopback server and served files; both sides of new interface contracts| Failed target or contract. For the crate gate: skipped case, container, recording script or non-loopback network required.|
| Performance| Recorded case and its fixture world| Operating limits hold under their procedures (Requirements and acceptance, Acceptance criteria you sign off on)| Panic, breached limit or invalid procedure|
| Security| Finding names the affected path| Finding-linked test proves remediation or a retained control| Required change or control lacks a passing test|

**Verdict precedence.** Boundary class takes `BOUNDARY` first. Failed integrity or a missing transcript takes `NOT COMPARED`; quarantine then takes `QUARANTINED`. Cases that reach comparison take `MATCH` or `MISMATCH`. A golden capture's `PASS` is separate from the corpus verdicts. FR-CLASS-01 governs parity accounting; FR-CLASS-07 governs write-path comparisons.

| Phase proof| Required evidence|
| ---| ---|
| Package code| Option evidence under FR-CLASS-01 or FR-CLASS-07, as applicable; first IFCAP write proof at M-03|
| Facility pilot| Facility-specific cases replayed under the facility's configuration (FBR-05); FR-CLASS-01 or FR-CLASS-07 as applicable|
| Interfaces| Contract tests and recorded exchanges, including effects of queued work where the contract requires them|
| Data off M| Paired scoped exports at each writer switch and at a reconciled fallback checkpoint|

## Risk register

Likelihood describes evidence, not probability. High means evidence shows the condition. Medium means the condition is unobserved but not ruled out; confirmation needs further evidence. Low means a committed check enforces the condition's absence.

```mermaid
quadrantChart
    title Risk impact and likelihood for R-01 to R-08
    x-axis "Likelihood: Low (left), Medium (centre line), High (right)" -->
    y-axis "Medium impact" --> "High impact"
    quadrant-1 "High impact, high likelihood"
    quadrant-2 "High impact, low likelihood"
    quadrant-3 "Medium impact, low likelihood"
    quadrant-4 "Medium impact, high likelihood"
    "R-01":::risk: [0.69, 0.90]
    " ":::risk: [0.50, 0.75]
    "R-02":::label: [0.46, 0.75]
    "R-03":::risk: [0.22, 0.90]
    "R-04":::risk: [0.22, 0.75]
    "R-05":::risk: [0.85, 0.90]
    "R-06":::risk: [0.69, 0.75]
    "R-07":::risk: [0.85, 0.75]
    "R-08":::risk: [0.69, 0.60]
    classDef risk color: #333333, radius: 3, stroke-color: #333333, stroke-width: 0px
    classDef label radius: 0, stroke-width: 0px
```

*Impact and likelihood bands for R-01 to R-08. Positions within a band do not rank risks.*

| ID| Risk| Category| Severity| Likelihood| Impact| Mitigation| Owner type|
| ------| -----------------------| -----------| ---------| -----------| -------| ---------------------| ------------|
| R-01| A data-accuracy defect cannot be repaired by this programme before its package's data phase; records remain in M globals.| Data| High| High| High| Apply the gate in Migration strategy and adjudicate any transformation separately.| Blitzy engineering; customer|
| R-02| Recording capacity falls short and cases cannot be compared.| Customer| High| Medium| High| Assign a recording owner and use the committed scripts to load fixtures, capture cases and check the results.| Recording owner; customer|
| R-03| Editing a routine breaches its line-3 directive notice.| Programme| Medium| Low| High| Preserve the source export; place the port in Rust. See Business rules and security, Security and vulnerability assessment.| Blitzy engineering|
| R-04| iFAMS retires IFCAP before its increment is delivered.| Programme| Medium| Low| High| Ask the customer to record package disposition before a conflicting move.| VA programme; customer|
| R-05| Byte parity is mistaken for proof that the source data is accurate.| Data| High| High| High| Keep data-accuracy findings separate from parity acceptance.| VA programme|
| R-06| The delivery-order increment lacks its dictionary cross-reference.| Technical| High| High| High| Use the missing-source rule and retain the gate record.| Customer; Blitzy engineering|
| R-07| Relative sizing rests on one measured calibration record.| Estimation| High| High| High| Use relative classes, state the calibration limit and revisit the classes as further options are recorded.| Blitzy engineering|
| R-08| Without the increment recording, its cases cannot be compared.| Technical| High| High| High| Require usable evidence under the parity predicate.| Recording owner|

```mermaid
quadrantChart
    title Risk impact and likelihood: second group
    x-axis "Likelihood: Low (left), Medium (centre line), High (right)" -->
    y-axis "Medium impact" --> "High impact"
    quadrant-1 "High impact, high likelihood"
    quadrant-2 "High impact, low likelihood"
    quadrant-3 "Medium impact, low likelihood"
    quadrant-4 "Medium impact, high likelihood"
    "R-09":::risk: [0.22, 0.75]
    "R-10":::risk: [0.69, 0.75]
    "R-11":::risk: [0.69, 0.36]
    "R-12":::risk: [0.85, 0.36]
    "R-13":::risk: [0.69, 0.17]
    "R-14":::risk: [0.85, 0.17]
    " ":::risk: [0.50, 0.75]
    "R-16":::label: [0.46, 0.75]
    classDef risk color: #333333, radius: 3, stroke-color: #333333, stroke-width: 0px
    classDef label radius: 0, stroke-width: 0px
```

*Impact and likelihood bands for the second group. The centre line marks Medium likelihood.*

| ID| Risk| Category| Severity| Likelihood| Impact| Mitigation| Owner type|
| ------| ---------------------| ------------| ---------| -----------| --------| ---------------------| ------------|
| R-09| A gate host lacks the pinned toolchain.| Technical| Medium| Low| High| Check the toolchain before the technical checks; record NOT RUN if it is absent.| Blitzy engineering; customer|
| R-10| Security findings in migrated code are left unremediated.| Security| High| High| High| Require each target verdict and its proving test before the gated port moves.| Blitzy engineering|
| R-11| The YottaDB release behind the recordings cannot be named.| Technical| Medium| High| Medium| Establish the release and record on it before making a claim that depends on it.| Customer; recording owner|
| R-12| The published IFCAP pre-closure marker census differs from the measured census.| Technical| Medium| High| Medium| Use the measured counts; see Evidence appendix.| Blitzy engineering|
| R-13| Evidence records disagree on whether a recording exists.| Technical| Medium| High| Medium| Use the recorded comparison report and the usable capture that supports it.| Blitzy engineering; recording owner|
| R-14| Delivery evidence loses its audit trail, so a recording, verdict or acceptance cannot be traced to its basis.| Programme| Medium| High| Medium| Cite the committed recording and report for each verdict and acceptance.| Blitzy engineering|
| R-16| Tier 2 and Tier 3 options need facilities the crate lacks.| Technical| High| Medium| High| M serves each option while Rust is proved beside it, and the size class is revisited.| Blitzy engineering|

```mermaid
quadrantChart
    title Future-state and programme risks
    x-axis "Likelihood: Low (left), Medium (centre line), High (right)" -->
    y-axis "Medium impact" --> "High impact"
    quadrant-1 "High impact, high likelihood"
    quadrant-2 "High impact, low likelihood"
    quadrant-3 "Medium impact, low likelihood"
    quadrant-4 "Medium impact, high likelihood"
    "R-FS-01":::risk: [0.69, 0.90]
    " ":::risk: [0.50, 0.90]
    "R-FS-02":::label: [0.44, 0.90]
    "R-FS-03":::risk: [0.85, 0.90]
    "R-FS-04":::risk: [0.69, 0.36]
    "R-FS-05":::risk: [0.85, 0.36]
    "R-17":::risk: [0.69, 0.75]
    "R-18":::risk: [0.69, 0.17]
    " ":::risk: [0.50, 0.75]
    "R-19":::label: [0.46, 0.75]
    "R-20":::risk: [0.85, 0.75]
    "R-21":::risk: [0.85, 0.17]
    classDef risk color: #333333, radius: 3, stroke-color: #333333, stroke-width: 0px
    classDef label radius: 0, stroke-width: 0px
```

*Impact and likelihood bands for future-state and programme risks. Spacing within a band has no numerical meaning.*

| ID| Risk| Category| Severity| Likelihood| Impact| Mitigation| Owner type|
| ---------| -------------------| -------------| ---------| -----------| --------| ------------------| -------------|
| R-FS-01| Relative sizing covers one VistA version. Facility ingest, classification and per-facility proof have no size class.| Estimation| High| High| High| State where classes apply and identify the unsized facility work.| Blitzy engineering|
| R-FS-02| The pinned version cannot show every facility difference, so the mix of legitimate local needs and defects is unknown.| Technical| High| Medium| High| Compare each facility with the common baseline under FBR-03 and classify differences under FBR-04.| Customer; Blitzy engineering|
| R-FS-03| FBR-08 to FBR-10 change write behaviour that the delivered port does not reach.| Technical| High| High| High| Confirm the rules and sign intended parity differences individually under FBR-05.| Customer; Blitzy engineering|
| R-FS-04| The FBR-12 record alone does not deliver national visibility.| Programme| Medium| High| Medium| Validate the common record separately from the follow-on views.| VA programme|
| R-FS-05| Pilot groups and reference sites need customer confirmation. Candidates come from VA supply chain stakeholder input, not verified (Business rules and security, Evidence appendix).| Customer| Medium| High| Medium| Confirm group and reference decisions under FBR-06 and FBR-07.| Customer|
| R-17| The unproven write-path method gates Tier 3 and interface acceptance.| Technical| High| High| High| Require the M-03 result under the method in Master test strategy.| Blitzy engineering; customer|
| R-18| Earlier packages reference later-wave packages, chiefly List Manager.| Dependency| Medium| High| Medium| Serve those links from M through the coexistence bridge until the callee moves; see Work dependency matrix.| Package engineering|
| R-19| Data off M depends on follow-on artefacts that do not yet exist and on each package's accepted code.| Data| High| Medium| High| Hold the writer switch at its entry gate; see Migration strategy.| Data engineering; customer|
| R-20| Packages outside the ranking, including VA FileMan and Kernel, have no assigned phase. Every ranked package references this group; see Work dependency matrix. M keeps serving the unranked packages, so M retirement waits on the later ranking.| Dependency| High| High| High| Require approved disposition for each package under Implementation sequencing.| Customer; package engineering|
| R-21| Interfaces beyond IFCAP are inventoried but lack per-package catalogues. Interface moves are therefore planned at inventory level.| Integration| Medium| High| Medium| Catalogue entry points and prove FBR-11 contracts before switching; see Target design, Target integration architecture.| Interface engineering|

| Impact band| High likelihood| Medium likelihood| Low likelihood|
| ---| ---| ---| ---|
| High: blocks or invalidates delivery, evidence or acceptance| High| High| Medium|
| Medium: requires rework of evidence used in a decision| Medium| Medium| Low|
| Low: correction does not change a decision| Low| Low| Low|

Counts are derived from the 25 register rows at Medium confidence. Severity totals are 14 High and 11 Medium. Likelihood totals are 18 High, 4 Medium and 3 Low. The future-state and programme additions are design intent at Low confidence.

## Evidence appendix

**Terms**

| Term| Meaning|
| ---| ---|
| VistA package| A named collection in the export or registry; a work package is an IFCAP option family.|
| Domain wave| An ordered group of VistA packages in a customer-ranked domain.|
| IFCAP wave| A group of IFCAP work packages; it is not a domain wave.|
| Sequence step| An ordinal position in the programme's delivery order.|
| Static reference| A distinct reference in source from one routine to another, not a count of runtime calls.|
| Set aside| A closed disposition for missing source, with the named reviewer's recorded decision; not acceptance.|
| Loopback bridge| Existing engineering service on the local host for inquiry and comparison; not a production interface.|
| Coexistence bridge| Proposed boundary that selects the serving side for each authorised entry point.|
| Writer of record| The sole authority that accepts writes for a file at a facility.|
| FileMan globals| The M store for FileMan records and dictionaries.|
| Golden capture| Recorded input, context and original behaviour used as the comparison baseline.|
| High| Measured in the repository or a recorded run (VERIFIED).|
| Medium| Derived from measured data by a stated method, or stated by the customer (INFERRED).|
| Low| Design intent, extrapolation or a missing input (NOT VERIFIED).|

**Citations**

| Where it is used| What it backs| Citation| Tag|
| ---| ---| ---| ---|
| Defined scope of delivery| Package inventory, capability-domain basis and current system boundary| the Technical Specification, 1.2.2.1–1.2.2.3| VERIFIED|
| Scope and Work dependency matrix| Registry, measured package inventory and row statuses| `blueprint/understand/data/packages.csv:2–207,238–247`| VERIFIED|
| Project and representative sample| PRC-prefixed option counts by type, including action and other non-type-R rows| `blueprint/understand/data/options.csv:2–1036`| VERIFIED|
| Work dependency matrix| Recorded static routine references| `blueprint/understand/data/call-edges.csv:2–193184`| VERIFIED|
| Work dependency matrix| Unit of a static reference| `blueprint/understand/data/README.md`, call-edges entry| VERIFIED|
| Scope and Migration strategy| Port and shared runtime boundaries| `blueprint/plan/01-target-state-architecture.md:71–159`| VERIFIED|
| Engineering backlog| IFCAP story identities, Increment 1 gate and security work| `blueprint/plan/09-engineering-backlog.md:80–178,243–348`| VERIFIED|
| Effort estimation| Package base-rank input and measured calibration| `blueprint/plan/10-effort-estimation.md:124–138,245–263`| INFERRED|
| Work breakdown structure| Family partition and counts| `blueprint/plan/11-work-breakdown-structure.md:98–172`| VERIFIED|
| Work dependency matrix| IFCAP references, in-degree and shared utility ownership| `blueprint/plan/12-work-dependency-matrix.md:116–209,313–321`| INFERRED|
| Implementation sequencing| IFCAP family order and starting prerequisites| `blueprint/plan/13-implementation-sequencing.md:102–115,255–268`| INFERRED|
| Transformation roadmap| Recorded delivery-order gate and IFCAP completion evidence| `blueprint/plan/14-transformation-roadmap.md:64–117`| INFERRED|
| Migration strategy| Move records, acceptance and rollback decisions| `blueprint/plan/15-migration-strategy.md:85–111,128–175,223–225`| INFERRED|
| Master test strategy| Compared elements, validation layers, verdict precedence and coverage limit| `blueprint/plan/16-master-test-strategy.md:69–167,185–212,231`| VERIFIED|
| Basis of scope and Risk register| Evidence and gaps by tier| `blueprint/plan/17-transformation-feasibility-assessment.md:87–143`| VERIFIED|
| Risk register| Severity matrix and risks from the source plan| `blueprint/plan/18-risk-register.md:73–169`| INFERRED|
| Defined scope of delivery| IFCAP plan boundary and delivery dependencies| `blueprint/plan/19-defined-scope-of-delivery.md:72–108,137–155`| VERIFIED|
| Defined scope of delivery| Export and package totals| `blueprint/tools/plan/scope.csv:2–8`| VERIFIED|
| Defined scope of delivery, Implementation sequencing and Risk register| Tier totals, delivery-order tier, IFCAP pre-closure marker census reconciliation and option reconciliation| `blueprint/tools/plan/tiers.csv:489,621–623,633–636`| VERIFIED|
| Scope, Effort estimation and Work breakdown structure| Package rows, tier mix, missing PRCM entries and classified population union| `blueprint/tools/plan/work.csv:97–100,621–639`| VERIFIED|
| Master test strategy| Batch export comparison and recorded outcome| `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/scripts/record_corpus.sh:1392–1408`| VERIFIED|
| Master test strategy| Original recording and export equality| `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/run-summary.txt:1–3`| VERIFIED|
| Project and representative sample| Supplied package ranking, not a measured census| Customer's package ranking| INFERRED|
| Rollout and risk context| Facility practice and adoption inputs| Business rules and security, Evidence appendix, VA supply chain stakeholder input| NOT VERIFIED|
| Thin slice and acceptance gates| Recorded comparison and open acceptance| Requirements and acceptance, Functional parity matrix and Acceptance criteria you sign off on| VERIFIED|
| Phases, gates and milestones| Prescribed delivery designs, not an operating result| Implementation sequencing and Transformation roadmap| NOT VERIFIED|

**How each figure was measured**

| Figure or measure| Method|
| ---| ---|
| Package routines and lines| Use measured `PACKAGE` rows keyed by `directory_name`, joining the two ranking aliases shown below.|
| Domain totals| Count package rows by assigned domain and routine status. Sum routines and lines only where measured.|
| Ranked-package share| Divide recorded package routines by the export routine total and round to two decimal places. Supplied shares remain provenance only.|
| Static references| The package matrix excludes within-package rows and the 23,329 rows with no callee package. It groups the remaining `call-edges.csv` rows by directed pair of canonical package directories. Coexistence links are grouped by caller and callee phase. IFCAP family counts use work-package namespaces, not registry packages. The reference and pair totals appear in Implementation plan, Work dependency matrix.|
| Options, tiers and work packages| Group PRC-prefixed options by type. Use plan `OPTION`, `TIER`, `PACKAGE` and `TOTAL` rows for the classified populations and the tier mix. Summing package closures gives 968 routines and 83,244 lines of M; tier closures total 952 routines and 82,585 lines. Both repeat routines across groups and neither is the population union.|
| Relative sizes| Rank descending by the plan's base column. Ranks 1–3 are XL, 4–7 L, 8–12 M, 13–18 S. In band order, package-local line ranges are at least 12,578; 3,985–9,882; 837–1,722; and at most 340. These ranges corroborate, but do not assign, the classes.|
| Backlog counts| Count named epics by area and IFCAP option stories by wave and tier.|
| Milestone positions| Place milestone marks at their sequence steps.|
| Risk totals| Count the risk rows by severity and likelihood.|

Apply the domain rule from top to bottom to packages outside the ranking. An unlisted package takes the first role its name, namespace or directory supports. Assignments order work and do not establish package function.

| Capability domain and representative folders| Ranking domain| Basis|
| ---| ---| ---|
| Laboratory, radiology and imaging within clinical care and documentation: Lab Service, Radiology Nuclear Medicine, Imaging. Pharmacy: Outpatient Pharmacy, Inpatient Medications, Barcode Medication Administration, Pharmacy Data Management, National Drug File, Controlled Substances.| Pharmacy & Diagnostics| Medium|
| Other clinical care and documentation: Order Entry Results Reporting, Text Integration Utility, Surgery, Mental Health, Clinical Reminders, Nursing Service. Patient administration: Registration, Scheduling, PCE Patient Care Encounter, Master Patient Index VistA, Enrollment Application System.| Clinical Care & Orders| Medium|
| Finance, billing and logistics: Integrated Billing, Accounts Receivable, IFCAP, Fee Basis, E Claims Management Engine, DSS Extracts. Also names that state payroll, purchasing, inventory, equipment or engineering.| Revenue, Billing & Supply| Medium|
| Platform infrastructure: Kernel, VA FileMan, MailMan, Toolkit, List Manager, MASH Utilities. Interoperability: RPC Broker, Health Level Seven, VistALink, Web Services Client, M XML Parser, VDEF, Enterprise Health Management Platform, Virtual Patient Record. Terminology and reference data: Lexicon Utility, Enterprise Terminology Services, CPT HCPCS Codes, DRG Grouper.| Infrastructure & Integration| Medium|
| Site-local and vendor code such as Hines OIFO, Albany OIFO, Houston VAMC and Vendor - ISI; `Uncategorized`; absent packages with no stated function; and unmatched packages.| Infrastructure & Integration| Low; ordering only|

**Assumptions and open questions**

- The later package order is not stated in the plan (Low confidence). The customer's ranking supplies the domain order at Medium confidence; measured package sizes are High.
- Package functions not established by the evidence are “not stated” in the extract (Low confidence). Domain assignment does not establish function.
- The count of IFCAP routines that no classified closure reaches is not stated in the plan (Low confidence). Each pilot still needs a residual M scope decision.
- Proof of Tier 2, Tier 3, interface moves and data moves is not stated in the plan (Low confidence). The first write-path option and each facility's approved configuration remain to be decided.
- New epic, criterion and milestone work is design intent at Low confidence. No facility version beyond the recorded baseline inherits its proof by analogy.

**Ranking reconciliation.** The supplied counts differ from the measured counts for 15 packages; only Generic Code Sheet agrees. The supplied status is provenance, not the result of this comparison. Order and domain are unchanged.

| Ranking label| Directory identifier| Supplied routines| Supplied status| Measured routines|
| ---| ---| ---| ---| ---|
| Scheduling| Scheduling| 1,739| verified_exact| 1,830|
| Order Entry / Results Reporting (CPRS)| Order Entry Results Reporting| 1,390| verified_exact| 1,433|
| IFCAP| IFCAP| 1,375| verified_exact| 1,640|
| Accounts Receivable| Accounts Receivable| 751| verified_exact| 789|
| General Medical Record - Vitals| General Medical Record - Vitals| 286| verified_exact| 287|
| E Claims Management Engine| E Claims Management Engine| 228| verified_exact| 220|
| Patient Data Exchange| Patient Data Exchange| 182| verified_exact| 188|
| CMOP| CMOP| 149| verified_exact| 143|
| Clinical Info Resource Network| Clinical Information Resource Network| 123| verified_exact| 125|
| Dental| Dental| 116| verified_exact| 147|
| Pharmacy Benefits Management| Pharmacy Benefits Management| 108| verified_exact| 121|
| Remote Order Entry System| Remote Order Entry System| 92| verified_exact| 140|
| Occurrence Screen| Occurrence Screen| 86| verified_exact| 90|
| Problem List| Problem List| 66| verified_exact| 95|
| Generic Code Sheet| Generic Code Sheet| 50| verified_exact| 50|
| List Manager| List Manager| 41| verified_exact| 48|

| Namespace| Registered package| IFCAP plan use|
| ---| ---| ---|
| PRCA| Accounts Receivable| `WP-IFCAP-PRCA`, 50 options|
| PRCN| Equipment Turn-In Request, 61 routines and 3,260 lines of M| `WP-IFCAP-PRCN`, 35 options|

The IFCAP registry prefixes `!PRCA;!PRCN;PRC;PRX` exclude both overlaps. IFCAP option ownership comes from its plan register; routine ownership comes from the package census.

**Data files**

| File| Columns| What it holds|
| ---| ---| ---|
| [data/5-vista-package-ranking.csv](data/5-vista-package-ranking.csv)| `rank`, `package`, `namespaces`, `domain`, `routines`, `lines_of_m`, `share_pct`, `ranking_routines`, `ranking_share_pct`, `ranking_data_status`| Ranked package inventory; `ranking_*` columns are supplied, not measured.|
| [data/5-packages-outside-ranking.csv](data/5-packages-outside-ranking.csv)| `package_name`, `directory_name`, `namespaces`, `domain`, `function`, `routine_status`, `routines`, `lines_of_m`| Unranked inventory; absent routine populations have blank sizes.|
| [data/5-backlog.csv](data/5-backlog.csv)| `story_id`, `epic`, `option_ien`, `option_name`, `tier`, `wave`, `acceptance_criterion`| IFCAP option and security stories.|
| [data/5-ifcap-dependency-matrix.csv](data/5-ifcap-dependency-matrix.csv)| `caller_package`, `callee_package`, `call_edges`, `mutual`| Directed IFCAP work-package references.|
| [data/5-package-dependencies.csv](data/5-package-dependencies.csv)| `caller_package`, `callee_package`, `static_references`, `caller_phase`, `callee_phase`, `coexistence_link`| Directed registry-package references; blank phases mean awaiting ranking.|
