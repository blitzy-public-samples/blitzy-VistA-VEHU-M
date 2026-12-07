# 16 Master test strategy (P4-10)

This artifact states how the migration's evidence is produced, graded and reported: once, for the whole programme, and not again inside each ported option. It fixes four validation layers, and for each one the condition that admits a run, the method the run follows, the evidence that survives it and the failure that disqualifies it. It then states who records the captures the parity layer consumes, what each verdict means and which verdicts fail a run, what the crate's suite does on this tree today, the exceptions the team reports rather than patches, and what none of it claims.

It is a strategy, not a result. The verdict vocabulary it uses is the crate's own [rust/ifcap-po-inquiry/tests/equivalence.rs:621-647]; the report it feeds is written by one function [rust/ifcap-po-inquiry/tests/equivalence.rs:1937]; the four performance limits are `blueprint/plan/20-engineering-outcome-specification.md`'s, stated there and carried here unchanged [blueprint/plan/20-engineering-outcome-specification.md:125]; and the security findings it turns into tests are `blueprint/understand/08-security-and-vulnerability-assessment.md`'s, joined by their identifiers [blueprint/understand/08-security-and-vulnerability-assessment.md:182]. This document redefines none of them, and it accepts nothing: acceptance is the recorded deliberate act of `blueprint/plan/23-validation-and-acceptance-framework.md` (P5-05).

## Purpose and scope

What this artifact decides, and for whom. A run of any layer is admitted, performed, evidenced and failed on the terms of exactly one section here, so no artifact invents a fifth layer and no two artifacts grade the same case differently.

- **The four layers are the whole population.** Functional parity (section 2.1), integration (2.2), performance (2.3) and security (2.4). A check that belongs to none of the four is not a validation of this work, whatever else it proves.
- **The unit of parity evidence is one case**, and a case is a recorded capture or corpus folder plus the verdict one run gives it. The verdicts are the crate's five, and the precedence between them is stated once in section 4.
- **The recording is the team's work on its own Docker host**, never this run's and never a test's (section 3). A case with no usable recording is `NOT COMPARED`, which is a reported state and not a pass.
- **Outside this artifact, by the plan's own division.** The requirement set is `blueprint/plan/05-functional-requirements.md`'s (P3-02); which behaviour must be preserved, changed or retired is `blueprint/plan/06-functional-parity-matrix.md`'s (P3-11), which quotes the same verdict vocabulary at [blueprint/plan/06-functional-parity-matrix.md:84] and decides dispositions rather than tests; the work packages and their order are `blueprint/plan/11-work-breakdown-structure.md` and `blueprint/plan/13-implementation-sequencing.md`; sign-off is P5-05's; and no row here states a price, a schedule or an acceptance.

## Sources read

Each source below was opened in this checkout while this artifact was written, at the line or row named.

| Source | Path | What it supplied | Tag |
|---|---|---|---|
| The verdict vocabulary and its reasons | `rust/ifcap-po-inquiry/tests/equivalence.rs` | `NOT_COMPARED` at `rust/ifcap-po-inquiry/tests/equivalence.rs:93`, the four corpus verdicts at `:621-624`, the three `NOT COMPARED` reasons at `:629-634`, the class labels `CP`, `IN`, `BOUNDARY` and `CR` at `:639-644`, `VERDICT_COLUMNS` at `:647`, the report builder at `:1475`, the run-failure order at `:1531` and the single writer of `REPORT.md` at `:1937` | VERIFIED |
| The capture front door | `rust/ifcap-po-inquiry/src/golden.rs` | `EXIT_INPUT` at `rust/ifcap-po-inquiry/src/golden.rs:89`, `validate_context` at `:516`, `readiness` at `:1217`, `load_case` at `:1348`, `load_corpus_case` at `:2161`, `load_corpus_run` at `:2676` and `sha256_hex` at `:3302` | VERIFIED |
| The session output bound | `rust/ifcap-po-inquiry/src/mumps.rs:544` | `SESSION_OUTPUT_LIMIT`, `1_048_576` bytes, the bound `LM-2` states | VERIFIED |
| The port's interface | `rust/ifcap-po-inquiry/src/inquiry.rs` | `InquiryOutput`'s transcript and returned value at `rust/ifcap-po-inquiry/src/inquiry.rs:46`, `STUB_CONTEXT` at `:117` and `inquire`'s immutable store at `:156` | VERIFIED |
| The capture conventions | `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md` | Part A at `rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:18`, the seven files at `:20`, the eight `meta.txt` keys at `:78`, readiness and the GC verdicts at `:143`, readers and integrity at `:192`, Part C at `:386`, the team's order at `:497`, the three scripts at `:514`, the paging detector at `:566` and the corpus verdicts at `:576` | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | the image digest at `rust/ifcap-po-inquiry/SPEC.md:13`, the scope statement at `:1266`, the parity corpus at `:1281`, world A's node count at `:1303`, the open items at `:1538` with `O-12` at `:1553` and `O-17` at `:1558`, source-unchanged verification at `:1604`, the read-only searches at `:1716`, the run evidence at `:2018`, the `S1` audit at `:2625`, the acceptance record at `:4084` and the delivery-order gate record at `:4100` | VERIFIED |
| The recorded verdicts | `rust/ifcap-po-inquiry/REPORT.md` | the five `- Verdict: PASS` blocks from `rust/ifcap-po-inquiry/REPORT.md:2083` and the `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` line at `:2146` | VERIFIED |
| The offline gate and the bridge tests | `rust/ifcap-po-inquiry/tests/corpus.rs`, `rust/ifcap-po-inquiry/tests/bridge.rs` | the gate's class check at `rust/ifcap-po-inquiry/tests/corpus.rs:960`, generator determinism at `:2231`, `corpus_gen --check` at `:2318` and world B's isolation at `:2412`; the served-bytes check at `rust/ifcap-po-inquiry/tests/bridge.rs:1734` and the five real captures end to end at `:1779` | VERIFIED |
| The security findings | `blueprint/understand/08-security-and-vulnerability-assessment.md` | the finding set at `blueprint/understand/08-security-and-vulnerability-assessment.md:91`, `SEC-06` at `:122`, `SEC-11` at `:142`, what was not assessed at `:171` and the register the plan consumes at `:182` | VERIFIED |
| The backlog's use of the finding IDs | `blueprint/plan/09-engineering-backlog.md` | the story form at `blueprint/plan/09-engineering-backlog.md:91` and the four migrated-code findings at `:228-231` | VERIFIED |
| The four limits | `blueprint/plan/20-engineering-outcome-specification.md` | `LM-1` at `blueprint/plan/20-engineering-outcome-specification.md:76` and the four limits in one table at `:125` | VERIFIED |
| The recording obligation | `blueprint/plan/22-customer-responsibilities.md` | `P-07` recording capacity at `blueprint/plan/22-customer-responsibilities.md:87` | VERIFIED |
| The recorded gaps | `blueprint/plan/DEGRADATION-LOG.md` | `DG-01` at `blueprint/plan/DEGRADATION-LOG.md:137`, the closed delivery-order gate, and `DG-03` at `:173`, no recording of OPTION `10270` | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | the parity reference at `blueprint/plan/CASE.md:171-181`, the verdict table at `:195-202`, and the toolchain that was expected absent and was present at `:241` | VERIFIED |

