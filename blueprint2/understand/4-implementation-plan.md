# Implementation plan

## Executive summary

The work is the IFCAP slice of VistA: 619 purchasing and inventory menu options and the M routines each one runs. It carries the evidence that proves each Rust port reproduces its original. It is planned as 623 stories in 18 work packages, worked in 14 ordered steps. Each option and each facility moves only on recorded parity, and the staffing level and rollout are approved on that parity.

Five findings carry the decision.

- **The backlog is fixed and countable.** 623 stories cover 619 options plus 4 security findings in migrated code. 18 epics cover the whole population, and no option sits in two packages. Most work is in the first two waves: 193 and 229 options.
- **Effort is 38,436 hours at base by tier, and 31,133 hours is the programme figure.** The tier sum counts a shared routine once per tier, so it overstates the work by 15,691 lines. The population union of 66,894 lines, counted once, is the figure to price. The range is 9,986 to 52,279 hours.
- **The critical path is 796.8 effort-weeks at base, and it is effort and not elapsed time.** No staffing level is fixed anywhere in the plan, so the duration is 40 hours a week on the longest chain of dependent steps. Fixing the engineer count is what turns it into elapsed time.
- **Authority moves option by option on evidence.** Five waves put 289 of the 619 options on a route to Rust authority; the 330 write-path options stay in M permanently. A wave rolls back by reverting one Rust commit, never by changing a routine under the VistA packages.
- **The proof standard already exists.** The one ported option passes 209 tests and matches 213 of 213 in-scope cases, with the 13 boundary and 5 crash-recovery cases counted apart. Every later option is held to that standard. This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances.

**Next step: fix the staffing level.** A team size turns the effort-weeks into elapsed time. Nothing else in the plan waits on a decision the customer has not already been asked for.

## Engineering backlog

The backlog holds one story per IFCAP option and one epic per work package, plus four stories for the security findings in migrated code. Every story names the option it ports, the branch, the measured row behind its closure, the closing criterion and that criterion's test. Nothing smaller than a task is described, because a task is the smallest unit with a proof of its own.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
xychart-beta
    title "Stories by wave"
    x-axis ["Wave 1 (193)", "Wave 2 (229)", "Wave 3 (94)", "Wave 4 (14)", "Wave 5 (89)", "Security (4)"]
    y-axis "Stories" 0 --> 250
    bar [193, 229, 94, 14, 89, 4]
