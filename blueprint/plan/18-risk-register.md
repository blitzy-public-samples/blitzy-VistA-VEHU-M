# 18 Risk register (P2-10)

This is the plan's register of what could stop the M-to-Rust migration from reaching the standard case BC-01 sets, or could make a delivered increment worth less after it is accepted: the risks the request names for this artifact, and the ones this plan's own evidence base creates. Seventeen rows are recorded, R-01 to R-17, each with a category, a severity from a criterion stated once in section 1, a mitigation that names the artifact, committed script or command implementing it, an owner type, the open question it leaves, and a tag. It holds no probability, no score and no money figure, because none of those could be measured on this tree; a severity band with its criterion stated is what the register holds instead. The five risks the request names for this artifact are R-01 to R-05, and section 6 answers each against the evidence the review row for P2-10 requires.

## Purpose and scope

Six questions, one per section. How a severity band, a category and an owner type are decided, so a reader can disagree with a band without disagreeing with the fact behind it: section 1. What the seventeen risks and assumptions are, five the request names and twelve this plan's evidence creates: section 2. Which assumptions the register itself rests on, and how each is checked: section 3. Which questions the register leaves open, who closes each and in which artifact: section 4. What the register deliberately does not cover: section 5. Whether the five risks the request requires are present with a severity, a mitigation and an owner type: section 6.

The standard everything here is measured against is the case's own: a ported option's transcript bytes and return value must equal the original's for the same input and the same store, with the M source and its data dictionary as the source of truth and a recording as evidence about the original only (`blueprint/plan/CASE.md:191`). A risk in this register is therefore always a risk to that standard, to the evidence that proves it, or to a plan quantity that a decision will be taken on.

Out of scope, and stated so that no reader takes this file for something larger. It estimates nothing (`10-effort-estimation.md`, P4-04), prices nothing (P5-06 owns both commercial inputs and both are `UNSET`), sequences nothing (`13-implementation-sequencing.md`, P4-05), remediates nothing: the security findings it carries are remediated by the port that reaches them, under `04-current-to-future-gap-analysis.md` (P3-04) and `09-engineering-backlog.md` (P4-02). It names no person, no date and no currency amount, and it prescribes no order of work.

## Sources read

Every source below was read in this checkout while this document was written. The plan CSVs were parsed with the Python `csv` module rather than by splitting a shell pipeline, because several cells carry commas inside a quoted field.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The notice and hard-MUMPS census | `blueprint/understand/data/notices.csv` | the whole file: `N-01` at `blueprint/understand/data/notices.csv:2`, the line-3 notice count `N-02` at `:3`, the phrase-anywhere count `N-03` at `:4`, the complement `N-04` at `:5`, and metrics `N-05` to `N-13` at `:6-14` | VERIFIED |
| The eligibility measurement | `blueprint/tools/plan/scope.csv` | the routine and line totals at `blueprint/tools/plan/scope.csv:2-3`, the IFCAP counts and shares at `:7-10`, and the reconciliation verdict `REC-01` at `:15` | VERIFIED |
| The tier classification | `blueprint/tools/plan/tiers.csv` | the four `TIER` rows at `blueprint/tools/plan/tiers.csv:621-624`, the five `CENSUS` rows at `:625-629`, the four `CALIBRATION` rows at `:630-633`, the published-census reconciliation at `:634`, and the `TOTAL` row at `:637` | VERIFIED |
| The work-package partition | `blueprint/tools/plan/work.csv` | the eighteen `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638` and the `TOTAL` row at `:639` | VERIFIED |
| The security findings | `blueprint/understand/08-security-and-vulnerability-assessment.md` | the severity scale at `blueprint/understand/08-security-and-vulnerability-assessment.md:83-87`, the finding register at `:186-200`, the four findings in migrated code at `:202`, and the unassessed areas at `:176-179` | VERIFIED |
| The application inventory | `blueprint/understand/01-application-inventory.md` | the repository totals and the IFCAP share at `blueprint/understand/01-application-inventory.md:72-82`, the recording runtime rows at `:392-395`, the YottaDB release recorded `NOT VERIFIED` at `:399` with its reason at `:402` and the upgrade path at `:404`, and the toolchain presence check at `:414` | VERIFIED |
| The effort estimate | `blueprint/plan/10-effort-estimation.md` | the rate ladder at `blueprint/plan/10-effort-estimation.md:42`, the published-census divergence recorded `NOT VERIFIED` at `:40`, the calibration assumption at `:58` and the open question that hands the misestimate risk to this file at `:62` | VERIFIED |
| The feasibility assessment | `blueprint/plan/17-transformation-feasibility-assessment.md` | the Tier 2/3 coexistence question at `blueprint/plan/17-transformation-feasibility-assessment.md:64` and the recording-host question it hands to this file at `:65` | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | the boundary and the four exclusions at `blueprint/plan/CASE.md:123-140`, the two invariants at `:191`, the two corpus records at `:203`, the ladder's precedence rule at `:232`, the toolchain statement at `:241` and the final re-run's invocation at `:250` | VERIFIED |
| The degradation log | `blueprint/plan/DEGRADATION-LOG.md` | the ID map at `blueprint/plan/DEGRADATION-LOG.md:83-93`, the recording-host open question at `:66`, and entries `DG-01` to `DG-06` with their restore steps at `:137-223` | VERIFIED |
| The plan ledger | `blueprint/plan/STATUS.md` | the scope check at `blueprint/plan/STATUS.md:44`, the commit-order finding at `:45`, its open question at `:60`, and this artifact's own row at `:87` | VERIFIED |
| The delivery-order option and its variant | `Packages/Kernel/Globals/19+OPTION.zwr`, `Packages/IFCAP/Routines/PRCHRPT.m`, `Packages/IFCAP/Routines/PRCHPAT.m` | OPTION `10270` at `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`, the `PRCHDELV` screen at `Packages/IFCAP/Routines/PRCHRPT.m:11`, and the index selection that needs `APCD` at `Packages/IFCAP/Routines/PRCHPAT.m:80` | VERIFIED |
| The file-442 dictionary | `Packages/VA FileMan/Globals/DD.zwr` | the cross-reference list at `Packages/VA FileMan/Globals/DD.zwr:514205-514231`, which holds no `APCD` | VERIFIED |
| The Tier 2 evidence | `Packages/IFCAP/Routines/PRCPRDIN.m`, `Packages/IFCAP/Routines/PRCPREME.m` | the print through `EN1^DIP` at `Packages/IFCAP/Routines/PRCPRDIN.m:8` and at `Packages/IFCAP/Routines/PRCPREME.m:7` | VERIFIED |
| The ported crate | `rust/ifcap-po-inquiry/` | the read-only scope statement and world A's node count at `rust/ifcap-po-inquiry/SPEC.md:1266` and `:1303`, the fixed session context at `rust/ifcap-po-inquiry/src/inquiry.rs:117-122`, the output limit at `rust/ifcap-po-inquiry/src/mumps.rs:544`, the verdict vocabulary at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-647`, and the corpus verdict at `rust/ifcap-po-inquiry/REPORT.md:2146` | VERIFIED |
| The request and the plan | not a repository file: both are supplied with this work and have no path in the checkout | the five risks this artifact is required to carry, the four exclusions, the two `UNSET` commercial inputs, and the data-accuracy finding the request names as `26-02023-176` | VERIFIED |

