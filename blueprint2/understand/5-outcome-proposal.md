# Outcome proposal

## Executive summary

Tier 1 of the IFCAP port is feasible and demonstrated on one option; Tiers 2 and 3 are not demonstrated, and Tier 3 cannot be proved correct under the method's own evidence rules. IFCAP is the VistA package for purchasing and stock control; a corpus is the fixed set of recorded cases one option is compared against, and a tier is an effort class set by the hardest feature an option needs. A buyer is buying a proven method applied option by option, not a national replacement in one step.

OPTION 1901, the read-only purchase-order inquiry, matches 213 of 213 in-scope corpus cases, with 13 boundary and 5 crash-recovery cases counted apart. This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

The ported walk is 572 of 66,894 in-scope lines, so 0.86 per cent is delivered and 4.14 points of the first 5 per cent remain. On the 95 per cent basis, which is the full estimate less the 5 per cent deduction, Path 1 — the path where Blitzy completes the work — carries 11,713 / 36,514 / 61,316 hours at low, base and high, and 36,514 base hours is the quantity a price would be a function of.

Twenty-one risks are registered and eleven are severe; three sit on work the port has not reached, namely write paths, other facility versions and facility onboarding that is not yet sized.

Two decisions come next: confirm the three new-behaviour rules, and set the prices for the two paths.

## Feasibility assessment

Feasibility is answered per port tier, because the tier is how much machinery a ported option needs. One tier is proven on a single option, one is unmeasured, and one cannot be proved correct with the evidence method the work uses. The constraint that decides those answers is not effort: a port is derived from the M source and its data dictionary, and a recording is evidence about the original alone.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
xychart-beta
    title "Options by port tier"
    x-axis ["T1", "T2", "T3"]
    y-axis "Options" 0 --> 350
    bar [71, 218, 330]
