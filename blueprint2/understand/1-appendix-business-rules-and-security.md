# Business rules and security appendix

## Executive summary

Two questions decide what can be built on the current system. First, are the rules the VistA purchasing code enforces today known well enough to reproduce? VistA is the VA's health information system, and IFCAP is its purchasing and funds-control package. Second, is the security posture of the code already ported, and of the export it came from, recorded honestly enough to inherit? The answers rest on 52 catalogued business rules, 12 future-state rules and 13 recorded security findings.

**The port reproduces 26 of the 52 rules** in the five routines of the ported option's published closure, 455 lines of M (MUMPS). The measured exercised walk is seven routines and 572 lines. The other 26 rules sit on entry points the ported option never enters.

**Twelve future-state rules define the target**: six in delivery scope, three designed but not delivered, and three new behaviours the customer has to confirm.

**Thirteen security findings are recorded: three High, six Medium and four Low.** No High finding sits in migrated code. Four Medium or Low findings do: SEC-06, SEC-11 and SEC-12 each need a change, and SEC-13 is retained by design.

**The census shows how much a later port meets**: of the export's 39,621 routines, 8,084 carry the directive notice and 24,079 hold name indirection. The directive notice is the VA notice on the third line of an M routine. Name indirection is a reference computed at run time. No choice of option avoids the constructs that turn data into code.

**The thin slice proves one read-only option.** The ported purchase-order inquiry reproduces 26 of the 52 rules. This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

Next step: confirm the three new-behaviour rules, FBR-08 to FBR-10. The target design's write-path behaviour must be settled before an increment depends on it.

## Business rules catalog

A business rule here is one decision the M code makes. It governs which stored record a session can reach, which value a field accepts, what the user is told, and what the code changes. The catalogue stops at the published closure of the one ported option: five routines and 455 lines of M, out of IFCAP's 1,640 routines.

### Current-state business rules

Fifty-two rules are catalogued: 42 in the four order and display routines, BR-PRCH-001 to BR-PRCH-042, and 10 in the site routine, BR-PRCF-001 to BR-PRCF-010. The port reproduces 26 and leaves 26 on entry points the ported option never enters. Coverage is counted per branch, not per rule: 47 of the contract's 108 branches are exercised and implemented.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances. The pinned image is worldvista/vehu:202609.

![The port already reproduces 26 of the 52 IFCAP business rules, and each of the five routines leaves some unported. Stacked bar, Vega-Lite.](charts/1-current-rules-preserved.svg)

*The port already reproduces 26 of the 52 IFCAP business rules, and each of the five routines leaves some unported. Stacked bar, Vega-Lite.*

| Routine | Rules preserved, yes | Rules preserved, no | Rules in all | What the split means |
| --- | --- | --- | --- | --- |
| PRCHRPT | 6 | 6 | 12 | The option entries and the two prompts are reproduced; the reprint, fiscal-year and amendment entries are not. |
| PRCHPAT | 3 | 8 | 11 | Only the shared order lookup is reproduced; the new-order write path is not. |
| PRCHDP1 | 8 | 2 | 10 | Page one is reproduced except its EDI block and its prosthetics block. |
| PRCHDP2 | 5 | 4 | 9 | The item page is reproduced except the halt prompt, the certifications, the 2237 references and the paging. |
| PRCFSITE | 4 | 6 | 10 | The identity check and the station default are reproduced; the site-parameter failures and the quarter prompt are not. |

Chart data and spec: [charts/1-current-rules-preserved.vl.json](charts/1-current-rules-preserved.vl.json)

No segment of that chart is zero: every routine both reproduces rules and leaves rules unported. The table below splits the same 52 rules by package and by the kind of decision each makes.

| Package | Kind of rule | Rules | Preserved yes | Preserved no |
| --- | --- | --- | --- | --- |
| PRCH | State | 7 | 6 | 1 |
| PRCH | Lookup screen | 6 | 3 | 3 |
| PRCH | Validation | 12 | 2 | 10 |
| PRCH | Formatting | 9 | 9 | 0 |
| PRCH | Control flow | 7 | 2 | 5 |
| PRCH | Key check | 1 | 0 | 1 |
| PRCF | State | 3 | 2 | 1 |
| PRCF | Lookup screen | 1 | 1 | 0 |
| PRCF | Validation | 4 | 0 | 4 |
| PRCF | Key check | 2 | 1 | 1 |
| Both | All kinds | 52 | 26 | 26 |

Two kinds have no rule left unported: Formatting at nine rules of nine, and the PRCF Lookup screen at one of one. Validation is the weakest: 2 of 16 validation rules across both packages. The list below gives every rule once, in identifier order, with a plain-English statement and the routine and label that enforce it.

