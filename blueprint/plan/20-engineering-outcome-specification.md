# 20 Engineering outcome specification (P5-02)

This artifact is the outcome standard of case BC-01. It states four measurable limits — `LM-1` latency, `LM-2` resources, `LM-3` hostile input and `LM-4` compatibility — each with its unit, the procedure that produces its evidence, and the value it is decided against. It records the increment this run attempted as not measured rather than as met. And it states the rule under which every later ported option is judged by the same four limits, applied to its own display and its own world. It specifies an outcome, never staffing: who does the work, what it costs, when it lands and in what order are other artifacts' business, named in section 6.

## Purpose and scope

Six sections, each answering one question a buyer, a reviewer or a later run asks about the outcome rather than the plan. What each of the four limits is, with the runs and the statistic that decide it: section 1. What Increment 1 measures at, and why it measures nothing: section 2. What a later ported option is held to, and how a limit may be tightened: section 3. How many limits this artifact carries, and why it carries no more: section 4. What the three outcome measures that are not performance are, how each is observed and by whom: section 5. What this artifact deliberately does not specify: section 6.

Out of scope, stated so that no reader takes this file for something larger. It prices nothing (`24-pricing.md`, P5-06), estimates no effort (`10-effort-estimation.md`, P4-04), schedules nothing (`21-delivery-timeline.md`, P5-03, and `14-transformation-roadmap.md`, P4-06), sequences nothing (`13-implementation-sequencing.md`, P4-05) and organises no team (`09-engineering-backlog.md`, P4-02). It records no acceptance: the pass bars a reviewer applies are `08-acceptance-criteria.md`'s (P4-09), and the recorded decision is `23-validation-and-acceptance-framework.md`'s (P5-05). It measures no timing, percentile or size on this tree, because the function and the world those values would be taken on do not exist (section 2).

Three rules bind the whole file. A value is a threshold a reader applies without judgement, never a goal. Where a value cannot be measured on this tree it reads `NOT MEASURED`, with its reason, and no number stands in its place. And no limit may be met by normalising a transcript, editing a capture or supplying a caller's identity: every limit is applied to the bytes the port writes under the fixed session context `STUB_CONTEXT` [rust/ifcap-po-inquiry/src/inquiry.rs:117] and to nothing else.

## Sources read

Each row names the source, the line or cell it was read at, and what it supplied. Every path below was read in this checkout while this artifact was written.