```

*Tier 1 holds 71 options, one of which is proven end to end, while Tiers 2 and 3 hold 548 options between them and neither class is demonstrated. Bar chart, Mermaid.*

| Tier | Options | Lines of M | What it means |
|---|---|---|---|
| T1 | 71 | 10,388 | Read-only screen dialogue, and the class the delivered option belongs to |
| T2 | 218 | 26,163 | A FileMan facility decides the option, so a port needs a record-selection engine it does not have |
| T3 | 330 | 46,034 | A write path, an RPC, an HL7 driver or a background job, none reachable under a read-only comparison |

Four constraints bound every answer, and each rules out a cheaper route to one.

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
| T1 | Yes, demonstrated on one option | OPTION 1901 exercises 7 routines and 572 lines, passes five captures and matches 213 of 213 in-scope cases | Nothing the crate does not already have |
| T2 | Not demonstrated | All 218 are decided by a FileMan facility: 67 template calls, 140 queue blocks, 8 List Manager screens, 3 template references | A facility layer or M-side coexistence, plus a recording per option |
| T3 | Not reachable under the method's rules | Every one of the 330 names a write or an HL7 driver | A mutable store and a comparison that reads store state |

The export is eligible, and that answer is separate from the tier answers: 4,192,997 lines of M across 39,621 routine files, inside the 500,000 to 50,000,000 line band the eligibility rule sets. IFCAP holds 1,640 of those files and 118,645 of those lines, which is 4.139 per cent of the routine files and 2.830 per cent of the lines; the in-scope population is the 619 options, 787 closure routines and 66,894 lines they exercise.

The next increment is OPTION 10270, the delivery-order variant, and its gate is closed here. It is a Tier 1 option, and the reason it is not built is one dictionary definition rather than code difficulty: the field its screen reads is present, while the file-442 cross-reference the lookup selects is absent. The run records the gate and adds no lines of M, and its three designed delivery cases are not compared for want of a recording.

## Risk register

Twenty-one risks are registered: sixteen the plan's analysis records and five that follow from the twelve future-state rules. Each carries one category, a severity computed from an impact band and a likelihood band, a mitigation naming what implements it, an owner type and never a person, and a confidence. High impact with high or medium likelihood is severe, and medium impact with high likelihood is medium. Likelihood is high where the condition is already in the tree, medium where only a customer host or an unmade decision could show it, and low where a committed check enforces its absence.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", quadrantPointFill: "#0072B2" }
  xyChart: { showDataLabel: true }
---
quadrantChart
    title "Risks R-01 to R-08: likelihood against severity"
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
| R-05 | A data-accuracy finding is mistaken for something parity answers | High | High | High | VA programme |
| R-06 | The increment cannot be built because a dictionary cross-reference is absent | High | High | High | Customer; Blitzy engineering |
| R-07 | The effort calibration rests on one measured record | High | High | High | Blitzy engineering; Blitzy commercial |
| R-08 | No recording of the increment exists, so its cases are never compared | High | High | High | Team or recording owner |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", quadrantPointFill: "#0072B2" }
  xyChart: { showDataLabel: true }
---
quadrantChart
    title "Risks R-09 to R-16: likelihood against severity"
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
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", quadrantPointFill: "#0072B2" }
  xyChart: { showDataLabel: true }
---
quadrantChart
    title "Future-state risks R-FS-01 to R-FS-05: likelihood against severity"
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

*Three of the five future-state risks are severe and all five are likely, because each follows from a rule the common application must enforce rather than from a defect in the port. Quadrant chart, Mermaid; the positions restate bands, not measurements.*

| ID | Risk | Severity | Likelihood | Impact | Owner type |
|---|---|---|---|---|---|
| R-FS-01 | The estimate sizes porting on one VistA version, while facility ingest, classification and per-facility proof are unsized | High | High | High | Blitzy engineering; Blitzy commercial |
| R-FS-02 | Other facility versions differ in ways one version cannot show | High | Medium | High | Customer; Blitzy engineering |
| R-FS-03 | The three new-behaviour rules change write paths the port does not have | High | High | High | Customer; Blitzy engineering |
| R-FS-04 | Regional and national views need follow-ons outside this scope | Medium | High | Medium | VA programme |
| R-FS-05 | Pilot groups and reference sites need customer confirmation | Medium | High | Medium | Customer |

The register itself, the sixteen recorded risks first and the five future-state risks after them.

| ID | Risk | Category | Severity | Likelihood | Impact | Mitigation | Owner type | Confidence |
|---|---|---|---|---|---|---|---|---|
| R-01 | Data migration is excluded, so a data-accuracy defect is not repaired | Data | High | High | High | The exclusion is stated with its consequence | Blitzy engineering; customer | High |
| R-02 | Recording capacity falls short, so cases stay not compared | Customer | High | Medium | High | Recording is a named obligation, run through committed scripts | Team or recording owner; customer | High |
| R-03 | The line-3 directive notice is breached by a modified routine | Programme | Medium | Low | High | No file under the source export is modified | Blitzy engineering | High |
| R-04 | The iFAMS programme retires IFCAP before an increment lands | Programme | Medium | Low | High | The disposition is a customer decision | VA programme; customer | Medium |
| R-05 | A data-accuracy finding is mistaken for something parity answers | Data | High | High | High | The finding and its boundary are carried where acceptance reads them | VA programme | Low |
| R-06 | The increment cannot be built for a missing dictionary cross-reference | Technical | High | High | High | The gate record is its criterion, and the restore step adds the definition | Customer; Blitzy engineering | High |
| R-07 | The effort calibration rests on one measured record | Commercial | High | High | High | Every figure is a low, base and high range, with the weakness stated | Blitzy engineering; Blitzy commercial | High |
| R-08 | No recording of the increment exists, so its cases are never compared | Technical | High | High | High | An unrecorded case is never a pass | Team or recording owner | High |
| R-09 | A gate host lacks the pinned toolchain | Technical | Medium | Low | High | The toolchain is pinned, and a host without it reports not run | Blitzy engineering; customer | High |
| R-10 | The four findings in migrated code ship unremediated | Security | High | High | High | Each carries a verdict and a story before the port it gates | Blitzy engineering | High |
| R-11 | The database engine release behind the recordings cannot be named | Technical | Medium | High | Medium | A re-record on the new release precedes any claim resting on it | Customer; team or recording owner | High |
| R-12 | The published census differs from the measured one | Technical | Medium | High | Medium | The committed measurement files are the single source of every count | Blitzy engineering | High |
| R-13 | Two committed records disagree about a recording's presence | Technical | Medium | High | Medium | The verdicts in the report are what an acceptance reads | Blitzy engineering; team or recording owner | High |
| R-14 | The work's own record degrades | Programme | Medium | High | Medium | The commit, the ledger and the log are the audit | Blitzy engineering | High |
| R-15 | Both commercial rates are unset, so no price can be taken | Commercial | Medium | High | Medium | The set shows both formulas, and no artifact invents a rate | Blitzy commercial | High |
| R-16 | Tier 2 and Tier 3 options need facilities the crate lacks | Technical | High | Medium | High | Coexistence per option is stated, and the estimate can be revisited | Blitzy engineering | Medium |
| R-FS-01 | The estimate sizes porting on one version while onboarding is unsized | Commercial | High | High | High | The estimate's scope is stated, and the unsized work is named | Blitzy engineering; Blitzy commercial | Low |
| R-FS-02 | Other facility versions differ in ways one version cannot show | Technical | High | Medium | High | Facility ingest and baseline comparison are designed | Customer; Blitzy engineering | Low |
| R-FS-03 | The three new-behaviour rules change write paths the port lacks | Technical | High | High | High | The three rules are marked customer to confirm | Customer; Blitzy engineering | Low |
| R-FS-04 | Regional and national views need follow-ons outside this scope | Programme | Medium | High | Medium | The common record is in scope, and the views are a follow-on | VA programme | Low |
| R-FS-05 | Pilot groups and reference sites need customer confirmation | Customer | Medium | High | Medium | Both are named as customer decisions | Customer | Low |

Eleven of the 21 risks are severe: R-01, R-02, R-05, R-06, R-07, R-08, R-10 and R-16 among the recorded risks, and R-FS-01, R-FS-02 and R-FS-03 among the future-state ones. The three that sit on work the port has not reached are R-FS-01 on unsized onboarding, R-FS-02 on other facility versions and R-FS-03 on write paths the port does not have.

The five future-state risks are new to this offer and follow from rules the common application must enforce, so each is design intent carrying Low confidence.

## Defined scope of delivery

The delivery is the ported and proved work of IFCAP's in-scope options, and it stops at four exclusions. What is bought is an outcome proven option by option, against recorded behaviour, before anything is switched over. What is not bought is anything the four exclusions reach, and each exclusion is stated with the conclusion it removes.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", pie1: "#009E73", pie2: "#E69F00", pie3: "#0072B2" }
  xyChart: { showDataLabel: true }
---
pie showData
    title "In-scope lines of M by share"
    "Delivered 0.86 per cent" : 0.86
    "Rest of the first 5 per cent 4.14 per cent" : 4.14
    "Remaining 95 per cent" : 95
```