| ID | The rule in plain English | Where it is enforced | Preserved by the port |
| --- | --- | --- | --- |
| BR-PRCH-001 | The display option asks the site routine for station and print context only, and never prompts for a fiscal year or quarter. | PRCHRPT, label ST | yes |
| BR-PRCH-002 | The order lookup offers only orders whose method of processing is below 10 or equal to 25. | PRCHRPT, label PO | yes |
| BR-PRCH-003 | When the purchase-card switch is set, the lookup offers only orders whose method of processing is 25, replacing the default screen. | PRCHRPT, label PO | no |
| BR-PRCH-004 | When the delivery-order switch is set, the lookup offers only orders whose type of order is D, replacing the default screen. | PRCHRPT, label PO | no |
| BR-PRCH-005 | The order prompt reads `P.O./REQ.NO.:` | PRCHRPT, label PO | yes |
| BR-PRCH-006 | A selected order whose method of processing is 8 is labelled a requisition on page one. | PRCHRPT, label PO | yes |
| BR-PRCH-007 | The reprint entry refuses an order whose supply status is below 10 and returns to its own prompt, unless the purchase-card switch is set. | PRCHRPT, label EN0 | no |
| BR-PRCH-008 | The fiscal-year reprint asks for confirmation unless the status is 10, 28 or 33, and abandons the attempt unless the answer is yes. | PRCHRPT, label EN10 | no |
| BR-PRCH-009 | The amendment reprint accepts only an amendment number that exists on the order, and answers a question mark with the numbers that do exist. | PRCHRPT, label EN21 | no |
| BR-PRCH-010 | A selected order whose supply status is below 10 is announced with a bell and a notice, then displayed in full. | PRCHRPT, label EN30 | yes |
| BR-PRCH-011 | After a display the routine clears its own variables and returns to the order prompt, so one session serves any number of orders. | PRCHRPT, label EN30 | yes |
| BR-PRCH-012 | A queued print with no signed-on user runs as the POSTMASTER user before it prints. | PRCHRPT, label ZTSK | no |
| BR-PRCH-013 | A new order needs a defined station, a signed-on user, and a caller-supplied order type that exists. | PRCHPAT, label EN | no |
| BR-PRCH-014 | The caller's supply status is forced to a number, so only a numeric status narrows the new-order search. | PRCHPAT, label EN | no |
| BR-PRCH-015 | The cost-centre lookup offers only cost centres of the session's station whose supply status equals the caller's status. | PRCHPAT, label ENPO | no |
| BR-PRCH-016 | A six-character alphanumeric answer is accepted as a numbering series only when the series or its two-character stem exists, or the prompt repeats. | PRCHPAT, label EN2 | no |
| BR-PRCH-017 | An order number built from the station and the series is refused when it already exists. | PRCHPAT, label EN2 | no |
| BR-PRCH-018 | A new order records its method of processing, its creating user and the creation moment, and is filed under its method in that index. | PRCHPAT, label ENPO1 | no |
| BR-PRCH-019 | The next-number counter of a numbering series is locked for a few seconds; a caller who cannot take the lock returns to the prompt. | PRCHPAT, label NUM | no |
| BR-PRCH-020 | The counter advances only up to the series' upper bound; past it the lock is released and an upper-bound message names the series. | PRCHPAT, label Z | no |
| BR-PRCH-021 | The lookup's search index comes from the purchase-card and delivery-order switches in a fixed order, and defaults to the C index. | PRCHPAT, label EN3 | yes |
| BR-PRCH-022 | The lookup offers only orders whose station part equals the session's station, with any further caller screen appended. | PRCHPAT, label EN3 | yes |
| BR-PRCH-023 | A selection records the order in both order variables and sets the status name, with a status order of 0 shown as blank. | PRCHPAT, label EN3 | yes |
| BR-PRCH-024 | The station shown for a display is the part of the order number before its hyphen. | PRCHDP1, page-one entry | yes |
| BR-PRCH-025 | The facility supplying the ship-to rows is the order's substation when set, and the order number's station part otherwise. | PRCHDP1, page-one entry | yes |
| BR-PRCH-026 | The ship-to address is the site's receiving location for that station, unless the method of processing is 4 or a patient is named. | PRCHDP1, page-one entry | yes |
| BR-PRCH-027 | A direct-delivery order takes its ship-to address from the patient record, with the first part replaced by the patient name's first 21 characters. | PRCHDP1, page-one entry | yes |
| BR-PRCH-028 | The heading follows the order type: purchase card as PC ORDER, delivery as DELIVER ORDER, requisition as REQUISITION, anything else as PURCHASE ORDER. | PRCHDP1, page-one entry | yes |
| BR-PRCH-029 | The status name beside the heading is cut to 34 characters and printed only when the order's status entry is above zero. | PRCHDP1, page-one entry | yes |
| BR-PRCH-030 | A vendor whose stored name is SIMPLIFIED is shown under the order's free-text vendor name when that field is set. | PRCHDP1, page-one entry | yes |
| BR-PRCH-031 | The EDI block prints only for an EDI vendor and when the exclusion field is not n; an emergency type is marked DO NOT MAIL. | PRCHDP1, page-one entry | no |
| BR-PRCH-032 | The prosthetics block is printed only when the interface package prefix is RMPR, using the address the prosthetics file holds for that order. | PRCHDP1, page-one entry | no |
| BR-PRCH-033 | The label beside the order's type row reads BUYER when a type of order is recorded and AGENT when it is not. | PRCHDP1, label FOB | yes |
| BR-PRCH-034 | An answer containing a caret at the halt prompt abandons the rest of the display and passes to the delivery and receipt stage. | PRCHDP2, label V | no |
| BR-PRCH-035 | The number printed against an item is the line-item number, not the item's internal record number. | PRCHDP2, label V | yes |
| BR-PRCH-036 | The estimated shipping and handling line is printed only when the order's shipping-and-handling amount is above zero. | PRCHDP2, label V | yes |
| BR-PRCH-037 | Administrative certifications are printed only when the order holds them, and the scratch storage used to print them is cleared afterwards. | PRCHDP2, label V | no |
| BR-PRCH-038 | A 2237 reference number is printed only for references the 2237 file holds; an unknown reference prints nothing. | PRCHDP2, label PT | no |
| BR-PRCH-039 | When five more lines would pass the page length, the item page asks for a halt key and reprints its column header. | PRCHDP2, label ASK | no |
| BR-PRCH-040 | For an order of type S the item number, quantity, unit and cost columns are suppressed; every other type prints the full row. | PRCHDP2, label ITEM | yes |
| BR-PRCH-041 | The FMS line number is printed only for an item whose subaccount has a line entry and whose order holds no FMS field value. | PRCHDP2, label ITEM | yes |
| BR-PRCH-042 | A description line holding a pipe followed by a space and IN changes the word-wrap separator for the whole item. | PRCHDP2, label PIPECK | yes |
| BR-PRCF-001 | The site context is built only for a signed-on user; a user identifier that is not a positive number quits without a station. | PRCFSITE, label DIVFY | yes |
| BR-PRCF-002 | With no site parameter header the routine says site parameters are not established and quits. | PRCFSITE, label DIVFY | no |
| BR-PRCF-003 | A site parameter header with fewer than one entry says no entries were found and quits. | PRCFSITE, label DIVFY | no |
| BR-PRCF-004 | The default station is the station flagged primary in the site parameter file, and the lowest station number when none is flagged. | PRCFSITE, label DIVFY | yes |
| BR-PRCF-005 | The fiscal year and quarter come from today's date, with the last three months of the year belonging to the next fiscal year's first quarter. | PRCFSITE, label DIVFY | yes |
| BR-PRCF-006 | The station prompt offers only entries numbered below one million, so a larger substation number cannot be chosen as a station. | PRCFSITE, label SI | yes |
| BR-PRCF-007 | A fiscal quarter answer is accepted only when it is 1 to 4; anything else prompts again with the allowed range. | PRCFSITE, label QTR | no |
| BR-PRCF-008 | The station's parameter record is copied into the session once the station is chosen, and the print entries test that copy before running. | PRCFSITE, label SE1 | no |
| BR-PRCF-009 | A user with no entry in the new person file is refused with a message asking them to contact the site manager. | PRCFSITE, label DUZ | no |
| BR-PRCF-010 | The primary-station input asks whether to replace the station already flagged, then whether to make this one primary. | PRCFSITE, label PRIMARY | no |

