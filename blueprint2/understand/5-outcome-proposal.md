# Outcome proposal

## Executive summary

Tier 1 of the IFCAP port is feasible and demonstrated on one option. Tiers 2 and 3 are not demonstrated, and Tier 3 cannot be proved correct under the method's own evidence rules. IFCAP is the VistA package for purchasing and stock control. A corpus is the fixed set of recorded cases one option is compared against. A tier is an effort class set by the hardest feature an option needs. A pinned image is a fixed, versioned copy of VistA used for every recording. A buyer is buying a proven method applied option by option, not a national replacement in one step.

OPTION 1901, the read-only purchase-order inquiry, matches 213 of 213 in-scope corpus cases, with 13 boundary and 5 crash-recovery cases counted apart. This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

The ported walk is 572 of 66,894 in-scope lines. So 0.86 per cent is delivered and 4.14 points of the first 5 per cent remain. The same walk is 0.48 per cent of IFCAP's 118,645 lines and 0.014 per cent of VistA's 4,192,997 lines. It is 7 of IFCAP's 1,640 routine files, which is 0.43 per cent. The 95 per cent basis is the full estimate less the 5 per cent deduction. Path 1 — the path where Blitzy completes the work — carries 11,713 / 36,514 / 61,316 hours at low, base and high. The 36,514 base hours are the quantity a price would be a function of.

Twenty-one risks are registered and eleven are severe. Three sit on work the port has not reached, namely write paths, other facility versions and facility onboarding that is not yet sized.

Two decisions come next: confirm the three new-behaviour rules, and set the prices for the two paths.

## Feasibility assessment

Feasibility is answered per port tier, because the tier is how much machinery a ported option needs. One tier is proven on a single option, one is unmeasured, and one cannot be proved correct with the evidence method the work uses. Effort is not the constraint: a port derives from the M source, the language and database VistA is written in, not a recording.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
xychart-beta
    %% Mermaid draws each bar from the plot frame's floor, eight axis units below the zero
    %% tick, and works out one size for the value labels from the bars' width and height and
    %% the label length. xyChart carries settings for the axis labels and titles and a switch
    %% for the value labels, but none for the bar baseline or the value-label size, so both
    %% are recorded in the appendix rather than tuned here.
    title "Options by port tier"
    x-axis ["T1", "T2", "T3"]
    y-axis "Options" 0 --> 350
    bar [71, 218, 330]
```

*Tier 1 holds 71 options, one of which is proven end to end, while Tiers 2 and 3 hold 548 options between them and neither class is demonstrated. Bar chart, Mermaid.*

| Tier | Options | Unit | Lines of M | What it means |
|---|---|---|---|---|
| T1 | 71 | options | 10,388 | Read-only screen dialogue, and the class the delivered option belongs to |
| T2 | 218 | options | 26,163 | FileMan, VistA's database manager, supplies a facility that decides the option, so a port needs a record-selection engine it does not have |
| T3 | 330 | options | 46,034 | A write path, an RPC, an HL7 driver or a background job, none reachable under a read-only comparison |

The tier cells above sum to 82,585 lines, because a routine shared across tiers is counted once per tier. The union of all options is 66,894 lines.

Nine constraints bound every answer; the four below decide feasibility, and each rules out a cheaper route to one.

| Constraint | What it rules out |
|---|---|
| The M source and its data dictionary are the source of truth | Deriving a port from a recording, or guessing what a store node means |
| A recording is evidence about the original, and no Rust output becomes an expected value | A port proving itself against its own output |
| The port reads an immutable store and writes no global | Any ported write path, or a comparison needing a store to change |
| A FileMan facility the crate does not implement cannot be invented | Reproducing a template, a date prompt, a queued job or a screen from nothing |

Four unknowns rank ahead of the rest, by what each one blocks.

| Rank | Unknown | What would settle it | Confidence |
|---|---|---|---|
| 1 | Whether the file-442 cross-reference the variant selects exists at the patch level its routines expect | The customer supplying it, then the five gate checks re-run | High that it is absent here |
| 2 | How much FileMan a Tier 2 port must reimplement rather than serve from M | One Tier 2 option ported end to end | Low |
| 3 | Whether the recording host can record a Tier 2 or Tier 3 option at all | The customer's recorded answer | Low |
| 4 | Whether the 11 options whose closure is a bound can be ported | Porting one of them against a recording | Low |

Feasibility, tier by tier, with the evidence each answer rests on.

| Tier | Feasible here | The evidence | What a port still needs |
|---|---|---|---|
| T1 | Yes, demonstrated on one option | OPTION 1901 exercises 7 routines and 572 lines, passes five captures and matches 213 of 213 in-scope cases, with the 13 boundary and 5 crash-recovery cases counted apart | Nothing the crate does not already have |
| T2 | Not demonstrated | All 218 are decided by a FileMan facility: 67 template calls, 140 queue blocks, 8 List Manager screens, 3 template references | A facility layer, or coexistence that keeps the facility in M while the option is ported, plus a recording per option |
| T3 | Not reachable under the method's rules | Every one of the 330 names a write or an HL7 driver | A mutable store and a comparison that reads store state |

Tier 2 and Tier 3 are not demonstrated; Tier 3 write paths stay in M under the project's invariants. Every statement about either class is design intent rather than a measured result. Confidence: Low.

The Tier 1 evidence was recorded on one pinned image, worldvista/vehu:202609. This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

The export is eligible, and that answer is separate from the tier answers. It holds 4,192,997 lines of M, the language VistA is written in, across 39,621 routine files. That sits inside the 500,000 to 50,000,000 line band the eligibility rule sets. IFCAP holds 1,640 of those files and 118,645 of those lines. That is 4.139 per cent of the routine files and 2.830 per cent of the lines. The in-scope population is the 619 options, 787 closure routines and 66,894 lines they exercise.

The next increment is OPTION 10270, the delivery-order variant, and its gate is closed here. It is a Tier 1 option, and the reason it is not built is one dictionary definition rather than code difficulty. The field its screen reads is present, while the file-442 cross-reference the lookup selects is absent. The run records the gate and adds no lines of M. Its three delivery cases, DO-01 to DO-03, read NOT COMPARED for want of a recording. Confidence: High that it is not built.

## Risk register

Twenty-one risks are registered: sixteen recorded risks and five that follow from the twelve future-state rules. Each row carries a category, a severity from the two bands, a mitigation, an owner type that is never a person, and a confidence. The matrix below the visuals shows how the two bands set the severity.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", quadrantPointFill: "#0072B2", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
quadrantChart
    title Risks R-01 to R-08: likelihood against severity
    x-axis "Likelihood low" --> "Likelihood high"
    y-axis "Severity less severe" --> "Severity severe"
    quadrant-1 "Severe and likely"
    quadrant-2 "Severe but less likely"
    quadrant-3 "Less severe and less likely"
    quadrant-4 "Less severe but likely"
    "R-01": [0.79, 0.88]
    "R-02": [0.62, 0.85]
    "R-03": [0.185, 0.65]
    "R-04": [0.215, 0.59]
    "R-05": [0.82, 0.82]
    "R-06": [0.85, 0.88]
    "R-07": [0.88, 0.82]
    "R-08": [0.91, 0.88]
```