## How produced

Every command below ran in this checkout from `rust/ifcap-po-inquiry/` unless its row says otherwise, with `RUSTUP_AUTO_INSTALL=0` set, and each row states the command's own result. The pinned toolchain is present on this host — `rustc 1.99.1` and `cargo 1.99.1` under the pin at `rust/ifcap-po-inquiry/rust-toolchain.toml:2` — which is why the counts below are measured here and tagged `VERIFIED` rather than quoted from another artifact's run as `INFERRED`; the anticipated toolchain absence did not occur, and `blueprint/plan/CASE.md:241` records the same fact from the case's side.

| Step | Method | Result | Tag |
|---|---|---|---|
| The whole suite, serially | `cargo test --offline --locked --no-fail-fast -- --test-threads=1`, run twice in this lane | exit status 0 both times: `169` library tests, `20` in `tests/bridge.rs`, `8` in `tests/corpus.rs` and `12` in `tests/equivalence.rs`, `209` passed and `0` failed in all | VERIFIED |
| The parity verdicts | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` | `GC-01 PASS` to `GC-05 PASS`, then `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, then `12` passed and `0` failed | VERIFIED |
| The report is not a change | `sha256sum REPORT.md` before and after every run above | `50a067009ff7af80efd98ec7ae8906956ae72267e6f4c21c05c47cc7e4b4d8e4` before and after, so the runs rewrote the report byte for byte | VERIFIED |
| The static gates | `cargo clippy --offline --locked --all-targets`, `cargo fmt --check` and `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items` | exit status 0 each, `0` warnings in the clippy and documentation logs | VERIFIED |
| The recording present | a count of the corpus folder's entries, of its case folders, and of the lines of `SHA256SUMS`; then `run-summary.txt` read | `237` entries, `231` case folders, `465` digest lines, `BASE.txt`, `meta.txt` and `run-summary.txt` present, and `exports=IDENTICAL` with `runs=IDENTICAL` in the summary | VERIFIED |
| The quarantined case | `grep QUARANTINED tests/golden/ifcap/corpus/run-summary.txt` | one line, `CE-18 QUARANTINED`, against `230` `RECORDED` case lines | VERIFIED |
| The dependencies and the pin are untouched | `git diff --name-status 3c2d71573 -- rust/ifcap-po-inquiry/Cargo.lock rust/ifcap-po-inquiry/rust-toolchain.toml`, from the repository root | no output: both files are byte-identical to the base commit | VERIFIED |
| The document gate runs | `python3 -B blueprint/tools/understand/check_docs.py "$PWD"`, from the repository root, before and after this file was written | exit status 0 both times; checks 1 to 7 `PASS` with `0` `FAIL` rows, and the report beside the script records how many citations check 3 examined | VERIFIED |
| The evidence chain's shape | the crate's readers, the harness and the three recording scripts read once each | the readers of a capture are `src/golden.rs` and nothing else, the writer of `REPORT.md` is one function, and the three scripts are the team's and are run by no build or test [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:386] | VERIFIED |

## Assumptions