| Source | Path and line | What it supplied | Tag |
|---|---|---|---|
| The session output bound | `rust/ifcap-po-inquiry/src/mumps.rs:544` | `SESSION_OUTPUT_LIMIT`, `1_048_576` bytes, the resource bound `LM-2` states | VERIFIED |
| The session model | `rust/ifcap-po-inquiry/src/mumps.rs:500-544` | the READ/WRITE rules and the CWE-400 rationale the bound's procedure rests on | VERIFIED |
| World A | `rust/ifcap-po-inquiry/SPEC.md:1303` | world A as the 13 fixtures of `rust/ifcap-po-inquiry/tests/fixtures/ifcap/`, `29,874` nodes, and world B as world A plus the corpus lines (derivation: the node count `rust/ifcap-po-inquiry/SPEC.md:1303` states) | VERIFIED |
| The store loader | `rust/ifcap-po-inquiry/src/store.rs:345` | `load_fixtures`, the only way a world is loaded, which is what makes world A's node count a checkable number | VERIFIED |
| The base comparison | `rust/ifcap-po-inquiry/src/inquiry.rs:156` | `inquire`, the function `LM-1`'s ratio and ratio base are both taken on | VERIFIED |
| The two allowed outcomes | `rust/ifcap-po-inquiry/src/inquiry.rs:46`, `rust/ifcap-po-inquiry/src/inquiry.rs:70` | `InquiryOutput`'s transcript and `InquiryError::CorruptStore`, the only results `LM-3` permits | VERIFIED |
| The fixed identity | `rust/ifcap-po-inquiry/src/inquiry.rs:117` | `STUB_CONTEXT`: `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` | VERIFIED |
| The port's own limit rule | `rust/ifcap-po-inquiry/SPEC.md:1525` | the session output limit as the port states it, and the four-limits status row at `rust/ifcap-po-inquiry/SPEC.md:4192` | VERIFIED |
| The increment's gate record | `rust/ifcap-po-inquiry/SPEC.md:4100` | the "Delivery order variant" section, and the absence it records | VERIFIED |
| The ledger | `blueprint/plan/STATUS.md:89`, `blueprint/plan/STATUS.md:102` | the `P5-02` row this artifact fills and the `INC-1` row section 2 reads | VERIFIED |
| The log: the closed gate | `blueprint/plan/DEGRADATION-LOG.md:137-158` | `DG-01`, whose restore step is the only route to a measured `LM-1` or `LM-3` | VERIFIED |
| The log: the absent recording | `blueprint/plan/DEGRADATION-LOG.md:173-184` | `DG-03`, which fixes every delivery case at `NOT COMPARED` | VERIFIED |
| The parity reference | `blueprint/plan/CASE.md:171-181`, `blueprint/plan/CASE.md:223-230` | what "byte for byte" means here, and the six invariants no limit may relax | VERIFIED |
| The same limits as pass bars | `blueprint/plan/08-acceptance-criteria.md:200-205` | the four limits as acceptance criteria, each `NOT RUN` on this tree | VERIFIED |
| The corpus manifest | `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` | one final class per case, from which section 5.1 derives parity coverage | VERIFIED |
| The class and verdict vocabulary | `rust/ifcap-po-inquiry/tests/equivalence.rs:639-644`, `rust/ifcap-po-inquiry/tests/equivalence.rs:621-624` | the four class labels `CP`, `IN`, `BOUNDARY`, `CR` and the five verdict labels | VERIFIED |
| The document checker | `blueprint/tools/understand/check_docs.py:61-88`, `blueprint/tools/understand/check_docs.py:243-245` | the seven checks section 5.2 measures, and the `32`-artifact and `2`-index totals they grade | VERIFIED |
| The capture readers | `rust/ifcap-po-inquiry/src/golden.rs:2676`, `rust/ifcap-po-inquiry/src/golden.rs:3302` | the reader that verifies a recording's `SHA256SUMS` and rejects a disagreement, which enforces section 5.3 | VERIFIED |
| The pinned toolchain | `rust/ifcap-po-inquiry/rust-toolchain.toml:2`, `rust/ifcap-po-inquiry/Cargo.toml:4`, `rust/ifcap-po-inquiry/Cargo.toml:20` | `channel`, `edition` and the empty `[dependencies]` table `LM-4` fixes | VERIFIED |

## How produced

Written once in this run from three kinds of evidence: the statements the request makes about the standard, the lines of the crate that fix what each limit measures, and the commands run here whose results each row states. The four limits are carried without paraphrase, so a row that states a limit is tagged for the statement, and its measured value is stated and tagged separately in section 2.

| Step | Method | Result | Tag |
|---|---|---|---|
| The limits carried, not invented | the four limits of the request's outcome standard read against the crate's own statements of what they measure | `LM-1` to `LM-4`, each with unit, procedure, statistic and value, and none added | VERIFIED |
| The bound read at its definition | `sed -n '544p' rust/ifcap-po-inquiry/src/mumps.rs` | `pub(crate) const SESSION_OUTPUT_LIMIT: usize = 1_048_576;` | VERIFIED |
| World A counted at its statement | `sed -n '1303p' rust/ifcap-po-inquiry/SPEC.md`, and `ls rust/ifcap-po-inquiry/tests/fixtures/ifcap/ \| wc -l` | the 13 fixtures of world A at `29,874` nodes (derivation: the `sed` output of the Command column, which states that count) | VERIFIED |
| Increment 1's state read from the ledger and the gate | `sed -n '102p' blueprint/plan/STATUS.md`, the five gate commands at `blueprint/plan/DEGRADATION-LOG.md:143-147`, and `sed -n '514968p' "Packages/VA FileMan/Globals/DD.zwr"` | `INC-1` reads `NOT STARTED`; the gate returns `0` for the file-442 `APCD` cross-reference and `0` for the index export, `5` data lines with `0` `APCD`, and `Packages/IFCAP/Routines/PRCHPAT.m` alone naming the index; the field the screen reads is defined in the dictionary, `^DD(442,48,0)` placing `TYPE OF ORDER` at node 23 piece 11 `Packages/VA FileMan/Globals/DD.zwr:514968`, so the file-442 `APCD` cross-reference alone is the definition absent from `Packages/` and the one the gate closes the increment on | VERIFIED |
| The function and the world shown absent | `grep -rn 'inquire_delivery' rust/ifcap-po-inquiry/src rust/ifcap-po-inquiry/tests`, and `ls -d rust/ifcap-po-inquiry/tests/golden/ifcap/delivery rust/ifcap-po-inquiry/tests/fixtures/ifcap-delivery` | no match for the function; "No such file or directory" for both paths, so `LM-1` and `LM-3` have no subject and world C does not exist | VERIFIED |
| Parity coverage derived from the manifest | `awk -F'\t' 'NR>1{c[$2]++} END{for(k in c) print k, c[k]}' rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` | `CP 200`, `IN 13`, `BOUNDARY 13`, `CR 5`, summing to the `231` case folders, and `200 + 13` in-scope cases against the verdict line at `rust/ifcap-po-inquiry/REPORT.md:2146` | VERIFIED |
| Documentation completeness read from the checker | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"`, with an absolute repository root | exit 0, checks 1 to 7 `PASS` and `0` `FAIL` rows, with the report regenerated beside the script from this tree | VERIFIED |
| The crate untouched, and the static halves of `LM-2` and `LM-4` | `git diff --name-status 3c2d71573 -- rust/ifcap-po-inquiry/src rust/ifcap-po-inquiry/tests`, then `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` and `cargo test --offline --locked --test corpus` | no path under the crate's source or tests, the crate's only changed file being the permitted gate record in `rust/ifcap-po-inquiry/SPEC.md`; `12` and `8` tests pass; `GC-01` to `GC-05` read `PASS` and the `MATCHED` line is printed; `REPORT.md` keeps its digest `50a06700…d8e4` | VERIFIED |
| The toolchain present | `rustc --version`, `cargo --version` | `rustc 1.99.1` and `cargo 1.99.1`, the pin at `rust/ifcap-po-inquiry/rust-toolchain.toml:2`, so `LM-4`'s static half is checkable here and its timed half is not blocked by a missing toolchain | VERIFIED |
| Prohibitions | searches of this file for the three placeholder strings, a calendar-date pattern, a currency symbol or code, and a credential value | no match for any of them, and no credential or secret value appears anywhere in it | VERIFIED |