*Six of the first eight risks are severe and five of those are also likely, so the first half of the register is where the delivery risk concentrates. Quadrant chart, Mermaid; the positions restate bands, not measurements.*

| ID | Risk | Severity | Likelihood | Impact | Owner type |
|---|---|---|---|---|---|
| R-01 | Data migration is excluded, so no data-accuracy defect is repaired | High | High | High | Blitzy engineering; customer |
| R-02 | Recording capacity falls short, so cases stay not compared | High | Medium | High | Team or recording owner; customer |
| R-03 | The line-3 directive notice is breached by modifying a routine | Medium | Low | High | Blitzy engineering |
| R-04 | The iFAMS programme retires IFCAP before an increment lands | Medium | Low | High | VA programme; customer |
| R-05 | A data-accuracy finding is mistaken for something parity answers, the port printing what the recording holds | High | High | High | VA programme |
| R-06 | The increment cannot be built because a dictionary cross-reference is absent | High | High | High | Customer; Blitzy engineering |
| R-07 | The effort calibration rests on one measured record | High | High | High | Blitzy engineering; Blitzy commercial |
| R-08 | No recording of the increment exists, so its cases are never compared | High | High | High | Team or recording owner |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", quadrantPointFill: "#0072B2", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
quadrantChart
    title Risks R-09 to R-16: likelihood against severity
    x-axis "Likelihood low" --> "Likelihood high"
    y-axis "Severity less severe" --> "Severity severe"
    quadrant-1 "Severe and likely"
    quadrant-2 "Severe but less likely"
    quadrant-3 "Less severe and less likely"
    quadrant-4 "Less severe but likely"
    "R-09": [0.20, 0.62]
    "R-10": [0.85, 0.85]
    "R-11": [0.79, 0.65]
    "R-12": [0.82, 0.59]
    "R-13": [0.85, 0.65]
    "R-14": [0.88, 0.59]
    "R-15": [0.91, 0.65]
    "R-16": [0.62, 0.85]
```

*Two of the next eight risks are severe and six are likely, so the second half is lower in severity but already present in the tree. Quadrant chart, Mermaid; the positions restate bands, not measurements.*

| ID | Risk | Severity | Likelihood | Impact | Owner type |
|---|---|---|---|---|---|
| R-09 | A gate host lacks the pinned toolchain | Medium | Low | High | Blitzy engineering; customer |
| R-10 | The four security findings in migrated code ship unremediated | High | High | High | Blitzy engineering |
| R-11 | The database engine release behind the recordings cannot be named | Medium | High | Medium | Customer; team or recording owner |
| R-12 | The published census differs from the measured one | Medium | High | Medium | Blitzy engineering |
| R-13 | Two committed records disagree about a recording's presence | Medium | High | Medium | Blitzy engineering; team or recording owner |
| R-14 | The work's own record degrades | Medium | High | Medium | Blitzy engineering |
| R-15 | Both commercial rates are unset, so no price can be taken | Medium | High | Medium | Blitzy commercial |
| R-16 | Tier 2 and Tier 3 options need facilities the crate lacks | High | Medium | High | Blitzy engineering |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", quadrantPointFill: "#0072B2", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
quadrantChart
    title Risks R-FS-01 to R-FS-05: likelihood against severity
    x-axis "Likelihood low" --> "Likelihood high"
    y-axis "Severity less severe" --> "Severity severe"
    quadrant-1 "Severe and likely"
    quadrant-2 "Severe but less likely"
    quadrant-3 "Less severe and less likely"
    quadrant-4 "Less severe but likely"
    "R-FS-01": [0.835, 0.88]
    "R-FS-02": [0.62, 0.85]
    "R-FS-03": [0.865, 0.82]
    "R-FS-04": [0.835, 0.65]
    "R-FS-05": [0.865, 0.59]
```

*Three of the five future-state risks are severe and four of the five are likely, because each follows from a rule the common application must enforce rather than from a defect in the port. Quadrant chart, Mermaid; the positions restate bands, not measurements.*

| ID | Risk | Severity | Likelihood | Impact | Owner type |
|---|---|---|---|---|---|
| R-FS-01 | The estimate sizes porting on one VistA version; facility ingest, classification and per-facility proof are not sized | High | High | High | Blitzy engineering; Blitzy commercial |
| R-FS-02 | Other facility versions differ in ways one version cannot show, so the mix of local needs and defects is unknown | High | Medium | High | Customer; Blitzy engineering |
| R-FS-03 | FBR-08, FBR-09 and FBR-10 change behaviour on write paths the port does not yet have, so parity there rests on signed-off differences | High | High | High | Customer; Blitzy engineering |
| R-FS-04 | Regional and national views need follow-ons outside scope; the common record alone gives no national visibility | Medium | High | Medium | VA programme |
| R-FS-05 | Pilot groups and reference sites need customer confirmation; the candidates are unverified stakeholder statements | Medium | High | Medium | Customer |

Severity is the matrix of an impact band and a likelihood band, and nothing else. A likelihood band is not a probability: high when the condition is present now, low when a committed check enforces its absence. Medium sits between them, where only something outside the project could show the condition.

| Impact band | Likelihood high | Likelihood medium | Likelihood low |
|--------------------------------------------|---------|---------|---------|
| High: the deliverable, its evidence or an acceptance on it cannot be produced, or would be false | High | High | Medium |
| Medium: the work still delivers, but a quantity a decision rests on must be reworked | Medium | Medium | Low |
| Low: a document or a usage convention must be corrected, and no decision changes | Low | Low | Low |

The register itself, the sixteen recorded risks first and the five future-state risks after them. It carries nine columns, so a viewer narrower than the table scrolls it sideways to show Owner type and Confidence.

