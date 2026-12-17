# Business rules and security

## Executive summary

Document 2 of 5; document 1 is the Technical Specification.

The project modernises all of VistA, about 4.2 million lines of M in 39,621 routines, from MUMPS to Rust and retires M; IFCAP, 118,645 lines in 1,640 routines, is the representative sample chosen in consultation with the client (see Implementation plan, Defined scope of delivery).

This document identifies which catalogued decisions Rust preserves, which future rules change behaviour, and which security findings gate migrated code.

**Preserve the rules on each migrated path.** The enforcing routine with the widest reach has callers outside IFCAP. See [Current-state business rules](#current-state-business-rules).

**Separate application rules from rollout and intended changes.** The classes distinguish what the programme builds from what governs adoption. FBR-08 to FBR-10 change behaviour only with customer confirmation. See [Future-state business rules](#future-state-business-rules).

**Resolve findings at the affected boundary.** SEC-04, SEC-09 and SEC-01 gate the paths they affect. SEC-06, SEC-11, SEC-12 and SEC-13 govern migrated code. See [Security and vulnerability assessment](#security-and-vulnerability-assessment).

**Treat dynamic constructs as a migration risk.** The whole-export census identifies where a port may encounter dynamic code and global writes. See [Security and vulnerability assessment](#security-and-vulnerability-assessment).

The IFCAP purchase-order inquiry (OPTION 1901, EN3^PRCHRPT) is ported to Rust and matches 213 of 213 in-scope recorded cases. See Requirements and acceptance, Functional parity matrix, for the recorded comparison.

**Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned image, recorded on one host; process sign-off items remain open, and it makes no claim about other VistA instances.

**Next decision.** The customer confirms whether FBR-08 to FBR-10 are intended parity differences before any affected write path is accepted.

## Business rules catalog

A business rule is a decision the M code makes about access, accepted values, prompts or changes to records. Future-state rules bind every VistA package across the domains in Implementation plan, Defined scope of delivery. Within Revenue, Billing & Supply, the current catalogue covers only five IFCAP routines read in full. IFCAP includes the Generic Inventory Package (GIP); the catalogue does not establish its inventory rules.

### Current-state business rules

The figure separates rules the inquiry preserves from rules on paths it does not reproduce. The breakdown adds caller reach from static references, not observed traffic.

![IFCAP business rules by routine, preserved and not preserved by the port.](charts/2-rules-preserved-by-routine.svg)

*IFCAP business rules by routine, preserved and not preserved by the port.*

| Routine | Preserved | Not preserved | Caller packages | Caller routines |
| --- | --- | --- | --- | --- |
| PRCHRPT | 6 | 6 | 1 | 1 |
| PRCHPAT | 3 | 8 | 2 | 17 |
| PRCHDP1 | 8 | 2 | 1 | 18 |
| PRCHDP2 | 5 | 4 | 1 | 1 |
| PRCFSITE | 4 | 6 | 6 | 161 |

**Caller reach.** PRCFSITE has the widest reach. Its callers include Accounts Receivable, Equipment Turn-In Request, Fee Basis and Prosthetics, as well as IFCAP and the unregistered Uncategorized group. Accounts Receivable also references PRCHPAT. PRCHRPT, PRCHDP1 and PRCHDP2 have only IFCAP callers. These counts are derived from the call graph and carry Medium confidence.

**Rule kinds.** PRCH and PRCF are routine families within IFCAP. The split shows that the inquiry preserves the catalogued formatting rules but reproduces few validation decisions.

| Routine family | Kind of rule | Rules | Preserved | Not preserved |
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

**Other IFCAP paths.** Seven observations draw on brief excerpts from nine additional routines. The excerpts establish these actions, not the full rules behind them.

| Area | Routines | What the source establishes |
| --- | --- | --- |
| Status maintenance | PRCHSTAT | Setting a supply status on file 442 updates its order numbers and adds index entries. Clearing the status removes those entries. |
| Report templates | PRCPRDIN, PRCPREME | Due-In and Emergency Stock reports use FileMan templates for selection, sorting and print columns. |
| Date prompt and TaskMan | PRCPRSSR | Stock Status checks a reporting date and offers TaskMan queueing when the chosen device supports it. |
| Card-holder access | PRCHINQ | The inquiry limits the card lookup to the signed-on holder and screens surrogate candidates by fund control point access. |
| Control-point selection | PRCB1B | The routine uses a selected file 420 control point for year-end processing. |
| FileMan filing | PRC0B, PRC229 | Updates go through FileMan validation and take a lock when requested by the caller. |
| Patch data changes | PRC216P | The patch updates installed data through FileMan and reports each change. |

The rules below are ranked by reach: caller packages, then caller routines, then rule count. [The full catalogue](data/2-current-business-rules.csv) holds 52 rows, including every item-page rule separately.

| ID | The rule in plain English | Where it is enforced | Preserved by the port |
| --- | --- | --- | --- |
| BR-PRCF-001 | Site context requires a signed-on user. A user identifier that is not positive ends the entry without selecting a station. | PRCFSITE, DIVFY | Yes |
| BR-PRCF-002 | If the site parameter header is missing, the routine reports that parameters are not established and exits. | PRCFSITE, DIVFY | No |
| BR-PRCF-003 | If the header lists no entries, the routine reports that none were found and exits. | PRCFSITE, DIVFY | No |
| BR-PRCF-004 | The default is the station flagged primary in the site parameter file, or the lowest station number if none is flagged. | PRCFSITE, DIVFY | Yes |
| BR-PRCF-005 | The fiscal year and quarter follow the current date. The last three months of the year belong to the next fiscal year's first quarter. | PRCFSITE, DIVFY | Yes |
| BR-PRCF-006 | The station prompt offers only entries numbered below one million. | PRCFSITE, SI | Yes |
| BR-PRCF-007 | The fiscal quarter prompt accepts 1 through 4 and repeats with the allowed range for any other answer. | PRCFSITE, QTR | No |
| BR-PRCF-008 | Selecting a station copies its parameter record into the session. The print entries check that copy before running. | PRCFSITE, SE1 | No |
| BR-PRCF-009 | The routine refuses a user absent from the NEW PERSON file and directs them to the site manager. | PRCFSITE, DUZ | No |
| BR-PRCF-010 | The primary-station entry asks whether to replace the primary station, then whether to make the selected station primary. | PRCFSITE, PRIMARY | No |
| BR-PRCH-013 | A new order requires a station, a signed-on user and a caller-supplied order type that exists. | PRCHPAT, EN | No |
| BR-PRCH-014 | The routine converts the caller's supply status to a number for the new-order search. | PRCHPAT, EN | No |
| BR-PRCH-015 | The cost-centre lookup offers only cost centres at the session's station whose supply status matches the caller's status. | PRCHPAT, ENPO | No |
| BR-PRCH-016 | A six-character alphanumeric series is accepted only if it or its two-character stem exists. Otherwise, the prompt repeats. | PRCHPAT, EN2 | No |
| BR-PRCH-017 | The routine refuses an order number built from a station and series if the number already exists. | PRCHPAT, EN2 | No |
| BR-PRCH-018 | A new order records its processing method, creating user and creation moment. The routine indexes the order by method. | PRCHPAT, ENPO1 | No |
| BR-PRCH-019 | The numbering series counter has a bounded lock wait. If the lock cannot be acquired, the routine returns to the prompt. | PRCHPAT, NUM | No |
| BR-PRCH-020 | The counter never advances beyond the series limit. If the limit is exceeded, the routine releases the lock and names the series. | PRCHPAT, Z | No |
| BR-PRCH-021 | The purchase-card and delivery-order switches select the lookup index in a fixed order. The C index is the default. | PRCHPAT, EN3 | Yes |
| BR-PRCH-022 | The lookup offers only orders for the session's station and applies any further caller screen. | PRCHPAT, EN3 | Yes |
| BR-PRCH-023 | Selection sets both order variables and the supply-status name. A status order of zero displays as blank. | PRCHPAT, EN3 | Yes |
| BR-PRCH-024 | The display station is the part of the order number before its hyphen. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-025 | The ship-to facility uses the order's substation if set, otherwise the station from the order number. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-026 | The station's receiving location supplies the address unless the processing method is 4 or the order names a direct-delivery patient. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-027 | Direct delivery uses the patient address. Its first part shows the first 21 characters of the patient's name. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-028 | The heading is PC ORDER for purchase cards, DELIVER ORDER for deliveries, REQUISITION for requisitions, and PURCHASE ORDER otherwise. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-029 | The display prints the heading's status name only for a positive status entry and truncates it to 34 characters. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-030 | A vendor named SIMPLIFIED is shown under the order's free-text vendor name when one is present. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-031 | The EDI block prints for an EDI vendor only when the exclusion field is not `n`. It marks the order DO NOT MAIL and names any recorded emergency order type. | PRCHDP1, page-one entry | No |
| BR-PRCH-032 | The prosthetics block prints only for interface prefix RMPR and uses the address from the prosthetics record for that order. | PRCHDP1, page-one entry | No |
| BR-PRCH-033 | The label reads BUYER when the order records a type and AGENT otherwise. | PRCHDP1, FOB | Yes |
| BR-PRCH-001 | The display requests station and print context without prompting for a fiscal year or quarter. | PRCHRPT, ST | Yes |
| BR-PRCH-002 | The default order lookup admits processing methods below 10 or equal to 25. | PRCHRPT, PO | Yes |
| BR-PRCH-003 | The purchase-card switch replaces the default screen with a filter for processing method 25. | PRCHRPT, PO | No |
| BR-PRCH-004 | The delivery-order switch replaces the default screen with a filter for order type D. | PRCHRPT, PO | No |
| BR-PRCH-005 | The order prompt reads `P.O./REQ.NO.:` | PRCHRPT, PO | Yes |
| BR-PRCH-006 | Processing method 8 labels a selected order as a requisition on page one. | PRCHRPT, PO | Yes |
| BR-PRCH-007 | The reprint returns to its prompt for a supply status below 10 unless the purchase-card switch is set. | PRCHRPT, EN0 | No |
| BR-PRCH-008 | The fiscal-year reprint requires confirmation unless the status is 10, 28 or 33. A response other than yes cancels the reprint. | PRCHRPT, EN10 | No |
| BR-PRCH-009 | The amendment reprint accepts only a recorded amendment number. A question mark lists the available numbers. | PRCHRPT, EN21 | No |
| BR-PRCH-010 | A selected order with a supply status below 10 triggers a bell and notice before the full display. | PRCHRPT, EN30 | Yes |
| BR-PRCH-011 | After displaying an order, the routine clears its variables and returns to the prompt for another order. | PRCHRPT, EN30 | Yes |
| BR-PRCH-012 | Queued printing uses the POSTMASTER identity if there is no signed-on user. | PRCHRPT, ZTSK | No |
| BR-PRCH-034 to BR-PRCH-042 | Item-page rules cover the halt prompt, line-item numbers, shipping and handling, certifications, 2237 references, paging, type-dependent columns, financial line numbers and wrapping. | PRCHDP2, V, PT, ASK, ITEM and PIPECK | Mixed; see the routine breakdown |

**Coverage boundary.** A rule marked Yes is reproduced on the exercised path, not at every entry or under every context. No identifies behaviour outside that path, not a defect in the inquiry. See Requirements and acceptance, Functional parity matrix, for branch coverage. Rules elsewhere in IFCAP or in other packages are unknown here, not absent.

**Intended changes to catalogued behaviour.** FBR-01 makes the station default in BR-PRCF-004 a configuration choice. FBR-08 and FBR-09 affect BR-PRCH-013 to BR-PRCH-020 by adding catalogue entry and a funds check to the order-creation write path.

### Future-state business rules

The classes separate common application obligations, rollout decisions and changes that need customer confirmation. The target enforcement points are design intent at Low confidence.

![Future-state rules by class, distinguishing programme obligations, rollout rules and changes for customer confirmation.](charts/2-future-rules-by-class.png)

*Future-state rules by class, distinguishing programme obligations, rollout rules and changes for customer confirmation.*

| Class | Count | Rules | What it means |
| --- | --- | --- | --- |
| Built in the programme | 6 | FBR-01, 03, 04, 05, 11 and the common record of FBR-12 only | The programme delivers the application behaviour and the common record. |
| Rollout rules | 3 | FBR-02, 06, 07 | These rules govern how facilities are selected and adopted. |
| New behaviour, customer to confirm | 3 | FBR-08, 09, 10 | These intended parity differences require customer confirmation. |

| ID | Future-state business rule | Why it exists | Where the target design enforces it |
| --- | --- | --- | --- |
| FBR-01 | One common application. All facilities run the same Rust code base. Local differences are configuration, never a separate code fork. | One code base lets each facility take the same fix while configuration preserves local needs (context: VA supply chain stakeholder input, Evidence appendix). | Common application code base and facility configuration |
| FBR-02 | Facility by facility adoption. Each facility moves on its own schedule and keeps its current VistA until its cut-over is accepted. There is no national big-bang switch. | Each facility keeps a working system until its own proof is accepted (context: VA supply chain stakeholder input, Evidence appendix). | Cut-over control |
| FBR-03 | Ingest every facility version. Each facility's routines and settings are ingested and compared with the common baseline before that facility is onboarded. | The comparison makes local differences known before proof is planned (context: VA supply chain stakeholder input, Evidence appendix). | Facility version ingest |
| FBR-04 | Classify every difference: the same job done another way (map to the common behaviour), a legitimate local need (make it configuration), a defect (fix it in the common application), or obsolete (retire it with the facility's sign-off). | Each difference gets one explicit decision so nothing is retained by default (context: VA supply chain stakeholder input, Evidence appendix). | Difference register and facility configuration |
| FBR-05 | Proof per facility. A facility cuts over only when the common application, with its configuration, matches its recorded behaviour for every in-scope case, or each intended difference is signed off. | A cut-over rests on evidence from the facility that moves, not another site (context: VA supply chain stakeholder input, Evidence appendix). | Facility parity proof and cut-over control |
| FBR-06 | Cluster facilities. Group facilities by type (the five-group taxonomy from VA supply chain stakeholder input) and pilot at least one per group before wider rollout. | A pilot per type exposes type-specific behaviour before wider rollout (context: VA supply chain stakeholder input, Evidence appendix). | Facility rollout plan |
| FBR-07 | Reference site. Use the best-performing facility in a group as the reference for its target behaviour, where the customer confirms which facility that is. | A confirmed reference gives each group one baseline for target behaviour (context: VA supply chain stakeholder input, Evidence appendix). | Facility rollout plan |
| FBR-08 | Structured entry for new records. New item, vendor and order entries use coded or selected values from a common catalog. Existing free-text records stay as they are until the data phase. | Structured entry keeps new records consistent without rewriting existing records (context: VA supply chain stakeholder input, Evidence appendix). | Common catalog entry |
| FBR-09 | Process steps in the right order. No order without a confirmed funds check. Approval follows dollar thresholds. Receipt is reconciled against the expected delivery, and over-deliveries are flagged, because the VA cannot accept gifts. | The application enforces the order of purchasing steps instead of depending on local practice (context: VA supply chain stakeholder input, Evidence appendix). | Process step guards |
| FBR-10 | Flag split purchases. Repeated small purchases of the same item that stay under a purchase card threshold are flagged for review. | A flag makes repeated purchases visible to a reviewer without deciding whether they are improper (context: VA supply chain stakeholder input, Evidence appendix). | Split-purchase flag |
| FBR-11 | Defined interfaces between modules. Modules exchange data only through defined interfaces, so one can be modernised without changing those it feeds or is fed by. | Contracts let one functional area move without changing its neighbours (context: VA supply chain stakeholder input, Evidence appendix). | Module interface contracts |
| FBR-12 | Read-only visibility above the facility. Each facility can publish a common inventory status record for regional and national views. Building those views is a follow-on; the common record is in scope. | A common record makes wider views possible without building the views as part of delivery (context: VA supply chain stakeholder input, Evidence appendix). | Inventory status record |

Facility versions other than the recorded VEHU image are design intent here. Differences supported by VA supply chain stakeholder input carry Medium confidence; other differences carry Low confidence. See Target design, High-level design, for the components, and Requirements and acceptance, Functional requirements, for the obligations they enforce.

## Security and vulnerability assessment

This is a code-level review, not a penetration test. It starts with static patterns across VistA, then narrows to the recorded IFCAP and migrated-code findings. No exploit is reproduced.

![Whole-export census of routines containing text that matches hard-to-port construct patterns.](charts/2-hard-construct-census.png)

*Whole-export census of routines containing text that matches hard-to-port construct patterns.*

| Construct | Routines with a match | Matching lines | What the pattern matches |
| --- | --- | --- | --- |
| Name indirection | 24,079 | 106,459 | An at sign not immediately preceded by a doubled quote, consistent with a computed reference. |
| XECUTE or X | 15,495 | 41,958 | XECUTE or its abbreviated command followed by whitespace. |
| Global KILL | 12,985 | 32,970 | A KILL command or abbreviation followed by a global root, a name for stored M data. |
| Global SET | 12,062 | 57,078 | An abbreviated SET command followed by a global root. |
| Proxy prefix reference | 3,226 | 7,996 | A routine name with a remote procedure call (RPC), VistALink or security prefix. |
| Device OPEN | 2,657 | 9,247 | OPEN or its abbreviation followed by whitespace or a device parameter separator. |
| Global MERGE | 1,105 | 1,934 | A MERGE command or abbreviation followed by a global root. |
| XECUTE keyword | 199 | 357 | The exact XECUTE text, including within a longer name. |
| OS and special functions | 65 | 295 | Text matching operating-system and special-function entry points. |

Each routine can contribute to several rows. Each row counts routines with at least one matching line, alongside matching lines. Both XECUTE patterns include comments. Name indirection is the most widespread signal. The proxy row counts prefix references, not entry points that a session can reach. The patterns indicate where later ports may encounter dynamic code, global writes or devices. Whether a particular port reaches or enables those constructs is a separate question at Low confidence.

| Measure | Routine files | Lines or line positions |
| --- | --- | --- |
| Whole export (N-01) | 39,621 | 4,192,997 lines of M |
| VA directive notice on line 3 (N-02) | 8,084 | 8,084 matching lines |
| Notice text anywhere (N-03) | 8,117 | 8,122 matching lines |
| No directive notice on line 3 (N-04) | 31,537 | 31,537 positions without a match |

The directive notice and hard-construct figures are export-wide, with no measured domain split. A pattern match is not a finding. The review grades findings only where it examines the affected code or control.

![Security findings by severity for the reviewed IFCAP code and the Rust port.](charts/2-findings-by-severity.png)

*Security findings by severity for the reviewed IFCAP code and the Rust port.*

| Severity | Findings | Finding IDs | Severity criterion |
| --- | --- | --- | --- |
| High | 3 | SEC-01, SEC-04, SEC-09 | On the reviewed path, code does not bound the risk at an execution, credential or device operation. |
| Medium | 6 | SEC-02, SEC-05, SEC-06, SEC-08, SEC-10, SEC-11 | A control limits the exposure, or the weakness affects the port's authority model. |
| Low | 4 | SEC-03, SEC-07, SEC-12, SEC-13 | The evidence shows a hardening gap without a demonstrated exposed asset, or a documented design trade-off. |

The bands are review judgements, not numerical severity scores. Common Weakness Enumeration (CWE) identifiers classify the weakness independently of its severity.

| Class of weakness | Findings | IDs and CWE | Area | Defensive action |
| --- | --- | --- | --- | --- |
| Dynamic code execution | 3 | SEC-01 (CWE-95), SEC-02 (CWE-94), SEC-03 (CWE-470) | IFCAP label printer | Dispatch only recognised operations and treat stored text as data. |
| Device and file access | 2 | SEC-04 (CWE-78), SEC-05 (CWE-22) | IFCAP transfer and item import | Use a shell-free invocation and confine file access to an approved root. |
| Privilege and authorisation | 2 | SEC-06 (CWE-862), SEC-07 (CWE-778) | IFCAP display and vendor editing | Verify authorisation at entry and record access denials. |
| Credential handling | 3 | SEC-08 (CWE-257), SEC-09 (CWE-312), SEC-10 (CWE-522) | IFCAP transfer and parameter editing | Use a protected credential provider and prevent disclosure in generated files and transcripts. |
| Data integrity | 2 | SEC-11 (CWE-345), SEC-12 (CWE-754) | Rust capture reader and store | Verify provenance independently and require complete store fixtures. |
| Loopback bridge | 1 | SEC-13 (CWE-306) | Rust engineering access | Retain the engineering-only network restriction. |
| All classes | 13 | SEC-01 to SEC-13 | IFCAP and the Rust port | The register gives the remediation for each finding. |

**High-severity gates.** None of these findings sits in migrated code. Each gates acceptance of the affected path when it moves; comparable output does not remove the requirement for remediation.

| Finding | Path affected | Weakness and impact | Required remediation |
| --- | --- | --- | --- |
| SEC-04 | IFCAP transfer | Command construction at the operating-system boundary risks unintended execution. | Invoke approved programs with separate arguments and no shell. |
| SEC-09 | IFCAP transfer | Cleartext credentials in generated transfer artefacts can disclose reusable access. | Authenticate through a protected mechanism and keep reusable secrets out of generated files. |
| SEC-01 | IFCAP label printing | Treating stored text as executable can run unintended operations with the routine's authority. | Dispatch only operations on a closed list and reject unrecognised commands. |

[The security findings register](data/2-security-findings.csv) records all 13 findings. Findings outside migrated code apply to the paths that encounter them; they do not establish wider exposure across VistA.

| Finding | What it gates and why | Target verdict | Required control |
| --- | --- | --- | --- |
| SEC-06 | Display sessions: the inquiry uses a fixed identity and does not check display authorisation. | Modify | Require verified identity, a valid recorded facility context and display authorisation at the session boundary. Fail closed; do not trust a caller-supplied identity. |
| SEC-11 | Capture evidence and live mode: the capture reader lacks an independent trust root. | Modify | Verify capture authenticity against a trust root independent of the capture set. Reject missing or inconsistent evidence. |
| SEC-12 | Fixture loading: an incomplete fixture can appear to hold blank values. | Modify | Refuse incomplete fixtures before a session starts. Preserve the existing empty-value behaviour for individual absent nodes in a complete store. |
| SEC-13 | Engineering use: the loopback bridge relies on local access controls rather than authentication. | Retain | Preserve local-only binding and host and origin refusals. Keep the bridge out of production traffic. |

**Controls observed in the reviewed source.** These controls bound the engineering port. They do not establish production security for the common application.

| Control | What the code enforces |
| --- | --- |
| Local socket binding | The bridge binds to an explicit loopback address and reports a failed bind instead of switching ports. |
| Host and target authority | The bridge rejects malformed or non-local host and target authorities. |
| Origin isolation | The bridge refuses foreign origins and grants no cross-origin session preflight. |
| Request body limit | The bridge refuses an oversized body before buffering it. |
| Connection limit | The bridge pauses acceptance at the active connection limit. |
| Shell-free child invocation | The bridge invokes a fixed executable with separate arguments; this does not establish their provenance under SEC-11. |
| Capture consistency | The reader rejects missing or inconsistent evidence and reports unlisted files. SEC-11 adds the independent trust requirement. |
| Unsafe Rust prohibition | The crate rejects unsafe blocks at compilation. |
| Read-only store | The inquiry cannot modify loaded records through the store. |
| Transcript output limit | The session stops when its output exceeds the limit. |
| Recording required for a match | A missing or quarantined recording does not count as equivalent. See Requirements and acceptance, Functional requirements. |

Dynamic analysis, fuzzing, dependency auditing and hostile-input testing are outside this evidence. The review does not assess Kernel authentication, HL7 traffic, network deployment or operational configuration. No order-level data is assessed. Outside the reviewed paths, the census describes source text, not vulnerability coverage.

## Evidence appendix

**Terms**

| Term | Plain-English meaning |
| --- | --- |
| VistA | The VA health information system whose functions move to the common application. |
| IFCAP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement, the VistA package that serves purchasing and funds control. |
| GIP | The part of IFCAP that tracks stock at inventory points. |
| M (MUMPS) | The programming language and database used by VistA. |
| Routine | A unit of M code stored as a file in the export. |
| FileMan | VistA's database manager. |
| TaskMan | VistA's task queue. |
| EDI | Electronic data interchange, used to exchange structured business documents. |
| FMS | Financial Management System, identified by its financial line reference on an order. |
| Call graph | The map of static references between routines, not a record of what runs. |
| Parity | The comparison standard defined in Requirements and acceptance, Functional requirements. |
| Intended parity difference | A deliberate change that requires separate customer sign-off. |
| Cut-over | The authorised switch that makes the target application serve the accepted paths at a facility. |
| Trust root | The independent source a check treats as authoritative. |
| Fail closed | Refuse a request when a prerequisite cannot be established. |
| High | Measured in the repository or recorded in an execution (VERIFIED). |
| Medium | Derived from measured data by a stated method, or stated by the customer (INFERRED). |
| Low | Design intent, extrapolation or a missing input (NOT VERIFIED). |

**Citations**

| Where it is used | What it backs | Citation | Tag |
| --- | --- | --- | --- |
| Security and vulnerability assessment; Assumptions and open questions | Export baseline and directive-notice comparison | the Technical Specification, 1.2.2.2–1.2.2.3 | VERIFIED |
| Business rules catalog | Rule definition, catalogue boundary, rules and port coverage, and the limited observations outside the catalogue | `blueprint/understand/07-business-rules-catalog.md:5–11,54–74,84–171,196–260,263–285` | VERIFIED |
| Security and vulnerability assessment | Severity criteria, findings, observed controls, review limits and affected paths | `blueprint/understand/08-security-and-vulnerability-assessment.md:55–89,91–169,171–202` | VERIFIED |
| Current-state business rules | Static caller reach for the enforcing routines | `blueprint/understand/data/call-edges.csv`, rows with IFCAP as callee package and a catalogued callee routine | INFERRED |
| How each figure was measured | Row semantics for the call graph and census | `blueprint/understand/data/README.md:14–20` | VERIFIED |
| Security and vulnerability assessment | Whole-export counts for directive notices and construct matches | `blueprint/understand/data/notices.csv:2–14` (N-01 to N-13) | VERIFIED |
| Security and vulnerability assessment | Proposed treatment of migrated-code findings | `blueprint/plan/04-current-to-future-gap-analysis.md:379–386` | NOT VERIFIED |
| Executive summary; Assumptions and open questions | Whole-export size, IFCAP package size and registered package count | `blueprint/tools/plan/scope.csv:2–9` (S-01, S-02, S-04, S-06, S-07) | VERIFIED |
| Executive summary | Recorded inquiry comparison and open acceptance | `rust/ifcap-po-inquiry/REPORT.md:2139–2146,2685–2698` | VERIFIED |
| Executive summary | Recording environment and outstanding process decisions | `rust/ifcap-po-inquiry/readMeToRun.md:74–76` | VERIFIED |
| Future-state business rules | Planned enforcement points | Target design, High-level design | NOT VERIFIED |

**How each figure was measured**

- **Rule counts.** The current-state counts group catalogue entries by routine, rule kind and port preservation. The future-state counts group the prescribed rule IDs by class.
- **Rule reach.** The caller counts group committed static references to each enforcing routine. They use canonical package directory identifiers and distinct caller routines within those identifiers.
- **Finding counts.** The register counts each finding ID once by severity and weakness class. A finding's severity is separate from the confidence of its evidence.
- **Census counts.** The census gives one routine count and one line count per pattern over the whole export. N-04 is the complement of N-02 and counts third-line positions without the notice.

**Assumptions and open questions**

- **Rule coverage (Low).** The remaining IFCAP rules, including the full GIP rules, and rules in other packages are not stated in the catalogue. The sampled lines do not establish allowed status transitions, report template rules, card approvals or file-specific validation.
- **Census scope (Low).** A breakdown by domain and the reach of individual construct matches are not stated in the plan.
- **Directive-notice discrepancy.** The Technical Specification states 5,860 routines with the third-line notice. The export census measures 8,084 for N-02 and controls the assessment.
- **Finding reach (Low).** The option that enters the reviewed transfer path is not established. The effective access to stored transfer credentials and the access paths to item import are not established.
- **Deployment and facility evidence (Low).** Production controls and differences beyond the recorded facility context are not established by the source review. See Requirements and acceptance, Functional parity matrix, for the recording boundary.

**VA supply chain stakeholder input.** The customer states the following observations; they are not verified. The named sites are examples, not selections.

- **Scale.** About 138 VistA instances serve 174 hospitals and about 1,300 clinics. Some instances serve several hospitals. Each is customised, so both front ends and back ends differ.
- **Hosting.** The instances moved to the VA's AWS cloud as a lift and shift, without standardisation.
- **Scope.** The customer reports about 189 modules, a count not reconciled with the 205 registered packages. Beyond the health record, VistA supports supply chain, time and attendance, police, postal and fire services.
- **Order flow.** A purchase request on form 2237 starts an order. The vendor sends a fulfilment and shipping notice. A discrepancy notice goes back for damaged, short or over deliveries. The facility reconciles over-deliveries because the VA cannot accept gifts.
- **Data quality and practice.** Item and vendor descriptions are mostly free text, and the same product has many descriptions. Attempts to standardise these descriptions across instances did not succeed. Some facilities buy through the system of record; others use purchase cards outside it. Small repeated purchases stay below card limits. Many supply cabinets are counted by hand, without barcode or RFID scanning.
- **Visibility.** Inventory is visible only locally, limiting emergency response under the VA's fourth mission.
- **Patching and direction.** Facilities apply national patches on their own schedules. The stated direction is configuration instead of customisation, with functional areas modernised separately through defined interfaces.
- **Facility types.** The five types are joint DoD–VA hospitals, polytrauma hospitals, standard medical centres, community hospitals (about 60) and multi-campus health systems.
- **Named sites.** Augusta has its own warehouse. Huntington is a community hospital supplied from another centre's warehouse. The customer names Lebanon VA Medical Center in Pennsylvania as the top performer and Ann Arbor as an innovation hub.

**Data files**

| File | Contents | Columns |
| --- | --- | --- |
| [Current business rules](data/2-current-business-rules.csv) | Current IFCAP rules, port preservation, caller reach and future-rule links. | `rule_id`, `package`, `kind`, `routine`, `label`, `rule`, `preserved_by_port`, `reach_caller_packages`, `changed_by_future_rule` |
| [Security findings](data/2-security-findings.csv) | Finding severities, weakness classes, affected code, recommended controls and target verdicts. | `id`, `severity`, `cwe`, `weakness`, `package`, `routine`, `in_migrated_code`, `recommended_fix`, `target_verdict` |