## Assumptions

- The four limits are the request's own assumptions about the outcome rather than an inherited standard, because the repository states no latency, resource or compatibility bound for the port; `LM-4` is the only one the repository itself fixes, through its pins. — VERIFIED
- A limit is decided by the evidence its procedure names, so a limit with no recorded case is unreachable rather than passed: `LM-1` and `LM-3` need a delivery case and a recording, and neither exists on this tree. — VERIFIED
- `LM-5` is the requirement that these four limits appear in this artifact; it is not a fifth measurement, and section 4 states that reading once so that no reader counts five. — VERIFIED
- This artifact is annotated by `DG-00c`, `DG-01` and `DG-03`: by `DG-01` because the increment is `NOT STARTED` for the reason that entry records, so every value in section 2 follows from the state of the tree rather than from a judgement about effort, cost or time; by `DG-00c` because this artifact states `LM-4`'s test clause, which is the criterion a rollback would re-run, and that rule is declared and never exercised, cited as `blueprint/plan/DEGRADATION-LOG.md:124`; and by `DG-03`, the absent recording that keeps every delivery case `NOT COMPARED`, cited as `blueprint/plan/DEGRADATION-LOG.md:173`. — VERIFIED
- The full `209`-test run is this run's, measured on this tree and recorded at `blueprint/plan/STATUS.md:110` and `blueprint/plan/DEGRADATION-LOG.md:47` — exit `0`, `169` library, `20` `tests/bridge.rs`, `8` `tests/corpus.rs` and `12` `tests/equivalence.rs`, none failed — so `LM-4`'s test clause is evidenced by that measured run as well as by the `--test equivalence` and `--test corpus` targets behind the `12` and `8` counts above, and by the crate's source and tests being absent from the run's diff, and the total is `VERIFIED` rather than `INFERRED` where section 2 names it; the combined-tree re-run `SC-11` requires remains outstanding. — VERIFIED
- `Cargo.toml` is deliberately outside `LM-4`'s byte-identity clause: the request permits it to gain a test target if the increment builds, so immutability is claimed only for `Cargo.lock` and `rust-toolchain.toml`. — VERIFIED
- This file owns the definition of each limit and `08-acceptance-criteria.md` owns its pass bar and its state, so neither restates the other's part and a re-run of one corrects one place. — INFERRED

## Open questions