```

*The first two waves hold 422 of the 619 option stories, and the last two close a handful of self-contained families. Bar chart, Mermaid.*

| Bar | Value | Unit | What it means |
| --- | ---: | --- | --- |
| Wave 1 | 193 | option stories | the increment family, `WP-IFCAP-PRCH`, the largest package |
| Wave 2 | 229 | option stories | the three foundations everything calls |
| Wave 3 | 94 | option stories | the mid-chain and the consumer families |
| Wave 4 | 14 | option stories | the sink and the three self-contained families |
| Wave 5 | 89 | option stories | the three families entered outside the IFCAP routine tree |
| Security | 4 | stories | the four findings in migrated code, carried as stories in wave 1 |

The stories by wave and tier, counted per option:

| Wave | Tier 1 | Tier 2 | Tier 3 | Options |
| --- | ---: | ---: | ---: | ---: |
| Wave 1 | 14 | 58 | 121 | 193 |
| Wave 2 | 30 | 83 | 116 | 229 |
| Wave 3 | 9 | 40 | 45 | 94 |
| Wave 4 | 2 | 4 | 8 | 14 |
| Wave 5 | 16 | 33 | 40 | 89 |
| Total | 71 | 218 | 330 | 619 |

**Units and identifiers.** An epic carries its work package's identifier, `WP-IFCAP-<family>`; a story carries `ST-<family>-<IEN>`, so option 1901 is `ST-PRCH-1901`. The increment's story keeps `INC-1`, which the gate record and the ledger already use. A security story carries the finding's own identifier, such as `SEC-06` and its peers.

**Increment 1's story, and its gate.** OPTION 10270 `PRCH DISPLAY DELIVERY ORDER` is the first story of `WP-IFCAP-PRCH`, and it delivers no code. The variant selects a cross-reference on file 442, and that cross-reference is absent from the VistA packages. So its three cases are `NOT COMPARED`, it adds zero routines and zero lines of M, and its outcome is `NOT STARTED`. Confidence is High, because a recorded gate result and not an inference decides it.

**The four security stories.** Four of the thirteen security findings fall in migrated code.

| Security finding | Severity, CWE | What the code path lacks | Disposition |
| --- | --- | --- | --- |
| `SEC-06`, the display path | Medium, CWE-862 | a key check | code change |
| `SEC-11`, the recording harness | Medium, CWE-345 | a trust root outside the capture folder | code change |
| `SEC-12`, the store | Low, CWE-754 | a completeness check on its global roots | code change |
| `SEC-13`, the bridge | Low, CWE-306 | authentication, by design | preservation |

Each carries its own proving test, sequenced before the port it gates, and none is closed today.

**Coverage checks.** 619 story rows carry 619 distinct option identifiers, so no option is doubled and none dropped. 18 epics sit in 14 steps, four of which group three packages each, so the step table carries 22 package placements for 18 epics. Every story's criterion resolves to one of 18 work-package keys or to the increment's own. Four stories carry the rule's fallback instead of a measured closure, and their first task resolves the entry point rather than porting it.

The full register lists all 623 stories with their epic, option, tier, wave and criterion: [data/4-backlog.csv](data/4-backlog.csv). It groups as five waves over 18 epics. A decision turns on the wave-1 rows, which carry both the increment and the four security findings.

## Effort estimation

Effort is quoted in hours of engineering effort, and every cell is copied from a committed measurement or computed from the rate ladder below. Three views exist and they differ by what they count: per tier, per work package, and over the population union. The third is the programme figure, because a routine shared by two tiers or two packages is ported once and not twice.

![Write-path options carry most of the effort, 23,077 base hours at Tier 3, in the widest range of 7,402 to 38,751 hours. Grouped bar, Vega-Lite.](charts/4-effort-by-tier.svg)

*Write-path options carry most of the effort, 23,077 base hours at Tier 3, in the widest range of 7,402 to 38,751 hours. Grouped bar, Vega-Lite.*

| Bar | Value | Unit | What it means |
| --- | ---: | --- | --- |
| T1, low case | 1,281 | hours after contingency | read-only roll-and-scroll options: 71 options, 10,388 lines of M |
| T1, base case | 3,992 | hours after contingency | read-only roll-and-scroll options: 71 options, 10,388 lines of M |
| T1, high case | 6,704 | hours after contingency | read-only roll-and-scroll options: 71 options, 10,388 lines of M |
| T2, low case | 3,646 | hours after contingency | FileMan template, date prompt, queue or screen control: 218 options, 26,163 lines of M |
| T2, base case | 11,367 | hours after contingency | FileMan template, date prompt, queue or screen control: 218 options, 26,163 lines of M |
| T2, high case | 19,087 | hours after contingency | FileMan template, date prompt, queue or screen control: 218 options, 26,163 lines of M |
| T3, low case | 7,402 | hours after contingency | write path, RPC, HL7 driver or background job: 330 options, 46,034 lines of M |
| T3, base case | 23,077 | hours after contingency | write path, RPC, HL7 driver or background job: 330 options, 46,034 lines of M |
| T3, high case | 38,751 | hours after contingency | write path, RPC, HL7 driver or background job: 330 options, 46,034 lines of M |

Chart data and spec: [charts/4-effort-by-tier.vl.json](charts/4-effort-by-tier.vl.json)

The rounded high-case cells sum to 64,542 hours; the unrounded products sum to 64,543.11 hours, and the tier sum rounds that to 64,543 hours.

**The tier rule.** An option takes the class of the highest-tier feature on the routine path the port would exercise. The whole text of every routine the option names does not decide it. A single queue call anywhere on that path makes the whole option Tier 2, however many plain reads surround it. The rule yields three tiers with no residual class: 71 plus 218 plus 330 is 619.

**The rate ladder.** One measured record and two anchors produce three rates in hours per line of M.

| Rate | Hours per line of M | Derivation |
| --- | ---: | --- |
| Low | 0.1072 | 0.5612 multiplied by 0.1910, the option's own share of the crate's source, so a later package pays only for what is peculiar to its options |
| Base | 0.3342 | the midpoint of the two ends, because the record does not say where between them the option's own effort sits |
| High | 0.5612 | 321 completed hours divided by the 572 lines of the ported option's exercised closure |

**Contingency.** Contingency adds 15 per cent to base hours at Tier 1, 30 per cent at Tier 2 and 50 per cent at Tier 3. Weighted by the tier lines of M, the blended factor is 1.3926. The percentages are an assumption, not a measurement. Nothing in the repository measures what a FileMan template or a write path costs in Rust, and no arithmetic validates the percentages.

**Effort per tier, before and after contingency.**

| Tier | Base effort before contingency, low / base / high, hours | Contingency | Effort after contingency, low / base / high, hours |
| --- | --- | ---: | --- |
| T1 | 1,113.6 / 3,471.7 / 5,829.7 | 15 per cent | 1,281 / 3,992 / 6,704 |
| T2 | 2,804.7 / 8,743.7 / 14,682.7 | 30 per cent | 3,646 / 11,367 / 19,087 |
| T3 | 4,934.8 / 15,384.6 / 25,834.3 | 50 per cent | 7,402 / 23,077 / 38,751 |
| Tier-local sum | 8,853.1 / 27,599.9 / 46,346.7 | 1.3926 blended | 12,329 / 38,436 / 64,543 |

**The three sums, and why they differ.** The tier rows sum to 82,585 lines of M and the 18 package rows to 83,244, against a union of 66,894 lines. The tier rows sit 15,691 lines above the union, the package rows 16,350. In both cases a shared utility is counted once per tier or per package. The tier sum of 38,436 base hours and the package-local sum of 38,617 base hours are sums, not totals. The union figure of 31,133 hours at base is the programme figure.

| View | Lines of M counted | Low, hours | Base, hours | High, hours |
| --- | ---: | ---: | ---: | ---: |
| Tier-local sum | 82,585 | 12,329 | 38,436 | 64,543 |
| Package-local sum | 83,244 | 12,387 | 38,617 | 64,849 |
| Population union, the programme figure | 66,894 | 9,986 | 31,133 | 52,279 |

**Effort per work package**, in the partition's own order, with the contingency factor averaged over the package's tier mix:

| Work package | Options | Lines of M | Factor | Low, hours | Base, hours | High, hours |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `WP-IFCAP-PRC1` | 2 | 26 | 1.3000 | 4 | 11 | 19 |
| `WP-IFCAP-PRC2` | 1 | 118 | 1.5000 | 19 | 59 | 99 |
| `WP-IFCAP-PRC5` | 1 | 211 | 1.1500 | 26 | 81 | 136 |
| `WP-IFCAP-PRCA` | 50 | 12,578 | 1.3350 | 1,800 | 5,612 | 9,423 |
| `WP-IFCAP-PRCB` | 52 | 3,985 | 1.3587 | 580 | 1,809 | 3,039 |
| `WP-IFCAP-PRCD` | 12 | 895 | 1.3875 | 133 | 415 | 697 |
| `WP-IFCAP-PRCE` | 14 | 5,109 | 1.4464 | 792 | 2,470 | 4,147 |
| `WP-IFCAP-PRCF` | 71 | 9,882 | 1.3718 | 1,453 | 4,530 | 7,608 |
| `WP-IFCAP-PRCG` | 8 | 1,042 | 1.4312 | 160 | 498 | 837 |
| `WP-IFCAP-PRCH` | 193 | 22,944 | 1.4145 | 3,479 | 10,846 | 18,213 |
| `WP-IFCAP-PRCM` | 4 | 0 | 1.1500 | 0 | 0 | 0 |
| `WP-IFCAP-PRCN` | 35 | 1,722 | 1.4271 | 263 | 821 | 1,379 |
| `WP-IFCAP-PRCO` | 5 | 1,654 | 1.3400 | 238 | 741 | 1,244 |
| `WP-IFCAP-PRCP` | 100 | 14,792 | 1.3905 | 2,205 | 6,874 | 11,543 |
| `WP-IFCAP-PRCR` | 1 | 193 | 1.3000 | 27 | 84 | 141 |
| `WP-IFCAP-PRCS` | 58 | 6,916 | 1.3784 | 1,022 | 3,186 | 5,350 |
| `WP-IFCAP-PRCT` | 10 | 340 | 1.4100 | 51 | 160 | 269 |
| `WP-IFCAP-PRCV` | 2 | 837 | 1.5000 | 135 | 420 | 705 |
| Package-local sum | 619 | 83,244 | none | 12,387 | 38,617 | 64,849 |

**Four options carry no measurable closure.** Options 3094, 3095, 3096 and 3098 of `WP-IFCAP-PRCM` enter through routines that are files in no package directory. They hold zero closure routines and zero lines of M, so the rule's fallback alone decides their class. Their zero is by construction, not measurement, and confidence is Low. A later run that builds one needs a routine the source does not offer.

**The calibration is one measured record deep.** The 321 completed hours are one option's port. Those hours paid for the option and for the shared store, session model, capture reader and bridge. No second record exists, so the step from Tier 1 evidence to a Tier 2 or Tier 3 estimate rests on the contingencies alone. Tier 2 and Tier 3 ports are not demonstrated. Confidence is Low beyond the one option the evidence covers. The projected 495,624 lines of Rust inherit the same weakness. They are 66,894 lines of M at 7.4091 lines of Rust per line, the ratio one port shows.

**One limit on the estimate's reach.** It sizes porting on one VistA version. Ingesting another facility's version, classifying its differences and proving parity per facility are not sized. Some VistA instances are customized in ways one version cannot show. That gap carries Low confidence and is reported rather than filled.

## Work breakdown structure

The 619 options are partitioned into 18 work packages by one rule, and the rule is decidable from fields every option record carries. A work package is a family of options sharing a routine namespace, which lets one increment of work cover them together. The partition is total: every option sits in exactly one package, and none is unassigned.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
mindmap
  root((Waves 1 to 3))
    Wave 1
      WP-IFCAP-PRCH
    Wave 2
      WP-IFCAP-PRCF
      WP-IFCAP-PRCS
      WP-IFCAP-PRCP
    Wave 3
      WP-IFCAP-PRCO
      WP-IFCAP-PRCB
      WP-IFCAP-PRCV
      WP-IFCAP-PRCE
      WP-IFCAP-PRCG
      WP-IFCAP-PRC5
      WP-IFCAP-PRCD
```

*The first three waves carry 11 of the 18 packages, including the largest family and all three foundations. Mindmap, Mermaid.*