| ID | Risk | Category | Severity | Likelihood | Impact | Mitigation | Owner type | Confidence |
|-----|--------------|-------------|----------|------------|---------|------------|------------|-------------|
| R-01 | Data migration is excluded, so a data-accuracy defect is not repaired | Data | High | High | High | The exclusion and what follows from it are stated | Blitzy engineering; customer | High |
| R-02 | Recording capacity falls short, so cases stay not compared | Customer | High | Medium | High | Recording is a named obligation, run through committed scripts | Team or recording owner; customer | High |
| R-03 | The line-3 directive notice is breached by a modified routine | Programme | Medium | Low | High | No file under the source export is modified | Blitzy engineering | High |
| R-04 | The iFAMS programme retires IFCAP before an increment lands | Programme | Medium | Low | High | The disposition is a customer decision | VA programme; customer | Medium |
| R-05 | A data-accuracy finding is mistaken for something parity answers | Data | High | High | High | The finding and its boundary are carried where acceptance reads them | VA programme | Low |
| R-06 | The increment cannot be built for a missing dictionary cross-reference | Technical | High | High | High | The gate record is its criterion, and the restore step adds the definition | Customer; Blitzy engineering | High |
| R-07 | The effort calibration rests on one measured record | Commercial | High | High | High | Every figure is a low, base and high range, with the weakness stated | Blitzy engineering; Blitzy commercial | High |
| R-08 | No recording of the increment exists, so its cases are never compared | Technical | High | High | High | An unrecorded case is never a pass | Team or recording owner | High |
| R-09 | A gate host lacks the pinned toolchain | Technical | Medium | Low | High | The toolchain is pinned, and a host without it reports not run | Blitzy engineering; customer | High |
| R-10 | The four findings in migrated code ship unremediated | Security | High | High | High | Each carries a verdict and a story before the port it gates | Blitzy engineering | High |
| R-11 | The YottaDB release behind the recordings cannot be named | Technical | Medium | High | Medium | A re-record on the new release precedes any claim resting on it | Customer; team or recording owner | High |
| R-12 | The published census differs from the measured one | Technical | Medium | High | Medium | The files committed with each count are its only source | Blitzy engineering | High |
| R-13 | Two committed records disagree about a recording's presence | Technical | Medium | High | Medium | The verdicts in the report are what an acceptance reads | Blitzy engineering; team or recording owner | High |
| R-14 | The work's own record degrades | Programme | Medium | High | Medium | The commit, the ledger and the log are the audit | Blitzy engineering | High |
| R-15 | Both commercial rates are unset, so no price can be taken | Commercial | Medium | High | Medium | The set shows both formulas, and no artifact invents a rate | Blitzy commercial | High |
| R-16 | Tier 2 and Tier 3 options need facilities the crate lacks | Technical | High | Medium | High | M keeps serving each option while the port is compared beside it, and the estimate can be revisited | Blitzy engineering | Medium |
| R-FS-01 | The estimate sizes porting on one VistA version; facility ingest, classification and per-facility proof are not sized | Commercial | High | High | High | The estimate's scope is stated, and the unsized work is named | Blitzy engineering; Blitzy commercial | Low |
| R-FS-02 | Other facility versions differ in ways one version cannot show, so the mix of local needs and defects is unknown | Technical | High | Medium | High | Facility ingest and baseline comparison are designed | Customer; Blitzy engineering | Low |
| R-FS-03 | FBR-08, FBR-09 and FBR-10 change behaviour on write paths the port does not yet have, so parity there rests on signed-off differences | Technical | High | High | High | The three rules are marked customer to confirm | Customer; Blitzy engineering | Low |
| R-FS-04 | Regional and national views need follow-ons outside scope; the common record alone gives no national visibility | Programme | Medium | High | Medium | The common record is in scope, and the views are a follow-on | VA programme | Low |
| R-FS-05 | Pilot groups and reference sites need customer confirmation; the candidates are unverified stakeholder statements | Customer | Medium | High | Medium | Both are named as customer decisions | Customer | Low |

Eleven of the 21 risks are severe, and three of them sit on work the port has not reached. R-FS-01 sits on unsized onboarding, R-FS-02 on other facility versions and R-FS-03 on write paths the port does not have.

The five future-state risks follow from rules the common application must enforce, so each is design intent carrying Low confidence.

## Defined scope of delivery

The delivery is the ported and proved work of IFCAP's in-scope options, and it stops at four exclusions. What is bought is an outcome proven option by option, against recorded behaviour, before anything is switched over. What is not bought is anything the four exclusions reach, and each exclusion is stated with the conclusion it removes.

*The delivered slice is 572 of the 66,894 in-scope lines, so 0.86 per cent is delivered while 4.14 points of the first 5 per cent and the remaining 95 per cent are not. Pie chart, Mermaid. Shown as a table because the diagram could not be drawn.*

| Slice | Share | Lines of M |
|---|---|---|
| Delivered | 0.86 per cent | 572 |
| Rest of the first 5 per cent | 4.14 per cent | 2,773 |
| Remaining 95 per cent | 95.00 per cent | 63,549 |

The same 572 lines are 0.48 per cent of IFCAP's 118,645 lines and 0.014 per cent of VistA's 4,192,997 lines. They are 7 of IFCAP's 1,640 routine files, which is 0.43 per cent.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

| Included | What it is | What proves it is present |
|---|---|---|
| Ported and proved options | 619 options in 18 work packages over 787 closure routines and 66,894 lines, each accepted on recorded parity, the port printing what the recording holds | The method that produced 213 of 213 in-scope cases, with the 13 boundary and 5 crash-recovery cases counted apart, for the one delivered option |
| The evidence method | A golden capture, a byte-exact recording of the original's output, and a corpus per option, compared byte for byte after the documented normalisation | Five capture verdicts and one corpus verdict line for the delivered option |
| The common application code base | One Rust crate with a module group per work package family, its facility configuration and published module interface contracts (FBR-01, FBR-11) | The crate as it stands at the base commit |
| The gate record for the next increment | The five checks over OPTION 10270 and the result that closes its gate | The recorded gate, with the restore step that reverses it |
| Security remediation of the four findings in migrated code | A verdict and a remediation story per finding, sequenced before the port it gates | The finding register naming the four, and the backlog carrying them |

| Excluded | What the exclusion means | What a reader may no longer conclude |
|---|---|---|
| Data migration | Globals stay where they are: the port reads an export and writes nothing | No acceptance is a data-integrity claim, and a data-accuracy defect is untouched |
| Infrastructure and hosting moves | No host, service or managed platform is added; the recording host stays a customer obligation | The delivery does not move where VistA runs |
| New business capability and user interface redesign | No screen is added, removed or changed, and the front end stays byte-identical | No later increment is a redesign, and no new screen is expected |
| Replacement of VistA functions by the iFAMS programme | IFCAP's disposition is a customer decision and is planned nowhere | The delivery neither replaces a VistA function nor settles IFCAP's future |

Seven obligations come from outside the delivery. Customer responsibilities names each one beside the milestone it gates, one of the nine points whose evidence must exist.

Two conclusions sit beside those four. No acceptance decision is taken by the delivery: acceptance stays a recorded deliberate act on evidence that already exists. And no rate, price, term, calendar date or staffing level is bought. Every duration is stated in effort-weeks, each 40 hours of engineering effort, from the start.

The twelve future-state rules fall into three delivery scope classes, and the class decides what the delivery owes for each rule.

| Delivery scope class | Rules | What the delivery does with them |
|---|---|---|
| In delivery scope | FBR-01, FBR-03, FBR-04, FBR-05, FBR-11, and the common record of FBR-12 | Designed, required and traced, and inside what is bought |
| Designed, not delivered | FBR-02, FBR-06, FBR-07 | Designed so that facility-by-facility adoption has a shape, and excluded from the delivery |
| New behaviour, customer to confirm | FBR-08, FBR-09, FBR-10 | Intended parity differences on write paths, marked customer to confirm before they are built |

Every statement the delivery makes about a facility, its configuration or its cut-over is design intent. Confidence is Medium where a recorded obligation fixes it and Low where none does. Other facility versions are not measured, so the share of differences in each class is unknown.

The Business rules and security appendix lists the rules once, under Future-state business rules, each with its reason and the component that enforces it. The three new-behaviour rules change what the application does rather than how it is delivered. They are the first of the two decisions the offer waits on.

## Engineering outcome specification

Every later ported option is held to the same four measurable limits, applied to its own display and its own world. A limit is a threshold a reviewer applies without judgement, and no later increment can invent a softer measure. Where nothing can be measured it reads not measured, with its reason, rather than a projected number.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
    A["Record the original"] --> B["Port the option to Rust"]
    B --> C["Compare the transcript"]
    C --> D{"All cases match?"}
    D -- no --> B
    D -- yes --> E["LM-1 latency"]
    E --> F["LM-2 resources"]
    F --> G["LM-3 hostile input"]
    G --> H["LM-4 compatibility"]
    H --> I["Accept, as a recorded act"]