- Whether the file-442 `APCD` cross-reference exists at the patch level the variant's routines were written for; the field the screen reads is not in question, because the dictionary defines it, `^DD(442,48,0)` placing `TYPE OF ORDER` at node 23 piece 11 `Packages/VA FileMan/Globals/DD.zwr:514968`. Until that cross-reference is supplied under `Packages/`, `LM-1` and `LM-3` have no subject and `LM-2`'s output-size clause has nothing to measure; `DG-01`'s restore step is the route. — NOT VERIFIED
- Whether a recording of OPTION `10270` can be made at all on the customer's recording host, which decides whether the three delivery cases ever leave `NOT COMPARED` and so whether `LM-1`'s threshold is ever applied to a delivery case. It is `DG-03`'s question. — NOT VERIFIED
- Which host a later timed run is made on. `LM-1`'s ratio is a same-host comparison, so a ratio taken across two hosts would measure the hosts rather than the port, and no row here fixes the host for a later increment. — NOT VERIFIED

## 1 The four measurable limits

Each limit is stated once, in its own subsection, with its unit, the procedure that produces its evidence — the runs, the statistic and the base it compares against — and its value. The value is a threshold, and a limit is decided by the evidence its procedure names and by nothing else. The limits name worlds, so the three are fixed here once: world A is `store::load_fixtures` of the 13 fixtures under `rust/ifcap-po-inquiry/tests/fixtures/ifcap/`, `29,874` nodes [rust/ifcap-po-inquiry/SPEC.md:1303]; world B is world A plus the corpus data lines; and world C is world A plus the delivery fixture the increment would add, which does not exist on this tree (section 2). Derivation: the `29,874` is the count `rust/ifcap-po-inquiry/SPEC.md:1303` states for world A, not a recount.

### 1.1 `LM-1` — latency

| Element | Statement | Tag |
|---|---|---|
| Unit | seconds | VERIFIED |
| Procedure | world C is loaded once; then 20 consecutive in-process runs are made per delivery case, so the runs share one loaded world and no run pays the load twice | VERIFIED |
| Statistic | the 95th percentile of a case's 20 runs, per case; and the median of `DO-01`'s 20 runs, used as the numerator of the ratio below | VERIFIED |
| Value | the 95th percentile is at most one second per case, and `DO-01`'s median is at most 5 times the median of 20 runs of `inquire` on the `GC-01` input | VERIFIED |
| Base comparison | the median of 20 runs of `inquire` [rust/ifcap-po-inquiry/src/inquiry.rs:156] on the `GC-01` input, on the same host and in the same build, so the ratio compares the two displays and not two machines | VERIFIED |
| Measured value | `NOT MEASURED`: no `inquire_delivery` and no world C exist, so there is neither a case to run nor a world to load | VERIFIED |

### 1.2 `LM-2` — resources

| Element | Statement | Tag |
|---|---|---|
| Unit | bytes for the output bound; a count of forbidden calls; a count of nodes | VERIFIED |
| Procedure | a session's transcript length is read against the session output bound; every line added to `src/inquiry.rs` is searched for `std::fs`, `std::net` and `std::process`; and world A's node count is taken after world C loads, to be compared with the count before it | VERIFIED |
| Statistic | the transcript length is the maximum over the case's sessions; the call search is exhaustive over the lines added, not sampled; the node count is an exact count on both sides | VERIFIED |
| Value | at most `1,048,576` bytes [rust/ifcap-po-inquiry/src/mumps.rs:544]; zero such calls in added lines; world A's count unchanged at `29,874` [rust/ifcap-po-inquiry/SPEC.md:1303] (derivation: the `SESSION_OUTPUT_LIMIT` constant at `rust/ifcap-po-inquiry/src/mumps.rs:544` and that world A count) | VERIFIED |
| Measured value | the output-size clause is `NOT MEASURED`; the call search is vacuous rather than passing, because no line was added to `src/inquiry.rs`; the node count is unchanged because world C does not exist to load | VERIFIED |

The bound is the port's own addition, not the original's: the original repeats `G EN30` for as long as orders are entered, so the limit follows CWE-400 and is recorded as a conflict rather than as a branch of the original [rust/ifcap-po-inquiry/SPEC.md:1525]. A session under the bound writes exactly the bytes it would without it, which is why `LM-2` can be stated without touching the parity invariants.

### 1.3 `LM-3` — hostile input

