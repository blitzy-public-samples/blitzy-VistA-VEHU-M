# Business rules and security

## Executive summary

Document 2 of 5; document 1 is the Technical Specification.

The project modernises all of VistA, about 4.2 million lines of M in 39,621 routines, from MUMPS to Rust and retires M; IFCAP, 118,645 lines in 1,640 routines, is the representative sample chosen in consultation with the client (see Implementation plan, Defined scope of delivery).

This document identifies which catalogued decisions Rust preserves, which future rules change behaviour, and which security findings gate migrated code.

**The port reproduces the catalogued rules on the exercised paths of the routines it implements.** The enforcing routine with the widest reach has callers outside IFCAP ([Current-state business rules](#current-state-business-rules)).

**The programme classifies FBR-01 to FBR-12 as application rules, rollout rules or intended changes.** FBR-08 to FBR-10 change behaviour only with customer confirmation ([Future-state business rules](#future-state-business-rules)).

**The programme requires security controls at the affected boundary.** The High findings SEC-04, SEC-09 and SEC-01 gate their affected paths. SEC-06, SEC-11, SEC-12 and SEC-13 gate acceptance of migrated code ([Security and vulnerability assessment](#security-and-vulnerability-assessment)).

**The whole-export census signals a migration risk.** Its patterns indicate where a port may encounter dynamic code and global writes ([Security and vulnerability assessment](#security-and-vulnerability-assessment)).

The IFCAP purchase-order inquiry (OPTION 1901, EN3^PRCHRPT) is ported to Rust and matches 213 of 213 in-scope recorded cases. The recorded comparison supports this result (Requirements and acceptance, Functional parity matrix).

**Evidence limits.** The evidence covers one recorded corpus of one option, on one pinned image, recorded on one host; process sign-off items remain open, and it makes no claim about other VistA instances.

**Next decision.** The customer confirms whether FBR-08 to FBR-10 are intended parity differences before any affected write path is accepted.

## Business rules catalog

A business rule is a decision the M code makes about access, accepted values, prompts or changes to records. Future-state rules bind every VistA package across the domains in Implementation plan, Defined scope of delivery. Within Revenue, Billing & Supply, the current catalogue covers only five IFCAP routines read in full. IFCAP includes the Generic Inventory Package (GIP). Uncatalogued current-state rules, including GIP inventory rules, are unknown, not absent, at Low confidence.

### Current-state business rules

The figure separates rules the inquiry preserves from rules on paths it does not reproduce. The breakdown adds caller reach from static references, not observed traffic.

![IFCAP business rules by routine, preserved and not preserved by the port.](charts/2-rules-preserved-by-routine.svg)

*IFCAP business rules by routine, preserved and not preserved by the port.*

| Bar | Value | Unit | What it means |
| --- | --- | --- | --- |
| PRCHRPT | 6 preserved; 6 not preserved | Business rules | 1 caller package, 1 caller routine. |
| PRCHPAT | 3 preserved; 8 not preserved | Business rules | 2 caller packages, 17 caller routines. |
| PRCHDP1 | 8 preserved; 2 not preserved | Business rules | 1 caller package, 18 caller routines. |
| PRCHDP2 | 5 preserved; 4 not preserved | Business rules | 1 caller package, 1 caller routine. |
| PRCFSITE | 4 preserved; 6 not preserved | Business rules | 6 caller packages, 161 caller routines. |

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

**Other IFCAP paths.** Seven observations draw on one or two lines in each of nine further IFCAP routines. These lines establish the actions below, not the full rules behind them.

| Area | Routines | What the source establishes |
| --- | --- | --- |
| Status maintenance | PRCHSTAT | Setting a supply status on file 442 updates its order numbers and adds index entries. Clearing the status removes those entries. |
| Report templates | PRCPRDIN, PRCPREME | Due-In and Emergency Stock reports use templates from FileMan (VistA's database manager) for selection, sorting and print columns. |
| Date prompt and report queueing | PRCPRSSR | Stock Status prompts for the reporting month and year, with a default and a range check. On the warehouse path, it queues the report through TaskMan (VistA's task queue) when the operator selects a queued device. |
| Card-holder access | PRCHINQ | The inquiry limits the card lookup to the signed-on holder and screens surrogate candidates by fund control point access. |
| Control-point selection | PRCB1B | The routine uses a selected file 420 control point for year-end processing. |
| FileMan filing | PRC0B, PRC229 | Updates go through FileMan validation and take a lock when requested by the caller. |
| Patch data changes | PRC216P | The patch updates installed data through FileMan and reports each change. |

The rules below are ranked by reach: caller packages, then caller routines, then rule count. In BR-PRCH-031, EDI means electronic data interchange.

[data/2-current-business-rules.csv](data/2-current-business-rules.csv) holds 52 rows.

| ID | The rule in plain English | Where it is enforced | Preserved by the port |
| --- | --- | --- | --- |
| BR-PRCF-001 | Site setup requires a defined scalar user ID (DUZ) with a positive numeric value. The routine exits without a station if the check fails. This check does not verify sign-in. | PRCFSITE, DIVFY | Yes |
| BR-PRCF-002 | With no site parameter header the routine says site parameters are not established and quits. | PRCFSITE, DIVFY | No |
| BR-PRCF-003 | A site parameter header with fewer than one entry says no entries were found and quits. | PRCFSITE, DIVFY | No |
| BR-PRCF-004 | When a station is requested and none is set, the routine defaults to the primary station in the site parameter file. If none is flagged, it uses the station with the lowest FileMan internal entry number. The port uses the recorded station without searching the file. | PRCFSITE, DIVFY | Yes |
| BR-PRCF-005 | If no two-digit fiscal year is set, the routine derives the fiscal year and quarter from the current date. The last three months of the year belong to the next fiscal year's first quarter. The port does not compute the fiscal year or quarter. | PRCFSITE, DIVFY | Yes |
| BR-PRCF-006 | The station prompt offers only entries with a FileMan internal entry number below 1,000,000. The port accepts only a blank answer to select the displayed default. It does not apply the general station screen. | PRCFSITE, SI | Yes |
| BR-PRCF-007 | The fiscal quarter prompt accepts 1 through 4. A blank answer keeps the current quarter. A caret in the answer or a timeout ends the entry. Other invalid input repeats the prompt with the allowed range. | PRCFSITE, QTR | No |
| BR-PRCF-008 | The station's parameter record is copied into the session once the station is chosen, and the print entries test that copy before running. | PRCFSITE, SE1 | No |
| BR-PRCF-009 | The routine requires a defined, positive user identifier to set person context. If the identifier fails that check, the message names the NEW PERSON file and directs the user to the site manager. | PRCFSITE, DUZ | No |
| BR-PRCF-010 | The routine reads the first station under `AC` subscript `1` and returns if the entry is missing or names the selected station. Otherwise it asks to replace that station as primary, then to make the selected station primary. After both confirmations, it clears the flags indexed under `Y` and returns `Y` to FileMan for filing. | PRCFSITE, PRIMARY | No |
| BR-PRCH-013 | Order creation requires defined station, user ID and caller order-type variables. The numeric order type must exist in file 442.5 (method of processing). This check does not verify sign-in. | PRCHPAT, EN | No |
| BR-PRCH-014 | The routine converts the caller's Using Section value to a number. An omitted value becomes zero and still filters the lookup. | PRCHPAT, EN | No |
| BR-PRCH-015 | The lookup requires a station match in File 442.6 (PAT numbering series). The stored Using Section must equal the caller's numerically. An optional caller screen supplements both tests. | PRCHPAT, ENPO | No |
| BR-PRCH-016 | An answer of six alphanumeric characters triggers a common numbering series check. The routine looks up the answer's first three characters as the series key. It tries the key's first two characters (the two-character stem) only if the first lookup finds no match. If neither lookup finds a match, the prompt repeats. A match leads to the duplicate-order check in BR-PRCH-017. | PRCHPAT, EN2 | No |
| BR-PRCH-017 | An order number built from the station and the series is refused when it already exists. | PRCHPAT, EN2 | No |
| BR-PRCH-018 | A new order records its method of processing, its creating user and the creation moment, and is filed under its method in that index. | PRCHPAT, ENPO1 | No |
| BR-PRCH-019 | The wait to acquire the numbering series counter lock uses `DILOCKTM` and defaults to three seconds. If the lock cannot be acquired, the routine returns to the prompt. | PRCHPAT, NUM | No |
| BR-PRCH-020 | The counter advances only up to the series' upper bound; past it the lock is released and an upper-bound message names the series. | PRCHPAT, Z | No |
| BR-PRCH-021 | The lookup uses the first match: purchase-card mode 1 selects `APCS`, mode 2 selects `APCP`, and the delivery-order switch selects `APCD`. Otherwise it uses `C`. The port preserves only the default `C` branch. | PRCHPAT, EN3 | Yes |
| BR-PRCH-022 | The lookup offers only orders whose station part equals the session's station, with any further caller screen appended. | PRCHPAT, EN3 | Yes |
| BR-PRCH-023 | Selection sets both order variables and reads the numeric supply-status order, not the name printed in the heading. It treats zero as blank. | PRCHPAT, EN3 | Yes |
| BR-PRCH-024 | The station shown for a display is the part of the order number before its hyphen. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-025 | The facility supplying the ship-to rows is the order's substation when set, and the order number's station part otherwise. The recorded path uses the station from the order number when the substation is empty. With the substation set, Rust halts at the later facility-type lookup before completing the display. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-026 | The ship-to address is the site's receiving location for that station, unless the method of processing is 4 or a patient is named. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-027 | The display uses file 440.2 for the ship-to address only if the order has a patient-address reference. It replaces the address's first piece with the first 21 characters of the patient's name only if the linked patient ID is positive. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-028 | Page one prints PC ORDER for order types P or S and DELIVER ORDER for type D. Otherwise it prints REQUISITION if the requisition flag is set, or PURCHASE ORDER if not. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-029 | The status name beside the heading is cut to 34 characters and printed only when the order's status entry is above zero. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-030 | A vendor whose stored name is SIMPLIFIED is shown under the order's free-text vendor name when that field is set. | PRCHDP1, page-one entry | Yes |
| BR-PRCH-031 | The EDI block prints only for an EDI vendor when the exclusion field is not `n`. It marks the order DO NOT MAIL and names any recorded emergency order type. | PRCHDP1, page-one entry | No |
| BR-PRCH-032 | The prosthetics block is printed only when the interface package prefix is RMPR, using the address the prosthetics file holds for that order. | PRCHDP1, page-one entry | No |
| BR-PRCH-033 | The label beside the order's type row reads BUYER when a type of order is recorded and AGENT when it is not. | PRCHDP1, FOB | Yes |
| BR-PRCH-001 | The display option asks the site routine for station and print context only, and never prompts for a fiscal year or quarter. | PRCHRPT, ST | Yes |
| BR-PRCH-002 | The order lookup offers only orders whose method of processing is below 10 or equal to 25. | PRCHRPT, PO | Yes |
| BR-PRCH-003 | When the purchase-card switch is set, the lookup offers only orders whose method of processing is 25, replacing the default screen. | PRCHRPT, PO | No |
| BR-PRCH-004 | When the delivery-order switch is set, the lookup offers only orders whose type of order is D, replacing the default screen. | PRCHRPT, PO | No |
| BR-PRCH-005 | The order prompt reads `P.O./REQ.NO.:` with one literal space after the colon. | PRCHRPT, PO | Yes |
| BR-PRCH-006 | Processing method 8 sets the requisition flag after selection. Purchase-card and delivery-order headings take precedence over the flag on page one. | PRCHRPT, PO | Yes |
| BR-PRCH-007 | Unless the purchase-card switch is set, a supply-status order below 10 sends the reprint back to order lookup. | PRCHRPT, EN0 | No |
| BR-PRCH-008 | A supply-status order below 10 returns the fiscal-year reprint to lookup without confirmation. Orders with status order 10, 28 or 33 skip confirmation. Otherwise, yes proceeds, no or a blank answer returns to lookup, and cancellation or timeout exits. | PRCHRPT, EN10 | No |
| BR-PRCH-009 | The amendment reprint accepts only an amendment number that exists on the order, and answers a question mark with the numbers that do exist. | PRCHRPT, EN21 | No |
| BR-PRCH-010 | A selected order with a supply-status order below 10 triggers a bell and notice before the full display. | PRCHRPT, EN30 | Yes |
| BR-PRCH-011 | After a display the routine clears its own variables and returns to the order prompt, so one session serves any number of orders. | PRCHRPT, EN30 | Yes |
| BR-PRCH-012 | For queued printing, the routine copies the user ID to an undefined mail sender only if the ID is defined and tests true. If the sender tests false, including when it is zero, the routine sets it to POSTMASTER. The routine does not set the queued task's user. | PRCHRPT, ZTSK | No |
| BR-PRCH-034 to BR-PRCH-042 | Item-page rules cover the halt prompt, line-item numbers, shipping and handling, certifications, 2237 references, paging, type-dependent columns, financial line numbers and wrapping. | PRCHDP2, V, PT, ASK, ITEM and PIPECK | Mixed; see the routine breakdown |

For BR-PRCH-040, the port preserves both exercised displays. Type S omits the item number, quantity, unit of issue and amount per unit, but retains the description and item total. Non-S orders show the full item row. The case evidence appears in Requirements and acceptance, Functional parity matrix. For BR-PRCH-042, preservation covers only the exercised path with no match for the pipe sequence.

**Coverage boundary.** Yes in the table and `yes` in the CSV mark preservation on the exercised path only. They do not imply that the port reproduces every branch of a rule. No identifies behaviour outside that path, not a defect in the inquiry. Requirements and acceptance, Functional parity matrix, reports branch coverage. Rules elsewhere in IFCAP or in other packages are unknown here, not absent.

**Intended changes to catalogued behaviour.** FBR-01 makes the station default in BR-PRCF-004 a configuration choice. FBR-08 and FBR-09 affect BR-PRCH-013 to BR-PRCH-020 by adding catalogue entry and a funds check to the order-creation write path.

### Future-state business rules

The classes separate common application obligations, rollout decisions and changes that need customer confirmation. The target enforcement points are design intent at Low confidence.

```mermaid
xychart-beta horizontal
    title "Future-state rules by class"
    accTitle: Future-state rules by class
    x-axis "Class" ["Built in the programme", "Rollout rules", "New behaviour, customer to confirm"]
    y-axis "Rules" 0 --> 10
    bar [6, 3, 3]
```

*Future-state rules by class, distinguishing programme obligations, rollout rules and changes for customer confirmation.*

| Class | Count | Rules | What it means |
| --- | --- | --- | --- |
| Built in the programme | 6 | FBR-01, 03, 04, 05, 11 and the common record of FBR-12 only | The programme delivers the application behaviour and the common record. |
| Rollout rules | 3 | FBR-02, 06, 07 | These rules govern how facilities are selected and adopted. |
| New behaviour, customer to confirm | 3 | FBR-08, 09, 10 | These intended parity differences require customer confirmation. |

| ID | Future-state business rule | Why it exists | Where the target design enforces it |
| --- | --- | --- | --- |
| FBR-01 | One common application. All facilities run the same Rust code base. Local differences are configuration, never a separate code fork. | One code base lets a fix reach every facility at once, while configuration meets local needs (context: VA supply chain stakeholder input, Evidence appendix). | Common application code base and facility configuration |
| FBR-02 | Facility by facility adoption. Each facility moves on its own schedule and keeps its current VistA until its cut-over is accepted. There is no national big-bang switch. | Each facility keeps a working system until its own proof is accepted (context: VA supply chain stakeholder input, Evidence appendix). | Cut-over control |
| FBR-03 | Ingest every facility version. Each facility's routines and settings are ingested and compared with the common baseline before that facility is onboarded. | The comparison makes local differences known before proof is planned (context: VA supply chain stakeholder input, Evidence appendix). | Facility version ingest |
| FBR-04 | Classify every difference: the same job done another way (map to the common behaviour), a legitimate local need (make it configuration), a defect (fix it in the common application), or obsolete (retire it with the facility's sign-off). | Each difference gets one explicit decision so nothing is retained by default (context: VA supply chain stakeholder input, Evidence appendix). | Difference register and facility configuration |
| FBR-05 | Proof per facility. A facility cuts over only when the common application, with its configuration, matches its recorded behaviour for every in-scope case, or each intended difference is signed off. | A cut-over rests on evidence from the facility that moves, not another site (context: VA supply chain stakeholder input, Evidence appendix). | Facility parity proof and cut-over control |
| FBR-06 | Cluster facilities. Group facilities by type (the five-group taxonomy from VA supply chain stakeholder input) and pilot at least one per group before wider rollout. | A pilot per type exposes type-specific behaviour before wider rollout (context: VA supply chain stakeholder input, Evidence appendix). | Facility rollout plan |
| FBR-07 | Reference site. Use the best-performing facility in a group as the reference for its target behaviour, where the customer confirms which facility that is. | A confirmed reference gives each group one baseline for target behaviour (context: VA supply chain stakeholder input, Evidence appendix). | Facility rollout plan |
| FBR-08 | Structured entry for new records. New item, vendor and order entries use coded or selected values from a common catalog. Existing free-text records stay as they are until the data phase. | Coded entry keeps new records consistent, while existing records stay unchanged until the data phase (context: VA supply chain stakeholder input, Evidence appendix). | Common catalog entry |
| FBR-09 | Process steps in the right order. No order without a confirmed funds check. Approval follows dollar thresholds. Receipt is reconciled against the expected delivery, and over-deliveries are flagged, because the VA cannot accept gifts. | The application enforces the order of purchasing steps instead of depending on local practice (context: VA supply chain stakeholder input, Evidence appendix). | Process step guards |
| FBR-10 | Flag split purchases. Repeated small purchases of the same item that stay under a purchase card threshold are flagged for review. | A flag makes repeated purchases visible to a reviewer without deciding whether they are improper (context: VA supply chain stakeholder input, Evidence appendix). | Split-purchase flag |
| FBR-11 | Defined interfaces between modules. Modules exchange data only through defined interfaces, so one can be modernised without changing those it feeds or is fed by. | Contracts let one functional area move without changing its neighbours (context: VA supply chain stakeholder input, Evidence appendix). | Module interface contracts |
| FBR-12 | Read-only visibility above the facility. Each facility can publish a common inventory status record for regional and national views. Building those views is a follow-on; the common record is in scope. | A common record makes wider views possible without building the views as part of delivery (context: VA supply chain stakeholder input, Evidence appendix). | Inventory status record |

Facility versions other than the recorded VEHU image are design intent here. Differences supported by VA supply chain stakeholder input carry Medium confidence; other differences carry Low confidence. Target design, High-level design, defines the components; Requirements and acceptance, Functional requirements, states the obligations they enforce.

## Security and vulnerability assessment

This is a code-level review, not a penetration test. It starts with static patterns across VistA, then narrows to the recorded IFCAP and migrated-code findings. No exploit is reproduced.

```mermaid
xychart-beta horizontal
    title "Hard constructs in the whole M export"
    accTitle: Hard constructs in the whole M export
    x-axis "Construct" ["Name indirection (24,079)", "XECUTE or X (15,495)", "Global KILL (12,985)", "Global SET (12,062)", "Proxy prefix reference (3,226)", "Device OPEN (2,657)", "Global M or MMERGE (1,105)", "XECUTE keyword (199)", "OS and special functions (65)"]
    y-axis "routines with a match" 0 --> 25000
    bar [24079, 15495, 12985, 12062, 3226, 2657, 1105, 199, 65]
```

*Whole-export census of routines containing text that matches hard-to-port construct patterns.*

| Construct | Routines with a match | Matching lines | What the pattern matches |
| --- | --- | --- | --- |
| Name indirection | 24,079 | 106,459 | An at sign not immediately preceded by a doubled quote, consistent with a computed reference. |
| XECUTE or X | 15,495 | 41,958 | `XECUTE` or `X` must be followed by whitespace. An alphanumeric character, underscore, `%` or `$` cannot immediately precede it. |
| Global KILL | 12,985 | 32,970 | `K` or `KILL` must be followed by one or more whitespace characters and then a caret (`^`). No word character, `%` or `$` can immediately precede the token. |
| Global SET | 12,062 | 57,078 | `S` must be followed by one or more whitespace characters and then a caret (`^`). No word character, `%` or `$` can immediately precede the token. |
| Proxy prefix reference | 3,226 | 7,996 | A caret (`^`) must immediately precede `XWB`, `XOB`, `XUP`, `XUS` or `XQAL`, the remote procedure call (RPC), VistALink and security prefixes. The match includes any following alphanumeric characters, underscores or `%` signs. |
| Device OPEN | 2,657 | 9,247 | `OPEN` or `O` matches only if no word character, `%` or `$` immediately precedes it. A colon or whitespace delimiter must follow, with optional intervening whitespace. |
| Global M or MMERGE | 1,105 | 1,934 | `M` or `MMERGE` must be followed by whitespace and a caret (`^`). An alphanumeric character, underscore, `%` or `$` cannot immediately precede it. Plain `MERGE` does not match. |
| XECUTE keyword | 199 | 357 | The exact XECUTE text, including within a longer name. |
| OS and special functions | 65 | 295 | The pattern finds `ZSYSTEM`, `$ZF`, `$ZSYSTEM` or `ZSY`. `ZSY` must end the line or be followed by a character other than an alphanumeric character or underscore. |

Each routine can contribute to several rows. Each row counts routines with at least one matching line, alongside matching lines. Both XECUTE patterns include comments. Name indirection is the most widespread signal. The proxy row counts prefix references, not entry points that a session can reach. The patterns indicate where later ports may encounter dynamic code, global writes or devices. Whether a particular port reaches or enables those constructs is a separate question at Low confidence.

| Measure | Routine files | Lines or line positions |
| --- | --- | --- |
| Whole export (N-01) | All routine files in the VistA export | All lines of M in those files; both totals are in Implementation plan, Defined scope of delivery (Project and representative sample). |
| VA directive notice on line 3 (N-02) | 8,084 | 8,084 matching lines |
| Notice text anywhere (N-03) | 8,117 | 8,122 matching lines |
| No directive notice on line 3 (N-04) | 31,537 | 31,537 positions without a match |

The directive notice and hard-construct figures are export-wide, with no measured domain split. A pattern match is not a finding. The review grades findings only where it examines the affected code or control.

```mermaid
xychart-beta horizontal
    title "Security findings by severity"
    accTitle: Security findings by severity
    x-axis "Severity" ["High", "Medium", "Low"]
    y-axis "Findings" 0 --> 8
    bar [3, 6, 4]
```

*Security findings by severity for the reviewed IFCAP code and the Rust port.*

| Bar | Value | Unit | What it means |
| --- | --- | --- | --- |
| High | 3 | Findings | SEC-01, SEC-04, SEC-09. An uncontrolled value reaches an execution or device operation, or credentials are exposed, on an exercised path without a control to limit the risk. Credential exposure includes display and generated artefacts. |
| Medium | 6 | Findings | SEC-02, SEC-05, SEC-06, SEC-08, SEC-10, SEC-11. A similar risk is reachable but a code control limits exposure, or the gap lies in the port's own authority model. |
| Low | 4 | Findings | SEC-03, SEC-07, SEC-12, SEC-13. The evidence shows a hardening gap with no reachable asset in the reviewed code, or a documented design trade-off. |

The bands are review judgements, not numerical severity scores. Common Weakness Enumeration (CWE) identifiers classify the weakness independently of its severity.

| Class of weakness | Findings | IDs and CWE | Area | Defensive action |
| --- | --- | --- | --- | --- |
| Dynamic code execution | 3 | SEC-01 (CWE-<wbr>95), SEC-02 (CWE-<wbr>94), SEC-03 (CWE-<wbr>470) | IFCAP label printer | The label printer must dispatch only recognised operations and treat stored text as data. |
| Device and file access | 2 | SEC-04 (CWE-<wbr>78), SEC-05 (CWE-<wbr>22) | IFCAP transfer and item import | The transfer component must invoke programs without a shell, and the item importer must confine file access to an approved root. |
| Privilege and access control | 2 | SEC-06 (CWE-<wbr>862), SEC-07 (CWE-<wbr>778) | IFCAP display and vendor editing | The entry point must check access rights and log denials. |
| Credential handling | 3 | SEC-08 (CWE-<wbr>257), SEC-09 (CWE-<wbr>312), SEC-10 (CWE-<wbr>522) | IFCAP transfer and editing settings | The flow must use a protected credential provider and keep secrets out of generated files and transcripts. |
| Data integrity | 2 | SEC-11 (CWE-<wbr>345), SEC-12 (CWE-<wbr>754) | Rust capture reader and store | The port must verify provenance independently and require complete store fixtures. |
| Loopback bridge | 1 | SEC-13 (CWE-<wbr>306) | Rust tool access | The bridge must stay on loopback for engineering use only. |
| All classes | 13 | SEC-01 to SEC-13 | IFCAP and the Rust port | The register lists fixes by finding. |

**High-severity gates.** None of these findings sits in migrated code. Each gates acceptance of the affected path when it moves, regardless of output parity. The High-severity and migrated-code gates are design intent at Low confidence.

| Finding | Path affected | Weakness and impact | Required remediation |
| --- | --- | --- | --- |
| SEC-04 | IFCAP transfer | Command construction at the operating-system boundary risks unintended execution. | The transfer port invokes only approved programs with separate arguments and no shell. Acceptance requires evidence that the configured directory reaches the receiving program as one unchanged argument. |
| SEC-09 | IFCAP transfer | Cleartext credentials in generated transfer artefacts can disclose reusable access. | The transfer port authenticates through a protected mechanism and keeps reusable secrets out of generated files. Acceptance requires evidence that generated transfer artefacts contain none of the configured secret values. |
| SEC-01 | IFCAP label printing | Treating stored text as executable can run unintended operations with the routine's authority. | The label printer port treats stored values as data and dispatches only recognised commands. Acceptance requires evidence that an unrecognised command is refused without execution. |

[data/2-security-findings.csv](data/2-security-findings.csv) records all 13 findings. Findings outside migrated code apply to the paths that encounter them; they do not establish wider exposure across VistA.

| Finding | What it gates and why | Target verdict | Required control |
| --- | --- | --- | --- |
| SEC-06 | Display sessions: the inquiry uses a fixed identity and does not check display authorisation. | Modify | The session boundary requires a verified identity, a valid recorded facility context and display authorisation. It refuses access unless all prerequisites hold and does not trust caller-supplied identities. Acceptance requires a typed refusal without a transcript when the verified identity lacks display authorisation. |
| SEC-11 | Comparison evidence lacks independent authentication. Live mode also relies on recorded start-up inputs without independent checks on their provenance. | Modify | The capture reader verifies captures against an independent trust root (an authoritative source separate from the capture set) before comparison or live use. Acceptance requires evidence that both paths refuse captures without independently established integrity and provenance. Agreement with the capture set's own integrity list is insufficient. |
| SEC-12 | Fixture loading: an incomplete fixture can appear to hold blank values. | Modify | The inquiry checks for all required store roots before starting a session. Acceptance requires a typed store error before any prompt if a required root is missing. The store returns empty values for individual absent nodes when all required roots are present. |
| SEC-13 | Engineering use: the loopback bridge relies on local access controls rather than authentication. | Retain | The bridge binds only to an explicit loopback address and stays out of production traffic. Acceptance requires regression evidence of local-only binding and refusal of non-local host authorities and foreign origins. |

**Controls observed in the reviewed source.** These controls bound the engineering port. They do not establish production security for the common application.

| Control | What the code enforces |
| --- | --- |
| Local socket binding | The bridge binds to an explicit loopback address and reports a failed bind instead of switching ports. |
| Host and target authority | The bridge rejects malformed or non-local host and target authorities. |
| Origin isolation | The bridge refuses foreign origins and grants no cross-origin session preflight. |
| Request body limit | The bridge refuses an oversized body before buffering it. |
| Connection limit | The bridge pauses acceptance at the active connection limit. |
| Shell-free child invocation | The bridge invokes a fixed executable with separate arguments; this does not establish their provenance under SEC-11. |
| Capture consistency | For a recorded corpus run, the reader requires an integrity list covering the run metadata, run summary, recorded transcripts and any supplied baseline. It rejects missing required evidence and unlisted transcripts or run evidence. Every listed file must be present and match the list. A run with no recording evidence is unrecorded; a case with neither a transcript nor an entry for one is also unrecorded. Case inputs need not be listed, but listed inputs must match. These checks establish consistency, not the independent authenticity required by SEC-11. |
| Unsafe Rust prohibition | The crate rejects unsafe blocks at compilation. |
| Read-only store | The inquiry cannot modify loaded records through the store. |
| Transcript output limit | The session refuses a write that would exceed the output limit. The transcript ends at the last completed prompt. |
| Case classification and recording status | The corpus comparison checks case classification and recording status. FR-CLASS-01 defines the comparison rule in Requirements and acceptance, Functional requirements. |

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
| High | Measured in the repository or a recorded run (VERIFIED) |
| Medium | Derived from measured data by a stated method, or stated by the customer (INFERRED). |
| Low | Design intent, extrapolation or a missing input (NOT VERIFIED). |

**Citations**

| Where it is used | What it backs | Citation | Tag |
| --- | --- | --- | --- |
| Security and vulnerability assessment; Assumptions and open questions | Export baseline and differing directive notice counts | the Technical Specification, 1.2.2.2–<wbr>1.2.2.3 | VERIFIED |
| Business rules catalog | Rule definition, rules by routine, port preservation, branch coverage method and brief notes on further IFCAP routines | <code>blueprint/<wbr>understand<wbr>/07-<wbr>business-<wbr>rules-<wbr>catalog<wbr>.md:<wbr>7–9,<wbr>62–74,<wbr>84–169,<wbr>198,<wbr>200–260,<wbr>267–277</code> | VERIFIED |
| Security and vulnerability assessment | Directive-<wbr>notice census, grading basis, finding IDs and bands, credential exposure in a generated file, selected controls and review limits | <code>blueprint/<wbr>understand<wbr>/08-<wbr>security-<wbr>and-<wbr>vulnerability-<wbr>assessment<wbr>.md:<wbr>59–64,<wbr>83–89,<wbr>133,<wbr>157–164,<wbr>166–167,<wbr>169,<wbr>175–179,<wbr>186–201</code> | VERIFIED |
| Current-state business rules | Static caller reach for the enforcing routines | <code>blueprint/<wbr>understand<wbr>/data/<wbr>call-<wbr>edges<wbr>.csv</code>, rows with IFCAP as callee package and a catalogued callee routine | INFERRED |
| How each figure was measured | Row semantics for the call graph and census | <code>blueprint/<wbr>understand<wbr>/data/<wbr>README<wbr>.md:<wbr>14–20</code> | VERIFIED |
| Security and vulnerability assessment | Whole-<wbr>export counts for directive notices and construct matches | <code>blueprint/<wbr>understand<wbr>/data/<wbr>notices<wbr>.csv:<wbr>2–14</code> (N-01 to N-13) | VERIFIED |
| Security and vulnerability assessment | Proposed treatment of migrated-<wbr>code findings | <code>blueprint/<wbr>plan/<wbr>04-<wbr>current-<wbr>to-<wbr>future-<wbr>gap-<wbr>analysis<wbr>.md:<wbr>379–386</code> | NOT VERIFIED |
| Executive summary; Assumptions and open questions | Whole-<wbr>export size, IFCAP package size and registered package count | <code>blueprint/<wbr>tools/<wbr>plan/<wbr>scope<wbr>.csv:<wbr>2–9</code> (S-01, S-02, S-04, S-06, S-07) | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>013: order creation guard; BR-PRCH-<wbr>014 and BR-PRCH-<wbr>015: Using Section conversion and lookup filters; BR-PRCH-<wbr>016: common numbering series key, stem fallback and repeat prompt; BR-PRCH-<wbr>023: lookup status field and blank handling | <code>Packages/<wbr>IFCAP/<wbr>Routines/<wbr>PRCHPAT<wbr>.m:<wbr>7,<wbr>9,<wbr>12–14,<wbr>19–22,<wbr>36–56,<wbr>83</code> | VERIFIED |
| Current-state business rules | BR-PRCF-<wbr>010: file 411 defines `Y` as the primary flag and uses the stored value in `AC`; BR-PRCH-<wbr>015: IFCAP PAT NUMBER file and stored Using Section field | <code>Packages/<wbr>VA FileMan/<wbr>Globals/<wbr>DD<wbr>.zwr:<wbr>488856–488860,<wbr>518223,<wbr>518234,<wbr>518266</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>027: patient ship-to and name conditions; BR-PRCH-<wbr>029: page-<wbr>one heading status field | <code>Packages/<wbr>IFCAP/<wbr>Routines/<wbr>PRCHDP1<wbr>.m:<wbr>10–11,<wbr>15</code> | VERIFIED |
| Current-state business rules | BR-PRCF-<wbr>009: person-<wbr>context guard and diagnostic; BR-PRCF-<wbr>010: `AC` lookup under `1`, confirmations and cleanup under `Y` | <code>Packages/<wbr>IFCAP/<wbr>Routines/<wbr>PRCFSITE<wbr>.m:<wbr>35–39,<wbr>47–54</code> | VERIFIED |
| Current-state business rules | BR-PRCF-<wbr>010: the file 411 export indexes its primary entry under `Y`, not `1` | <code>Packages/<wbr>IFCAP/<wbr>Globals/<wbr>411+<wbr>ADMIN. ACTIVITY SITE PARAMETER<wbr>.zwr:<wbr>290</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>012: queued mail sender selection | <code>Packages/<wbr>IFCAP/<wbr>Routines/<wbr>PRCHRPT<wbr>.m:<wbr>127–130</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>040: type S and full-<wbr>row item columns; BR-PRCH-<wbr>042: order-<wbr>wide description scan and wrap flag | <code>Packages/<wbr>IFCAP/<wbr>Routines/<wbr>PRCHDP2<wbr>.m:<wbr>44–53,<wbr>96–100</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>042: FileMan pipe-<wbr>window handling | `Packages/`<wbr>`VA FileMan/`<wbr>`Routines/`<wbr>`DIWP.m:`<wbr>`8–10` | VERIFIED |
| Executive summary | Inquiry parity record and open acceptance | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>REPORT<wbr>.md:<wbr>2139–2146,<wbr>2685–2698</code> | VERIFIED |
| Executive summary | Recording setup and open process decisions | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>readMe<wbr>ToRun<wbr>.md:<wbr>74–76</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>025: recorded and unexercised substation paths; BR-PRCH-<wbr>042: branches exercised or not ported | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>SPEC<wbr>.md:<wbr>1190–1191,<wbr>1223–1225,<wbr>1529</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>025: Rust halt at facility-<wbr>type lookup; BR-PRCH-<wbr>027: Rust patient ship-to and name conditions; BR-PRCH-<wbr>040: Rust item-<wbr>column handling; BR-PRCH-<wbr>042: Rust match handling | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>src/<wbr>inquiry<wbr>.rs:<wbr>1397–1413,<wbr>1663–1667,<wbr>2295–2299,<wbr>2335–2374,<wbr>2491–2495</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>040: order types for the recorded item displays | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>tests/<wbr>golden/<wbr>ifcap/<wbr>corpus/<wbr>manifest<wbr>.tsv:<wbr>2–3</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>040: recorded ordinary item row | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>tests/<wbr>golden/<wbr>ifcap/<wbr>corpus/<wbr>CP-001/<wbr>transcript<wbr>.txt:<wbr>33–36</code> | VERIFIED |
| Current-state business rules | BR-PRCH-<wbr>040: recorded type S item row | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>tests/<wbr>golden/<wbr>ifcap/<wbr>corpus/<wbr>CP-002/<wbr>transcript<wbr>.txt:<wbr>34–37</code> | VERIFIED |
| Security and vulnerability assessment | Capture checks: required evidence and handling of case inputs | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>src/<wbr>golden<wbr>.rs:<wbr>2145–2169,<wbr>2697–2751</code> | VERIFIED |
| Security and vulnerability assessment | Transcript output limit: write admission and refusal | <code>rust/<wbr>ifcap-<wbr>po-<wbr>inquiry/<wbr>src/<wbr>mumps<wbr>.rs:<wbr>637–661</code> | VERIFIED |
| Future-state business rules | Where the design enforces future rules | Target design, High-level design | NOT VERIFIED |

**How each figure was measured**

- **Rule counts.** The current-state counts group catalogue entries by routine, rule kind and port preservation. The future-state counts group the prescribed rule IDs by class.
- **Rule reach.** The caller counts group committed static references to each enforcing routine. They use canonical package directory identifiers and distinct caller routines within those identifiers.
- **Finding counts.** The register counts each finding ID once by severity and weakness class. A finding's severity is separate from the confidence of its evidence.
- **Census counts.** The census gives one routine count and one line count per pattern over the whole export. N-04 is the complement of N-02 and counts third-line positions without the notice.

**Assumptions and open questions**

- **Rule coverage (Low).** The remaining IFCAP rules, including the full GIP rules, and rules in other packages are not stated in the plan. The sampled lines do not establish allowed status transitions, report template rules, card approvals or file-specific validation.
- **Census scope (Low).** A breakdown by domain and the reach of individual construct matches are not stated in the plan.
- **Directive-notice discrepancy.** The Technical Specification states 5,860 routines with the third-line notice. The export census measures 8,084 for N-02 and controls the assessment.
- **Finding reach (Low).** The reviewed transfer path's entry option, effective access to stored transfer credentials and access paths to item import are not stated in the plan.
- **Deployment and facility evidence (Low).** Production controls and differences beyond the recorded facility context are not stated in the plan. The source review does not assess deployment. Requirements and acceptance, Functional parity matrix, describes the recording boundary.

**VA supply chain stakeholder input, not verified.** These statements carry Medium confidence.

- “Scale: 174 hospitals and about 1,300 clinics run on about 138 VistA instances. Some instances serve several hospitals. Each instance is customized, so front ends and back ends differ.”
- “Hosting: the instances were moved to the VA's AWS cloud as a lift and shift, without standardization.”
- Scope: VistA has about 189 modules. Beyond the health record, VistA covers supply chain, time and attendance, police, postal and fire services.
- “IFCAP flow: a purchase request (form 2237) starts an order. The vendor sends a fulfilment and shipping notice. A discrepancy notice goes back for damaged, short or over deliveries. Over-deliveries must be reconciled because the VA cannot accept gifts.”
- “Data quality: item and vendor descriptions are mostly free text, so the same product is described many ways. Past attempts to normalize the data across instances did not succeed.”
- “Practice: some facilities buy through the system of record, others with purchase cards outside it. Small repeated purchases stay under card limits. Many supply cabinets are counted by hand, without barcode or RFID scanning.”
- “Visibility: inventory is visible only locally, which limits emergency response under the VA's fourth mission.”
- “Patching: each facility applies national patches on its own schedule.”
- “Direction: configure, do not customize. Modernize one functional area at a time, as separate applications connected by defined interfaces.”
- The unverified VA supply chain stakeholder input distinguishes five facility types. “Facility types: joint DoD-VA hospitals, polytrauma hospitals, standard medical centers, community hospitals (about 60) and multi-campus health systems.”
- “Candidate pilot sites: Augusta, with its own warehouse; Huntington, a community hospital supplied from another center's warehouse. Lebanon VA Medical Center in Pennsylvania was named the top performer, and Ann Arbor an innovation hub.”

The customer's module count is not reconciled with the registry's 205 packages. The named sites are examples, not selections.

**Data files**

| File | Contents | Columns |
| --- | --- | --- |
| [data/2-current-business-rules.csv](data/2-current-business-rules.csv) | Current IFCAP rules, port preservation, caller reach and future-rule links. | `rule_id`, `package`, `kind`, `routine`, `label`, `rule`, `preserved_by_port`, `reach_caller_packages`, `changed_by_future_rule` |
| [data/2-security-findings.csv](data/2-security-findings.csv) | Finding severities, weakness classes, affected code, recommended controls and target verdicts. | `id`, `severity`, `cwe`, `weakness`, `package`, `routine`, `in_migrated_code`, `recommended_fix`, `target_verdict` |
