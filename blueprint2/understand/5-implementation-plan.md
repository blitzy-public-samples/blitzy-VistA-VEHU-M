# 5. Implementation Plan

## 5.1 Executive Summary

### 5.1.1 Overview

Document 5 of 5; document 1 is the Technical Specification. This document fixes the scope of delivery and the backlog. It then sets out the relative size of the work, its structure and its dependencies. The order of work, the milestones, the migration path, the test method and the risks close it. M (MUMPS) is the language VistA routines are written in.

### 5.1.2 Key Findings

- **1. The scope splits four ways.** Of the 619 in-scope options, 1 is `Proven` and 70 are `Served by M until cut-over`. The 218 Tier 2 options await their gate, and the 330 Tier 3 options await theirs ([Section 5.2.3](#served-by-m-until-cut-over)).
- **2. The measured work sits in 18 work packages.** Six are size `S`, six `M`, three `L` and three `XL`. One further row carries the rest of the export ([Section 5.4](#effort-estimation)).
- **3. The order of work is 14 steps over five waves.** Nine milestones mark the evidence that closes them. Each one is reached by evidence rather than by elapsed time (Sections [5.7](#implementation-sequencing) and [5.8](#transformation-roadmap)).
- **4. Twenty risks are registered, and 11 of them are High.** Three of the High risks sit on work no port has reached ([Section 5.11](#risk-register)).
- **Evidence limits.** The recorded evidence covers one corpus of one option, on one pinned image, recorded on one host. Process sign-off remains open, and nothing here claims how another VistA instance behaves. The VA supply chain stakeholder input of Section 2.4.3 remains unverified.

### 5.1.3 Next Decision

The Tier 3 evidence method. All 330 Tier 3 options write, so a read-only comparison cannot judge one of them ([Section 5.2.1](#basis-of-scope)). The customer's decision on the four `WP-IFCAP-PRCM` options follows it ([Section 5.2.5](#decisions-that-change-scope)).

## 5.2 Defined Scope of Delivery

**Conventions.**

| Item | Convention |
| --------- | --------------------------------------- |
| Work package | `WP-IFCAP-<family>`, one family of options sharing a routine namespace |
| Story | `ST-<family>-<IEN>`, one per option, and `INC-1` for the increment |
| Tier | `T1` is read-only. `T2` is decided by a FileMan (VistA's database manager) facility. `T3` is a write, an RPC or HL7 driver, or a background job. RPC is a remote procedure call; HL7 is VistA's health-data messaging standard. |
| Scope status | `Proven`, `Served by M until cut-over`, `Awaiting Tier 2 gate`, `Awaiting Tier 3 gate` |
| Size class | `S`, `M`, `L` and `XL`, the four bands of [Section 5.4](#effort-estimation) |
| Step and wave | Steps `1` to `14`, grouped into waves `1` to `5` as Figure 5.7-1 shows |
| Milestone and risk | `M-01` to `M-09`; `R-01` to `R-14`, `R-16` and `R-FS-01` to `R-FS-05` |
| Impact band | High: the deliverable, its evidence or an acceptance on it cannot be produced. High also where one of them would be false. Medium: the work delivers, but a quantity a decision rests on must be reworked. Low: a document or a convention must be corrected, and no decision changes. |
| Likelihood band | High: the condition is present now. Medium: only something outside the project could show it. Low: a committed check enforces its absence. |
| Confidence | High: measured in the repository. Medium: demonstrated on the ported option and inferred beyond it. Low: design intent, or not stated in the inputs. |

The whole ingested repository is in scope, and the 18 work packages carry the work that has been measured.

**Figure 5.2-1: The 619 options by tier and scope status, from the single proven option to the 330 awaiting the Tier 3 gate**  
![Figure 5.2-1: The 619 options by tier and scope status, from the single proven option to the 330 awaiting the Tier 3 gate](charts/5-options-by-tier-and-status.svg)

| Tier | `Proven` | `Served by M until cut-over` | `Awaiting Tier 2 gate` | `Awaiting Tier 3 gate` | Total |
| ----- | ---: | ------: | ------: | ------: | -----: |
| `T1` | 1 | 70 | 0 | 0 | 71 |
| `T2` | 0 | 0 | 218 | 0 | 218 |
| `T3` | 0 | 0 | 0 | 330 | 330 |
| Total | 1 | 70 | 218 | 330 | 619 |

### 5.2.1 Basis of Scope

A tier decides what machinery a port needs and what evidence can prove it, and one option carries the whole of the proven class. The IFCAP purchase-order inquiry (OPTION `1901`, `EN3^PRCHRPT`) matches every in-scope recorded case. It is ported to Rust over 7 closure routines and 572 lines of M. Section 4.3 holds the result.

| Tier | Options | Routines | Lines of M | Status under the current evidence method | Proof still needed |
| --- | ---: | ---: | ---: | --- | --- |
| `T1` | 71 | 104 | 10,388 | proven on one member | a recording per option for the other 70 |
| `T2` | 218 | 297 | 26,163 | not demonstrated | a FileMan facility layer or coexistence, then one option proven end to end |
| `T3` | 330 | 551 | 46,034 | not reachable by a read-only comparison | a mutable store and a store-state evidence method, then one option proven end to end |
| Rest of the export, not yet tiered | 416 | 37,981 | 4,074,352 | not tiered, partitioned or sized | a tier classification, a work-package partition and a size |

**A shared routine is counted once per tier.** The three tier rows therefore read 82,585 lines against the union of 619 options, 787 routines and 66,894 lines.

**Tier 2 needs a facility the crate lacks.** One of four FileMan facilities decides each of the 218 options. The four counts are 67 template calls, 140 queue blocks, 8 List Manager screens and 3 template references. A port therefore needs a facility layer, or coexistence that leaves the facility in M.

**Tier 3 needs an evidence method.** The plan names a mutable store and a comparison of store state as the requirement, and defines no method for that comparison. The method is an open question with Low confidence ([Section 5.12.3](#evidence-and-references)).

**The rest of the export.** The 416 are IFCAP option records outside type R; the 37,981 routine files and 4,074,352 lines lie outside IFCAP's routine folder. Some of them are reached by the closures of `WP-IFCAP-PRCA` and `WP-IFCAP-PRCN`.

### 5.2.2 Exhaustively In Scope

Two gates bound the table below. The Tier 2 options of any work package wait on one Tier 2 option proven end to end. Its Tier 3 options wait on the evidence method being defined, and then on one Tier 3 option proven end to end.

Done means one thing in every row: the row's options are accepted on recorded parity under its `AC-WP-` criterion (Section 4.5.2).

| Work package | `T1` / `T2` / `T3` | Options | Accepted under |
| --- | --- | ---: | --- |
| `WP-IFCAP-PRC1` | 0 / 2 / 0 | 2 | `AC-WP-IFCAP-PRC1` |
| `WP-IFCAP-PRC2` | 0 / 0 / 1 | 1 | `AC-WP-IFCAP-PRC2` |
| `WP-IFCAP-PRC5` | 1 / 0 / 0 | 1 | `AC-WP-IFCAP-PRC5` |
| `WP-IFCAP-PRCA` | 11 / 22 / 17 | 50 | `AC-WP-IFCAP-PRCA` |
| `WP-IFCAP-PRCB` | 5 / 28 / 19 | 52 | `AC-WP-IFCAP-PRCB` |
| `WP-IFCAP-PRCD` | 1 / 5 / 6 | 12 | `AC-WP-IFCAP-PRCD` |
| `WP-IFCAP-PRCE` | 1 / 2 / 11 | 14 | `AC-WP-IFCAP-PRCE` |
| `WP-IFCAP-PRCF` | 18 / 14 / 39 | 71 | `AC-WP-IFCAP-PRCF` |
| `WP-IFCAP-PRCG` | 1 / 1 / 6 | 8 | `AC-WP-IFCAP-PRCG` |
| `WP-IFCAP-PRCH` | 14 / 58 / 121 | 193 | `AC-WP-IFCAP-PRCH` |
| `WP-IFCAP-PRCM` | 4 / 0 / 0 | 4 | `AC-WP-IFCAP-PRCM` |
| `WP-IFCAP-PRCN` | 1 / 11 / 23 | 35 | `AC-WP-IFCAP-PRCN` |
| `WP-IFCAP-PRCO` | 0 / 4 / 1 | 5 | `AC-WP-IFCAP-PRCO` |
| `WP-IFCAP-PRCP` | 5 / 46 / 49 | 100 | `AC-WP-IFCAP-PRCP` |
| `WP-IFCAP-PRCR` | 0 / 1 / 0 | 1 | `AC-WP-IFCAP-PRCR` |
| `WP-IFCAP-PRCS` | 7 / 23 / 28 | 58 | `AC-WP-IFCAP-PRCS` |
| `WP-IFCAP-PRCT` | 2 / 1 / 7 | 10 | `AC-WP-IFCAP-PRCT` |
| `WP-IFCAP-PRCV` | 0 / 0 / 2 | 2 | `AC-WP-IFCAP-PRCV` |
| Rest of the export, not yet tiered | not tiered | 416 records | no criterion yet: the tier classification gate |
| Total | 71 / 218 / 330 | 619 | 18 criteria |

### 5.2.3 Served by M Until Cut-Over

Served by M until cut-over is a phase of the plan and never an exclusion. Every option, the proven one included, stays served by M at a facility until that facility's cut-over is accepted (`FBR-02`, `FBR-05`).

| Work package | `Awaiting Tier 3 gate` | `Awaiting Tier 2 gate` | `Served by M until cut-over` | `Proven` | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| `WP-IFCAP-PRC1` | 0 | 2 | 0 | 0 | 2 |
| `WP-IFCAP-PRC2` | 1 | 0 | 0 | 0 | 1 |
| `WP-IFCAP-PRC5` | 0 | 0 | 1 | 0 | 1 |
| `WP-IFCAP-PRCA` | 17 | 22 | 11 | 0 | 50 |
| `WP-IFCAP-PRCB` | 19 | 28 | 5 | 0 | 52 |
| `WP-IFCAP-PRCD` | 6 | 5 | 1 | 0 | 12 |
| `WP-IFCAP-PRCE` | 11 | 2 | 1 | 0 | 14 |
| `WP-IFCAP-PRCF` | 39 | 14 | 18 | 0 | 71 |
| `WP-IFCAP-PRCG` | 6 | 1 | 1 | 0 | 8 |
| `WP-IFCAP-PRCH` | 121 | 58 | 13 | 1 | 193 |
| `WP-IFCAP-PRCM` | 0 | 0 | 4 | 0 | 4 |
| `WP-IFCAP-PRCN` | 23 | 11 | 1 | 0 | 35 |
| `WP-IFCAP-PRCO` | 1 | 4 | 0 | 0 | 5 |
| `WP-IFCAP-PRCP` | 49 | 46 | 5 | 0 | 100 |
| `WP-IFCAP-PRCR` | 0 | 1 | 0 | 0 | 1 |
| `WP-IFCAP-PRCS` | 28 | 23 | 7 | 0 | 58 |
| `WP-IFCAP-PRCT` | 7 | 1 | 2 | 0 | 10 |
| `WP-IFCAP-PRCV` | 2 | 0 | 0 | 0 | 2 |
| Total, 18 work packages | 330 | 218 | 70 | 1 | 619 |

### 5.2.4 Explicitly Out of Scope

Five exclusions bound the delivery, and each one carries the conclusion it removes.

| Exclusion | What it means here | What a reader may not conclude |
| --- | --- | --- |
| Data migration, including the conversion of free-text records (`FBR-08`) | the store stays where it is, unconverted, and only new entries take coded or selected values | that a data-accuracy defect is repaired, or that the common record of `FBR-12` is excluded |
| Infrastructure and hosting moves | no host, service or managed platform is added, and the port executes nothing on a host of its own | that a deployment change is planned, or that where VistA runs moves |
| New capability and user-interface redesign | the existing browser page stays byte-identical, and no screen is added, removed or changed | that the current browser page is replaced, or that a later increment extends a display |
| Decisions about replacement by other VA programmes, including IFCAP's disposition under iFAMS | the disposition is a customer decision, recorded as a risk and planned nowhere | that the delivery retires a VistA function or settles a programme decision |
| Building the regional and national views of `FBR-12`, including aggregation and reconciliation across facilities | the common inventory status record is in scope; the views built on it are a follow-on | that the common record of `FBR-12` is excluded, or that national visibility arrives with it |

### 5.2.5 Decisions That Change Scope

Six decisions move options between the lists of [Section 5.2.3](#served-by-m-until-cut-over).

| Decision | What moves, and from where to where |
| --- | --- |
| The Tier 2 proof result | on success, 218 options move from `Awaiting Tier 2 gate` to `Served by M until cut-over`, and then to `Proven` option by option |
| The Tier 3 evidence method and its first proof | on success, 330 options move from `Awaiting Tier 3 gate` to `Served by M until cut-over` |
| The customer's confirmation of `FBR-08` to `FBR-10` and their intended parity differences (Section 2.2.2) | the nine current rules those rules change stop being preserved behaviour and become signed-off differences |
| The tier classification and partition of the rest of the export | 416 option records leave the rest-of-export row for named work packages |
| The customer's decision on the four `WP-IFCAP-PRCM` options | those 4 leave `Served by M until cut-over` for a work package, or leave scope |
| IFCAP's disposition under iFAMS | the whole IFCAP population moves out of the delivery, or stays in it |

## 5.3 Engineering Backlog

The backlog turns the 619 options into stories, and it turns the four security findings in migrated code into four more.

**Figure 5.3-1: Stories by wave and tier, with the four security stories, which carry no tier, set beside the waves**  
![Figure 5.3-1: Stories by wave and tier, with the four security stories, which carry no tier, set beside the waves](charts/5-backlog-by-wave-and-tier.svg)

| Wave | `T1` | `T2` | `T3` | Security | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wave 1 | 14 | 58 | 121 | 0 | 193 |
| Wave 2 | 30 | 83 | 116 | 0 | 229 |
| Wave 3 | 9 | 40 | 45 | 0 | 94 |
| Wave 4 | 2 | 4 | 8 | 0 | 14 |
| Wave 5 | 16 | 33 | 40 | 0 | 89 |
| Security stories | 0 | 0 | 0 | 4 | 4 |
| Total | 71 | 218 | 330 | 4 | 623 |

**Where the security stories sit.** The four security rows of [data/5-backlog.csv](data/5-backlog.csv) carry `wave = 1`, because `WP-IFCAP-PRCH` is a wave-1 epic. Figure 5.3-1 draws them in their own bar rather than inside that wave's count.

**623 stories in 18 epics.** The 619 option stories carry one story per option, and the 4 security stories carry one per finding in migrated code (Section 2.3.3). An epic carries its work package's identifier, and a story carries `ST-<family>-<IEN>`, so the purchase-order inquiry is `ST-PRCH-1901`. The increment's own story keeps `INC-1`, which its gate record already uses.

**Waves hold options, not stories.** Each wave's Total column counts options rather than stories. The four security stories carry no tier and sit ahead of the ports they gate.

**Stories by epic.**

| Epic | Stories | Wave | Tier mix `T1` / `T2` / `T3` |
| --- | ---: | ---: | --- |
| `WP-IFCAP-PRCH` | 197 | 1 | 14 / 58 / 121, and 4 security |
| `WP-IFCAP-PRCF` | 71 | 2 | 18 / 14 / 39 |
| `WP-IFCAP-PRCP` | 100 | 2 | 5 / 46 / 49 |
| `WP-IFCAP-PRCS` | 58 | 2 | 7 / 23 / 28 |
| `WP-IFCAP-PRCB` | 52 | 3 | 5 / 28 / 19 |
| `WP-IFCAP-PRCD` | 12 | 3 | 1 / 5 / 6 |
| `WP-IFCAP-PRCE` | 14 | 3 | 1 / 2 / 11 |
| `WP-IFCAP-PRCG` | 8 | 3 | 1 / 1 / 6 |
| `WP-IFCAP-PRC5` | 1 | 3 | 1 / 0 / 0 |
| `WP-IFCAP-PRCO` | 5 | 3 | 0 / 4 / 1 |
| `WP-IFCAP-PRCV` | 2 | 3 | 0 / 0 / 2 |
| `WP-IFCAP-PRC1` | 2 | 4 | 0 / 2 / 0 |
| `WP-IFCAP-PRC2` | 1 | 4 | 0 / 0 / 1 |
| `WP-IFCAP-PRCR` | 1 | 4 | 0 / 1 / 0 |
| `WP-IFCAP-PRCT` | 10 | 4 | 2 / 1 / 7 |
| `WP-IFCAP-PRCA` | 50 | 5 | 11 / 22 / 17 |
| `WP-IFCAP-PRCM` | 4 | 5 | 4 / 0 / 0 |
| `WP-IFCAP-PRCN` | 35 | 5 | 1 / 11 / 23 |

The full list is [data/5-backlog.csv](data/5-backlog.csv): 623 rows.

## 5.4 Effort Estimation

Size is stated in four work classes and never in a unit of effort. A class follows the lines of M that a work package's closure holds, weighted by its tier mix.

**Figure 5.4-1: Work packages by size class, from six of class S to three of class XL**  
![Figure 5.4-1: Work packages by size class, from six of class S to three of class XL](charts/5-size-classes.png)

| Size class | Work packages |
| --- | ---: |
| `S` | 6 |
| `M` | 6 |
| `L` | 3 |
| `XL` | 3 |
| Total | 18 |

**The four classes.**

| Class | Lines of M in the closure | Work packages | Options, `T1` / `T2` / `T3` | Confidence |
| --- | --- | --- | --- | --- |
| `XL` | 10,000 or more | `WP-IFCAP-PRCH`, `WP-IFCAP-PRCP`, `WP-IFCAP-PRCA` (3) | 343: 30 / 126 / 187 | Low |
| `L` | 5,000 to 9,999 | `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCE` (3) | 143: 26 / 39 / 78 | Low |
| `M` | 500 to 4,999 | `WP-IFCAP-PRCB`, `WP-IFCAP-PRCN`, `WP-IFCAP-PRCO`, `WP-IFCAP-PRCG`, `WP-IFCAP-PRCD`, `WP-IFCAP-PRCV` (6) | 114: 8 / 49 / 57 | Low |
| `S` | under 500 | `WP-IFCAP-PRCT`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCR`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRC1`, `WP-IFCAP-PRCM` (6) | 19: 7 / 4 / 8 | Medium |

**The drivers, work package by work package.**

| Work package | Class | `T1` / `T2` / `T3` | Closure routines | Lines of M | Tier 2 options |
| --- | --- | --- | ---: | ---: | ---: |
| `WP-IFCAP-PRCH` | `XL` | 14 / 58 / 121 | 243 | 22,944 | 58 |
| `WP-IFCAP-PRCP` | `XL` | 5 / 46 / 49 | 208 | 14,792 | 46 |
| `WP-IFCAP-PRCA` | `XL` | 11 / 22 / 17 | 74 | 12,578 | 22 |
| `WP-IFCAP-PRCF` | `L` | 18 / 14 / 39 | 138 | 9,882 | 14 |
| `WP-IFCAP-PRCS` | `L` | 7 / 23 / 28 | 85 | 6,916 | 23 |
| `WP-IFCAP-PRCE` | `L` | 1 / 2 / 11 | 65 | 5,109 | 2 |
| `WP-IFCAP-PRCB` | `M` | 5 / 28 / 19 | 56 | 3,985 | 28 |
| `WP-IFCAP-PRCN` | `M` | 1 / 11 / 23 | 35 | 1,722 | 11 |
| `WP-IFCAP-PRCO` | `M` | 0 / 4 / 1 | 15 | 1,654 | 4 |
| `WP-IFCAP-PRCG` | `M` | 1 / 1 / 6 | 17 | 1,042 | 1 |
| `WP-IFCAP-PRCD` | `M` | 1 / 5 / 6 | 11 | 895 | 5 |
| `WP-IFCAP-PRCV` | `M` | 0 / 0 / 2 | 4 | 837 | 0 |
| `WP-IFCAP-PRCT` | `S` | 2 / 1 / 7 | 11 | 340 | 1 |
| `WP-IFCAP-PRC5` | `S` | 1 / 0 / 0 | 1 | 211 | 0 |
| `WP-IFCAP-PRCR` | `S` | 0 / 1 / 0 | 3 | 193 | 1 |
| `WP-IFCAP-PRC2` | `S` | 0 / 0 / 1 | 1 | 118 | 0 |
| `WP-IFCAP-PRC1` | `S` | 0 / 2 / 0 | 1 | 26 | 2 |
| `WP-IFCAP-PRCM` | `S` | 4 / 0 / 0 | 0 | 0 | 0 |
| Package-local sum | four classes | 71 / 218 / 330 | 968 | 83,244 | 218 |

**The confidence rule.** A class reads Medium where fewer than half its options are Tier 3, and Low otherwise. The rate behind the ranking rests on one calibration point. That makes `S` the only Medium class.

**The named exception.** `WP-IFCAP-PRCM` sits in `S` on 0 measured lines, because its four entry routines are files in no package directory. Its own confidence is Low, and its zero is by construction rather than measurement.

**Closure figures are package-local.** The routine and line columns count a shared routine once in each work package that reaches it. Their sum therefore runs above the union [Section 5.2.1](#basis-of-scope) states.

**The rest of the export is not sized.** Its size is an open question with Low confidence ([Section 5.12.3](#evidence-and-references)).

## 5.5 Work Breakdown Structure

The 619 options partition into 18 work packages by one rule, and the packages group into the five waves the order of work follows.

**Figure 5.5-1: The work breakdown of waves 1 to 3, eleven of the eighteen work packages**  
![Figure 5.5-1: The work breakdown of waves 1 to 3, eleven of the eighteen work packages](charts/5-wbs-waves-1-3.png)

| Node | Parent | What it holds |
| ----------- | ----------- | -------------------- |
| Waves 1 to 3 | root | 516 options over 11 work packages |
| Wave 1 | Waves 1 to 3 | `WP-IFCAP-PRCH`, 193 options |
| Wave 2 | Waves 1 to 3 | the three foundations, 229 options |
| Wave 3 | Waves 1 to 3 | the mid-chain and the consumers, 94 options |
| `WP-IFCAP-PRCH` | Wave 1 | 193 options, 243 closure routines, 22,944 lines of M |
| `WP-IFCAP-PRCF` | Wave 2 | 71 options, 138 closure routines, 9,882 lines of M |
| `WP-IFCAP-PRCS` | Wave 2 | 58 options, 85 closure routines, 6,916 lines of M |
| `WP-IFCAP-PRCP` | Wave 2 | 100 options, 208 closure routines, 14,792 lines of M |
| `WP-IFCAP-PRCO` | Wave 3 | 5 options, 15 closure routines, 1,654 lines of M |
| `WP-IFCAP-PRCB` | Wave 3 | 52 options, 56 closure routines, 3,985 lines of M |
| `WP-IFCAP-PRCV` | Wave 3 | 2 options, 4 closure routines, 837 lines of M |
| `WP-IFCAP-PRCE` | Wave 3 | 14 options, 65 closure routines, 5,109 lines of M |
| `WP-IFCAP-PRCG` | Wave 3 | 8 options, 17 closure routines, 1,042 lines of M |
| `WP-IFCAP-PRC5` | Wave 3 | 1 option, 1 closure routine, 211 lines of M |
| `WP-IFCAP-PRCD` | Wave 3 | 12 options, 11 closure routines, 895 lines of M |

**Figure 5.5-2: The work breakdown of waves 4 and 5, the remaining seven work packages**  
![Figure 5.5-2: The work breakdown of waves 4 and 5, the remaining seven work packages](charts/5-wbs-waves-4-5.png)

| Node | Parent | What it holds |
| --------- | -------- | ------------------------------ |
| Waves 4 and 5 | root | 103 options over 7 work packages |
| Wave 4 | Waves 4 and 5 | the sink and the three self-contained families, 14 options |
| Wave 5 | Waves 4 and 5 | the three families entered outside the IFCAP routine tree, 89 options |
| `WP-IFCAP-PRCT` | Wave 4 | 10 options, 11 closure routines, 340 lines of M |
| `WP-IFCAP-PRC1` | Wave 4 | 2 options, 1 closure routine, 26 lines of M |
| `WP-IFCAP-PRC2` | Wave 4 | 1 option, 1 closure routine, 118 lines of M |
| `WP-IFCAP-PRCR` | Wave 4 | 1 option, 3 closure routines, 193 lines of M |
| `WP-IFCAP-PRCA` | Wave 5 | 50 options, 74 closure routines, 12,578 lines of M |
| `WP-IFCAP-PRCM` | Wave 5 | 4 options, no measured closure, no lines of M |
| `WP-IFCAP-PRCN` | Wave 5 | 35 options, 35 closure routines, 1,722 lines of M |

**The partition rule.** The cases are applied in a fixed order, where the first case that matches decides.

| Case | The condition, and the family it records | Options placed |
| --- | --- | ---: |
| 1 | the four-character prefix of the registered entry routine, where that prefix begins `PRC` or `PRX`, so `PRCHRPT` gives `PRCH` | 574 |
| 2 | otherwise the first word of the option name, where that word is at least four characters and begins `PRC` or `PRX`. For example, `PRCAC WAIVED PART` gives `PRCA` | 45 |
| 3 | otherwise a catch-all family, for an entry point in another package whose name carries no such word | 0 |
| 4 | otherwise an unassigned row, reserved for an option record with no identifier | 0 |

The entry routine decides the family, and never the head of the sorted closure list. Reading the rule off that list head would put 279 options in one package. The records outside the partition are counted in [Section 5.2.2](#exhaustively-in-scope).

## 5.6 Work Dependency Matrix

A dependency is one call in a routine's source text that reaches a routine in another work package. The direction is the caller's need.

**Figure 5.6-1: The twelve work packages that call or are called across a package boundary, with each one's in-degree**  
![Figure 5.6-1: The twelve work packages that call or are called across a package boundary, with each one's in-degree](charts/5-dependency-graph.png)

| Work package | Edges out | Targets | Edges in | Sources |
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

**The measurement is static.** A prerequisite list is an upper bound on what a package needs at run time, never a lower bound.

**The weight is narrow rather than diffuse.** 705 cross-package edges cross 49 directed pairs between the 12 participating packages. 34 rows carry a mutual call, which is 17 mutual pairs, and 15 rows are one-way. Four packages hold most of the edges, reading down the Edges-in column: `PRCF`, `PRCS`, `PRCH` and `PRCP`. Six packages appear in no row, because no call reaches them in either direction: `PRC1`, `PRC2`, `PRCA`, `PRCM`, `PRCN` and `PRCR`. A utility in a namespace no package owns is ported by the first package that needs it. That makes 345 edges a port obligation rather than a gap.

The full matrix is [data/5-dependency-matrix.csv](data/5-dependency-matrix.csv): 49 rows.

## 5.7 Implementation Sequencing

The order follows the calls rather than the package list, and a shared routine goes with the first increment whose exercised path reaches it.

**Figure 5.7-1: The fourteen steps in five waves, with the steps on the critical path named in each label**  
![Figure 5.7-1: The fourteen steps in five waves, with the steps on the critical path named in each label](charts/5-sequencing.png)

| Step | Wave | What the step works | Critical path |
| ---: | ---: | --- | --- |
| 1 | 1 | the Increment 1 gate for OPTION `10270` | yes |
| 2 | 1 | the baseline for OPTION `1901` | no |
| 3 | 1 | the increment's build, if its gate reverses | yes |
| 4 | 1 | the increment's own recording | no |
| 5 | 1 | the Tier 1 remainder of `WP-IFCAP-PRCH` | yes |
| 6 | 2 | `WP-IFCAP-PRCF`, the site-context utilities | yes |
| 7 | 2 | `WP-IFCAP-PRCS`, the control-point utilities | yes |
| 8 | 2 | `WP-IFCAP-PRCP`, the supply and inventory family | yes |
| 9 | 3 | `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB` and `WP-IFCAP-PRCV` | yes |
| 10 | 3 | `WP-IFCAP-PRCE` | yes |
| 11 | 3 | `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5` and `WP-IFCAP-PRCD` | yes |
| 12 | 4 | `WP-IFCAP-PRCT`, the sink | no |
| 13 | 4 | `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2` and `WP-IFCAP-PRCR` | no |
| 14 | 5 | `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN` | no |

**The fourteen steps.**

| Step | Work packages | Prerequisites | The evidence that closes it |
| ---: | --- | --- | --- |
| 1 | `WP-IFCAP-PRCH`, the gate for OPTION `10270` | none | the gate record: `AC-INC-1-01` to `AC-INC-1-05` |
| 2 | `WP-IFCAP-PRCH`, the ported baseline | 1 | `SC-1` and `SC-10` |
| 3 | `WP-IFCAP-PRCH`, the increment's build | 1, 2 | `SC-2` to `SC-8` |
| 4 | `WP-IFCAP-PRCH`, the increment's recording | 1 | `SC-2` and `SC-3` |
| 5 | `WP-IFCAP-PRCH`, the Tier 1 remainder | 2, 3, 4 | `AC-WP-IFCAP-PRCH` |
| 6 | `WP-IFCAP-PRCF` | 5 | `AC-WP-IFCAP-PRCF` |
| 7 | `WP-IFCAP-PRCS` | 6 | `AC-WP-IFCAP-PRCS` |
| 8 | `WP-IFCAP-PRCP` | 6, 7 | `AC-WP-IFCAP-PRCP` |
| 9 | `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCV` | 6, 7, 8 | their three criteria |
| 10 | `WP-IFCAP-PRCE` | 9 | `AC-WP-IFCAP-PRCE` |
| 11 | `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCD` | 7, 8, 9, 10 | their three criteria |
| 12 | `WP-IFCAP-PRCT` | 8 | `AC-WP-IFCAP-PRCT` |
| 13 | `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR` | 2 only | their three criteria |
| 14 | `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` | none in code | their three criteria, and the `WP-IFCAP-PRCM` decision |

**The four streams beside the chain, and the one resource that limits each.**

| Stream | Steps it covers | The one resource that limits it |
| --- | --- | --- |
| The increment chain | 1, 3 and 5 to 12 | one Rust toolchain host. It orders the foundations and the mid-chain, because every step builds and tests one crate against the same store, session model and case reader. |
| Recording the originals | 4, and each later increment's recording | one recording host, owned by the customer. A recording is an input to a step and never an output of one. While the host is unavailable the dependent cases stay `NOT COMPARED`. |
| The self-contained families | 13 | the same toolchain host, which is why these three families do not in practice overlap with the chain |
| The customer's decisions | 14, and the two decisions that gate the rest | one named customer reviewer, because the same body takes the decisions the later steps read |

**The critical path is steps 1, 3 and 5 to 11.** It runs from the gate through the three foundations to the last step another step waits on. Steps 2, 4, 12, 13 and 14 sit off the path. The baseline produces no new evidence, the recording waits on the gate, and the last three block nothing.

**A step's options port tier by tier.** Within any step the Tier 2 and Tier 3 options wait on the gates of [Section 5.2.2](#exhaustively-in-scope). A step therefore closes on the criteria of the options its gates allow.

## 5.8 Transformation Roadmap

Nine milestones sit on the axis of the sequence steps, and each is reached when its evidence exists rather than by elapsed time.

**Figure 5.8-1: The nine milestones on the five work waves and the fourteen sequence steps, with `M-09` at the Readiness position after the last step**  
![Figure 5.8-1: The nine milestones on the five work waves and the fourteen sequence steps, with `M-09` at the Readiness position after the last step](charts/5-milestones.svg)

| Element | Position on the axis | The lane it is drawn in |
| --- | --- | --- |
| Wave 1 bar | spans steps 1 to 5 | Wave 1 |
| Wave 2 bar | spans steps 6 to 8 | Wave 2 |
| Wave 3 bar | spans steps 9 to 11 | Wave 3 |
| Wave 4 bar | spans steps 12 and 13 | Wave 4 |
| Wave 5 bar | spans step 14 | Wave 5 |
| `M-01` | step 1 | Wave 1 |
| `M-02` | step 2 | Wave 1 |
| `M-03` | step 3 | Wave 1 |
| `M-04` | step 4 | Wave 1 |
| `M-05` | step 5 | Wave 1 |
| `M-06` | step 8 | Wave 2 |
| `M-07` | step 11 | Wave 3 |
| `M-08` | step 14 | Wave 5 |
| `M-09` | readiness | the fifth lane, a drawing label only: no wave spans the readiness position |

**The nine milestones.**

| ID | Milestone | Evidence that completes it | Waits on | Review that accepts it | Unlocks |
| --- | --- | --- | --- | --- | --- |
| `M-01` | Increment 1 gate executed and recorded | The gate record in the crate specification's delivery-order section: OPTION `10270` not started, the `APCD` cross-reference absent | Nothing | `AC-INC-1-01` to `AC-INC-1-05` | `M-03` and `M-04`, only once the cross-reference is supplied |
| `M-02` | Baseline re-confirmed: OPTION `1901` and its evidence as they stand | Recorded results (Section 4.3) | `M-01` | `SC-1` and `SC-10` pass bars | `M-03`, `M-04`, `M-05` |
| `M-03` | Increment fixture and hand-derived expected transcripts committed before any Rust change | The fixture and expected outputs | `M-01` reversed, `M-02` | `SC-2` to `SC-8` | `M-05` |
| `M-04` | Increment recorded: two byte-identical runs, digest list published last | Case folders with their digest list | `M-01` reversed | `SC-2` and `SC-3` | `M-05`, `M-09` evidence |
| `M-05` | `WP-IFCAP-PRCH` closed | `AC-WP-IFCAP-PRCH` | `M-02`, `M-03`, `M-04`; the tier gates | `AC-WP-IFCAP-PRCH` | `M-06` |
| `M-06` | Three foundations closed: `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCP` | Their three `AC-WP-` criteria | `M-05`; the tier gates | The same criteria | `M-07`, and step 12 |
| `M-07` | Mid-chain and consumers closed; the critical path ends | `AC-WP-` criteria of `PRCO`, `PRCB`, `PRCV`, `PRCE`, `PRCG`, `PRC5`, `PRCD` | `M-06`; the tier gates | The same criteria | `M-09`; no other milestone waits on it |
| `M-08` | IFCAP's 18 work packages closed, 619 options accepted | `AC-WP-` criteria of `PRCT`, `PRC1`, `PRC2`, `PRCR`, `PRCA`, `PRCM`, `PRCN`; the `WP-IFCAP-PRCM` decision | `M-02` and `M-06`; the tier gates; the decisions of [Section 5.2.5](#decisions-that-change-scope) | The same criteria | `M-09` |
| `M-09` | Readiness for acceptance | Every criterion satisfied, its evidence recorded | `M-07`, `M-08` | The acceptance decision itself, taken by the customer's named reviewer | The acceptance decision |

**The completion condition.** A work-package milestone completes when every option of its work packages is accepted on recorded parity. A Tier 2 and a Tier 3 option come after its gate ([Section 5.2.2](#exhaustively-in-scope)). Criteria are cited by the identifiers Section 4.5 defines. The review is applied by the customer's named reviewer, a role and never an individual.

## 5.9 Migration Strategy

Authority moves one option at a time, and only on a recorded acceptance. A facility is therefore served by M until its own cut-over is accepted.

**Figure 5.9-1: The cut-over path for one option, with the rollback that returns it to M**  
![Figure 5.9-1: The cut-over path for one option, with the rollback that returns it to M](charts/5-cut-over-and-rollback.png)

| Step | What it holds |
| --- | --- |
| A facility on VistA, served by M until cut-over | the original answers every session of that facility |
| Its version is ingested, compared and classified | each difference is read against the common baseline |
| Each in-scope option is recorded and ported beside the original | the port runs beside M and owns no transcript |
| The option's cases match byte for byte, with no outstanding `MISMATCH` | parity is recorded for the input classes the cases exercise |
| [The option's tier gate is open (Section 5.2.2)](#exhaustively-in-scope) | a Tier 2 or Tier 3 option waits on its gate |
| An acceptance record is written for that option | the named reviewer's recorded act |
| Cut-over control enables the ported code for the facility | the switch is a configuration change, not a code fork |
| Coexisting: the port answers and the original is still there | one facility's option, on that facility's schedule |
| Cut over: the port answers for the option at that facility | authority for the recorded classes moves |
| Rollback: a criterion fails after the wave's commit | the rollback begins |
| Rollback: one Rust commit is reverted and no routine is changed | the revert unit is a commit |
| Rollback: the crate returns to its baseline; M never stopped serving | the facility keeps a working system throughout |

**Cut-over is per option and per facility.** A facility's option cuts over only after its own recordings match and its tier gate is open. Each facility moves on its own schedule, with no national switch (`FBR-02`).

**Rollback reverts one Rust commit and never changes a routine.** The revert unit is a commit, so a failing criterion returns the crate to its baseline while the original keeps serving. Nothing in the source export is written, which is why a rollback cannot leave a facility without a working system.

**Nothing stays in M permanently.** Every tier cuts over only after its gate. The 330 Tier 3 options are served by M until the evidence method of [Section 5.2.1](#basis-of-scope) opens theirs. The facility states are defined once in Section 3.2.3, and the exclusions that bound a cut-over are those of [Section 5.2.4](#explicitly-out-of-scope).

## 5.10 Master Test Strategy

A verdict compares what one case fed to the original with what the port produced. A case with no usable recording is reported as never a pass.

**Figure 5.10-1: The comparison method, from the recording to the verdict**  
![Figure 5.10-1: The comparison method, from the recording to the verdict](charts/5-golden-capture-method.png)

| Step | What it holds |
| --- | --- |
| 1 Record the original, twice per case | a recording is an input to the work, and never an output of it |
| 2 Publish the digest list last | two runs of one case must be byte-identical |
| 3 Run the ported session on the same inputs | the port takes the case's inputs and its fixture world |
| 4 Apply the case's own documented normalisation rules, where the case declares them | applied on both sides, and only where the case declares them |
| 5 Compare the transcript bytes and the return value | the recording decides parity, never a reading of the code |
| 6 Decide the verdict | one verdict per case, written once |
| A corpus case compares raw bytes, with no normalisation | the corpus case is the branch that applies no rule |
| A case with no usable recording | reported as `NOT COMPARED` |
| `NOT COMPARED`, never a pass | an unrecorded case proves nothing |

**The method has six parts.** Record, digest, run the ported session, normalise both sides, compare, and decide the verdict. The recording is made on the team's own host, because a recording is an input to a step and never an output of one.

**The four layers.**

| Layer | Entry condition | What it proves | The failure that disqualifies the result |
| --- | --- | --- | --- |
| Functional parity | a source contract, a fixture world and a committed recording for the option | the transcript and the return value equal the recording, case by case | a `MISMATCH`, or a capture verdict that regressed |
| Integration | the change compiles with the pinned toolchain, and each target compiles from the public interface alone | the corpus model, the loopback server and the served files behave as their own targets assert | a target that fails to compile or fails, or a test that needs a container |
| Performance | the option has a recorded case and its own fixture world | the measurable limits hold on that option's own display | a limit measured outside its stated procedure, or a case that panics |
| Security | a finding names the code path the change touches | the change removes the weakness, and a test proves the removal | a remediation that landed without its proving test |

**Four comparison elements.** A verdict reads the transcript bytes, the return value, the identity of the session and the store state after the session. The store element is the one a Tier 3 option needs and the one the method cannot yet supply ([Section 5.2.1](#basis-of-scope)).

**Verdict precedence.**

| Order | The stage that settles the case | Verdict |
| --- | --- | --- |
| 1 | a boundary-class case | `BOUNDARY` |
| 2 | a failed integrity check of the recording or of the case | `NOT COMPARED` |
| 3 | no transcript | `NOT COMPARED` |
| 4 | a quarantined recording | `QUARANTINED` |
| 5 | otherwise the session runs | `MATCH` or `MISMATCH` |

The meanings of those verdicts are defined once, in the conventions table of Section 4.2. The recorded results of the one option the method has been run on are in Section 4.3.

## 5.11 Risk Register

Risk is read on two bands, impact and likelihood, and the severity is the matrix of those bands alone.

**Figure 5.11-1: Risks `R-01` to `R-08`, likelihood against severity**  
![Figure 5.11-1: Risks `R-01` to `R-08`, likelihood against severity](charts/5-risks-r01-r08.png)

| ID | The risk it marks | Likelihood | Severity | Quadrant |
| --------- | ----------------------------- | ---------- | -------- | --------------------- |
| `R-01` | data migration is excluded, so a data-accuracy defect is not repaired | High | High | severe and likely |
| `R-02` | recording capacity falls short, so cases stay not compared | Medium | High | severe but less likely |
| `R-03` | the line-3 directive notice is breached by a modified routine | Low | Medium | less severe and less likely |
| `R-04` | the iFAMS programme retires IFCAP before an increment lands | Low | Medium | less severe and less likely |
| `R-05` | a data-accuracy finding is mistaken for something parity answers | High | High | severe and likely |
| `R-06` | the increment cannot be built for a missing dictionary cross-reference | High | High | severe and likely |
| `R-07` | the effort calibration rests on one measured record | High | High | severe and likely |
| `R-08` | no recording of the increment exists, so its cases are never compared | High | High | severe and likely |

**Figure 5.11-2: Risks `R-09` to `R-14` and `R-16`, likelihood against severity**  
![Figure 5.11-2: Risks `R-09` to `R-14` and `R-16`, likelihood against severity](charts/5-risks-r09-r16.png)

| ID | The risk it marks | Likelihood | Severity | Quadrant |
| --------- | ----------------------------- | ---------- | -------- | --------------------- |
| `R-09` | a gate host lacks the pinned toolchain | Low | Medium | less severe and less likely |
| `R-10` | the four findings in migrated code ship unremediated | High | High | severe and likely |
| `R-11` | the YottaDB release behind the recordings cannot be named | High | Medium | less severe but likely |
| `R-12` | the published census differs from the measured one | High | Medium | less severe but likely |
| `R-13` | two committed records disagree about a recording's presence | High | Medium | less severe but likely |
| `R-14` | the work's own record degrades | High | Medium | less severe but likely |
| `R-16` | Tier 2 and Tier 3 options need facilities the crate lacks | Medium | High | severe but less likely |

**Figure 5.11-3: Risks `R-FS-01` to `R-FS-05`, likelihood against severity**  
![Figure 5.11-3: Risks `R-FS-01` to `R-FS-05`, likelihood against severity](charts/5-risks-rfs.png)

| ID | The risk it marks | Likelihood | Severity | Quadrant |
| --------- | ----------------------------- | ---------- | -------- | --------------------- |
| `R-FS-01` | the sizing covers one VistA version, and facility onboarding is not sized | High | High | severe and likely |
| `R-FS-02` | other facility versions differ in ways one version cannot show | Medium | High | severe but less likely |
| `R-FS-03` | `FBR-08` to `FBR-10` change behaviour on write paths the port lacks | High | High | severe and likely |
| `R-FS-04` | regional and national views need follow-ons outside scope | High | Medium | less severe but likely |
| `R-FS-05` | pilot groups and reference sites need customer confirmation | High | Medium | less severe but likely |

**The severity matrix.**

| Impact band | Likelihood high | Likelihood medium | Likelihood low |
| --- | --- | --- | --- |
| High: the deliverable, its evidence or an acceptance on it cannot be produced, or would be false | High | High | Medium |
| Medium: the work still delivers, but a quantity a decision rests on must be reworked | Medium | Medium | Low |
| Low: a document or a usage convention must be corrected, and no decision changes | Low | Low | Low |

**The register.** Twenty risks are registered, 15 recorded and 5 future-state; 11 are High and 9 are Medium.

| ID | Risk | Category | Severity | <span style="white-space:nowrap">Likelihood</span> | Impact | Mitigation | Owner type | <span style="white-space:nowrap">Confidence</span> |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `R-01` | Data migration is excluded, so a data-accuracy defect is not repaired | Data | High | High | High | The exclusion and what follows from it are stated | Blitzy <span style="white-space:nowrap">engineering</span>; customer | High |
| `R-02` | Recording capacity falls short, so cases stay not compared | Customer | High | Medium | High | Recording is a named obligation, run through committed scripts | Team or recording owner; customer | High |
| `R-03` | The line-3 directive notice is breached by a modified routine | Programme | Medium | Low | High | No file under the source export is modified | Blitzy engineering | High |
| `R-04` | The iFAMS programme retires IFCAP before an increment lands | Programme | Medium | Low | High | The disposition is a customer decision | VA programme; customer | Medium |
| `R-05` | A data-accuracy finding is mistaken for something parity answers | Data | High | High | High | The finding and its boundary are carried where acceptance reads them | VA programme | Low |
| `R-06` | The increment cannot be built for a missing dictionary cross-reference | Technical | High | High | High | The gate record is its criterion, and the restore step adds the definition | Customer; Blitzy engineering | High |
| `R-07` | The effort calibration rests on one measured record | Commercial | High | High | High | Every figure is a low, base and high range, with the weakness stated | Blitzy engineering; Blitzy commercial | High |
| `R-08` | No recording of the increment exists, so its cases are never compared | Technical | High | High | High | An unrecorded case is never a pass | Team or recording owner | High |
| `R-09` | A gate host lacks the pinned toolchain | Technical | Medium | Low | High | The toolchain is pinned, and a host without it reports not run | Blitzy engineering; customer | High |
| `R-10` | The four findings in migrated code ship <span style="white-space:nowrap">unremediated</span> | Security | High | High | High | Each carries a verdict and a story before the port it gates | Blitzy engineering | High |
| `R-11` | The YottaDB release behind the recordings cannot be named | Technical | Medium | High | Medium | A re-record on the new release precedes any claim resting on it | Customer; team or recording owner | High |
| `R-12` | The published census differs from the measured one | Technical | Medium | High | Medium | The files committed with each count are its only source | Blitzy engineering | High |
| `R-13` | Two committed records disagree about a recording's presence | Technical | Medium | High | Medium | The verdicts in the report are what an acceptance reads | Blitzy engineering; team or recording owner | High |
| `R-14` | The work's own record degrades | Programme | Medium | High | Medium | The commit, the ledger and the log are the audit | Blitzy engineering | High |
| `R-16` | Tier 2 and Tier 3 options need facilities the crate lacks | Technical | High | Medium | High | M keeps serving each option while the port is compared beside it, and the estimate can be revisited | Blitzy engineering | Medium |
| `R-FS-01` | The estimate sizes porting on one VistA version; facility ingest, <span style="white-space:nowrap">classification</span> and per-facility proof are not sized | <span style="white-space:nowrap">Commercial</span> | High | High | High | The estimate's scope is stated, and the unsized work is named | Blitzy engineering; Blitzy commercial | Low |
| `R-FS-02` | Other facility versions differ in ways one version cannot show, so the mix of local needs and defects is unknown | Technical | High | Medium | High | Facility ingest and baseline <span style="white-space:nowrap">comparison</span> are designed | Customer; Blitzy engineering | Low |
| `R-FS-03` | `FBR-08`, `FBR-09` and `FBR-10` change behaviour on write paths the port does not yet have, so parity there rests on signed-off differences | Technical | High | High | High | The three rules are marked customer to confirm | Customer; Blitzy engineering | Low |
| `R-FS-04` | Regional and national views need follow-ons outside scope; the common record alone gives no national visibility | Programme | Medium | High | Medium | The common record is in scope, and the views are a follow-on | VA programme | Low |
| `R-FS-05` | Pilot groups and reference sites need customer confirmation; the candidates are unverified stakeholder statements | Customer | Medium | High | Medium | Both are named as customer decisions | Customer | Low |

**Three of the High risks sit on work no port has reached.** `R-FS-01` sits on unsized onboarding and `R-FS-02` on other facility versions. `R-FS-03` sits on write paths the port does not have. The five future-state risks carry Low confidence. Each follows from a rule the common application must enforce, not from a defect in the port.

## 5.12 Appendices

### 5.12.1 Glossary

| Term | Definition | See |
| --- | --- | --- |
| Option | A menu entry that runs a routine; the unit this plan moves one at a time | [Section 5.2.1](#basis-of-scope) |
| Routine | One file of M code, and VistA's unit of program code | [Section 5.5](#work-breakdown-structure) |
| Exercised closure | The routines an option's entry point actually reaches, which is what a port must reproduce | [Section 5.4](#effort-estimation) |
| Tier | The class of the hardest feature an option's exercised closure reaches | [Section 5.2.1](#basis-of-scope) |
| FileMan facility | A print or sort template, a date prompt, a queued job or a list screen, which the crate does not implement | [Section 5.2.1](#basis-of-scope) |
| Mutable store | A store a session may write to, which a Tier 3 option needs and the crate does not have | [Section 5.2.1](#basis-of-scope) |
| Evidence method | The rule set by which one comparison proves or fails to prove parity | [Section 5.10](#master-test-strategy) |
| Work package | A family of options sharing a routine namespace, carried as one epic | [Section 5.5](#work-breakdown-structure) |
| Epic and story | An epic carries a work package's identifier; a story carries one option's work | [Section 5.3](#engineering-backlog) |
| Wave | A group of sequence steps that close one band of work packages | [Section 5.7](#implementation-sequencing) |
| Critical path | The longest chain of steps that a later step waits on | [Section 5.7](#implementation-sequencing) |
| Cut-over | The recorded act that moves authority for an option at a facility from M to Rust | [Section 5.9](#migration-strategy) |
| Coexistence | A period in which the port answers a comparison while the original answers every live session | [Section 5.9](#migration-strategy) |
| Rollback | The revert of one Rust commit, after which M answers again and no routine has changed | [Section 5.9](#migration-strategy) |
| Parity | The port prints exactly what a recording holds, case by case, after the case's normalisation | [Section 5.10](#master-test-strategy) |
| Size class | One of four bands of package-local lines of M | [Section 5.4](#effort-estimation) |
| In-degree | The number of cross-package call edges that arrive at a work package | [Section 5.6](#work-dependency-matrix) |
| VistA | The VA's health information system, whose routines and data this plan ports | [Section 5.2.1](#basis-of-scope) |
| YottaDB | The database engine the recording image runs | [Section 5.11](#risk-register) |

### 5.12.2 Acronyms

| Acronym | Expansion |
| --- | --- |
| M | MUMPS, the language VistA's routines are written in |
| IFCAP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement |
| VA | the Department of Veterans Affairs |
| iFAMS | the VA's integrated financial and acquisition management system |
| RPC | a remote procedure call, one of VistA's interfaces to a remote client |
| HL7 | Health Level Seven, the messaging standard VistA's interfaces use |
| IEN | internal entry number, a record's own key in a VistA file |
| CSV | a comma-separated values file, the form this document's data files take |

### 5.12.3 Evidence and References

**Citations.** Each fact this document states has one source, and the row names it.

| Fact | Where it is stated | Tag |
| ------------ | ------------------------ | ----- |
| Tier counts, and the population they sum to | `blueprint/tools/plan/tiers.csv:621-623` and the `TOTAL` row at `:636` | VERIFIED |
| The 18 work packages, their tier mix, closure routines and lines of M | `blueprint/tools/plan/work.csv:621-638` | VERIFIED |
| Export size, and the IFCAP slice inside it | `blueprint/tools/plan/scope.csv:2-3` and `:7-12` | VERIFIED |
| Story rows, epics and waves | `blueprint2/understand/data/5-backlog.csv`, 623 rows | VERIFIED |
| Directed pairs, edge counts and the mutual flag | `blueprint2/understand/data/5-dependency-matrix.csv`, 49 rows | VERIFIED |
| The 14 steps, the streams and the critical path | `blueprint/plan/13-implementation-sequencing.md:102-115`, `:189-201` and `:203-221` | VERIFIED |
| The nine milestones | `blueprint/plan/14-transformation-roadmap.md:226-234` | VERIFIED |
| The per-work-package size ranking | `blueprint/plan/10-effort-estimation.md:243-263` | INFERRED |
| The four FileMan facilities behind Tier 2 | `blueprint/plan/17-transformation-feasibility-assessment.md:127` | VERIFIED |
| The five exclusions of [Section 5.2.4](#explicitly-out-of-scope) | `blueprint/plan/19-defined-scope-of-delivery.md:130-133` for the four `X-01` to `X-04`; the fifth from `FBR-12` (Section 2.2.2) | VERIFIED |
| Cut-over, coexistence and rollback | `blueprint/plan/15-migration-strategy.md:112-146` and `:196-223` | VERIFIED |
| The comparison method, the four layers and the verdict order | `blueprint/plan/16-master-test-strategy.md:69-84`, `:83-167` and `:185-203` | VERIFIED |
| The 15 recorded risk rows of [Section 5.11](#risk-register) | `blueprint/plan/18-risk-register.md:144-148` and `:154-164`, which hold all 16 rows the register draws on; `R-15` at `:163` is the one row withheld | VERIFIED |
| The five future-state risk rows of [Section 5.11](#risk-register) | the future-state rules of Section 2.2.2: facility ingest, classification and proof from `FBR-03` to `FBR-05`; pilots and reference sites from `FBR-06` and `FBR-07`; write-path changes from `FBR-08` to `FBR-10`; the regional and national views from `FBR-12` | INFERRED |
| The ported inquiry's closure of 7 routines and 572 lines of M | `blueprint/tools/plan/tiers.csv:69` | VERIFIED |

**How each figure was obtained.** Every number here is quoted from a committed file, and none was measured again. The tier and package figures are cells of `tiers.csv` and `work.csv`. The split counts of [Section 5.2.3](#served-by-m-until-cut-over) are the tier cells of `work.csv` read per package. The proven option is taken out of its own package. The wave counts are the `wave` column of `data/5-backlog.csv`. The dependency figures are sums over `data/5-dependency-matrix.csv`. The milestone positions are read from [Section 5.8](#transformation-roadmap) against the steps of [Section 5.7](#implementation-sequencing).

**Assumptions.**

| Assumption | What it settles |
| --- | --- |
| One story per option | a wave's story count equals its option count |
| Size follows package-local lines of M | a shared routine counts in every work package that reaches it |
| Severity is the matrix of two bands alone | a likelihood band is a band, never a probability |
| A milestone is reached by evidence | no milestone carries a date or a duration |

**Open questions, each carrying Low confidence.**

- The Tier 3 evidence method is not defined in the plan ([Section 5.2.1](#basis-of-scope)).
- The rest of the export is not tiered, partitioned or sized, and its overlap with the 18 closures is not measured.
- The four `WP-IFCAP-PRCM` options have no measured closure.
- The recording image's engine release is not stated.

**Data files.**

| File | What it holds |
| --- | --- |
| [data/5-backlog.csv](data/5-backlog.csv) | 623 story rows, one per option and one per security finding in migrated code |
| [data/5-dependency-matrix.csv](data/5-dependency-matrix.csv) | 49 directed call pairs between work packages, with their edge counts |