```

*Every ported option runs the same sequence of record, port, compare, measure and accept, so a later increment inherits the delivered option's standard rather than setting its own. Flowchart, Mermaid.*

| Node | What it is | What it decides | Confidence |
|---|---|---|---|
| Record | A byte-exact recording of the original on the pinned image | What the port must reproduce | High |
| Port | The option rewritten in Rust against the M source | What is compared | High |
| Compare | Ported transcript against recording, case by case | Whether a case matches | High |
| All cases match? | The decision point before any limit is measured | Whether the option is measured | High |
| LM-1 latency | The 95th percentile of twenty runs per case | Whether it answers in time | High |
| LM-2 resources | Output bytes, forbidden calls, the node count | Whether it stays inside its bounds | High |
| LM-3 hostile input | Ten thousand inputs, one of them a megabyte | Whether bad input is refused, not crashing | High |
| LM-4 compatibility | The version pins, two byte-identical files, the tests | Whether it fits the pinned toolchain | High |
| Accept | The reviewer's recorded decision | Whether the option is accepted | High |

| Limit | Unit | Procedure and statistic | Value | Measured state |
|---|---|---|---|---|
| LM-1 latency | seconds | Twenty runs per case in one loaded world; the 95th percentile per case, and one case's median against a fixed base median | At most one second per case, and the delivery case at most five times the base median | Not measured: neither the function nor the world exists |
| LM-2 resources | bytes, calls, nodes | Transcript length per session; an exhaustive search of added lines for filesystem, network and process calls; the node count before and after | At most 1,048,576 bytes, zero forbidden calls, the node count unchanged | The output clause is not measured; the call search is vacuous and the node count unchanged |
| LM-3 hostile input | seconds and an outcome | Ten thousand inputs, one of 1,048,576 bytes, with a caret, a NUL, control characters and a four-byte character | Two permitted outcomes only, no panic, each within five seconds | Not measured: there is no function to feed |
| LM-4 compatibility | versions, byte identity, a compile | Read the three pins; diff two pinned files; compile the existing tests unedited | Rust 1.99.1, edition 2024, empty dependency table, both files byte-identical | The static halves hold and 209 tests pass; the additive clause is vacuous |

The standard carries to every later option unchanged. It keeps the same four limits, the same units and run counts, and the same base comparison. A tightening is stated rather than silent. A limit is never loosened. None is met by normalising a transcript, editing a capture, retrying a recording until it agrees, or supplying a caller's identity.

Three measures complete the standard and none is a timing. Parity coverage requires every exercised input class to carry at least one recorded case, and the delivered option covers four classes of four. Documentation completeness is the share of the document checker's seven checks that pass, which is seven of seven. Reproducibility means two recording runs produce byte-identical transcripts, and a recording whose digest list disagrees is rejected rather than compared.

The delivered option is the model outcome, and the increment is recorded as not measured rather than as met. Three of the four limits have no subject here, because the function and the world it would add do not exist. What turns those rows into values is a restore, the missing definition and a recording, in that order.

The increment behind that standard is not built: its gate is closed, and its cases DO-01 to DO-03 read NOT COMPARED. It adds zero lines of M. Confidence: High that it is not built.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

## Delivery timeline

Nine milestones are measured in effort-weeks from the start, and none of them is a date. A milestone is reached when its evidence exists, which is why two rows in the chain cannot be reached by waiting. One second of the chart's time axis stands for one effort-week.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", critBkgColor: "#D55E00", taskBkgColor: "#56B4E9", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
gantt
    %% Mermaid reads a decimal time value as no date at all, so each week figure is
    %% written in milliseconds and the axis prints whole seconds, one second a week.
    %% Mermaid places any milestone label wider than its remaining axis room over its own
    %% diamond at every width, and an init directive inside the block stops this renderer
    %% detecting the diagram at all, so the label placement is recorded in the appendix.
    dateFormat x
    axisFormat %s
    todayMarker off
    title Base-case effort-weeks from start
    section Duration groups
    Purchasing family, wave 1 :g1, 0, 271200
    Remaining IFCAP families :g2, 271200, 771900
    Cross-package waves (critical) :crit, g3, 0, 796800
    section Milestones
    M-01 :milestone, m1, 0, 0d
    M-02 :milestone, m2, 0, 0d
    M-05 :milestone, m5, 271200, 0d
    M-06 :milestone, m6, 635900, 0d
    M-07 :milestone, m7, 796800, 0d
    M-08 :milestone, m8, 639900, 0d
    M-09 :milestone, m9, 796800, 0d
```

*The three duration groups end at 271.2, 771.9 and 796.8 effort-weeks from the start, and the chain reaches readiness for acceptance at 796.8; one second of the axis stands for one effort-week. Gantt chart, Mermaid, base case.*

| Task | Start week | Duration in weeks | Low / base / high hours |
|---|---|---|---|
| Purchasing family, wave 1 | 0 | 271.2 | 3,479 / 10,846 / 18,213 |
| Remaining IFCAP families | 271.2 | 500.7 | 5,523 / 17,220 / 28,917 |
| Cross-package waves (critical) | 0 | 796.8 | 3,385 / 10,551 / 17,719 |
| M-01 | 0 | 0 | blocked: no porting hour is separable |
| M-02 | 0 | 0 | 0 / 0 / 0 |
| M-03 | blocked | blocked | blocked |
| M-04 | blocked | blocked | blocked |
| M-05 | 271.2 | 0 | 3,479 / 10,846 / 18,213 |
| M-06 | 635.9 | 0 | 8,159 / 25,436 / 42,714 |
| M-07 | 796.8 | 0 | 10,223 / 31,870 / 53,519 |
| M-08 | 639.9 | 0 | 8,210 / 25,596 / 42,983 |
| M-09 | 796.8 | 0 | 10,223 / 31,870 / 53,519 |

What is true when each milestone is reached, and where each one stands.

| ID | What is true when it is reached | Status |
|---|---|---|
| M-01 | The delivery-order gate is executed and recorded: OPTION 10270 is not started | Reached, and it holds the block |
| M-02 | The baseline every later increment is compared on is re-confirmed rather than built | Waits on M-01 |
| M-03 | The increment's fixture world and expected transcripts exist, before any Rust change | Blocked on the missing definition |
| M-04 | A recording of the increment exists, two runs identical, digest list last | Blocked on the missing recording |
| M-05 | The increment family is closed: the purchasing family's Tier 1 work is ported and proved | Waits on M-02, M-03 and M-04 |
| M-06 | The three foundations everything calls are ported, carrying 369, 170 and 33 incoming edges | Waits on M-05 |
| M-07 | The mid-chain and the consumers are closed, and the longest chain ends here | Waits on M-06 |
| M-08 | All 18 work packages are closed and 619 options decided | Waits on M-05 and M-06 |
| M-09 | Readiness for acceptance: every criterion satisfied and its evidence recorded | Waits on M-07 and M-08 |

The three groups are three readings of the same hours. The purchasing family reaches its latest finish at 271.2 effort-weeks on 10,846 base hours. The remaining IFCAP families reach 771.9 effort-weeks on 30,876 cumulative base hours. The cross-package waves reach 796.8 effort-weeks on 31,870 base hours, which is also the chain's last finish because those waves contain the critical path. The low and high cases are 255.6 and 1,338.0 effort-weeks on the same arithmetic.