Two limits belong beside that list, and both are recorded as open questions in the Evidence appendix. The catalogue holds the rules of one path. IFCAP's other routine files, 1,635 of its 1,640, and 118,190 of its 118,645 lines of M, were not catalogued. A rule outside the ported path is therefore unknown rather than absent, and that gap is Low confidence. Coverage is also per branch, not per rule. A rule marked no is not a defect, only a rule of an entry point the ported option never enters.

### Future-state business rules

Twelve rules state what the common application must do, each listed once with its reason and the component that enforces it. The rule text is the customer's own wording, reproduced unchanged; the columns beside it are design intent and carry their confidence.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
  themeCSS: ".plot text { font-size: 14px; }"
---
xychart-beta
    title "Future-state rules by delivery scope"
    x-axis ["In delivery scope", "Designed, not delivered", "New behaviour"]
    y-axis "Rules" 0 --> 8
    bar [6, 3, 3]
```

*Six of the twelve future-state rules are in delivery scope, and three are designed but not delivered. Three are new behaviours for the customer to confirm. Bar chart, Mermaid.*

| Delivery scope class | Rules | Which rules fall in it | What it means for delivery |
| --- | --- | --- | --- |
| In delivery scope | 6 | FBR-01, FBR-03, FBR-04, FBR-05, FBR-11, and the common record of FBR-12 | Designed into the target, required and traced for delivery. |
| Designed, not delivered | 3 | FBR-02, FBR-06, FBR-07 | Designed as rollout rules, and excluded from what is delivered. |
| New behaviour, customer to confirm | 3 | FBR-08, FBR-09, FBR-10 | Intended differences in behaviour that the customer has to accept. |

| ID | Future-state business rule | Why it exists | Where the target design enforces it | Delivery scope | Confidence |
| --- | --- | --- | --- | --- | --- |
| FBR-01 | One common application. All facilities run the same Rust code base. Local differences are configuration, never a separate code fork. | About 138 VistA instances were each customized, so front ends and back ends differ; the stated direction is configure, do not customize. VA supply chain stakeholder input, Medium. | Common application code base | In delivery scope | Medium |
| FBR-02 | Facility by facility adoption. Each facility moves to the common application on its own schedule and keeps its current VistA until its cut-over is accepted. There is no national big-bang switch. | National patches are applied by each facility on its own schedule, so a national switch would cut over facilities at different states. VA supply chain stakeholder input, Medium. | Cut-over control | Designed, not delivered | Medium |
| FBR-03 | Ingest every facility version. Each facility's routines and settings are ingested and compared with the common baseline before that facility is onboarded. | Past attempts to normalize data across instances did not succeed, so a facility's own version has to be read before it is onboarded. VA supply chain stakeholder input, Low. | Facility version ingest | In delivery scope | Low |
| FBR-04 | Classify every difference. Each facility difference is one of: the same job done another way (map to the common behavior), a legitimate local need (make it a configuration option), a defect (fix it in the common application), or obsolete (retire it with the facility's sign-off). | Every instance was customized, so front ends and back ends differ, and each difference needs one handling. VA supply chain stakeholder input, Medium for the customization; the four classes are design intent. | Difference register | In delivery scope | Low |
| FBR-05 | Proof per facility. A facility cuts over only when the common application, with that facility's configuration, matches that facility's recorded behavior for every in-scope case, or when each intended difference has been signed off. | Nothing about a facility's behaviour is known until it is recorded, so its cut-over rests on its own recordings. Design intent. | Facility parity proof | In delivery scope | Medium |
| FBR-06 | Cluster facilities. Group facilities by type (the five-group taxonomy in the stakeholder appendix) and pilot at least one facility per group before wider rollout. | The five groups are joint DoD-VA hospitals, polytrauma hospitals, standard medical centers, community hospitals (about 60) and multi-campus health systems. Named candidates were Augusta, which has its own warehouse, and Huntington, a community hospital supplied from another center's warehouse. VA supply chain stakeholder input, Medium for the groups and Low for the candidates. | Facility rollout plan | Designed, not delivered | Low |
| FBR-07 | Reference site. Use the best-performing facility in a group as the reference for its target behavior, where the customer confirms which facility that is. | A group's best performer sets the behaviour the other facilities in the group are measured against. Lebanon VA Medical Center in Pennsylvania was named as the top performer, and Ann Arbor as an innovation hub; both are unverified. VA supply chain stakeholder input, Low. | Facility rollout plan | Designed, not delivered | Low |
| FBR-08 | Structured entry for new records. New item, vendor and order entries use coded or selected values from a common catalog, not free text. Existing free-text records stay as they are; converting them is data migration and is out of scope. | Item and vendor descriptions are mostly free text, so the same product is described many ways and national figures cannot be trusted. VA supply chain stakeholder input, Low. | Common catalog entry | New behaviour, customer to confirm | Low |
| FBR-09 | Process steps in the right order. An order cannot be placed without a confirmed funds check. Approval follows dollar thresholds. Receipt is reconciled against the expected delivery, and over-deliveries are flagged, because the VA cannot accept gifts. | An order starts with a purchase request on form 2237. The vendor sends a fulfilment and shipping notice, and a discrepancy notice goes back for damaged, short or over deliveries. Over-deliveries must be reconciled because the VA cannot accept gifts. VA supply chain stakeholder input, Medium. | Process step guards | New behaviour, customer to confirm | Low |
| FBR-10 | Flag split purchases. Repeated small purchases of the same item that stay under a purchase card threshold are flagged for review. | Some facilities buy with purchase cards outside the system of record, and small repeated purchases stay under card limits. VA supply chain stakeholder input, Low. | Split-purchase flag | New behaviour, customer to confirm | Low |
| FBR-11 | Defined interfaces between modules. Modules exchange data only through defined interfaces, so a module can be modernized without changing the modules it feeds or is fed by. | The stated direction is to modernize one functional area at a time, as separate applications connected by defined interfaces. VA supply chain stakeholder input, Medium. | Module interface contracts | In delivery scope | Medium |
| FBR-12 | Read-only visibility above the facility. Each facility can publish a common inventory status record for regional and national views, including emergency response. Building those national views is a follow-on outside Blueprint pricing; the common record is in scope. | Inventory is visible only locally, so leadership cannot see stock across facilities, which limits emergency response under the VA's fourth mission. VA supply chain stakeholder input, Medium. | Inventory status record | In delivery scope, common record only | Low |

The rules in delivery scope are the ones the target design can enforce with parts it has or is building. The three rollout rules are designed for a later agreement to take up without redesign. The three new behaviours change what the system does rather than reproduce it. Each is marked for the customer to confirm and raised as an intended parity difference. That is a case where the Rust version would deliberately differ from the M original. Confidence rates the component, not the rule. Because no facility version other than the pinned image was measured, the share of differences per class is unknown. Every statement here about a facility is design intent, at Low or Medium as its row says. The twelve rules need 14 testable requirements, stated with their traces in Requirements and acceptance, Requirements traceability matrix.

## Security and vulnerability assessment

This assessment is a code-level review, not a penetration test.

Thirteen findings are recorded against six classes of weakness, each with a severity band and a CWE number (Common Weakness Enumeration) where one applies. Three bands are used, and no finding carries a score: no CVSS score, the standard severity score, was computed.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
  themeCSS: ".plot text { font-size: 14px; }"
---
xychart-beta
    title "Findings by severity band"
    x-axis ["High", "Medium", "Low"]
    y-axis "Findings" 0 --> 8
    bar [3, 6, 4]
```

