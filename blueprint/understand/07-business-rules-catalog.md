# 07 Business rules catalog (P1-04)

This catalogue records the business rules the IFCAP M source enforces along the path of the one ported option, `PRCH DISPLAY PO` (IEN 1901, action `EN3^PRCHRPT`), and along the print and display entry points of the same routines. Every rule carries a stable `BR-<namespace>-<NNN>` identifier, the `routine.m:line` that enforces it, the values it reads and what it changes, and it is stated as the code applies it rather than as it ought to apply it. Each rule also carries its coverage status, so a reader can see which rules the Rust port reproduces and which its cases never reach.

## Purpose and scope

The unit of account is one rule: one decision the M code makes about which stored record a session can reach, which value a field accepts, what the user is told, or what the code changes. A rule qualifies when the code tests a value, screens a lookup, validates an answer, sets a flag another routine reads, or changes a lock or a stored field on that decision. Fixed text and column positions are formatting details and are recorded here only where they carry a decision — the order prompt, the halt prompt, the status warning and the label that tells a record's type apart.

The population is bounded in two directions. Inward, the catalogue covers the exercised closure of `EN3^PRCHRPT` in full: five routines and `455` lines of M, measured in this run with `wc -l Packages/IFCAP/Routines/PRCHRPT.m Packages/IFCAP/Routines/PRCHPAT.m Packages/IFCAP/Routines/PRCHDP1.m Packages/IFCAP/Routines/PRCHDP2.m Packages/IFCAP/Routines/PRCFSITE.m`. That figure is the closure the source contract exercises, not the static closure `blueprint/understand/data/closures.csv:86` records for option 1901 — `207` routines and `21,534` lines at depth `3`, the breadth-first walk over every reference the grammar finds. Outward, it covers the other entry points of those same routines, because the print and display options call into them and a reader of the code meets those rules beside the ones option 1901 exercises.

It is not a functional specification, which is artifact 04; it is not a dependency map, which is artifact 05; it is not a security assessment, which is artifact 08. It prescribes nothing: a rule states what the code enforces, and a rule that looks wrong to a reader is still recorded as it stands, because the port's obligation is to reproduce present behaviour rather than to improve it.

## Sources read