| Node | Parent | What it holds |
| --- | --- | --- |
| Waves 1 to 3 | root | 516 options over 11 packages |
| Wave 1 | Waves 1 to 3 | `WP-IFCAP-PRCH`, 193 options |
| Wave 2 | Waves 1 to 3 | the three foundations, 229 options |
| Wave 3 | Waves 1 to 3 | the mid-chain and the consumers, 94 options |
| `WP-IFCAP-PRCH` | Wave 1 | 193 options, 243 closure routines, 22,944 lines of M |
| `WP-IFCAP-PRCF` | Wave 2 | 71 options, 138 closure routines, 9,882 lines |
| `WP-IFCAP-PRCS` | Wave 2 | 58 options, 85 closure routines, 6,916 lines |
| `WP-IFCAP-PRCP` | Wave 2 | 100 options, 208 closure routines, 14,792 lines |
| `WP-IFCAP-PRCO` | Wave 3 | 5 options, 15 closure routines, 1,654 lines |
| `WP-IFCAP-PRCB` | Wave 3 | 52 options, 56 closure routines, 3,985 lines |
| `WP-IFCAP-PRCV` | Wave 3 | 2 options, 4 closure routines, 837 lines |
| `WP-IFCAP-PRCE` | Wave 3 | 14 options, 65 closure routines, 5,109 lines |
| `WP-IFCAP-PRCG` | Wave 3 | 8 options, 17 closure routines, 1,042 lines |
| `WP-IFCAP-PRC5` | Wave 3 | 1 option, 1 closure routine, 211 lines |
| `WP-IFCAP-PRCD` | Wave 3 | 12 options, 11 closure routines, 895 lines |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
mindmap
  root((Waves 4 and 5))
    Wave 4
      WP-IFCAP-PRCT
      WP-IFCAP-PRC1
      WP-IFCAP-PRC2
      WP-IFCAP-PRCR
    Wave 5
      WP-IFCAP-PRCA
      WP-IFCAP-PRCM
      WP-IFCAP-PRCN
```

*The last two waves hold 103 options over 7 packages, and six of those packages call nothing among the 18. Mindmap, Mermaid.*

| Node | Parent | What it holds |
| --- | --- | --- |
| Waves 4 and 5 | root | 103 options over 7 packages |
| Wave 4 | Waves 4 and 5 | the sink and the three self-contained families, 14 options |
| Wave 5 | Waves 4 and 5 | the three families entered outside the IFCAP routine tree, 89 options |
| `WP-IFCAP-PRCT` | Wave 4 | 10 options, 11 closure routines, 340 lines |
| `WP-IFCAP-PRC1` | Wave 4 | 2 options, 1 closure routine, 26 lines |
| `WP-IFCAP-PRC2` | Wave 4 | 1 option, 1 closure routine, 118 lines |
| `WP-IFCAP-PRCR` | Wave 4 | 1 option, 3 closure routines, 193 lines |
| `WP-IFCAP-PRCA` | Wave 5 | 50 options, 74 closure routines, 12,578 lines |
| `WP-IFCAP-PRCM` | Wave 5 | 4 options, no measured closure, no lines of M |
| `WP-IFCAP-PRCN` | Wave 5 | 35 options, 35 closure routines, 1,722 lines |

**The partition rule**, applied case by case in a fixed order, where the first case that matches decides and the later cases never fire:

| Case | The condition, and what it records | Options placed by it |
| --- | --- | ---: |
| 1 | the four-character prefix of the option's registered entry routine, where that prefix begins `PRC` or `PRX`, so `PRCHRPT` gives the family `PRCH` | 574 |
| 2 | otherwise the first word of the option name, where that word is at least four characters and begins `PRC` or `PRX`, so `PRCAC WAIVED PART` gives `PRCA` | 45 |
| 3 | otherwise a catch-all family for an option whose entry point lives in another package and whose name carries no such word | 0 |
| 4 | otherwise an unassigned row, reserved for an option record with no identifier | 0 |

The entry routine decides the family, not the head of the sorted closure list. Reading the rule off the list head would have put 279 options in one package and 50 in the purchasing family. That is an artifact of sort order, not of the source.

**All 18 packages**, in the partition's own order:

| Work package | Options | Tier 1 / Tier 2 / Tier 3 | Closure routines | Lines of M |
| --- | ---: | --- | ---: | ---: |
| `WP-IFCAP-PRC1` | 2 | 0 / 2 / 0 | 1 | 26 |
| `WP-IFCAP-PRC2` | 1 | 0 / 0 / 1 | 1 | 118 |
| `WP-IFCAP-PRC5` | 1 | 1 / 0 / 0 | 1 | 211 |
| `WP-IFCAP-PRCA` | 50 | 11 / 22 / 17 | 74 | 12,578 |
| `WP-IFCAP-PRCB` | 52 | 5 / 28 / 19 | 56 | 3,985 |
| `WP-IFCAP-PRCD` | 12 | 1 / 5 / 6 | 11 | 895 |
| `WP-IFCAP-PRCE` | 14 | 1 / 2 / 11 | 65 | 5,109 |
| `WP-IFCAP-PRCF` | 71 | 18 / 14 / 39 | 138 | 9,882 |
| `WP-IFCAP-PRCG` | 8 | 1 / 1 / 6 | 17 | 1,042 |
| `WP-IFCAP-PRCH` | 193 | 14 / 58 / 121 | 243 | 22,944 |
| `WP-IFCAP-PRCM` | 4 | 4 / 0 / 0 | 0 | 0 |
| `WP-IFCAP-PRCN` | 35 | 1 / 11 / 23 | 35 | 1,722 |
| `WP-IFCAP-PRCO` | 5 | 0 / 4 / 1 | 15 | 1,654 |
| `WP-IFCAP-PRCP` | 100 | 5 / 46 / 49 | 208 | 14,792 |
| `WP-IFCAP-PRCR` | 1 | 0 / 1 / 0 | 3 | 193 |
| `WP-IFCAP-PRCS` | 58 | 7 / 23 / 28 | 85 | 6,916 |
| `WP-IFCAP-PRCT` | 10 | 2 / 1 / 7 | 11 | 340 |
| `WP-IFCAP-PRCV` | 2 | 0 / 0 / 2 | 4 | 837 |
| Total, 18 packages | 619 | 71 / 218 / 330 | 787 | 66,894 |

**The partition check.** The 18 package counts sum to 619 options, and the tier cells to 71, 218 and 330. The 619 option rows carry 619 distinct identifiers. Twelve of the 18 packages hold options of more than one tier. So a tier cannot itself be a work package. The 18 package closure cells sum to 968 against a population figure of 787. Their line cells sum to 83,244 against 66,894. The difference is routine sharing. A package counts the routines its options exercise, and the population counts each routine once.

**Out of the partition.** The build's work is the 619 report options, not the wider 774 of report or action type. 155 action options are inventoried rather than planned, and 261 options of six other types are counted and not planned.

## Work dependency matrix

A dependency is one call in one routine's source text that reaches a routine in a different work package. It is directional: the calling package needs a Rust counterpart of the callee, or a substitute, before the caller can be finished. The measurement is static, so a prerequisite list is an upper bound on what a package needs at run time, never a lower bound.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TB
  PRCH["PRCH"]
  PRCP["PRCP"]
  PRCF["PRCF"]
  PRCS["PRCS"]
  PRCB["PRCB"]
  PRCE["PRCE"]
  PRCD["PRCD"]
  PRCT["PRCT"]
  PRCG["PRCG"]
  PRCO["PRCO"]
  PRCV["PRCV"]
  PRC5["PRC5"]
  PRCV --> PRCS
  PRCE <--> PRCH
  PRCP --> PRCT
  PRCG <--> PRCF
  PRCO <--> PRCS
  PRCH <--> PRC5
  PRCE <--> PRCF
  PRCG --> PRCE
  PRCV --> PRCF
  PRCG --> PRCH
  PRC5 --> PRCS
  PRCH <--> PRCS
  PRCB <--> PRCF
  PRCB --> PRCH
  PRC5 --> PRCO
  PRC5 --> PRCP
  PRCH --> PRCP
  PRCD --> PRCS
  PRCO <--> PRCF
  PRCV --> PRCP
  PRC5 --> PRCF
  PRCH <--> PRCV
  PRCH <--> PRCO
  PRCF <--> PRCS
  PRCB --> PRCP
  PRC5 <--> PRCB
  PRCE --> PRCB
  PRCP <--> PRCS
  PRCE <--> PRCS
  PRCP <--> PRCF
  PRCH <--> PRCF
  PRCB <--> PRCS
```