## How produced

The document was written once, in this run, from the sources above. No figure was measured here: each is quoted from a committed CSV row at a cited line, taken from a sibling artifact, or re-read from the file the row names.

| Step | Method | Result | Tag |
|---|---|---|---|
| The mandatory five enumerated | the request's list for this artifact read in full, then each risk located in the tree before a row was written for it | R-01 to R-05, each with the document or command that states it | VERIFIED |
| The notice counts taken, not remembered | `notices.csv` rows `N-02` and `N-03` read at `blueprint/understand/data/notices.csv:3-4`, and the request's earlier figure of `5,860` treated as superseded | `8,084` routines whose third line carries the notice, and `8,117` files holding the phrase on `8,122` lines, as R-03 states | VERIFIED |
| The increment gate re-run | the five gate commands of `DG-01` executed against this tree while writing | `0` `APCD` cross-references under file 442, `0` in the INDEX export, `0` in the file-442 data, and `Packages/IFCAP/Routines/PRCHPAT.m:80` the one file naming the absent index. The eight nodes at `Packages/VA FileMan/Globals/DD.zwr:514835-514842` define field 23 `LAST DIGIT OF FISCAL YEAR` as a computed `CJ1` field, while piece 11 of node 23 is where field `48` `TYPE OF ORDER` is stored: `^DD(442,48,0)` reads `TYPE OF ORDER^S^D:DELIVERY ORDER;P:DETAILED PURCHASE CARD ORDER;…^23;11^Q` at `Packages/VA FileMan/Globals/DD.zwr:514968`, the `APC` index on that field is defined at `Packages/VA FileMan/Globals/DD.zwr:514216`, and its MUMPS cross-reference keys on `$P($G(^PRC(442,DA,23)),U,11)` at `Packages/VA FileMan/Globals/DD.zwr:514971`. The field the variant screens on is therefore present, and the absent definition is the `APCD` cross-reference alone, which is R-06 | VERIFIED |
| The security findings read from their register | the four findings marked in migrated code read at `blueprint/understand/08-security-and-vulnerability-assessment.md:186-202`, with the artifact that carries each | R-10, naming `SEC-06`, `SEC-11`, `SEC-12` and `SEC-13`, their proving artifact and their sequencing rule | VERIFIED |
| The calibration and engine gaps taken from their entries | `DG-02` and `DG-04` read at `blueprint/plan/DEGRADATION-LOG.md:160-171` and `:186-197`, and this artifact's ledger row read at `blueprint/plan/STATUS.md:87` | R-07 and R-11, each citing the entry that annotates this file | VERIFIED |
| The two divergences found on the tree | the published-census verdict read at `blueprint/tools/plan/tiers.csv:634` and the two corpus records read at `blueprint/plan/CASE.md:203` | R-12 and R-13, both recorded rather than corrected | VERIFIED |
| Severity, category and owner assigned | section 1's criterion applied to each row's own evidence, with the likelihood band grounded in what the tree shows rather than in a probability | the register of section 2, whose every row states its impact and likelihood where the band is not obvious | INFERRED |
| Placeholder, date, currency and secret scan | text searches of this file for the three placeholder strings SC-12 forbids, for a calendar-date pattern, for a currency amount or a rate, and for a credential value | no placeholder string, no calendar date, no currency amount, no percentage probability and no credential value | VERIFIED |
| Citation liveness, tags and figures | `python3 -B blueprint/tools/understand/check_docs.py` run with an absolute repository root, and its rows for this file read | this file's citations open to non-empty lines, every table row carries one of the three tags, and no figure of four digits or more is unbacked | VERIFIED |

