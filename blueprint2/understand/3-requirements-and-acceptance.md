# Requirements and acceptance

## Executive summary

Requirements, the parity claim and the sign-off set are what a customer reads before accepting any ported VistA option. VistA is the VA's health information system, and Rust is the memory-safe language of the common application. Parity means the Rust version prints exactly what the recording holds. The requirements cover the read-only purchase-order inquiry already ported to Rust, and the twelve future-state rules that Target design, Target-state architecture must meet.

Five findings frame the decision.

- **35 requirements.** Twenty-one are recorded. Ten are input classes of the ported option, five of the gated delivery-order increment, and six obligations every later ported option inherits. Fourteen more cover the twelve future-state rules.
- **213 of 213 in-scope corpus cases MATCH, with 0 MISMATCH.** The corpus is the fixed set of 231 recorded cases. Thirteen boundary cases sit outside that claim, and five crash-recovery cases are counted apart from it.
- **42 criteria are yours to sign off.** Six belong to the increment, eighteen to the work packages and fourteen to the crate. Four are the measurable outcome limits.
- **The thin slice is not yet accepted.** Its acceptance record reads "Not accepted." The programmatic evidence is recorded. Three process points and one file-listing rule await a human decision.
- **Increment 1 added nothing.** Its gate is closed because one dictionary definition is absent. It covers zero routines and zero lines of M, the programming language VistA is written in.

Next step: take the acceptance decision on the thin slice. Accepting it accepts the standard every later option must meet, because the same chain — recording, comparison, verdict, criterion — judges each of them. Declining it overturns nothing already recorded, and it keeps the record honest.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

## Functional requirements

A functional requirement here is one claim about one ported option. The Rust port reproduces the original's output for one input class. Three elements are compared and no others: the transcript bytes, the return value and the store left unchanged.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true, showDataLabelOutsideBar: true, height: 300, xAxis: { labelFontSize: 13.5 } }
  themeCSS: 'text[font-size="23px"]{font-size:16px}'
---
xychart-beta
    title "Future-state requirements per rule"
    x-axis ["FBR-01", "FBR-02", "FBR-03", "FBR-04", "FBR-05", "FBR-06", "FBR-07", "FBR-08", "FBR-09", "FBR-10", "FBR-11", "FBR-12"]
    y-axis "Requirements" 0 --> 8
    bar [1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1]