*Three High findings, none in migrated code, six Medium and four Low; the scale has no Critical band and no CVSS score was computed. Bar chart, Mermaid.*

| Severity band | Findings | Which findings | The criterion in plain words |
| --- | --- | --- | --- |
| High | 3 | SEC-01, SEC-04, SEC-09 | A value the code does not control reaches an execution, credential or device sink on an exercised path, and nothing bounds it. |
| Medium | 6 | SEC-02, SEC-05, SEC-06, SEC-08, SEC-10, SEC-11 | The same kind of sink is reachable, but a control in the code limits it, or the gap sits in the port's own authority model. |
| Low | 4 | SEC-03, SEC-07, SEC-12, SEC-13 | The code departs from a hardening expectation with no reachable asset in this tree, or the risk is a recorded design decision. |

No band rests on a score, so no number stands in for a judgement about reachability. A reader who disagrees with a grade can test it against its criterion. The findings group by class of weakness as follows.

| Class of weakness (CWE) | Count | Findings | Severity | Where it sits | The fix that removes it |
| --- | --- | --- | --- | --- | --- |
| Dynamic code execution (CWE-95, CWE-94, CWE-470) | 3 | SEC-01, SEC-02, SEC-03 | High, Medium, Low | The IFCAP label printer, behind a single option | Dispatch on a closed set of commands, and print an unknown value as text. |
| Device and file I/O (CWE-78, CWE-22) | 2 | SEC-04, SEC-05 | High, Medium | The IFCAP transfer routines and the item-file routine | Pass a program and its arguments as a list with no shell, and resolve a name inside a configured root. |
| Privilege and authorisation (CWE-862, CWE-778) | 2 | SEC-06, SEC-07 | Medium, Low | The IFCAP display path and a vendor-edit path | Require a checked principal at the session boundary, and record the refusal. |
| Credential material (CWE-257, CWE-312, CWE-522) | 3 | SEC-08, SEC-09, SEC-10 | Medium, High, Medium | The IFCAP transfer routines and the parameter editor | Keep the credential out of every store, generated file and transcript. |
| Data integrity (CWE-345, CWE-754) | 2 | SEC-11, SEC-12 | Medium, Low | The Rust crate's capture reader and store | Hold the trust root, the source a check treats as authoritative, outside the capture folder, and check the store is complete. |
| The loopback bridge (CWE-306) | 1 | SEC-13 | Low | The Rust crate's bridge, in front of every ported option | Keep the literal loopback bind and both header refusals under test. |
| All six classes | 13 | SEC-01 to SEC-13 | 3 High, 6 Medium, 4 Low | Ten in IFCAP, three in the Rust crate | Each finding's fix is set out in full in the CSV. |