- A case is graded against a recording of the original and nothing else, so a case with no usable recording has no verdict to give and is `NOT COMPARED` rather than passed, softened or skipped. — VERIFIED
- The parity claim is bounded by the input classes the committed cases exercise; the corpus widens it only as far as its own recording shows, and no case extends it to a branch the port does not implement. — VERIFIED
- The four performance limits are the request's assumptions about the outcome and not a bound the repository states; three of them have no subject on this tree, so their numeric halves are recorded as `NOT MEASURED` rather than estimated. — VERIFIED
- A security finding is closed only by the change that removes it plus the test that proves the change, so a finding whose remediation this run does not make stays open even where a test could be written against today's behaviour. — INFERRED
- The serial configuration `-- --test-threads=1` is the one both known exceptions survive, so it is the command this strategy names rather than an artefact of a quiet host. — VERIFIED
- Where an upstream artifact is `PARTIAL` or `NOT STARTED`, every claim here that rests on the missing part is tagged `NOT VERIFIED` and names the missing section. None of this artifact's claims rests on such a part: the crate, its recording and the findings it joins are all in the tree. — VERIFIED

## Open questions

- Whether a recording of OPTION `10270` can be made at all on the customer's recording host, which decides whether the three delivery cases ever leave `NOT COMPARED` and so whether parity evidence for the increment exists. It is the question `DG-03` records [blueprint/plan/DEGRADATION-LOG.md:173], and its answer moves no row of this artifact. — NOT VERIFIED
- Whether the team regards the two-run identity as sufficient to accept a recording made on a new YottaDB release without a second comparison against the old one. The committed scripts require `runs=IDENTICAL` and `exports=IDENTICAL` within a run; a release change is the customer's own environment work, and the re-record it requires is the check `P5-04` names [blueprint/plan/22-customer-responsibilities.md:87]. — NOT VERIFIED
- Which host a later timed run is made on. `LM-1`'s ratio is a same-host comparison, so a ratio taken across two hosts measures the hosts rather than the port, and no row of this artifact fixes the host for a later increment. — NOT VERIFIED
- Whether the parallel-mode instability of `tests/bridge.rs` recorded as `O-12` [rust/ifcap-po-inquiry/SPEC.md:1553] is closed by the harness change that fixed it on Linux, or remains open on the team's macOS host. The serial configuration is run here, so this artifact's own result does not depend on the answer. — NOT VERIFIED

## 1 What a verdict is a verdict about

A verdict compares three things and nothing else. Anything outside them — an internal data structure, a routine's line count, a log line, the shape of the Rust code — is not parity, and a case that differs there is not a mismatch.

| Element | Definition | Where it is fixed | Tag |
|---|---|---|---|
| The input class | the ordered answers to the option's READ prompts, each one typed line without its terminator, ending with the exit input where the option takes one | `input.txt` per case, whose last input must be `^`, checked by `input_ends_with_exit` [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:143]; the two copies of the exit input [rust/ifcap-po-inquiry/src/golden.rs:89] | VERIFIED |
| The output | the transcript bytes the original wrote, with no echo of the input, plus the entry point's return value | `transcript.txt` and `returned.txt` per case [rust/ifcap-po-inquiry/src/inquiry.rs:46]; the echo rule [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:200] | VERIFIED |
| The state of the store | unchanged: the inquiry reads an immutable store and writes nothing, so a case's store after the session equals its store before | `inquire` takes `&Store` [rust/ifcap-po-inquiry/src/inquiry.rs:156]; the `db_before_equals_after` check [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:143] | VERIFIED |

Everything the comparison needs beyond those three is fixed and recorded rather than left to the runtime: the session context `DUZ` `.5`, `IOF` `#`, `IOSL` `60` and `STATION` `500` [rust/ifcap-po-inquiry/src/inquiry.rs:117], which `golden::validate_context` checks against every capture's recorded context key by key and refuses on any difference [rust/ifcap-po-inquiry/src/golden.rs:516], the two worlds the cases run on — world A, the fixtures the five GC cases and the bridge use, and world B, world A plus the corpus data [rust/ifcap-po-inquiry/SPEC.md:1281] — and the display's device bytes as the team's answer to open item O-01 — the HOME device `$I` `0`, `IOM` `132`, `IOF` `#`, `IOSL` `60` and device `267` `PMT290` — recorded at [rust/ifcap-po-inquiry/SPEC.md:1538] and held in every capture's `meta.txt` `context` and `setup`.

Two invariants hold across the whole chain, and no degraded state may relax either: no Rust output ever becomes an expected value, and no port is derived from a recording. A recording is evidence about the original; a Rust transcript is evidence about the port. The moment either is used as the other, the chain proves nothing. The method itself carries over to every later option; what does not is this repository's evidence — the option-1901 contract, the five captures, the 231-case corpus and the option-10270 gate whose result the log records [blueprint/plan/DEGRADATION-LOG.md:137].

## 2 The four validation layers

Each layer below states its entry condition, its method, its evidence and its failure mode in the same order, so a reader can put two layers side by side and see where they differ. A criterion that would need a fifth row of this table is a defect of the strategy rather than a gap in it.

### 2.1 Functional parity