```

*Every future-state rule carries at least one testable requirement: fourteen requirements over twelve rules, with FBR-09 holding three. Bar chart, Mermaid.*

| Bar | Value | Unit | What it means |
|---|---|---|---|
| FBR-01 | 1 | Requirements | One requirement states the single common code base every facility runs |
| FBR-02 | 1 | Requirements | One requirement states adoption facility by facility, each with its own cut-over |
| FBR-03 | 1 | Requirements | One requirement states that every facility version is ingested before onboarding |
| FBR-04 | 1 | Requirements | One requirement states that every facility difference is classified into one of four classes |
| FBR-05 | 1 | Requirements | One requirement states a parity proof for each facility before its cut-over |
| FBR-06 | 1 | Requirements | One requirement states that facilities are clustered into five types, each with a pilot |
| FBR-07 | 1 | Requirements | One requirement states a reference site for each group of facilities |
| FBR-08 | 1 | Requirements | One requirement states structured catalog entry for new item, vendor and order records |
| FBR-09 | 3 | Requirements | Three requirements state the process steps in order: funds check, approval, receipt |
| FBR-10 | 1 | Requirements | One requirement states that repeated small purchases under a card threshold are flagged |
| FBR-11 | 1 | Requirements | One requirement states that modules exchange data only through defined interfaces |
| FBR-12 | 1 | Requirements | One requirement states read-only visibility above the facility |

Each requirement reads as one line, and [data/3-traceability-matrix.csv](data/3-traceability-matrix.csv) carries the full row. Confidence rates how well the evidence behind a requirement supports it, not how certain its wording is.

| ID | Requirement | Source option or rule | Confidence |
|---|---|---|---|
| FR-1901-01 | OPTION 1901 reproduces the original for the GC-01 class: a one-item order displayed in full | OPTION 1901 | High |
| FR-1901-02 | The GC-02 class: a three-item order, so the item loop runs more than once | OPTION 1901 | High |
| FR-1901-03 | The GC-05 class: a two-item order whose status name is not the default | OPTION 1901 | High |
| FR-1901-04 | The GC-03 class: a well-formed order number that no order holds | OPTION 1901 | High |
| FR-1901-05 | The GC-04 class: an answer the lookup rejects as malformed | OPTION 1901 | High |
| FR-1901-06 | The exit input at an order prompt, the last answer of every capture | OPTION 1901 | High |
| FR-1901-07 | The common-path corpus class: 200 generated orders | OPTION 1901 | High |
| FR-1901-08 | The invalid-input corpus class: 13 edge-input cases | OPTION 1901 | High |
| FR-1901-09 | The boundary corpus class: 13 cases that halt, inventing no output | OPTION 1901 | High |
| FR-1901-10 | The crash-recovery corpus class: five capture sequences replayed on a second world | OPTION 1901 | High |
| FR-10270-01 | A delivery-order display over an order whose delivery field carries the variant's value | OPTION 10270 | Low |
| FR-10270-02 | The variant's no-match class: an order the delivery screen must not offer | OPTION 10270 | Low |
| FR-10270-03 | The variant's display text: the delivery heading and the buyer label | OPTION 10270 | Low |
| FR-10270-04 | The variant's exit class at the order prompt | OPTION 10270 | Low |
| FR-10270-05 | The flag selecting the variant is set before the session and cleared after it | OPTION 10270 | Low |
| FR-CLASS-01 | A ported option's transcript is byte-identical to the recording, with no normalisation closing a gap | Every ported option | High |
| FR-CLASS-02 | Only exercised branches are implemented; a session reaching an unexercised branch invents no output | Every ported option | High |
| FR-CLASS-03 | The store is unchanged after every session: the port reads globals and writes none | Every ported option | High |
| FR-CLASS-04 | No caller supplies an identity; every session runs under the fixed recorded context | Every ported option | High |
| FR-CLASS-05 | A capture recorded under a different context is rejected rather than compared | Every ported option | High |
| FR-CLASS-06 | The verdict words keep their meanings, and a case with no recording is never a pass | Every ported option | High |
| FR-FBR-01-01 | Every facility runs the same Rust code base; a facility difference is a configuration value, never a per-facility code branch | FBR-01 | Medium |
| FR-FBR-02-01 | Each facility has its own cut-over state, and its current VistA keeps serving until that facility's cut-over is accepted | FBR-02 | Low |
| FR-FBR-03-01 | Before onboarding, a facility's routines and settings are ingested and every difference from the common baseline is reported | FBR-03 | Medium |
| FR-FBR-04-01 | Every reported difference carries exactly one class — same job another way, local need, defect, obsolete — and that class's handling | FBR-04 | Medium |
| FR-FBR-05-01 | A facility cuts over only when its recorded cases match the common application with its configuration, or each intended difference is signed off | FBR-05 | Medium |
| FR-FBR-06-01 | Facilities are grouped into the five facility types, and at least one pilot per group precedes wider rollout | FBR-06 | Low |
| FR-FBR-07-01 | A group's reference facility, once the customer confirms it, supplies that group's target behaviour | FBR-07 | Low |
| FR-FBR-08-01 | New item, vendor and order entries take coded or selected values from a common catalog; existing free-text records are unchanged | FBR-08 | Low |
| FR-FBR-09-01 | An order cannot be placed without a confirmed funds check | FBR-09 | Low |
| FR-FBR-09-02 | Approval follows dollar thresholds | FBR-09 | Low |
| FR-FBR-09-03 | Receipt is reconciled against the expected delivery, and over-deliveries are flagged | FBR-09 | Low |
| FR-FBR-10-01 | Repeated small purchases of the same item under a purchase card threshold are flagged for review | FBR-10 | Low |
| FR-FBR-11-01 | Modules exchange data only through defined interfaces with published contracts | FBR-11 | Medium |
| FR-FBR-12-01 | Each facility can publish a common, read-only inventory status record; regional and national views are a follow-on | FBR-12 | Medium |

Each future-state requirement traces here to its rule, its enforcing component and its verification method. A golden capture is a byte-exact recording of what the VistA original printed for one input.

| ID | Rule | Enforcing component | Verification method | Delivery scope class |
|---|---|---|---|---|
| FR-FBR-01-01 | FBR-01 | Common application code base; facility configuration | No method stated yet | In delivery scope |
| FR-FBR-02-01 | FBR-02 | Cut-over control | No method stated yet | Designed, not delivered |
| FR-FBR-03-01 | FBR-03 | Facility version ingest | A facility's golden captures | In delivery scope |
| FR-FBR-04-01 | FBR-04 | Difference register; facility configuration | A facility's golden captures | In delivery scope |
| FR-FBR-05-01 | FBR-05 | Facility parity proof; cut-over control | A facility's golden captures | In delivery scope |
| FR-FBR-06-01 | FBR-06 | Facility rollout plan | No method stated yet | Designed, not delivered |
| FR-FBR-07-01 | FBR-07 | Facility rollout plan | No method stated yet | Designed, not delivered |
| FR-FBR-08-01 | FBR-08 | Common catalog entry | Signed-off intended differences | New behaviour, customer to confirm |
| FR-FBR-09-01 | FBR-09 | Process step guards | Signed-off intended differences | New behaviour, customer to confirm |
| FR-FBR-09-02 | FBR-09 | Process step guards | Signed-off intended differences | New behaviour, customer to confirm |
| FR-FBR-09-03 | FBR-09 | Process step guards | Signed-off intended differences | New behaviour, customer to confirm |
| FR-FBR-10-01 | FBR-10 | Split-purchase flag | Signed-off intended differences | New behaviour, customer to confirm |
| FR-FBR-11-01 | FBR-11 | Module interface contracts | A contract test per interface | In delivery scope |
| FR-FBR-12-01 | FBR-12 | Inventory status record | No method stated yet | In delivery scope, common record only |

Those component names are the ones Business rules and security appendix, Future-state business rules sets out. No backlog item and no acceptance criterion yet covers these fourteen requirements, and no identifier is invented to fill either cell. That gap carries Low confidence. The only version measured is the pinned VistA image, a fixed, versioned copy of a VistA system. Statements about any facility version other than the pinned image are design intent, Low or Medium. The share of differences per class is unknown, because no other facility version was measured.

Eight statements look like requirements and are not, so that no reader mistakes a boundary for an omission.

| Boundary | Why it is not a functional requirement |
|---|---|
| A write path | The port has no write path; creating, editing, receiving and cancelling orders are outside its scope |
| A performance requirement beyond the four measurable limits | The four outcome limits already bind every later ported option, and a second statement would duplicate them |
| A data migration | FileMan globals stay where they are, and the migration is code only |
| A user-interface change | No screen is redesigned, and a ported option reuses the display that exists |
| A new business capability or a further option | Every capability beyond these two options belongs to a later increment in the backlog |
| A Rust requirement for a FileMan facility the crate lacks | Print and sort templates, date prompts, queued jobs and full-screen forms stay served by M during coexistence |
| A recording or a container run | A requirement states what a recording must contain; a case without one is NOT COMPARED |
| An acceptance | Acceptance is a recorded, deliberate act by the customer, never a property a passing test confers |

A requirement is therefore met or it is not, with no partial credit inside one. Every identifier is assigned once and never renumbered. `FR-1901-01` is the first requirement of OPTION 1901, and `FR-CLASS-01` the first obligation every ported option inherits. `FR-FBR-09-02` is the second requirement resting on the ninth future-state rule. The parity matrix, the traceability matrix and the acceptance criteria all join on these identifiers.

## Functional parity matrix

The ported option is OPTION 1901, menu option `PRCH DISPLAY PO`, entered at `EN3^PRCHRPT`. The parity matrix gives each behaviour of the two options one disposition: preserve, change deliberately, or retire. A behaviour is retired when no case reaches it.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true, showDataLabelOutsideBar: true }
---
xychart-beta
    title "The 231 recorded cases by verdict"
    x-axis ["MATCH", "BOUNDARY", "MISMATCH", "NOT COMPARED", "QUARANTINED"]
    y-axis "Cases" 0 --> 240
    bar [218, 13, 0, 0, 0]
```