*Three packages receive most calls: 369 weighted edges end on PRCF, 170 on PRCS and 80 on PRCH, 619 of the 705 cross-package edges. Flowchart, Mermaid.*

| Package | Edges out | Target packages | Edges in | Source packages |
| --- | ---: | ---: | ---: | ---: |
| `WP-IFCAP-PRCF` | 70 | 7 | 369 | 9 |
| `WP-IFCAP-PRCS` | 46 | 6 | 170 | 9 |
| `WP-IFCAP-PRCH` | 237 | 7 | 80 | 8 |
| `WP-IFCAP-PRCP` | 26 | 3 | 33 | 6 |
| `WP-IFCAP-PRCE` | 156 | 4 | 17 | 4 |
| `WP-IFCAP-PRCO` | 16 | 3 | 16 | 4 |
| `WP-IFCAP-PRCB` | 107 | 5 | 13 | 4 |
| `WP-IFCAP-PRCT` | 0 | 0 | 3 | 1 |
| `WP-IFCAP-PRC5` | 12 | 6 | 2 | 2 |
| `WP-IFCAP-PRCG` | 20 | 3 | 1 | 1 |
| `WP-IFCAP-PRCV` | 14 | 4 | 1 | 1 |
| `WP-IFCAP-PRCD` | 1 | 1 | 0 | 0 |

Six packages appear in no line above and carry no cross-package call in either direction: `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` and `WP-IFCAP-PRCR`. Three of them call nothing and are called by nothing. The other three hold options whose entry routines are files of another package or of no package directory.

**Where the weight sits.** The 705 edges concentrate on shared utilities. Nine packages reach a site-context wrapper, six a yes/no reader, six a queue-printouts helper and eight the control-point activity utilities. The four packages with the largest in-degree carry 652 of the 705 edges, 92.5 per cent of the cross-package weight. The interlock is narrow rather than diffuse.

**Prerequisites and the blockers that are not code.** Every package's prerequisite list resolves to package identifiers. Three conditions stand outside the matrix, and each is visible in the plan. A missing cross-reference on file 442 closes the increment's gate. No recording of the increment's option exists, and recordings are made by the team on its own host rather than by a test. A utility in a namespace no package owns is ported by the first package that needs it. That makes 345 edges into those namespaces a port obligation rather than a gap.

The full matrix lists all 49 directed pairs with their edge counts and their mutual flag: [data/4-dependency-matrix.csv](data/4-dependency-matrix.csv). It groups as 34 rows that carry a mutual call and 15 that do not, over 12 participating packages. The decision it shapes is which three packages must be ported before the bulk of the callers.

## Implementation sequencing

The order follows the calls, not the package list. A shared routine goes with the first increment whose exercised path reaches it. Fourteen steps result, and nine of them set the length of the chain.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
  subgraph W1["Wave 1"]
    S1(["1 gate (critical)"])
    S2(["2 baseline"])
    S3(["3 build (critical)"])
    S4(["4 recording"])
    S5(["5 Tier 1 remainder (critical)"])
  end
  subgraph W2["Wave 2"]
    S6(["6 PRCF (critical)"])
    S7(["7 PRCS (critical)"])
    S8(["8 PRCP (critical)"])
  end
  subgraph W3["Wave 3"]
    S9(["9 PRCO, PRCB,<br/>PRCV (critical)"])
    S10(["10 PRCE (critical)"])
    S11(["11 PRCG, PRC5, PRCD (critical)"])
  end
  subgraph W4["Wave 4"]
    S12(["12 PRCT"])
    S13(["13 PRC1, PRC2, PRCR"])
  end
  subgraph W5["Wave 5"]
    S14(["14 PRCA, PRCM, PRCN"])
  end
  S1 --> S2
  S8 --> S11
  S3 --> S5
  S6 --> S7
  S10 --> S11
  S5 --> S6
  S1 --> S4
  S6 --> S8
  S2 --> S5
  S1 --> S3
  S8 --> S12
  S7 --> S9
  S2 --> S13
  S9 --> S10
  S4 --> S5
  S7 --> S8
  S8 --> S9
  S2 --> S3
```

*Nine steps set the length of the chain, and the third wave's last step is where it ends. Flowchart, Mermaid.*

| Step | Work packages | Prerequisites | Base hours |
| ---: | --- | --- | ---: |
| 1 | `WP-IFCAP-PRCH`, option 10270's gate | none | inside step 5 |
| 2 | `WP-IFCAP-PRCH`, the ported option 1901 | 1 | the calibration input |
| 3 | `WP-IFCAP-PRCH`, the increment's build | 1, 2 | inside step 5 |
| 4 | `WP-IFCAP-PRCH`, the increment's recording | 1 | customer effort |
| 5 | `WP-IFCAP-PRCH`, the Tier 1 remainder | 2, 3, 4 | 10,846 |
| 6 | `WP-IFCAP-PRCF` | 5 | 4,530 |
| 7 | `WP-IFCAP-PRCS` | 6 | 3,186 |
| 8 | `WP-IFCAP-PRCP` | 6, 7 | 6,874 |
| 9 | `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCV` | 6, 7, 8 | 2,970 |
| 10 | `WP-IFCAP-PRCE` | 9 | 2,470 |
| 11 | `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCD` | 7, 8, 9, 10 | 994 |
| 12 | `WP-IFCAP-PRCT` | 8 | 160 |
| 13 | `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR` | 2 only | 154 |
| 14 | `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` | none in code | 6,433 |

An edge into a package ported later is deferred rather than violated. Until the callee lands, the caller carries a substitute bounded by the branches its cases exercise.

**The five steps at the head.** Steps 1 to 5 are one package's work cut by option, because increments are options and not families. `WP-IFCAP-PRCH` holds 193 of the 619 options and both reference options. So the increment and the ported display share one family, one tier and one closure of 7 routines and 572 lines. Steps 1 to 4 carry no effort cell of their own, because effort is estimated per package. Their work sits inside step 5's 10,846 base hours.

**What runs beside the chain, and what limits each stream.**

| Stream | Steps | The one resource that limits it |
| --- | --- | --- |
| The porting chain | 1, 3, 5 to 12 | one Rust toolchain host: every step builds and tests one crate against the same store, session model and capture reader, so a second host shortens no link in the chain |
| Recording the originals | 4, and every later increment's recording | one VistA host owned by the customer: a recording is an input to a step and never an output of one, and while it is unavailable the dependent cases stay `NOT COMPARED` |
| The self-contained families | 13 | the same toolchain host, which is why these three families do not in practice overlap with the chain |
| The customer's decisions | 14, and two decisions that gate the rest | one named customer reviewer, because the same body takes the decisions the later steps read |

**The critical path.** Nine steps carry it: 1, 3, 5, 6, 7, 8, 9, 10 and 11. Their length is 10,223 hours at low, 31,870 at base and 53,519 at high. At 40 hours per effort-week that is 255.6, 796.8 and 1,338.0 effort-weeks. That is the package-local sum less the seven packages no later step waits for, not the programme figure. A package row counts a shared routine once in each package that calls it.

**Effort-weeks are not elapsed time.** The 40-hour week is an assumption, and the plan fixes no staffing level. So 796.8 effort-weeks is the work the chain carries, not a calendar duration. Confidence in any elapsed reading is Low until a team size is fixed. Steps 13 and 14 could be worked at any point after step 2. They are numbered last only because they close the last of the 18.

## Transformation roadmap

The 14 steps become 15 phases: one phase added ahead of them for the measurement and documentation base that closed before the sequence began. Two phases, R12 and R13, finish before phases numbered below them.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" }, critBkgColor: "#D55E00", taskBkgColor: "#56B4E9" }
  xyChart: { showDataLabel: true }
---
gantt
    %% Values are milliseconds, so one second of the axis is one effort-week.
    dateFormat x
    axisFormat %s
    section Critical chain
    R5 Tier 1 remainder (critical) :crit, r5, 0, 271150
    R6 PRCF foundation (critical) :crit, r6, 271150, 384400
    R7 PRCS foundation (critical) :crit, r7, 384400, 464050
    R8 PRCP foundation (critical) :crit, r8, 464050, 635900
    R9 mid-chain packages (critical) :crit, r9, 635900, 710150
    R10 PRCE consumer (critical) :crit, r10, 710150, 771900
    R11 last consumers, chain end (critical) :crit, r11, 771900, 796750
    section Off the chain
    R12 PRCT sink :r12, 635900, 639900
    R13 self-contained families :r13, 0, 3850
    R14 families off the IFCAP routine tree :r14, 0, 160825
    section Milestones
    R0 measurement and documentation base :milestone, r0, 0, 0
    R2 baseline re-confirmed :milestone, r2, 0, 0
```

