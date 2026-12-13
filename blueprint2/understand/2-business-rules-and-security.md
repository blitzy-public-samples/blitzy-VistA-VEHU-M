# 2. Business Rules and Security

## 2.1 Executive Summary

### 2.1.1 Overview

Document 2 of 5; document 1 is the Technical Specification. This document establishes the business rules the current VistA code enforces and the rules the common application must meet. It also records the security posture of the export and of the code already ported. VistA is the VA's health information system and IFCAP is its purchasing and funds-control package. M (MUMPS) is the language the routines are written in.

### 2.1.2 Key Findings

1. **Fifty-two current-state rules from five routines, 26 preserved.** The ported IFCAP purchase-order inquiry (OPTION `1901`, `EN3^PRCHRPT`) matches 213 of 213 in-scope recorded cases; see Section 4.3. The catalogue draws 52 rules from `PRCHRPT`, `PRCHPAT`, `PRCHDP1`, `PRCHDP2` and `PRCFSITE`. It covers that option's path and the same routines' other print and display entry points; 26 of the 52 are `PRESERVED`.
2. **Twelve future-state rules.** Six sit in delivery scope, three are designed but not delivered, and three are new behaviours the customer must confirm.
3. **Thirteen security findings, three of them High.** No Critical band is used; six findings are Medium, four are Low, and four of the thirteen sit in code the port already carries.
4. **Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned VistA image, recorded on one host. Process sign-off remains open. The VA supply chain stakeholder statements of [Section 2.4.3](#evidence-and-references) remain unverified. It makes no claim about any other VistA instance.

### 2.1.3 Next Decision

The next decision is the customer's confirmation of `FBR-08` to `FBR-10`, the three new behaviours. Until those are confirmed, the intended parity differences on the order-creation path stay open.

## 2.2 Business Rules Catalog

**Conventions.**

| Convention | Definition |
| --- | --- |
| Current-state rule ID | `BR-PRCH-nnn` or `BR-PRCF-nnn`; one decision the current code makes. |
| Future-state rule ID | `FBR-nn`; one statement of what the common application must do. |
| Finding ID | `SEC-nn`; one recorded weakness, numbered once in the set. |
| Rule status | `PRESERVED`: the port reproduces the rule. `NOT YET PORTED`: no port reaches it. |
| Rule class | How a future-state rule reaches delivery: in scope, rollout, or new behaviour. |
| Severity scale | High, Medium or Low, graded by the criteria in [Section 2.3.1](#findings-by-severity-and-weakness-class). No Critical band, no score. |
| Confidence | High where the repository measures it. Medium where the ported option demonstrates it and inference reaches beyond it. Low where design intent, or not stated in the inputs. |

Fifty-two current-state rules arise along the ported option's path and the other print and display entry points of the same five routines. Twelve future-state rules state what the common application must do.

**Figure 2.2-1: Current-state business rules by routine, with the rules the port reproduces stacked above those it leaves unported**
![Figure 2.2-1: Current-state business rules by routine, with the rules the port reproduces stacked above those it leaves unported](charts/2-current-rules-preserved.svg)

| Routine | Preserved | Not preserved |
| --- | --- | --- |
| `PRCHRPT` | 6 | 6 |
| `PRCHPAT` | 3 | 8 |
| `PRCHDP1` | 8 | 2 |
| `PRCHDP2` | 5 | 4 |
| `PRCFSITE` | 4 | 6 |

**Preserved and not yet ported.** No segment of the figure is zero: every routine both reproduces rules and leaves rules unported. A rule marked `NOT YET PORTED` governs an entry point the ported option never enters. It is unported work, not a defect of the port.

### 2.2.1 Current-State Business Rules

The ported purchase-order inquiry puts seven closure routines and 572 lines of M under test. The catalogue draws its rules from five of those routines. So 5 of IFCAP's 1,640 routine files are catalogued, and a rule of any other routine is unknown rather than absent.

**The 52 rules.**

| ID | Rule | Why It Exists | Status | Changed By | Confidence | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| `BR-PRCH-001` | The `ST` entry sets the `^PRCFSITE` request string to `SP`, so the site routine is asked for station and print context only. | State: sets the site request string | `PRESERVED` | none | High | `PRCHRPT` |
| `BR-PRCH-002` | The order lookup offers only orders whose method of processing is below 10 or equal to 25. | Lookup screen: screens the processing method | `PRESERVED` | none | High | `PRCHRPT` |
| `BR-PRCH-003` | When `PRCHPC` is defined the lookup offers only orders whose method of processing is 25. | Lookup screen: replaces the default screen | `NOT YET PORTED` | none | High | `PRCHRPT` |
| `BR-PRCH-004` | When `PRCHDELV` is defined the lookup offers only orders whose type of order is `D`. | Lookup screen: screens the order type | `NOT YET PORTED` | none | High | `PRCHRPT` |
| `BR-PRCH-005` | The order prompt is the literal `P.O./REQ.NO.:`, passed to the lookup as its prompt. | Formatting: fixes the order prompt text | `PRESERVED` | none | High | `PRCHRPT` |
| `BR-PRCH-006` | A selected order whose method of processing is 8 sets the flag that makes page one label the record a requisition. | State: sets the requisition flag | `PRESERVED` | none | High | `PRCHRPT` |
| `BR-PRCH-007` | The reprint entry `EN0` refuses an order whose supply status is below 10 unless `PRCHPC` is defined, and returns to its own prompt. | Validation: refuses a low supply status | `NOT YET PORTED` | none | High | `PRCHRPT` |
| `BR-PRCH-008` | The fiscal-year reprint asks for confirmation unless the status is 10, 28 or 33, and abandons the attempt otherwise. | Validation: confirms before reprinting | `NOT YET PORTED` | none | High | `PRCHRPT` |
| `BR-PRCH-009` | The amendment reprint accepts only an amendment number that exists on the order, and answers `?` with those that do. | Validation: accepts only an existing amendment | `NOT YET PORTED` | none | High | `PRCHRPT` |
| `BR-PRCH-010` | A selected order whose supply status is below 10 is announced with a bell and a notice, then displayed in full. | Validation: announces a low supply status | `PRESERVED` | none | High | `PRCHRPT` |
| `BR-PRCH-011` | After a display the routine clears its own locals and returns to the order prompt, so one session serves many orders. | Control flow: returns to its prompt | `PRESERVED` | none | High | `PRCHRPT` |
| `BR-PRCH-012` | A queued print with no signed-on user runs as the POSTMASTER entry of the new person file. | Authorisation: sets the queued task's user | `NOT YET PORTED` | none | High | `PRCHRPT` |
| `BR-PRCH-013` | A new order needs a defined station, a signed-on user, and a caller-supplied order type that exists. | Validation: needs station, user and type | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-014` | The caller's supply status is forced to a number, so only a numeric status narrows the new-order search. | Validation: forces a numeric status | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-015` | The new-order lookup offers only accounting centres of the session's station whose supply status equals the caller's. | Lookup screen: narrows by accounting centre | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-016` | A six-character alphanumeric answer is accepted as a numbering series only when the series or its two-character stem exists. | Validation: accepts only an existing series | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-017` | An order number built from the station and the series is refused when it already exists. | Validation: refuses an existing order number | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-018` | A new order records its method of processing, its creating user and the creation moment, and is filed under that method. | State: records method, user and moment | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-019` | The next-number counter of a series is locked; a caller who cannot take the lock returns to the prompt. | Control flow: locks the series counter | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-020` | The counter advances only to the series' upper bound, past which the lock is released and the series is named. | Validation: stops at the series' bound | `NOT YET PORTED` | `FBR-08` and `FBR-09` | High | `PRCHPAT` |
| `BR-PRCH-021` | The lookup index is `APCS` when `PRCHPC` is 1, `APCP` when 2, `APCD` when `PRCHDELV` is defined, and `C` otherwise, in that order. | Lookup screen: selects the lookup index | `PRESERVED` | none | High | `PRCHPAT` |
| `BR-PRCH-022` | The lookup offers only orders whose station part equals the session's station, with any caller screen appended. | Lookup screen: narrows to session's station | `PRESERVED` | none | High | `PRCHPAT` |
| `BR-PRCH-023` | A selection records the order in both order variables and sets the status name, a status order of 0 showing blank. | State: sets order and status | `PRESERVED` | none | High | `PRCHPAT` |
| `BR-PRCH-024` | The station shown for a display is the part of the order number before its hyphen. | State: sets the display's station | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-025` | The facility supplying the ship-to rows is the order's substation when set, and the order number's station otherwise. | State: sets the ship-to facility | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-026` | The ship-to address is the site's receiving location, unless the method of processing is 4 or a patient is named. | Control flow: chooses the receiving location | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-027` | A direct-delivery order takes its ship-to from the patient record, the first part replaced by the patient name. | State: sets the patient's ship-to address | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-028` | The heading follows the order type: purchase card, delivery, requisition, or anything else as a purchase order. | Formatting: fixes the heading label | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-029` | The status name beside the heading is cut to 34 characters and shown only when the status entry is above zero. | Formatting: fixes the status name's length | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-030` | A vendor named `SIMPLIFIED` is shown under the order's free-text vendor name when that field is set. | Formatting: fixes the vendor name shown | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-031` | The EDI block prints only for an EDI vendor whose exclusion field is not `n`, and an emergency type is marked `DO NOT MAIL`. | Control flow: decides the EDI block | `NOT YET PORTED` | none | High | `PRCHDP1` |
| `BR-PRCH-032` | The prosthetics block prints only when the interface package prefix is `RMPR`, using the address held for that order. | Control flow: decides the prosthetics block | `NOT YET PORTED` | none | High | `PRCHDP1` |
| `BR-PRCH-033` | The label beside the order's type row reads `BUYER` when a type of order is recorded and `AGENT` when not. | Formatting: fixes the row's buyer label | `PRESERVED` | none | High | `PRCHDP1` |
| `BR-PRCH-034` | An answer containing a caret at the halt prompt abandons the rest of the display and passes to the delivery and receipt stage. | Validation: accepts the halt key | `NOT YET PORTED` | none | High | `PRCHDP2` |
| `BR-PRCH-035` | The number printed against an item is the line-item number, not the item's internal record number. | Formatting: fixes the item number column | `PRESERVED` | none | High | `PRCHDP2` |
| `BR-PRCH-036` | The estimated shipping and handling line prints only when the order's shipping-and-handling amount is above zero. | Formatting: fixes the shipping amount line | `PRESERVED` | none | High | `PRCHDP2` |
| `BR-PRCH-037` | Administrative certifications print only when the order holds them, and the scratch storage used to print them is cleared. | Control flow: decides certifications and storage | `NOT YET PORTED` | none | High | `PRCHDP2` |
| `BR-PRCH-038` | A 2237 reference number prints only for references the 2237 file holds; an unknown reference prints nothing. | Validation: prints only held 2237 references | `NOT YET PORTED` | none | High | `PRCHDP2` |
| `BR-PRCH-039` | When five more lines would pass the page length, the item page asks for a halt key and reprints its header. | Control flow: decides the page halt | `NOT YET PORTED` | none | High | `PRCHDP2` |
| `BR-PRCH-040` | For an order of type `S` the item number, quantity, unit and amount columns are suppressed; every other type prints the full row. | Formatting: fixes the item columns printed | `PRESERVED` | none | High | `PRCHDP2` |
| `BR-PRCH-041` | The FMS line number prints only for an item whose subaccount has a line entry and whose order holds no FMS value. | Formatting: fixes the FMS line column | `PRESERVED` | none | High | `PRCHDP2` |
| `BR-PRCH-042` | A description line holding a pipe followed by `IN` changes the word-wrap separator for the whole item. | Validation: sets the word-wrap separator | `PRESERVED` | none | High | `PRCHDP2` |
| `BR-PRCF-001` | The site context is built only for a signed-on user; an identifier that is not a positive number quits without a station. | Authorisation: needs a signed-on user | `PRESERVED` | none | High | `PRCFSITE` |
| `BR-PRCF-002` | With no site parameter header the routine says site parameters are not established and quits. | Validation: refuses an absent parameter header | `NOT YET PORTED` | none | High | `PRCFSITE` |
| `BR-PRCF-003` | A site parameter header with fewer than one entry says no entries were found and quits. | Validation: refuses an empty parameter header | `NOT YET PORTED` | none | High | `PRCFSITE` |
| `BR-PRCF-004` | The default station is the station flagged primary in the site parameter file, and the lowest station number otherwise. | State: sets the default station | `PRESERVED` | `FBR-01` | High | `PRCFSITE` |
| `BR-PRCF-005` | The fiscal year and quarter come from today's date, with October to December belonging to the next fiscal year's first quarter. | State: sets fiscal year and quarter | `PRESERVED` | none | High | `PRCFSITE` |
| `BR-PRCF-006` | The station prompt offers only entries numbered below one million, so a larger substation number cannot be chosen. | Lookup screen: narrows the station prompt | `PRESERVED` | none | High | `PRCFSITE` |
| `BR-PRCF-007` | A fiscal quarter answer is accepted only when it is 1 to 4; anything else prompts again with the allowed range. | Validation: accepts quarters one to four | `NOT YET PORTED` | none | High | `PRCFSITE` |
| `BR-PRCF-008` | The station's parameter record is copied into the session once the station is chosen, and the print entries test that copy. | State: sets the station parameter copy | `NOT YET PORTED` | none | High | `PRCFSITE` |
| `BR-PRCF-009` | A user with no entry in the new person file is refused with a message asking them to contact the site manager. | Authorisation: refuses an unknown user | `NOT YET PORTED` | none | High | `PRCFSITE` |
| `BR-PRCF-010` | The primary-station input asks whether to replace the station already flagged, then whether to make this one primary. | Validation: confirms the primary-station flag | `NOT YET PORTED` | none | High | `PRCFSITE` |

**Kinds of decision.** Each rule makes one kind of decision, and the port's coverage differs by kind.

**Figure 2.2-2: Current-state business rules by the kind of decision each makes**
![Figure 2.2-2: Current-state business rules by the kind of decision each makes](charts/2-rules-by-kind.png)

| Kind Of Decision | Rules |
| --- | --- |
| State | 10 |
| Lookup screen | 7 |
| Validation | 16 |
| Formatting | 9 |
| Control flow | 7 |
| Authorisation/keys | 3 |

Formatting is the strongest kind: the port reproduces all 9 of its rules. Validation is the weakest, at 2 reproduced rules of 16. Of the 8 rules of the order-creation path, `BR-PRCH-013` to `BR-PRCH-020`, 5 are Validation, and none of them is reproduced.

### 2.2.2 Future-State Business Rules

Twelve rules state what the common application must do. Each rule's text is the customer's own wording, and the columns beside it are design intent with their confidence.

**The twelve rules.**

| ID | Future-State Business Rule |
| --- | --- |
| FBR-01 | One common application. All facilities run the same Rust code base. Local differences are configuration, never a separate code fork. |
| FBR-02 | Facility by facility adoption. Each facility moves on its own schedule and keeps its current VistA until its cut-over is accepted. There is no national big-bang switch. |
| FBR-03 | Ingest every facility version. Each facility's routines and settings are ingested and compared with the common baseline before that facility is onboarded. |
| FBR-04 | Classify every difference: the same job done another way (map to the common behavior), a legitimate local need (make it configuration), a defect (fix it in the common application), or obsolete (retire it with the facility's sign-off). |
| FBR-05 | Proof per facility. A facility cuts over only when the common application, with its configuration, matches its recorded behavior for every in-scope case, or each intended difference is signed off. |
| FBR-06 | Cluster facilities. Group facilities by type (the five-group taxonomy in the stakeholder appendix) and pilot at least one per group before wider rollout. |
| FBR-07 | Reference site. Use the best-performing facility in a group as the reference for its target behavior, where the customer confirms which facility that is. |
| FBR-08 | Structured entry for new records. New item, vendor and order entries use coded or selected values from a common catalog. Existing free-text records stay as they are; converting them is data migration and is out of scope. |
| FBR-09 | Process steps in the right order. No order without a confirmed funds check. Approval follows dollar thresholds. Receipt is reconciled against the expected delivery, and over-deliveries are flagged, because the VA cannot accept gifts. |
| FBR-10 | Flag split purchases. Repeated small purchases of the same item that stay under a purchase card threshold are flagged for review. |
| FBR-11 | Defined interfaces between modules. Modules exchange data only through defined interfaces, so one can be modernized without changing those it feeds or is fed by. |
| FBR-12 | Read-only visibility above the facility. Each facility can publish a common inventory status record for regional and national views. Building those views is a follow-on; the common record is in scope. |

**Classes.** A class says how a future-state rule reaches delivery.

| Class | Rules |
| --- | --- |
| In delivery scope | FBR-01, 03, 04, 05, 11, and the common record of FBR-12 |
| Designed but not delivered (rollout) | FBR-02, 06, 07 |
| New behavior, customer to confirm | FBR-08, 09, 10, listed as intended parity differences in 5.2 |

**Figure 2.2-3: Future-state business rules by the class that decides how each reaches delivery**
![Figure 2.2-3: Future-state business rules by the class that decides how each reaches delivery](charts/2-future-rules-by-class.png)

| Class | Rules |
| --- | --- |
| In delivery scope | 6 |
| Designed but not delivered (rollout) | 3 |
| New behavior, customer to confirm | 3 |

**Why each rule exists and where it is enforced.** Each reason is the stakeholder statement named in [Section 2.4.3](#evidence-and-references). `FBR-04` and `FBR-05` have no statement mapped there and are recorded as unmapped.

| Rule | Why It Exists | Enforced In | Confidence | Intended Parity Difference (New Behaviour Only) |
| --- | --- | --- | --- | --- |
| `FBR-01` | Scale and direction; [Section 2.4.3](#evidence-and-references) | Section 3.3.2, facility configuration | Medium | — |
| `FBR-02` | Patching; [Section 2.4.3](#evidence-and-references) | Section 3.2.3, facility states | Low | — |
| `FBR-03` | Scale; [Section 2.4.3](#evidence-and-references) | Section 3.2.2, onboarding: ingest and compare | Low | — |
| `FBR-04` | None mapped; [Section 2.4.3](#evidence-and-references) | Section 3.5.3, difference classification | Low | — |
| `FBR-05` | None mapped; [Section 2.4.3](#evidence-and-references) | Section 3.3.2, cut-over control | Medium | — |
| `FBR-06` | Facility types and pilot sites; [Section 2.4.3](#evidence-and-references) | Section 3.2.2, group and pilot | Low | — |
| `FBR-07` | Candidate pilot sites, pending confirmation; [Section 2.4.3](#evidence-and-references) | Section 3.2.2, reference site | Low | — |
| `FBR-08` | Data quality; [Section 2.4.3](#evidence-and-references) | Section 3.3.2, common catalogue entry | Low | New item, vendor and order entries take coded or selected catalogue values, changing the order-creation rules `BR-PRCH-013` to `BR-PRCH-020` |
| `FBR-09` | IFCAP flow; [Section 2.4.3](#evidence-and-references) | Section 3.3.2, process step guards | Low | The order-creation path (`BR-PRCH-013` to `BR-PRCH-020`) gains a confirmed-funds-check precondition and approval routed by the customer's approval thresholds; receipts flag over-deliveries |
| `FBR-10` | Practice; [Section 2.4.3](#evidence-and-references) | Section 3.3.2, split-purchase flag | Low | Repeated small purchases of one item under the card threshold raise a review flag; no catalogued current rule raises one |
| `FBR-11` | Direction; [Section 2.4.3](#evidence-and-references) | Section 3.4.1, module interface contracts | Low | — |
| `FBR-12` | Visibility; [Section 2.4.3](#evidence-and-references) | Section 3.4.1, common inventory status record | Low | — |

**One confidence rule.** Confidence measures whether a rule's mechanism is demonstrated. It is Medium where the ported option demonstrates the mechanism. It is Low where the mechanism rests on facility versions the repository does not hold, on new behaviour, or on an unpublished shape. The reason behind a rule does not change it: `FBR-01` is Medium although its reason is the stakeholder statement on direction.

**Home of the intended parity differences.** The last table above is that home, and Sections 4.3 and 5.2.5 cite each difference by rule ID. The stakeholder appendix of `FBR-06` is the input listed in [Section 2.4.3](#evidence-and-references).

**Classes attach to future-state rules.** A rule class says how a rule reaches delivery, so only future-state rules carry one. A current-state rule carries its status and the future-state rule that changes it instead.

## 2.3 Security and Vulnerability Assessment

**Scope.** This assessment is a code-level reading of the export and of the code already ported from it. It is not a penetration test, and no finding carries a score.

**Figure 2.3-1: Recorded security findings by severity band**
![Figure 2.3-1: Recorded security findings by severity band](charts/2-security-findings-by-severity.png)

| Severity Band | Findings |
| --- | --- |
| Critical | 0 |
| High | 3 |
| Medium | 6 |
| Low | 4 |

### 2.3.1 Findings by Severity and Weakness Class

Thirteen findings fall into six classes of weakness (CWE, the Common Weakness Enumeration). Each band is graded against the criteria stated below, so a reader who disagrees with a grade can test it there.

**The three bands.** `High`: a value the code does not control reaches an execution sink, a credential-display sink or a device the option exercises. Nothing in the same code bounds it. `Medium`: the same kind of sink is reachable, but a control in the code limits it. A gap in the port's own authority model counts where the enclosing process limits it. `Low`: no asset beyond the routine's own process is reachable. A deviation that is a documented design decision, with its risk recorded rather than removed, also sits here.

| Class Of Weakness (CWE) | Findings | IDs | Severity Band | The Shape Of The Weakness | Evidence |
| --- | --- | --- | --- | --- | --- |
| Dynamic code execution (CWE-95, CWE-94, CWE-470) | 3 | `SEC-01`, `SEC-02`, `SEC-03` | High, Medium, Low | A stored value reaches an execution sink on an exercised path, and nothing bounds it. | `PRCTLAB` |
| Device and file I/O (CWE-78, CWE-22) | 2 | `SEC-04`, `SEC-05` | High, Medium | A command line or a host path is built from a value the code does not bound. | `PRCHLO4`, `PRCHLO4A`, `PRCHITM3` |
| Privilege and authorisation (CWE-862, CWE-778) | 2 | `SEC-06`, `SEC-07` | Medium, Low | A path runs with no key check, or a refusal leaves no record of the attempt. | `PRCHRPT`, `PRCFQ1` |
| Credential material (CWE-257, CWE-312, CWE-522) | 3 | `SEC-08` to `SEC-10` | Medium, High, Medium | A reusable secret is stored recoverably, written out, or echoed back. | `PRCHLO4`, `PRCPLO4` |
| Data integrity (CWE-345, CWE-754) | 2 | `SEC-11`, `SEC-12` | Medium, Low | A reader treats its own input as authoritative, or accepts a gap rather than refusing. | `golden.rs`, `store.rs` |
| The loopback bridge (CWE-306) | 1 | `SEC-13` | Low | A server answers any client that reaches its socket. | `bridge.rs` |

Ten of the thirteen findings sit in IFCAP routines and three in the Rust crate. No finding carries a CVSS score, the standard severity score, because a borrowed number would hide which grade is measured and which is argued.

Within each row the IDs appear in the order of the bands beside them, so `SEC-02` is Medium and `SEC-03` is Low.

### 2.3.2 High Findings

Three findings are High, and none of them sits in migrated code. They follow widest reach first: nine code places, then three, then one.

| Finding | Weakness (CWE) | Routine | What Goes Wrong | The Change That Removes It | Target Verdict | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| `SEC-04` | OS command injection (CWE-78) | `PRCHLO4`, `PRCHLO4A` | A shell command line is built from the configured extract directory and the station identifier. A value holding a shell metacharacter therefore becomes part of the command that runs. | Build no command string: pass the program and its arguments as a list, with no shell. | `none` | Assessment 3.2 |
| `SEC-09` | Cleartext storage (CWE-312) | `PRCHLO4` | The password recovered from a system parameter is written into the generated transfer file in clear text. One variant writes it into a generated shell script. | Authenticate without a reusable secret in a file, and refuse to write a configured value into a generated script. | `none` | Assessment 3.4 |
| `SEC-01` | Eval injection (CWE-95) | `PRCTLAB` | A command line stored in a global, one of VistA's stored data structures, is executed as code. A value written to that node runs with the routine's own authority. | Read the node as data for an enumerated dispatcher, and refuse a node that names no known command. | `none` | Assessment 3.1 |

### 2.3.3 Findings in Migrated Code

Four findings sit in code the port already carries: three need a change and one is kept as it stands.

| Severity Band | Findings | IDs | Verdict |
| --- | --- | --- | --- |
| Medium | 2 | `SEC-06`, `SEC-11` | `modify` |
| Low | 2 | `SEC-12`, `SEC-13` | `modify`, `retain` |

The two Medium findings are the display path's missing authorisation and a trust root that sits inside the capture folder. One Low adds a completeness check. An absent node reads as an empty string, so an incomplete store shows a blank display instead of refusing. The other Low records the bridge's design: no authentication, held only by a loopback bind and two header refusals.

### 2.3.4 Controls Observed and Areas Not Assessed

Eleven controls hold, each read at the line that implements it.

| Control Observed Working | Why It Holds |
| --- | --- |
| The socket is bound to a literal loopback address | The address is a constant, binding is attempted once, and a taken port is reported rather than silently moved. |
| A non-loopback host, or an absolute-form authority, is refused | The check runs once the header's syntax is validated, and a second host header is refused before either check. |
| A foreign origin is refused and no preflight is granted | A session request carrying another page's origin is refused, and a preflight for a session path answers with no cross-origin grant. |
| A body over the limit is refused before it is read | An oversized request answers with an error instead of being buffered. |
| Live connections are bounded | Accepting pauses at the bound, so a client cannot exhaust the process's descriptors. |
| The live child runs without a shell | The program is a literal and each recorded argument is a separate element of a list. |
| The capture reader fails closed | A missing digest file, an unlisted file or a disagreeing digest is a cause, never a pass. |
| No unsafe code is admitted | A crate-wide attribute makes an unsafe block a compile error rather than a review item. |
| The store is read-only | The module holds no way to modify the records a session reads. |
| Transcript output is bounded | A session that exceeds its output limit is stopped rather than grown. |
| A verdict cannot pass without a recording | The verdict vocabulary separates `NOT COMPARED` and `QUARANTINED` from `MATCH`. |

**Not assessed.** Five limits bound the review.

- No dynamic analysis, fuzzing, penetration test or dependency scan. The crate declares no dependencies, so a dependency scan has nothing to consume.
- Nothing of the Kernel authentication stack was examined, and nothing of HL7 traffic, network deployment or operational configuration. Keys were read where an IFCAP routine tests one. How they are issued, and what the Kernel does before a menu is reached, were not examined.
- Nothing of the 8,084 routines carrying the directive notice was examined beyond the census, nor the remaining 31,537 beyond the census patterns.
- No hostile transcript, oversized input or malformed capture was constructed, so every claim about the crate is a reading of its source.
- No order-level data was reviewed: the export's order file holds five lines, so the delivery-order variant was assessed as code only.

**The population the review reasons about.** The census counts every routine file once.

| Measure | Files | Lines |
| --- | --- | --- |
| Routines scanned, and lines of M | 39,621 | 4,192,997 |
| Third line carries the VA directive notice | 8,084 | 8,084 |
| The notice phrase on any line | 8,117 | 8,122 |
| No notice on the third line | 31,537 | 31,537 |
| Name indirection | 24,079 | 106,459 |
| The XECUTE command | 15,495 | 41,958 |
| OPEN, or OPEN with a device operand | 2,657 | 9,247 |
| Unguarded write to a global root | 12,062 | 57,078 |

The counts bound the review in one direction only: a count does not say whether the ported option reaches a construct. None of the five routines of the catalogue closure carries an XECUTE, a `$ZF` (M's call into the operating system) or a computed `GOTO`. Two name indirections stand in it. The first is `D @PRCHQ` in `PRCHRPT`, on the reprint path the ported option never enters. The second is `@IOF` in `PRCHDP1` and `PRCHDP2`, the HOME device's form feed. The routines the option's path calls do reach such sites inside FileMan and Kernel routines. The crate holds a fixed-context rule equivalent for each site on that path whose operand is a fixed literal. Every site is still flagged as needing a runtime shim, a small layer that would run the M code itself. Because the constructs are pervasive in the export, every later port meets them too, at Low confidence.


## 2.4 Appendices

### 2.4.1 Glossary

| Term | Definition | See |
| --- | --- | --- |
| VistA | The VA's health information system: about 39,621 routine files and 4,192,997 lines of M in this copy. | [Section 2.3.4](#controls-observed-and-areas-not-assessed) |
| IFCAP | The VistA package for purchasing and funds control: purchase requests, orders, receiving and control-point accounting. | [Section 2.2](#business-rules-catalog) |
| M (MUMPS) | The programming language and database VistA is written in; one routine is one file of it. | [Section 2.2](#business-rules-catalog) |
| FileMan | VistA's database manager, which defines files, fields and the screens that edit them. | [Section 2.3.4](#controls-observed-and-areas-not-assessed) |
| Global | A stored M data structure; VistA's records live in globals. | [Section 2.3.2](#high-findings) |
| Routine | One file of M code, cited by its name such as `PRCHRPT`. | [Section 2.2.1](#current-state-business-rules) |
| Corpus | The fixed set of recorded cases a ported option is compared against. | [Section 2.1.2](#key-findings) |
| Parity | The Rust version prints exactly what the recording holds, case by case, after the documented normalisation. | [Section 2.2.2](#future-state-business-rules) |
| Rust | The memory-safe programming language of the common application. | [Section 2.2.2](#future-state-business-rules) |
| Bridge | The local loopback web connection that joins the M side and the Rust side. | [Section 2.3.4](#controls-observed-and-areas-not-assessed) |
| Cut-over | The recorded decision that moves an option or a facility from M to Rust. | [Section 2.2.2](#future-state-business-rules) |
| CWE | Common Weakness Enumeration: the public catalogue of software weakness types. | [Section 2.3.1](#findings-by-severity-and-weakness-class) |
| CVSS | The standard severity score for a software weakness; no score is computed for these findings. | [Section 2.3.1](#findings-by-severity-and-weakness-class) |
| Trust root | The source a check treats as authoritative for the data it verifies. | [Section 2.3.3](#findings-in-migrated-code) |
| Directive notice | The VA notice stamped on the third line of an M routine; the census counts the routines that carry it. | [Section 2.3.4](#controls-observed-and-areas-not-assessed) |
| Name indirection | A reference whose name is computed at run time, written in M with an `@` sign. | [Section 2.3.4](#controls-observed-and-areas-not-assessed) |
| Facility configuration | The settings that express a facility's legitimate local needs in the common application. | [Section 2.2.2](#future-state-business-rules) |
| Accounting centre | The IFCAP record a new order is charged to, chosen from those of the session's station. | [Section 2.2.1](#current-state-business-rules) |
| Severity band | One of High, Medium and Low, each assigned by a stated criterion and never by a score. | [Section 2.3.1](#findings-by-severity-and-weakness-class) |

### 2.4.2 Acronyms

| Acronym | Expansion |
| --- | --- |
| VA | Department of Veterans Affairs |
| VistA | Veterans Health Information Systems and Technology Architecture |
| IFCAP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement |
| M | MUMPS, the Massachusetts General Hospital Utility Multi-Programming System language |
| CWE | Common Weakness Enumeration |
| CVSS | Common Vulnerability Scoring System |
| FMS | Financial Management System |
| EDI | Electronic Data Interchange |
| HL7 | Health Level Seven |
| DoD | Department of Defense |
| OIG | Office of Inspector General |
| RFID | Radio Frequency Identification |
| AWS | Amazon Web Services |
| OS | Operating System |

### 2.4.3 Evidence and References

**Citations.** Each row names the source that backs it, with line ranges where the source is a file. The tag records whether the source states the fact or whether the fact is a reading of it.

| What It Backs | Citation | Tag |
| --- | --- | --- |
| The count per namespace: 42 rules under `BR-PRCH`, 10 under `BR-PRCF`, 52 in all | `blueprint/understand/07-business-rules-catalog.md:60-74` | VERIFIED |
| Every rule statement, and the routine and label that enforce it | `blueprint/understand/07-business-rules-catalog.md:84-171` | VERIFIED |
| IFCAP's totals of 1,640 routine files and 118,645 lines of M, and the 1,635 files outside the catalogue | `blueprint/understand/07-business-rules-catalog.md:52`, `blueprint/understand/07-business-rules-catalog.md:277` | VERIFIED |
| The per-routine reproduction split, 26 rules preserved and 26 not | `blueprint/understand/07-business-rules-catalog.md:196-258` | VERIFIED |
| The 52 rows with their line citations | `blueprint2/understand/data/2-current-rules.csv` | VERIFIED |
| The measured closure of the ported option: seven routines and 572 lines of M | `blueprint/tools/plan/tiers.csv:69` | VERIFIED |
| The recorded corpus and the pinned image the recordings were made on | `rust/ifcap-po-inquiry/REPORT.md:2685-2692`, `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv:2-232` | VERIFIED |
| The twelve future-state rule texts, carried unchanged | The customer's future-state rule table | VERIFIED |
| The enforcing component and the confidence of each future-state rule | Design intent, planned for the target state | INFERRED |
| The three severity bands and their criteria, and that no score was computed | `blueprint/understand/08-security-and-vulnerability-assessment.md:79-89` | VERIFIED |
| The thirteen findings, their severity and their CWE class | `blueprint/understand/08-security-and-vulnerability-assessment.md:101-151` | VERIFIED |
| `SEC-01`: the command line stored in a global and executed, at `PRCTLAB.m:15` | `blueprint/understand/08-security-and-vulnerability-assessment.md:103` | VERIFIED |
| `SEC-04`: the command assembled by concatenation at `PRCHLO4.m:352` and eight further places | `blueprint/understand/08-security-and-vulnerability-assessment.md:113` | VERIFIED |
| `SEC-09`: the cleartext password written into the generated transfer file at `PRCHLO4.m:312` | `blueprint/understand/08-security-and-vulnerability-assessment.md:133` | VERIFIED |
| The eleven controls observed working, and the line implementing each | `blueprint/understand/08-security-and-vulnerability-assessment.md:155-169` | VERIFIED |
| What was not assessed | `blueprint/understand/08-security-and-vulnerability-assessment.md:171-180` | VERIFIED |
| Every census figure and its derivation | `blueprint/understand/08-security-and-vulnerability-assessment.md:59-75`, `blueprint/understand/data/notices.csv` metrics N-01 to N-13 | VERIFIED |
| That the five routines the catalogue reads carry no XECUTE, `$ZF` or computed `GOTO`, and that every later port meets the constructs because they are pervasive in the export | `blueprint/understand/08-security-and-vulnerability-assessment.md:77` | INFERRED |
| That the closure's only indirections are `D @PRCHQ` at `PRCHRPT.m:43`, on the reprint path, and `@IOF` at `PRCHDP1.m:12` and `PRCHDP2.m:42`, the HOME device's form feed | `rust/ifcap-po-inquiry/SPEC.md:64`, `rust/ifcap-po-inquiry/SPEC.md:1100` | VERIFIED |
| That the routines the option's path calls reach XECUTE sites inside FileMan and Kernel routines, the FileMan identifier XECUTE and the Kernel device open among them | `rust/ifcap-po-inquiry/SPEC.md:1105`, `rust/ifcap-po-inquiry/SPEC.md:1100` | VERIFIED |
| That the crate holds a fixed-context rule equivalent for each site on the path whose operand is a fixed literal, and that every site is still flagged as needing a runtime shim | `rust/ifcap-po-inquiry/SPEC.md:1056`, `rust/ifcap-po-inquiry/SPEC.md:1096` | VERIFIED |
| The migrated-code verdicts: `SEC-06`, `SEC-11` and `SEC-12` as `modify` and `SEC-13` as `retain` | `blueprint/plan/04-current-to-future-gap-analysis.md:379-398` | INFERRED |
| The thirteen findings with their weakness, routine, recommended fix and target verdict | `blueprint2/understand/data/2-security-findings.csv` | VERIFIED |

The short form "Assessment N.N" in [Section 2.3.2](#high-findings) names a section of `blueprint/understand/08-security-and-vulnerability-assessment.md`. The tags VERIFIED and INFERRED appear only in this section.

**How each figure was measured.** The numbers were read from the files named above and are not re-measured here.

- The 52 rules are the row count of the catalogue's two rule tables. They hold 42 `BR-PRCH` rows and 10 `BR-PRCF` rows.
- The 26 preserved rules are 22 `BR-PRCH` rows plus 4 `BR-PRCF` rows, namely `BR-PRCF-001`, `BR-PRCF-004`, `BR-PRCF-005` and `BR-PRCF-006`; 26 plus 26 is 52.
- The per-routine split adds up row by row. `PRCHRPT` 6 plus 6 is 12, `PRCHPAT` 3 plus 8 is 11, `PRCHDP1` 8 plus 2 is 10. `PRCHDP2` 5 plus 4 is 9, and `PRCFSITE` 4 plus 6 is 10. The five total 52, and the preserved column totals 26.
- The split by kind of decision: State 10, Lookup screen 7, Validation 16, Formatting 9, Control flow 7 and Authorisation/keys 3 total 52. Formatting is 9 preserved of 9, and Validation is 2 preserved of 16.
- The findings: 3 High plus 6 Medium plus 4 Low is 13, of which 4 sit in migrated code and 9 outside it. Ten findings sit in IFCAP routines and three in the Rust crate.
- The future-state rules: 6 in delivery scope plus 3 designed and not delivered plus 3 new behaviours is 12.
- The census counts every routine file once, so 8,084 routines whose third line carries the notice are 8,084 of the 39,621 scanned. The 8,117 files carrying the phrase on any line exceed that count, because the phrase also occurs away from the third line.
- IFCAP's 1,640 routine files less the five catalogued is 1,635.

**Assumptions.**

- A rule's motive is not recorded in the catalogue. So the Why It Exists column states the kind of decision the rule makes, taken from the catalogue's Kind and Outputs columns. No business motive is attributed to any rule.
- Confidence in the rules table follows the catalogue's tag: High where the tag is VERIFIED, Medium where it is INFERRED. All 52 rows carry VERIFIED.
- The per-rule confidence of the future-state rules measures the mechanism alone. A rule whose reason is a stakeholder statement is graded no higher for it.
- The status of a rule is the coverage the source contract records, taken as recorded rather than re-derived.
- Every statement about a facility is design intent, graded Low where the repository holds no facility version to measure it against.

**Open questions.** Each is carried at Low confidence and none is filled with an invented figure, rule, interface or result.

- The rules of routines outside the five catalogued are not catalogued. The other 1,635 of IFCAP's 1,640 routine files, and every other package, hold rules no row here states. A rule found later is unknown here rather than absent.
- Other facilities' versions are not in the repository, so `FBR-03` to `FBR-07` rest on design intent. The shape of a facility's own difference set is unknown.
- The catalogue records no motive for any current rule. The Why It Exists column therefore describes the kind of decision, not the business reason behind it.
- Whether the patch level the routines were written against carried the `APCD` cross-reference this export lacks is not established. The patch history is not in the checkout.
- Some severities rest on a judgement about reachability rather than on the opened line. Each band states its criterion, so a reader can test the grade.

**VA supply chain stakeholder input.** These are the customer's own statements. They are not verified.

- **Scale:** 174 hospitals and about 1,300 clinics run on about 138 VistA instances. Some instances serve several hospitals. Each instance is customized, so front ends and back ends differ.
- **Hosting:** the instances were moved to the VA's AWS cloud as a lift and shift, without standardization.
- **Scope:** VistA has about 189 modules. … The rest include supply chain, time and attendance, police, postal and fire services.
- **IFCAP flow:** a purchase request (form 2237) starts an order. The vendor sends a fulfilment and shipping notice. A discrepancy notice goes back for damaged, short or over deliveries. Over-deliveries must be reconciled because the VA cannot accept gifts.
- **Data quality:** item and vendor descriptions are mostly free text, so the same product is described many ways. Past attempts to normalize the data across instances did not succeed.
- **Practice:** some facilities buy through the system of record, others with purchase cards outside it. Small repeated purchases stay under card limits. Many supply cabinets are counted by hand, without barcode or RFID scanning.
- **Visibility:** inventory is visible only locally, which limits emergency response under the VA's fourth mission.
- **Patching:** each facility applies national patches on its own schedule.
- **Direction:** configure, do not customize. Modernize one functional area at a time, as separate applications connected by defined interfaces.
- **Facility types:** joint DoD-VA hospitals, polytrauma hospitals, standard medical centers, community hospitals (about 60) and multi-campus health systems.
- **Candidate pilot sites:** Augusta, with its own warehouse and a recent OIG supply chain report; Huntington, a community hospital supplied from another center's warehouse. Lebanon VA Medical Center in Pennsylvania was named the top performer, and Ann Arbor an innovation hub.

Other sections cite this list rather than quote it. [Section 2.2.2](#future-state-business-rules) names the statement behind each future-state rule.

**Data files.**

- [data/2-current-rules.csv](data/2-current-rules.csv): the 52 rows, each with the routine and line that enforce it.
- [data/2-security-findings.csv](data/2-security-findings.csv): the 13 findings with their severity, CWE, routine, recommended fix and target verdict.
- [charts/2-current-rules-preserved.svg](charts/2-current-rules-preserved.svg): the figure of [Section 2.2](#business-rules-catalog).
- [charts/2-rules-by-kind.png](charts/2-rules-by-kind.png), [charts/2-future-rules-by-class.png](charts/2-future-rules-by-class.png) and [charts/2-security-findings-by-severity.png](charts/2-security-findings-by-severity.png): the figures of Sections [2.2.1](#current-state-business-rules), [2.2.2](#future-state-business-rules) and [2.3](#security-and-vulnerability-assessment).