*No case mismatches: 218 of 231 cases MATCH and 13 take BOUNDARY, with three verdict counts at zero. Bar chart, Mermaid.*

| Bar | Value | Unit | What it means |
|---|---|---|---|
| MATCH | 218 | Cases | The Rust transcript equals the recording byte for byte |
| BOUNDARY | 13 | Cases | Outside equivalence by class, so the recording is kept for a later round |
| MISMATCH | 0 | Cases | No case differs from its recording |
| NOT COMPARED | 0 | Cases | No case lacks a usable recording; a case without one is never a pass |
| QUARANTINED | 0 | Cases | No case takes this verdict; the case quarantined at recording takes BOUNDARY instead, by class rule |

![Every in-scope case matches: 213 of 213, with 13 boundary cases outside the claim. Stacked bar, Vega-Lite.](charts/3-cases-by-class-and-verdict.svg)

*Every in-scope case matches: 213 of 213, with 13 boundary cases outside the claim. Stacked bar, Vega-Lite.*

| Bar | Value | Unit | What it means |
|---|---|---|---|
| CP, common path | 200 | Cases | MATCH; BOUNDARY, MISMATCH, NOT COMPARED and QUARANTINED are 0 |
| IN, invalid input | 13 | Cases | MATCH; BOUNDARY, MISMATCH, NOT COMPARED and QUARANTINED are 0 |
| BOUNDARY | 13 | Cases | BOUNDARY; MATCH, MISMATCH, NOT COMPARED and QUARANTINED are 0 |
| CR, crash recovery | 5 | Cases | MATCH; BOUNDARY, MISMATCH, NOT COMPARED and QUARANTINED are 0 |

The five crash-recovery cases match, and they are counted apart from the 213 in-scope cases.

Chart data and spec: [charts/3-cases-by-class-and-verdict.vl.json](charts/3-cases-by-class-and-verdict.vl.json)

The matrix holds 65 rows: 52 for the ported option, 6 for the delivery-order variant and 7 for behaviours outside the catalogue. Its dispositions are preserve 35, change 2 and retire 28. The full matrix is the linked file: [data/3-parity-matrix.csv](data/3-parity-matrix.csv). Two of the 65 rows depart from the original deliberately rather than by accident. The port reads the store and never writes it, and one session's output is bounded at 1,048,576 bytes. Both are recorded departures, and every case stays far below the bound, the five transcripts running from 101 to 1,852 bytes. Every other preserved row is kept unchanged.