What the timeline does not promise matters as much as what it does. No staffing level is fixed, so effort-weeks measure effort and not elapsed time. A reader who divides them by a team size makes that reader's own assumption. Confidence: Low. A milestone is reached when its evidence exists, not when a phase was scheduled. No calendar date appears anywhere, because the start is the customer's to supply.

Five conditions slip the chain, and each is a fact about a missing input rather than a judgement about difficulty.

| What is missing | The milestone it holds up |
|---|---|
| The dictionary definition the variant lacks, its file-442 cross-reference | M-01's block holds, M-03 and M-04 stay blocked, and M-05 waits on them |
| A recording for a case class, so those cases are never compared | M-04 moves, and the wave needing those cases cannot close |
| The pinned toolchain, or the C linker its build needs | M-02 moves, so the baseline every later increment is compared on is unconfirmed |
| The customer's decision on the four options whose entry routines sit in no package directory | M-08 moves, and M-09 moves with it |
| The name of the engine release the recording host runs | M-04 stays unproven until a re-record on the named release confirms the bytes |

## Customer responsibilities

Seven obligations belong to the customer, and none of them carries an hour figure anywhere in the inputs. Each is named in words rather than by an identifier and joined to the milestone it gates. So what waits on an unanswered obligation is visible rather than implied.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart LR
    S1["Source access"] --> G1["M-01 and M-02"]
    S2["Build host with the pinned toolchain"] --> G1
    S3["A Docker host and its image"] --> G4["M-04"]
    S4["Recording capacity"] --> G4
    S5["Security review"] --> G3["M-03"]
    S5 --> G4
    S5 --> G5["M-05"]
    S5 --> G6["M-06"]
    S5 --> G7["M-07"]
    S5 --> G8["M-08"]
    S5 --> G9["M-09"]
    S6["The customer's decisions"] --> G6
    S7["Named reviewers"] --> G3
    S7 --> G9
```

*Each of the seven customer obligations gates the milestone it must arrive before, so the Docker host and the recording capacity both precede M-04's recording, and the security review gates every port the four migrated-code findings reach and the M-09 sign-off. Flowchart, Mermaid.*

| Node | What it is | When it is needed | Milestone it gates | What its absence costs | Confidence |
|---|---|---|---|---|---|
| Source access | Read access to the export and the delivered records; no write access is asked for | Before the first phase closes, and throughout | M-01 and M-02 | No measurement runs and every citation becomes unverifiable | High |
| Build host with the pinned toolchain | A host with the pinned Rust toolchain and a C linker | Before the baseline milestone, and on every host running the gates | M-01 and M-02 | The gate criteria read as not run and the baseline stays unproved | High |
| A Docker host and its image | A host running the original, and the image, worldvista/vehu:202609, by tag and digest | Before the increment's recording opens | M-04 | No recording exists, so its cases are not compared | High |
| Recording capacity | Time for the two-run recording procedure on a fresh container, digest list last | From the increment's recording, and continuously afterwards | M-04 | Unrecorded cases stay not compared, and none is softened to a pass | Low |
| Security review | Review of the thirteen findings, four in migrated code, and the remediations planned | Before the port each finding gates, and before the final milestone | Every port from M-03 to M-08, because each of the four findings gates its own port, and M-09 for the sign-off | The four ship unremediated, and no acceptance is a security claim | Low |
| The customer's decisions | Five answers: IFCAP's future, the four exclusions, the security sign-off, the target engine release, and the missing definition | The programme answer before the first later package, the definition before the build, the rest before the final milestone | M-06 | Later packages wait, the increment stays not started, and no acceptance is taken | Low |
| Named reviewers | One acceptance reviewer and one security reviewer | The security reviewer before the build, the acceptance reviewer before the final milestone | M-03 for the security reviewer, and M-09 for the acceptance reviewer | No window can close, and the record keeps reading not accepted | Low |
| M-01 and M-02 | The delivery-order gate recorded, and the baseline every later increment is compared on re-confirmed | At the head of the chain, before any increment's fixture world exists | None of its own: source access and the build host arrive here | No baseline exists that a later increment can be compared on | High |
| M-03 | The increment's fixture world and its expected transcripts, committed before any Rust change | Before M-05, which waits on it | None of its own: the security review and the named reviewers arrive here | No expected transcript exists, so no increment case can be compared | High |
| M-04 | The increment's recording, two runs identical, digest list last | Before M-05, which waits on it | None of its own: the Docker host, the recording capacity and the security review arrive here | The increment's cases stay not compared, so its port carries no parity claim | High |
| M-05 | The increment family closed: the purchasing family's Tier 1 work ported and proved | Before M-06 and M-08, which wait on it | None of its own: the security review arrives here | The family stays open, and no later package has a proved model to follow | High |
| M-06 | The three foundations everything calls are ported | Before M-07 and M-08, which wait on it | None of its own: the security review and the customer's decisions arrive here | Every package calling those three foundations stays blocked behind them | High |
| M-07 | The mid-chain and the consumers are closed, and the longest chain ends here | Before M-09, which waits on it | None of its own: the security review arrives here | The longest chain has no end, so readiness for acceptance cannot be claimed | High |
| M-08 | All 18 work packages closed and 619 options decided | Before M-09, which waits on it | None of its own: the security review arrives here | The slice is incomplete, so an acceptance would cover less than the 18 work packages | High |
| M-09 | Readiness for acceptance, with every criterion satisfied and its evidence recorded | Before the acceptance decision is taken | None of its own: the security review and the named reviewers arrive here | No acceptance decision can be taken, and the record keeps reading not accepted | High |

No input states the customer's engineering hours, so the obligations are named without a figure for the customer's own effort. Confidence: Low.

One environment change is inside the scope and is not a hosting move. A YottaDB release upgrade happens inside the recording image: the image stays where it is and only its release changes. The check that proves parity survives the move is a re-record of the five captures and the corpus on the new release. It must return the same verdicts before any claim rests on it.

A missed obligation is recorded rather than absorbed. It becomes a ledger row and a log entry, committed with the work it degrades. No claim resting on it is softened or filled with an invented figure. A case with no recording stays not compared, and nothing is called accepted because time passed.

## Validation and acceptance framework

Required evidence is anything a reviewer can open without running anything. Fifteen evidence items make up the set, and fourteen exist on this tree. The fifteenth is the customer's own, and it is the one an acceptance is made of.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
    A["M-01 gate recorded"] -->|"RW-1"| B["M-02 baseline re-confirmed"]
    B -->|"RW-2"| C["M-03 fixture world"]
    C --> D["M-04 recording"]
    D -->|"RW-3"| E["M-05 family closed"]
    E -->|"RW-4"| F["M-06 foundations ported"]
    F --> G["M-07 mid-chain closed"]
    G --> H["M-08 slice delivered"]
    H --> I["M-09 readiness for acceptance"]
    I -->|"RW-5"| J["Accept, accept with conditions, or reject"]
```

*Each milestone hands its evidence to a review window the customer controls, and the chain ends in a recorded decision rather than in a status. Flowchart, Mermaid.*