*The delivered slice is 572 of the 66,894 in-scope lines, so 0.86 per cent is delivered while 4.14 points of the first 5 per cent and the remaining 95 per cent are not. Pie chart, Mermaid.*

| Slice | Share | Lines of M |
|---|---|---|
| Delivered | 0.86 per cent | 572 |
| Rest of the first 5 per cent | 4.14 per cent | 2,773 |
| Remaining 95 per cent | 95.00 per cent | 63,549 |

| Included | What it is | What proves it is present |
|---|---|---|
| Ported and proved options | 619 options in 18 work packages over 787 closure routines and 66,894 lines, each accepted on recorded parity | The method that produced 213 of 213 in-scope cases for the one delivered option |
| The evidence method | A golden capture and a corpus per option, compared byte for byte after the documented normalisation | Five capture verdicts and one corpus verdict line for the delivered option |
| The common application code base | One Rust crate with a module group per work package family, its facility configuration and published module interface contracts (FBR-01, FBR-11) | The crate as it stands at the base commit |
| The gate record for the next increment | The five checks over OPTION 10270 and the result that closes its gate | The recorded gate, with the restore step that reverses it |
| Security remediation of the four findings in migrated code | A verdict and a remediation story per finding, sequenced before the port it gates | The finding register naming the four, and the backlog carrying them |

| Excluded | What the exclusion means | What a reader may no longer conclude |
|---|---|---|
| Data migration | Globals stay where they are: the port reads an export and writes nothing | No acceptance is a data-integrity claim, and a data-accuracy defect is untouched |
| Infrastructure and hosting moves | No host, service or managed platform is added; the recording host stays a customer obligation | The delivery does not move where VistA runs |
| New business capability and user interface redesign | No screen is added, removed or changed, and the front end stays byte-identical | No later increment is a redesign, and no new screen is expected |
| Replacement of VistA functions by the iFAMS programme | IFCAP's disposition is a customer decision and is planned nowhere | The delivery neither replaces a VistA function nor settles IFCAP's future |

Five things come from outside the delivery and each is another party's to supply: source access, a build host with the pinned toolchain, a Docker host carrying the pinned recording image, named reviewers, and the customer's own decisions. Customer responsibilities names each of the seven obligations beside the milestone it gates.

Two conclusions sit beside those four. No acceptance decision is taken by the delivery: acceptance stays a recorded deliberate act on evidence that already exists. And no rate, price, term, calendar date or staffing level is bought, because every duration is stated in effort-weeks from the start.

The twelve future-state rules fall into three delivery scope classes, and the class decides what the delivery owes for each rule.