| Element | Statement | Tag |
|---|---|---|
| Entry condition | a ported option has a source contract in `rust/ifcap-po-inquiry/SPEC.md`, a fixture world the port loads through `store::load_fixtures`, and at least one committed recording of the original for the same inputs. For OPTION `1901` that is world A, the five GC captures and the 231-case corpus | VERIFIED |
| Method | the case's inputs go through the port's public interface, and the two outputs are compared with the recording: the transcript, byte for byte, and the returned value. A GC case compares its transcript after the case's own documented normalisation rules, and a corpus case compares raw bytes with no normalisation at all [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:576] | VERIFIED |
| Evidence | `REPORT.md`, written once per run by its single writer: part 1 the harness checks, part 2 the five capture verdicts with each case's `image_digest` and `snapshot_id`, part 3 `### Parity corpus` with the recording-run line, the count table, the `MATCHED` line and the per-case table [rust/ifcap-po-inquiry/tests/equivalence.rs:1937] | VERIFIED |
| Failure mode | a `MISMATCH` or a GC `FAIL`, and the run-failure order that reports it: a FAIL case, then a failed harness check, then a corpus integrity failure [rust/ifcap-po-inquiry/tests/equivalence.rs:1531]. A difference is never closed by editing a recording, a normalisation rule or an expected value | VERIFIED |

**The front door is one module.** `rust/ifcap-po-inquiry/src/golden.rs` is the only reader of any capture or corpus file, and no caller re-implements one of its checks [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:192]. Its callers are the bridge, the bridge's startup counts, `tests/equivalence.rs` and `tests/bridge.rs`; `inquire` and `Store` never open one. The functions a test may rely on, and what each decides:

- `EXIT_INPUT` — the `^` that ends a session [rust/ifcap-po-inquiry/src/golden.rs:89].
- `validate_context` — a capture's recorded context against `STUB_CONTEXT`, key by key, refusing a missing key, an extra key or a differing value [rust/ifcap-po-inquiry/src/golden.rs:516]. No caller supplies an identity at any layer; the identity is an input to the port, not a runtime choice, which is why a capture recorded under another context is unusable rather than comparable.
- `readiness` — the six checks of a case folder, in order: seven files present, eight meta keys present, the input ends with the exit input, the normalisation parses, the two exports are byte-identical, and no file holds a carriage return [rust/ifcap-po-inquiry/src/golden.rs:1217].
- `load_case` — one GC case folder, as recorded, absent, or unreadable with its cause [rust/ifcap-po-inquiry/src/golden.rs:1348].
- `load_corpus_case` and `load_corpus_run` — one corpus case, and the recording run the case's integrity is judged against [rust/ifcap-po-inquiry/src/golden.rs:2161] [rust/ifcap-po-inquiry/src/golden.rs:2676].
- `sha256_hex` — the digest a listing is checked with [rust/ifcap-po-inquiry/src/golden.rs:3302].

**It fails closed, and the list is finite.** Each row below returns an error or an unusable state; none returns a pass, and none is a warning a later check may overlook.

| What fails | What the reader does | Tag |
|---|---|---|
| The case folder is absent | `readiness` reads `ABSENT` and the GC verdict is `NOT COMPARED`, never `PASS` [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:143] | VERIFIED |
| `input.txt` or `transcript.txt` is absent | the case is not recorded, so it is `NOT COMPARED` whatever its other files hold | VERIFIED |
| The case folder cannot be inspected | it counts as recorded and the case is `Unreadable` with the folder and cause, which is `FAIL`; it is not treated as absent | VERIFIED |
| A transcript is present with no readable `meta.txt` | `meta_keys_present` fails, the case is `INCOMPLETE` and then `FAIL` | VERIFIED |
| A `meta.txt` key is outside the eight, a key repeats, or a non-blank line holds no `=` | the file is unparsable and the error names its 1-based line; a key that is merely missing is reported by `meta_keys_present` rather than assumed [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:78] | VERIFIED |
| A corpus recording holds no `SHA256SUMS` | the recording is rejected, and every `CP`, `IN` and `CR` case is `NOT COMPARED` for the reason `recording run integrity failure` [rust/ifcap-po-inquiry/tests/equivalence.rs:629-634] | VERIFIED |
| A file disagrees with the digest listed for it | the case is rejected for `integrity failure` and is `NOT COMPARED` [rust/ifcap-po-inquiry/tests/equivalence.rs:629-634] | VERIFIED |
| Two runs of the same case disagree, or the exports either side of a run disagree | `run-summary.txt` does not read `runs=IDENTICAL` and `exports=IDENTICAL`, so no reader and no script accepts the recording [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:514] | VERIFIED |
| A recorded context differs from `STUB_CONTEXT` | the case reports `CONTEXT MISMATCH <key>: expected <value>, actual <value>` and is `FAIL` [rust/ifcap-po-inquiry/src/golden.rs:516] | VERIFIED |
| A file is over its size limit or is not UTF-8 | the case is present but `Unreadable`, which is `FAIL`, and the checks that read it fail with it | VERIFIED |
| A file's path holds a symbolic link, or a file holds a carriage return | the case is read as absent or rejected rather than followed, and `no_carriage_return` fails, so the case is `INCOMPLETE` and then `FAIL` [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:20] | VERIFIED |

### 2.2 Integration