The corpus holds 231 recorded cases of the one ported option, and every case carries a verdict. The recording was made on the pinned VistA image, `worldvista/vehu:202609`. The in-scope line `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` covers common-path and invalid-input cases only. Each excluded case is accounted for by its class.

| The 231 cases | Cases | Why it is where it is |
|---|---|---|
| In scope, common path | 200 | Generated orders inside the implemented branches, every one MATCH |
| In scope, invalid input | 13 | Edge-input cases the recording finally classes as invalid input, every one MATCH |
| Boundary | 13 | Each halts at a branch the port does not implement, which is the case's designed outcome |
| Crash recovery | 5 | The five capture sequences replayed on a second world; each MATCH, each world-independent, counted apart |
| Total | 231 | 213 in scope + 13 boundary + 5 crash recovery |

The corpus was specified as 16 invalid-input and 10 boundary cases, and 13 of each were recorded. Three cases — CE-04, CE-06 and CE-08 — moved from invalid input to boundary. All three sit on the same not-implemented branch, and no case was dropped. CE-18 is quarantined at recording because the original pages a help listing and writes a carriage return. It was never compared, and it takes BOUNDARY because a boundary-class case takes BOUNDARY before any other rule. The other 230 cases are RECORDED, and the two recording runs and their exports are identical.

The five golden captures GC-01 to GC-05 each read PASS, and no normalisation rule was needed to reach that. The crate's suite is 209 tests passed and 0 failed: 169 library, 20 bridge, 8 corpus and 12 equivalence. Branch coverage is 47 exercised and implemented of 108 branches, leaving 61 not exercised; that limit carries High, recorded confidence. Every unexercised branch is outside equivalence by design.

Increment 1 is NOT COMPARED. OPTION 10270's gate is closed because the file-442 `APCD` cross-reference is absent from the package tree. No input class for the variant can therefore be built, and no expected transcript derived. Cases DO-01 to DO-03 are NOT COMPARED, and the increment added zero routines and zero lines of M. It has no outcome values to report, which is a measured zero rather than a projection.

Nine current-state rules are changed by a future-state rule, in two entries: BR-PRCF-004, and the range BR-PRCH-013 to BR-PRCH-020. Every other preserved rule is kept as it stands.

| Current rule | Changed by | How | Confidence |
|---|---|---|---|
| BR-PRCF-004, the station taken from the site parameter and fixed at 500 in the port | FBR-01 | The station becomes a facility configuration value | Medium |
| BR-PRCH-013 to BR-PRCH-020, the order-creation path | FBR-08 and FBR-09 | New orders gain catalog entry and a funds-check precondition, on a write path the port does not reproduce | Low |

Three future-state rules are intended parity differences rather than preserved behaviour, and each awaits the customer's confirmation. FBR-08 changes how new records are entered, and FBR-09 puts a funds check before an order and approval thresholds behind it. FBR-10 flags repeated small purchases under a card threshold. The ported option reaches none of the three, because it displays orders and writes nothing.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

## Requirements traceability matrix

A traceability row joins one requirement to its work package, its backlog item and the test that proves it. It also joins the acceptance criterion that closes the requirement. The 35 rows are the linked file: [data/3-traceability-matrix.csv](data/3-traceability-matrix.csv).

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
  A["FR-1901-01 to FR-1901-10<br/>ten requirements"] --> B["WP-IFCAP-PRCH<br/>the work package"]
  B --> C["ST-PRCH-1901<br/>the backlog story"]
  C --> D["Equivalence tests<br/>and GC-01 to GC-05"]
  D --> E["AC-WP-IFCAP-PRCH<br/>the package criterion"]
  E --> F["Acceptance<br/>not yet taken"]