*The chain ends at phase R11, at 796.8 base effort-weeks from the start. Three phases off it finish far earlier, and one second of the axis stands for one effort-week. Gantt, Mermaid.*

| Task | Start, hours (low / base / high) | Own effort and duration, hours (low / base / high) | Finish from start, hours (low / base / high) | Start, effort-weeks | Duration, effort-weeks |
| --- | --- | --- | --- | ---: | ---: |
| R5 Tier 1 remainder (critical) | 0 / 0 / 0 | 3,479 / 10,846 / 18,213 | 3,479 / 10,846 / 18,213 | 0 | 271.15 |
| R6 PRCF foundation (critical) | 3,479 / 10,846 / 18,213 | 1,453 / 4,530 / 7,608 | 4,932 / 15,376 / 25,821 | 271.15 | 113.25 |
| R7 PRCS foundation (critical) | 4,932 / 15,376 / 25,821 | 1,022 / 3,186 / 5,350 | 5,954 / 18,562 / 31,171 | 384.40 | 79.65 |
| R8 PRCP foundation (critical) | 5,954 / 18,562 / 31,171 | 2,205 / 6,874 / 11,543 | 8,159 / 25,436 / 42,714 | 464.05 | 171.85 |
| R9 mid-chain packages (critical) | 8,159 / 25,436 / 42,714 | 953 / 2,970 / 4,988 | 9,112 / 28,406 / 47,702 | 635.90 | 74.25 |
| R10 PRCE consumer (critical) | 9,112 / 28,406 / 47,702 | 792 / 2,470 / 4,147 | 9,904 / 30,876 / 51,849 | 710.15 | 61.75 |
| R11 last consumers, chain end (critical) | 9,904 / 30,876 / 51,849 | 319 / 994 / 1,670 | 10,223 / 31,870 / 53,519 | 771.90 | 24.85 |
| R12 PRCT sink | 8,159 / 25,436 / 42,714 | 51 / 160 / 269 | 8,210 / 25,596 / 42,983 | 635.90 | 4.00 |
| R13 self-contained families | 0 / 0 / 0 | 50 / 154 / 259 | 50 / 154 / 259 | 0 | 3.85 |
| R14 families off the IFCAP routine tree | 0 / 0 / 0 | 2,063 / 6,433 / 10,802 | 2,063 / 6,433 / 10,802 | 0 | 160.83 |
| R0 measurement and documentation base | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | 0 |
| R2 baseline re-confirmed | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 | 0 |

The three hour columns read one way each. A phase starts at the latest finish among the phases it waits for, adds its own effort and finishes there. Each carries the low, base and high case; the two effort-week columns carry the base case alone, at 40 hours per effort-week. The own efforts sum to 38,617 hours at base.

**The streams beside the chain, and the one resource that limits each.**

| Stream | Phases | Milestones fed | The one resource that limits it |
| --- | --- | --- | --- |
| The increment chain | `R1`, `R3`, `R5` to `R14` | M-02, M-03, M-05 to M-08 | one Rust toolchain host: every phase builds and tests one crate against the same store, session model and capture reader |
| Recording the originals | `R4`, and each later increment's recording | M-04, and M-09's evidence set | one customer-owned Docker host carrying the pinned recording image: a recording is an input, never an output |
| Measurement and documentation | `R0` | the figures M-01 to M-08 rest on | nothing further: the stream is complete, and every figure is quoted from its committed CSVs, not re-measured |
| The customer's decisions | `R14`, and two decisions that gate the rest: IFCAP's disposition under VA's iFAMS programme, and the recording image's engine release | M-08, M-09 | one named customer reviewer, whose answers phases `R6` to `R14` read |
| The self-contained families | `R13` | M-08 | the same toolchain host as the chain, so they do not in practice overlap it |

**The three blocked phases, and the condition on a fourth.**

| Phase | Why it cannot be durationed | What would change it |
| --- | --- | --- |
| R1, the gate | it delivers a decision and no porting hour is measurable in it: the file-442 cross-reference on which the variant depends is absent from the VistA packages while the field the screen tests is present, and its own hours are not separable from the `WP-IFCAP-PRCH` estimate, which is counted once in R5 | supplying the cross-reference at the patch level the routines were written for, after which the gate record changes from closed to reversing |
| R3, the increment's build | it does not begin until the phase it waits on reverses, and building it without the definition would make a Rust-side guess the source of truth for the original; its hours sit in the same `WP-IFCAP-PRCH` estimate, counted once in R5 | the same repair, with the fixture and the hand-derived expected outputs committed before any Rust change |
| R4, the recording | no recording of the increment's option exists, and a recording is made on the customer's host rather than by the port; its effort is the customer's own, stated in hours and priced nowhere, so no package estimate carries it | the recording itself, made twice per case with its digest list published last; until then its three cases are `NOT COMPARED` and never a pass |
| R5, the family's remainder | it carries a number, but the number cannot start: three of the four phases it waits on are blocked | the two repairs above, in that order |

**The nine milestones.** Each is reached when its evidence exists; the outcome proposal's Delivery timeline section sets out their hours and statuses. M-01 records the delivery-order gate at `R1`, M-02 re-confirms the baseline at `R2` and M-03 commits the increment's fixtures at `R3`. M-04 records its display at `R4`, M-05 closes the increment family at `R5` and M-06 ports the three foundations at `R8`. M-07 ends the chain at `R11`, M-08 delivers the slice at `R14` and M-09 is readiness for acceptance.

**What the roadmap does not promise.** No phase carries a date, and no figure converts hours into elapsed time. The last milestone is readiness for acceptance rather than acceptance itself. Increment 1 remains `NOT STARTED` at High confidence, with zero lines of M newly covered and zero routines touched.

**The confidence on every hour.** Each figure inherits a one-point calibration. The range is about 5.2 times wide, and confidence is Low beyond the one Tier 1 option the evidence covers.