| Element | Statement | Tag |
|---|---|---|
| Entry condition | a change to the crate, its fixtures or its served front end compiles with the pinned toolchain and its own test targets compile from the public interface alone | VERIFIED |
| Method | the offline gate `tests/corpus.rs` runs the corpus model and its generator with no Docker command and no recording script; `tests/bridge.rs` starts a real server on an ephemeral loopback port and drives its HTTP endpoints; and the increment's own target runs beside them | VERIFIED |
| Evidence | the four test-target counts: `169` library, `20` bridge, `8` corpus and `12` equivalence, `209` in all, `0` failed, exit status 0 | VERIFIED |
| Failure mode | a target that fails to compile, a target that fails, and a test that reaches the network beyond loopback or needs a container. A suite that skips a case because a file is missing is a failure of this layer, not a pass of it | VERIFIED |

**The offline gate.** `tests/corpus.rs` proves the corpus itself before any case is judged: the generator is deterministic, every case meets the class it declares, the variation minimums hold, no case reaches the paging prompt by computation, world B keeps every world A node and world A holds no corpus node, the profile and the references resolve, and `corpus_gen --check` exits 0 [rust/ifcap-po-inquiry/tests/corpus.rs:960] [rust/ifcap-po-inquiry/tests/corpus.rs:2231] [rust/ifcap-po-inquiry/tests/corpus.rs:2318]. Its eight tests run with no container, no Docker command and no recording script, which is what makes them a gate rather than a rehearsal of the team's procedure.

**The bridge.** `tests/bridge.rs` exercises the loopback server the way a browser does: `POST /api/rust/session` for the port, `POST /api/mumps/session` for replay, `POST /api/compare/session` for the two side by side, `GET /api/status` for readiness, the served `index.html`, `style.css` and `app.js` byte-identical to `frontend/`, and a 404 for an unknown path or any query string. Its twenty tests include `static_paths_exact_match` [rust/ifcap-po-inquiry/tests/bridge.rs:1734] and `end_to_end_real_captures`, which passes the five committed captures through COMPARE and requires `match` true for each [rust/ifcap-po-inquiry/tests/bridge.rs:1779].

**The own-target rule.** A delivery increment compiles and passes its own target alone — `cargo test --offline --locked --test <target>` — so that a public-interface break is a compile error in a named target rather than a silent skip inside a larger run. On this tree that target does not exist: no `inquire_delivery`, no `delivery/` reader and no delivery case were written, because the request's gate closes the increment [blueprint/plan/DEGRADATION-LOG.md:137]. The rule is stated here so that the increment's first test is written into its own target and not appended to an existing file.

**Nothing in the suite runs a container.** The three recording scripts are plan defaults that no build and no test runs [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:386], and the crate's tests open a capture only through `src/golden.rs`. A test that needed Docker would make the evidence depend on the host running it, which is the property section 3 exists to keep away from the suite.

### 2.3 Performance

The four limits are stated once in `blueprint/plan/20-engineering-outcome-specification.md` and carried here unchanged, with the run count and the statistic each is decided by [blueprint/plan/20-engineering-outcome-specification.md:125]. They are the request's own assumptions about the outcome rather than a bound the repository states, and only one of them is fixed by the repository itself, through the pins.

| ID | Limit | Unit, procedure, runs and statistic | Value | This run | Tag |
|---|---|---|---|---|---|
| `LM-1` | Latency | seconds; world C loaded once, then 20 consecutive in-process runs per delivery case; the 95th percentile per case, and the median of `DO-01`'s 20 runs | at most one second per case at the 95th percentile, and `DO-01` at most 5 times the median of 20 `GC-01` runs of `inquire` on the same host | `NOT MEASURED`: no delivery case and no world C exist to run | VERIFIED |
| `LM-2` | Resources | bytes, a count of forbidden calls, a count of nodes; the transcript length per session, every line added to `src/inquiry.rs` searched for `std::fs`, `std::net` and `std::process`, and world A's node count after world C loads | at most `1,048,576` bytes [rust/ifcap-po-inquiry/src/mumps.rs:544]; zero such calls; world A unchanged at `29,874` [rust/ifcap-po-inquiry/SPEC.md:1303], derivation: the constant at `rust/ifcap-po-inquiry/src/mumps.rs:544` and that node count | the call search is vacuous because no line was added to `src/inquiry.rs`; world A's count is unchanged; the output-size value is `NOT MEASURED` | VERIFIED |
| `LM-3` | Hostile input | seconds and an outcome drawn from two values; `10,000` inputs, one of `1,048,576` bytes, with `^`, NUL, other control characters and a four-byte character among them; every outcome and elapsed time | `Ok` or `Err(CorruptStore)` for each, no panic, each within 5 seconds, derivation: LM-3's procedure, which sets both the run count and the input size | `NOT MEASURED`: the function the limit is stated on does not exist | VERIFIED |
| `LM-4` | Compatibility | versions, byte identity of two files, and a compile of the existing tests unedited; read the pins, diff the two files against the base commit, compile the suite | Rust `1.99.1`, edition `2024`, an empty `[dependencies]` table [rust/ifcap-po-inquiry/Cargo.toml:20]; `Cargo.lock` and `rust-toolchain.toml` byte-identical; no test renamed or edited, derivation: the edition pinned at `rust/ifcap-po-inquiry/Cargo.toml:4` | holds on this tree: the pins are as stated, the diff of the two files is empty, and all `209` tests compile and pass unedited | VERIFIED |