The three High findings follow individually, widest reach first: nine code places, then three, then one.

| Finding | Class (CWE) | Where | What goes wrong | The change that removes it |
| --- | --- | --- | --- | --- |
| SEC-04 | OS command injection (CWE-78) | The transfer routines | A shell command line is built from the configured extract directory and the station identifier. A value holding a shell metacharacter then becomes part of the command the code runs. | Build no command string: pass the program and its arguments as a list with no shell. |
| SEC-09 | Cleartext storage (CWE-312) | The transfer routines | The password recovered from a system parameter is written into the generated transfer file in clear text. One variant writes it into a generated shell script as well. | Authenticate without a reusable secret in a file, and refuse to write a configured value into a generated script. |
| SEC-01 | Eval injection (CWE-95) | The label printer | A command line stored in a global, one of VistA's stored data structures, is executed as code. A value written to that node therefore runs with the routine's own authority. | Read the node as data for an enumerated dispatcher, and refuse a node that names no known command. |

The six Medium and four Low findings are listed in full in [data/1-security-findings.csv](data/1-security-findings.csv). That file holds all 13 rows, each with its weakness, routine, recommended fix and target verdict. The rows a decision turns on are the four in migrated code, given next. The other nine sit in routines a later increment would bring in.

The controls that hold are recorded too, each read at the line that implements it; the citations are in the Evidence appendix.