| Node | What it is | The review window it opens | Confidence |
|---|---|---|---|
| M-01 gate recorded | The five checks over OPTION 10270 and the result that closes it | RW-1, five working days | High |
| M-02 baseline re-confirmed | The delivered option's captures, corpus and test counts as they stand | RW-2, five working days | High |
| M-03 fixture world | The fixtures and expected transcripts, before any Rust change | None: RW-3 opens at M-04 | High |
| M-04 recording | The recording, two runs identical, digest list last | RW-3, ten working days, reviewed case by case | High |
| M-05 family closed | The purchasing family's Tier 1 work ported and proved | RW-4, ten working days | High |
| M-06 foundations ported | The three foundations everything calls | None: it opens no window | High |
| M-07 mid-chain closed | The mid-chain packages and the consumers | None: it opens no window | High |
| M-08 slice delivered | All 18 work packages closed and 619 options decided | None: it opens no window | High |
| M-09 readiness for acceptance | Every criterion satisfied and its evidence recorded | RW-5, ten working days | High |
| Accept, accept with conditions, or reject | The reviewer's recorded decision, which alone constitutes acceptance | None: the evidence set is read in full | High |

Eight of the fifteen are named below, and each proves one thing.

| Evidence item | What it proves |
|---|---|
| Capture verdicts | Each capture passed |
| Corpus verdict line | Every in-scope case matches |
| Per-case verdicts | Each case behind it |
| Two-run identity | Two identical runs |
| Digest list | Files unaltered |
| Gate record | Increment gate closed |
| Static gates | Lint, format and docs hold |
| Acceptance record | Today it reads not accepted |

Each item's source is cited under Citations in the Evidence appendix.

Verdict handling is the crate's own five verdicts, and a reviewer meets a sixth, the capture verdict Pass. Two of the six can support an acceptance.

| Verdict | Effect at acceptance |
|---|---|
| Pass | Supports acceptance for a capture case, and a pass that becomes a failure blocks it as a regression |
| Match | Supports acceptance for a corpus case, for the cases it names and no others |
| Mismatch | Blocks acceptance, and is closed by a port correction and a re-run, never by editing a recording |
| Boundary | Reported outside the equivalence, never counted towards an acceptance, and never a pass |
| Quarantined | Reported, never counted towards an acceptance, and it blocks its option until the review work attached to it is done |
| Not compared | Never supports acceptance: a case with no usable recording cannot carry a parity claim for its option |

Acceptance is a recorded, deliberate act and is not inferred. Until the reviewer writes the decision into the acceptance record the item is not accepted, however complete its evidence. Three decisions are exhaustive, accept, accept with conditions or reject. No accepted-in-part state exists.

A review window opens on a milestone only. It closes five or ten working days later. A window that closes without a decision records none, and the item is not accepted by default. The decision, the ledger row and any log entry it relies on are committed together.

A rejected item is routed rather than dropped: it becomes a story naming the failing criterion. It returns through the same evidence items it failed on. Four moves are refused outright: each would destroy the evidence chain rather than repair it.

| Refused move | What the refusal prevents |
|---|---|
| Editing a recording, a normalisation rule or an expected value to make a case pass | A pass produced by changing what the case is compared with |
| Relaxing a criterion during a re-review | A threshold lowered to fit the evidence already judged |
| Closing a gap with a case that has no recording | An absence counted as evidence |
| Accepting anything on a promise | A promise standing where a recorded result belongs |

Recording, review and sign-off are the customer's, and no artifact can produce any of the three. Three of the seven obligations are met on this tree and four are not. The four that are not are what an acceptance is made of.

The delivered option is the model acceptance, its evidence recorded and its acceptance not taken. Five captures pass, and the corpus line reads 213 of 213 in-scope cases matched, with the 13 boundary and 5 crash-recovery cases counted apart. All 209 tests pass. The record reads not accepted, because three process points and one file-listing rule await a human decision. A review is not an acceptance. Confidence: High, recorded.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

## Pricing for both options

Two paths are offered, and they are not two amounts for the same thing. Path 1 buys the finished outcome, with Blitzy carrying the estimate risk; Path 2 buys platform usage. No amount appears in either, because the two commercial rates are not set.

![Hours on the 95 per cent basis rise from 3,793 at Tier 1 to 21,923 at Tier 3, in a range that widens with the tier. Grouped bar, Vega-Lite.](charts/5-path1-effort-by-tier.svg)

*Hours on the 95 per cent basis rise from 3,793 at Tier 1 to 21,923 at Tier 3, in a range that widens with the tier. Grouped bar, Vega-Lite.*

| Tier | Case | Value | Unit | What it means |
|---|---|---|---|---|
| T1, read-only screen dialogue | Low | 1,217 | hours | The delivered read-only class at its low case, and the only tier with a proven option behind its hours |
| T1, read-only screen dialogue | Base | 3,793 | hours | The delivered read-only class at its base case, and the only tier with a proven option behind its hours |
| T1, read-only screen dialogue | High | 6,369 | hours | The delivered read-only class at its high case, and the only tier with a proven option behind its hours |
| T2, a FileMan facility | Low | 3,464 | hours | The FileMan template layer at its low case, and it needs a record-selection engine the port does not have |
| T2, a FileMan facility | Base | 10,798 | hours | The FileMan template layer at its base case, and it needs a record-selection engine the port does not have |
| T2, a FileMan facility | High | 18,133 | hours | The FileMan template layer at its high case, and it needs a record-selection engine the port does not have |
| T3, a write path or an interface | Low | 7,032 | hours | The write paths and interfaces at their low case, and the port does not have them |
| T3, a write path or an interface | Base | 21,923 | hours | The write paths and interfaces at their base case, and the port does not have them |
| T3, a write path or an interface | High | 36,814 | hours | The write paths and interfaces at their high case, and the port does not have them |
| Total, all nine segments | All three cases | 11,713 / 36,514 / 61,316 | hours | The nine segments added, given low, base and high in that order |

Chart data and spec: [charts/5-path1-effort-by-tier.vl.json](charts/5-path1-effort-by-tier.vl.json)

Path 1, priced on the 95 per cent basis.

| Quantity | Low | Base | High |
|---|---|---|---|
| Effort hours, full estimate | 12,329 | 38,436 | 64,543 |
| Effort hours, the 5 per cent deducted | 616 | 1,922 | 3,227 |
| Effort hours, the 95 per cent priced basis | 11,713 | 36,514 | 61,316 |
| Of which Tier 1, Tier 2 and Tier 3 | 1,217, 3,464 and 7,032 | 3,793, 10,798 and 21,923 | 6,369, 18,133 and 36,814 |
| Lines of M in scope, full and on the 95 per cent basis | 66,894 and 63,549 | same | same |
| Duration from start, effort-weeks | 255.6 | 796.8 | 1,338.0 |

[FIXED PRICE]

[PAYMENT TERMS]

Path 2, the customer's team on the Blitzy platform, over the same scope.

| Quantity | Low | Base | High |
|---|---|---|---|
| Lines of M to ingest: full, 5 per cent deducted, 95 per cent basis | 66,894, 3,345 and 63,549 | same | same |
| Lines of Rust expected to be generated: full, 5 per cent deducted, 95 per cent basis | 495,624, 24,781 and 470,843 | same | same |
| Basis of the Rust lines | 7.4091 lines of Rust per line of M, measured on the delivered option as 4,238 divided by 572; Low confidence, because it is a one-point projection | | |
| Your own engineering hours | Not stated in any input, and listed as an open question | | |