## Migration strategy

Code moves one option at a time, and authority moves only on a recorded acceptance. Nothing is converted, no host moves, no screen is redesigned and no write path is ported. A switch-over states read-only behaviour for recorded inputs, and never that the Rust side is the only implementation.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
stateDiagram-v2
    [*] --> MServes
    MServes: M serves every session
    Recorded: Recording of the original made
    Coexisting: Coexisting, compared per case
    Accepted: Acceptance recorded
    RustServes: Rust serves the accepted classes
    RolledBack: Rust commit reverted
    MServes --> Recorded: the team records the original
    Recorded --> Coexisting: capture published
    Coexisting --> Accepted: no MISMATCH outstanding
    Accepted --> RustServes: switch-over
    RustServes --> RolledBack: a criterion fails in the window
    RolledBack --> MServes: M authoritative again
```

*M stays authoritative until an acceptance is recorded, and a failing wave returns to M by reverting one Rust commit. State diagram, Mermaid.*

| State | Meaning | Entered when | Left when |
| --- | --- | --- | --- |
| M serves every session | the original routine answers every live session | the option exists in VistA | the team records the original |
| Recording of the original made | a capture of the original exists for an input class | the team records the case twice with its digest list | the capture is published |
| Coexisting, compared per case | M answers the user and Rust is compared beside it | the capture is published and the port runs | no case of the option reports `MISMATCH` |
| Acceptance recorded | the customer's named reviewer accepts the option | the recorded act is written against the option | the switch-over is taken |
| Rust serves the accepted classes | Rust answers for the input classes the acceptance covers | the switch-over | a criterion fails inside the review window |
| Rust commit reverted | the wave's Rust commit is reverted and M answers again | a criterion fails | M is authoritative and a later wave may retry |

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
  A["VistA serves the facility"] --> B["Facility version ingested"]
  B --> C["Difference register"]
  C --> D["Facility configuration"]
  D --> E["Facility parity proof"]
  E --> F{"Match or<br/>sign-off?"}
  F -->|"a case does not match"| C
  F -->|"matched or signed off"| G["Differences signed off"]
  G --> H["Acceptance recorded"]
  H --> I["Cut-over, own schedule"]
  I --> J["Rollback window"]
  J -->|"criterion fails"| A
  K["Data migration follow-on"]
  style K stroke-dasharray: 5 5
```

*Facility cut-over follows the same evidence rule as an option's: a difference is classified, configured or signed off before a facility moves. Flowchart, Mermaid.*

| Node | What it holds | Confidence |
| --- | --- | --- |
| VistA serves the facility | the current VistA stays authoritative for every session | High |
| Facility version ingested | the facility's routines and settings are read and compared with the common baseline | Low |
| Difference register | each difference carries exactly one class and that class's handling | Low |
| Facility configuration | legitimate local needs become configuration values, never a code fork | Medium |
| Facility parity proof | the recorded cases are replayed for that facility's own recordings | Medium |
| Match or sign-off? | the decision point: an in-scope case that matches passes to acceptance, and one that does not returns to the register, where its difference is classified, configured or signed off | Medium |
| Differences signed off | each intended difference carries the customer's signature | Low |
| Acceptance recorded | the recorded act that moves authority | Medium |
| Cut-over, own schedule | one facility moves on its own schedule, with no national switch | Low |
| Rollback window | a facility returns to its VistA inside the window | Medium |
| Data migration follow-on | not part of this work; named so that no reader counts it as delivered | High |

**The eight steps of a wave.** Each step produces one record and names who produces it.

| Step | The record it produces | Who produces it |
| --- | --- | --- |
| contract | the contract derived from the M source and cited to it | the port, from the source |
| fixture world | a fixture world built from VistA exports, never from an expected output | the port |
| recording | the case recorded twice, its digest list published last | the team, on its own host |
| port | a transcript and a value, from data taken by reference | the port |
| comparison | the per-case verdict | the harness |
| acceptance | the acceptance record | the customer's named reviewer |
| switch-over | the switch-over, or its refusal | the team, on the acceptance record |
| rollback | the reverted commit of a wave whose criterion fails | the customer's named reviewer decides |

The first five exist for one option today; the last three have never run.

**Coexistence per option class.** A Tier 1 option's Rust side answers only comparisons until its acceptance, and M answers every live session. A Tier 2 option needs a FileMan facility the crate does not have. That is a print or sort template, a date prompt or a queue. So M keeps the transcript for the whole coexistence period, and the option does not switch. A Tier 3 option never switches, because the port takes an immutable store and has no write path. So the 330 write-path options stay in M permanently, and that absence is the design, not a gap.

**The five waves, and what the rule can move.**

| Wave | Families | Options | Switchable | Steps it follows |
| --- | --- | ---: | ---: | --- |
| 1 | `WP-IFCAP-PRCH` | 193 | 72 | 1 to 5 |
| 2 | `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCP` | 229 | 113 | 6 to 8 |
| 3 | the mid-chain and the consumers, 7 families | 94 | 49 | 9 to 11 |
| 4 | `WP-IFCAP-PRCT`, `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR` | 14 | 6 | 12 and 13 |
| 5 | `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` | 89 | 49 | 14 |
| Total | 18 families | 619 | 289 | 14 steps |

Switchable means the Tier 1 and Tier 2 options, the classes with a route to authority in Rust. A Tier 2 option's route opens only once the FileMan facility it needs exists, so 289 counts routes, not switches. Wave 1 exits with nothing switched, and its exit condition is unmet. Its state is recorded, which is what makes that exit legitimate; its gate is closed, so M stays authoritative for the family.

**What does not migrate.** Five things stay where they are.

| What stays | Where it stays | Why |
| --- | --- | --- |
| the stored data | in its own database, unconverted | no second writer exists |
| VistA | running where it runs | no host moves |
| the interface a user sees | unchanged | no screen is redesigned |
| every write path | in M | the port has no write path |
| the original of every ported option | running | a wave then rolls back to a working system |

**Follow-ons outside this work.**

| Follow-on | What it would cover |
| --- | --- |
| Data migration | converting free-text records and any store, named as outside the scope and not described |

## Master test strategy

A verdict compares three things: the ordered inputs of one case, the transcript and returned value the option produced, and the store's state afterwards. The recording decides parity, never a reading of the code, and a case with no usable recording is reported as `NOT COMPARED`. The team records each case on its own host, twice, because a recording is an input to a step and never an output.

```mermaid
---
config:
  theme: base
  themeVariables: { fontFamily: "Liberation Sans", primaryColor: "#FFFFFF", primaryBorderColor: "#0072B2", lineColor: "#333333", xyChart: { plotColorPalette: "#0072B2" } }
  xyChart: { showDataLabel: true }
---
flowchart TD
  A["Pin the VistA image"] --> B["Load the corpus"]
  B --> C["Record every case twice"]
  C --> D{"Two runs and their<br/>exports identical?"}
  D -->|"no"| C
  D -->|"yes"| E["Publish the digest list last"]
  E --> F["Run the Rust side"]
  F --> G["Compare byte for byte after normalisation"]
  G --> H["Assign one verdict"]
  H --> I["Write the report once"]
```

*The recording, not a reading of the code, decides parity, and a run that is not identical with itself is unusable. Flowchart, Mermaid.*