| Control observed working | Why it holds |
| --- | --- |
| The socket is bound to a literal loopback address | The address is a constant, binding is attempted once, and a taken port is reported rather than silently moved. |
| A non-loopback host, or an absolute-form authority, is refused | A target authority that is not loopback is refused before the headers are read; a Host header is checked once its syntax is validated. |
| A foreign origin is refused and no preflight is granted | A session request carrying another page's origin is refused, and a preflight for a session path answers 404 with no cross-origin grant. |
| A body over the limit is refused before it is read | An oversized request answers with an error instead of being buffered. |
| Live connections are bounded | Accepting pauses at the bound, so a client cannot exhaust the process's descriptors. |
| The live child runs without a shell | The program is a literal and each recorded argument is a separate element of a list. |
| The capture reader fails closed | A missing digest file, an unlisted file or a disagreeing digest is a cause, never a pass. |
| No unsafe code is admitted | A crate-wide attribute makes an unsafe block a compile error rather than a review item. |
| The store is read-only | The module holds no way to modify the records a session reads. |
| Transcript output is bounded | A session that exceeds its output budget is stopped rather than grown. |
| A verdict cannot pass without a recording | The verdict vocabulary separates NOT COMPARED and QUARANTINED from MATCH. |

What was not assessed belongs in the result too:

- No dynamic analysis, fuzzing, penetration test or dependency scan. The crate declares no dependencies, so a dependency scan has nothing to consume.
- Nothing of the Kernel authentication stack was examined, and nothing of HL7 traffic, network deployment or operational configuration.
- Nothing of the 8,084 routines carrying the directive notice was examined beyond the census, nor the remaining 31,537 beyond the census patterns.
- No hostile transcript, oversized input or malformed capture was constructed, so every claim about the crate is a reading of its source.
- No order-level data was reviewed: the export's order file holds five lines, so the delivery-order variant was assessed as code only.

The census is the population the review reasons about, and its figures are copied from the file that owns them.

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