| Delivery scope class | Rules | What the delivery does with them |
|---|---|---|
| In delivery scope | FBR-01, FBR-03, FBR-04, FBR-05, FBR-11, and the common record of FBR-12 | Designed, required and traced, and inside what is bought |
| Designed for rollout, not delivered | FBR-02, FBR-06, FBR-07 | Designed so that facility-by-facility adoption has a shape, and excluded from the delivery |
| New behaviour, customer to confirm | FBR-08, FBR-09, FBR-10 | Intended parity differences on write paths, marked customer to confirm before they are built |

The rules are listed once, with the reason each exists and the component that enforces it, in the business rules and security appendix. The three new-behaviour rules change what the application does rather than how it is delivered, and they are the first of the two decisions the offer waits on.

## Engineering outcome specification

Every later ported option is held to four measurable limits, applied to its own display and its own world. A limit is a threshold a reviewer applies without judgement, and where nothing can be measured it reads not measured, with its reason, rather than a projected number. The same four apply to every option, so no later increment can invent a softer measure.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333" }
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
| Every in-scope case matches | The decision point before any limit is measured | Whether the option is measured | High |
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

The standard carries to every later option unchanged: the same four limits, the same units and run counts, the same base comparison, and a tightening that is stated rather than silent. A limit is never loosened, and none is met by normalising a transcript, editing a capture, retrying a recording until it agrees, or supplying a caller's identity.

Three measures complete the standard and none is a timing. Parity coverage requires every exercised input class to carry at least one recorded case, and the delivered option covers four classes of four. Documentation completeness is the share of the document checker's seven checks that pass, which is seven of seven. Reproducibility means two recording runs produce byte-identical transcripts, and a recording whose digest list disagrees is rejected rather than compared.

The delivered option is the model outcome, and the increment is recorded as not measured rather than as met: three of the four limits have no subject here, because the function and the world it would add do not exist. What turns those rows into values is a restore, the missing definition and a recording, in that order.

## Delivery timeline

Nine milestones are measured in effort-weeks from the start, and none of them is a date. A milestone is reached when its evidence exists, which is why two rows in the chain cannot be reached by waiting. One second of the chart's time axis stands for one effort-week.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", critBkgColor: "#D55E00", taskBkgColor: "#56B4E9" }
  xyChart: { showDataLabel: true }
---
gantt
    %% Mermaid reads a decimal time value as no date at all, so each week figure is
    %% written in milliseconds and the axis prints whole seconds, one second a week.
    dateFormat x
    axisFormat %s
    title Base-case effort-weeks from start
    section Duration groups
    Purchasing family, wave 1 :g1, 0, 271200
    Remaining IFCAP families :g2, 271200, 771900
    Cross-package waves :g3, 0, 796800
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
| Cross-package waves | 0 | 796.8 | 3,385 / 10,551 / 17,719 |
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

The three groups are three readings of the same hours. The purchasing family reaches its latest finish at 271.2 effort-weeks on 10,846 base hours, the remaining IFCAP families at 771.9 on 30,876, and the cross-package waves at 796.8 on 31,870, which is also the chain's last finish because those waves contain the critical path. The low and high cases are 255.6 and 1,338.0 effort-weeks on the same arithmetic.

What the timeline does not promise matters as much as what it does. No staffing level is fixed, so effort-weeks measure effort and not elapsed time, and a reader who divides them by a team size makes that reader's own assumption. A milestone is reached when its evidence exists, not when a phase was scheduled. No calendar date appears anywhere, because the start is the customer's to supply.

Three conditions slip the chain, and each is visible rather than gradual. A missing dictionary definition holds M-03 and M-04, and with them the family M-05 closes. A shortfall in recording capacity keeps unrecorded cases out of the evidence, so the wave needing them cannot close. Added scope, such as the unsized onboarding work, moves the last finish without moving the chain.

## Customer responsibilities

Seven obligations belong to the customer, and none of them carries an hour figure anywhere in the inputs. Each is named in words rather than by an identifier, and each is joined to the milestone it gates, so what waits on an unanswered obligation is visible rather than implied.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333" }
  xyChart: { showDataLabel: true }
---
flowchart LR
    S1["Source access"] --> G1["M-01 and M-02"]
    S2["Build host with the pinned toolchain"] --> G1
    S3["A Docker host and its image"] --> G5["M-05"]
    S4["Recording capacity"] --> G5
    S5["Security review"] --> G5
    S6["The customer's decisions"] --> G6["M-06"]
    S7["Named reviewers"] --> G9["M-09"]
