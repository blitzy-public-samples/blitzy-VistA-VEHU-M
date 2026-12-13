# 4. Requirements and Acceptance

## 4.1 Executive Summary

### 4.1.1 Overview

Document 4 of 5; document 1 is the Technical Specification. This document states the requirements a modernised option must satisfy. It records the parity evidence of the IFCAP purchase-order inquiry, joins each requirement to its proof, and fixes the criteria a reviewer signs. VistA is the VA's health information system, and FileMan is VistA's database manager. M (MUMPS) is the language of every VistA routine. A Tier grades an option by the hardest feature it needs.

### 4.1.2 Key Findings

1. **35 requirements.** Twenty-one form the requirement set: ten input classes of the proven option, five of the closed increment, six class-wide obligations. The other fourteen carry the twelve future-state rules.
2. **213 of 213 in-scope cases match.** The IFCAP purchase-order inquiry (OPTION `1901`, `EN3^PRCHRPT`) is ported to Rust and matches 213 of 213 in-scope recorded cases. It is a read-only display of seven closure routines and 572 lines of M.
3. **65 parity rows.** Thirty-five preserve a behaviour and two change it deliberately. Twenty-eight are not reached by any recorded case of the option that holds them.
4. **42 criteria, none accepted.** Six belong to the increment, eighteen to work packages, fourteen to the crate and four are measurable limits. A signature turns evidence into acceptance, and no row carries one.
- **Evidence limits.** The record covers one corpus of one option, captured on a single pinned image and on a single recording host. Section 2.4.3's VA supply chain stakeholder statements remain unverified customer statements. Process sign-off stays open, and nothing here speaks for another VistA instance.

### 4.1.3 Next Decision

Settle the four process questions the crate's own record leaves open: process points `V1` to `V3` and the run-file listing rule `V16`. Until a reviewer records them, the parity evidence stands complete and the acceptance stands untaken.

## 4.2 Functional Requirements

**Conventions.**