The measured population is 8,084 routines whose third line carries the phrase, out of 39,621 scanned. The counts bound the review in one direction only, because a count does not say whether the ported option reaches a construct. None of the five routines of the published closure carries an XECUTE, a $ZF (M's call into the operating system) or a computed jump. A computed jump reaches a routine label that a variable holds. That reading carries Low confidence, because the assessment records it as an inference. The routines the option's path calls do reach XECUTE sites and computed jumps inside FileMan and Kernel routines. For each site that path reaches, the crate holds a fixed-context rule equivalent. Such an equivalent is ordinary Rust code that reproduces one fixed literal's effect, and it runs no M code. Every site is still flagged as needing a runtime shim, a small layer that would run the M code itself. Because the constructs are pervasive in the export, every later port meets them too, at Low confidence.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

Four findings sit in code the port reproduces, and each carries a target verdict. Three need a change and one needs to be kept.

| Finding | Severity | The weakness in plain words | What it gates | Target verdict |
| --- | --- | --- | --- | --- |
| SEC-06 | Medium | The ported display requires no key and runs under one fixed identity, and the port reproduces that faithfully. | Both display options, and every later display that reuses that entry | modify |
| SEC-11 | Medium | The committed captures, the byte-exact recordings of what the original printed, are their own trust root. A capture's recorded arguments also become a child process's arguments. | The evidence for every ported option, and the bridge's live mode | modify |
| SEC-12 | Low | An absent node reads as an empty string, so an incomplete store renders a blank display instead of refusing. | The store, and every option whose fixtures load through it | modify |
| SEC-13 | Low | The bridge answers any client that reaches its socket, by design, and relies on a loopback bind and two header refusals. | The bridge in front of every ported option's demonstration | retain |

The three modify verdicts each need code that does not exist yet. They are an authorisation guard, a trust root outside the capture folder, and a completeness check before the session. The retain verdict records what a later increment has to keep. Its remediation is the preservation of behaviour already present and already tested.

## Evidence appendix

**Terms**

| Term | Plain-English meaning |
| --- | --- |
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
| CWE | Common Weakness Enumeration: the public catalogue of software weakness types |
| Pinned image | A fixed, versioned copy of a VistA system used for every recording |
| Facility configuration | The settings that express a facility's legitimate local needs in the common application |
| Directive notice | The VA notice stamped on the third line of an M routine; the census counts the routines that carry it |
| Name indirection | A reference whose name is computed at run time, written in M with an @ sign |
| CVSS | The standard severity score for a software weakness; no score was computed for these findings |
| Trust root | The source a check treats as authoritative for the data it verifies |

**Citations**

| Where it is used | What it backs | Citation | Tag |
| --- | --- | --- | --- |
| Executive summary; Business rules catalog; Current-state business rules | 52 rules, 42 under BR-PRCH and 10 under BR-PRCF, in five published routines and 455 lines of M; seven routines and 572 lines on the measured exercised walk | blueprint/understand/07-business-rules-catalog.md:60-74; blueprint/tools/plan/tiers.csv:629 | VERIFIED |
| Business rules catalog | what a rule is here and where the catalogue stops: 1,635 of IFCAP's 1,640 routine files, and 118,190 of its 118,645 lines of M, are not catalogued | blueprint/understand/07-business-rules-catalog.md:54-58; blueprint/understand/07-business-rules-catalog.md:263-292 | VERIFIED |
| Executive summary; Current-state business rules | the pinned VistA image the recordings were made on, worldvista/vehu:202609 | rust/ifcap-po-inquiry/REPORT.md:2685-2692 | VERIFIED |
| Current-state business rules | the recorded corpus of 231 cases, the host it was recorded on, and the process sign-off items still open | rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv:2-232; rust/ifcap-po-inquiry/REPORT.md:2696-2698; rust/ifcap-po-inquiry/readMeToRun.md:74-76 | VERIFIED |
| Current-state business rules | every rule statement, and the routine and label that enforce it | blueprint/understand/07-business-rules-catalog.md:84-171; Packages/IFCAP/Routines/PRCHRPT.m:51-63; Packages/IFCAP/Routines/PRCHDP2.m:2-31 | VERIFIED |
| Current-state business rules | the two reproduction tables, 26 rules reproduced and 26 not | blueprint/understand/07-business-rules-catalog.md:196-258 | VERIFIED |
| Current-state business rules | coverage counted per branch: 47 exercised and implemented of 108 | blueprint/understand/07-business-rules-catalog.md:198; rust/ifcap-po-inquiry/SPEC.md:1125 | VERIFIED |
| Current-state business rules; Business rules catalog | IFCAP's totals of 1,640 routine files and 118,645 lines of M | blueprint/understand/07-business-rules-catalog.md:52; blueprint/understand/07-business-rules-catalog.md:277 | VERIFIED |
| Future-state business rules | the twelve rule texts, reproduced unchanged | The customer's future-state rule table | VERIFIED |
| Future-state business rules | the enforcing components and the confidence of each | Design intent, planned for the target state | INFERRED |
| Future-state business rules (FBR-06, FBR-07) | the five facility groups, the named candidates, the top performer and the innovation hub, as stated and not verified | VA supply chain stakeholder input | NOT VERIFIED |
| Security and vulnerability assessment (visual) | the three severity bands and their criteria; no CVSS score was computed | blueprint/understand/08-security-and-vulnerability-assessment.md:79-89 | VERIFIED |
| Security and vulnerability assessment | the thirteen findings, their severity and their CWE | blueprint/understand/08-security-and-vulnerability-assessment.md:101-151 | VERIFIED |
| Security and vulnerability assessment (SEC-01) | the command line stored in a global and executed, routine PRCTLAB line 15 | blueprint/understand/08-security-and-vulnerability-assessment.md:103 | VERIFIED |
| Security and vulnerability assessment (SEC-04) | the command assembled by concatenation, routine PRCHLO4 line 352 and eight further places | blueprint/understand/08-security-and-vulnerability-assessment.md:113 | VERIFIED |
| Security and vulnerability assessment (SEC-09) | the cleartext password written into the generated transfer file, routine PRCHLO4 line 312 | blueprint/understand/08-security-and-vulnerability-assessment.md:133 | VERIFIED |
| Security and vulnerability assessment (controls) | the eleven controls observed working, and the line implementing each | blueprint/understand/08-security-and-vulnerability-assessment.md:155-169 | VERIFIED |
| Security and vulnerability assessment (what was not assessed) | no dynamic analysis, fuzzing, penetration test or dependency scan; nothing of the Kernel stack, HL7 traffic, network deployment or operations | blueprint/understand/08-security-and-vulnerability-assessment.md:171-180 | VERIFIED |
| Security and vulnerability assessment (census) | every census figure and its derivation | blueprint/understand/08-security-and-vulnerability-assessment.md:59-75; blueprint/understand/data/notices.csv metric rows N-01 to N-13 | VERIFIED |
| Security and vulnerability assessment (the ported option's closure) | that none of the five routines of the published closure carries an XECUTE, a $ZF or a computed jump, that the census bounds the review in one direction only, and that every later port meets the constructs, both readings inferred | blueprint/understand/08-security-and-vulnerability-assessment.md:77 | INFERRED |
| Security and vulnerability assessment (hard features in the called routines) | the XECUTE sites and computed jumps reached in FileMan and Kernel routines on the option's path, the fixed-context rule equivalent of each site that path reaches, and the runtime-shim flag on every site | rust/ifcap-po-inquiry/SPEC.md:1096-1113 | VERIFIED |
| Security and vulnerability assessment; Assumptions and open questions | the earlier figure of 5,860 routines, and 8,084 as the measured population | blueprint/understand/08-security-and-vulnerability-assessment.md:75 | VERIFIED |
| Security and vulnerability assessment (finding register) | the option or component each finding gates, and the four in migrated code | blueprint/understand/08-security-and-vulnerability-assessment.md:186-200 | VERIFIED |
| Security and vulnerability assessment (migrated-code verdicts) | SEC-06, SEC-11 and SEC-12 as modify and SEC-13 as retain, with each defect's line | blueprint/plan/04-current-to-future-gap-analysis.md:379-398 | INFERRED |

**How each figure was measured**

- The 52 rules are the row count of the two rule tables. The BR-PRCH range holds 42 rows and the BR-PRCF range holds 10.
- The 26 reproduced rules are 22 BR-PRCH rows plus 4 BR-PRCF rows, namely BR-PRCF-001, BR-PRCF-004, BR-PRCF-005 and BR-PRCF-006. The other 26 are not reproduced, and 26 plus 26 is 52.
- The per-routine split in the first breakdown table adds up row by row:

| Routine | Preserved yes plus no | Rules in all |
| --- | --- | --- |
| PRCHRPT | 6 plus 6 | 12 |
| PRCHPAT | 3 plus 8 | 11 |
| PRCHDP1 | 8 plus 2 | 10 |
| PRCHDP2 | 5 plus 4 | 9 |
| PRCFSITE | 4 plus 6 | 10 |

Those five rows sum to 52. The yes column, 6 plus 3 plus 8 plus 5 plus 4, is 26.

- The split by kind of rule: the ten rows sum to 52 rules and to 26 preserved. Both packages counted: State is 10 rules with 8 preserved, Lookup screen 7 with 4 and Validation 16 with 2. Formatting is 9 of 9, Control flow 7 with 2 and Key check 3 with 1. Formatting and the single PRCF lookup-screen rule have no rule left unported. Validation is 2 of 16, being 12 PRCH rules and 4 PRCF rules.
- The findings: 3 High plus 6 Medium plus 4 Low is 13. Of those 13, 4 sit in migrated code and 9 outside it.
- The rules by delivery scope: 6 in delivery scope plus 3 designed and not delivered plus 3 new behaviours is 12.
- The 14 future-state requirements are one for each of eleven rules plus three for FBR-09, which is 11 plus 3.
- The thin slice's share of the rules is 26 of 52, the same 26 rows the port reproduces.
- The census counts every routine file once. So 8,084 routines whose third line carries the notice are 8,084 of the 39,621 files scanned. The 8,117 files carrying the phrase on any line exceed that count, because the phrase also occurs away from the third line.
- The rest of IFCAP: 1,640 routine files less the five catalogued is 1,635, and 118,645 lines less the 455 published is 118,190.

**Assumptions and open questions**

- Business rules outside the ported path are not catalogued. IFCAP's other routine files, 1,635 of its 1,640, and 118,190 of its 118,645 lines of M, hold rules that no row here states. A rule found later is unknown here rather than absent. Low confidence.
- The recording was made on one Apple Silicon host under amd64 emulation. It covers one corpus and one pinned image, worldvista/vehu:202609, and makes no claim about other VistA instances. High confidence, recorded.
- Coverage is counted per branch, not per rule: 47 of the 108 branches are exercised and implemented, so 61 are not. High confidence, recorded.
- The assessment is a code-level review with no dynamic testing. No fuzzing, no penetration test, no dependency scan and no hostile input were run, and no order-level data was reviewed. High confidence, because the review states the limit plainly.
- No facility version other than the one pinned image was measured, so the share of differences per class is unknown. Every statement about a facility is design intent. The five groups and the named candidates are stated by the customer and are Low or Medium as their rows say. The components that enforce the facility rules are planned rather than built.
- The 14 future-state requirements have no backlog item and no acceptance criterion yet. The rules are traced to components and tests, but not to work already planned. Low confidence.
- Some severity bands rest on a judgement about reachability rather than on the opened line. Each band's criterion is stated, so a reader can disagree with one.
- The directive-notice figure moved from 5,860 routines to 8,084 between the earlier statement and the measurement of the export. The measured figure is the one used here, and neither number is a re-count of the other.
- Section names follow the Blueprint artifact list. The Blueprint Program Overview deck was not available to confirm them.
- Every stakeholder statement used here is attributed to VA supply chain stakeholder input. Each was stated by the customer and is not verified:
  - Scale: 174 hospitals, about 1,300 clinics and about 138 VistA instances, each customized so that front ends and back ends differ. Medium.
  - Patching: national patches are applied by each facility on its own schedule. Medium.
  - Facility types: the five groups, among them about 60 community hospitals. Medium.
  - Direction: configure and do not customize, and modernize one functional area at a time through defined interfaces. Medium.
  - Visibility: inventory is visible only locally, which limits emergency response under the fourth mission. Medium.
  - Order flow: a purchase request on form 2237, then a fulfilment and shipping notice, then a discrepancy notice. Over-deliveries are reconciled because the VA cannot accept gifts. Medium.
  - Data quality: item and vendor descriptions are mostly free text, and past attempts to normalize data across instances did not succeed. Low.
  - Practice: some facilities buy through the system of record and others with purchase cards outside it. Small repeated purchases stay under card limits. Low.
  - Candidates: Augusta, which has its own warehouse, and Huntington, a community hospital supplied from another center's warehouse. Low.
  - Performers: Lebanon VA Medical Center in Pennsylvania as the top performer, and Ann Arbor as an innovation hub. Low.

**Data files**

- [data/1-security-findings.csv](data/1-security-findings.csv)
- [charts/1-current-rules-preserved.vl.json](charts/1-current-rules-preserved.vl.json)
- [charts/1-current-rules-preserved.svg](charts/1-current-rules-preserved.svg)