```

*Every customer obligation gates a milestone, and three of them gate the same one, so the increment family cannot close until recording, capacity and the security review all arrive. Flowchart, Mermaid.*

| Node | What it is | When it is needed | What its absence costs | Confidence |
|---|---|---|---|---|
| Source access | Read access to the export and the delivered records; no write access is asked for | Before the first phase closes, and throughout | No measurement runs and every citation becomes unverifiable | High |
| Build host with the pinned toolchain | A host with the pinned Rust toolchain and a C linker | Before the baseline milestone, and on every host running the gates | The gate criteria read as not run and the baseline stays unproved | High |
| Docker host with the pinned image | A host running the original, and the image by tag and digest | Before any increment's recording | No recording exists, so its cases are not compared | High |
| Recording capacity | Time for the two-run recording procedure on a fresh container, digest list last | From the increment's recording, and continuously afterwards | Unrecorded cases stay not compared, and none is softened to a pass | Low |
| Security review | Review of the thirteen findings, four in migrated code, and the remediations planned | Before the port each finding gates, and before the final milestone | The four ship unremediated, and no acceptance is a security claim | Low |
| The customer's decisions | Five answers: IFCAP's future, the four exclusions, the security sign-off, the target engine release, and the missing definition | The programme answer before the first later package, the definition before the build, the rest before the final milestone | Later packages wait, the increment stays not started, and no acceptance is taken | Low |
| Named reviewers | One acceptance reviewer and one security reviewer | The security reviewer before the build, the acceptance reviewer before the final milestone | No window can close, and the record keeps reading not accepted | Low |

One environment change is inside the scope and is not a hosting move. A database engine release upgrade happens inside the recording image: the image stays where it is and only its release changes. The check that proves parity survives the move is a re-record of the five captures and the corpus on the new release, with the same verdicts, before any claim rests on it.

A missed obligation is recorded rather than absorbed: it becomes a ledger row and a log entry, committed with the work it degrades, and no claim resting on it is softened or filled with an invented figure. A case with no recording stays not compared, and nothing is called accepted because time passed.

## Validation and acceptance framework

Required evidence is anything a reviewer can open without running anything: the capture verdicts, the corpus verdict line, the per-case verdicts behind it, the two-run identity of the recording, the digest list, the gate record, the static gates and the acceptance record itself. Fifteen evidence items make up the set, and fourteen exist on this tree. The fifteenth is the customer's own, and it is the one an acceptance is made of.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333" }
  xyChart: { showDataLabel: true }
---
flowchart TD
    A["M-01 gate recorded"] --> B["M-02 baseline re-confirmed"]
    B --> C["M-03 fixture world"]
    C --> D["M-04 recording"]
    D --> E["M-05 family closed"]
    E --> F["M-06 foundations ported"]
    F --> G["M-07 mid-chain closed"]
    G --> H["M-08 slice delivered"]
    H --> I["M-09 readiness for acceptance"]
    I --> J["Accept or reject"]
```

*Each milestone hands its evidence to a review window the customer controls, and the chain ends in a recorded decision rather than in a status. Flowchart, Mermaid.*

| Node | What it is | The gate that precedes it | Confidence |
|---|---|---|---|
| M-01 gate recorded | The five checks over OPTION 10270 and the result that closes it | None: it is the chain's first row | High |
| M-02 baseline re-confirmed | The delivered option's captures, corpus and test counts as they stand | Window RW-1, five working days | High |
| M-03 increment fixture world | The fixtures and expected transcripts, before any Rust change | Window RW-2, five working days | High |
| M-04 increment recording | The recording, two runs identical, digest list last | Window RW-3, ten working days, reviewed case by case | High |
| M-05 increment family closed | The purchasing family's Tier 1 work ported and proved | None of its own: it waits on the three before it | High |
| M-06 foundations ported | The three foundations everything calls | Window RW-4, ten working days | High |
| M-07 mid-chain closed | The mid-chain packages and the consumers | None of its own: it waits on M-06 | High |
| M-08 IFCAP slice delivered | All 18 work packages closed and 619 options decided | None of its own: it waits on M-05 and M-06 | High |
| M-09 readiness for acceptance | Every criterion satisfied and its evidence recorded | Window RW-5, ten working days | High |
| Accept, accept with conditions, or reject | The reviewer's recorded decision, the only thing that constitutes acceptance | The evidence set read in full | High |

Verdict handling is the crate's own vocabulary, and two of its five values can support an acceptance.