```

*One requirement can be followed to its proof and its unsigned sign-off. Flowchart, Mermaid.*

| Node | What it holds |
|---|---|
| FR-1901-01 to FR-1901-10 | Ten requirements, one per input class: five fixed by the golden captures, one by the exit input, and four by the corpus classes |
| WP-IFCAP-PRCH | The work package holding both options, 193 options of which one is ported |
| ST-PRCH-1901 | The backlog story recording what the delivered port took, and the template for the stories that follow |
| Equivalence tests and GC-01 to GC-05 | The twelve equivalence tests that print the per-case verdicts and write the report, and the five golden captures, each reading PASS |
| AC-WP-IFCAP-PRCH | The package criterion that closes the chain: NOT RUN for the package, met for the ported option |
| Acceptance | A recorded deliberate act by a named reviewer, not taken |

Coverage holds in both directions. All 21 recorded identifiers appear in the matrix, and the matrix names none that the requirement set does not hold. No requirement floats free and none is invented. Seventeen of the 18 work packages carry no requirement, because no option in them is ported. A requirement is stated only over a ported option, so each of the seventeen is traced to the criterion that would close it.

Increment 1's chain ends at a gate criterion rather than at a test result, and every link resolves.

| Link | What it resolves to | State |
|---|---|---|
| The requirement | FR-10270-01 to FR-10270-05, five input classes of one option | No evidence: no class can be built |
| The work package | WP-IFCAP-PRCH | Placed once |
| The story | INC-1, the increment's story | NOT STARTED as a build |
| The gate task | The gate record in the crate's specification | Delivered |
| The entry condition | Obtain the one missing dictionary definition and re-run the gate | Open |
| The build tasks | A fixture world, hand-derived expected outputs, a fail-closed reader and the cases | Not attempted |
| The test that runs | The five gate checks | Run |
| The test that cannot | A delivery test target, which the tree does not hold | Absent |
| The acceptance criterion | AC-INC-1-05, the gate record | Met |

The orphan check settles what sits on the other side of the join. One test target and one criterion are assigned to requirements that already exist, being the end-to-end capture test and the crate-level suite command. The remaining items are infrastructure, resource limits or document gates, and each is named with the record that owns it. On the requirement side the orphan list is empty.

The fourteen future-state requirements trace to their rules, their enforcing components and a verification method. Each of the fourteen carries "no backlog item yet" and "no acceptance criterion yet" in the matrix, and those missing links carry Low confidence. That absence is carried openly rather than filled with an invented identifier. Until those links exist, the fourteen requirements can be neither scheduled nor signed off. Every cell either resolves to an identifier another record owns or states that no such record exists yet. No cell carries a plausible-looking invented string.


## Acceptance criteria you sign off on

The 42 criteria a customer signs off fall into four groups. Six belong to the increment, eighteen to the work packages and fourteen to crate level. Four are the measurable outcome limits.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
stateDiagram-v2
    [*] --> Defined
    Defined --> EvidenceRecorded: the command runs and its output is recorded
    EvidenceRecorded: Evidence recorded
    EvidenceRecorded --> Reviewed: a named reviewer applies the pass bar
    Reviewed --> Accepted: a recorded, deliberate act
    Reviewed --> Failed: a clause is not met
    Failed --> Remediation: a story names the failing criterion
    Remediation --> EvidenceRecorded: the evidence is produced again
    Accepted --> [*]
```

*Acceptance is a recorded decision, not a consequence of a passing test. The evidence for the thin slice is recorded and the decision is not taken. State diagram, Mermaid.*

| State | Meaning | Entered when | Left when |
|---|---|---|---|
| Defined | The criterion exists with its pass bar and its evidence named | The criterion is written | Its command first runs |
| Evidence recorded | The command has run and its output is on file | The producer records the output | A reviewer opens it, or the evidence is superseded |
| Reviewed | A named reviewer has applied the pass bar | The review happens | The decision is recorded |
| Accepted | The decision is recorded as an acceptance | A deliberate act, in a commit with its trail | The item is reopened by a later change |
| Failed | A clause of the pass bar is not met | The reviewer finds a clause unmet | A remediation story closes |
| Remediation | A story carries the failing criterion back to the work | A failure or a condition is recorded | The evidence is produced again and re-reviewed |