| Node | What it does | Evidence it leaves |
| --- | --- | --- |
| Pin the VistA image | fixes one versioned copy of VistA, worldvista/vehu:202609, for every recording | the image name and its digest, recorded with each case |
| Load the corpus | restores the throwaway host from a frozen snapshot and loads the corpus world into it | a base export and its recorded name |
| Record every case twice | records each case on a fresh host restored from the snapshot | two runs per case and the exports either side of the first |
| Two runs and their exports identical? | the check that makes a recording usable rather than merely present | `runs=IDENTICAL` and `exports=IDENTICAL` in the run summary |
| Publish the digest list last | makes a truncated recording unusable, because a run that stops early leaves no list | one digest file per case folder, covering every file |
| Run the Rust side | runs the port against the same inputs through its public interface | the transcript and the returned value per case |
| Compare byte for byte after normalisation | compares the two outputs, with the case's own documented rules and no other | the first differing line where it differs |
| Assign one verdict | applies the precedence once, from `BOUNDARY` and integrity first to `MATCH` last | one verdict per case |
| Write the report once | writes every verdict through a single writer | one report per run, unchanged by a re-run |

**The four layers.** Each admits a run, follows a method, leaves evidence and has a failure that disqualifies it.

| Layer | Entry condition | What it proves | Failure that disqualifies the run |
| --- | --- | --- | --- |
| Functional parity | a source contract, a fixture world and at least one committed recording exist for the option | that the Rust transcript and returned value equal the recording, case by case | a `MISMATCH`, or a capture whose verdict regressed from pass |
| Integration | a change compiles with the pinned toolchain and its own test targets compile from the public interface alone | that the corpus model, the loopback server and the served files behave as their own targets assert | a target that fails to compile or fails, or a test that needs a container |
| Performance | the option has a recorded case and its own fixture world | that the four measurable limits hold on that option's own display | a limit measured outside its stated procedure, or a case that panics |
| Security | a finding names the code path the change touches | that the change removes the weakness and a test proves the removal | a finding whose remediation landed without its proving test |

**Verdict handling.** Five verdicts decide what a case counts as.

| Verdict | What it means | Counts as a pass |
| --- | --- | --- |
| `MATCH` | the outputs agree byte for byte | yes, counted into the compared line |
| `MISMATCH` | the two outputs differ | no, and it fails a criterion |
| `BOUNDARY` | a boundary-class case, outside the equivalence claimed | never |
| `QUARANTINED` | a recording set aside, with review work attached | no |
| `NOT COMPARED` | no usable recording, for one of three recorded reasons | never |

**Precedence.** The first rule that applies decides the case, in this order.

| Order | Stage | It settles |
| --- | --- | --- |
| 1 | boundary class | `BOUNDARY` |
| 2 | a failed integrity check | `NOT COMPARED` |
| 3 | a missing transcript | `NOT COMPARED` |
| 4 | quarantine | `QUARANTINED` |

Otherwise the session runs, and the case matches or mismatches.

**The suite as it stands.** 209 tests pass across four targets in one serial run.

| Target | Tests | What it proves |
| --- | ---: | --- |
| the library target | 169 | the port's own behaviour, the session model and the bridge's unit behaviour, offline |
| the bridge target | 20 | the loopback server's endpoints, its served bytes and five real captures end to end |
| the corpus target | 8 | the corpus model and its generator, with no container and no recording script |
| the equivalence target | 12 | the capture verdicts, the corpus verdicts and the report's own shape |
| all four | 209 | the crate as it stands, unchanged by later waves |

The same run prints five capture verdicts as passing. It also prints the line `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, and the report is unchanged by a re-run. The corpus is 231 cases: 213 in scope, 13 boundary cases and 5 crash-recovery cases. A boundary case never counts as a match. Two exceptions are reported rather than patched. One byte-budget test may fail alone on a loaded host, and parallel runs of the bridge target have been unstable under load. The serial command is the one both survive, and no test is edited or given a laxer assertion to make a run pass.

**The coverage limit.** 47 of the 108 branches are exercised and implemented, and 61 are not exercised by the corpus. Confidence is High, because the count is a recorded measurement. A branch no case exercises is outside the equivalence claim rather than silently covered. A session that reaches one ends after the last prompt written and invents no output.

**The method carries; the evidence does not.** This evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances. Every later option needs its own recording before its own verdict exists, so the golden-capture method, not this corpus, is what carries over.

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
| Wave | One group of work packages whose switch-overs are accepted together; five in all |

**Citations**

The backlog counts are recorded in `blueprint/plan/09-engineering-backlog.md`: `:10` for the 18 epics and 623 stories, and `:113` for the story classes and their counts. Its `:94` holds the story and epic identifier forms, and `:226-231` the security stories. `blueprint2/understand/data/4-backlog.csv` holds the 623 rows, their five wave values, their tier values and their 18 epics.

Wave quantities are recorded in `blueprint/plan/15-migration-strategy.md:243-250`: the five waves, their option counts, their tier splits and the 289 switchable options. `blueprint/tools/plan/work.csv:621-639` holds the package option, tier, closure and line cells.

The effort figures are recorded in `blueprint/plan/10-effort-estimation.md`. Its `:182-207` holds the rate ladder and the blended contingency, and `:222-236` the tier table before and after contingency. `:243-263` holds the 18 package rows and their sum, and `:241` the package contingency factor each row's effort applies. `:277-291` holds the programme figure and the two line differences, and `:218` the projected lines of Rust. `:233` and `:255` hold the four options with no measurable closure, while `:134` and `:145-155` hold the calibration record and its one-point weakness. `blueprint/tools/plan/tiers.csv:621-623` and `:636` hold the tier rows and the population union.

The partition figures are recorded in `blueprint/plan/11-work-breakdown-structure.md:98-130` for the partition rule and its alternatives. Its `:138-158` holds the 18 package identifiers, `:186` and `:190` the partition check and the routine-sharing difference, and `:196-203` the out-of-partition items. `blueprint/tools/plan/work.csv:621-639` holds the cells behind them.

The dependency figures are recorded in `blueprint/plan/12-work-dependency-matrix.md:131-190` for the 49 directed pairs and their 705 edges. Its `:195-210` holds the degrees and the six packages carrying none, and `:212-230` the heaviest callees. `:319` holds the 345 edges into namespaces no package owns. `:331-352` holds the per-package prerequisites, `:354-363` the blockers that are not code, and `:402-424` the 17 mutual pairs. `blueprint2/understand/data/4-dependency-matrix.csv` holds the 49 rows and their mutual flags.

The sequencing figures are recorded in `blueprint/plan/13-implementation-sequencing.md:96-115` for the 14 steps, their packages, prerequisites and base effort. Its `:191-201` holds the streams and the resource limiting each, `:203-224` the nine-step critical path and its length, and `:249-268` the prerequisite audit.

The roadmap figures are recorded in `blueprint/plan/14-transformation-roadmap.md:88-108` for the phases and their scope. Its `:110-116` holds the two phases that finish before phases numbered below them. `:122-149` holds the own effort, prerequisite finish and duration of each phase. `:158-171` holds the blocked phases, `:222-240` the milestones, and `:242-252` the parallel streams and the milestone each feeds.

The migration figures are recorded in `blueprint/plan/15-migration-strategy.md:85-106` for the eight steps. Its `:136-148` holds coexistence per option class, and `:152-170` the switch-over rule and the verdict vocabulary. `:196-229` holds rollback, `:239-252` the five waves and their totals, and `:118` and `:268-270` the exclusions.

The test figures are recorded in `blueprint/plan/16-master-test-strategy.md:69-119` for what a verdict is about and the fail-closed list, and `:83-136` for the four layers. Its `:168-183` holds who records the captures, `:185-203` verdict handling and precedence, and `:205-226` the suite as it stands and the two exceptions. `rust/ifcap-po-inquiry/REPORT.md:1354` holds the 209 tests, `:2081-2114` the five capture verdicts, and `:2139-2144` the recorded class counts. `:2146` holds `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, and `:2382-2388` the three cases moved from invalid input to boundary. `:2489-2495` holds 47 of 108 branches. `rust/ifcap-po-inquiry/SPEC.md:1296` holds the corpus specified as 16 invalid-input and 10 boundary cases. `rust/ifcap-po-inquiry/readMeToRun.md:74-76` holds the recording host and the open items, and `rust/ifcap-po-inquiry/SPEC.md:1557-1558` the open items that record the host.