A limit with no recorded case is unreachable rather than passed, which is why three rows above read `NOT MEASURED` and none reads a projected figure. `LM-5` of artifact 20 is the requirement that these four limits are carried into every later ported option, and it is not a fifth measurement.

### 2.4 Security

A finding becomes a test or it stays a finding. The join key is the finding's own identifier from the register that `blueprint/plan/04-current-to-future-gap-analysis.md` verdicts and `blueprint/plan/09-engineering-backlog.md` carries [blueprint/understand/08-security-and-vulnerability-assessment.md:182]. The thirteen findings are `SEC-01` to `SEC-13`; four of them fall in migrated code, and those four are the ones this strategy states a proving test for.

| Finding | What the proving test asserts, once the remediation lands | Where it stands | Tag |
|---|---|---|---|
| `SEC-06` | the public interface refuses a session whose principal lacks the display's key, with a typed refusal rather than a transcript | open, on the display path of OPTIONS `1901` and `10270` [blueprint/understand/08-security-and-vulnerability-assessment.md:122] | VERIFIED |
| `SEC-11` | a rewritten capture and its rewritten `SHA256SUMS` together are refused, because the digests are pinned outside the capture folder | open, on the recording and parity harness every ported option's evidence rests on [blueprint/understand/08-security-and-vulnerability-assessment.md:142] | VERIFIED |
| `SEC-12` | a fixture with a global root removed yields a typed store error before any prompt, leaving per-node `$G` semantics unchanged | open, on the store and therefore on every ported option whose fixtures load through it | VERIFIED |
| `SEC-13` | the bridge's lack of authentication is asserted and recorded as a design property of the loopback demonstration, not as a gap that a later increment closes by accident | open, on the loopback bridge | VERIFIED |

The nine findings outside migrated code get no test in this strategy, and the reason is stated rather than implied: each names the option that would bring it into a port, so the test is written with that option's increment, against the same identifier [blueprint/understand/08-security-and-vulnerability-assessment.md:91]. Three of them, `SEC-04`, `SEC-08` and `SEC-09`, sit on a path whose gating option artifact 08 could not establish, so a later increment must resolve that before it can say what it inherits. None of the four migrated-code rows above is closed today: a finding is closed by the change that removes it plus the test that proves the change, and this run makes neither.