## Assumptions

- The register's unit is the risk to this plan's delivery, to its evidence and to its acceptance, not a risk to VistA's operation. A clinical or operational risk of the running system is outside it, and the data-accuracy finding of R-05 is carried because it bounds what an acceptance may claim, not because this plan could treat it. — VERIFIED
- A severity band is assigned by section 1's criterion and never by a probability: no percentage, score, expected value or CVSS vector appears in this document, and a likelihood band is grounded in what the tree shows. — VERIFIED
- An owner is a type — Blitzy engineering, Blitzy commercial, customer, team or recording owner, VA programme — and never a person, because a name would date the row to one staffing and hide that the obligation belongs to a role. — VERIFIED
- Every mitigation names an artifact, a committed script or a command. A mitigation that could only name a good intention was written as an open question in section 4 instead. — VERIFIED
- This artifact is annotated by `DG-02` and `DG-04` (`blueprint/plan/DEGRADATION-LOG.md:160-171`, `:186-197`), which the ledger's row for it names at `blueprint/plan/STATUS.md:87`, and it carries `DG-01` and `DG-03` as R-06 and R-08. Naming the entry is what keeps the ledger, the log and this file in agreement. — VERIFIED
- The register describes the tree at HEAD. Every artifact a mitigation names is in the tree at HEAD and marked `COMPLETE` in the ledger — `04-current-to-future-gap-analysis.md`, `09-engineering-backlog.md`, `15-migration-strategy.md`, `16-master-test-strategy.md`, `19-defined-scope-of-delivery.md`, `22-customer-responsibilities.md`, `23-validation-and-acceptance-framework.md` and `24-pricing.md`, each on its own row (`blueprint/plan/STATUS.md:73-93`) — and where a row names one it cites that artifact rather than restating its content, so no row asserts the content of a file the tree lacks. — VERIFIED
- Whether the pinned Rust toolchain is present is a property of the host that runs the gates, not of the plan. It is present here (`blueprint/understand/01-application-inventory.md:416`), and the absence the briefing anticipated did not occur (`blueprint/plan/CASE.md:241`); the row for it is therefore a risk about a host that lacks one, not a degradation of this run. — VERIFIED
- No risk in this register is discharged by this run. The register records what a later run must act on, and the row-level restore steps live in `blueprint/plan/DEGRADATION-LOG.md` where an entry has one. — INFERRED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level `Packages/IFCAP/Routines/PRCHRPT.m:11` and `PRCHPAT.m:80` were written for. The field the variant screens on is present — file 442's field `48` `TYPE OF ORDER`, stored at node 23 piece 11 (`Packages/VA FileMan/Globals/DD.zwr:514968`) — and the index it selects is not. It is the question that holds Increment 1 at `NOT STARTED`, R-06 carries it, and `DG-01`'s restore step is its only route. — NOT VERIFIED
- Whether the customer's recording host can produce a delivery-order recording at all, which decides whether `DG-03` can be restored by the team or becomes a scope change. R-02 and R-08 carry it and `blueprint/plan/DEGRADATION-LOG.md:66` records it. — NOT VERIFIED
- Whether VA holds a remediation of the data-accuracy finding R-05 names, and which files it concerns. The report's content is not in this checkout, so the register states its character as the request states it and nothing about its subject matter. — NOT VERIFIED
- How much FileMan a Tier 2 port must reimplement rather than serve from M (CC-3), which decides whether the coexistence risk of R-16 is bounded by the six facilities artifact 01 names or is wider. — NOT VERIFIED
- Whether IFCAP's disposition under VA's iFAMS programme will retire the options this plan ports before their increments land. R-04 carries it, it blocks no artifact, and no artifact claims a VA-wide replacement. — NOT VERIFIED

The register's full list, OQ-01 to OQ-14, with the row each belongs to and the artifact that closes it, is section 4.

## 1 The criterion: severity, category and owner type, each stated once

Four vocabularies are fixed before any row is written, so a reader can move a row between bands by disagreeing with one definition rather than with seventeen judgements.

### 1.1 Impact

| Band | Criterion | Tag |
|---|---|---|
| high | The deliverable itself, the evidence that proves it, or an acceptance taken on it cannot be produced, or would be false if produced | VERIFIED |
| medium | The work can still be delivered, but a quantity a decision rests on — an estimate, a price, a sequence, a published figure — must be reworked, or a recorded risk is inherited by a port that has no control over it | VERIFIED |
| low | A document or a usage convention must be corrected, and no delivery, no evidence and no decision changes | VERIFIED |

### 1.2 Likelihood

The three bands are grounded in what the tree shows, never in a probability: a band is a statement about evidence, which is why this register can be audited row by row.

| Band | Criterion | Tag |
|---|---|---|
| high | The condition is present in the tree now, shown by a command, a CSV row or a committed document | VERIFIED |
| medium | The condition is not present, nothing in the tree rules it out, and what would show it is outside the tree — a customer host, an unbuilt increment, an unmade programme decision | VERIFIED |
| low | The condition is absent, and a committed check enforces its absence | VERIFIED |

### 1.3 The matrix

Severity is the matrix of the two bands, and nothing else.

