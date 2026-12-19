# Requirements and acceptance

## Executive summary

Document 4 of 5; document 1 is the Technical Specification.

The project modernises all of VistA, about 4.2 million lines of M in 39,621 routines, from MUMPS to Rust and retires M; IFCAP, 118,645 lines in 1,640 routines, is the representative sample chosen in consultation with the client (see Implementation plan, Defined scope of delivery).

This document sets the requirements across VistA's domains and packages, the parity claim supported by evidence, and the decisions the customer records at sign-off.

The IFCAP purchase-order inquiry (OPTION 1901, EN3^PRCHRPT) is ported to Rust and matches 213 of 213 in-scope recorded cases under FR-CLASS-01. The [Functional parity matrix](#functional-parity-matrix) records the comparison evidence.

- **Four requirement groups.** Future-state rules, class-wide obligations, the IFCAP increment and the thin slice define the requirements. FR-CLASS-01 and FR-CLASS-07 define one parity standard (Functional requirements).
- **Evidence is not acceptance.** The thin slice has recorded comparison evidence. The customer still has a decision to record (Functional parity matrix; Acceptance criteria you sign off on).
- **Sign-off follows gates.** The criteria are grouped by what they gate. None of the work-package criteria has run for a whole package (Acceptance criteria you sign off on).
- **The delivery-order gate is closed.** Increment 1 is NOT COMPARED (Functional parity matrix).

A corpus is the collection of cases used for comparison.

**Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned image, recorded on one host; process sign-off items remain open, and it makes no claim about other VistA instances.

The next technical decision is whether to accept the thin slice. That decision establishes how the customer signs off each later option against its evidence.

## Functional requirements

A functional requirement states behaviour the application must exhibit. The future-state rules apply across VistA's domains and packages; class-wide requirements apply to each ported option.

```mermaid
xychart-beta horizontal
    title "Future-state requirements per rule"
    accTitle: Fourteen requirements trace to the future-state rules; FBR-09 has three.
    x-axis "Rule" ["FBR-01 (1)", "FBR-02 (1)", "FBR-03 (1)", "FBR-04 (1)", "FBR-05 (1)", "FBR-06 (1)", "FBR-07 (1)", "FBR-08 (1)", "FBR-09 #40;3#41;", "FBR-10 (1)", "FBR-11 (1)", "FBR-12 (1)"]
    y-axis "Requirements" 0 --> 3
    bar [1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1]
```

*Fourteen requirements trace to the future-state rules; FBR-09 has three.*

| Bar | Value | Unit | What it means |
|---|---:|---|---|
| FBR-01 | 1 | Requirements | Common application |
| FBR-02 | 1 | Requirements | Facility cut-over |
| FBR-03 | 1 | Requirements | Facility version ingest |
| FBR-04 | 1 | Requirements | Difference classification |
| FBR-05 | 1 | Requirements | Facility parity proof |
| FBR-06 | 1 | Requirements | Pilots by facility type |
| FBR-07 | 1 | Requirements | Reference behaviour |
| FBR-08 | 1 | Requirements | Structured entry |
| FBR-09 | 3 | Requirements | Funds check, approval and receipt |
| FBR-10 | 1 | Requirements | Split-purchase review |
| FBR-11 | 1 | Requirements | Module contracts |
| FBR-12 | 1 | Requirements | Inventory status publication |

Parity is agreement with recorded behaviour under FR-CLASS-01 and, for write paths, FR-CLASS-07. A verdict describes comparison evidence, not a cut-over decision. IFCAP includes the Generic Inventory Package (GIP); its wider scope is in Implementation plan, Defined scope of delivery. The option-specific rows distinguish IFCAP's delivery-order increment from the inquiry. A golden capture (GC) preserves the original transcript and its recording evidence for one fixed input and starting store.

| ID | Requirement | Source option or rule |
|------------------|-----------------------------------------------------------|-----------------------|
| FR-FBR-01-01 | Every facility runs the same Rust code base. Only legitimate local needs classified under FR-FBR-04-01 become configuration values. No facility has a separate code branch. | FBR-01 |
| FR-FBR-02-01 | Each facility has its own cut-over state, and its current VistA keeps serving until that facility's cut-over is accepted. | FBR-02 |
| FR-FBR-03-01 | Before onboarding, the programme ingests a facility's routines and settings and reports every difference from the common baseline. | FBR-03 |
| FR-FBR-04-01 | Every reported difference carries exactly one class: same job another way, local need, defect or obsolete. The register records the handling for that class against the difference. | FBR-04 |
| FR-FBR-05-01 | A facility cuts over only after its parity proof passes FR-CLASS-01 and, for write paths, FR-CLASS-07 under its configuration. | FBR-05 |
| FR-FBR-06-01 | The rollout plan assigns each facility to one type under FBR-06. At least one pilot per type is accepted before wider rollout. | FBR-06 |
| FR-FBR-07-01 | A group's reference facility, once the customer confirms it, supplies that group's target behaviour. | FBR-07 |
| FR-FBR-08-01 | New item, vendor and order entries take coded or selected values from a common catalog; existing free-text records are unchanged until the data phase. | FBR-08 |
| FR-FBR-09-01 | An order cannot be placed without a confirmed funds check. | FBR-09 |
| FR-FBR-09-02 | Approval follows the value thresholds each facility configures. | FBR-09 |
| FR-FBR-09-03 | Receipt is reconciled against the expected delivery, and over-deliveries are flagged. | FBR-09 |
| FR-FBR-10-01 | Repeated small purchases of the same item under a purchase card threshold are flagged for review. | FBR-10 |
| FR-FBR-11-01 | Modules exchange data only through defined interfaces with published contracts. | FBR-11 |
| FR-FBR-12-01 | Each facility can publish a common, read-only inventory status record; regional and national views are a follow-on. | FBR-12 |
| FR-CLASS-01 | A ported option passes when its transcript is byte-identical to the recording for every usable in-scope recorded case, with no normalisation closing a gap, except cases whose intended difference is signed off one by one; those are recorded apart and never counted as MATCH. Unrecorded and excluded cases cannot satisfy it. The customer's named reviewer signs off each intended difference. Excluded cases include quarantined and BOUNDARY cases. An option with no usable in-scope recorded case cannot pass. | Every ported option |
| FR-CLASS-02 | Only exercised branches are implemented. A session that reaches an unexercised branch ends after the last prompt without inventing output. | Every ported option |
| FR-CLASS-03 | For a read-only option, the store is unchanged after every session. | Every ported option |
| FR-CLASS-04 | Every session runs under a valid recorded facility context, checked fail-closed, and no caller-supplied identity is trusted. The delivered port uses one fixed stub context; per-user authorisation through the common application is design intent (Low). | Every ported option |
| FR-CLASS-05 | A capture recorded under a context that is not one of the facility's valid recorded contexts is rejected rather than compared. | Every ported option |
| FR-CLASS-06 | NOT COMPARED, BOUNDARY and QUARANTINED keep their corpus meanings. A case without a usable recording never passes. | Every ported option |
| FR-CLASS-07 | A write-path option passes when, from an equivalent starting state, its transcript, its return value and the store's after-state equal the original's recorded ones, byte for byte, under the same parity predicate as FR-CLASS-01 (design intent, Low). | Every ported write-path option |
| FR-10270-01 | The planned option displays a delivery order with D at node 23 piece 11. The user leaves the station answer empty, presses Return at both display pauses, then enters ^ at the reissued order prompt to exit. | OPTION 10270 |
| FR-10270-02 | The delivery-order lookup does not offer an order unless node 23 piece 11 contains D. | OPTION 10270 |
| FR-10270-03 | The display shows the delivery-order heading for type D and uses node 23 piece 11 to choose the buyer label. | OPTION 10270 |
| FR-10270-04 | The session ends when the user enters ^ at the order prompt after a delivery-order lookup. | OPTION 10270 |
| FR-10270-05 | The entry action sets PRCHDELV and the exit action clears it, so the flag does not carry into a later session. | OPTION 10270 |
| FR-1901-01 | OPTION 1901 reproduces the original for the GC-01 class: a one-item order displayed in full. The user presses Return at both display pauses, then enters ^ at the reissued order prompt to exit. | OPTION 1901 |
| FR-1901-02 | The GC-02 class exercises a three-item order, so the item loop runs more than once. As in GC-01, the user presses Return at both display pauses and exits with ^ at the reissued order prompt. | OPTION 1901 |
| FR-1901-03 | The GC-05 class displays a two-item order with a non-default status name. | OPTION 1901 |
| FR-1901-04 | The GC-03 class exhausts the search for a well-formed order number that no order holds, then repeats the order prompt. | OPTION 1901 |
| FR-1901-05 | The GC-04 class rejects a malformed order number. | OPTION 1901 |
| FR-1901-06 | The exit input ^ at the order prompt ends the session. It is the final answer in each golden capture. | OPTION 1901 |
| FR-1901-07 | The common path class covers generated orders. Functional parity matrix gives the item-count split. | OPTION 1901 |
| FR-1901-08 | The invalid input class covers the edge inputs listed for it in the manifest. | OPTION 1901 |
| FR-1901-09 | The BOUNDARY corpus class ends at unimplemented branches after the last prompt, without inventing output. | OPTION 1901 |
| FR-1901-10 | The crash recovery (CR) corpus class replays the golden capture inputs on a second store. | OPTION 1901 |

**Boundaries.** LM-1 to LM-4 state the delivery increment's operating limits. The functional requirements add no performance limits. The functional requirements exclude the follow-on data work listed in Implementation plan, Defined scope of delivery, and any user-interface change. FBR-08 to FBR-10 are conditional changes, not a mandate to add other capabilities. Recordings supply evidence; acceptance remains a separate decision.

## Functional parity matrix

Parity follows the behaviour being moved. Read paths use byte comparison under FR-CLASS-01. Write paths follow FR-CLASS-07, a design intent at Low confidence. Facility parity applies FBR-05 to the facility's configuration. Interface parity requires contract evidence under FBR-11. Target design, Target integration architecture identifies the interfaces. The corpus includes the common path (CP) and invalid input (IN) classes.

![Purchase-order inquiry cases by verdict. Only CP and IN are in scope.](charts/4-cases-by-class-and-verdict.svg)

*Purchase-order inquiry cases by verdict. Only CP and IN are in scope.*

| Bar | Value | Unit | What it means |
|---|---:|---|---|
| CP | 200 | Corpus cases | MATCH in scope — common path |
| IN | 13 | Corpus cases | MATCH in scope — invalid input |
| BOUNDARY | 13 | Corpus cases | BOUNDARY — outside equivalence |
| CR | 5 | Corpus cases | MATCH counted apart — crash recovery |

No recorded comparison establishes parity across a VistA domain or a whole package. IFCAP supplies the worked evidence through its read-only purchase-order inquiry.

| Evidence | What the record shows |
|-----------------------|-----------------------------------------------------------------------------|
| Port | `PRCH DISPLAY PO` (OPTION 1901, entry `EN3^PRCHRPT`) is a read-only port that uses only Rust's standard library. |
| Routine scope | The published closure counts 5 routines and 455 lines of M. The exercised walk counts 7 routines and 572 lines. These are distinct measures, not the depth-capped static closure. |
| Method | Golden captures from the original on `worldvista/vehu:202609` are compared with the Rust output byte for byte. |
| Recording integrity | The corpus has 231 entries. Of these, 230 are RECORDED; both recording runs and the before and after exports are identical. CE-18 is QUARANTINED in the recording and takes BOUNDARY in the comparison. |
| Verdicts | Only usable, non-quarantined CP (common path) and IN (invalid input) cases are in scope. The 200 CP and 13 IN cases all MATCH: `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`. CP covers 150 one-item cases and 50 cases with two to eight items. The 13 BOUNDARY cases sit outside equivalence. The 5 CR (crash recovery) cases MATCH but are counted separately from the in-scope total. CE-04, CE-06 and CE-08 are classed as BOUNDARY rather than invalid input. |
| Capture verdicts | GC-01 to GC-05 each read PASS without normalisation. |
| Recorded crate suite | The full Linux suite records 209 tests passed: 169 library, 20 bridge, 8 corpus and 12 equivalence. Partial suite results are not whole-suite results. A bridge unit failure and failures in parallel bridge tests remain open on macOS. |
| Branch coverage | The cases exercise 47 of 108 branches. Unexercised branches are outside equivalence. |
| Recording host | One host runs the amd64 image under emulation. |
| Increment 1 | OPTION 10270 is NOT COMPARED because file 442 lacks the required `APCD` cross-reference. DO-01 to DO-03 are NOT COMPARED. The increment adds zero routines and zero lines of M. |

A behaviour disposition is not a verdict. Preserve means the port reproduces the behaviour, or the increment requires it. Change marks a deliberate departure. Retire means the option's defined comparison does not reach the behaviour; it is not an approval to retire a path under FBR-04.

| Option | Disposition | Rows |
|---|---|---:|
| OPTION 1901 | Preserve | 26 |
| OPTION 1901 | Retire | 26 |
| OPTION 10270 | Preserve | 5 |
| OPTION 10270 | Retire | 2 |
| Every ported option | Preserve | 4 |
| Every ported option | Change | 2 |

Ranked by rows that change behaviour, then rows a future rule changes; [data/4-parity-matrix.csv](data/4-parity-matrix.csv) holds 65 rows.

| ID | Behaviour or deliberate departure | Business rule | Disposition | Future rule |
|---------------|-----------------------------------------------|--------------|----------|--------------|
| PM-SESS-03 | The read-only store does not reproduce the original's non-business writes, including lookup, device and display scratch data. | None | Change | None |
| PM-SESS-05 | A session transcript has a 1,048,576-byte output limit. A write beyond it ends the output after the last completed prompt without a process-exit newline. | None | Change | None |
| PM-1901-24 | The original defaults to the station flagged as primary, or to the station with the lowest internal entry number only if none is flagged. The port uses the station fixed by its recorded context. | BR-PRCF-004 | Preserve | FBR-01 |
| PM-1901-33 | The order-creation entry requires a defined station, a defined user identifier (DUZ) and a caller-supplied order type. The type, interpreted numerically, must exist in file 442.5 (method of processing). This local guard does not verify sign-in. | BR-PRCH-013 | Retire | FBR-08 and FBR-09 |
| PM-1901-34 | The new-order lookup converts the caller's Using Section to a number. If omitted, the filter still applies with zero. | BR-PRCH-014 | Retire | FBR-08 and FBR-09 |
| PM-1901-35 | The PAT numbering-series lookup in File 442.6 requires a station match. The stored and caller Using Section values must also match numerically. A caller screen can only narrow the results. | BR-PRCH-015 | Retire | FBR-08 and FBR-09 |
| PM-1901-36 | The lookup accepts a six-character alphanumeric answer as a common numbering series only if its three-character key or two-character stem exists. | BR-PRCH-016 | Retire | FBR-08 and FBR-09 |
| PM-1901-37 | The order number combines station and series, and the lookup refuses it if already indexed. | BR-PRCH-017 | Retire | FBR-08 and FBR-09 |
| PM-1901-38 | A new order records the processing method, creating user and creation moment. The order is indexed by its method. | BR-PRCH-018 | Retire | FBR-08 and FBR-09 |
| PM-1901-39 | The lookup locks the next-number counter before use, waiting up to the configured timeout. If it cannot acquire the lock, it tells the caller the series is being edited. | BR-PRCH-019 | Retire | FBR-08 and FBR-09 |
| PM-1901-40 | The counter advances only to the series limit. An attempt to exceed it releases the lock and names the series. | BR-PRCH-020 | Retire | FBR-08 and FBR-09 |

FBR-08 to FBR-10 are intended parity differences subject to customer confirmation. The inquiry does not exercise them. The other 618 classified IFCAP options have no recorded comparison result. Acceptance criteria you sign off on describes the separate review decision.

## Requirements traceability matrix

The programme traces requirements across all VistA domains and packages. A trace links a source rule or option to a requirement. It identifies the work that implements the requirement, the evidence and the criterion the reviewer applies. In IFCAP, including GIP, option requirements trace to work-package criteria. The inquiry illustrates that chain.

```mermaid
flowchart TB
    REQUIREMENT["<nobr>FR-1901-01 (M and Rust)</nobr><br/><nobr>One-item order displayed in full</nobr>"]:::sharedSide
    EVIDENCE["<nobr>Golden capture GC-01 (M)</nobr>"]:::mSide
    STORY["<nobr>ST-PRCH-1901 (Rust)</nobr><br/>Backlog story"]:::rustNode
    CRITERION["<nobr>AC-WP-IFCAP-PRCH (Rust)</nobr><br/><nobr>NOT RUN for the package</nobr>"]:::rustNode
    ACCEPTANCE["<nobr>Acceptance not taken (M and Rust)</nobr>"]:::sharedSide

    REQUIREMENT --> EVIDENCE
    EVIDENCE --> STORY
    STORY --> CRITERION
    CRITERION --> ACCEPTANCE

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef mSide fill:#FFFFFF,stroke:#E69F00,color:#333333
    classDef rustNode fill:#FFFFFF,stroke:#0072B2,color:#333333
    classDef traceLayout line-height:1
    class REQUIREMENT,EVIDENCE,STORY,CRITERION,ACCEPTANCE traceLayout
```

*The inquiry has recorded evidence; its IFCAP work package is not accepted.*

| Name | What it is | What it does | M or Rust side | Phase |
|----------------------|----------------------|---------------------------------|-----------|------------|
| FR-1901-01 (M and Rust) | One-item order displayed in full | Specifies the displayed order class | Both | Thin slice |
| Golden capture GC-01 (M) | Recorded evidence | Supplies the expected output | M | Thin slice |
| ST-PRCH-1901 (Rust) | Backlog story | Assigns the inquiry to WP-IFCAP-PRCH | Rust | Thin slice |
| AC-WP-IFCAP-PRCH (Rust) | NOT RUN for the package | Sets the work-package acceptance criterion | Rust | IFCAP sample, read paths; IFCAP sample, remaining tiers |
| Acceptance not taken (M and Rust) | Customer decision | Records no sign-off | Both | Thin slice |

Target design, High-level design owns the components. Implementation plan, Engineering backlog owns the epics, which group the engineering work. The new epics and criteria are design intent at Low confidence.

| Rule | Requirement | Enforcing component | Backlog epic | Acceptance evidence | Criterion |
|---------|--------------|-----------------|----------|------------------------------------|--------------|
| FBR-01 | FR-FBR-01-01 | Common application code base; facility configuration | EP-X-02 | One code base serves two pilot facilities that differ only in configuration values, with a parity proof at each | AC-FBR-01-01 |
| FBR-02 | FR-FBR-02-01 | Cut-over control | EP-X-06 | One facility cuts over and a rollback is rehearsed while other facilities stay on VistA | AC-FBR-02-01 |
| FBR-03 | FR-FBR-03-01 | Facility version ingest | EP-X-03 | A facility's routines and settings are ingested, and the comparison report against the baseline lists every difference | AC-FBR-03-01 |
| FBR-04 | FR-FBR-04-01 | Difference register; facility configuration | EP-X-04 | Every reported difference carries exactly one class and its handling, and each obsolete item carries the facility's sign-off | AC-FBR-04-01 |
| FBR-05 | FR-FBR-05-01 | Facility parity proof; cut-over control | EP-X-05 | The facility's recorded cases MATCH under its configuration, or each intended difference is signed off, before cut-over is enabled | AC-FBR-05-01 |
| FBR-06 | FR-FBR-06-01 | Facility rollout plan | EP-X-07 | The plan assigns every facility to one of FBR-06's facility types, and one pilot per type is accepted before wider rollout | AC-FBR-06-01 |
| FBR-07 | FR-FBR-07-01 | Facility rollout plan | EP-X-07 | Each group's reference facility is recorded with the customer's confirmation. The facility's recorded behaviour is the group's target-behaviour baseline. Every parity proof in the group compares against that baseline. | AC-FBR-07-01 |
| FBR-08 | FR-FBR-08-01 | Common catalog entry | EP-X-08 | Tests show new entries accept only catalogue values and existing free-text records stay unchanged until the data phase; the intended difference is signed off | AC-FBR-08-01 |
| FBR-09 | FR-FBR-09-01 | Process step guards | EP-X-09 | Tests show an order is refused without a confirmed funds check; the intended difference is signed off | AC-FBR-09-01 |
| FBR-09 | FR-FBR-09-02 | Process step guards | EP-X-09 | Tests show approval routing follows the facility's configured value thresholds; the intended difference is signed off | AC-FBR-09-02 |
| FBR-09 | FR-FBR-09-03 | Process step guards | EP-X-09 | Tests show receipt is reconciled against the expected delivery and over-deliveries are flagged; the intended difference is signed off | AC-FBR-09-03 |
| FBR-10 | FR-FBR-10-01 | Split-purchase flag | EP-X-10 | Tests show repeated purchases of one item below the configured card limit are flagged for review; the intended difference is signed off | AC-FBR-10-01 |
| FBR-11 | FR-FBR-11-01 | Module interface contracts | EP-X-11 | Each module interface has a published contract and a contract test that passes on both sides | AC-FBR-11-01 |
| FBR-12 | FR-FBR-12-01 | Inventory status record | EP-X-12 | A pilot facility publishes the common record read-only, checked against its own inventory; no view is built | AC-FBR-12-01 |

FR-CLASS-07 traces to EP-X-01 and the write-path comparison in Implementation plan, Master test strategy. Its criteria are the Tier 3 clauses of the applicable `AC-WP-IFCAP-*` rows.

Increment 1 traces to a gate criterion, not to a delivery comparison or acceptance of OPTION 10270. The option disposition gate is in Implementation plan, Implementation sequencing.

| Link | What it resolves to | State |
|---------------------|----------------------------------------------------|---------------------------|
| Requirements | FR-10270-01 to FR-10270-05 | No recorded delivery cases |
| Work package | WP-IFCAP-PRCH | Option assigned |
| Story | INC-1 | Build not started |
| Gate record | Delivery-order gate in the crate specification | Baseline decision recorded |
| Entry condition | The build and recording require file 442's `APCD` cross-reference and fresh gate checks. Comparison requires a usable delivery recording. | Awaiting source |
| Build work | Delivery fixture, expected outputs hand-derived from the cross-reference definition, fail-closed reader, entry point and cases | Not started |
| Baseline checks | Five gate checks under AC-INC-1-01 to AC-INC-1-04, with two under AC-INC-1-04 | Executed on the pinned baseline |
| Comparison test | Delivery-order test target | Absent |
| Gate criterion | AC-INC-1-05, the closed-gate record for the pinned baseline | Baseline gate only (Acceptance criteria you sign off on) |

FR-1901-06 traces to `normal_completion_ends_with_process_exit_newline` for order-prompt exit and to the committed GC-01–GC-05 replays in Part 2 of the crate report. The supplemental `input_ends_with_exit` check verifies only the fixture's final input.

The [data/4-traceability-matrix.csv](data/4-traceability-matrix.csv) extract holds one row per requirement and refers back to the same requirement set. The links run both ways: each requirement identifies a criterion, and each linked criterion identifies the behaviour or gate it reviews. Shared checks such as SC-1 support several requirements. Operating limits and fixture checks also apply without adding a functional requirement for every test.

## Acceptance criteria you sign off on

A criterion states what evidence a named reviewer examines and what that evidence must establish. Programme criteria apply across domains and packages. IFCAP's rows make the work-package and option distinctions explicit.

```mermaid
flowchart TB
    accTitle: A criterion is accepted only when the named reviewer records that decision.
    Defined("Defined")
    EvidenceRecorded("Evidence<br/>recorded")
    Remediation("Remediation")
    Reviewed("Reviewed")
    Failed("Failed")
    Accepted("Accepted")

    Defined -- "Required evidence<br/>recorded" --> EvidenceRecorded
    EvidenceRecorded -- "Named reviewer<br/>checks evidence" --> Reviewed
    Reviewed -- "Named reviewer<br/>records acceptance" --> Accepted
    Reviewed -- "Clause<br/>unmet" --> Failed
    Failed -- "Failed criterion<br/>named" --> Remediation
    Remediation -- "New evidence<br/>recorded" --> EvidenceRecorded

    classDef sharedSide fill:#FFFFFF,stroke:#333333,color:#333333
    classDef compactLabels line-height:1.1
    class Defined,EvidenceRecorded,Reviewed,Accepted,Failed,Remediation sharedSide
    class Defined,EvidenceRecorded,Reviewed,Accepted,Failed,Remediation compactLabels
```

*A criterion is accepted only when the named reviewer records that decision.*

| State | Meaning | Entered when | Left when |
|----------------|------------------------------|------------------------|------------------------------|
| Defined | The criterion and its required evidence are specified | The criterion is defined | Required evidence is recorded |
| Evidence recorded | Reviewable evidence exists | The required evidence is recorded | The named reviewer checks it |
| Reviewed | The named reviewer assesses the evidence against the criterion | The reviewer checks the recorded evidence | The reviewer records acceptance or finds a clause unmet |
| Accepted | The named reviewer records a decision in favour of acceptance | The reviewer signs off the criterion | This is the terminal state for that decision |
| Failed | A clause is unmet | The reviewer identifies the unmet clause | Remediation names the failed criterion |
| Remediation | Work is assigned against the failed criterion | A remediation item names the criterion | Fresh evidence is recorded |

The table is grouped by gate order; [data/4-acceptance-criteria.csv](data/4-acceptance-criteria.csv) holds 51 rows. The future-state trace is the evidence inventory for the programme criteria. The increment criteria marked RUN describe only the closed gate on the pinned image. Their baseline results are not pass conditions for a later delivery-order build. The technical delivery contracts and limits remain NOT RUN.

| ID or group | What it decides | Evidence | State |
|---------------------|---------------------------------------|-------------------------|---------------|
| Programme (14) | Future-state requirements, including conditional intended differences | FR-FBR rows in Requirements traceability matrix | Defined |
| IFCAP work packages (18) | Applicable parity clauses for each option family | `AC-WP-IFCAP-*` | No whole-package criterion run |
| Increment (14) | Gate baseline and delivery contracts: output, errors, fixture isolation, capture rejection, public interface, separate integration evidence and limits | `AC-INC-1-*`, SC-2 to SC-8 and SC-13 | Gate baseline recorded; delivery checks not run |
| Crate (1) | The whole crate suite | SC-1 | Recorded suite evidence |
| Limits (4) | Delivery-order latency, resource bounds, invalid-input handling and compatibility | LM-1 to LM-4 in the CSV | NOT RUN |
| AC-FBR-01-01 | Common Rust code base and facility configuration compliant with FR-FBR-01-01. | Requirements traceability matrix: FR-FBR-01-01. | Defined |
| AC-FBR-02-01 | Independent cut-over and rollback for each facility. | Requirements traceability matrix: FR-FBR-02-01. | Defined |
| AC-FBR-03-01 | Complete facility version ingest and comparison against the common baseline. | Requirements traceability matrix: FR-FBR-03-01. | Defined |
| AC-FBR-04-01 | One classification and recorded handling per difference. | Requirements traceability matrix: FR-FBR-04-01. | Defined |
| AC-FBR-05-01 | Accepted facility parity proof before cut-over. | Requirements traceability matrix: FR-FBR-05-01. | Defined |
| AC-FBR-06-01 | Pilot acceptance for each facility type before wider rollout. | Requirements traceability matrix: FR-FBR-06-01. | Defined |
| AC-FBR-07-01 | Each group's parity proofs use the recorded target-behaviour baseline of its customer-confirmed reference facility. | Requirements traceability matrix: FR-FBR-07-01. | Defined |
| AC-FBR-08-01 | Catalogue entry for new records with existing free text unchanged until the data phase. | Requirements traceability matrix: FR-FBR-08-01. | Defined |
| AC-FBR-09-01 | Refusal of orders without a confirmed funds check. | Requirements traceability matrix: FR-FBR-09-01. | Defined |
| AC-FBR-09-02 | Approval routing by facility-configured value thresholds. | Requirements traceability matrix: FR-FBR-09-02. | Defined |
| AC-FBR-09-03 | Receipt reconciliation against expected delivery and flagging of over-deliveries. | Requirements traceability matrix: FR-FBR-09-03. | Defined |
| AC-FBR-10-01 | Review flags for repeated purchases of the same item below the configured card limit. | Requirements traceability matrix: FR-FBR-10-01. | Defined |
| AC-FBR-11-01 | Published module contracts with passing contract tests on both sides. | Requirements traceability matrix: FR-FBR-11-01. | Defined |
| AC-FBR-12-01 | Read-only publication of the common inventory status record without building regional or national views. | Requirements traceability matrix: FR-FBR-12-01. | Defined |
| AC-WP-IFCAP-PRC1 | Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRC2 | All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRC5 | Tier 1: all options accepted under FR-CLASS-01. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCA | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCB | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCD | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCE | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCF | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCG | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCH | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Functional parity matrix records comparison evidence for OPTION 1901 only. The option has no recorded acceptance. | NOT RUN for the package |
| AC-WP-IFCAP-PRCM | Tier 1: all options accepted under FR-CLASS-01. | The option register gives the result: no entry point resolved. Comparison requires the missing entry routines. The evidence records a later accepted comparison or authorised set-aside separately from the register result. A set-aside leaves the option's clause NOT RUN. | NOT RUN: no entry point resolved |
| AC-WP-IFCAP-PRCN | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCO | Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCP | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCR | Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCS | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCT | Tier 1: all options accepted under FR-CLASS-01. Tier 2 (Rust facility layer): all options accepted under FR-CLASS-01. All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCV | All Tier 3 options require acceptance under FR-CLASS-07 by write-path parity. Implementation plan, Master test strategy defines the method. | Per-option parity evidence and the named reviewer's acceptance. | NOT RUN: no ported option |
| AC-INC-1-01 | The file 442 cross-reference list has zero APCD matches. | Crate specification, Delivery order variant, Gate record: file 442 cross-references. Supplying the missing cross-reference under the missing-source rule is expected to change this result. | RUN: pinned image gate record |
| AC-INC-1-02 | The new-style index export has zero APCD matches. | Crate specification, Delivery order variant, Gate record: new-style index export. Supplying the missing cross-reference under the missing-source rule is expected to change this result. | RUN: pinned image gate record |
| AC-INC-1-03 | File 442 field 48, TYPE OF ORDER, is defined at node 23 piece 11. | Crate specification, Delivery order variant, Gate record: data dictionary field check. | RUN: pinned image gate record |
| AC-INC-1-04 | The file 442 order-data export has 5 lines and zero APCD matches. PRCHPAT is the only IFCAP routine that references APCD. | Crate specification, Delivery order variant, Gate record: file 442 data and IFCAP routine checks. | RUN: pinned image gate record |
| AC-INC-1-05 | The gate record marks OPTION 10270 not started because of the missing cross-reference in AC-INC-1-01. It records the check results in AC-INC-1-01 to AC-INC-1-04 and the measured scope in AC-INC-1-06. | Crate specification, Delivery order variant, Gate record. Functional parity matrix, Increment 1, records the comparison status. | RUN: pinned image gate record |
| AC-INC-1-06 | The Increment 1 row in Requirements and acceptance, Functional parity matrix, records the number of routines touched and lines of M newly covered. | The crate specification, Delivery order variant, supplies the increment size for Functional parity matrix, Increment 1. | RUN: pinned image gate record |
| SC-1 | The whole crate suite passes with no failures across the library, bridge, corpus and equivalence targets. Part 3 of the crate report contains exactly one MATCHED corpus result line, byte-identical to the line in Functional parity matrix. The baseline fixture remains at 29,874 nodes. | Functional parity matrix records the suite and golden comparisons GC-01–GC-05. The crate specification, Data worlds, defines the baseline fixture. The suite does not confer acceptance. | RUN: recorded crate baseline |

**Work-package decisions.** A work-package criterion is met only when every applicable clause is accepted for every option. Tier 2 uses the Rust facility layer; Tier 3 uses the method in Implementation plan, Master test strategy. The option disposition gate is in Implementation plan, Implementation sequencing.

**Inquiry sign-off.** The acceptance record reads “Not accepted.” The named reviewer considers three process points. One is proceeding without a passing baseline. Another is making read-only queries of the container environment. The third is running recorder-script checks where only static inspection counts. The reviewer also considers the file-listing rule. The checksum list must include present transcripts, recording metadata, recording summary and the base record if present. The capture reader enforces the rule, but its checks do not replace human sign-off.

| Open item | What needs a decision or confirmation |
|-----------------------|-----------------------------------------------------------------------------|
| FileMan routines | It remains unconfirmed which date and subtree-copy routines the installed system resolves at runtime. |
| Capture arguments | The recording convention splits arguments at spaces and cannot represent a single start-command argument containing spaces. The choice is a start command with no spaces within its arguments or a convention that preserves argument boundaries. |
| Final newline | It remains unconfirmed whether process exit itself completes the partially written record on YottaDB’s piped principal device. YottaDB documents that behaviour for `CLOSE`, not process exit. |
| macOS bridge checks | The macOS bridge evidence gap identified in Functional parity matrix remains open. It is not a recorded parity difference. |
| Test-methods guidance | The test guidance does not describe the fixed terminal context and still predicts failure. The [Functional parity matrix](#functional-parity-matrix) records the capture verdicts. |
| Capture-reading guidance | The guide's recording inventory, context values, fixture list and export scope require correction. Its comparison claims differ from the [Functional parity matrix](#functional-parity-matrix), and its display and pause descriptions are incomplete. |
| Repeated no-match lookup | The work bound for repeated unsuccessful lookups remains undecided. Any bound must preserve the bytes within the supported output range. |

**Decision and remediation.** The named reviewer records acceptance against the criterion and its evidence. A passing comparison supports the decision; it does not take it. FR-CLASS-01 governs intended differences. If a clause fails, the reviewer records the criterion ID, observed result and restore step. The affected scope remains unaccepted, and the reviewer assigns remediation against the failed criterion. The reviewer assesses fresh evidence without changes to the recording, test or pass bar.

## Evidence appendix

**Terms**

| Term | Plain-English meaning |
|-------------------------|---------------------------------------------------------------------------|
| VistA | The VA's health information system. |
| IFCAP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement. |
| GIP | Generic Inventory Package, the IFCAP inventory function. |
| Option | A VistA menu entry that provides a user function. |
| Work package | A family of options grouped for delivery and review. |
| Closure | The set of routines included by a stated dependency measure. |
| FileMan | VistA's database manager. |
| Store | The records available to a session, including those held in M globals. |
| Golden capture | The original transcript and associated evidence for one fixed input and starting store. |
| Corpus | The population of cases defined for comparison. |
| Parity | Agreement with the original under the comparison defined by FR-CLASS-01 and FR-CLASS-07. |
| Pinned image | A fixed VistA image from which recordings are made. |
| MATCH | The comparable values equal the recording byte for byte. |
| MISMATCH | A compared value differs from the recording. |
| BOUNDARY | The case is outside the equivalence claim by class. |
| QUARANTINED | Evidence is held apart because it cannot be used for comparison. |
| NOT COMPARED | No comparison with usable evidence takes place. |
| Set aside | An authorised disposition naming a missing source. Implementation plan, Implementation sequencing defines this disposition. |
| High | Measured in the repository or a recorded run (VERIFIED). |
| Medium | Derived from measured data by a stated method, or stated by the customer (INFERRED). |
| Low | Design intent, extrapolation or a missing input (NOT VERIFIED). |

**Citations**

| Where it is used | What it backs | Citation | Tag |
|------------------|--------------------------------|-------------------------------------|-------------|
| Executive summary; Functional parity matrix | Whole-system baseline, scope of the parity claim and branch coverage | The Technical Specification, §§1.2.2–1.2.3.3 | VERIFIED |
| Functional parity matrix | Published routine closure for the inquiry | `blueprint/understand/05-component-dependency-maps.md:1153–1162` | VERIFIED |
| Functional requirements | Menu records and entry points of the inquiry and delivery-order variant | `blueprint/understand/data/options.csv:95,838` | VERIFIED |
| Functional parity matrix | Static closure as a separate measure, excluded from the exercised figures | `blueprint/understand/data/closures.csv:86,698` | VERIFIED |
| Functional requirements | Option classes, comparison elements and shared requirements | `blueprint/plan/05-functional-requirements.md:74–113,123–133,150–203` | VERIFIED |
| Functional parity matrix | Dispositions, session behaviours and roll-up by named option | `blueprint/plan/06-functional-parity-matrix.md:69–97,194–207,227–260` | VERIFIED |
| Requirements traceability matrix | Trace fields, delivery gate chain and inquiry evidence | `blueprint/plan/07-requirements-traceability-matrix.md:76–90,156–186,194–226,232–254,256–290` | VERIFIED |
| Acceptance criteria you sign off on | Gate baseline, work-package criterion IDs and failed-criterion handling | `blueprint/plan/08-acceptance-criteria.md:94–107,155–205,225–241` | VERIFIED |
| Functional parity matrix | Classification population and exercised walk | `blueprint/tools/plan/tiers.csv:621–629,634–636` | VERIFIED |
| Acceptance criteria you sign off on | Applicable tier clauses and the PRCM register population | `blueprint/tools/plan/work.csv:97–100,621–638` | VERIFIED |
| Functional parity matrix; Requirements traceability matrix; Acceptance criteria you sign off on | Full crate suite, class changes, capture and corpus verdicts, FR-1901-06 capture replays, open items and acceptance record | `rust/ifcap-po-inquiry/REPORT.md:1890,1899,2078–2112,2139–2146,2670–2681,2687–2689,2696–2698` | VERIFIED |
| Functional parity matrix; Requirements traceability matrix | PM-1901-21: Rust subaccount line lookup and order flag; FR-1901-06: order-prompt exit and its newline | `rust/ifcap-po-inquiry/src/inquiry.rs:2432–2448,3638–3653` | VERIFIED |
| Requirements traceability matrix | FR-1901-06: fixture check for the final caret input | `rust/ifcap-po-inquiry/tests/equivalence.rs:145–146` | VERIFIED |
| Functional parity matrix; Acceptance criteria you sign off on | Inquiry selection, reader integrity, session output limit, process points, final-newline scope and delivery-order gate and limits | `rust/ifcap-po-inquiry/SPEC.md:50,1457–1470,1525,1551,1595,4081–4086,4102–4169,4183–4193,4201–4212` | VERIFIED |
| Functional parity matrix; Acceptance criteria you sign off on | Full suite composition, host and pending sign-off | `rust/ifcap-po-inquiry/readMeToRun.md:33,74–76` | VERIFIED |
| Functional parity matrix | Corpus membership, CP item counts and the BOUNDARY classification of CE-18 | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv:2–232` | VERIFIED |
| Functional parity matrix | Recording and export identity and case recording status | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/run-summary.txt:1–3,221` | VERIFIED |
| Functional parity matrix | PM-1901-21: M subaccount line lookup and order flag | `Packages/IFCAP/Routines/PRCHDP2.m:62–63` | VERIFIED |
| Functional parity matrix | PM-1901-33: local order-creation preconditions | `Packages/IFCAP/Routines/PRCHPAT.m:7` | VERIFIED |
| Functional requirements; Requirements traceability matrix | Rule basis and enforcing components | Business rules and security, Future-state business rules; Target design, High-level design | INFERRED |
| Requirements traceability matrix | Planned epic links and write-path proof | Implementation plan, Engineering backlog; Implementation plan, Master test strategy | NOT VERIFIED |

**How each figure was measured**

| Figure or count | Basis |
|---------------------------|-------------------------------------------------------------------------|
| Requirements per rule | The breakdown groups the FR-FBR requirements by source rule. The requirement table and traceability extract use the same identifiers. |
| Recorded case counts and verdicts | The counts group manifest entries by class and join the recording status by case. The crate report supplies the comparison verdicts. |
| Behaviour dispositions | The matrix groups parity rows by option and disposition. It includes PM-SESS-07 with the delivery-order option. |
| Criteria | The counts group criterion IDs by gate. Each work-package criterion includes clauses only for tiers with classified options in that package, as listed in `blueprint/tools/plan/work.csv:621–638`. Recording status does not affect which clauses apply. |

**Assumptions and open questions**

- The recording environment and exercised branch limit are given in Functional parity matrix. No comparable evidence for other facility versions is stated in the plan (Low).
- FR-CLASS-04 and FR-CLASS-07 describe application-wide per-user authorisation and write-path parity as design intent (Low).
- The proposed epics and acceptance tests in Requirements traceability matrix describe evidence the customer can require (Low). They do not report that tests have passed.
- Open sign-off points and technical questions are listed in Acceptance criteria you sign off on. The delivery-order gate depends on the source identified in Functional parity matrix.

**Data files**

| File | Columns |
|-------------------------------|---------------------------------------------------------------------|
| [data/4-parity-matrix.csv](data/4-parity-matrix.csv) | `row_id`, `option`, `behaviour`, `business_rule_id`, `disposition`, `evidence`, `changed_by_future_rule` |
| [data/4-traceability-matrix.csv](data/4-traceability-matrix.csv) | `requirement_id`, `requirement`, `source`, `work_package`, `backlog_item`, `test`, `acceptance_criterion`, `status` |
| [data/4-acceptance-criteria.csv](data/4-acceptance-criteria.csv) | `criterion_id`, `group`, `decides`, `evidence`, `state`, `requirement_ids` |