Scope: `blueprint/tools/plan/scope.csv:2-11` for the export's and the slice's routine and line counts.

**How each figure was measured**

- 623 stories: 619 option stories plus 4 security stories, read from the backlog register's own rows.
- 619 options: 193 plus 229 plus 94 plus 14 plus 89, the five wave counts summed.
- 289 switchable options: 71 Tier 1 plus 218 Tier 2, the tier rows summed. The waves' own splits are 72, 113, 49, 6 and 49, which also sum to 289.
- 82,585 lines of M counted per tier: 10,388 plus 26,163 plus 46,034.
- 83,244 lines of M counted per package: the 18 package line cells summed.
- 15,691: 82,585 less 66,894. 16,350: 83,244 less 66,894. Both differences are a shared routine counted once per tier or per package.
- Tier effort after contingency: each tier's lines of M multiplied by the rate and by one plus its contingency. 10,388 at the base rate and 15 per cent gives 3,992 hours. 26,163 at the base rate and 30 per cent gives 11,367, and 46,034 at the base rate and 50 per cent gives 23,077 hours.
- 12,329, 38,436 and 64,543 hours: the three tier rows summed cell by cell. The unrounded products sum to 64,543.11 hours at the high case, and that is the figure reported. The effort input prints 64,542 because it adds the rounded cells instead of the unrounded products. The base case sums to 38,436.04 and the low case to 12,328.98.
- 12,387, 38,617 and 64,849 hours: the 18 package rows summed cell by cell.
- Package contingency factor: 1 plus (Tier 1 options at 0.15, Tier 2 at 0.30, Tier 3 at 0.50) divided by the package's options. `WP-IFCAP-PRCH` is (14 at 0.15 plus 58 at 0.30 plus 121 at 0.50) divided by 193 options, plus 1, which is 1.4145.
- 9,986, 31,133 and 52,279 hours: 66,894 lines of M multiplied by 0.1072, 0.3342 and 0.5612 hours per line, each multiplied by the blended 1.3926.
- 1.3926: 10,388 at 1.15, plus 26,163 at 1.30, plus 46,034 at 1.50, divided by 82,585.
- 0.5612 hours per line: 321 completed hours divided by 572 lines. 0.1072: 0.5612 multiplied by 0.1910, where 0.1910 is 4,238 divided by 22,187 lines of crate source. 0.3342: the midpoint of 0.1072 and 0.5612.
- 495,624 lines of Rust: 66,894 multiplied by 7.4091, where 7.4091 is 4,238 divided by 572.
- 255.6, 796.8 and 1,338.0 effort-weeks: 10,223, 31,870 and 53,519 hours each divided by 40 hours per effort-week.
- 31,870 hours on the critical path: the 11 package rows the path carries. That is the package sum of 38,617 less the seven packages no later step waits for. Those seven are 160, 11, 59, 84, 5,612, 0 and 821 hours, and they sum to 6,747.
- Roadmap weeks: each phase's own effort in hours divided by 40, added to the latest finish of the phases it waits for. R5 is 10,846 divided by 40, which is 271.15 weeks, and R6 adds 4,530 divided by 40, which is 113.25. The chain's last finish is 31,870 divided by 40, which is 796.75, reported as 796.8.
- 705 cross-package edges over 49 directed pairs: the dependency register's rows that carry an IFCAP caller and an IFCAP callee in two different packages. 34 of those rows carry a mutual call and 15 do not, so 17 pairs are mutual.
- 652 of 705 edges: 369 plus 170 plus 80 plus 33, the four packages with the largest in-degree.
- 968 closure routines package-local: the 18 package closure cells summed, against the population's 787 distinct routines.
- 47 of 108 branches: the exercised and implemented branch count against the branch inventory, both recorded.
- 213 of 213: the in-scope matched cases against the in-scope case count, where the in-scope line counts the common-path and invalid-input classes only. The corpus is 231 cases = 213 in scope + 13 boundary + 5 crash recovery.

**Assumptions and open questions**

- The 40-hour week is an assumption, so effort-weeks are not elapsed time and no figure in the plan is a calendar duration. Confidence: Low.
- The effort is calibrated on one measured record, one ported option whose hours paid for a shared stack as well as for the option. Confidence: Low for everything beyond that option.
- Tier 2 and Tier 3 ports are not demonstrated: no FileMan template, date prompt, queue or write path has been ported. Those tiers' estimates rest on contingency alone. Confidence: Low.
- Four options carry no measurable closure, because their entry routines are files in no package directory. Their zero effort is by construction rather than measurement. A later run needs a routine the source does not offer. Confidence: Low.
- Effort for ingesting a facility's version, classifying the differences it shows and proving parity per facility is not sized. The estimate sizes porting on one VistA version only. Confidence: Low.
- Increment 1's gate is closed and nothing was built: its three designed cases, DO-01 to DO-03, are not compared. It adds zero routines and zero lines of M, and its outcome values are not measured. Confidence: High that it is not built.
- The corpus was specified as 16 invalid-input and 10 boundary cases, and recorded as 13 and 13. CE-04, CE-06 and CE-08 moved from invalid input to boundary, and the recorded figures are the ones reported. Confidence: High, because the counts are recorded.
- The thin-slice evidence covers one recorded corpus of 231 cases of one VistA option, on one pinned VistA image, recorded on one host. Process sign-off items remain open, and it makes no claim about other VistA instances. That recording was made by the team on one Apple Silicon host, with the amd64 image under emulation. The specification's open items record it. Confidence: High, because the records exist.
- The increments beyond the first are not built: they are plan rows that name work and write no code. Confidence: High that they are not built.
- 61 of the 108 branches are not exercised by the corpus, so a branch no case reaches is outside the equivalence claim. Confidence: High, because the count is recorded.
- No staffing level is fixed, so the milestone set is reached when evidence exists rather than at a date. Confidence: Low for any elapsed reading.
- Whether the missing file-442 cross-reference will be supplied at the patch level the routines were written for. That is the condition on which three phases, the increment's build and its recording depend. Confidence: Low that it will be supplied without a customer action.
- The plan's own summary of effort prints 64,542 hours at the high case, where the unrounded products give 64,543.11. The difference is the rounding of cells rather than a difference of method.

Section names follow the Blueprint artifact list. The Blueprint Program Overview deck was not available to confirm them.

One statement comes from stakeholder input rather than from a measurement, and it is carried as stated by the customer and not verified. Some VistA instances are customized, so their front ends and back ends differ from one another (VA supply chain stakeholder input). It bounds what a single version's evidence can show. Confidence: Medium for the statement itself, Low for its effect on the estimate.

**Data files**

- [data/4-backlog.csv](data/4-backlog.csv): the 623 stories, with epic, option, tier, wave and acceptance criterion.
- [data/4-dependency-matrix.csv](data/4-dependency-matrix.csv): the 49 directed cross-package pairs, with edge counts and the mutual flag.
- [charts/4-effort-by-tier.vl.json](charts/4-effort-by-tier.vl.json): the chart data and specification for the effort chart, which prints from its rendered sibling `charts/4-effort-by-tier.svg`.