| Impact | Likelihood high | Likelihood medium | Likelihood low | Tag |
|---|---|---|---|---|
| high | high | high | medium | VERIFIED |
| medium | medium | medium | low | VERIFIED |
| low | low | low | low | VERIFIED |

### 1.4 Categories

Six categories, and every row takes exactly one.

| Category | What it covers | Tag |
|---|---|---|
| technical | The code, the toolchain, the fixtures and the evidence harness | VERIFIED |
| data | What the store holds, and what a port is or is not allowed to conclude about it | VERIFIED |
| security | A finding in the migrated code, and the authority model a ported screen runs under | VERIFIED |
| customer | Something only the customer supplies: a recording, a host, a decision, an acceptance | VERIFIED |
| programme | A VA programme decision or directive that governs what may be changed, or whether the work is still wanted | VERIFIED |
| commercial | The inputs a price is computed from, and the quantities a price rests on | VERIFIED |

### 1.5 Owner types

An owner is a type, never a person. A row may name more than one type where the obligation is genuinely shared, and it never names an individual, a team name or a post holder.

| Owner type | What it holds | Tag |
|---|---|---|
| Blitzy engineering | The artifacts, scripts, crate changes and evidence the plan delivers | VERIFIED |
| Blitzy commercial | The two commercial inputs the price is computed from | VERIFIED |
| customer | A recording, a host, a named reviewer, a decision and the acceptance itself | VERIFIED |
| team or recording owner | The capture and corpus recordings, made on the team's own Docker host with `worldvista/vehu:202609` through the committed scripts | VERIFIED |
| VA programme | IFCAP's disposition, a data-accuracy finding, and a directive that governs what may be modified | VERIFIED |

### 1.6 How a row's tag is decided

- `VERIFIED` — a document or a command read here states the risk, and the severity follows from section 1.3 with a likelihood the tree shows.
- `INFERRED` — the risk is this register's judgement over verified facts, or the severity rests on an argued likelihood rather than an observed one.
- `NOT VERIFIED` — the row's own subject could not be measured on this tree, and the row says what is missing.

## 2 The register

The register is the two tables below together, R-01 to R-17. Both carry the same eight columns, and the ID is the join key a later artifact cites: `04-current-to-future-gap-analysis.md` and `09-engineering-backlog.md` join on a finding ID, `08-acceptance-criteria.md` joins on a criterion, and this file joins on the owner type and the open question. The severity cell prints the two bands it was computed from, so a reader can recompute it with section 1.3 without reading anything else.

### 2.1 The five risks the request names for this artifact

| ID | Risk, in one line | Category | Severity | Mitigation, with the artifact or command that implements it | Owner type | Open question | Tag |
|---|---|---|---|---|---|---|---|
| R-01 | Data migration is excluded, so no data-accuracy defect in the store is repaired by this work, and no acceptance may be read as a data-integrity claim | data | high — impact high, likelihood high | `19-defined-scope-of-delivery.md` (P5-01) names the exclusion and its consequence, `15-migration-strategy.md` (P4-07) states that data stays in FileMan globals and data migration is excluded, and `23-validation-and-acceptance-framework.md` (P5-05) ties acceptance to parity evidence alone; the port reads ZWR fixtures and converts no store (`blueprint/plan/CASE.md:137`). Residual: a data-accuracy finding such as `26-02023-176` is untouched by a language migration, and nothing here claims otherwise | Blitzy engineering; customer | OQ-01 | VERIFIED |
| R-02 | The customer's recording capacity falls short, so cases stay `NOT COMPARED` and a switch-over that depends on them is blocked | customer | high — impact high, likelihood medium | Recording is a named customer responsibility in `22-customer-responsibilities.md` (P5-04), run through the committed scripts `load_corpus.sh`, `record_corpus.sh` twice per case and `check_corpus.sh`; the rule that a case without a recording is never `PASS` is the crate's (`rust/ifcap-po-inquiry/tests/equivalence.rs:621-647`); `16-master-test-strategy.md` (P4-10) states who records captures. No shortfall is observed on this tree: the five captures and the corpus were produced exactly this way | team or recording owner; customer | OQ-06 | VERIFIED |
| R-03 | The line-3 VA directive notice is breached, so a modified routine taints every ported line taken from it | programme | medium — impact high, likelihood low | The notice text "should not be modified" appears on `8,084` routines read on line 3 and in `8,117` files holding the phrase on `8,122` lines (`blueprint/understand/data/notices.csv:3-4`), which supersedes the earlier figure of `5,860`. No file under `Packages/` is modified, ever, by this plan or by any later run that ports code, because ported code is written outside `Packages/`; the scope check `git diff --name-status 3c2d71573` lists only the permitted paths (`blueprint/plan/STATUS.md:44`) | Blitzy engineering | None: the rule is decidable from the tree, and no row leaves it open | VERIFIED |
| R-04 | VA's iFAMS programme retires IFCAP, so an increment lands for a customer that no longer wants it | programme | medium — impact high, likelihood low | The question is recorded here (OQ-02) and in `22-customer-responsibilities.md` (P5-04) as a customer decision; `13-implementation-sequencing.md` (P4-05) frames each increment to complete a coherent option, so a port stays independently valuable; `19-defined-scope-of-delivery.md` (P5-01) bounds the delivery, and no artifact claims a VA-wide replacement. No programme document is in the checkout, which is why the likelihood is low rather than absent | VA programme; customer | OQ-02 | INFERRED |
| R-05 | A data-accuracy finding is mistaken for something ported parity answers, so an acceptance is read as a data-integrity claim | data | high — impact high, likelihood high | The finding the request names as `26-02023-176` is carried by `19-defined-scope-of-delivery.md` (P5-01), `04-current-to-future-gap-analysis.md` (P3-04) and `23-validation-and-acceptance-framework.md` (P5-05) precisely so that no acceptance of this plan is read as a data-integrity claim; the port reproduces the original's transcript bytes and writes nothing (`rust/ifcap-po-inquiry/SPEC.md:1266`), so it neither repairs nor introduces data. A language migration changes how a display is produced, not what the store holds | VA programme | OQ-03 | NOT VERIFIED |