| ID | What it decides | Evidence | State |
|---|---|---|---|
| AC-INC-1-01 | File 442's cross-reference list carries no delivery-order index | The gate command's output | RUN: 0 matches |
| AC-INC-1-02 | The new-style index export carries none either | The gate command's output | RUN: 0 matches |
| AC-INC-1-03 | The field the variant screens on is present as 442,48 at node 23 piece 11 | The dictionary node | RUN: defined there |
| AC-INC-1-04 | The name appears in no order data and in one routine only | Two searches | RUN |
| AC-INC-1-05 | The gate record states the results and marks the increment not started | The specification section | RUN: the record is delivered |
| AC-INC-1-06 | The increment's size: zero lines newly covered, zero routines touched | The empty diff under the package tree | RUN: measured zero |
| AC-WP-IFCAP-PRC1 | Its two print-template options reproduce the original byte for byte | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRC2 | Its single option, T3, reproduces the read path, the write path staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRC5 | Its single read-only option reproduces the original byte for byte | The package's recorded case | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCA | Its 50 options, of which 17 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCB | Its 52 options, of which 19 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCD | Its 12 options, of which 6 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCE | Its 14 options, of which 11 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCF | Its 71 options, of which 39 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCG | Its 8 options, of which 6 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCH | Its 193 options, of which 121 are T3, reproduce their read paths, the write paths staying in M | The five capture verdicts and the corpus line | NOT RUN for the package: one of 193 ported |
| AC-WP-IFCAP-PRCM | Its four options carry no exercised closure, so the criterion is the register statement | Each option's own register row | NOT RUN: no entry point resolved |
| AC-WP-IFCAP-PRCN | Its 35 options, of which 23 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCO | Its 5 options, of which 1 is T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCP | Its 100 options, of which 49 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCR | Its single print-template option reproduces the original byte for byte | The package's recorded case | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCS | Its 58 options, of which 28 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCT | Its 10 options, of which 7 are T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| AC-WP-IFCAP-PRCV | Its two options, both T3, reproduce their read paths, the write paths staying in M | The package's recorded cases | NOT RUN: no ported option |
| SC-1 | Existing behaviour is unchanged: the whole suite passes | The suite's own run | RUN: 209 passed, 0 failed |
| SC-2 | The first delivery-order contract | A delivery test target | NOT RUN: the increment is closed |
| SC-3 | The other two delivery-order contracts | The same target | NOT RUN: the increment is closed |
| SC-4 | A corrupt-store case returns an error and never panics | The same target | NOT RUN: the increment is closed |
| SC-5 | Fixture isolation and integrity | The same target | NOT RUN: the increment is closed |
| SC-6 | The capture reader fails closed, and with no recordings every case reads NOT COMPARED | The same target | NOT RUN: the increment is closed |
| SC-7 | The delivery path is reachable through the public interface | The same target | NOT RUN: the increment is closed |
| SC-8 | Integration is checked apart from unit tests, and the report carries the increment's part | Both runs and the report | NOT RUN: nothing was built to report |
| SC-9 | Scripts, commit order and scope | The scripts, the log and the diff | RUN, with one clause failed: the commit order |
| SC-10 | Lint, format and documentation build | The three commands | RUN: exit 0 each, no warning |
| SC-11 | The final re-run of the set on the combined tree | The criteria re-run in order | RUN on one tree; the combined-tree run is owed |
| SC-12 | Run records and graceful degradation | The ledger, the log and a placeholder search | RUN, with one recorded exception for measured data |
| SC-13 | The measurable limits hold and their values are written down | Timed and stress runs | NOT RUN: the function they measure was not built |
| SC-14 | The document set passes its own checker | The checker's report | RUN: seven checks, no failure |
| LM-1 | Latency: a delivery case within one second and within five times the ported inquiry | Twenty timed runs per case | NOT RUN: not measured |
| LM-2 | Resources: output within the session limit, no forbidden call, world A unchanged | A static search and the reader | NOT RUN: the output value is not measured |
| LM-3 | Hostile input: every input answered, no panic, each within five seconds | Ten thousand inputs | NOT RUN: not measured |
| LM-4 | Compatibility: pinned versions and edition, no dependency, additive interface | The pinned files and the two byte-identity diffs | NOT RUN: the additive clause is vacuous |