| Element | Statement | Tag |
|---|---|---|
| Unit | seconds, and an outcome drawn from two values | VERIFIED |
| Procedure | `10,000` inputs are passed to `inquire_delivery`; one of them is a single input of `1,048,576` bytes; and the set includes inputs containing `^`, NUL, other control characters and a four-byte UTF-8 character (derivation: LM-3's procedure, which sets the run count at that number) | VERIFIED |
| Statistic | every input's outcome and its elapsed seconds: the outcome is `Ok` or `Err(CorruptStore)` for each, no input panics, and each finishes within 5 seconds | VERIFIED |
| Value | `Ok` or `Err(InquiryError::CorruptStore(<node>))` [rust/ifcap-po-inquiry/src/inquiry.rs:70] for all `10,000` inputs, no panic, each within 5 seconds (derivation: the run count LM-3's procedure sets) | VERIFIED |
| Measured value | `NOT MEASURED`: the function does not exist, so there is no input to feed it | VERIFIED |

`LM-3` admits two outcomes and no third: the port has no error other than `CorruptStore` on an exercised path, so a panic or any other `Err` variant is a failure of the limit rather than a permitted result.

### 1.4 `LM-4` — compatibility

| Element | Statement | Tag |
|---|---|---|
| Unit | versions; byte identity of two files; a compile of the existing tests | VERIFIED |
| Procedure | read `channel` [rust/ifcap-po-inquiry/rust-toolchain.toml:2], `edition` [rust/ifcap-po-inquiry/Cargo.toml:4] and the `[dependencies]` table [rust/ifcap-po-inquiry/Cargo.toml:20]; diff `Cargo.lock` and `rust-toolchain.toml` against the base commit; and compile every existing test unedited | VERIFIED |
| Statistic | exact string equality for the versions, an empty diff for the two files, and a compile of the whole existing suite with no test renamed or edited | VERIFIED |
| Value | Rust `1.99.1`, edition `2024`, an empty `[dependencies]` table; `Cargo.lock` and `rust-toolchain.toml` byte-identical; the public interface change additive, with the existing tests compiling unedited (derivation: the pins at `rust/ifcap-po-inquiry/Cargo.toml:4`-`5`) | VERIFIED |
| Measured value | the static halves hold on this tree: the versions are the pins, `git diff --name-status 3c2d71573 -- rust/ifcap-po-inquiry/Cargo.lock rust/ifcap-po-inquiry/rust-toolchain.toml` is empty, and the `209`-test suite passed on this tree — `169` library, `20` `tests/bridge.rs`, `8` `tests/corpus.rs`, `12` `tests/equivalence.rs`, exit `0`, recorded at `blueprint/plan/STATUS.md:110` and `blueprint/plan/DEGRADATION-LOG.md:47` — so the compile clause is evidenced by a measured run rather than tagged `INFERRED` in section 2; the additive clause is vacuous, because nothing was added | VERIFIED |

### 1.5 The four limits in one table

| ID | Limit | Unit | Procedure, runs and statistic | Value | Tag |
|---|---|---|---|---|---|
| `LM-1` | Latency | seconds | world C loaded once, 20 runs per delivery case; 95th percentile per case, and the median of `DO-01`'s 20 runs against the median of 20 `GC-01` runs of `inquire` | at most one second per case at the 95th percentile, and `DO-01` at most 5 times the base median | VERIFIED |
| `LM-2` | Resources | bytes, calls, nodes | transcript length per session; every line added to `src/inquiry.rs` searched; world A's node count before and after world C loads | at most `1,048,576` bytes, zero forbidden calls, node count unchanged at `29,874` (derivation: the `SESSION_OUTPUT_LIMIT` value at `rust/ifcap-po-inquiry/src/mumps.rs:544` and the world A count at `rust/ifcap-po-inquiry/SPEC.md:1303`) | VERIFIED |
| `LM-3` | Hostile input | seconds and outcome | `10,000` inputs, one of `1,048,576` bytes, plus `^`, NUL, control characters and a four-byte character; every outcome and elapsed time | `Ok` or `Err(CorruptStore)` for each, no panic, each within 5 seconds (derivation: LM-3's procedure, whose run count and input size its own row states) | VERIFIED |
| `LM-4` | Compatibility | versions, byte identity, compile | read the three pins; diff `Cargo.lock` and `rust-toolchain.toml`; compile the existing tests unedited | Rust `1.99.1`, edition `2024`, empty `[dependencies]`, both files byte-identical, additive interface change (derivation: the pins at `rust/ifcap-po-inquiry/Cargo.toml:4`-`5` and the empty diff of the two files) | VERIFIED |

## 2 Increment 1's values, recorded as not measured

The increment is OPTION `10270` `PRCH DISPLAY DELIVERY ORDER`, type `R`, with `S PRCHDELV=1` and `EN3^PRCHRPT` [Packages/Kernel/Globals/19+OPTION.zwr:81148-81153]. With `PRCHDELV` set, the entry routine screens on `$P($G(^(23)),U,11)="D"` [Packages/IFCAP/Routines/PRCHRPT.m:11] and the lookup selects the `APCD` cross-reference in place of `C` [Packages/IFCAP/Routines/PRCHPAT.m:80]. The field that screen reads is defined in the dictionary, `^DD(442,48,0)` placing `TYPE OF ORDER` at node 23 piece 11 `Packages/VA FileMan/Globals/DD.zwr:514968`; the file-442 `APCD` cross-reference the lookup selects is absent from `Packages/`, and that absence alone closes the gate the request sets: the run records it, delivers the plan and writes no Increment 1 code [rust/ifcap-po-inquiry/SPEC.md:4100]. There is therefore no `inquire_delivery` to time or to feed hostile input, and no world C to load, which is why every value below reads `NOT MEASURED` and none is projected.

| Limit | Numeric half | Static half on this tree | Why it cannot be measured | Tag |
|---|---|---|---|---|
| `LM-1` | `NOT MEASURED` | none: the ratio has no numerator without a delivery case and no loaded world to run it on | `grep -rn 'inquire_delivery' rust/ifcap-po-inquiry/src rust/ifcap-po-inquiry/tests` matches nothing, and `tests/golden/ifcap/delivery` and `tests/fixtures/ifcap-delivery` are both absent | VERIFIED |
| `LM-2` | the output-size clause is `NOT MEASURED` | the forbidden-call search is vacuous, because `git diff --name-status 3c2d71573` adds no line to `src/inquiry.rs`; world A's node count is unchanged, because no world C exists to load | the session whose transcript would be measured is the one the increment would add | VERIFIED |
| `LM-3` | `NOT MEASURED` | none: there is no function to call and no world to call it against | the four input classes `LM-3` names are fed to a function that does not exist | VERIFIED |
| `LM-4` | the `209`-test compile is `VERIFIED` by the measured run on this tree — `169` library, `20` `tests/bridge.rs`, `8` `tests/corpus.rs`, `12` `tests/equivalence.rs`, exit `0`, recorded at `blueprint/plan/STATUS.md:110` and `blueprint/plan/DEGRADATION-LOG.md:47` — which the four Project Guides under `blitzy/documentation/` also state and the baseline table of `blueprint/plan/DEGRADATION-LOG.md` records | the versions are the pins, and both byte-identity files are outside the run's diff; the `12` equivalence tests and `8` corpus tests pass here with `GC-01` to `GC-05` `PASS` and the `MATCHED` line printed [rust/ifcap-po-inquiry/REPORT.md:2146] | the additive-interface clause is vacuous: nothing was added, so nothing was added to the interface | VERIFIED |

Two statements complete the record and neither is a pass. Nothing in this run was reverted to reach this state: the crate's source and tests stand byte-identical to their baseline, and the only crate file the run changes is the specification's gate record, which adds a section and alters none [rust/ifcap-po-inquiry/SPEC.md:4100] — the state `DG-00c`'s rollback rule would have restored, reached without a revert. And `08-acceptance-criteria.md:200-205` carries the same four limits as acceptance criteria, each `NOT RUN`, with `blueprint/plan/STATUS.md:102` holding the increment's own row; this artifact states why, and those two state what a reviewer applies.

What turns these four rows into values is a restore, not a re-estimate. `DG-01`'s restore step supplies the one definition the tree lacks — the file-442 `APCD` cross-reference, the node-23 piece-11 field the screen reads being present as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968` — and re-runs the gate, after which the increment is built in the request's order; `DG-03`'s restore step records the variant on the team's recording host, without which every delivery case would read `NOT COMPARED` rather than `MATCH`. A later run that measures `LM-1` or `LM-3` before those two steps have been executed is measuring something other than this increment.

## 3 The outcome standard for every later ported option

Every later ported option is judged by the four limits of section 1, applied to its own display and its own world. Four parts of the standard carry over unchanged, and saying so once is what keeps a later increment from inventing a softer measure of its own.

1. **The same four limits.** The option is measured for latency, resources, hostile input and compatibility, all four, and a limit is not waived because the option is small or because a facility it needs is not yet ported.
2. **The same units, run counts and statistics.** Seconds with 20 consecutive in-process runs and a 95th percentile per case; bytes with an exact maximum; an exhaustive search for forbidden calls; an exact node count; `10,000` inputs with an outcome and an elapsed time each; and exact version strings with an empty diff for the pins. Derivation: LM-3's procedure, which fixes that run count.
3. **The same base comparison.** The base is fixed at the median of 20 runs of `inquire` on the `GC-01` input, on the same host and in the same build, so a later option's ratio is comparable with this one's and a change of base is a change of standard rather than a convenience.
4. **Tightening stated, never silent.** A later increment may tighten a limit — a lower percentile bound, a smaller ratio, a shorter timeout — only by stating the new value and the reason for it in the artifact that applies it. A tightened limit is never introduced by measuring against it and not mentioning the change, and no limit is ever loosened here or there: a loosened limit is a different standard and belongs in its own artifact with its own evidence.

| Element | What carries to every later option unchanged | What is the option's own | Tag |
|---|---|---|---|
| The display | the session model, the fixed context and the transcript the port writes [rust/ifcap-po-inquiry/src/inquiry.rs:117] | the option's own prompt sequence and output bytes | INFERRED |
| The world | the loader, and world A as the base every world is built from | the fixture data the option's display reads | INFERRED |
| The durations | the run counts, the statistics and the base comparison of section 1 | the measured seconds, which are the option's own result | INFERRED |
| The verdict vocabulary | `PASS`, `MATCH`, `MISMATCH`, `BOUNDARY`, `QUARANTINED` and `NOT COMPARED`, with a case without a recording never a pass [rust/ifcap-po-inquiry/tests/equivalence.rs:91] [rust/ifcap-po-inquiry/tests/equivalence.rs:621-624] [rust/ifcap-po-inquiry/tests/equivalence.rs:629-634] | the option's cases and their classes | VERIFIED |

One constraint closes the rule. No limit is met by normalising a transcript, editing a capture, retrying a recording until it agrees or supplying a caller's identity, because each of those would meet the threshold while destroying what the threshold measures. The six invariants of the case record bind the limits the same way they bind every criterion [blueprint/plan/CASE.md:223-230].

## 4 Four limits, and no fifth

This artifact carries exactly four limits. Any further limit — throughput, memory high-water mark, startup cost, a bound on the number of store reads — would be a new commitment, and a commitment of that kind needs its own procedure, its own evidence and its own acceptance criterion before it can be stated as a limit. It is not added here, and a later artifact that needs a fifth states it as a new commitment rather than as a detail of this set.

`LM-5` is not a fifth measurement. The request's numbering uses `LM-5` for the requirement that these four limits appear in this artifact and be carried to every later option, which sections 1 and 3 satisfy; the four limits themselves are `LM-1` to `LM-4`, and a reader who counts five should read `LM-5` as this file's own obligation rather than as a threshold.

## 5 Outcome measures that are not performance

Three measures complete the standard, and none of them is a timing. Each is stated with its definition, its derivation on this tree, how it is observed, and who observes it, because a measure with no named observer is a hope rather than a measure.

| Measure | Definition | Derivation on this tree | Observed by | Tag |
|---|---|---|---|---|
| Parity coverage | the proportion of an option's exercised input classes that carry at least one recorded case, and the count of its named cases that carry one | the corpus manifest carries `231` rows whose class cells group as `CP 200`, `IN 13`, `BOUNDARY 13` and `CR 5`, which are the four labels the harness defines [rust/ifcap-po-inquiry/tests/equivalence.rs:639-644], so all four classes hold at least one case: 4 of 4 for OPTION `1901`; the in-scope cases are `200 + 13`, and the verdict line counts `213` of them `MATCHED` [rust/ifcap-po-inquiry/REPORT.md:2146]; the `13` `BOUNDARY` cases sit outside equivalence by their class, whose `BOUNDARY` verdict is their expected outcome, and the `5` `CR` cases are compared and reported, all five of them `MATCH` [rust/ifcap-po-inquiry/REPORT.md:2144], so they sit outside the `MATCHED` line's in-scope denominator of the `CP` and `IN` cases alone [rust/ifcap-po-inquiry/tests/equivalence.rs:843-853] rather than outside equivalence | a reviewer repeats the grouping command over `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` and reads the verdict line; the harness writes that line and nothing else writes the report | VERIFIED |
| Documentation completeness | the proportion of the document checker's seven checks that pass over the `32` artifacts and the `2` indexes [blueprint/tools/understand/check_docs.py:243-245] | 7 of 7 checks pass here with `0` `FAIL` rows, as the report regenerated beside the checker from this tree records | the checker's own run, re-run by a reviewer and by the batch integration step as its document gate; no document grades itself | VERIFIED |
| Reproducibility | two-run identity of a recording: a case is reproducible when two independent recording runs produce byte-identical transcripts, and a case whose digest listing disagrees is rejected rather than compared | the reader verifies a recording's `SHA256SUMS` and refuses a disagreement [rust/ifcap-po-inquiry/src/golden.rs:2676, rust/ifcap-po-inquiry/src/golden.rs:3302], which is the mechanism that makes the measure enforceable rather than advisory | the team on its recording host, with the corpus recording scripts, because this run runs no Docker command and no recording script; a reviewer reads the result in the report's verdicts | VERIFIED |

The table states each measure once; the three subsections below state its rule, how it is observed, and what Increment 1 records for it.

### 5.1 Parity coverage

The rule for a later ported option is the same as the measure above it: every exercised input class of the option carries at least one recorded case, and the classes are the four the harness defines, so a class with no case is a visible hole rather than a silence. It is computed from the corpus manifest and from nothing else, so the same listing a reviewer reads is the one the measure rests on. Increment 1's coverage is zero: the manifest holds no delivery case, and `DG-03` is why, so no class of the variant is covered and none of its three designed cases has a recording to be compared against.

### 5.2 Documentation completeness

The document checker is the single grader of the document set, so this measure has one implementation rather than a reviewer's impression of completeness. It is observed by running the checker at the repository root, and by reading the report it writes beside itself: the checker normalises its root, so `python3 -B blueprint/tools/understand/check_docs.py "$PWD"`, the same command with `.` and the same command with a relative path all resolve to the same root and reproduce the same report byte for byte, which is what makes full-path citations checkable however the invocation names the root. On this tree all seven checks pass with no `FAIL` row, and the report is the record rather than a summary of one. A reviewer repeats the run, and the batch integration step runs the same checker as its document gate, so a document that regresses moves the measure without anyone having to notice it by reading.

### 5.3 Reproducibility

A recording is reproducible when two independent runs of the same case produce byte-identical transcripts, and the measure is enforced rather than observed by eye: the reader verifies the recording's digest listing and refuses a case whose runs disagree, so an unreproducible recording is rejected rather than compared. It is observed by the team on its recording host, using the corpus recording scripts that run each case twice, because this run executes no Docker command and no recording script. Increment 1 has none: a variant with no recording has no pair of runs, which is the third thing `DG-03` removes.

## 6 What this artifact does not specify

The outcome is one artifact's subject and the work is another's. Each question below is named with the artifact that owns it, so that a reader looking for a price, a date or a sequence does not read the absence here as an omission. Every row is tagged `INFERRED` because the ownership it states is read from the plan's own artifact list rather than measured in the tree.

| Question | Where it is answered | Tag |
|---|---|---|
| Who does the work, in what stories and epics | `blueprint/plan/09-engineering-backlog.md` (P4-02) | INFERRED |
| How much effort each package takes, and in what range | `blueprint/plan/10-effort-estimation.md` (P4-04) | INFERRED |
| In what order the work is done, and what the critical path is | `blueprint/plan/13-implementation-sequencing.md` (P4-05) | INFERRED |
| When each phase lands, as a duration from start | `blueprint/plan/14-transformation-roadmap.md` (P4-06) and `blueprint/plan/21-delivery-timeline.md` (P5-03) | INFERRED |
| What the work costs, and which commercial inputs are unset | `blueprint/plan/24-pricing.md` (P5-06) | INFERRED |
| What a reviewer accepts the work against, criterion by criterion | `blueprint/plan/08-acceptance-criteria.md` (P4-09) | INFERRED |
| How acceptance is decided, recorded and remediated | `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05) | INFERRED |
| What the customer supplies, including the recording host | `blueprint/plan/22-customer-responsibilities.md` (P5-04) | INFERRED |

Two artifacts read these limits and take from this file rather than restating it: the acceptance criteria carry each limit as a pass bar with its state [blueprint/plan/08-acceptance-criteria.md:200-205], and the validation and acceptance framework makes the same limits the evidence a recorded decision rests on. Where the crate's own specification speaks of a limit it states the one the crate enforces, the session output bound [rust/ifcap-po-inquiry/src/mumps.rs:544], and reports the four limits' status in a single row [rust/ifcap-po-inquiry/SPEC.md:4192]; this artifact is where their definitions live, so a change to a unit, a run count or a statistic is made here once and read everywhere else.
