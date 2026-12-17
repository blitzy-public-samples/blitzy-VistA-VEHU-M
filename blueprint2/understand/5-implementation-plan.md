# Implementation plan

## Executive summary

Document 5 of 5; document 1 is the Technical Specification.

The project modernises all of VistA, about 4.2 million lines of M in 39,621 routines, from MUMPS to Rust and retires M; IFCAP, 118,645 lines in 1,640 routines, is the representative sample chosen in consultation with the client (see Implementation plan, Defined scope of delivery).

This plan defines the delivery scope, sets the phase order and milestones, and identifies the risks that could prevent acceptance.

- **Retirement is the delivery boundary.** The whole export moves in phases until each facility can retire M ([Defined scope of delivery](#defined-scope-of-delivery); Implementation sequencing).
- **The ranking sets the order.** IFCAP's domain goes first, and its work packages show how to break down a package (Implementation sequencing; Work breakdown structure).
- **Writes need their own proof.** The write-path comparison gates Tier 3 and interface side effects (Master test strategy; M-03).
- **Two risks govern the next scope decisions.** The write-path method is unproven, and packages outside the ranking still need an order (Risk register, R-17 and R-20).

The IFCAP purchase-order inquiry (OPTION 1901, EN3^PRCHRPT) is ported to Rust and matches 213 of 213 in-scope recorded cases in the published comparison. See Requirements and acceptance, Functional parity matrix.

**Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned image, recorded on one host; process sign-off items remain open, and it makes no claim about other VistA instances.

**Next technical decision.** Choose the IFCAP Tier 3 option that supplies the first write-path proof (M-03).

## Defined scope of delivery

The boundary is all VistA functions and their data, with migration or signed retirement of obsolete paths under FBR-04.

### Project and representative sample

![Measured routines in the VistA export, by domain and ranked package, with packages outside the ranking grouped within each domain.](charts/5-routines-by-domain.svg)

*Measured routines in the VistA export, by domain and ranked package, with packages outside the ranking grouped within each domain.*

| Domain| Segment| Routines|
| ---| ---| ---|
| Revenue, Billing & Supply| IFCAP| 1,640|
| Revenue, Billing & Supply| Accounts Receivable| 789|
| Revenue, Billing & Supply| E Claims Management Engine| 220|
| Revenue, Billing & Supply| Remote Order Entry System| 140|
| Revenue, Billing & Supply| Generic Code Sheet| 50|
| Revenue, Billing & Supply| Outside the ranking| 8,211|
| Clinical Care & Orders| Scheduling| 1,830|
| Clinical Care & Orders| Order Entry / Results Reporting (CPRS)| 1,433|
| Clinical Care & Orders| General Medical Record - Vitals| 287|
| Clinical Care & Orders| Dental| 147|
| Clinical Care & Orders| Occurrence Screen| 90|
| Clinical Care & Orders| Problem List| 95|
| Clinical Care & Orders| Outside the ranking| 9,764|
| Infrastructure & Integration| Patient Data Exchange| 188|
| Infrastructure & Integration| Clinical Info Resource Network| 125|
| Infrastructure & Integration| List Manager| 48|
| Infrastructure & Integration| Outside the ranking| 8,684|
| Pharmacy & Diagnostics| CMOP| 143|
| Pharmacy & Diagnostics| Pharmacy Benefits Management| 121|
| Pharmacy & Diagnostics| Outside the ranking| 5,616|

| Attribute| Value| Source|
| ---| ---| ---|
| Delivery| All VistA from MUMPS to Rust, ending with M retired| Programme design|
| Routine population| 4,192,997 lines of M in 39,621 routines| Plan scope inventory|
| Package inventory| 177 package folders and 205 registered packages| Package census; the Technical Specification|

The customer's ranking supplies the order and domains, at Medium confidence. The routine and line counts come from the package census.

| Rank| Package| Namespaces| Domain| Routines| Lines of M| Share of routines|
| ---| ---| ---| ---| ---| ---| ---|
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

The summary below separates packages with measured routines from packages whose routine population is absent. An absent population has no measured size.

| Domain| Packages| Measured| No folder on disk| Globals only| Routines| Lines of M|
| ---| ---| ---| ---| ---| ---| ---|
| Revenue, Billing & Supply| 16| 14| 2| 0| 8,211| 955,373|
| Clinical Care & Orders| 51| 42| 9| 0| 9,764| 960,294|
| Infrastructure & Integration| 104| 88| 14| 2| 8,684| 898,176|
| Pharmacy & Diagnostics| 19| 15| 4| 0| 5,616| 587,226|
| All outside the ranking| 190| 159| 29| 2| 32,275| 3,401,069|

The largest packages appear below, largest lines of M first; the CSV holds 190 rows ([data/5-packages-outside-ranking.csv](data/5-packages-outside-ranking.csv)).

| Package| Function| Domain| Routines| Lines of M|
| ---| ---| ---| ---| ---|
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
| Outside classification| 416 option rows: 155 action and 261 other types; no tier| Plan tier reconciliation|

IFCAP was chosen as the representative sample in consultation with the client.

**What carries over.** Golden captures record original behaviour for comparison. The capture method and verdict vocabulary apply to later options. In IFCAP an option's tier comes from the hardest feature on its exercised path, not every feature in a named routine. Namespace families and dependencies show how to organise work within a package. These techniques do not establish parity for another option, package or facility. The Rust facility layer, write-path method, interface switches, data move and M retirement remain design intent at Low confidence.

### Basis of scope

The plan orders options by the behaviour each needs to reproduce. A tier is a class of option behaviour, not a package size.

| Attribute| Value| Source|
| ---| ---| ---|
| Tier 1| 71 options; 10,388 lines of M. Read-only dialogue is demonstrated on one option. Read paths go first.| Plan tier register; Requirements and acceptance, Functional parity matrix|
| Tier 2| 218 options; 26,163 lines of M. Templates, date prompts, queues and screen control need the Rust facility layer. Not demonstrated; follows the read paths.| Plan tier register|
| Tier 3| 330 options; 46,034 lines of M. Writes, remote procedures, HL7 drivers or background jobs need write-path proof. Rollout follows Tier 2 acceptance and M-03.| Plan tier register|

The tier line counts overlap. See How each figure was measured for the distinction between these counts and the classified population union.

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

**Done.** A moved package passes FR-CLASS-01 and, where applicable, FR-CLASS-07. Its data has moved, no residual M path remains and M is retired for that package. A package retired as obsolete follows FBR-04, including signed data disposition.

### Served by M until its phase

| Phase| What M keeps serving|
| ---| ---|
| Thin slice and IFCAP read paths| Live sessions that have not switched; every package awaiting its phase|
| IFCAP remaining tiers| IFCAP paths and entry points awaiting switches, and the residual M scope after the pilot|
| Domain waves| Packages waiting for their wave or the later ranking, including VA FileMan and Kernel; residual paths in each cut-over package|
| Interfaces| Every entry point not yet switched in the interface switch order|
| Data off M| Each package's data until its own writer switch|
| M retirement| No path remains in M at a retired facility|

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

![The programme backlog groups work into package delivery, cross-cutting work, interfaces and M retirement.](charts/5-backlog-epics-by-area.png)

*The programme backlog groups work into package delivery, cross-cutting work, interfaces and M retirement.*

| Bar| Value| Unit| What it means|
| ---| ---| ---| ---|
| Package epics| 16| epics| EP-PKG-01 to EP-PKG-16|
| Cross-cutting epics| 14| epics| EP-X-01 to EP-X-14|
| Interface epics| 6| epics| EP-IF-01 to EP-IF-06|
| Retirement epic| 1| epic| EP-RET-01|

The epics are design intent at Low confidence. The programme adds package epics when the customer ranks the remaining packages.

| Epic| What it delivers| Phase| Domain or rule|
| ---| ---| ---| ---|
| EP-PKG-01| Scheduling in Rust| Wave 2| Clinical Care & Orders|
| EP-PKG-02| Order Entry / Results Reporting (CPRS) in Rust| Wave 2| Clinical Care & Orders|
| EP-PKG-03| IFCAP — decomposes into the 18 WP-IFCAP epics| IFCAP sample| Revenue, Billing & Supply|
| EP-PKG-04| Accounts Receivable in Rust| Wave 1| Revenue, Billing & Supply|
| EP-PKG-05| General Medical Record - Vitals in Rust| Wave 2| Clinical Care & Orders|
| EP-PKG-06| E Claims Management Engine in Rust| Wave 1| Revenue, Billing & Supply|
| EP-PKG-07| Patient Data Exchange in Rust| Wave 3| Infrastructure & Integration|
| EP-PKG-08| CMOP in Rust| Wave 4| Pharmacy & Diagnostics|
| EP-PKG-09| Clinical Info Resource Network in Rust| Wave 3| Infrastructure & Integration|
| EP-PKG-10| Dental in Rust| Wave 2| Clinical Care & Orders|
| EP-PKG-11| Pharmacy Benefits Management in Rust| Wave 4| Pharmacy & Diagnostics|
| EP-PKG-12| Remote Order Entry System in Rust| Wave 1| Revenue, Billing & Supply|
| EP-PKG-13| Occurrence Screen in Rust| Wave 2| Clinical Care & Orders|
| EP-PKG-14| Problem List in Rust| Wave 2| Clinical Care & Orders|
| EP-PKG-15| Generic Code Sheet in Rust| Wave 1| Revenue, Billing & Supply|
| EP-PKG-16| List Manager in Rust| Wave 3| Infrastructure & Integration|
| EP-X-01| Write-path parity method| IFCAP remaining tiers| FR-CLASS-07|
| EP-X-02| Common application code base and facility configuration| IFCAP pilot and domain waves| FBR-01, FBR-04|
| EP-X-03| Facility version ingest| Facility onboarding| FBR-03|
| EP-X-04| Difference register| Facility onboarding| FBR-04|
| EP-X-05| Facility parity proof| Facility onboarding| FBR-05|
| EP-X-06| Cut-over control and coexistence bridge switches| IFCAP pilot and domain waves| FBR-02, FBR-05|
| EP-X-07| Facility rollout plan| IFCAP pilot and domain waves| FBR-06, FBR-07|
| EP-X-08| Common catalog entry| Write paths after confirmation| FBR-08|
| EP-X-09| Process step guards| Write paths after confirmation| FBR-09|
| EP-X-10| Split-purchase flag| Write paths after confirmation| FBR-10|
| EP-X-11| Module interface contracts| Interfaces| FBR-11|
| EP-X-12| Inventory status record| IFCAP pilot and domain waves| FBR-12|
| EP-X-13| Rust facility layer, including TaskMan queueing| IFCAP remaining tiers| Shared facilities|
| EP-X-14| Writable globals adapter, Rust-owned store and data move| Coexistence and Data off M| Writer authority|
| EP-IF-01| RPC Broker adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-02| HL7 adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-03| VistALink adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-04| Web services adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-05| MailMan adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-IF-06| TaskMan adapter and entry points| Interfaces| Infrastructure & Integration|
| EP-RET-01| M retirement per facility| M retirement| Programme|

**IFCAP stories.** The option rows below count one story per classified option. OPTION 10270 has only the `INC-1` story; other option stories use `ST-<family>-<IEN>`. The security stories are not option rows.

| IFCAP wave| Tier 1| Tier 2| Tier 3| Option stories|
| ---| ---| ---| ---| ---|
| IFCAP wave 1| 14| 58| 121| 193|
| IFCAP wave 2| 30| 83| 116| 229|
| IFCAP wave 3| 9| 40| 45| 94|
| IFCAP wave 4| 2| 4| 8| 14|
| IFCAP wave 5| 16| 33| 40| 89|
| Total| 71| 218| 330| 619|

Gate order; the CSV holds 623 stories ([data/5-backlog.csv](data/5-backlog.csv)).

| Story| Delivery gate| Criterion|
| ---| ---| ---|
| INC-1| Records the closed delivery-order baseline, not acceptance.| AC-INC-1-05|
| SEC-06| Prove the required key check on the display path.| AC-WP-IFCAP-PRCH|
| SEC-11| Prove recording integrity against an independent trust root.| AC-WP-IFCAP-PRCH|
| SEC-12| Check that the store has the required global roots.| AC-WP-IFCAP-PRCH|
| SEC-13| Retain the engineering boundary of the loopback bridge.| AC-WP-IFCAP-PRCH|

## Effort estimation

Only IFCAP work packages receive a relative size class. Other packages have inventory sizes in Defined scope of delivery, not delivery size classes.

![IFCAP work packages by size class.](charts/5-ifcap-size-classes.png)

*IFCAP work packages by size class.*

| Bar| Value| Unit| What it means|
| ---| ---| ---| ---|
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

![The programme groups ranked packages by domain, shows IFCAP as the sample and separates the work that crosses domains.](charts/5-wbs-programme.png)

*The programme groups ranked packages by domain, shows IFCAP as the sample and separates the work that crosses domains.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| VistA modernisation programme (M to Rust)| Delivery boundary| Moves or retires each package| M to Rust| All phases|
| IFCAP sample (M to Rust)| First package| Proves the delivery method| M to Rust| IFCAP sample|
| Revenue, Billing & Supply| Ranking domain| Groups the ranked packages| M to Rust| Domain wave 1|
| Clinical Care & Orders| Ranking domain| Groups the ranked packages| M to Rust| Domain wave 2|
| Infrastructure & Integration| Ranking domain| Groups the ranked packages| M to Rust| Domain wave 3|
| Pharmacy & Diagnostics| Ranking domain| Groups the ranked packages| M to Rust| Domain wave 4|
| Packages outside the ranking| Awaiting customer order| Moves or retires under the same gates| M to Rust or retired| Not assigned|
| Interfaces (M to Rust)| Cross-cutting stream| Changes the serving side of entry points| M to Rust| Interfaces|
| Data (M to Rust)| Cross-cutting stream| Changes the writer of record| M to Rust| Data off M|
| Facility onboarding (new)| Cross-cutting stream| Prepares proof and configuration per facility| Rust (new)| Facility adoption|
| M retirement (M)| Cross-cutting stream| Withdraws the old service| M| M retirement|
| Ranked revenue packages| Package group| IFCAP; Accounts Receivable; E Claims Management Engine; Remote Order Entry System; Generic Code Sheet| M to Rust| IFCAP sample; domain wave 1|
| Ranked clinical packages| Package group| Scheduling; Order Entry / Results Reporting (CPRS); General Medical Record - Vitals; Dental; Occurrence Screen; Problem List| M to Rust| Domain wave 2|
| Ranked integration packages| Package group| Patient Data Exchange; Clinical Info Resource Network; List Manager| M to Rust| Domain wave 3|
| Ranked pharmacy packages| Package group| CMOP; Pharmacy Benefits Management| M to Rust| Domain wave 4|

![IFCAP work packages grouped by IFCAP waves 1 to 3.](charts/5-wbs-ifcap-waves-1-3.png)

*IFCAP work packages grouped by IFCAP waves 1 to 3.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| IFCAP| Sample package| Groups option families| M to Rust| IFCAP sample|
| IFCAP wave 1| Work-package group| Groups its families for delivery| M to Rust| IFCAP sample|
| IFCAP wave 2| Work-package group| Groups its families for delivery| M to Rust| IFCAP sample|
| IFCAP wave 3| Work-package group| Groups its families for delivery| M to Rust| IFCAP sample|
| WP-IFCAP-PRCH| Option family| Purchasing and display| M to Rust| IFCAP wave 1|
| WP-IFCAP-PRCF| Option family| Site context and prompts| M to Rust| IFCAP wave 2|
| WP-IFCAP-PRCS| Option family| Control-point activity| M to Rust| IFCAP wave 2|
| WP-IFCAP-PRCP (includes GIP)| Option family| Supply and inventory| M to Rust| IFCAP wave 2|
| WP-IFCAP-PRCO| Option family| Option family by entry prefix| M to Rust| IFCAP wave 3|
| WP-IFCAP-PRCB| Option family| Option family by entry prefix| M to Rust| IFCAP wave 3|
| WP-IFCAP-PRCV| Option family| Option family by entry prefix| M to Rust| IFCAP wave 3|
| WP-IFCAP-PRCE| Option family| Consumer family| M to Rust| IFCAP wave 3|
| WP-IFCAP-PRCG| Option family| Consumer family| M to Rust| IFCAP wave 3|
| WP-IFCAP-PRC5| Option family| Consumer family| M to Rust| IFCAP wave 3|
| WP-IFCAP-PRCD| Option family| Consumer family| M to Rust| IFCAP wave 3|

![IFCAP work packages grouped by IFCAP waves 4 and 5.](charts/5-wbs-ifcap-waves-4-5.png)

*IFCAP work packages grouped by IFCAP waves 4 and 5.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| IFCAP| Sample package| Groups option families| M to Rust| IFCAP sample|
| IFCAP wave 4| Work-package group| Groups its families for delivery| M to Rust| IFCAP sample|
| IFCAP wave 5| Work-package group| Groups its families for delivery| M to Rust| IFCAP sample|
| WP-IFCAP-PRCT| Option family| Receives a dependency from PRCP| M to Rust| IFCAP wave 4|
| WP-IFCAP-PRC1| Option family| Self-contained family| M to Rust| IFCAP wave 4|
| WP-IFCAP-PRC2| Option family| Self-contained family| M to Rust| IFCAP wave 4|
| WP-IFCAP-PRCR| Option family| Self-contained family| M to Rust| IFCAP wave 4|
| WP-IFCAP-PRCA| Option family| Mapped by option name| M to Rust| IFCAP wave 5|
| WP-IFCAP-PRCM| Option family| Unresolved entry routines| M to Rust| IFCAP wave 5|
| WP-IFCAP-PRCN| Option family| Mapped by option name| M to Rust| IFCAP wave 5|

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

**Partition rule.** The first matching rule assigns the family. A registered entry routine gives its first four characters for 574 options, where the prefix begins `PRC` or `PRX`. The option name supplies that prefix for the other 45. For option rows outside classification, see Defined scope of delivery.

## Work dependency matrix

A static reference joins a caller to a routine its source names. Where an earlier package references a later one, the link informs coexistence, not order.

![Thin arrows name links into later waves; heavier arrows group links outside the ranking. Labels count static references, not runtime calls.](charts/5-package-dependencies.png)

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
| Packages outside the ranking (M)| Aggregate callee| 52 distinct packages receive the grouped references.| M| Awaiting ranking|
| Scheduling → List Manager| Named link| 228 static references| M export| Later callee|
| Accounts Receivable → List Manager| Named link| 159 static references| M export| Later callee|
| Order Entry Results Reporting → List Manager| Named link| 78 static references| M export| Later callee|
| E Claims Management Engine → List Manager| Named link| 61 static references| M export| Later callee|
| IFCAP → List Manager| Named link| 44 static references| M export| Later callee|
| Problem List → List Manager| Named link| 21 static references| M export| Later callee|
| IFCAP → Generic Code Sheet| Named link| 6 static references| M export| Later callee|
| IFCAP → Order Entry Results Reporting| Named link| 2 static references| M export| Later callee|
| E Claims Management Engine → CMOP| Named link| 1 static references| M export| Later callee|
| E Claims Management Engine → General Medical Record - Vitals| Named link| 1 static references| M export| Later callee|

The [package dependency extract](data/5-package-dependencies.csv) groups 85,284 distinct static references between named packages into 1,497 directed pairs. The table below shows derived coexistence links by phase pair.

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

**Earlier-to-later ranked links.** The named links in the figure breakdown are the complete ranked list, ordered by reference count. They contain 601 references, of which 591 go to List Manager.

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

Six work packages have no pair: `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` and `WP-IFCAP-PRCR`. A further 345 references into unowned namespaces do not form work-package pairs.

## Implementation sequencing

The IFCAP sample precedes the domain waves. A package's proof, user routing, interface authority and data authority are distinct decisions.

![Package waves follow the IFCAP pilot, while each facility uses separate gates for interfaces, data and M retirement.](charts/5-phase-flow.png)

*Package waves follow the IFCAP pilot, while each facility uses separate gates for interfaces, data and M retirement.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| Thin slice| First comparison| Sets the baseline for M-01| M serves; Rust compared| Thin slice|
| IFCAP sample, read paths| Tier 1| Enters at M-01 and IM-02; closes at M-02| M serves during proof| Read paths|
| IFCAP sample, remaining tiers| Tier 2 and Tier 3| M-03 and M-04 gate Tier 3; M-05 switches nothing| M to Rust under M-06| Remaining tiers|
| Domain waves| Package order| M-05 and facility-specific M-06 unlock wave 1| M to Rust by package| Domain waves|
| Interfaces| Entry-point switches| Each switch has a package and facility gate| M to Rust by entry point| Interfaces|
| Waves the later ranking sets| Conditional path| Same gates after customer ranking| M serves while waiting| Domain waves|
| Data off M| Writer switches| Gate per facility and package; IFCAP first| M to Rust by file| Data off M|
| M retirement| Facility exit| Requires empty residual M scope| M withdrawn| M retirement|

No adjacent phases are merged. The gates are design intent at Low confidence unless a recorded baseline or comparison supports them.

| Phase| Entry gate| Exit gate| Closing evidence and status|
| ---| ---| ---| ---|
| Thin slice| Golden captures and corpus recorded on the pinned image; two identical runs| Named reviewer signs the three process points and the file-listing rule, then records acceptance at M-01| Capture and corpus verdicts, recorded suite and acceptance record. Comparison demonstrated; acceptance open.|
| IFCAP sample, read paths| M-01 and IM-02; each Tier 1 recording before comparison| Option disposition for every Tier 1 option; reviewer accepts applicable work-package clauses at M-02, including GIP| Option verdicts, Tier 1 clauses of `AC-WP-IFCAP-*`, set-aside records. Method demonstrated on the inquiry only.|
| IFCAP sample, remaining tiers| M-02 for the write-path proof. Tier 2 also needs passing Rust facility contracts, including TaskMan queueing. Tier 3 rollout waits on M-03 and M-04.| At M-05 every Tier 3 option has a disposition and IFCAP contract evidence is accepted. M-06 follows at one pilot per facility type.| Write-path verdicts, contract tests, facility parity proofs and approved residual M scope. Not demonstrated.|
| Domain waves| Wave 1 waits on M-05 and M-06; later waves wait on the preceding accepted wave. Each package needs recordings and M service for deferred links.| Every package accepted at pilot facilities. Accept read paths before writes, prove writes under FR-CLASS-07, and follow the interface switch order.| Package comparisons and acceptance records. Ranking supplied by the customer, at Medium confidence. No tier assigned outside IFCAP.|
| Interfaces| Published FBR-11 contract; accepted Rust provider for inbound or accepted migrating caller for outbound| Passing contract tests and an authorised switch at each facility in the interface switch order| Tests and recorded exchanges. IFCAP catalogued; other packages at inventory level.|
| Data off M| Package code, including writes, and interfaces accepted; follow-on artefacts accepted; no residual M writer for a file in the switch| Writer authority switches under Migration strategy; named reviewer accepts and closes the rollback window| Paired checkpoint exports and acceptance record. Gates defined; move not demonstrated.|
| M retirement| All packages a facility runs have moved with their data or have signed FBR-04 retirement and data disposition; residual M scope empty| Facility records its decision at M-12| Facility retirement decision. Design intent.|

**Shared gates.** The criteria and milestones use the following names.

| Gate| Decision|
| ---| ---|
| Parity predicate| FR-CLASS-01 and FR-CLASS-07 own byte equality. Only usable in-scope recordings count. A named reviewer signs each intended difference separately; it is never MATCH. An option without a usable case cannot pass.|
| Option disposition| Accepted means a recording exists, the comparison passes the parity predicate and the named reviewer accepts it. Set aside applies only when source is missing and that reviewer records the decision and names the source. It lifts the recording prerequisite alone, not a milestone's acceptance decision. It never counts as MATCH; its clause remains NOT RUN and it stays in population and residual M scope.|
| Residual M scope| At pilot cut-over the named reviewer approves, per facility, which paths M keeps serving. IFCAP retains set-asides, unclassified options and unreached routines. Only accepted options switch. Identify the write targets of every residual path before the writer switch. A path still using the M writer blocks that file until the path moves and is accepted or is retired under FBR-04. Facility retirement needs no residual paths.|
| Interface switch order| Publish the FBR-11 contract and pass its tests; switch the package's user routing; obtain facility authorisation; then switch the entry point in the coexistence bridge. Readiness switches nothing. Inbound waits on the accepted Rust provider, not external caller migration. Outbound waits on the accepted migrating caller. Shared transports and registries move in their owning package's phase, apart from the entry points they carry.|
| Writer authority| M is the sole writer until the package data phase; Rust writes through the writable globals adapter. Migration strategy owns the writer switch and fallback.|

**Missing source.** OPTION 10270 needs the file-442 cross-reference. Its recording waits on that definition, blocking IM-03 and then IM-04. Four `WP-IFCAP-PRCM` Tier 1 options lack entry routines, blocking IM-06. Their register result is “no entry point resolved”. For each block, supply the source and record and compare the option, or record a set-aside. A later comparison and an authorised set-aside are each distinct from the register result.

**Sequence steps.** The customer's ranking fixes order at Medium confidence. IFCAP's domain goes first; other domains follow the rank of their highest package. Within a domain, packages follow rank. See Defined scope of delivery for membership and Work dependency matrix for deferred links.

| Step| Active work|
| ---| ---|
| 1| Thin slice|
| 2| IFCAP read paths|
| 3| IFCAP Tier 2 and first Tier 3 write-path proof|
| 4| IFCAP Tier 3 rollout, contract evidence, and pilot cut-over; Interfaces|
| 5| Domain wave 1, Revenue, Billing & Supply; Interfaces; Data off M, IFCAP first|
| 6| Domain wave 2, Clinical Care & Orders; Interfaces; eligible data moves|
| 7| Domain wave 3, Infrastructure & Integration; Interfaces; eligible data moves|
| 8| Domain wave 4, Pharmacy & Diagnostics; Interfaces; eligible data moves|
| 9| Conditional waves from the later ranking: same code, interface and data gates; obsolete disposition under FBR-04|
| 10| Complete Data off M for every moved package|
| 11| M retirement per facility|

**IFCAP family order.** Step 1 is the reached delivery-order gate IM-01; step 2 is the thin slice. Steps 3 and 4 build and record OPTION 10270 only if the cross-reference is supplied. IM-03 follows the missing-source rule. The remaining family steps apply inside each tier. A family waits only for its prerequisite families that have options in that tier. The inherited delivery order does not imply that every static reference is a prerequisite.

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

**Programme milestones.** The accepting reviewer is a named person. Evidence supports the decision; a set-aside or a completed comparison does not take it.

| ID| Milestone| Evidence that completes it| Waits on| Accepting review| Unlocks|
| ---| ---| ---| ---| ---| ---|
| M-01| Thin slice accepted| OPTION 1901 acceptance record| Three process points and file-listing rule signed| Customer's named reviewer| IM-02 and IFCAP read paths|
| M-02| IFCAP Tier 1 read paths closed, including GIP| Every Tier 1 option has an option disposition. Reviewer accepts Tier 1 clauses for accepted options; set-aside clauses stay NOT RUN.| M-01; IM-06| Customer's named reviewer for accepted options| Tier 2; write-path proof|
| M-03| Write-path proof accepted on one IFCAP Tier 3 option| Per-case transcript, return-value and after-state comparisons pass FR-CLASS-07| M-02; EP-X-01| Customer's named reviewer, on technical findings| Tier 3 rollout with M-04; scope decision|
| M-04| IFCAP Tier 2 closed| Every Tier 2 option has an option disposition; accepted ones pass FR-CLASS-01 over the Rust facility layer| M-02; IM-07| Customer's named reviewer| Tier 3 rollout with M-03|
| M-05| IFCAP Tier 3 closed and interface contracts proven| Tier 3 option dispositions under FR-CLASS-07; contract evidence accepted as the first step in the interface switch order; no switch made| M-03, M-04; IM-08| Customer's named reviewer| M-06|
| M-06| IFCAP cut over at one pilot per facility type| Per pilot: approve residual M scope, pass facility parity proof, switch user routing, then authorise and switch entries in interface switch order. Inbound uses IFCAP as Rust provider, outbound as migrating caller. Only accepted options move.| M-05| Customer's named reviewer for residual scope; each pilot signs its cut-over and interface switches| Wave 1; IFCAP data phase; wider IFCAP rollout|
| M-07| Wave 1, Revenue, Billing & Supply, accepted| Each wave package passes the parity predicate and is accepted at its pilot facilities| M-06| Customer's named reviewer| Wave 2|
| M-08| Wave 2, Clinical Care & Orders, accepted| Wave package acceptance under the parity predicate| M-07| Customer's named reviewer| Wave 3|
| M-09| Wave 3, Infrastructure & Integration, accepted| Wave package acceptance under the parity predicate| M-08| Customer's named reviewer| Wave 4|
| M-10| Wave 4, Pharmacy & Diagnostics, accepted| Wave package acceptance under the parity predicate| M-09| Customer's named reviewer| Waves the later ranking sets|
| M-11| IFCAP data served from Rust at pilot facilities| Writer authority switched under Migration strategy and rollback window closed| M-06; data-phase entry, including residual writer check| Customer's named reviewer| Later packages' data phases|
| M-12| M retired at a first facility| Recorded facility retirement decision| M retirement entry gate, including empty residual M scope| Facility retirement decision| Retirement at further facilities|

**IFCAP milestones.** The sample applies the same gates to the work-package families. Requirements and acceptance, Acceptance criteria you sign off on, owns the criterion states.

| ID| Milestone| Evidence that completes it| Waits on| Accepting review| Unlocks|
| ---| ---| ---| ---| ---| ---|
| IM-01| Delivery-order gate recorded: OPTION 10270 not started (reached)| Five gate checks and gate record| Nothing| Customer's named reviewer| IM-03|
| IM-02| Baseline re-confirmed| Crate suite, five capture verdicts and corpus verdict line unchanged| M-01| Customer's named reviewer| IM-04|
| IM-03| OPTION 10270 resolved| Option disposition: record once file-442 cross-reference is supplied, or set aside| IM-01; cross-reference or set-aside decision| Customer's named reviewer| IM-04|
| IM-04| WP-IFCAP-PRCH Tier 1 disposed (family step 5)| Option disposition for each option| IM-02, IM-03| Customer's named reviewer| IM-05|
| IM-05| Foundation families PRCF, PRCS and PRCP, including GIP, Tier 1 disposed (family steps 6 to 8)| Option disposition for each option| IM-04| Customer's named reviewer| IM-06|
| IM-06| Every Tier 1 option disposed (family steps 9 to 14)| Option disposition for each; PRCM recording and comparison after source is supplied, or set-aside, distinct from its register result| IM-05| Customer's named reviewer| M-02|
| IM-07| IFCAP Tier 2 disposed over Rust facility layer| Option dispositions and passing facility contracts, including TaskMan queueing| M-02; EP-X-13| Customer's named reviewer| M-04|
| IM-08| IFCAP Tier 3 disposed and interface evidence recorded| Option dispositions under FR-CLASS-07 and passing interface contract tests| M-03, M-04, IM-07| Customer's named reviewer| M-05|

## Migration strategy

A facility changes authority through recorded configuration, not by reverting shared code. The switch record identifies the affected package and facility. It is the basis for checking that the right authority is restored on fallback. The states below are design intent at Low confidence.

![A facility switches accepted options to Rust and restores M service through authorised rollback.](charts/5-package-cutover-states.png)

*A facility switches accepted options to Rust and restores M service through authorised rollback.*

| State| Meaning| Entered when| Left when|
| ---| ---| ---| ---|
| M serves| M answers users| Default service or M restored| Original behaviour is recorded|
| Recorded| Original cases provide evidence| Recording is published| Rust is compared beside M|
| Coexisting| M still serves; proof compares Rust| Comparison begins| Facility proof passes and the named reviewer accepts|
| Accepted| Routing is unchanged| Options accepted per facility and package| Residual M scope approved and cut-over authorised|
| Rust serves| Rust answers accepted options; M serves residual paths| User routing switches| Rollback authorised; data fallback first if writer switched|
| Rolled back| Routing and all switched entry points return to M| Configuration restored| M service confirmed|

![The data move changes the sole writer only after scoped checkpoint comparison; fallback reconciles changes before M resumes.](charts/5-data-phase-states.png)

*The data move changes the sole writer only after scoped checkpoint comparison; fallback reconciles changes before M resumes.*

| State| Meaning| Entered when| Left when|
| ---| ---| ---| ---|
| M globals authoritative| M is the sole writer| Package starts in coexistence| Entry gate: accepted code, writes, interfaces and follow-on artefacts; no residual M writer for switched files|
| Exported and loaded| In-scope M export is loaded into Rust| Gate passes and export loads| Paired exports match at the switch checkpoint|
| Compared| Scoped exported records agree| Comparison passes| Sole writer switches to Rust|
| Rust store authoritative| Rust writes the switched files| Writer authority changes| On fallback, after writes are quiesced and checkpoint reconciled; reviewer closure otherwise leaves this state unchanged|
| Reconciled and rolled back to M globals| All three authorities return together| Rust-written records load back into M and paired checkpoint exports validate reconciliation| M service is confirmed|

**Switches.** The coexistence bridge records three independent changes per package and facility. Routing selects the side that answers users. Interface authority selects the side serving each entry point. Writer authority selects the store that writes each file. Implementation sequencing owns their authorisation and order. For onboarding, see Target design, Target-state architecture.

**Before the writer switch.** Rust writes through the writable globals adapter; M is the only writer. Within the review window, returning user routing and every switched entry point to M needs no data transfer.

**After the writer switch.** Quiesce the affected writes. Export records Rust has written since the switch, load them into M, and reconcile them. Validate the checkpoint with paired exports before returning writer authority, all switched interfaces and user routing together. Never return user routing alone.

**Meaning of equal exports.** Equality applies only to exported records within scope at the checkpoint, not to all store bytes or data quality. It does not permit transformation. Existing free-text records follow FBR-08; any transformation needs a separate data-phase decision.

**One rule for every package.** IFCAP is the first application of the data gates (M-11). Shared registries follow their owner's gate. Implementation sequencing owns the residual writer check. Packages awaiting ranking enter only after the customer places them.

| Move step| Record| Responsible role|
| ---| ---| ---|
| Contract| Behaviour contract drawn from M source| Package engineering|
| Fixture world| Test state built from VistA exports, not expected output| Package engineering|
| Recording| Original cases and completed digest list| Recording owner|
| Port| Rust implementation, with writes subject to the package's write-path gate| Package engineering|
| Comparison| Per-case verdicts and supporting evidence| Comparison harness|
| Acceptance| Named decision on the option and applicable facility proof| Customer's named reviewer|
| Switch-over| Authorised routing decision and separate interface changes| Facility|
| Rollback| Restored authorities and paired checkpoint evidence when needed| Facility, on named reviewer's decision|

## Master test strategy

The method separates evidence of read-only behaviour from the proposed proof of writes and interface side effects.

![The proposed write-path proof starts each case from equivalent state and compares outputs, store changes and outbound effects.](charts/5-write-path-capture.png)

*The proposed write-path proof starts each case from equivalent state and compares outputs, store changes and outbound effects.*

| Name| What it is| What it does| M or Rust side| Phase|
| ---| ---| ---| ---| ---|
| Pin the VistA image (M)| Source baseline| Fixes the original for recording| M| Before comparison|
| Isolate each case (new)| Snapshot boundary| Gives each case an independent, equivalent start| Both| Before comparison|
| Record the case twice (M)| Original evidence| Records transcript, return value, before and after exports, and contracted outbound artefacts| M| Recording|
| Usable in-scope recording? Runs and exports identical? (M)| Evidence check| Rejects excluded or inconsistent evidence before comparison| M| Recording|
| Publish the digest list last (M)| Integrity record| Marks the capture complete| M| Recording|
| Run from the equivalent before-state (Rust)| Replay| Uses the recorded inputs and equivalent starting data| Rust| Comparison|
| Compare byte for byte (new)| Output and state proof| Compares transcript, return value and after-state without normalisation| Both| Comparison|
| Compare contracted outbound artefacts (new)| Side-effect proof| Checks queued HL7 messages, TaskMan tasks and MailMan messages as required by the contract| Both| Comparison|
| Assign one verdict (new)| Case disposition| The rejected branch bypasses comparison and cannot be MATCH| Both| Verdict|
| Write the report once (new)| Evidence record| Keeps signed intended differences separate from MATCH under FR-CLASS-01| Both| Reporting|

**Recorded method.** The read-only corpus compares exports before and after a batch of inquiries. Their equality shows the exported data is unchanged across the batch. It does not compare individual write effects.

**Proposed write-path method.** The flow is design intent at Low confidence. Both original runs produce identical transcripts, return values and exports for each isolated case. Rust output never supplies the expected value. The source contract, not the recording alone, determines the implementation.

**Compared elements.** Fix the ordered inputs, the recorded facility context and starting fixtures. Compare the device transcript and contract return value. Check store immutability for read-only paths and recorded after-state for writes, under the requirements' respective predicates. Unexercised branches are outside the claim. See Requirements and acceptance, Functional parity matrix, for the recorded suite and branch coverage.

| Validation layer| Evidence| Disqualifying result|
| ---| ---| ---|
| Functional parity| Recorded inputs, expected output and case verdict; state and contracted effects where applicable| Unresolved difference, or a regression in a golden capture|
| Integration| Tests of the public interfaces, fixtures and served responses; both sides of a published contract| A contract or integration check fails|
| Performance| Operating limits assessed in the scope of their criterion and fixture| A limit fails or is measured outside its defined procedure|
| Security| Test tied to the finding and its required target disposition| Required remediation or retained control has no passing test|

**Verdict precedence.** Boundary class takes `BOUNDARY` first. Failed integrity or a missing transcript takes `NOT COMPARED`; quarantine then takes `QUARANTINED`. Otherwise the comparison gives `MATCH` or `MISMATCH`, with a signed difference reported apart. A golden capture's `PASS` is separate from the corpus verdicts. No excluded or unrecorded case counts as MATCH.

| Phase proof| Required evidence|
| ---| ---|
| Package code| Option evidence under FR-CLASS-01 or FR-CLASS-07, as applicable; first IFCAP write proof at M-03|
| Facility pilot| Facility-specific cases replayed under its configuration, with signed differences recorded individually (FBR-05)|
| Interfaces| Contract tests and recorded exchanges, including effects of queued work where the contract requires them|
| Data off M| Paired scoped exports at each writer switch and at a reconciled fallback checkpoint|

## Risk register

Likelihood is a band, not a probability. High means the condition is present; Low means a control checks for it. Medium depends on a decision or condition outside the programme's present control.

![Likelihood and severity bands for R-01 to R-08. Medium likelihood sits near the centre line; spacing within a band does not rank risks.](charts/5-risk-quadrant-1.png)

*Likelihood and severity bands for R-01 to R-08. Medium likelihood sits near the centre line; spacing within a band does not rank risks.*

| ID| Risk| Category| Severity| Likelihood| Impact| Mitigation| Owner type|
| ---| ---| ---| ---| ---| ---| ---| ---|
| R-01| A data-accuracy defect cannot be repaired by this programme before its package's data phase; records remain in M globals.| Data| High| High| High| Apply the gate in Migration strategy and adjudicate any transformation separately.| Blitzy engineering; customer|
| R-02| Recording capacity falls short and cases cannot be compared.| Customer| High| Medium| High| Assign a recording owner and check capture completeness before comparison.| Recording owner; customer|
| R-03| Editing a routine breaches its line-3 directive notice.| Programme| Medium| Low| High| Preserve the source export; place the port in Rust. See Business rules and security, Security and vulnerability assessment.| Blitzy engineering|
| R-04| iFAMS retires IFCAP before its increment is delivered.| Programme| Medium| Low| High| Ask the customer to record package disposition before a conflicting move.| VA programme; customer|
| R-05| Byte parity is mistaken for proof that the source data is accurate.| Data| High| High| High| Keep data-accuracy findings separate from parity acceptance.| VA programme|
| R-06| The delivery-order increment lacks its dictionary cross-reference.| Technical| High| High| High| Use the missing-source rule and retain the gate record.| Customer; Blitzy engineering|
| R-07| Relative sizing rests on one measured calibration record.| Estimation| High| High| High| Use relative classes, state the calibration limit and revisit the classes as further options are recorded.| Blitzy engineering|
| R-08| Without the increment recording, its cases cannot be compared.| Technical| High| High| High| Require usable evidence under the parity predicate.| Recording owner|

![Positions for the second group show likelihood and severity bands, not measurements.](charts/5-risk-quadrant-2.png)

*Positions for the second group show likelihood and severity bands, not measurements.*

| ID| Risk| Category| Severity| Likelihood| Impact| Mitigation| Owner type|
| ---| ---| ---| ---| ---| ---| ---| ---|
| R-09| A gate host lacks the pinned toolchain.| Technical| Medium| Low| High| Check the toolchain before the technical checks; record NOT RUN if it is absent.| Blitzy engineering; customer|
| R-10| Security findings in migrated code are left unremediated.| Security| High| High| High| Require each target verdict and its proving test before the gated port moves.| Blitzy engineering|
| R-11| The YottaDB release behind the recordings cannot be named.| Technical| Medium| High| Medium| Establish the release and record on it before making a claim that depends on it.| Customer; recording owner|
| R-12| A published census figure differs from its measurement.| Technical| Medium| High| Medium| Use the census data as the count's controlling evidence.| Blitzy engineering|
| R-13| Evidence records disagree on whether a recording exists.| Technical| Medium| High| Medium| Use the recorded comparison report and the usable capture that supports it.| Blitzy engineering; recording owner|
| R-14| Delivery evidence loses its audit trail, so a recording, verdict or acceptance cannot be traced to its basis.| Programme| Medium| High| Medium| Cite the committed recording and report for each verdict and acceptance.| Blitzy engineering|
| R-16| Tier 2 and Tier 3 options need facilities the crate lacks.| Technical| High| Medium| High| M serves each option while Rust is proved beside it, and the size class is revisited.| Blitzy engineering|

![Future-state and programme risks are grouped by likelihood and severity; positions within a group do not rank them.](charts/5-risk-quadrant-3.png)

*Future-state and programme risks are grouped by likelihood and severity; positions within a group do not rank them.*

| ID| Risk| Category| Severity| Likelihood| Impact| Mitigation| Owner type|
| ---| ---| ---| ---| ---| ---| ---| ---|
| R-FS-01| Relative sizing covers one VistA version. Facility ingest, classification and per-facility proof have no size class.| Estimation| High| High| High| State where classes apply and identify the unsized facility work.| Blitzy engineering|
| R-FS-02| Other facility versions may differ in ways the pinned version cannot show.| Technical| High| Medium| High| Compare each facility with the common baseline under FBR-03 and classify differences under FBR-04.| Customer; Blitzy engineering|
| R-FS-03| FBR-08 to FBR-10 change write behaviour that the delivered port does not reach.| Technical| High| High| High| Confirm the rules and sign intended parity differences individually under FBR-05.| Customer; Blitzy engineering|
| R-FS-04| The FBR-12 record alone does not deliver national visibility.| Programme| Medium| High| Medium| Validate the common record separately from the follow-on views.| VA programme|
| R-FS-05| Candidate pilot groups and reference sites lack customer confirmation.| Customer| Medium| High| Medium| Confirm group and reference decisions under FBR-06 and FBR-07.| Customer|
| R-17| The unproven write-path method gates Tier 3 and interface acceptance.| Technical| High| High| High| Require the M-03 result under the method in Master test strategy.| Blitzy engineering; customer|
| R-18| Earlier packages reference later-wave packages, chiefly List Manager.| Dependency| Medium| High| Medium| Serve those links from M through the coexistence bridge until the callee moves; see Work dependency matrix.| Package engineering|
| R-19| Data off M depends on follow-on artefacts and each package's accepted code.| Data| High| Medium| High| Hold the writer switch at its entry gate; see Migration strategy.| Data engineering; customer|
| R-20| Every ranked package references packages outside the ranking, including dependencies on VA FileMan and Kernel. M retirement waits on the later ranking.| Dependency| High| High| High| Keep deferred links on M and require approved disposition for each package; see Work dependency matrix.| Customer; package engineering|
| R-21| Interface moves beyond IFCAP are planned from inventory, not package contracts.| Integration| Medium| High| Medium| Catalogue entry points and prove FBR-11 contracts before switching; see Target design, Target integration architecture.| Interface engineering|

| Impact band| High likelihood| Medium likelihood| Low likelihood|
| ---| ---| ---| ---|
| High: blocks or invalidates delivery, evidence or acceptance| High| High| Medium|
| Medium: requires rework of evidence used in a decision| Medium| Medium| Low|
| Low: correction does not change a decision| Low| Low| Low|

The register contains 25 risks. Severity is 14 High and 11 Medium. Likelihood is 18 High, 4 Medium and 3 Low. The future-state and programme additions are design intent at Low confidence.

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
| Scope and Work dependency matrix| Registry and measured package inventory| `blueprint/understand/data/packages.csv:2–207,239–247`| VERIFIED|
| Work dependency matrix| Recorded static routine references| `blueprint/understand/data/call-edges.csv:2–193184`| VERIFIED|
| Work dependency matrix| Unit of a static reference| `blueprint/understand/data/README.md`, call-edges entry| VERIFIED|
| Scope and Migration strategy| Port and shared runtime boundaries| `blueprint/plan/01-target-state-architecture.md:71–159`| VERIFIED|
| Engineering backlog| IFCAP story identities, Increment 1 gate and security work| `blueprint/plan/09-engineering-backlog.md:80–178,243–348`| VERIFIED|
| Effort estimation| Package base-rank input and measured calibration| `blueprint/plan/10-effort-estimation.md:124–138,245–263`| INFERRED|
| Work breakdown structure| Family partition and counts| `blueprint/plan/11-work-breakdown-structure.md:98–172`| VERIFIED|
| Work dependency matrix| IFCAP reference populations, pairs and in-degree| `blueprint/plan/12-work-dependency-matrix.md:116–209`| INFERRED|
| Implementation sequencing| IFCAP family order and starting prerequisites| `blueprint/plan/13-implementation-sequencing.md:102–115,255–268`| INFERRED|
| Transformation roadmap| Recorded delivery-order gate and IFCAP completion evidence| `blueprint/plan/14-transformation-roadmap.md:64–117`| INFERRED|
| Migration strategy| Comparison, acceptance and serving-side decisions| `blueprint/plan/15-migration-strategy.md:85–111,128–175`| INFERRED|
| Master test strategy| Compared elements, validation layers and verdict precedence| `blueprint/plan/16-master-test-strategy.md:69–167,185–212`| VERIFIED|
| Basis of scope and Risk register| Evidence and gaps by tier| `blueprint/plan/17-transformation-feasibility-assessment.md:87–143`| VERIFIED|
| Risk register| Severity matrix and risks from the source plan| `blueprint/plan/18-risk-register.md:73–169`| INFERRED|
| Defined scope of delivery| IFCAP plan boundary and delivery dependencies| `blueprint/plan/19-defined-scope-of-delivery.md:72–108,137–155`| VERIFIED|
| Defined scope of delivery| Export and package totals| `blueprint/tools/plan/scope.csv:2–8`| VERIFIED|
| Scope and Implementation sequencing| Tier totals, delivery-order tier and option reconciliation| `blueprint/tools/plan/tiers.csv:489,621–623,634–636`| VERIFIED|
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
| Package routines and lines; domain counts| Use measured `PACKAGE` rows by `directory_name`. Join the two ranking aliases in the reconciliation below. Count package rows by assigned domain, including absent routine populations, but sum sizes only where measured.|
| Ranked-package share| Divide recorded package routines by the export routine total and round to two decimal places. Supplied shares remain provenance only.|
| Static references| Count `call-edges.csv` rows by directed pair of canonical directories. Exclude 84,570 within-package rows and 23,329 rows with no callee package. Group ranked-to-later and ranked-to-awaiting pairs by caller and callee phase. IFCAP family counts group by work-package namespaces within IFCAP, not registry package.|
| Options, tiers and work packages| Use plan `OPTION`, `TIER`, `PACKAGE` and `TOTAL` rows for the populations each names. Summing package closures gives 968 routines and 83,244 lines of M; tier closures total 952 routines and 82,585 lines. Both repeat routines across groups and neither is the population union.|
| Relative sizes and tier mix| Rank descending by the plan's base column. Ranks 1–3 are XL, 4–7 L, 8–12 M, 13–18 S. In band order, package-local line ranges are at least 12,578; 3,985–9,882; 837–1,722; and at most 340. These ranges corroborate, but do not assign, the classes. Tier mix comes from the work-package register.|
| Backlog, milestones and risk totals| Count named epics by area and the IFCAP option stories by wave and tier. Place milestone marks at their sequence steps. Count the risk rows by severity and likelihood.|

Apply the domain rule from top to bottom to packages outside the ranking. An unlisted package takes the first role its name, namespace or directory supports. Assignments order work and do not establish package function.

| Capability domain and representative folders| Ranking domain| Basis|
| ---| ---| ---|
| Laboratory, radiology and imaging within clinical care and documentation: Lab Service, Radiology Nuclear Medicine, Imaging. Pharmacy: Outpatient Pharmacy, Inpatient Medications, Barcode Medication Administration, Pharmacy Data Management, National Drug File, Controlled Substances.| Pharmacy & Diagnostics| Medium|
| Other clinical care and documentation: Order Entry Results Reporting, Text Integration Utility, Surgery, Mental Health, Clinical Reminders, Nursing Service. Patient administration: Registration, Scheduling, PCE Patient Care Encounter, Master Patient Index VistA, Enrollment Application System.| Clinical Care & Orders| Medium|
| Finance, billing and logistics: Integrated Billing, Accounts Receivable, IFCAP, Fee Basis, E Claims Management Engine, DSS Extracts. Also names that state payroll, purchasing, inventory, equipment or engineering.| Revenue, Billing & Supply| Medium|
| Platform infrastructure: Kernel, VA FileMan, MailMan, Toolkit, List Manager, MASH Utilities. Interoperability: RPC Broker, Health Level Seven, VistALink, Web Services Client, M XML Parser, VDEF, Enterprise Health Management Platform, Virtual Patient Record. Terminology and reference data: Lexicon Utility, Enterprise Terminology Services, CPT HCPCS Codes, DRG Grouper.| Infrastructure & Integration| Medium|
| Site-local and vendor code such as Hines OIFO, Albany OIFO, Houston VAMC and Vendor - ISI; `Uncategorized`; absent packages with no stated function; and unmatched packages.| Infrastructure & Integration| Low; ordering only|

**Assumptions and open questions**

- The later package order is not stated in the plan. The customer's present ranking supplies the domain order at Medium confidence; package figures are measured at High confidence.
- Where the permitted package evidence does not establish a function, the extract states “not stated”. Domain assignment does not fill that gap.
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