### 2.2 The further risks this plan's own evidence creates

| ID | Risk, in one line | Category | Severity | Mitigation, with the artifact or command that implements it | Owner type | Open question | Tag |
|---|---|---|---|---|---|---|---|
| R-06 | Increment 1 cannot be built, because the file-442 `APCD` cross-reference the variant selects is absent from `Packages/`; the field it screens on is present, file 442's field `48` `TYPE OF ORDER` stored at node 23 piece 11 (`Packages/VA FileMan/Globals/DD.zwr:514968`) | technical | high — impact high, likelihood high | `DG-01` records the gate, its five commands and its restore step (`blueprint/plan/DEGRADATION-LOG.md:137-158`); `08-acceptance-criteria.md` (P4-09) makes the increment's criterion the gate result rather than a parity verdict; `13-implementation-sequencing.md` (P4-05) keeps the increment first, so the restore lands first; the ledger row `INC-1` carries `NOT STARTED` with the ID. The gate is the request's own condition applied to the tree, not a schedule judgement | customer; Blitzy engineering | OQ-04 | VERIFIED |
| R-07 | Effort calibration rests on one measured data point, so a Tier 2 or Tier 3 estimate and the price built on it can be wrong by a wide margin | commercial | high — impact high, likelihood high | `blueprint/plan/10-effort-estimation.md:42` derives the per-line rate from the single measured record, every figure there is given as a low, base and high range, and the weakness is stated at `:58`; the tier assignment is auditable row by row from `blueprint/tools/plan/tiers.csv`; `24-pricing.md` (P5-06) prices the ranges in the formula's own units and states no single number; `DG-02`'s restore step adds the second point (`blueprint/plan/DEGRADATION-LOG.md:171`) | Blitzy engineering; Blitzy commercial | OQ-05 | VERIFIED |
| R-08 | No recording of OPTION `10270` exists, so every delivery case is `NOT COMPARED` and no byte-for-byte parity claim can be made for the increment | technical | high — impact high, likelihood high | `DG-03` records the absence and its restore step (`blueprint/plan/DEGRADATION-LOG.md:173-184`); the rule that a case without a recording is never `PASS` is applied unchanged (`rust/ifcap-po-inquiry/tests/equivalence.rs:621-647`); `16-master-test-strategy.md` (P4-10) states the handling; `08-acceptance-criteria.md` (P4-09) makes the increment's criterion the gate result, so nothing that would rest on a delivery transcript is claimed | team or recording owner | OQ-04: the definitions must land before the variant can be recorded | VERIFIED |
| R-09 | A host that runs the gates lacks the pinned toolchain, so SC-1, SC-10 and SC-11 are `NOT RUN` and the crate's baseline is unverified there | technical | medium — impact high, likelihood low | The pin is `1.99.1`, selected by `rust/ifcap-po-inquiry/rust-toolchain.toml`, and the gate commands are fixed (`cargo test --offline --locked --no-fail-fast -- --test-threads=1`, clippy, fmt, the documentation build); `blueprint/understand/01-application-inventory.md:416` records the presence check and `blueprint/plan/CASE.md:241` records that the anticipated absence did not occur; `blueprint/plan/CASE.md:250` names the final re-run's invocation. A host without the pin reports the criteria `NOT RUN`, never `PASS` | Blitzy engineering; customer | OQ-07 | VERIFIED |
| R-10 | The four security findings in migrated code ship unremediated, because the port reproduces the code they sit in | security | high — impact high, likelihood high | `04-current-to-future-gap-analysis.md` (P3-04) gives each of `SEC-06`, `SEC-11`, `SEC-12` and `SEC-13` a retain, modify, add or retire verdict naming the option whose port it gates, and `09-engineering-backlog.md` (P4-02) carries each as a story with its proving test, sequenced before the port it gates (`blueprint/understand/08-security-and-vulnerability-assessment.md:202`, whose join rule is at `:184`). No remediation is performed in this run, because the gate closed the increment | Blitzy engineering | OQ-08 | VERIFIED |
| R-11 | The YottaDB release behind the recordings cannot be named, so a release upgrade has no target and no parity claim can rest on the new release until the captures are re-recorded | technical | medium — impact medium, likelihood high | `DG-04` records the gap and its restore step (`blueprint/plan/DEGRADATION-LOG.md:186-197`); `blueprint/understand/01-application-inventory.md:399` carries the release as `NOT VERIFIED` with its reason at `:402`, and the image tag, digest and snapshot as the component's version evidence at `:392-395`; `22-customer-responsibilities.md` (P5-04) carries the upgrade as a customer-owned change with the re-record as the check that precedes any parity claim (`blueprint/understand/01-application-inventory.md:404`). No upgrade runs in this run | customer; team or recording owner | OQ-09 | VERIFIED |
| R-12 | The plan's published pre-closure census differs from the measured one, so a reader quoting the published figures prices work the measurement does not reproduce | technical | medium — impact medium, likelihood high | `blueprint/tools/plan/tiers.csv:634` records the published census as `DIFFERS`, and `blueprint/plan/10-effort-estimation.md:40` quotes both and tags the published figures `NOT VERIFIED`; the committed CSVs are the single source of every count (CC-4) and `24-pricing.md` (P5-06) reads them rather than restating a census; this register quotes `tiers.csv` and `work.csv` and no published figure | Blitzy engineering | OQ-10 | VERIFIED |
| R-13 | Two committed records disagree about whether a corpus recording is present, so an acceptance reviewer cannot tell which describes the current evidence | technical | medium — impact medium, likelihood high | `blueprint/plan/CASE.md:203` states both records, the standstill between them, and why they are records of different rounds; `16-master-test-strategy.md` (P4-10) owns the statement of which record is current, and `23-validation-and-acceptance-framework.md` (P5-05) makes the verdicts in `rust/ifcap-po-inquiry/REPORT.md:2146` the evidence an acceptance reads rather than a status line in a README | Blitzy engineering; team or recording owner | OQ-11 | VERIFIED |
| R-14 | The run's own record degrades — an artifact delivered without its ledger row, a log entry rewritten, or a required commit order the branch does not reproduce — so a later run resumes from a record that is not true | programme | medium — impact medium, likelihood high | CC-2 makes the commit, `blueprint/plan/STATUS.md` and `blueprint/plan/DEGRADATION-LOG.md` the audit of the work, with a row and its log entry committed in the same commit as the work; `blueprint/plan/STATUS.md:45` records that the branch's first eight commits are tooling and ledger commits rather than the eight Step 2 artifacts in order, and `:60` records the question that leaves, which the ledger's `Commit` column keeps recoverable meanwhile; the log is append-only, so a wrong entry is corrected by a later one rather than rewritten | Blitzy engineering | OQ-12 | VERIFIED |
| R-15 | Both commercial inputs are `UNSET`, so the decision-ready set carries formulas and no price, and a go/no-go cannot be taken on cost | commercial | medium — impact medium, likelihood high | `24-pricing.md` (P5-06) shows both formulas, the low, base and high table in effort and usage units, one line per option naming the unset input, and the draft-approval notice; this register states no rate, no amount and no term; the two inputs are set by Blitzy commercial, and no artifact invents one | Blitzy commercial | OQ-13 | VERIFIED |
| R-16 | Tier 2 and Tier 3 options need facilities the crate does not have — FileMan print and sort templates, date prompts, TaskMan queueing, List Manager, ScreenMan — so their ports are coexistence work in M and not Rust-only work | technical | high — impact high, likelihood medium | The Tier 2 evidence is in the source at `Packages/IFCAP/Routines/PRCPRDIN.m:8` and `Packages/IFCAP/Routines/PRCPREME.m:7`; `01-target-state-architecture.md` (P3-05) names the facilities later families need, `15-migration-strategy.md` (P4-07) states coexistence per option, `17-transformation-feasibility-assessment.md` (P2-08) assesses each tier and tags every Tier 2 and Tier 3 feasibility claim `NOT VERIFIED` (`blueprint/plan/17-transformation-feasibility-assessment.md:64`), and `blueprint/tools/plan/tiers.csv:621-624` counts `475` of the `619` options in those two tiers, so the estimate can be revisited as soon as a first one is ported | Blitzy engineering | OQ-14 | INFERRED |
| R-17 | The document gate is invoked with a relative root, so its citation check mis-resolves every full-path citation and reports failures that describe no document | technical | low — impact low, likelihood high | The checker takes an absolute repository root, and `blueprint/plan/CASE.md:250` names that invocation for the final re-run; `blueprint/plan/DEGRADATION-LOG.md:52` records the trap, the 58 false `FAIL` rows it produced once, and the restore of the committed report with `git checkout -- blueprint/tools/understand/check_docs-report.csv`; the report is a whole-tree output, so a partial tree's report is never committed in its place | Blitzy engineering | None: the invocation is fixed and recorded | VERIFIED |