| Verdict | Effect at acceptance |
|---|---|
| Pass | Supports acceptance for a capture case, and a pass that becomes a failure blocks it as a regression |
| Match | Supports acceptance for a corpus case, for the cases it names and no others |
| Mismatch | Blocks acceptance, and is closed by a correction to the port and a re-run, never by editing a recording |
| Boundary and quarantined | Reported, never counted towards an acceptance, and never a pass |
| Not compared | Never supports acceptance: a case with no usable recording cannot carry a parity claim for its option |

Acceptance is a recorded, deliberate act and it is not inferred. Until the reviewer writes the decision into the acceptance record the item is not accepted, however complete its evidence, and the record reads not accepted today. Three decisions are exhaustive, accept, accept with conditions or reject, and there is no accepted-in-part state.

A review window opens on a milestone and on nothing else, and closes five or ten working days later. A window that closes without a decision records no decision, and the item is not treated as accepted by default. The decision, the ledger row and any log entry it relies on are committed together.

A rejected item is routed rather than dropped: it becomes a story naming the failing criterion, and it returns through the same evidence items it failed on. Four moves are refused outright — editing a recording, normalising a transcript, relaxing a criterion during a re-review, and counting a case with no recording as evidence.

Recording, review and sign-off are the customer's, and no artifact can produce any of the three. Three of the seven obligations are met on this tree and four are not, and the four that are not are what an acceptance is made of.

The delivered option is the model acceptance, with its evidence recorded and its acceptance not taken. Five captures pass, the corpus line reads 213 of 213 in-scope cases matched, and 209 tests run with none failing, yet the record reads not accepted because three process points and one file-listing rule await a human decision. A review is not an acceptance.

## Pricing for both options

Two paths are offered, and they are not two amounts for the same thing. Path 1 buys the finished outcome, with Blitzy carrying the estimate risk; Path 2 buys platform usage over the same scope and leaves the engineering to the customer's team. No amount appears in either, because the two commercial rates are not set.

![Hours on the 95 per cent basis rise from 3,793 at Tier 1 to 21,923 at Tier 3, in a range that widens with the tier. Grouped bar, Vega-Lite.](charts/5-path1-effort-by-tier.svg)

*Hours on the 95 per cent basis rise from 3,793 at Tier 1 to 21,923 at Tier 3, in a range that widens with the tier. Grouped bar, Vega-Lite.*

| Tier | Low hours | Base hours | High hours |
|---|---|---|---|
| T1, read-only screen dialogue | 1,217 | 3,793 | 6,369 |
| T2, a FileMan facility | 3,464 | 10,798 | 18,133 |
| T3, a write path or an interface | 7,032 | 21,923 | 36,814 |
| Total | 11,713 | 36,514 | 61,316 |

Chart data and spec: [charts/5-path1-effort-by-tier.vl.json](charts/5-path1-effort-by-tier.vl.json)

Path 1, the path where Blitzy completes the work, priced on the 95 per cent basis.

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

Path 2, the path where the customer's team completes the work on the Blitzy platform.

| Quantity | Low | Base | High |
|---|---|---|---|
| Lines of M to ingest: full, 5 per cent deducted, 95 per cent basis | 66,894, 3,345 and 63,549 | same | same |
| Lines of Rust expected to be generated: full, 5 per cent deducted, 95 per cent basis | 495,624, 24,781 and 470,843 | same | same |
| Basis of the Rust lines | 7.4091 lines of Rust per line of M, measured on the delivered option as 4,238 divided by 572; Low confidence, because it is a one-point projection | | |
| Your own engineering hours | Not stated in any input, and listed as an open question | | |

[PLATFORM PRICE]

Path 2 carries no range, because the plan gives one projection: its low, base and high quantities are equal by construction.

The 5 per cent deducted is not the work already delivered. On a proportional reading the deduction exceeds the delivered 0.86 per cent by 4.14 percentage points, which is 511 / 1,593 / 2,675 hours at low, base and high, at Low confidence. Whether that work is inside or outside the priced basis is a commercial decision, not something this offer settles.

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

**Citations**

Feasibility assessment. Tier counts and lines, VERIFIED, `blueprint/tools/plan/tiers.csv:621-623` and the total row at `:636`; the four facilities that decide Tier 2, VERIFIED, `blueprint/plan/17-transformation-feasibility-assessment.md:127-128`; the tier-by-tier answer, VERIFIED, `blueprint/plan/17-transformation-feasibility-assessment.md:124-128`; the constraints, VERIFIED, `:73-83`; the ranked unknowns, VERIFIED, `:91-99`; the repository totals and the IFCAP share, VERIFIED, `blueprint/tools/plan/scope.csv:2-3`, `:7-8`, `:9-10` and the eligibility verdict at `:14`; the delivered option's exercised walk, VERIFIED, `blueprint/tools/plan/tiers.csv:69` and `:629`; the corpus verdict, VERIFIED, `rust/ifcap-po-inquiry/REPORT.md:2146`; the closed gate and the increment's class, VERIFIED, `blueprint/plan/17-transformation-feasibility-assessment.md:181-195` and `blueprint/tools/plan/tiers.csv:489`.