| Name | Definition | How it is used |
| --- | --- | --- |
| `MATCH` | The port's transcript equals the recording after normalisation | In-scope cases (`CP`, `IN`) form the 213; `CR` matches are counted apart |
| `MISMATCH` | The transcripts differ | With the compared cases |
| `BOUNDARY` | The case reaches a branch the port does not implement; the session ends after the last prompt and invents no output | Apart from the compared cases |
| `QUARANTINED` | A recording judged unusable for comparison | Apart |
| `NOT COMPARED` | No usable recording or no port exists | Apart; never a pass |
| `PASS` | Capture-case verdict for `GC-01` to `GC-05` | Capture cases only |
| Requirement IDs | `FR-1901-nn`, `FR-10270-nn`, `FR-CLASS-nn` and `FR-FBR-nn-nn` | Issued once, never renumbered, joined on by every table here |
| Work package and story IDs | `WP-IFCAP-<family>` is the work package of one option family; `ST-<family>-<IEN>` is the story of one option | One work package per family; one story per option, and one per security finding ([Section 4.4.1](#one-requirement-traced)) |
| Parity disposition | `preserve`, `change` or `not reached` | One per parity row ([Section 4.3.2](#parity-dispositions)) |
| Traceability status | No evidence yet; Evidence recorded, acceptance not taken; In force in the delivered port; Planned, gate closed | One per requirement ([Section 4.4.2](#traceability-summary)) |
| Criterion families | `AC-INC-1-nn`, `AC-WP-<work package>`, `SC-n` and `LM-n` | The sign-off set of [Section 4.5.2](#criteria) |
| Criterion states | Defined, Evidence recorded, Reviewed, Accepted, Failed, Remediation | The lifecycle of [Section 4.5.1](#criterion-lifecycle) |
| Link condition | A link of the worked example shows its own condition. It is a traceability status, a criterion state or a fact about that link. | One per link ([Section 4.4.1](#one-requirement-traced)) |
| Confidence | High, measured in the repository; Medium, demonstrated on the ported option and inferred beyond it; Low, design intent or not stated in the inputs | Qualifies every claim resting on inference |
| Verdict precedence | An increment with no recorded verdict is `NOT COMPARED`, never passed | Ordered by the test method of Section 5.10 |

Each requirement states one observable claim about one option or one rule, and Figure 4.2-1 counts the future-state requirements rule by rule.

**Figure 4.2-1: Future-state requirements carried by each of the twelve rules**  
![Figure 4.2-1: Future-state requirements carried by each of the twelve rules](charts/4-requirements-per-rule.png)

| Rule | Requirements | What the rule's requirements cover |
| --- | --- | --- |
| `FBR-01` | 1 | One code base for every facility, with local difference held as configuration |
| `FBR-02` | 1 | Adoption facility by facility, each with its own cut-over |
| `FBR-03` | 1 | Ingest of a facility's routines and settings before onboarding |
| `FBR-04` | 1 | One class per reported difference, and that class's handling |
| `FBR-05` | 1 | A parity proof for each facility before its cut-over |
| `FBR-06` | 1 | Five facility types, each with a pilot before wider rollout |
| `FBR-07` | 1 | A confirmed reference facility per group |
| `FBR-08` | 1 | Coded or selected entry for new item, vendor and order records |
| `FBR-09` | 3 | Funds check, approval and receipt reconciliation in order |
| `FBR-10` | 1 | A review flag for repeated small purchases of one item |
| `FBR-11` | 1 | Data exchanged only through defined module interfaces |
| `FBR-12` | 1 | A common read-only inventory status record per facility |

### 4.2.1 Recorded Requirements

Ten requirements cover the proven option's input classes, five wait on the closed increment, and six bind every read-only option, twenty-one in all. Each row names the option or the obligation it binds.

| ID | Requirement | Source | Status |
| --- | --- | --- | --- |
| `FR-1901-01` | Reproduces the `GC-01` class: a one-item order, a return at each halt prompt, `^` to exit | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-02` | The `GC-02` class: a three-item order, so the item loop runs more than once | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-03` | The `GC-05` class: two items and a status name other than the default | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-04` | The `GC-03` class: a well-formed order number that no order holds | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-05` | The `GC-04` class: an answer the lookup rejects as malformed | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-06` | `^` at an order prompt, the last answer of each of the five captures | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-07` | The `CP` class: 200 generated orders, 150 with one item and 50 with two to eight | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-08` | The `IN` class: the 13 edge-input cases the manifest finally classes as invalid input | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-09` | The `BOUNDARY` class: the 13 cases that halt at an unexercised branch | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-1901-10` | The `CR` class: the five capture sequences replayed on a second world | OPTION `1901` | Evidence recorded, acceptance not taken |
| `FR-10270-01` | A delivery-order display over an order holding `D` at node 23 piece 11 | OPTION `10270` | Planned, gate closed |
| `FR-10270-02` | The variant's no-match class: an order its screen must not offer | OPTION `10270` | Planned, gate closed |
| `FR-10270-03` | The variant's display text: the delivery heading and the buyer label | OPTION `10270` | Planned, gate closed |
| `FR-10270-04` | The variant's exit class at the order prompt | OPTION `10270` | Planned, gate closed |
| `FR-10270-05` | The flag selecting the variant is set before a session and killed after it | OPTION `10270` | Planned, gate closed |
| `FR-CLASS-01` | A proven option's transcript is byte-identical to its recording, with no normalisation closing a gap | Every read-only option | In force in the delivered port |
| `FR-CLASS-02` | Only exercised branches are implemented; a session reaching another ends without inventing output | Every read-only option | In force in the delivered port |
| `FR-CLASS-03` | Every read-only ported option (Tier 1 and Tier 2) leaves the store unchanged after every session; a Tier 3 option's store effect is compared under the evidence method of Section 5.2.1 | Every read-only option | In force in the delivered port |
| `FR-CLASS-04` | No caller supplies an identity: each session runs under the fixed recorded context | Every read-only option | In force in the delivered port |
| `FR-CLASS-05` | A capture whose recorded context differs is rejected rather than compared | Every read-only option | In force in the delivered port |
| `FR-CLASS-06` | The verdict words keep their meanings, and a case with no usable recording is never a pass | Every read-only option | In force in the delivered port |

**What the status means.** The ten rows of OPTION `1901` carry evidence on file and no acceptance. The five rows of OPTION `10270` wait behind a gate that closed on an absent dictionary cross-reference, so no input class can be built. The six class-wide rows hold in the delivered port.

Seven statements look like requirements and are not, so that no reader mistakes a boundary for an omission.

| Boundary | Why it is not a functional requirement |
| --- | --- |
| A performance target beyond the four measurable limits | Those limits already bind every later option, and a second statement would duplicate them |
| A data migration | FileMan globals stay where they are, and only code moves |
| A user-interface change | No screen is redesigned, and a proven option reuses the display that exists |
| A new capability or a further option | Each capability beyond the two options belongs to a later increment |
| A Rust replacement for a missing FileMan facility | Print and sort templates, date prompts, queued jobs and full-screen forms stay served by M during coexistence |
| A recording or a container run | A requirement states what a recording must hold; a case without one is `NOT COMPARED` |
| An acceptance | Acceptance is a recorded act by the reviewer, never a property a passing test confers |

**Coverage, in the terms of the scope split.** A requirement exists for the proven option, for OPTION `10270` behind its closed increment gate, and for each future-state rule. Section 5.2.3 splits the 619 type R options four ways. The four statuses hold `Proven` 1, `Served by M until cut-over` 70, `Awaiting Tier 2 gate` 218 and `Awaiting Tier 3 gate` 330. The other 617 options carry no requirement yet.

### 4.2.2 Future-State Requirements

Fourteen requirements carry the twelve rules of Section 2.2.2. Each is worded as a testable statement that does not repeat its rule's sentence.

| ID | Requirement | Rule | Delivery class | Verification |
| --- | --- | --- | --- | --- |
| `FR-FBR-01-01` | One code base serves every facility, and a local difference is a configuration value rather than a branch | `FBR-01` | In delivery scope | No method stated yet |
| `FR-FBR-02-01` | Each facility keeps its own adoption state, and its VistA serves until that cut-over is accepted | `FBR-02` | Designed but not delivered (rollout) | No method stated yet |
| `FR-FBR-03-01` | Onboarding ingests the routines and settings of a facility and reports every departure from the common baseline | `FBR-03` | In delivery scope | A facility's golden captures |
| `FR-FBR-04-01` | Every reported difference takes exactly one of the four classes, and that class's handling follows | `FBR-04` | In delivery scope | A facility's golden captures |
| `FR-FBR-05-01` | No facility cuts over until its recorded cases match the configured application, or the customer signs off every intended difference | `FBR-05` | In delivery scope | A facility's golden captures |
| `FR-FBR-06-01` | Facilities are grouped into five types, and at least one pilot per group precedes wider rollout | `FBR-06` | Designed but not delivered (rollout) | No method stated yet |
| `FR-FBR-07-01` | A group's reference facility, once the customer confirms it, supplies that group's target behaviour | `FBR-07` | Designed but not delivered (rollout) | No method stated yet |
| `FR-FBR-08-01` | A new item, vendor or order record takes a coded or selected value from the common catalogue. Text already held in free form stays unchanged. | `FBR-08` | New behavior, customer to confirm | Signed-off intended differences |
| `FR-FBR-09-01` | An order is refused unless the funds check has confirmed cover | `FBR-09` | New behavior, customer to confirm | Signed-off intended differences |
| `FR-FBR-09-02` | Approval follows the customer's approval thresholds | `FBR-09` | New behavior, customer to confirm | Signed-off intended differences |
| `FR-FBR-09-03` | Each receipt is reconciled against its expected delivery, and a delivered quantity above the order raises a flag | `FBR-09` | New behavior, customer to confirm | Signed-off intended differences |
| `FR-FBR-10-01` | Repeated small purchases of one item below the card threshold raise a review flag | `FBR-10` | New behavior, customer to confirm | Signed-off intended differences |
| `FR-FBR-11-01` | No module reaches another except through a published interface contract | `FBR-11` | In delivery scope | A contract test per interface |
| `FR-FBR-12-01` | Each facility may publish one shared read-only inventory status record; regional and national views follow later | `FBR-12` | In delivery scope | No method stated yet |

**The gap these fourteen carry.** No backlog item and no acceptance criterion yet covers any of them. That absence carries Low confidence ([Section 4.6.3](#evidence-and-references)). The only VistA version measured in this set is the pinned image ([Section 4.1.2](#key-findings)). A statement about another facility's build is therefore design intent.

## 4.3 Functional Parity Matrix

<div style="break-after: avoid; page-break-after: avoid;">

The parity claim rests on one recorded corpus.

</div>

**Figure 4.3-1: Recorded case verdicts and the case count behind each one, in one colour for all five**  
![Figure 4.3-1: Recorded case verdicts and the case count behind each one, in one colour for all five](charts/4-results-by-verdict.png)

| Verdict | Cases | What it means for the claim |
| --- | --- | --- |
| `MATCH` | 218 | The transcript equals the recording, after the documented normalisation |
| `BOUNDARY` | 13 | A branch the port does not implement, so the case sits outside equivalence |
| `MISMATCH` | 0 | No transcript differs from its recording |
| `NOT COMPARED` | 0 | Every case holds a usable recording |
| `QUARANTINED` | 0 | No case takes this verdict; the quarantined case takes `BOUNDARY` by its class |

### 4.3.1 Thin-Slice Results

<div style="break-after: avoid; page-break-after: avoid;">

Every recorded result of the ported option is set out here.

</div>

**The in-scope line.** The corpus reports `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`. Common-path and invalid-input cases form that 213; the five crash-recovery matches and the thirteen boundary cases are counted apart from it.

**Figure 4.3-2: The 231 recorded cases by class and verdict**  
![Figure 4.3-2: The 231 recorded cases by class and verdict](charts/4-cases-by-class-and-verdict.svg)

| Case class | `MATCH` | `BOUNDARY` | `MISMATCH` | `NOT COMPARED` | `QUARANTINED` |
| --- | --- | --- | --- | --- | --- |
| `CP`, common path | 200 | 0 | 0 | 0 | 0 |
| `IN`, invalid input | 13 | 0 | 0 | 0 | 0 |
| `BOUNDARY` | 0 | 13 | 0 | 0 | 0 |
| `CR`, crash recovery | 5 | 0 | 0 | 0 | 0 |

<div style="break-inside: avoid; page-break-inside: avoid;">

**How the 231 cases reconcile.**

| Group | Why it sits there |
| --- | --- |
| In scope, common path | Generated orders inside the implemented branches, each one `MATCH` |
| In scope, invalid input | Edge inputs at the limit of what the lookup accepts, each one `MATCH` |
| Boundary | Each halts at an unimplemented branch, which is the case's designed outcome |
| Crash recovery | The five capture sequences replayed on a second world, each `MATCH` |

</div>

**Recording status.** Two hundred and thirty cases are `RECORDED` and `CE-18` is `QUARANTINED`. The original pages a help listing and writes a carriage return, so that capture was set aside. `CE-18` still takes the verdict `BOUNDARY`, because a boundary-class case takes that verdict before any other rule applies.

**Capture verdicts.** `GC-01` to `GC-05` each read `PASS`. The comparison applies each case's own normalisation first: a delimiter pair its `normalisation.txt` names is replaced by `<NORM>` on both sides. No capture declares one, so no rule was needed.

**Suite, coverage and the record of the increment.**

| Fact | Recorded value |
| --- | --- |
| Tests passed | 209: 169 library, 20 bridge, 8 corpus, 12 equivalence |
| Branch rows | 108: 47 exercised and implemented, 0 implemented but unexercised, 61 not exercised |
| Recording host | One Apple Silicon host running the `worldvista/vehu:202609` amd64 image under emulation |
| Increment 1 | OPTION `10270` is `NOT COMPARED`; its gate closes on an absent file-442 `APCD` cross-reference, so it adds zero routines and zero lines of M |
| Acceptance record | "Not accepted." |
| Open items | `O-04`, `O-07`, `O-10`, `O-12`, `O-13`, `O-14` and `O-15`, each set out in [Section 4.5.3](#acceptance-status) |

### 4.3.2 Parity Dispositions

Sixty-five rows give one disposition to each behaviour of the two options and to seven behaviours that no catalogued rule holds. The full list is [data/4-parity-matrix.csv](data/4-parity-matrix.csv).

**Rows by option group.**

| Option group | Rows | `preserve` | `change` | `not reached` |
| --- | --- | --- | --- | --- |
| OPTION `1901` | 52 | 26 | 0 | 26 |
| OPTION `10270` | 6 | 4 | 0 | 2 |
| Outside the catalogued rules | 7 | 5 | 2 | 0 |
| Total | 65 | 35 | 2 | 28 |

The seven rows outside the catalogued rules are the rows whose `business_rule_id` is `none`. Six apply to every ported option and one to OPTION `10270`.

<div style="break-inside: avoid; page-break-inside: avoid;">

**Rows by disposition.**

| Disposition | Rows | What it settles |
| --- | --- | --- |
| `preserve` | 35 | The proven option reproduces the behaviour as recorded |
| `change` | 2 | A recorded departure: the store is only read, and one transcript is bounded at 1,048,576 bytes |
| `not reached` | 28 | No recorded case of the option that holds the behaviour reaches it, so its parity is proven with the option that does |

</div>

**Why `not reached` replaces a retirement.** `FBR-04` retires a behaviour only with the facility's sign-off, so a behaviour no case reaches is not a retirement. A behaviour of this option is therefore recorded as not reached, and the option that does reach it proves its parity.

**The nine current-state rules a future-state rule changes.**

| Current rule | Changed by | How |
| --- | --- | --- |
| `BR-PRCF-004`, the station fixed at 500 | `FBR-01` | The station becomes a facility configuration value |
| `BR-PRCH-013` to `BR-PRCH-020`, the order-creation path | `FBR-08` and `FBR-09` | New orders gain catalogue entry and a funds-check precondition |

Three rules are intended parity differences rather than preserved behaviour, and each awaits the customer's confirmation. They are `FBR-08`, `FBR-09` and `FBR-10`, stated with their differences in Section 2.2.2 and cited here by identifier alone.

## 4.4 Requirements Traceability Matrix

<div style="break-after: avoid; page-break-after: avoid;">

A traceability row joins one requirement to its work package, story, test and closing criterion, and Figure 4.4-1 follows one row end to end.

</div>

**Figure 4.4-1: One requirement traced from its statement to its untaken acceptance**  
![Figure 4.4-1: One requirement traced from its statement to its untaken acceptance](charts/4-requirement-trace.png)

| Node | What it holds |
| --- | --- |
| `FR-1901-01` | The requirement text of the first input class |
| `WP-IFCAP-PRCH` | The work package that delivers it, one of eighteen |
| `ST-PRCH-1901` | The story that records what the delivered port took |
| `GC-01` | The equivalence test whose verdict proves the class |
| `AC-WP-IFCAP-PRCH` | The package criterion that closes the chain |
| Not accepted | The reviewer's decision, still untaken |

### 4.4.1 One Requirement Traced

<div style="break-inside: avoid; page-break-inside: avoid;">

The chain below is the worked example, and each link resolves to a record another document owns.

| Link | What it resolves to | Condition |
| --- | --- | --- |
| Requirement | `FR-1901-01`, the `GC-01` input class | Evidence recorded, acceptance not taken |
| Work package | `WP-IFCAP-PRCH`, 193 options across the three tiers | Placed once |
| Story | `ST-PRCH-1901`, the completed template for later stories | Closed |
| Test | The `GC-01` verdict of the equivalence target | Recorded; see [Section 4.3](#functional-parity-matrix) |
| Criterion | `AC-WP-IFCAP-PRCH`, met for the proven option and not for the package | Defined — one of its 193 options is proven |
| Acceptance | A recorded act by the customer's named reviewer | Untaken |

</div>

Increment 1's chain ends at a gate criterion instead of a test result, and every link resolves. The requirement sits with no evidence, the work package is placed, and the story reads not started. `AC-INC-1-05` is met by the gate record that closes the increment.

### 4.4.2 Traceability Summary

<div style="break-after: avoid; page-break-after: avoid;">

All thirty-five requirements carry one status, and Figure 4.4-2 shows how the rows divide.

</div>

**Figure 4.4-2: Traceability rows by status**  
![Figure 4.4-2: Traceability rows by status](charts/4-traceability-by-status.png)

| Status | Traceability rows | What it means |
| --- | --- | --- |
| No evidence yet | 14 | The future-state requirements, which carry no story and no criterion |
| Evidence recorded, acceptance not taken | 10 | The input classes of OPTION `1901` |
| In force in the delivered port | 6 | The obligations every read-only option inherits |
| Planned, gate closed | 5 | The input classes of OPTION `10270` |

The full thirty-five rows are [data/4-traceability-matrix.csv](data/4-traceability-matrix.csv). The `requirement` cell of each row holds the full recorded statement of that requirement, which Section 4.2 condenses. Every test cell that names a section names Section 5.10, whether a layer, a comparison element or the verdict precedence.

Coverage holds in both directions. Every identifier appears once in the matrix, and the matrix names no requirement the set lacks. Seventeen work packages carry no requirement, because no option of theirs has a recording.

## 4.5 Acceptance Criteria You Sign Off On

<div style="break-after: avoid; page-break-after: avoid;">

Forty-two criteria move along one review chain: six settle the increment, eighteen measure the work packages, fourteen prove the crate and four bound it.

</div>

### 4.5.1 Criterion Lifecycle

A criterion moves through six states, and no state is reached by a passing test alone.

**Figure 4.5-1: The six states of an acceptance criterion**  
![Figure 4.5-1: The six states of an acceptance criterion](charts/4-criterion-lifecycle.png)

| State | Meaning | Entered when |
| --- | --- | --- |
| Defined | The criterion exists with its pass bar and its evidence named | The criterion is written |
| Evidence recorded | The command has run and its output is on file | The producer records the output |
| Reviewed | A named reviewer has applied the pass bar | The review happens |
| Accepted | The decision is recorded as an acceptance | A deliberate act, with its trail |
| Failed | A clause of the pass bar is not met | The reviewer finds a clause unmet |
| Remediation | A story carries the failing criterion back to the work | A failure is recorded |

A failed criterion keeps its identifier and gains its observed output. Nothing is patched to make it pass: no recording is edited, no test relaxed and no pass bar reworded.

### 4.5.2 Criteria

<div style="break-after: avoid; page-break-after: avoid;">

Forty-two criteria divide into four families, and each family is listed below with the state its own record shows.

</div>

**Figure 4.5-2: The 42 acceptance criteria by family**  
![Figure 4.5-2: The 42 acceptance criteria by family](charts/4-criteria-by-family.png)

| Family | Criteria | What the family covers |
| --- | --- | --- |
| `AC-INC-1` | 6 | The gate measurements and the size of Increment 1 |
| `AC-WP` | 18 | One criterion per work package |
| `SC` | 14 | The crate-level set that proves the software as it stands |
| `LM` | 4 | The four measurable limits |

**The work-package pass bar.** A work-package criterion is met when every option of that work package is accepted on recorded parity. A Tier 2 or Tier 3 option counts only after its gate (Section 5.2.2). The bar covers every tier and is stated once, so no row below repeats it.

<div style="break-inside: avoid; page-break-inside: avoid;">

**The increment's gate.**

| ID | What it decides | State |
| --- | --- | --- |
| `AC-INC-1-01` | File 442's cross-reference list carries no `APCD` | Evidence recorded — no match found |
| `AC-INC-1-02` | The new-style index export carries none either | Evidence recorded — no match found |
| `AC-INC-1-03` | Node 23 piece 11 is field 442,48 `TYPE OF ORDER`, the field the variant screens on | Evidence recorded — defined there |
| `AC-INC-1-04` | The name appears in no order data and in one routine only | Evidence recorded — the check ran |
| `AC-INC-1-05` | The gate record states the results and marks the increment not started | Evidence recorded — the gate record carries it |
| `AC-INC-1-06` | The increment's size: zero lines of M newly covered, zero routines touched | Evidence recorded — measured zero |

</div>

**The eighteen work-package criteria.**

| ID | Options, by tier | State |
| --- | --- | --- |
| `AC-WP-IFCAP-PRC1` | 2: 0 `T1`, 2 `T2`, 0 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRC2` | 1: 0 `T1`, 0 `T2`, 1 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRC5` | 1: 1 `T1`, 0 `T2`, 0 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCA` | 50: 11 `T1`, 22 `T2`, 17 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCB` | 52: 5 `T1`, 28 `T2`, 19 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCD` | 12: 1 `T1`, 5 `T2`, 6 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCE` | 14: 1 `T1`, 2 `T2`, 11 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCF` | 71: 18 `T1`, 14 `T2`, 39 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCG` | 8: 1 `T1`, 1 `T2`, 6 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCH` | 193: 14 `T1`, 58 `T2`, 121 `T3` | Defined — one of its 193 options is proven |
| `AC-WP-IFCAP-PRCM` | 4: 4 `T1`, 0 `T2`, 0 `T3` | Defined — no entry point resolved and no exercised closure |
| `AC-WP-IFCAP-PRCN` | 35: 1 `T1`, 11 `T2`, 23 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCO` | 5: 0 `T1`, 4 `T2`, 1 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCP` | 100: 5 `T1`, 46 `T2`, 49 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCR` | 1: 0 `T1`, 1 `T2`, 0 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCS` | 58: 7 `T1`, 23 `T2`, 28 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCT` | 10: 2 `T1`, 1 `T2`, 7 `T3` | Defined — no proven option |
| `AC-WP-IFCAP-PRCV` | 2: 0 `T1`, 0 `T2`, 2 `T3` | Defined — no proven option |

<div style="break-inside: avoid; page-break-inside: avoid;">

**The fourteen crate-level criteria.**

| ID | What it decides | State |
| --- | --- | --- |
| `SC-1` | Existing behaviour is unchanged: the whole suite passes | Evidence recorded — the suite passes (see [Section 4.3](#functional-parity-matrix)) |
| `SC-2` | The first delivery-order contract | Defined — the increment is closed |
| `SC-3` | The other two delivery-order contracts | Defined — the increment is closed |
| `SC-4` | A corrupt-store case returns an error and never panics | Defined — the increment is closed |
| `SC-5` | Fixture isolation and integrity | Defined — the increment is closed |
| `SC-6` | The capture reader fails closed, and with no recordings every case reads `NOT COMPARED` | Defined — the increment is closed |
| `SC-7` | The delivery path is reachable through the public interface | Defined — the increment is closed |
| `SC-8` | Integration is checked apart from unit tests, and the report carries the increment's part | Defined — nothing was built to report |
| `SC-9` | Scripts, commit order and scope | Failed — the commit-order clause is unmet |
| `SC-10` | Lint, format and documentation build | Evidence recorded — each command exits 0, no warning |
| `SC-11` | The final re-run of the set on the combined tree | Evidence recorded — one tree only; the combined-tree run is owed |
| `SC-12` | Run records and graceful degradation | Evidence recorded — one exception for measured data |
| `SC-13` | The measurable limits hold and their values are written down | Defined — the function they measure is unbuilt |
| `SC-14` | The document set passes its own checker | Evidence recorded — seven checks, no failure |

</div>

**The four measurable limits.**

| ID | What it measures | State |
| --- | --- | --- |
| `LM-1` | Latency: a delivery case answers within the bound the crate's specification fixes, measured beside the proven option | Defined — not measured |
| `LM-2` | Resources: output within the session limit, no forbidden call, the starting store unchanged | Defined — the output value is unmeasured |
| `LM-3` | Hostile input: every input answered, no panic, each within the fixed bound | Defined — not measured |
| `LM-4` | Compatibility: pinned versions and edition, no dependency, additive interface | Defined — the additive clause is vacuous |

### 4.5.3 Acceptance Status

The ported option's acceptance record reads "Not accepted." Its evidence is on file (see [Section 4.3](#functional-parity-matrix)). A decision is a separate act, and three process points and one file-listing rule await a human answer.

<div style="break-inside: avoid; page-break-inside: avoid;">

| Open item | What it asks |
| --- | --- |
| `O-04` | Which FileMan copy and input-transform routines are installed at runtime |
| `O-07` | The argument convention of the capture start command |
| `O-10` | The newline a process exit writes after the last prompt |
| `O-12` | Two test failures seen on a second host: one bridge unit test, and parallel bridge runs |
| `O-13` | Which sentences of the frozen team file `testingMethods.md` are now false |
| `O-14` | Which sentences of the frozen team file `tests/golden/ifcap/README.md` are now false |
| `O-15` | One session's work when it repeats a value no index holds |

</div>

The process points `V1` to `V3` and the run-file listing rule `V16` are the four decisions [Section 4.1.3](#next-decision) puts first. Until a reviewer records them, no criterion states an acceptance and the record stands as it is.

## 4.6 Appendices

### 4.6.1 Glossary

| Term | Definition | See |
| --- | --- | --- |
| Corpus | The fixed set of 231 recorded cases the proven option is compared against | [Section 4.3.1](#thin-slice-results) |
| Golden capture | A byte-exact recording of what the original printed for one input | [Section 4.3.1](#thin-slice-results) |
| Parity | The Rust transcript equals the recording case by case, after the documented normalisation | [Section 4.3](#functional-parity-matrix) |
| In-scope case | A common-path or invalid-input case, which forms the 213 | [Section 4.3.1](#thin-slice-results) |
| Boundary case | A case that halts at a branch the port does not implement | [Section 4.3.1](#thin-slice-results) |
| M (MUMPS) | The language and database VistA routines are written in | [Section 4.2.1](#recorded-requirements) |
| Routine | One file of M code, the unit the modernisation moves | [Section 4.2.1](#recorded-requirements) |
| FileMan | VistA's database manager, which defines files, fields and their screens | [Section 4.2.1](#recorded-requirements) |
| Global | A stored M data structure; VistA's records live in globals | [Section 4.2.1](#recorded-requirements) |
| Tier | The class of an option by the hardest feature on its path. `T1` reads a screen; `T2` adds templates, prompts, queued jobs or forms; `T3` writes or drives an interface | Section 5.2.1 |
| Gate | A condition that holds back the options of a tier until one of them is proven | Section 5.2.2 |
| Work package | One family of options delivered and accepted together; eighteen in all | [Section 4.5.2](#criteria) |
| Pinned image | A fixed, versioned copy of a VistA system used for every recording | [Section 4.3.1](#thin-slice-results) |
| Normalisation | The documented rules applied to both sides before comparison; the five captures need none | [Section 4.3.1](#thin-slice-results) |
| Proven option | An option whose recorded cases all match, which is OPTION `1901` alone | [Section 4.1.2](#key-findings) |

### 4.6.2 Acronyms

| Acronym | Expansion |
| --- | --- |
| `AC` | Acceptance criterion |
| `AC-INC-1` | A criterion of Increment 1, the delivery-order variant |
| `AC-WP` | A work-package criterion |
| `BR` | A current-state business rule, from the `BR-PRCH-nnn` or `BR-PRCF-nnn` family |
| `CE` | An edge-input case of the corpus, numbered `CE-01` to `CE-26` |
| `CP` | Common path, the largest corpus class |
| `CR` | Crash recovery, the class replayed on a second world |
| `FBR` | Future-state business rule, numbered `FBR-01` to `FBR-12` |
| `FR` | Functional requirement |
| `GC` | Golden capture |
| IFCAP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement |
| `IN` | Invalid input, the edge-input corpus class |
| `LM` | Measurable limit |
| `M` | MUMPS, the language VistA is written in |
| `SC` | The crate-level criterion family, numbered from 1 |
| `ST` | A backlog story, numbered `ST-<family>-<IEN>` |
| `T1`, `T2`, `T3` | The three tiers of option |
| VA | Department of Veterans Affairs |
| `VistA` | Veterans Health Information Systems and Technology Architecture |
| `WP` | Work package |

### 4.6.3 Evidence and References

<div style="break-after: avoid; page-break-after: avoid;">

**Citations.**

</div>

- The 21 recorded requirement identifiers and their basis in the option families: `blueprint/plan/05-functional-requirements.md:94-113`, `:150-164`, `:175-183`. — VERIFIED
- The six class-wide obligations: `blueprint/plan/05-functional-requirements.md:191-204`. — VERIFIED
- The 65 parity rows and their dispositions: `blueprint2/understand/data/4-parity-matrix.csv:2-66`; `blueprint/plan/06-functional-parity-matrix.md:243-262`. — VERIFIED
- The 35 traceability rows and the row form: `blueprint2/understand/data/4-traceability-matrix.csv:2-36`; `blueprint/plan/07-requirements-traceability-matrix.md:76-102`, `:232-254`. — VERIFIED
- The six increment criteria and the eighteen work-package criteria: `blueprint/plan/08-acceptance-criteria.md:98-105`, `:157-176`. — VERIFIED
- The per-package option and tier quantities: `blueprint/tools/plan/work.csv:621-638`. — VERIFIED
- The verdict table by class and the in-scope line: `rust/ifcap-po-inquiry/REPORT.md:2135-2146`. — VERIFIED
- The five capture verdicts: `rust/ifcap-po-inquiry/REPORT.md:2079-2115`. — VERIFIED
- The 209 tests and their four targets: `rust/ifcap-po-inquiry/REPORT.md:1354`. — VERIFIED
- The branch rows: `rust/ifcap-po-inquiry/REPORT.md:2489-2495`. — VERIFIED
- The case classes: `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv:2-232`. — VERIFIED
- The recording status: `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/run-summary.txt:4-234`. — VERIFIED
- `CE-18` and its quarantine: `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/run-summary.txt:221`. — VERIFIED
- The acceptance record reading "Not accepted.": `rust/ifcap-po-inquiry/REPORT.md:2696-2710`. — VERIFIED
- The seven open items: `rust/ifcap-po-inquiry/REPORT.md:2663-2683`. — VERIFIED
- The process points awaited: `rust/ifcap-po-inquiry/readMeToRun.md:74-76`. — VERIFIED
- The increment's gate and its zero size: `rust/ifcap-po-inquiry/SPEC.md:4100-4212`. — VERIFIED
- The normalisation rule that the five captures did not need: `rust/ifcap-po-inquiry/SPEC.md:1683`. — VERIFIED
- The 1,048,576-byte transcript bound: `rust/ifcap-po-inquiry/SPEC.md:1525`. — VERIFIED
- The intended parity differences and the delivery classes: Section 2.2.2 of this set. — INFERRED
- The identifier scheme `FR-FBR-nn-nn`: the conventions table of [Section 4.2](#functional-requirements). — INFERRED
- The fourteen future-state requirements: [Section 4.2.2](#future-state-requirements), over the rules of Section 2.2.2 of this set. — INFERRED

**How each figure was obtained.** Every count is copied from a record that holds it. Each derived count is arithmetic on those copies, and no case was compared again.

| Figure | Derivation |
| --- | --- |
| 35 requirements | 21 recorded and 14 future-state; the 21 are 10 + 5 + 6 |
| 14 future-state requirements | One per rule for twelve rules, and `FBR-09` carries three |
| 231 cases | 200 common path + 13 invalid input + 13 boundary + 5 crash recovery, from the class column of `manifest.tsv` |
| 213 in scope | 200 + 13; equally 231 less 13 boundary and 5 crash recovery |
| 218 `MATCH` verdicts | 200 + 13 + 5; the thirteen boundary cases take `BOUNDARY` |
| 230 `RECORDED` cases | 231 less the one quarantined case, `CE-18` |
| 209 tests | 169 library + 20 bridge + 8 corpus + 12 equivalence |
| 108 branch rows | 47 exercised and implemented + 0 implemented but unexercised + 61 not exercised |
| 65 parity rows | 52 + 6 + 7 by option group; equally 35 + 2 + 28 by disposition |
| 42 criteria | 6 increment + 18 work package + 14 crate + 4 limits |

**Assumptions.**

- The fourteen future-state requirements carry no story and no criterion. Confidence: Low.
- 61 of the 108 branch rows are unexercised by any case, and a session reaching one ends after the last prompt written. Confidence: High, recorded.
- The acceptance record reports an earlier round of 191 tests, and the latest recorded run is 209. Confidence: High, recorded.
- Thirteen invalid-input cases and thirteen boundary cases are recorded, and no case was dropped. Confidence: High, recorded.
- Statements about any facility version other than the pinned image are design intent ([Section 4.1.2](#key-findings)). Confidence: Low or Medium.

**Open question.** Acceptance evidence for a Tier 3 option depends on a store-state evidence method that the plan does not define (Section 5.2.1). Every Tier 3 criterion therefore waits on a measurement nobody has written down. Confidence: Low.

**Data files.**

- [data/4-parity-matrix.csv](data/4-parity-matrix.csv)
- [data/4-traceability-matrix.csv](data/4-traceability-matrix.csv)