### 2.3 What the register holds about its own completeness

Three properties make the register checkable rather than merely long. Every entry of `blueprint/plan/DEGRADATION-LOG.md` that annotates this artifact appears as a row, so the log, the ledger and this file agree: `DG-01` is R-06, `DG-02` is R-07, `DG-03` is R-08 and `DG-04` is R-11. Every row names either an artifact that owns its mitigation or a command a reader can run, and every artifact a mitigation names is present in the tree, so a row cites it rather than restating its content. And no severity is left to a reader's impression, because the cell prints the impact and likelihood bands it was computed from.

## 3 Assumptions the register holds

The register carries assumptions as well as risks, because half of what could go wrong here is a belief about the tree rather than an event. Each assumption below is stated once, with the check that would falsify it and the state of that check now. The case-level assumptions — the unit, the refusal of a probability, owner types, the `DG` annotations, the toolchain — are in the opening block above and are not repeated here.

| ID | Assumption | How it is checked, and its state now | Tag |
|---|---|---|---|
| A-01 | The export is one instance at station `500`, so no multi-tenant isolation risk is carried (CC-1) | the session context is a constant of four keys and a caller supplies none of it (`rust/ifcap-po-inquiry/src/inquiry.rs:117-122`) | VERIFIED |
| A-02 | The crate is read-only over its fixtures, so a ported option cannot write and no write-audit risk exists (CC-2) | the scope statement records that the inquiry reads a store and that the original's non-business writes are documented and not reproduced (`rust/ifcap-po-inquiry/SPEC.md:1266`) | VERIFIED |
| A-03 | A facility the crate does not have is served in M during coexistence, so Tier 2 and Tier 3 are coexistence risks rather than porting risks (CC-3) | the feasibility assessment states the rule and tags every Tier 2 and Tier 3 claim `NOT VERIFIED` until one is ported (`blueprint/plan/17-transformation-feasibility-assessment.md:64`) | VERIFIED |
| A-04 | An option enters the build only with a resolved entry point and an exercised branch, which bounds the technical risk of any increment (CC-5) | the classification counts the options with no classifiable closure as a class of their own (`blueprint/tools/plan/tiers.csv:621-624`), and `work.csv` places each of them in a package rather than leaving it unassigned (`blueprint/tools/plan/work.csv:639`) | VERIFIED |
| A-05 | The five captures and the corpus are current evidence, so the recording-capacity risk concerns new options and re-records rather than the evidence already committed | the corpus verdict line is unique in the report (`rust/ifcap-po-inquiry/REPORT.md:2146`); the two committed records that disagree about the corpus recording are R-13, and this assumption is held with that row in view | INFERRED |
| A-06 | The pinned toolchain and a C linker exist on whatever host runs the gates, so R-09 does not block this run | the presence check is recorded as `VERIFIED` (`blueprint/understand/01-application-inventory.md:416`) and the case states the anticipated absence did not occur (`blueprint/plan/CASE.md:241`) | VERIFIED |
| A-07 | The four findings in migrated code are the whole security surface the plan inherits, because the review read the four places that form the crate's trust boundary | the review names them as the four (`blueprint/understand/08-security-and-vulnerability-assessment.md:202`) and states what it did not assess at `:176-179` | VERIFIED |
| A-08 | A price is not needed for the plan to be decision-ready: the set carries formulas, quantities and the two unset inputs, and a reviewer can price them once supplied | `24-pricing.md` (P5-06) owns the formulas and R-15 records the residual risk; no artifact states a rate or an amount | INFERRED |