**The static searches apply to any added line**, not only to the lines a finding names. They are the crate's own audits, and a run that adds code to `src/inquiry.rs` re-runs them: `S1`, `grep -rnE 'unsafe|\.unwrap\(|\.expect\(|panic!' src/`, whose only permitted hit is the allowlisted crate attribute at `src/lib.rs:9` [rust/ifcap-po-inquiry/SPEC.md:2625]; the read-only searches `S5` to `S9` [rust/ifcap-po-inquiry/SPEC.md:1716]; and the source-unchanged criterion `A7`, which requires every file outside the crate and every routine and export to stay byte for byte [rust/ifcap-po-inquiry/SPEC.md:1604].

**No credential value appears in a test, a fixture or a report.** Artifact 08 records the credential families it found by location and type only — a system-parameter value, a cleartext file content and a terminal output — and its remediations require a port to take a credential from the environment or an OS key store and to keep it out of every transcript [blueprint/understand/08-security-and-vulnerability-assessment.md:171]. A test that exercises a credential path supplies a synthetic value and asserts that the value appears in no transcript, no fixture and no report; identity itself is never caller-supplied, as `validate_context` enforces [rust/ifcap-po-inquiry/src/golden.rs:516].

## 3 Who records the captures

The original runs on the team's own Docker host and nowhere else. This run issued no Docker command and ran no recording script, which the case record states from its side [blueprint/plan/CASE.md:171-181]; the crate's suite records nothing either, as section 2.2 states. The recordings are made with the image the captures name, `worldvista/vehu:202609` with its digest [rust/ifcap-po-inquiry/SPEC.md:13], and the team's order is the committed one:

| Step | Who | What it does, and what it leaves behind | Tag |
|---|---|---|---|
| 1 | the team, on its Docker host | `load_corpus.sh` restores the throwaway container `NAME` from `vehu-snap:gc-base`, removing any container of that name first, loads world B into it and freezes it as `vehu-snap:corpus-base` by `docker commit`, with its base export and `BASE.txt`, then removes the container once `BASE.txt` is written [rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/scripts/load_corpus.sh:89] [rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/scripts/load_corpus.sh:90] [rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/scripts/load_corpus.sh:753] | VERIFIED |
| 2 | the team, on its Docker host | `record_corpus.sh` records every case twice, each run on a fresh container restored from `vehu-snap:corpus-base` with the previous one removed first, and compares the two runs with each other and the exports either side of run 1 with each other [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:514] [rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/scripts/record_corpus.sh:149] | VERIFIED |
| 3 | the team, on its Docker host | `check_corpus.sh` makes the offline file checks with no container and no M command, then the corpus is committed with its transcripts, `meta.txt`, `run-summary.txt` and `SHA256SUMS` | VERIFIED |
| 4 | any host with the pinned toolchain | `cargo test --offline --locked` reads the committed recording through `src/golden.rs` and writes the verdicts into `REPORT.md` | VERIFIED |

Four rules of that procedure are what make a recording evidence rather than a claim. `SHA256SUMS` is published last, so a run that stops early leaves no listing and no reader or script accepts the folder. Two-run identity is required, so `runs=IDENTICAL` and `exports=IDENTICAL` are the reader's condition rather than a note beside it. And a capture is never edited, retried or normalised into agreement: a non-zero exit or an M error line is recorded byte for byte as the evidence it is [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:514]. The fourth is the container a run leaves behind: neither script replaces a container `NAME` it did not start from `vehu-snap:gc-base` or `vehu-snap:corpus-base`, so a leftover one is never removed silently — the script stops and names the removal to run by hand, `docker rm -f <NAME>` [rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/scripts/load_corpus.sh:459].

The state of the recording on this tree, measured in section "How produced": 231 case folders, `465` digest lines, `BASE.txt`, `meta.txt` and `run-summary.txt` present, `exports=IDENTICAL` and `runs=IDENTICAL`, and one case, `CE-18`, marked `QUARANTINED` in the run summary while staying `BOUNDARY` because that is its class. The report's corpus line reads `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` [rust/ifcap-po-inquiry/REPORT.md:2146]. One difference in the crate's own documents is recorded rather than resolved: the Part C introduction of the capture README says no recording is committed [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:386], while the recording is in the tree and `O-17` records it as committed [rust/ifcap-po-inquiry/SPEC.md:1558]; the report's earlier count tables carry the state the README describes, so the two are records of different rounds, and `blueprint/plan/CASE.md:195-202` records the same reading.

**A case with no recording is `NOT COMPARED`.** That is the delivery cases' state: `DG-03` records that no recording of OPTION `10270` exists, so its three cases would report `NOT COMPARED` rather than `PASS`, and the increment is `NOT STARTED` [blueprint/plan/DEGRADATION-LOG.md:173]. Making the recordings is a customer responsibility, stated once as `P-07` in `blueprint/plan/22-customer-responsibilities.md` and nowhere restated: the capacity is the team's own time on that host for the two-run procedure, and a shortfall leaves the unrecorded cases `NOT COMPARED` rather than softened [blueprint/plan/22-customer-responsibilities.md:87].

## 4 Verdict handling

The six verdicts are the crate's, and the table below says what each decides, what a case without a usable recording gets, and whether it can fail a criterion. Only `MISMATCH` and a GC `PASS` regression fail one; `MATCH` is counted into the `MATCHED` line, and `BOUNDARY`, `QUARANTINED` and `NOT COMPARED` are reported states, each carrying the review work its description names.

| Verdict | What decides it | A case without a usable recording | Fails a criterion? | Tag |
|---|---|---|---|---|
| `PASS` | the case is one of the five GC captures, and its transcript and returned value equal the capture after the case's own documented normalisation rules, which the harness writes as `PASS` [rust/ifcap-po-inquiry/tests/equivalence.rs:91] | not possible: a capture-less case is `NOT COMPARED` | yes — a `PASS` regression fails the run, and the verdict is reported in `REPORT.md` part 2 [rust/ifcap-po-inquiry/REPORT.md:2079] | VERIFIED |
| `MATCH` | the recorded transcript equals the Rust transcript byte for byte, with no normalisation | not possible: such a case is `NOT COMPARED` | not in itself; counted into the `MATCHED` line | VERIFIED |
| `MISMATCH` | any other capture, reported with its first differing line and never patched by editing the recording | `NOT COMPARED` | yes | VERIFIED |
| `BOUNDARY` | the case's class is `BOUNDARY`: its session halts at a not-implemented branch, which is the row's expected branch, so it is outside equivalence | stays `BOUNDARY`, its corpus meaning, and a quarantined `BOUNDARY` case stays `BOUNDARY` | no | VERIFIED |
| `QUARANTINED` | the run summary marks a case that is otherwise usable; it is a disposition with review work attached | `NOT COMPARED` | no | VERIFIED |
| `NOT COMPARED` | no usable recording, or an integrity check failed; the default | always | no, and it never counts as a match | VERIFIED |
`NOT COMPARED` is one verdict with three recorded reasons, and naming the reason is part of the verdict: `no capture`, `recording run integrity failure` and `integrity failure` [rust/ifcap-po-inquiry/tests/equivalence.rs:629-634].

**Precedence, in the crate's order.** The first rule that applies decides the case: a `BOUNDARY`-class case is `BOUNDARY`; a failed integrity check of the recording run or of the case makes it `NOT COMPARED`; no transcript makes it `NOT COMPARED`; a case the run summary marks `QUARANTINED` is `QUARANTINED`; otherwise the session runs and the case is `MATCH` or `MISMATCH` [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:576]. The order matters in both directions: a quarantined case never reaches the comparison, and a `BOUNDARY` case is never quarantined out of its class.

**The `MATCHED` line counts only what was compared.** `m` is the `CP` and `IN` cases whose verdict is `MATCH` or `MISMATCH`, and `n` counts those that `MATCH`; a `NOT COMPARED` case, a quarantined case and a `BOUNDARY` case count in neither. With no recording it reads `MATCHED 0 OF 0 IN-SCOPE CORPUS CASES`, which is the honest zero and never a division to be avoided [rust/ifcap-po-inquiry/tests/golden/ifcap/README.md:576].

**Where a verdict appears, and who writes it.** `REPORT.md` is written once per run by `equivalence_report` and by nothing else [rust/ifcap-po-inquiry/tests/equivalence.rs:1937]: part 1 the harness checks, part 2 the five capture verdicts, part 3 the corpus block with its recording-run line, count table, `MATCHED` line and per-case table. A second writer of that file, or a second reader of a capture, is a defect of the change that introduces it rather than a variation in style. Once the report is written, the run fails first on a FAIL case, then on a failed harness check, then on a corpus integrity failure, and never on a corpus verdict [rust/ifcap-po-inquiry/tests/equivalence.rs:1531].

## 5 The suite as it stands

| Target | Tests | What it proves | Tag |
|---|---|---|---|
| the library target, `src/` | `169` | the port's own behaviour, the MUMPS session model and the bridge's unit tests, offline | VERIFIED |
| `tests/bridge.rs` | `20` | the loopback server's endpoints, its served bytes and the five real captures end to end | VERIFIED |
| `tests/corpus.rs` | `8` | the corpus model and its generator, with no container and no Docker command | VERIFIED |
| `tests/equivalence.rs` | `12` | the capture verdicts, the corpus verdicts and the report's own shape | VERIFIED |
| all four targets | `209` | the crate as it stands, unchanged by this run | VERIFIED |

**The command, run serially.** `cargo test --offline --locked --no-fail-fast -- --test-threads=1` from `rust/ifcap-po-inquiry/`: exit status 0, `209` passed and `0` failed, measured twice in this lane, with `GC-01 PASS` to `GC-05 PASS` and `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` printed under `--nocapture`. `REPORT.md` keeps its digest `50a067009ff7af80efd98ec7ae8906956ae72267e6f4c21c05c47cc7e4b4d8e4` across every run, so running the suite rewrites the report and changes nothing in it.

`--no-fail-fast` is deliberate: the evidence wanted is every target's own result, and a run that stopped at its first failing target would hide the rest. `-- --test-threads=1` is deliberate too, and the next table says why.

**Two exceptions, reported rather than patched.** Neither is a parity difference, neither is closed here, and neither is hidden by a changed test.

| Exception | What is observed | How this strategy handles it | Tag |
|---|---|---|---|
| `drain_discards_exactly_its_byte_budget`, the library test at `rust/ifcap-po-inquiry/src/bridge.rs:5847` | may fail when run alone on a loaded macOS host, at figures close to its `2,097,152`-byte budget (derivation: the budget the test itself declares at `rust/ifcap-po-inquiry/src/bridge.rs:5847`), while passing on Linux and in the serial suite | reported as it stands, never edited to pass; `O-12` records it as open and not a parity difference [rust/ifcap-po-inquiry/SPEC.md:1553] | VERIFIED |
| parallel runs of `tests/bridge.rs` | a parallel run has been unstable under load, on macOS originally and once on a contended Linux host; the harness now waits for each server's first answer before its own requests | run serially here; the same `O-12` entry records the harness change, the macOS question it leaves with the team, and that `src/bridge.rs` is unchanged | VERIFIED |

The rule those two rows enforce is the one to keep: a test that cannot pass on the host is reported as it stands, and a test is never edited, renamed or given a laxer assertion to make a run green. A difference that a passing run would hide is exactly the difference the strategy exists to expose.

## 6 What this strategy does not claim

- **No VA-wide equivalence.** The claim covers one read-only workflow, OPTION `1901` as it runs on the recorded image with the recorded context, and the parity corpus only as far as its own recording shows [rust/ifcap-po-inquiry/SPEC.md:1266].
- **Nothing beyond the exercised input classes.** A branch marked not exercised and not implemented is outside equivalence, and a session that reaches one ends after the last prompt written and invents no output.
- **No acceptance.** Acceptance is a recorded, deliberate act by a named reviewer, it is `blueprint/plan/23-validation-and-acceptance-framework.md`'s subject (P5-05), and the crate's own acceptance record still reads "Not accepted." [rust/ifcap-po-inquiry/SPEC.md:4084]. A green suite is not acceptance and does not become it by repetition.
- **No claim on the three reported states.** A `BOUNDARY`, a `QUARANTINED` or a `NOT COMPARED` case is neither correct nor incorrect evidence: it is a case the run did not put through equivalence, and calling it a pass is the one thing this strategy forbids outright.
- **No claim that the recording is the specification.** The M source and its data dictionary remain the source of truth until parity evidence is accepted; a recording is evidence about the original and never a specification for Rust.

## 7 What carries over to later options

The method carries over; the evidence does not. For every later option in the sequence `blueprint/plan/13-implementation-sequencing.md` fixes, the same four layers apply with the same entry conditions: a source contract in a specification, a fixture world loaded through the store, a recording made by the team under section 3's procedure, the four limits of section 2.3 applied to that option's own display and its own world, and the finding identifiers of section 2.4 carried into its backlog story before its port.

What is specific to this repository and is not carried over: the option-1901 contract set, the five GC captures, the 231-case corpus with its classes and the option-10270 gate whose result `DG-01` records [blueprint/plan/DEGRADATION-LOG.md:137]. A later option needs its own recording before its own verdict exists, and until then its cases are `NOT COMPARED` — which is the state the delivery cases are in today, recorded rather than worked around.