Every path below was opened in the checkout. "Read directly" means the file was opened and the lines named were read; nothing in this document rests on a file that was listed but not opened.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The five routines of the exercised closure | `Packages/IFCAP/Routines/PRCHRPT.m`, `Packages/IFCAP/Routines/PRCHPAT.m`, `Packages/IFCAP/Routines/PRCHDP1.m`, `Packages/IFCAP/Routines/PRCHDP2.m`, `Packages/IFCAP/Routines/PRCFSITE.m` | read directly: all `455` lines of the five files, and every cited line opened again with `sed -n` before it was written | every rule in sections 3 and 4, and every `routine.m:line` source in this document | VERIFIED |
| Nine further IFCAP routines | `Packages/IFCAP/Routines/PRCPRDIN.m`, `PRCPREME.m`, `PRCPRSSR.m`, `PRCHINQ.m`, `PRCB1B.m`, `PRC0B.m`, `PRCHSTAT.m`, `PRC216P.m`, `PRC229.m` | read directly at the lines cited in section 7 only, not in full | the evidence that the rest of IFCAP carries rules this catalogue does not detail | VERIFIED |
| The file 442 dictionary | `Packages/VA FileMan/Globals/DD.zwr` | read directly at the cited lines: the file header at `Packages/VA FileMan/Globals/DD.zwr:514199`, the index list at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` and its repeat at `Packages/VA FileMan/Globals/DD.zwr:514261-514287`, and the field definitions cited in sections 3 and 5 | the field each rule reads, its subscript and its value set, and the evidence of section 5 | VERIFIED |
| The option register | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly: `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691` for option 1901 and `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` for option 10270 | the two options' types, entry actions and action routines, which decide which rules a session reaches | VERIFIED |
| The option census | `blueprint/understand/data/options.csv` | read directly: the header, all `1,035` data rows, and the rows at `blueprint/understand/data/options.csv:95` and `blueprint/understand/data/options.csv:838` | the options that share the entry point, and the entry action that defines `PRCHDELV` | VERIFIED |
| The option closures | `blueprint/understand/data/closures.csv` | read directly: the header and the rows at `blueprint/understand/data/closures.csv:86` and `blueprint/understand/data/closures.csv:698` | the static closure behind the entry point, linked in section 2 and never recomputed here | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly at the sections and lines cited in section 6, and by heading for the whole file | the exercised closure, the branch inventory, and the coverage status every rule in section 6 repeats | VERIFIED |
| The Rust port | `rust/ifcap-po-inquiry/src/inquiry.rs` | read directly at the cited items: `STUB_CONTEXT` at `rust/ifcap-po-inquiry/src/inquiry.rs:117` and the contract functions and predicates named in section 6 | where a reproduced rule sits in the port | VERIFIED |
| Artifact 05, the dependency maps | `blueprint/understand/05-component-dependency-maps.md` | read directly: the opening block and the two-closure note in its "Purpose and scope" | the distinction between the exercised and the static closure that section 2 restates and links | VERIFIED |
| Artifact 06, the interface catalog | `blueprint/understand/06-api-and-integration-catalog.md` | read directly: the opening block, which assigns business rules to this artifact and reserves interfaces to itself | the boundary this document observes in section 7 | VERIFIED |

## How produced

The reading order follows the closure outward from the option's entry point: `ST^PRCHRPT` and `PO^PRCHRPT` first, then `^PRCFSITE` for the station and user context they depend on, then `EN3^PRCHPAT` for the lookup, then `^PRCHDP1` and `^PRCHDP2` for the two display pages. After the exercised path, the remaining entry points of the same two routines were read for the print, reprint, amendment, receiving and 2237 options that call them, so the catalogue states what these routines enforce and not only what one option exercises.

Three tests separated a business rule from a formatting detail. A rule decides something when the code branches on a stored value, an answer or a flag (a screen, a validation, a conditional state SET, a lock, a loop that depends on a selection); it is recorded. A rule states what a person is told when the text carries a decision the session acts on (the order prompt, the halt prompt, the status warning) — also recorded. Where the code only emits a fixed label, pads a column or formats a number that another rule has already selected, the decision belongs to the rule that chose the value, and the layout is recorded once in the section that reads it rather than as a rule of its own.

Each rule was written from the opened line, with the inputs and outputs taken from the routine's own variables and naked references, and the identifiers were then assigned in catalogue order. Nothing was inferred from a routine name, and no rule rests on a line that was not opened. Where a rule's behaviour outside the line — a value set held in a FileMan template, a status transition table, a patch level not present in this export — could not be established, the row says so and is tagged accordingly rather than described.

## Assumptions

- The rules are those of the `Packages/` tree in this checkout. Each routine's patch level is the one its second line records, for example `PRCHPAT.m` at `46,176` and `PRCHDP2.m` at `38,131,221`. Derivation: the second line of each routine file, which carries its patch level.
- Coverage is taken from the source contract's branch inventory and not re-derived: a rule marked exercised is one the five recorded cases reach, and a rule marked not exercised is one no case reaches.
- A rule's statement quotes what the code enforces. Where a stored value set holds a spelling that differs from its label, the stored spelling is used, as at `Packages/VA FileMan/Globals/DD.zwr:514968`.
- The identity a rule runs under is the fixed session context the source contract records — `DUZ` `.5` and station `500` — and no rule records a credential, a key or an access code value: where a rule concerns an identity, it records the field's location and type only.
- Rules that write a global are catalogued as rules of the M code. This catalogue records them and writes nothing.
- A `routine.m:line` citation names the line that decides the rule; a range names the block the rule governs.

## Open questions

- The `APCD` cross-reference that option 10270's lookup selects is absent from this dictionary, so the delivery-order variant's candidate set cannot be established from this tree. The absence is verified in section 5 and blocks no rule of option 1901, none of which reads that index.
- Whether the patch level the routines were written against carried an `APCD` index that this dictionary export does not hold is not established: the export is the only dictionary in the checkout and the patch history is not in it. This is `NOT VERIFIED` and would need the patch's own data dictionary.
- Whether `PRCHDELV` is ever defined outside the option that sets it — an option entry action, a menu, or another routine — was not established: a search of `Packages/IFCAP/Routines/` found the variable at `Packages/IFCAP/Routines/PRCHPAT.m:80` and in the option record, and the rest of the export was not searched. This is `NOT VERIFIED`.
- Rules of the rest of IFCAP, whose routines are `1,640` and whose lines of M are `118,645` (measured in this run with `ls Packages/IFCAP/Routines/*.m | wc -l` and `cat Packages/IFCAP/Routines/*.m | wc -l`), are outside this catalogue. Section 7 names the kinds and says what was not read; it does not estimate what they contain.

## 1. The ID scheme

A rule's identifier is `BR-<NAMESPACE>-<NNN>`. `NAMESPACE` is the prefix of the routine name that owns the rule, so rules of `PRCHRPT.m`, `PRCHPAT.m`, `PRCHDP1.m` and `PRCHDP2.m` are in the `PRCH` namespace and rules of `PRCFSITE.m` are in the `PRCF` namespace. The prefixes that later rules take when the rest of IFCAP is catalogued are `PRCP`, `PRCS`, `PRCO`, `PRCB`, `PRCU`, `PRCE`, `PRCV` and `PRX`, one per routine-name family in `Packages/IFCAP/Routines/`.

`NNN` is a zero-padded three-digit sequence assigned in the order the rules appear in this catalogue, running from one per namespace. The identifiers are stable because later artifacts cite them: plan artifact 06's functional parity matrix links each of its rows to a `BR-*` identifier and plan artifact 07's traceability matrix resolves those identifiers to requirements and tests, so an identifier that moved would break both. A later run may append an identifier for a rule this catalogue does not hold; a later run does not renumber, reuse or re-scope an existing one, and a rule whose statement changes is recorded as a new identifier with the old one marked superseded rather than rewritten. The count per namespace is in section 2, and it is the count of rows in sections 3 and 4, not an estimate.

## 2. What the catalogue holds

| Namespace | Owning routines | Rules | Identifiers | Tag |
|---|---|---|---|---|
| `PRCH` | `Packages/IFCAP/Routines/PRCHRPT.m`, `PRCHPAT.m`, `PRCHDP1.m`, `PRCHDP2.m` | 42 | `BR-PRCH-001` to `BR-PRCH-042` | VERIFIED |
| `PRCF` | `Packages/IFCAP/Routines/PRCFSITE.m` | 10 | `BR-PRCF-001` to `BR-PRCF-010` | VERIFIED |
| Total | five routines, `455` lines of M | 52 | two ranges, no gaps | VERIFIED |

| Routine | Sections of the routine carrying rules | Rules | Identifiers | Tag |
|---|---|---|---|---|
| `PRCHRPT.m`, `139` lines | `ST`, `EN0`, `EN1`, `EN2`, `EN3`, `EN30`, `PO`, `ZTSK` | 12 | `BR-PRCH-001` to `BR-PRCH-012` | VERIFIED |
| `PRCHPAT.m`, `88` lines | `EN`, `ENPO`, `EN2`, `ENPO1`, `NUM`, `Z`, `EN3` | 11 | `BR-PRCH-013` to `BR-PRCH-023` | VERIFIED |
| `PRCHDP1.m`, `72` lines | the unlabeled page-one entry, `FOB`, `TY` | 10 | `BR-PRCH-024` to `BR-PRCH-033` | VERIFIED |
| `PRCHDP2.m`, `102` lines | the unlabeled item-page entry, `HDR`, `ITEM`, `PIPECK` | 9 | `BR-PRCH-034` to `BR-PRCH-042` | VERIFIED |
| `PRCFSITE.m`, `54` lines | `DIVFY`, `SI`, `QTR`, `SE1`, `DUZ`, `PRIMARY` | 10 | `BR-PRCF-001` to `BR-PRCF-010` | VERIFIED |

The two closures behind those rows are different measurements and are not in competition. The exercised closure is the five routines above and `455` lines: the routines the source contract's call tree walks, cited routine by routine in `rust/ifcap-po-inquiry/SPEC.md:74`. The static closure is `blueprint/understand/data/closures.csv:86`: `207` routines and `21,534` lines at depth `3`, because the walk follows every routine-level reference the extractor's grammar finds, exercised or not. The rules below belong to the first closure only.

## 3. Rules of the `PRCH` namespace

The four routines of the namespace divide by page and by entry point. `PRCHRPT.m` holds the option entries and the two prompts that start a session; `PRCHPAT.m` holds the new-order entry and the order lookup every display option shares; `PRCHDP1.m` writes page one of an order; `PRCHDP2.m` writes the item page and decides when to page. The tables below follow that order, and the identifiers run in it.

### 3.1 `PRCHRPT.m` — the option entries and the lookup's preconditions

| ID | Statement | Source | Inputs | Outputs | Kind | Tag |
|---|---|---|---|---|---|---|
| BR-PRCH-001 | The option entry `ST` sets the `^PRCFSITE` request string to `SP`, so the site routine is asked for station and print context and writes no fiscal-year or quarter prompt. | `PRCHRPT.m:5` | none (a literal) | `PRCF("X")` | state | VERIFIED |
| BR-PRCH-002 | The order lookup offers only orders whose method of processing is below 10 or equal to 25. | `PRCHRPT.m:9` | `^PRC(442,ien,0)` piece 2 — 442,.02 METHOD OF PROCESSING at `Packages/VA FileMan/Globals/DD.zwr:514331` | `PRCHP("S")`, the screen the lookup executes | lookup screen | VERIFIED |
| BR-PRCH-003 | When `PRCHPC` is defined the lookup offers only orders whose method of processing is 25, replacing the default screen. | `PRCHRPT.m:10` | `PRCHPC` | `PRCHP("S")` | lookup screen | VERIFIED |
| BR-PRCH-004 | When `PRCHDELV` is defined the lookup offers only orders whose node 23 piece 11 is `D`, replacing the default screen. | `PRCHRPT.m:11` | `PRCHDELV`; `^PRC(442,ien,23)` piece 11 — 442,48 TYPE OF ORDER at `Packages/VA FileMan/Globals/DD.zwr:514968` | `PRCHP("S")` | lookup screen | VERIFIED |
| BR-PRCH-005 | The order prompt is the literal `P.O./REQ.NO.: `, held in `PRCHP("A")` and passed to the lookup as `DIC("A")`. | `PRCHRPT.m:12` | none (a literal) | `PRCHP("A")` | formatting | VERIFIED |
| BR-PRCH-006 | A selected order whose method of processing is 8 sets `PRCHNRQ`, which makes page one label the record a requisition. | `PRCHRPT.m:14` | `PRCHPO`; `^PRC(442,PRCHPO,0)` piece 2 | `PRCHNRQ` | state | VERIFIED |
| BR-PRCH-007 | The reprint entry `EN0` refuses an order whose supply status order is below 10 unless `PRCHPC` is defined, writing a bell, ` ??  Incorrect Status for this option` and returning to its own order prompt. | `PRCHRPT.m:23` | `X`; `PRCHPC` | transcript text; no display | validation | VERIFIED |
| BR-PRCH-008 | The fiscal-year reprint `EN1` asks for confirmation before reprinting an order whose supply status order is not 10, 28 or 33, and abandons the attempt unless the answer is yes. | `PRCHRPT.m:55` | `X`; the yes-or-no answer `%` | the confirmation prompt; the return to `EN10` | validation | VERIFIED |
| BR-PRCH-009 | The amendment reprint `EN2` accepts only an amendment number that exists at `^PRC(442,D0,6,"B",X)`, and answers a `?` with the numbers that do exist. | `PRCHRPT.m:63` | the answer `X`; node 6 index `B` | `D1`; the number list, or the re-prompt | validation | VERIFIED |
| BR-PRCH-010 | A selected order whose supply status order is below 10 is announced with a bell and ` >>> Status makes this record non-specifiable here.`, after which the display runs in full. | `PRCHRPT.m:73` | `X` | transcript text; the display | validation | VERIFIED |
| BR-PRCH-011 | After a display the routine kills its own locals and returns to the order prompt, so one session serves any number of orders. | `PRCHRPT.m:75` | `PRCHPO` | `D0`; the next iteration of the prompt | control flow | VERIFIED |
| BR-PRCH-012 | A queued task that runs with no signed-on user takes `DUZ` `.5` as its user, the POSTMASTER entry, before it prints. | `PRCHRPT.m:129` | `DUZ`, `XMDUZ` | `XMDUZ` | authorisation/keys | VERIFIED |

Two facts about BR-PRCH-012 and the identity it names. The user is a field value — the POSTMASTER entry of the NEW PERSON file, held at `DUZ` — and the rule records its location and type only, with no credential, key or access code in this document. The port's side of the same fact is the fixed context at `rust/ifcap-po-inquiry/src/inquiry.rs:117`, where `DUZ` is the literal `.5`.

### 3.2 `PRCHPAT.m` — creating an order and the order lookup

| ID | Statement | Source | Inputs | Outputs | Kind | Tag |
|---|---|---|---|---|---|---|
| BR-PRCH-013 | Creating a new order proceeds only when a station is defined, a user is signed on, the caller supplies an order type, and that type exists in the method-of-processing file; without any of the four the entry quits silently. | `PRCHPAT.m:7` | `PRC("SITE")`, `DUZ`, `PRCHP("T")`, `^PRCD(442.5,+PRCHP("T"),0)` | none; the quit | validation | VERIFIED |
| BR-PRCH-014 | The caller's supply status is forced to a number, so only a numeric status narrows the new-order search. | `PRCHPAT.m:9` | `PRCHP("S")` | `PRCHP("S")` | validation | VERIFIED |
| BR-PRCH-015 | The new-order lookup offers only cost centres that belong to the station and whose supply status piece equals the caller's status. | `PRCHPAT.m:13` | `^PRC(442.6,ien,0)` pieces 1 and 5; `PRC("SITE")`; `PRCHP("S")` | `DIC("S")` | lookup screen | VERIFIED |
| BR-PRCH-016 | A six-character alphanumeric answer is accepted as a common numbering series only when the series, or its two-character stem, exists in the numbering-series file; otherwise ` Not a valid Common Numbering Series.` is written and the prompt repeats. | `PRCHPAT.m:21` | the answer `X`; the `C` index of `^PRC(442.6,` | `ERR`; transcript text | validation | VERIFIED |
| BR-PRCH-017 | The composed order number `station-series` is refused when the `B` index already holds it, writing ` already exist !`. | `PRCHPAT.m:22` | `PRC("SITE")`, `X`, `^PRC(442,"B",X)` | transcript text; the re-prompt | validation | VERIFIED |
| BR-PRCH-018 | A new order records its method of processing in node 0 piece 2 and the creating user with the creation moment in node 12 pieces 4 and 5, and files the order under the method in the `F` index. | `PRCHPAT.m:25` | `PRCHP("T")`, `DUZ`, the `%DT` result in `Y` | `^PRC(442,PRCHPO,0)` piece 2; `^PRC(442,PRCHPO,12)` pieces 4-5; `^PRC(442,"F",PRCHP("T"),DA)` | state | VERIFIED |
| BR-PRCH-019 | The next-number counter of a common numbering series is locked for `DILOCKTM` seconds, three by default, and a caller who cannot take the lock is told the series is being edited and returned to the prompt. | `PRCHPAT.m:29` | `DILOCKTM`; `^PRC(442.6,+Y,0)` | the lock; `X`, `Z`, `L`; transcript text | control flow | VERIFIED |
| BR-PRCH-020 | The counter is advanced only up to the series' upper bound; past it the lock is released and `UPPER BOUND HAS BEEN EXCEEDED FOR COMMON NUMBERING SERIES ` is written with the series name. | `PRCHPAT.m:31` | `^PRC(442.6,+Y,0)` pieces 2, 3 and 4 | the lock released; transcript text; the counter unchanged | validation | VERIFIED |
| BR-PRCH-021 | The order lookup's index is `APCS` when `PRCHPC` is 1, `APCP` when it is 2, `APCD` when `PRCHDELV` is defined, and `C` otherwise, tested in that order. | `PRCHPAT.m:80` | `PRCHPC`, `PRCHDELV` | `D`, the index the lookup starts at | lookup screen | VERIFIED |
| BR-PRCH-022 | The lookup offers only orders whose station part, piece 1 of `.01`, equals `PRC("SITE")`, with any further screen the caller passes appended to that test. | `PRCHPAT.m:81` | `PRC("SITE")`, `PRCHP("S")`, `PRCHP("S2")` | `DIC("S")`, `DIC("A")` | lookup screen | VERIFIED |
| BR-PRCH-023 | A selection sets the selected IEN in both `PRCHPO` and `DA` and sets `X` to the name of the order's supply status, with a status order of `0` replaced by the empty string. | `PRCHPAT.m:83` | `^PRC(442,DA,7)`; `^PRCD(442.3,status,0)` piece 2 | `PRCHPO`, `DA`, `X` | state | VERIFIED |

BR-PRCH-021 is the rule the delivery-order option turns on, and the dictionary settles only half of it. The index it names when `PRCHDELV` is defined, `APCD`, is absent from the file-442 cross-reference list at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` and from its repeat at `Packages/VA FileMan/Globals/DD.zwr:514261-514287`, so the candidate set that variant would search cannot be established from this tree; section 5 records the commands and their results and tags the absence `VERIFIED`. The screen that variant applies, BR-PRCH-004, reads a field the dictionary does hold — 442,48 TYPE OF ORDER at node 23 piece 11, `Packages/VA FileMan/Globals/DD.zwr:514968` — so the screen is established and the index is not.


### 3.3 `PRCHDP1.m` — page one of an order

| ID | Statement | Source | Inputs | Outputs | Kind | Tag |
|---|---|---|---|---|---|---|
| BR-PRCH-024 | The station a display is printed for is the part of the order number before its hyphen. | `PRCHDP1.m:6` | `^PRC(442,D0,0)` piece 1 | `PRCHDSIT` | state | VERIFIED |
| BR-PRCH-025 | The facility whose site parameters supply the ship-to and address rows is 442,31 SUBSTATION at node 23 piece 7 when that field is set, and the order number's station part otherwise. | `PRCHDP1.m:7` | `^PRC(442,D0,23)` piece 7 — 442,31 SUBSTATION at `Packages/VA FileMan/Globals/DD.zwr:514881`; `^PRC(442,D0,0)` piece 1 | `PRCHSIT1` | state | VERIFIED |
| BR-PRCH-026 | The ship-to address is the site's receiving location of that number unless the order's method of processing is 4 or 442 field 5.3 names a direct-delivery patient. | `PRCHDP1.m:10` | `^PRC(442,D0,0)` piece 2; `^PRC(442,D0,1)` piece 12; `^PRC(411,PRCHSIT1,1,shipto,0)` | `PRCHDSHP`; `PRCHDS` | control flow | VERIFIED |
| BR-PRCH-027 | A direct-delivery order takes its ship-to address from the patient address of file 440.2, with the address's first piece replaced by the first 21 characters of the patient name. | `PRCHDP1.m:11` | `^PRC(442,D0,1)` piece 12; `^PRC(440.2,patient,0)`; `^DPT(patient,0)` piece 1 | `PRCHDSHP`; `PRCHDS` | state | VERIFIED |
| BR-PRCH-028 | The record's heading follows 442,48 TYPE OF ORDER: `P` and `S` are shown as `PC ORDER: `, `D` as `DELIVER ORDER: `, a requisition flag as `REQUISITION: `, and anything else as `PURCHASE ORDER: `. | `PRCHDP1.m:14` | `^PRC(442,D0,23)` piece 11; `PRCHNRQ` | the heading label | formatting | VERIFIED |
| BR-PRCH-029 | The status name beside the heading is cut to its first 34 characters, and is printed only when the order's status entry is above zero. | `PRCHDP1.m:15` | `^PRC(442,D0,7)` piece 1; `^PRCD(442.3,status,0)` piece 1 | the status name | formatting | VERIFIED |
| BR-PRCH-030 | A vendor whose name is `SIMPLIFIED` is shown under the free-text vendor name in 442 field 64 when that field is set. | `PRCHDP1.m:19` | `^PRC(440,vendor,0)` piece 1; `^PRC(442,D0,24)` piece 2 — 442,64 at `Packages/VA FileMan/Globals/DD.zwr:515068` | `PRCHDV1` | formatting | VERIFIED |
| BR-PRCH-031 | The EDI block is written only for a vendor marked as an EDI vendor when 442 field 116 is not `n`, and names the emergency order type when one is recorded, marking the order ` DO NOT MAIL`. | `PRCHDP1.m:32` | `^PRC(440,vendor,3)` piece 2 — 440,.2 EDI VENDOR? at `Packages/VA FileMan/Globals/DD.zwr:510094`; `^PRC(442,D0,12)` pieces 14 and 16; `^PRC(443.4,type,0)` | `V(8)`; `PRCHEDIT` | control flow | VERIFIED |
| BR-PRCH-032 | The prosthetics block is written only when 442 field 65 INTERFACE PACKAGE PREFIX is `RMPR`, from the delivery address and attention line held against the order number in file 664. | `PRCHDP1.m:45` | `^PRC(442,D0,24)` piece 3 — 442,65 at `Packages/VA FileMan/Globals/DD.zwr:515073`; `^RMPR(664,"G",…)`; `^RMPR(664,n,3)` | transcript lines | control flow | VERIFIED |
| BR-PRCH-033 | The name beside the order's type row is labelled `BUYER` when node 23 piece 11 carries a value and `AGENT` when it does not. | `PRCHDP1.m:57` | `^PRC(442,D0,23)` piece 11 | the label and the agent's name | formatting | VERIFIED |

Two notes on these rows. BR-PRCH-026 and BR-PRCH-027 are one decision with two arms, and the routine's own order decides which arm applies: the method-of-processing test and the empty-field-5.3 test are both made before the ship-to address is read, so an order carrying a patient never falls through to the receiving location. BR-PRCH-032 reads through `^RMPR`, a global outside the IFCAP namespace, and the rule is recorded as the code applies it: the block appears when the interface prefix says the order came from the prosthetics package, whether or not that package is present in the export.

### 3.4 `PRCHDP2.m` — the item page, paging and the pipe check

| ID | Statement | Source | Inputs | Outputs | Kind | Tag |
|---|---|---|---|---|---|---|
| BR-PRCH-034 | An answer containing `^` at the halt prompt abandons the remainder of the display and passes to the delivery and receipt stage. | `PRCHDP2.m:10` | the answer `X` | `PRCHDQ`; the jump to `ASK2` | validation | VERIFIED |
| BR-PRCH-035 | The number printed against an item is piece 1 of the item's zero node, the line-item number, and not the item's IEN. | `PRCHDP2.m:11` | `^PRC(442,D0,2,n,0)` piece 1 — 442.01,.01 LINE ITEM NUMBER at `Packages/VA FileMan/Globals/DD.zwr:515986` | the item number column | formatting | VERIFIED |
| BR-PRCH-036 | The estimated shipping and handling line is written only when the order's field 13 is above zero. | `PRCHDP2.m:13` | `^PRC(442,D0,0)` piece 13 — 442,13 at `Packages/VA FileMan/Globals/DD.zwr:514683` | transcript line and amount | formatting | VERIFIED |
| BR-PRCH-037 | Administrative certifications are printed only when the order holds a node 15, and the word-processing scratch globals are killed once they have been printed. | `PRCHDP2.m:14` | `^PRC(442,D0,15,…)`; `^PRC(442.7,entry,1,…)` | transcript lines; `^UTILITY` and `^TMP` scratch | control flow | VERIFIED |
| BR-PRCH-038 | A 2237 reference number is printed only for the entries that exist in the 2237 file, so an order holding a reference the file does not contain prints nothing for it. | `PRCHDP2.m:22` | `^PRC(442,D0,13,prchi)`; `^PRCS(410,prchi,0)` piece 1 | transcript line | validation | VERIFIED |
| BR-PRCH-039 | When five more lines would pass the page length, the item page asks `ENTER '^' TO HALT: ` and reprints its column header before continuing. | `PRCHDP2.m:31` | `$Y`; `IOSL` | the halt prompt; `PRCHDQ`; the header | control flow | VERIFIED |
| BR-PRCH-040 | For an order whose node 23 piece 11 is `S` the item number, quantity, unit and cost columns are suppressed and only the description is printed; every other type prints the full row. | `PRCHDP2.m:45` | `^PRC(442,D0,23)` piece 11 | `PURCTYPE`; which item columns are written | formatting | VERIFIED |
| BR-PRCH-041 | The FMS line number is printed only for an item whose subaccount has a node 22 entry and whose order holds no value at node 23 piece 8. | `PRCHDP2.m:63` | `^PRC(442,D0,22,"B",subaccount,0)`; `^PRC(442,D0,22,line,0)` piece 3; `^PRC(442,D0,23)` piece 8 — 442,46 at `Packages/VA FileMan/Globals/DD.zwr:514943` | the FMS line column | formatting | VERIFIED |
| BR-PRCH-042 | A description line holding the pipe character followed by ` IN ` sets a flag that changes the word-wrap field separator for the whole item, so one such line changes how every description line of that item is wrapped. | `PRCHDP2.m:100` | every description line of every item, `^PRC(442,D0,2,n,1,k,0)` | `PURPIPE`; `DIWF` | validation | VERIFIED |

BR-PRCH-039 is the only rule in the display that depends on the page length rather than on stored data, and it is the one the source contract fixes by the session context: `IOSL` is `60` in the recorded context, so the paging decision is reproducible from a fixed number rather than from a device. BR-PRCH-042 reads every description of every item before the first item is printed, which makes it the earliest decision on the item page: the pipe check at `PRCHDP2.m:96` runs before the first description is wrapped, so an item's own text cannot change the wrap of the item printed before it.


## 4. Rules of the `PRCF` namespace

`PRCFSITE.m` establishes the context every IFCAP option runs in: which station the session is in, which user it is, which fiscal year and quarter are current, and whether the site parameters exist at all. Option 1901 enters it once, from `ST`, with the request string `SP`; the rules below are those the routine applies on that path and on the paths of the other flags it serves.

| ID | Statement | Source | Inputs | Outputs | Kind | Tag |
|---|---|---|---|---|---|---|
| BR-PRCF-001 | The site context is built only for a signed-on user: a `DUZ` that is not a positive number leaves `%` at zero and the routine quits without a station. | `PRCFSITE.m:5` | `DUZ` | `%`; the quit | authorisation/keys | VERIFIED |
| BR-PRCF-002 | With no site parameter header the routine writes `SITE PARAMETERS HAVE NOT YET BEEN ESTABLISHED, NO FURTHER PROCESSING CAN OCCUR` and quits. | `PRCFSITE.m:8` | `^PRC(411,0)` | transcript text; the quit | validation | VERIFIED |
| BR-PRCF-003 | A site parameter header whose entry count is below one writes `NO ENTRIES FOUND IN SITE PARAMETER FILE` and quits. | `PRCFSITE.m:9` | `^PRC(411,0)` piece 4 | transcript text; the quit | validation | VERIFIED |
| BR-PRCF-004 | The default station is the station flagged primary in the `AC` index of file 411, and the lowest station IEN when no station is flagged. | `PRCFSITE.m:14` | `^PRC(411,"AC","Y",0)`; `^PRC(411,0)` | `PRC("SITE")` | state | VERIFIED |
| BR-PRCF-005 | The fiscal year and quarter are derived from today's date, the months of October to December belonging to the next fiscal year's first quarter. | `PRCFSITE.m:15` | the `^%DT` result in `Y` | `PRC("FY")`, `PRC("QTR")` | state | VERIFIED |
| BR-PRCF-006 | The station prompt offers only entries whose IEN is below `1000000` (derivation: the screen literal at the citation on this row), so a substation with a larger number is not selectable as a station. | `PRCFSITE.m:18` | `Y` of the file 411 lookup | `DIC("S")` | lookup screen | VERIFIED |
| BR-PRCF-007 | A fiscal quarter answer is accepted only when it is one of `1` to `4`; anything else writes `Enter a number between 1 and 4 ONLY.` and repeats the prompt. | `PRCFSITE.m:24` | the answer `X` | `PRC("QTR")`, or transcript text and the re-prompt | validation | VERIFIED |
| BR-PRCF-008 | The station's parameter record is copied into `PRC("PARAM")` once the station is chosen, and that copy is the value the print entries test before they run. | `PRCFSITE.m:26` | `^PRC(411,PRC("SITE"),0)` | `PRC("PARAM")` | state | VERIFIED |
| BR-PRCF-009 | A user with no entry in the NEW PERSON file is refused with `YOU ARE NOT IN THE 'NEW PERSON' FILE.  CONTACT YOUR SITE MANAGER`. | `PRCFSITE.m:36` | `DUZ`, `^VA(200,+DUZ,0)` | transcript text; `%`; the quit | authorisation/keys | VERIFIED |
| BR-PRCF-010 | The input transform for PRIMARY STATION asks first whether to replace the station already flagged primary and then whether to make this station primary, and clears the previous flag before setting the new one. | `PRCFSITE.m:50` | `^PRC(411,"AC",1,0)`; `^PRC(411,DA,0)` piece 9; both answers | the two confirmations; `X`; the cleared and set flags | validation | VERIFIED |

Three notes. BR-PRCF-001 and BR-PRCF-009 are one identity rule with two failure points, separated because they fail at different moments: the first before any station is chosen, the second after the station is accepted and while the user's name is being defaulted. BR-PRCF-008 is the hinge between this namespace and section 3.1's BR-PRCH-007: the print entries refuse to run without `PRC("PARAM")`, and only this rule sets it. BR-PRCF-010 writes the site parameter file, which makes it the one rule in this catalogue that changes stored business data; it is entered from the PRIMARY STATION field's input transform, not from any display path.

## 5. Which screen, which index, and in what order

Four decisions stand between an answer at the order prompt and the order it selects. They are decided in a fixed order, and the order is what makes them one rule chain rather than four independent rules.

**The screen is one variable, overwritten in source order.** BR-PRCH-002 sets the default screen at `PRCHRPT.m:9`; BR-PRCH-003 and BR-PRCH-004 each replace it at `PRCHRPT.m:10` and `PRCHRPT.m:11`. All three write the same local, `PRCHP("S")`, so the last SET that fires is the screen FileMan executes: an option that defined both `PRCHPC` and `PRCHDELV` would search on the delivery-order screen. The options that define them are in the option register: `16` option nodes carry a `S PRCHPC` or `K PRCHPC` action and `8` carry one for `PRCHDELV`, counted in this run over the register's node values. Option 1901's own entry action is empty at `Packages/Kernel/Globals/19+OPTION.zwr:14690`; option 10270 sets `PRCHDELV` in its entry action at `Packages/Kernel/Globals/19+OPTION.zwr:81152` and clears it at `Packages/Kernel/Globals/19+OPTION.zwr:81151`. On the ported option neither variable is defined, so the default screen applies.

**The index is chosen from the same two variables, in its own order.** BR-PRCH-021 tests `PRCHPC` equal to 1, then equal to 2, then `PRCHDELV`, then falls back to `C`. The screen and the index are decided separately even though they share their inputs: the screen decides which candidates pass, the index decides where the candidates are found, and a variant that changes one without the other searches a different set of records than it screens.

**The screen runs before the status message.** FileMan applies `DIC("S")` to each candidate inside the search (BR-PRCH-022, passed at `PRCHPAT.m:83`), and only a selected order reaches the `X<10` test that BR-PRCH-010 describes at `PRCHRPT.m:73`. An order failing the screen is therefore never announced and never displayed: it is not a candidate, so the status warning cannot fire for it. Read the other way, the warning covers an order that passed the station and method-of-processing screen and was selected while its supply status order was below 10.

**The dictionary settles the screen and not the index.** The commands below were run in this checkout; each states its own result.

| Check | Command | Result | Tag |
|---|---|---|---|
| The variant's index in the file-442 dictionary | `grep '^\^DD(442,' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD'` | `0` | VERIFIED |
| The variant's index, and its two sibling indexes, in the file-442 cross-reference list | `grep '^\^DD(442,0,"IX"' "Packages/VA FileMan/Globals/DD.zwr" \| grep -c 'APCD\|APCS\|APCP'` | `0` over the whole list at `Packages/VA FileMan/Globals/DD.zwr:514205-514231` and `0` over its repeat at `Packages/VA FileMan/Globals/DD.zwr:514261-514287` | VERIFIED |
| The variant's index in the new-style index export | `grep -c 'APCD' "Packages/VA FileMan/Globals/0.11+INDEX.zwr"` | `0` | VERIFIED |
| The variant's index in the file-442 data export | `grep -c 'APCD' "Packages/IFCAP/Globals/442+PROCUREMENT & ACCOUNTING TRANSACTIONS.zwr"` | `0` of the export's `5` lines | VERIFIED |
| Where the name occurs at all in IFCAP | `grep -rl 'APCD' Packages/IFCAP` | `Packages/IFCAP/Routines/PRCHPAT.m`, the line of BR-PRCH-021 and nowhere else | VERIFIED |
| The field the variant's screen reads | `grep '^\^DD(442,23' "Packages/VA FileMan/Globals/DD.zwr"` | `^DD(442,23,0)` at `Packages/VA FileMan/Globals/DD.zwr:514835` is `LAST DIGIT OF FISCAL YEAR`, type `CJ1`, a computed single-value field; the pieces of node 23 belong to other fields — piece 7 to 442,31 at `Packages/VA FileMan/Globals/DD.zwr:514881`, piece 8 to 442,46 at `Packages/VA FileMan/Globals/DD.zwr:514943`, piece 11 to 442,48 at `Packages/VA FileMan/Globals/DD.zwr:514968` | VERIFIED |

The two halves of that reading are worth stating separately, because they differ. Field 23 itself is a computed single-value field, so field 23 carries no piece 11 and the screen cannot be reading it; the piece the screen reads belongs to a field that does exist, 442,48 TYPE OF ORDER, whose stored value set is `D:DELIVERY ORDER;P:DETAILED PURCHASE CARD ORDER;S:SIMPLIFED PURCHASE CARD ORDER;` as the dictionary spells it. So BR-PRCH-004 is established from this tree. What is not established is the index BR-PRCH-021 selects for that variant: no `APCD` cross-reference exists in the file-442 dictionary, in the new-style index export, or in the export of the file's own data, so the set of records the variant would search is not derivable from this tree, and a port of it would have to invent the index. Every rule in sections 3 and 4 is independent of that index: none of them reads it, and the option this catalogue's coverage rests on never selects it.

## 6. Rules the port already reproduces

The port's coverage is per branch, not per rule, and the source contract records it: of the `108` branches in its inventory, `47` are exercised and implemented and `61` are not exercised and not implemented, with two of those unreachable inside the group (`rust/ifcap-po-inquiry/SPEC.md:1125`). A rule whose branch is exercised is reproduced by the function named below; a rule whose branch no case reaches is listed in the second table with that marking and no function, because the port ends a session at such a branch rather than implementing it (section "Unexercised branches", `rust/ifcap-po-inquiry/SPEC.md:1119`). The sections cited are the ones present in the contract today.

| ID | Reproduced at | `SPEC.md` section and line | Branch, and its coverage | Tag |
|---|---|---|---|---|
| BR-PRCH-001 | `st_prchrpt` at `rust/ifcap-po-inquiry/src/inquiry.rs:547` | "Contracts", PO-02 at `rust/ifcap-po-inquiry/SPEC.md:291` | PO-02.b1, exercised by GC-01 to GC-05 | VERIFIED |
| BR-PRCH-002 | `po_prchrpt` at `rust/ifcap-po-inquiry/src/inquiry.rs:686`, through `screen_passes` at `rust/ifcap-po-inquiry/src/inquiry.rs:1078` | "Contracts", PO-07 at `rust/ifcap-po-inquiry/SPEC.md:363`; "Flagged hard-MUMPS features" at `rust/ifcap-po-inquiry/SPEC.md:1103` | PO-07.b1, exercised by GC-01 to GC-05, and applied to every candidate by PO-09.b8 | VERIFIED |
| BR-PRCH-005 | `po_prchrpt` at `rust/ifcap-po-inquiry/src/inquiry.rs:686` | "Contracts", PO-07 at `rust/ifcap-po-inquiry/SPEC.md:363` | PO-07.b1, exercised by GC-01 to GC-05 | VERIFIED |
| BR-PRCH-006 | `po_prchrpt` at `rust/ifcap-po-inquiry/src/inquiry.rs:686` | "Contracts", PO-07 at `rust/ifcap-po-inquiry/SPEC.md:363` | PO-07.b1, exercised by GC-01 to GC-05 | VERIFIED |
| BR-PRCH-010 | `en30_prchrpt` at `rust/ifcap-po-inquiry/src/inquiry.rs:665` | "Contracts", PO-06 at `rust/ifcap-po-inquiry/SPEC.md:347` | PO-06.b2, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-011 | `en30_prchrpt` at `rust/ifcap-po-inquiry/src/inquiry.rs:665` | "Contracts", PO-06 at `rust/ifcap-po-inquiry/SPEC.md:347` | PO-06.b2, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-021 | `en3_prchpat` at `rust/ifcap-po-inquiry/src/inquiry.rs:705` | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378` | PO-08.b2, exercised by GC-01 to GC-05 through the `C` arm; the `APCS`, `APCP` and `APCD` arms are not exercised, because neither variable that selects them is defined on the recorded path | VERIFIED |
| BR-PRCH-022 | `en3_prchpat` at `rust/ifcap-po-inquiry/src/inquiry.rs:705`, through `screen_passes` at `rust/ifcap-po-inquiry/src/inquiry.rs:1078` | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378` and PO-09 at `rust/ifcap-po-inquiry/SPEC.md:394` | PO-08.b2, exercised by GC-01 to GC-05 | VERIFIED |
| BR-PRCH-023 | `en3_prchpat` at `rust/ifcap-po-inquiry/src/inquiry.rs:705` | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378` | PO-08.b3, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-024 | `prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1362` | "Contracts", PO-10 at `rust/ifcap-po-inquiry/SPEC.md:410` | PO-10.b4, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-025 | `prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1362` | "Contracts", PO-10 at `rust/ifcap-po-inquiry/SPEC.md:410` | PO-10.b4, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-026 | `prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1362` | "Contracts", PO-10 at `rust/ifcap-po-inquiry/SPEC.md:410` | PO-10.b4, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-027 | `prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1362` | "Contracts", PO-10 at `rust/ifcap-po-inquiry/SPEC.md:410` | PO-10.b4, exercised by GC-01, GC-02 and GC-05; which arm a given order takes is decided by its own field 5.3 and method of processing | VERIFIED |
| BR-PRCH-028 | `prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1362` | "Contracts", PO-10 at `rust/ifcap-po-inquiry/SPEC.md:410` | PO-10.b4, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-029 | `prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1362` | "Contracts", PO-10 at `rust/ifcap-po-inquiry/SPEC.md:410` | PO-10.b4, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-030 | `prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1362` | "Contracts", PO-10 at `rust/ifcap-po-inquiry/SPEC.md:410` | PO-10.b4, exercised by GC-01, GC-02 and GC-05; the substitution arm fires only for a vendor whose stored name is `SIMPLIFIED` | VERIFIED |
| BR-PRCH-033 | `fob_prchdp1` at `rust/ifcap-po-inquiry/src/inquiry.rs:1724` | "Contracts", PO-13 at `rust/ifcap-po-inquiry/SPEC.md:462` | PO-13.b1, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-035 | `prchdp2` at `rust/ifcap-po-inquiry/src/inquiry.rs:2162` | "Contracts", PO-27 at `rust/ifcap-po-inquiry/SPEC.md:660` | PO-27.b1, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-036 | `prchdp2` at `rust/ifcap-po-inquiry/src/inquiry.rs:2162` | "Contracts", PO-25 at `rust/ifcap-po-inquiry/SPEC.md:631` | PO-25.b6, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-040 | `prchdp2` at `rust/ifcap-po-inquiry/src/inquiry.rs:2162` | "Contracts", PO-27 at `rust/ifcap-po-inquiry/SPEC.md:660` | PO-27.b1, exercised by GC-01, GC-02 and GC-05; the arm for order type `S` is the one no case reaches | VERIFIED |
| BR-PRCH-041 | `prchdp2` at `rust/ifcap-po-inquiry/src/inquiry.rs:2162` | "Contracts", PO-27 at `rust/ifcap-po-inquiry/SPEC.md:660` | PO-27.b1, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCH-042 | `prchdp2` at `rust/ifcap-po-inquiry/src/inquiry.rs:2162` | "Contracts", PO-28 at `rust/ifcap-po-inquiry/SPEC.md:676` | PO-28.b1, exercised by GC-01, GC-02 and GC-05 | VERIFIED |
| BR-PRCF-001 | `prcfsite` at `rust/ifcap-po-inquiry/src/inquiry.rs:563`, through `duz_prcfsite` at `rust/ifcap-po-inquiry/src/inquiry.rs:602` | "Contracts", PO-04 at `rust/ifcap-po-inquiry/SPEC.md:320` | PO-04.b1, exercised by GC-01 to GC-05 | VERIFIED |
| BR-PRCF-004 | `prcfsite` at `rust/ifcap-po-inquiry/src/inquiry.rs:563` | "Stubs" at `rust/ifcap-po-inquiry/SPEC.md:1062` | PO-03.b6, exercised by GC-01 to GC-05; the station is the fixed constant `500` of the session context, not a search of the index this rule describes | VERIFIED |
| BR-PRCF-005 | `prcfsite` at `rust/ifcap-po-inquiry/src/inquiry.rs:563`, through `pct_dt` at `rust/ifcap-po-inquiry/src/inquiry.rs:618` | "Contracts", PO-41 at `rust/ifcap-po-inquiry/SPEC.md:852` | PO-03.b4 and PO-41.b1, exercised by GC-01 to GC-05, computing a value that reaches no output | VERIFIED |
| BR-PRCF-006 | `dic` at `rust/ifcap-po-inquiry/src/inquiry.rs:631` | "Flagged hard-MUMPS features" at `rust/ifcap-po-inquiry/SPEC.md:1104` | PO-05.b1, exercised by GC-01 to GC-05 | VERIFIED |

The rules below are recorded with the marking the contract gives their branch: no case reaches them, so no function implements them and no verdict in `REPORT.md` covers them. They are listed rather than dropped, because a reader comparing this catalogue against the port needs to see the difference between a rule the port reproduces and a rule the port never meets.

| ID | Where the contract records it | Branch, entry point or path | Coverage marking | Tag |
|---|---|---|---|---|
| BR-PRCH-003 | "Branch inventory", PO-07 at `rust/ifcap-po-inquiry/SPEC.md:1163` | The `PRCHPC` screen, `PRCHRPT.m:10` | not exercised, not implemented | VERIFIED |
| BR-PRCH-004 | "Branch inventory", PO-07 at `rust/ifcap-po-inquiry/SPEC.md:1163` | The `PRCHDELV` screen, `PRCHRPT.m:11` | not exercised, not implemented | VERIFIED |
| BR-PRCH-007 | "Contracts" at `rust/ifcap-po-inquiry/SPEC.md:249`, which contracts only the tags reached from `EN3^PRCHRPT` | The `EN0` print entry | not exercised, not implemented | VERIFIED |
| BR-PRCH-008 | "Contracts" at `rust/ifcap-po-inquiry/SPEC.md:249` | The `EN1` fiscal-year reprint entry | not exercised, not implemented | VERIFIED |
| BR-PRCH-009 | "Contracts" at `rust/ifcap-po-inquiry/SPEC.md:249` | The `EN2` amendment reprint entry | not exercised, not implemented | VERIFIED |
| BR-PRCH-012 | "Contracts" at `rust/ifcap-po-inquiry/SPEC.md:249` | `ZTSK^PRCHRPT`, the queued print task | not exercised, not implemented | VERIFIED |
| BR-PRCH-013 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The entry guard on station, user and order type, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-014 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The numeric supply status coercion, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-015 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The cost-centre screen, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-016 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The common numbering series check, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-017 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The duplicate order number check, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-018 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The order record created with its method of processing and its user, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-019 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The numbering counter lock, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-020 | "Contracts", PO-08 at `rust/ifcap-po-inquiry/SPEC.md:378`, which contracts `EN3` only | The numbering series upper bound, on the `EN`, `ENPO`, `NUM` and `Z` path of `PRCHPAT.m` that creates an order | not exercised, not implemented | VERIFIED |
| BR-PRCH-031 | "Branch inventory", PO-10.b6 at `rust/ifcap-po-inquiry/SPEC.md:1188` | The EDI block of page one | not exercised, not implemented | VERIFIED |
| BR-PRCH-032 | "Branch inventory", PO-10.b7 at `rust/ifcap-po-inquiry/SPEC.md:1189` | The prosthetics block of page one | not exercised, not implemented | VERIFIED |
| BR-PRCH-034 | "Branch inventory", PO-25.b1 at `rust/ifcap-po-inquiry/SPEC.md:1210` | The halt prompt on the item page | not exercised, not implemented | VERIFIED |
| BR-PRCH-037 | "Branch inventory", PO-25.b7 at `rust/ifcap-po-inquiry/SPEC.md:1216` | Administrative certifications | not exercised, not implemented | VERIFIED |
| BR-PRCH-038 | "Branch inventory", PO-32.b2 at `rust/ifcap-po-inquiry/SPEC.md:1234` | The 2237 transaction numbers of the display | not exercised, not implemented | VERIFIED |
| BR-PRCH-039 | "Branch inventory", PO-30.b2 at `rust/ifcap-po-inquiry/SPEC.md:1230` | The paging prompt and the header it reprints | not exercised, not implemented | VERIFIED |
| BR-PRCF-002 | "Branch inventory", PO-03.b3 at `rust/ifcap-po-inquiry/SPEC.md:1149` | The site parameter header absent or empty | not exercised, not implemented; the stub fixes the snapshot's site file, so the arm cannot be entered | VERIFIED |
| BR-PRCF-003 | "Branch inventory", PO-03.b3 at `rust/ifcap-po-inquiry/SPEC.md:1149` | The site parameter header holding no entry | not exercised, not implemented, for the same reason | VERIFIED |
| BR-PRCF-007 | "Branch inventory", PO-03.b8 at `rust/ifcap-po-inquiry/SPEC.md:1154` | The fiscal quarter prompt | not exercised, not implemented; unreachable because the request string is `SP` | VERIFIED |
| BR-PRCF-008 | "Contracts" at `rust/ifcap-po-inquiry/SPEC.md:249` | `PRC("PARAM")`, read only by the `EN0` entry of BR-PRCH-007 | not exercised, not implemented | VERIFIED |
| BR-PRCF-009 | "Branch inventory", PO-04.b2 at `rust/ifcap-po-inquiry/SPEC.md:1157` | A user absent from the NEW PERSON file | not exercised, not implemented | VERIFIED |
| BR-PRCF-010 | "Contracts" at `rust/ifcap-po-inquiry/SPEC.md:249` | The PRIMARY STATION input transform of file 411 | not exercised, not implemented | VERIFIED |

Three observations about these two tables. The port's boundary is the branch and not the routine: `PRCHPAT.m` is reproduced for `EN3` and not for `EN`, and `PRCHRPT.m` is reproduced for `EN3`, `ST`, `PO`, `EN30` and `K` and not for `EN0`, `EN1`, `EN2`, `EN4`, `EN5` or `EN7`. A rule marked not exercised is not a defect in the port and is not work deferred: it is a rule of an entry point the ported option never enters, and the source contract's scope statement (`rust/ifcap-po-inquiry/SPEC.md:1266`) is what makes that boundary explicit. And the port's own reading of an unimplemented branch is fixed and uniform — a session that reaches one ends after the last prompt written, with no invented output — so a rule in the second table costs nothing to leave unported until an option that reaches it is taken up.


## 7. Rules outside the ported slice

The rest of IFCAP enforces rules this catalogue does not detail. The rows below record what was read — one or two lines in each routine — so that a later artifact can pick them up with their location rather than re-find them, and each row states only what those lines show.

| Kind of rule | Evidence read | What the evidence establishes | Tag |
|---|---|---|---|
| Obligation and receipt status maintenance on file 442 | `Packages/IFCAP/Routines/PRCHSTAT.m:6` and `Packages/IFCAP/Routines/PRCHSTAT.m:11` | that setting a supply status copies the status entry's two order numbers into the order's node 7 pieces 2 and 4 and adds its `AH` and `AI` index entries, and that clearing the status removes both | VERIFIED |
| Printed reports built from FileMan templates | `Packages/IFCAP/Routines/PRCPRDIN.m:8` and `Packages/IFCAP/Routines/PRCPREME.m:7`, with the sort and print template names chosen at `Packages/IFCAP/Routines/PRCPRDIN.m:5-7` | that the Due-In and Emergency Stock reports take their selection, sort and column rules from the templates they name and call `EN1^DIP`, rather than holding those rules in the routine | VERIFIED |
| Date prompts and TaskMan queueing on a report | `Packages/IFCAP/Routines/PRCPRSSR.m:17` and `Packages/IFCAP/Routines/PRCPRSSR.m:31` | that the Stock Status report asks for a month and year through `%DT` with a default and a range check, and offers to queue itself through `%ZTLOAD` when the device prompt names a queued device | VERIFIED |
| Purchase-card access scoped to the card holder | `Packages/IFCAP/Routines/PRCHINQ.m:18` and `Packages/IFCAP/Routines/PRCHINQ.m:30` | that the card inquiry screens its lookup to the card whose piece 8 is the signed-on user, and screens surrogate candidates against access to that card's fund control point | VERIFIED |
| Control-point selection for budget work | `Packages/IFCAP/Routines/PRCB1B.m:60` | that budget routines take `PRC("CP")` from a selected control point entry in file 420 and carry it into the year-end work they do | VERIFIED |
| File updates made through FileMan's filing layer | `Packages/IFCAP/Routines/PRC0B.m:45` and `Packages/IFCAP/Routines/PRC229.m:111` | that an IFCAP file update runs through `^DIE` or `UPDATE^DIE`, taking a lock when the caller names one, so FileMan's own field validation applies to it | VERIFIED |
| Patch-installed data changes | `Packages/IFCAP/Routines/PRC216P.m:14` and `Packages/IFCAP/Routines/PRC216P.m:17` | that some routines of this package exist to change installed data through `^DIE` and to write a message for each change they make | VERIFIED |

What was not read is as much a part of this section as what was. Five routines were read in full and nine further routines only at the lines above, out of `1,640` routines and `118,645` lines in `Packages/IFCAP/Routines/`, measured in this run. No routine of the `PRCP`, `PRCS`, `PRCO`, `PRCB`, `PRCU`, `PRCE`, `PRCV` or `PRX` families was read beyond those lines, no option outside the `PRCH` family had its entry point or its routine closure walked, and the sort and print templates the report routines name were not opened, because they live in FileMan's template files and are not part of the routine source this catalogue reads.

The following statements are therefore `NOT VERIFIED`, and are recorded as gaps rather than filled:

- Which status may follow which — the transition set behind the status maintenance above — is held in the routines that call it, which were not read. `NOT VERIFIED`.
- The selection, sort order and column rules of the Due-In, Emergency Stock and Stock Status reports are held in their templates, which were not opened. `NOT VERIFIED`.
- Whether a control point limits which orders a user may obligate, as opposed to which control point a report runs under, was not established from the lines read. `NOT VERIFIED`.
- The purchase-card rules beyond the two lookup screens — spending limits, surrogate scope beyond the screening line, and card-level approvals — were not read. `NOT VERIFIED`.
- Whether `^DIE` applies a different validation for each file an IFCAP routine files into was not established; the rows above record the call site only. `NOT VERIFIED`.

These are rules of the M code and this catalogue records them as such. It does not decide which of them a later port takes up: that decision belongs to the plan's gap analysis, where an option and its work package are named, and nothing here anticipates it (CC-5).

## 8. What this catalogue does not cover

This document is not a functional specification: artifact 04 states what each IFCAP option does for its user, and this catalogue states the rules the code applies on the way, one line at a time. It is not a dependency map: artifact 05 owns the routine graph, the package rollups and the closure of every entry point, and the only closure cited here is the one that bounds this catalogue's reading. It is not a security assessment: artifact 08 records severity, weakness class and remediation for what it finds, while the identity rules in this catalogue (BR-PRCH-012, BR-PRCF-001 and BR-PRCF-009) are recorded as rules of the code, with the field's location and type and no value. It prescribes nothing at all — a rule that a reader finds puzzling, such as a screen that admits a status of 25 but not 24, is recorded as enforced, because the port's obligation runs to the original's behaviour and not to a judgement about it. What it does not contain, and what a reader needs from elsewhere, is the behaviour of any option outside the `PRCH` family, the contents of the FileMan templates the reports use, and any statement about what the migrated system ought to do differently.