## 4 Open questions the register leaves

Each question below belongs to a row of section 2 and names the artifact that closes it. A question this plan cannot close itself names the party that can, because a question left without a route is a defect in the register rather than a finding.

| ID | Open question | Row | Where it is closed | Tag |
|---|---|---|---|---|
| OQ-01 | Whether the data-accuracy finding concerns any file the ported display reads | R-01 | `19-defined-scope-of-delivery.md` (P5-01) records the exclusion; the finding itself is VA programme's to settle | NOT VERIFIED |
| OQ-02 | Whether IFCAP's disposition under VA's iFAMS programme retires the options this plan ports | R-04 | `22-customer-responsibilities.md` (P5-04), as a named customer decision | NOT VERIFIED |
| OQ-03 | What the data-accuracy finding the request names actually holds, and which files it concerns | R-05 | nothing in this plan: the report's content is not in the checkout, so only the VA programme can answer it | NOT VERIFIED |
| OQ-04 | Whether the file-442 `APCD` cross-reference exists at the patch level the routine expects, the field the variant screens on being present at node 23 piece 11 (`Packages/VA FileMan/Globals/DD.zwr:514968`) | R-06, R-08 | `DG-01`'s restore step, then the increment's build (`blueprint/plan/DEGRADATION-LOG.md:158`) | NOT VERIFIED |
| OQ-05 | Whether a second calibration point will arrive, and with it the step from Tier 1 evidence to a Tier 2 or Tier 3 estimate | R-07 | `DG-02`'s restore step (`blueprint/plan/DEGRADATION-LOG.md:171`) | NOT VERIFIED |
| OQ-06 | Whether the customer's recording host can produce a delivery-order recording at all, which decides whether `DG-03` is restorable by the team or becomes a scope change | R-02 | `22-customer-responsibilities.md` (P5-04), then `DG-03`'s restore step (`blueprint/plan/DEGRADATION-LOG.md:184`) | NOT VERIFIED |
| OQ-07 | Which host runs the package-wide gates, and whether it carries the pinned toolchain and a C linker | R-09 | `23-validation-and-acceptance-framework.md` (P5-05), which states the evidence an acceptance requires | INFERRED |
| OQ-08 | Which of the four migrated-code findings must be remediated before the first ported display ships, and which are carried as recorded risks | R-10 | `04-current-to-future-gap-analysis.md` (P3-04) verdicts, then `09-engineering-backlog.md` (P4-02) stories | NOT VERIFIED |
| OQ-09 | Which YottaDB release the recordings were made on, and which release a later upgrade targets | R-11 | `DG-04`'s restore step (`blueprint/plan/DEGRADATION-LOG.md:197`) | NOT VERIFIED |
| OQ-10 | Whether the published pre-closure census is corrected in place or superseded by the measurement | R-12 | `blueprint/plan/10-effort-estimation.md:40` states the difference; `24-pricing.md` (P5-06) prices from `tiers.csv` meanwhile | INFERRED |
| OQ-11 | Which of the two committed corpus records describes the current evidence | R-13 | `16-master-test-strategy.md` (P4-10), as the artifact that states the verdict handling | NOT VERIFIED |
| OQ-12 | Whether the Step 2 commit order is repaired by a history rewrite or accepted from the ledger's `Commit` column | R-14 | the work's owner decides; `blueprint/plan/STATUS.md:60` records both routes | INFERRED |
| OQ-13 | When the two commercial inputs are set, and whether the ranges are priced on the base case or across the range | R-15 | `24-pricing.md` (P5-06) once Blitzy commercial supplies the inputs | NOT VERIFIED |
| OQ-14 | How much of FileMan a Tier 2 port must reimplement rather than serve from M | R-16 | `17-transformation-feasibility-assessment.md` (P2-08) once a first Tier 2 option is ported | NOT VERIFIED |