[PLATFORM PRICE]

Path 2 carries no range: one projection is all the estimate gives, so its low, base and high are equal.

Every quantity in this section rests on four limits, each carrying Low confidence. Effort is calibrated on one measured record, so the range is about five times wide and the base is not a precise figure. The four options of WP-IFCAP-PRCM take the tier rule's default class, because their entry routines exist in no package directory. Facility ingest, difference classification and per-facility proof are not sized, so these figures price porting on one VistA version. No staffing level is fixed, so effort-weeks measure effort, not elapsed time.

Priced hours are summed per tier, charging a shared routine in both; the 66,894 lines are the distinct-line union. The 5 per cent deducted is not the work already delivered. It exceeds the delivered 0.86 per cent by 4.14 points, or 511 / 1,593 / 2,675 hours at low, base and high. Those points sit outside the priced 95 per cent basis, so a later commercial decision on them is separate. Confidence: Low.

This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

The third option, keep everything, carries no price.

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
| Rollback | The return of an option or a facility to M inside its review window |
| Tier (T1, T2, T3) | Effort class of an option, set by the hardest feature on the path it runs: T1 is read-only screen dialogue; T2 adds FileMan print or sort templates, date prompts, queued jobs or full-screen forms; T3 writes data or drives an RPC, an HL7 interface or a background job |
| Work package | One family of options ported, proved and accepted together; 18 in all |
| Effort-week | 40 hours of engineering effort; a unit of effort, not of elapsed time |
| Contingency | The share added to base hours for uncertainty: 15% for T1, 30% for T2, 50% for T3 |
| Critical path | The longest chain of steps that must run one after another; it sets the shortest possible duration |
| CWE | Common Weakness Enumeration: the public catalogue of software weakness types |
| Pinned image | A fixed, versioned copy of a VistA system used for every recording |
| Normalisation | The documented rules applied to output before comparison; for the five golden captures there are none |
| Facility configuration | The settings that express a facility's legitimate local needs in the common application |
| Milestone | A point where a reviewer checks evidence that exists, not a point on a calendar; the delivery chain has nine |

**Citations**

Feasibility assessment. Tier counts and lines, VERIFIED, `blueprint/tools/plan/tiers.csv:621-623` and the total row at `:636`; the four facilities that decide Tier 2, VERIFIED, `blueprint/plan/17-transformation-feasibility-assessment.md:127-128`; the tier-by-tier answer, VERIFIED, `blueprint/plan/17-transformation-feasibility-assessment.md:124-128`; the constraints, VERIFIED, `:73-83`; the ranked unknowns, VERIFIED, `:91-99`; the repository totals and the IFCAP share, VERIFIED, `blueprint/tools/plan/scope.csv:2-3`, `:7-8`, `:9-10` and the eligibility verdict at `:14`; the delivered option's exercised walk, VERIFIED, `blueprint/tools/plan/tiers.csv:69` and `:629`; the corpus verdict, VERIFIED, `rust/ifcap-po-inquiry/REPORT.md:2146`; the closed gate and the increment's class, VERIFIED, `blueprint/plan/17-transformation-feasibility-assessment.md:181-195` and `blueprint/tools/plan/tiers.csv:489`.

Risk register. The impact bands, likelihood bands, severity matrix, categories and owner types, VERIFIED, `blueprint/plan/18-risk-register.md:81-128`; risks R-01 to R-05, VERIFIED, `:144-148`; risks R-06 to R-16, VERIFIED, `:154-164`; the notice counts behind R-03, VERIFIED, `blueprint/understand/data/notices.csv:3-4`; the four findings in migrated code behind R-10, VERIFIED, `blueprint/understand/08-security-and-vulnerability-assessment.md:202`; the five future-state risks, INFERRED, derived from the delivery scope classes and the record's own owner types.

Defined scope of delivery. The deliverables, VERIFIED, `blueprint/plan/19-defined-scope-of-delivery.md:76-92`; the four exclusions and their consequences, VERIFIED, `:128-133`; what is not bought, VERIFIED, `:178-182`; the in-scope lines, VERIFIED, `blueprint/tools/plan/tiers.csv:636`; the delivered lines, VERIFIED, `blueprint/tools/plan/tiers.csv:629`; the 213 of 213 line, with the 18 boundary and crash-recovery cases counted apart, VERIFIED, `rust/ifcap-po-inquiry/REPORT.md:2146`.

Engineering outcome specification. The four limits with their units, procedures and values, VERIFIED, `blueprint/plan/20-engineering-outcome-specification.md:76-128`; the increment's not-measured values, VERIFIED, `:132-139`; the standard for every later option, VERIFIED, `:147-161`; the three measures that are not timings, VERIFIED, `:173-177`.

Delivery timeline. The milestone chain and its durations, VERIFIED, `blueprint/plan/21-delivery-timeline.md:98-108`; the three duration groups and their arithmetic, INFERRED, `:184-189`; the critical path, VERIFIED, `blueprint/plan/13-implementation-sequencing.md:221`; the rule that no milestone carries a date, VERIFIED, `blueprint/plan/21-delivery-timeline.md:92`; the five recorded slip conditions and the milestone each holds up, VERIFIED, `:234-238`.

Customer responsibilities. The seven obligations, VERIFIED, `blueprint/plan/22-customer-responsibilities.md:81-87`; the database engine release as a customer-owned change, VERIFIED, `:95-104`; escalation and record, VERIFIED, `:124-134`.

Validation and acceptance framework. The evidence items, VERIFIED, `blueprint/plan/23-validation-and-acceptance-framework.md:93-109`; the acceptance process, VERIFIED, `:135-143`; verdict handling, VERIFIED, `:162-171`; the review windows, VERIFIED, `:195-203`; remediation, VERIFIED, `:216-223`; the customer's part, VERIFIED, `:229-237`.

Pricing for both options. Tier lines, VERIFIED, `blueprint/tools/plan/tiers.csv:621-623`; the in-scope total, VERIFIED, `:636`; hours per line of M and the Rust projection, VERIFIED, `blueprint/plan/10-effort-estimation.md:188-190` and `:218`; the tier hours before the 5 per cent, VERIFIED, `:228-230`; the critical path hours, VERIFIED, `blueprint/plan/13-implementation-sequencing.md:221`; the two commercial rates being unset, VERIFIED, `blueprint/plan/24-pricing.md:100`.

Executive summary. The corpus verdict and the four case classes, VERIFIED, `rust/ifcap-po-inquiry/REPORT.md:2139-2146`; the delivered lines, VERIFIED, `blueprint/tools/plan/tiers.csv:629`.

**How each figure was measured**