Risk register. The impact bands, likelihood bands, severity matrix, categories and owner types, VERIFIED, `blueprint/plan/18-risk-register.md:81-128`; risks R-01 to R-05, VERIFIED, `:144-148`; risks R-06 to R-16, VERIFIED, `:154-164`; the notice counts behind R-03, VERIFIED, `blueprint/understand/data/notices.csv:3-4`; the four findings in migrated code behind R-10, VERIFIED, `blueprint/understand/08-security-and-vulnerability-assessment.md:202`; the five future-state risks, INFERRED, derived from the delivery scope classes and the record's own owner types.

Defined scope of delivery. The deliverables, VERIFIED, `blueprint/plan/19-defined-scope-of-delivery.md:76-92`; the four exclusions and their consequences, VERIFIED, `:128-133`; what is not bought, VERIFIED, `:178-182`; the in-scope lines, VERIFIED, `blueprint/tools/plan/tiers.csv:636`; the delivered lines, VERIFIED, `blueprint/tools/plan/tiers.csv:629`; the 213 of 213 line, VERIFIED, `rust/ifcap-po-inquiry/REPORT.md:2146`.

Engineering outcome specification. The four limits with their units, procedures and values, VERIFIED, `blueprint/plan/20-engineering-outcome-specification.md:76-128`; the increment's not-measured values, VERIFIED, `:132-139`; the standard for every later option, VERIFIED, `:147-161`; the three measures that are not timings, VERIFIED, `:173-177`.

Delivery timeline. The milestone chain and its durations, VERIFIED, `blueprint/plan/21-delivery-timeline.md:98-108`; the three duration groups and their arithmetic, INFERRED, `:184-189`; the critical path, VERIFIED, `blueprint/plan/13-implementation-sequencing.md:221`; the rule that no milestone carries a date, VERIFIED, `blueprint/plan/21-delivery-timeline.md:92`.

Customer responsibilities. The seven obligations, VERIFIED, `blueprint/plan/22-customer-responsibilities.md:81-87`; the database engine release as a customer-owned change, VERIFIED, `:95-104`; escalation and record, VERIFIED, `:124-134`.

Validation and acceptance framework. The evidence items, VERIFIED, `blueprint/plan/23-validation-and-acceptance-framework.md:93-109`; the acceptance process, VERIFIED, `:135-143`; verdict handling, VERIFIED, `:162-171`; the review windows, VERIFIED, `:195-203`; remediation, VERIFIED, `:216-223`; the customer's part, VERIFIED, `:229-237`.

Pricing for both options. Tier lines, VERIFIED, `blueprint/tools/plan/tiers.csv:621-623`; the in-scope total, VERIFIED, `:636`; hours per line of M and the Rust projection, VERIFIED, `blueprint/plan/10-effort-estimation.md:188-190` and `:218`; the tier hours before the 5 per cent, VERIFIED, `:228-230`; the critical path hours, VERIFIED, `blueprint/plan/13-implementation-sequencing.md:221`; the two commercial rates being unset, VERIFIED, `blueprint/plan/24-pricing.md:100`.

Executive summary. The corpus verdict and the four case classes, VERIFIED, `rust/ifcap-po-inquiry/REPORT.md:2139-2146`; the delivered lines, VERIFIED, `blueprint/tools/plan/tiers.csv:629`.

**How each figure was measured**