## 5 What the register does not cover

- **The four exclusions of the case are not risks to be mitigated.** Data migration, an infrastructure or hosting move, a new business capability or user interface, and a replacement of VistA functions by VA's iFAMS programme are decisions the request takes (`blueprint/plan/CASE.md:123-140`); R-01 and R-04 record what each costs the plan's claims and nothing in this register proposes to undo one.
- **No probability, score, expected value or CVSS vector.** A band, its criterion and the evidence behind it are what a row holds; a borrowed number would hide which judgement is measured and which is argued.
- **No currency amount, rate, discount or term.** The two commercial inputs are `UNSET` and R-15 carries the consequence; `24-pricing.md` (P5-06) owns the formulas.
- **No named person, team name or post holder.** An owner is a type, so a row cannot go stale when staffing changes.
- **No remediation, no recording run and no Docker command.** The security findings are remediated by the port that reaches them, and the recordings are the team's work on its own host.
- **No order of work.** The sequence belongs to `13-implementation-sequencing.md` (P4-05); a register that prescribed one would be a second, competing plan.

Nothing is missing from this artifact's inputs. The two CSVs whose figures it quotes are committed (`blueprint/understand/data/notices.csv`, `blueprint/tools/plan/tiers.csv`), the log and the ledger are present, and every sibling artifact it names as a mitigation either exists in the tree or is named as one the plan still owes — so no claim here rests on an absent input, and none is tagged `NOT VERIFIED` for that reason.

## 6 The five risks the request names, against the evidence the review requires

The review row for P2-10 is provable when every risk the request names appears as its own row with a severity, a mitigation and an owner type. Each line below is that row, read back from section 2.1 rather than restated.

| The risk the request names | Row | Severity | Mitigation, with the artifact or command that implements it | Owner type | Tag |
|---|---|---|---|---|---|
| Data migration is excluded: FileMan globals stay where they are, with no conversion to another database and no dual-write, so no acceptance may be read as a data-integrity claim | R-01 | high | `19-defined-scope-of-delivery.md` (P5-01), `15-migration-strategy.md` (P4-07), `23-validation-and-acceptance-framework.md` (P5-05); the port converts no store (`blueprint/plan/CASE.md:137`) | Blitzy engineering; customer | VERIFIED |
| The customer's recording capacity: captures and corpus recordings are the team's work on its own Docker host with `worldvista/vehu:202609` through the committed scripts, and a shortfall leaves cases `NOT COMPARED` | R-02 | high | `22-customer-responsibilities.md` (P5-04), the three committed recording scripts, and the rule that a case with no recording is never `PASS` (`rust/ifcap-po-inquiry/tests/equivalence.rs:621-647`) | team or recording owner; customer | VERIFIED |
| The line-3 directive notice on `8,084` routines, and the `8,117` files holding the phrase, which the earlier figure of `5,860` understated | R-03 | medium | no file under `Packages/` is modified, ever, because ported code is written outside it; the scope check `git diff --name-status 3c2d71573` proves it (`blueprint/plan/STATUS.md:44`); the census is owned by `blueprint/understand/data/notices.csv:3-4` | Blitzy engineering | VERIFIED |
| VA's iFAMS programme: IFCAP's disposition is unresolved, so an increment could be made obsolete by a programme decision | R-04 | medium | the question is recorded here and in `22-customer-responsibilities.md` (P5-04); `13-implementation-sequencing.md` (P4-05) keeps each port independently valuable; no artifact claims a VA-wide replacement | VA programme; customer | INFERRED |
| The data-accuracy finding the request names as `26-02023-176`, named so that nobody mistakes ported parity for data correctness | R-05 | high | carried by `19-defined-scope-of-delivery.md` (P5-01), `04-current-to-future-gap-analysis.md` (P3-04) and `23-validation-and-acceptance-framework.md` (P5-05); a language migration does not address it, and the port neither repairs nor introduces data (`rust/ifcap-po-inquiry/SPEC.md:1266`) | VA programme | NOT VERIFIED |

The register also carries, as section 2.2, the risks that make this plan's own numbers and evidence safe to rely on: the blocked increment (R-06), the one-point calibration (R-07), the absent delivery recording (R-08), the toolchain (R-09), the four security findings in migrated code (R-10), the unnameable engine release (R-11), the two divergences this tree shows (R-12, R-13), the run's own record (R-14), the unset commercial inputs (R-15), the coexistence machinery Tier 2 and Tier 3 need (R-16), and the document gate's invocation (R-17).