- The in-scope population is 66,894 lines of M over 619 options and 787 closure routines, read from the total row of the tier measurement rather than added here.
- The delivered share is 572 divided by 66,894, which is 0.8551 per cent and is shown as 0.86 per cent. The 572 is the delivered option's exercised walk, which is wider than its published closure of five routines and 455 lines.
- The share of IFCAP's lines is 572 ÷ 118,645 = 0.4821 per cent, shown as 0.48. The share of VistA's lines is 572 ÷ 4,192,997 = 0.0136 per cent, shown as 0.014. The share of IFCAP's routine files is 7 ÷ 1,640 = 0.4268 per cent, shown as 0.43. The denominators are IFCAP's line count at `blueprint/tools/plan/scope.csv:8`, VistA's line count at `:3` and IFCAP's routine-file count at `:7`. The numerator is the delivered walk of 572 lines over 7 routines at `blueprint/tools/plan/tiers.csv:629`.
- The 4.14 points remaining are 5 per cent less the delivered 0.8551 per cent. The remaining lines are 2,773, being 5 per cent of 66,894 less the 572 delivered, and the 95 per cent slice is 66,894 times 0.95, which is 63,549. The three slices add back to 66,894.
- The full estimate is 12,329 / 38,436 / 64,543 hours: each tier's lines of M times the hours per line for the case times one plus the tier contingency, summed over the three tiers and rounded once at the end.
- The 5 per cent deducted is that estimate times 0.05, which is 616 / 1,922 / 3,227 hours. The 95 per cent basis is the estimate less the deduction, which is 11,713 / 36,514 / 61,316 hours.
- The tier cells on the 95 per cent basis are each tier's own product rounded, and they sum to the priced basis at every case: 1,217 + 3,464 + 7,032 = 11,713, 3,793 + 10,798 + 21,923 = 36,514, and 6,369 + 18,133 + 36,814 = 61,316.
- The duration is the critical path of 10,223 / 31,870 / 53,519 hours divided by 40 hours per effort-week, which is 255.6 / 796.8 / 1,338.0 effort-weeks. The milestone weeks divide the same way: 10,846 by 40 is 271.2, 25,436 by 40 is 635.9, 25,596 by 40 is 639.9, 30,876 by 40 is 771.9 and 31,870 by 40 is 796.8.
- Path 2's lines of M are 66,894 full, 3,345 deducted and 63,549 on the 95 per cent basis. The projected Rust lines are 66,894 times 7.4091, which is 495,624, with 24,781 deducted and 470,843 remaining.
- The 7.4091 lines of Rust per line of M is 4,238 divided by 572, measured on the one delivered option.
- The hours the 5 per cent deduction reaches beyond the delivered work are the 4.14 points read against the full estimate, which is 511 / 1,593 / 2,675 hours.
- The three of the seven obligations met on this tree are the obligation record's own count, at `blueprint/plan/22-customer-responsibilities.md:89`. The acceptance framework puts the same split at four met and three not, at `blueprint/plan/23-validation-and-acceptance-framework.md:227`; the obligation record governs, because the obligations are its subject, and the losing figure is noted here rather than dropped.
- The risk count is 21: sixteen recorded risks and five future-state risks. Eleven of the 21 are severe and four of the five future-state risks' owners are customer-facing or programme-facing.
- The three tier bars are drawn by Mermaid from the plot frame's floor, eight axis units below the zero tick, so a bar's height reads as its value times 1.1686 plus 8 rather than as its value. The renderer exposes no lever for the bar baseline: `xyChart` accepts only the palette and the data-label switch, and the axis minimum is already zero. The heights are computed from that frame in every Mermaid viewer, and the value labels and the breakdown table carry the recorded counts.
- The same block prints its three value labels at a size the renderer derives for itself from the bars' width and height and the label length, about four and a half times the axis text, because `xyChart` carries axis-label and title sizes and a switch for the value labels but no size for them, and the block's header may carry only palette theme variables. The labels are the recorded counts themselves, and both anomalies are library behaviour that no repository file can change.
- The quadrant positions are bands, not measurements: low maps to 0.20, medium to 0.62 and high to 0.85 on each axis, and points sharing a cell are spread along the likelihood axis in identifier order so that each is visible.
- The effort chart draws its bars in the three case colours. Its numerals, axis text and legend print in black (#000000), over mid-grey axis rules (#888888) and light-grey gridlines (#dddddd). Those ink and rule colours are the renderer's own furniture, so they carry no data meaning.
- The delivery timeline's milestone labels are placed beside their diamonds only while the axis room left allows them. Mermaid draws any wider label over its own diamond at every width. No in-block lever exists, because an init directive stops the renderer detecting the diagram at all. The print separates the crowded labels through the chart width the build supplies.

**Assumptions and open questions**

- Tier 2 and Tier 3 ports are not demonstrated, and every statement about either class is design intent rather than a measured result. Confidence: Low.
- The effort is calibrated on one measured record, so the range is about five times wide and the base figure is not a precision the evidence supports. Confidence: Low.
- The 40-hour effort-week is an assumption of the arithmetic, and no staffing level is fixed anywhere in this delivery, so effort-weeks are a unit of effort and not of elapsed time. Confidence: Low.
- Customer engineering hours are stated in no input, so Path 2's own engineering effort is named as an open question and carries no figure. Confidence: Low.
- The four options of WP-IFCAP-PRCM take the tier rule's default class because their entry routines exist in no package directory, so their closure and line cells are zero by construction rather than by measurement. Confidence: Low.
- Facility ingest, difference classification and per-facility proof are not sized: the estimate sizes porting on one VistA version, and the onboarding work is a decision the customer takes rather than a quantity the estimate carries. Confidence: Low.
- The work already delivered and the 5 per cent deducted overlap by 4.14 points, so the deduction reaches further than the delivered scope. Those points sit outside the priced 95 per cent basis, and a later commercial decision on them is separate from the priced quantity. Confidence: Low.
- Other facility versions are not measured, so the share of differences in each class is unknown. Every statement about a facility, its configuration or its cut-over is therefore design intent, carrying Medium where a recorded obligation fixes the design and Low where it does not. Confidence: Low or Medium.
- The three tiers' line cells sum to 82,585 lines against the union of 66,894, a difference of 15,691 lines, because a routine shared by two tiers is counted in each. The 66,894 lines are therefore the distinct-line count, and the tier sum is not a line total.
- The published tier hours print 64,542 at the high case because the printed cells are added after rounding, while the unrounded products give 64,543, which is the figure used here.
- The population union is 9,986 / 31,133 / 52,279 hours, lower than the tier sum because it charges each routine once. It is reported here so a reader can see the two figures side by side; the priced hours are the tier-summed hours, and the 66,894 lines stay the distinct-line count.
- The acceptance record is not signed: three process points and one file-listing rule await a human decision. Confidence: High, recorded.
- The recording was made on one Apple Silicon host under amd64 emulation, on one corpus and one pinned image, and no claim is made about other VistA instances. Confidence: High, recorded.
- The next increment's gate is closed: OPTION 10270 is not built, its delivery cases DO-01 to DO-03 read NOT COMPARED, zero lines were added, and its outcome limits read not measured. Confidence: High that it is not built.
- Section names follow the Blueprint artifact list. The Blueprint Program Overview deck was not available to confirm them.
- One statement from VA supply chain stakeholder input is used, is the customer's and is not verified: the candidate pilot sites and reference facilities. It appears only as risk R-FS-05 and no figure or design decision rests on it.

**Data files**

- [charts/5-path1-effort-by-tier.vl.json](charts/5-path1-effort-by-tier.vl.json), the chart specification for the effort by tier.
- [charts/5-path1-effort-by-tier.svg](charts/5-path1-effort-by-tier.svg), the rendered chart the pricing section prints.

No comma-separated data file is carried, because every list the offer holds fits inside the body: the 21 risks, the 9 milestones, the 7 obligations and the two paths' quantities are all listed in full.