The thin slice is the worked example of sign-off, and its criteria are the crate-level ones that touch it. Its evidence is recorded: the five captures read PASS, and the suite passes 209 tests. The corpus line reads `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, with the 13 boundary and 5 crash-recovery cases counted apart. Its acceptance record nonetheless reads "Not accepted.", because three process points and one file-listing rule await a human decision. That gap carries High, recorded confidence. Seven further items, O-04, O-07, O-10, O-12, O-13, O-14 and O-15, remain open, each restated below in plain words. Nothing in the set changes that reading, and no criterion's state is an acceptance.

| Open item | What it asks | Confidence |
|---|---|---|
| O-04 | Which FileMan date and subtree-copy routines are installed at runtime | High, recorded |
| O-07 | The argument convention of the capture start command | High, recorded |
| O-10 | The newline a process exit writes after the last prompt | High, recorded |
| O-12 | Two failures on macOS: one bridge unit test, and parallel runs of the bridge tests | High, recorded |
| O-13 | Which sentences in the frozen team file `testingMethods.md` are now false | High, recorded |
| O-14 | Which sentences in the frozen team file `tests/golden/ifcap/README.md` are now false | High, recorded |
| O-15 | One session's work when it repeats an absent value | High, recorded |

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

Acceptance is a separate act. A criterion is met when its command has run and its output is recorded. Acceptance is a decision a named reviewer records, in one commit with its ledger row and any log entry it relied on. Only a PASS and a MATCH may be cited in support of one. Only a MISMATCH or a PASS that becomes a failure fails a criterion. A boundary case, a quarantined case and a case with no recording are reported states. They can be present in an accepted delivery and can never be counted towards one.

A failed criterion is recorded rather than repaired. The row keeps its identifier and gains the observed output, and the work package is not accepted. The failure is logged with its restore step, and nothing is patched to make it pass. No recording is edited, no test is relaxed and no pass bar is reworded. A rejection returns as a story naming the failing criterion, and the evidence is produced again at the new commit.

Each criterion is a command or an observation with a pass bar a reviewer applies without judgement. Each carries the state its own record shows.

Seven further criteria grade the plan's own analysis documents; they sit outside what the customer signs.


## Evidence appendix

**Terms**

| Term | Plain-English meaning |
|---|---|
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
| Pinned image | A fixed, versioned copy of a VistA system used for every recording |
| Normalisation | The documented rules applied to output before comparison; for the five golden captures there are none |
| Work package | One family of options ported, proved and accepted together; 18 in all |
| Tier (T1, T2, T3) | Effort class of an option, set by the hardest feature on the path it runs: T1 is read-only screen dialogue; T2 adds FileMan print or sort templates, date prompts, queued jobs or full-screen forms; T3 writes data or drives an RPC, an HL7 interface or a background job |
| Facility configuration | The settings that express a facility's legitimate local needs in the common application |
| Corpus class | The label a case carries: common path (CP), invalid input (IN), boundary (BOUNDARY) or crash recovery (CR) |

**Citations**

Executive summary:

- Its 35 requirements, in-scope corpus line, 18-case reconciliation, 42 criteria and acceptance record are each cited under the groups that follow. VERIFIED

Functional requirements:

- The 21 recorded identifiers, the requirement form and the eight boundaries: `blueprint/plan/05-functional-requirements.md:100-113`, `:78-84`, `:125-133`, `:152-163`, `:179-183`, `:197-202`, `:212-219`. VERIFIED
- The future-state requirement text for each rule comes from the customer's future-state rule table, and the identifiers `FR-FBR-*` are assigned in this set. INFERRED
- The traceability obligations on a future-state requirement rest on the same source. INFERRED

Functional parity matrix:

- The 65 parity rows and their roll-up: `blueprint2/understand/data/3-parity-matrix.csv`; `blueprint/plan/06-functional-parity-matrix.md:243-262`. VERIFIED
- The ported option's menu option and entry point, `PRCH DISPLAY PO` at `EN3^PRCHRPT`: `rust/ifcap-po-inquiry/REPORT.md:2687`. VERIFIED
- The pinned image tag, `worldvista/vehu:202609`: `rust/ifcap-po-inquiry/REPORT.md:2689`. VERIFIED
- The 1,048,576-byte session output bound: `rust/ifcap-po-inquiry/SPEC.md:1525`. VERIFIED
- The corpus class table and the in-scope line: `rust/ifcap-po-inquiry/REPORT.md:2139-2146`. VERIFIED
- The five capture verdicts and the absence of normalisation rules: `rust/ifcap-po-inquiry/REPORT.md:2081-2114`. VERIFIED
- The class moves and the specified classes: `rust/ifcap-po-inquiry/REPORT.md:2382-2388` and `:1361-1363`. VERIFIED
- No dropped variant, the boundary map and the crash-recovery labels: `rust/ifcap-po-inquiry/REPORT.md:2394-2424`. VERIFIED
- The quarantined case and the recording integrity: `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/run-summary.txt:1-3`, `:221`; `rust/ifcap-po-inquiry/readMeToRun.md:49`. VERIFIED
- The verdict rules and the in-scope definition: `rust/ifcap-po-inquiry/SPEC.md:1457-1467`. VERIFIED
- The crate's suite composition: `rust/ifcap-po-inquiry/REPORT.md:1354`; `rust/ifcap-po-inquiry/readMeToRun.md:33`. VERIFIED
- Branch coverage: `rust/ifcap-po-inquiry/REPORT.md:2489-2495`. VERIFIED
- The increment's gate and its zero size: `rust/ifcap-po-inquiry/SPEC.md:4100-4132`; `blueprint/plan/08-acceptance-criteria.md:100-105`. VERIFIED
- The class and verdict counts per case: `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv:2-232`. VERIFIED
- The transcript sizes, 101 to 1,852 bytes: `rust/ifcap-po-inquiry/REPORT.md:2676`. VERIFIED

Current rules changed by a future-state rule:

- The nine changed rules and the port's reproduction of them: `blueprint/understand/07-business-rules-catalog.md:163` (BR-PRCF-004), `blueprint/understand/07-business-rules-catalog.md:105-112` (BR-PRCH-013 to BR-PRCH-020), `blueprint/understand/07-business-rules-catalog.md:225` and `blueprint/understand/07-business-rules-catalog.md:239-246`. VERIFIED

Requirements traceability matrix:

- The row form, the coverage check in both directions and the orphan decisions: `blueprint/plan/07-requirements-traceability-matrix.md:76-102`, `:156-186`, `:256-290`. VERIFIED
- The worked chain for OPTION 1901: `blueprint/plan/07-requirements-traceability-matrix.md:232-254`. VERIFIED
- The increment's chain, link by link: `blueprint/plan/07-requirements-traceability-matrix.md:194-226`. VERIFIED
- The 35 traceability rows: `blueprint2/understand/data/3-traceability-matrix.csv`. VERIFIED

Acceptance criteria you sign off on:

- The 42 criteria and their states: `blueprint/plan/08-acceptance-criteria.md:98-105`, `:159-176`, `:188-205`; the four outcome limits at `blueprint/plan/20-engineering-outcome-specification.md:72-129`. VERIFIED
- The criterion lifecycle, the review windows and the remediation paths: `blueprint/plan/23-validation-and-acceptance-framework.md:135-152`, `:195-223`. VERIFIED
- The acceptance record reading "Not accepted.", with its empty fields: `rust/ifcap-po-inquiry/REPORT.md:2696-2710`; `rust/ifcap-po-inquiry/SPEC.md:4084-4096`. VERIFIED
- The process points awaiting a human decision: `rust/ifcap-po-inquiry/readMeToRun.md:74-76`. VERIFIED
- The 1,048,576-byte session output bound: `rust/ifcap-po-inquiry/SPEC.md:1525`. VERIFIED
- The earlier 191-test round reported in the acceptance record: `rust/ifcap-po-inquiry/REPORT.md:2700`. VERIFIED
- The open items still open: `rust/ifcap-po-inquiry/REPORT.md:2663-2683`. VERIFIED

**How each figure was measured**

Every count is copied from the record that holds it, and every derived count is arithmetic on those copies. No code was measured again for this set.

| Figure | Arithmetic or source |
|---|---|
| 35 requirements | 21 recorded + 14 future-state; 21 = 10 of OPTION 1901 + 5 of OPTION 10270 + 6 class-wide |
| 14 future-state requirements | 12 rules with one requirement each, plus two more for FBR-09 = 12 + 2 |
| 231 cases | 200 common path + 13 invalid input + 13 boundary + 5 crash recovery, counted from the manifest's class column |
| 213 in scope | 231 − 13 boundary − 5 crash recovery; equally 200 common path + 13 invalid input |
| 218 MATCH verdicts | 200 common path + 13 invalid input + 5 crash recovery; the 13 boundary cases take BOUNDARY |
| 18 cases outside the in-scope line | 13 boundary + 5 crash recovery |
| 230 RECORDED cases | 231 cases − 1 quarantined (CE-18) |
| 26 edge cases | specified as 16 invalid input + 10 boundary; recorded as 13 + 13, with CE-04, CE-06 and CE-08 moved from invalid input to boundary |
| 209 tests | 169 library + 20 bridge + 8 corpus + 12 equivalence |
| 108 branches | 47 exercised and implemented + 61 not exercised |
| 65 parity rows | 52 of OPTION 1901 + 6 of the variant + 7 outside the catalogue; equally 35 preserve + 2 change + 28 retire |
| 42 criteria | 6 increment + 18 work package + 14 crate level + 4 outcome limits |
| 1,048,576 bytes | the session output bound the crate's specification records: `rust/ifcap-po-inquiry/SPEC.md:1525` |

**Assumptions and open questions**

- The acceptance record is not signed. Three process points and one file-listing rule await a human decision. They are the process points V1 to V3 and V16 in the crate's own record. Confidence: High, recorded.
- 61 of 108 branches are not exercised by any case. Those branches are outside equivalence, and a session reaching one ends after the last prompt written. Confidence: High, recorded.
- Seven open items remain open: O-04, O-07, O-10, O-12, O-13, O-14 and O-15. Each is restated in plain words in Acceptance criteria you sign off on. Confidence: High, recorded.
- Increment 1's gate is closed and nothing was built. Cases DO-01 to DO-03 are NOT COMPARED, and its size is a measured zero. Confidence: High that it is not built.
- The 14 future-state requirements have no backlog item and no acceptance criterion yet. No identifier was invented to fill either cell. Confidence: Low.
- The acceptance record reports an earlier round of 191 tests, and the latest recorded run is 209 tests.
- The corpus was specified as 16 invalid-input and 10 boundary cases and recorded as 13 and 13. CE-04, CE-06 and CE-08 moved from invalid input to boundary, and the recorded figures are reported. Confidence: High, recorded.
- The recording was made on one host, an Apple Silicon machine running the amd64 image under emulation. No claim about another host, another image or another VistA instance follows from it.
- Statements about any facility version other than the pinned image are design intent, Low or Medium. No other facility version was measured, so the share of differences per class is unknown. Confidence: Low or Medium.
- Section names follow the Blueprint artifact list. The Blueprint Program Overview deck was not available to confirm them.
- Every stakeholder statement used is attributed to VA supply chain stakeholder input, and is stated by the customer without being verified.

| Stakeholder statement | Confidence |
|---|---|
| VistA facilities fall into five types | Medium |
| Item and vendor descriptions are mostly free text | Low |
| Over-deliveries must be reconciled, because the VA cannot accept gifts | Medium |
| Some facilities buy with purchase cards outside the system of record, and small repeated purchases stay under card limits | Low |
| Configure rather than customize, modernizing one functional area at a time | Medium |

**Data files**

- [data/3-parity-matrix.csv](data/3-parity-matrix.csv)
- [data/3-traceability-matrix.csv](data/3-traceability-matrix.csv)
- [charts/3-cases-by-class-and-verdict.vl.json](charts/3-cases-by-class-and-verdict.vl.json)