- The in-scope population is 66,894 lines of M over 619 options and 787 closure routines, read from the total row of the tier measurement rather than added here.
- The delivered share is 572 divided by 66,894, which is 0.8551 per cent and is shown as 0.86 per cent. The 572 is the delivered option's exercised walk, which is wider than its published closure of five routines and 455 lines.
- The 4.14 points remaining are 5 per cent less the delivered 0.8551 per cent. The remaining lines are 2,773, being 5 per cent of 66,894 less the 572 delivered, and the 95 per cent slice is 66,894 times 0.95, which is 63,549. The three slices add back to 66,894.
- The full estimate is 12,329 / 38,436 / 64,543 hours: each tier's lines of M times the hours per line for the case times one plus the tier contingency, summed over the three tiers and rounded once at the end.
- The 5 per cent deducted is that estimate times 0.05, which is 616 / 1,922 / 3,227 hours. The 95 per cent basis is the estimate less the deduction, which is 11,713 / 36,514 / 61,316 hours.
- The tier cells on the 95 per cent basis are each tier's own product rounded, and they sum to the priced basis at every case: 1,217 + 3,464 + 7,032 = 11,713, 3,793 + 10,798 + 21,923 = 36,514, and 6,369 + 18,133 + 36,814 = 61,316.
- The duration is the critical path of 10,223 / 31,870 / 53,519 hours divided by 40 hours per effort-week, which is 255.6 / 796.8 / 1,338.0 effort-weeks. The milestone weeks divide the same way: 10,846 by 40 is 271.2, 25,436 by 40 is 635.9, 25,596 by 40 is 639.9, 30,876 by 40 is 771.9 and 31,870 by 40 is 796.8.
- Path 2's lines of M are 66,894 full, 3,345 deducted and 63,549 on the 95 per cent basis. The projected Rust lines are 66,894 times 7.4091, which is 495,624, with 24,781 deducted and 470,843 remaining.
- The 7.4091 lines of Rust per line of M is 4,238 divided by 572, measured on the one delivered option.
- The hours the 5 per cent deduction reaches beyond the delivered work are the 4.14 points read against the full estimate, which is 511 / 1,593 / 2,675 hours.
- The risk count is 21: sixteen recorded risks and five future-state risks. Eleven of the 21 are severe and four of the five future-state risks' owners are customer-facing or programme-facing.
- The quadrant positions are bands, not measurements: low maps to 0.20, medium to 0.62 and high to 0.85 on each axis, and points sharing a cell are spread along the likelihood axis in identifier order so that each is visible.
- The effort chart draws its bars in the three case colours. Its numerals, axis text and legend print in black (#000000), over mid-grey axis rules (#888888) and light-grey gridlines (#dddddd). Those ink and rule colours are the renderer's own furniture, so they carry no data meaning.

**Assumptions and open questions**

- Tier 2 and Tier 3 ports are not demonstrated, and every statement about either class is design intent rather than a measured result. Confidence: Low.
- The effort is calibrated on one measured record, so the range is about five times wide and the base figure is not a precision the evidence supports. Confidence: Low.
- The 40-hour effort-week is an assumption of the arithmetic, and no staffing level is fixed anywhere in the plan, so effort-weeks are a unit of effort and not of elapsed time. Confidence: Low.
- Customer engineering hours are stated in no input, so Path 2's own engineering effort is named as an open question and carries no figure. Confidence: Low.
- Four options take the tier rule's default class because their entry routines sit in no package directory, so their closure and line cells are zero by construction rather than by measurement. Confidence: Low.
- Facility ingest, difference classification and per-facility proof are not sized: the estimate sizes porting on one VistA version, and the onboarding work is a decision the customer takes rather than a quantity the estimate carries. Confidence: Low.
- The work already delivered and the 5 per cent deduction overlap by 4.14 points, so the deduction reaches further than the delivered scope and whether that work is inside or outside the priced basis is a commercial decision. Confidence: Low.
- Every statement about a facility, its configuration or its cut-over is design intent, carrying Medium where a recorded obligation fixes the design and Low where it does not. Confidence: Low or Medium.
- The three tiers' line cells sum to 82,585 lines against the union of 66,894, a difference of 15,691 lines, because a closure routine shared by two options of the same tier is counted once per tier. The tier sum is therefore not a total and no figure here rests on adding tiers.
- The published tier hours print 64,542 at the high case because the printed cells are added after rounding, while the unrounded products give 64,543, which is the figure used here.
- The population union is 9,986 / 31,133 / 52,279 hours, lower than the tier sum because it charges each routine once. It is reported here so a reader can see the two figures side by side; the priced basis is the tier sum.
- Section names follow the Blueprint artifact list. The Blueprint Program Overview deck was not available to confirm them.
- One statement from VA supply chain stakeholder input is used, is the customer's and is not verified: the candidate pilot sites and reference facilities. It appears only as risk R-FS-05 and no figure or design decision rests on it.

**Data files**

- `charts/5-path1-effort-by-tier.vl.json`, the chart specification for the effort by tier.
- `charts/5-path1-effort-by-tier.svg`, the rendered chart the pricing section prints.

The chart specification is the only file the offer links. No comma-separated data file is carried, because every list the offer holds fits inside the body: the 21 risks, the 9 milestones, the 7 obligations and the two paths' quantities are all listed in full.
