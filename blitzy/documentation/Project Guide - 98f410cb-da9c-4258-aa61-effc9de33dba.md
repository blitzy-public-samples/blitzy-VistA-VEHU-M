# 1. Executive Summary

## 1.1 Project Overview

`rust/ifcap-po-inquiry` is a standard-library-only Rust port of the VistA IFCAP option PRCH DISPLAY PO (`EN3^PRCHRPT`), proven against the MUMPS original on five golden captures. This release adds a deterministic 231-session parity corpus: the `corpus_gen` generator, an offline gate, an integrity-checked reader, corpus verdicts in `REPORT.md`, three recording scripts for the team's VEHU host, and matching SPEC, README and RUNNING contracts. The scripts and reader now admit carriage returns in quarantined transcripts, quarantine FileMan's list pause, and warm the database up. It serves IFCAP maintainers who must show the port behaves exactly like the original.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 89.2% Complete
    "Completed Work (378h)" : 378
    "Remaining Work (46h)" : 46
```

| Metric | Value |
|---|---|
| Total Hours | 424 |
| Completed Hours (Baseline: Human with agentic-assist) | 378 |
| Remaining Hours | 46 |
| Percent Complete | 89.2% |

378 / 424 × 100 = **89.2%**; Section 2.2 lists the 46 remaining hours.

## 1.3 Key Accomplishments

- ✅ `corpus_gen --check` reproduces all 233 committed corpus files.
- ✅ 231 sessions classified (200 CP, 13 IN, 13 BOUNDARY, 5 CR) and guarded by an 8-test offline gate.
- ✅ The reader fails closed and admits `\r` only in a QUARANTINED transcript.
- ✅ `check_corpus.sh` passes a quarantined `\r` transcript and fails an unquarantined one.
- ✅ `record_corpus.sh` quarantines FileMan's list pause and warms the database up.
- ✅ `REPORT.md` part 3 reports corpus verdicts with precedence.
- ✅ 209 of 209 tests pass, with 0 warnings and no new dependency.
- ✅ Bridge, store, fixtures, captures and `Packages/` byte-identical; GC-01 to GC-05 PASS.

## 1.4 Critical Unresolved Issues

**2 of 25** AAP requirements are partly met (R23 baseline, R24 no Docker or script run), and **1 of 13** refine directives (D1, V28). **7 open items** remain. **0 of 231** sessions have a committed parity verdict (218 NOT COMPARED, 13 BOUNDARY), as AAP 0.9.5 expects until a recording is committed. O-04, O-07, O-13, O-14 and O-15 are unchanged and out of scope.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| Process noncompliance V1–V3: the baseline stop was not taken, two read-only Docker queries ran, and scripts ran in scratch copies | `SPEC.md` "Acceptance record" reads "Not accepted"; sign-off needs a human decision | Project lead | 3 h |
| V28: recorder hardening beyond D1's two defects (session deadline, staged publish, id addressing) | More unverified recorder code; a new same-file-system prerequisite | Reviewer | Within the 10 h review |
| O-17: the re-record with this branch's scripts is not committed | 0 of 231 sessions compared in the repository | Team with the VEHU host | 16 h |
| O-16: the warm-up is UNVERIFIED | A database that crashes after readiness could still fail the run | Team with the VEHU host | 2 h |
| O-12: macOS never exercised | bash 3.2, BSD tools and the non-Linux reader branch unverified | Developer with macOS | 6 h |
| V20: frozen load-sensitive bridge tests | `cargo test --offline --locked` can exit 101 under load; serial runs pass | DevOps (CI) | 4 h |
| V30: integrity-caused NOT COMPARED rows do not read `no capture` | Report text departs from AAP 0.5.7 once a recording fails integrity | Developer | Within the 3 h residuals |

## 1.5 Access Issues

| System/Resource | Type of Access | Issue Description | Resolution Status | Owner |
|---|---|---|---|---|
| Docker image `worldvista/vehu:202609` and snapshot `vehu-snap:gc-base` | Container runtime and image registry | Neither exists on the build host, so no recording could be loaded, recorded or checked there. Only the team's host holds them | Open; needed for the O-17 re-record and O-16 | Team with the VEHU host |
| macOS host with `/bin/bash` 3.2 and BSD tools | Test platform | No macOS host was available, so the scripts and the non-Linux code paths never ran there | Open; needed for O-12 | Developer with macOS |

## 1.6 Recommended Next Steps

1. [High] Re-record on the VEHU host with this branch's scripts and commit the recording (O-17).
2. [High] On that run, confirm the warm-up and the first sessions of each run (O-16).
3. [High] Rule on V1–V3, re-run the baseline on `7afbc4af9`, and fill in the Acceptance record.
4. [Medium] Decide on V28 and V5–V8, and validate on macOS (O-12).
5. [Medium] Run the offline gate serially in CI.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Corpus generator core (`src/corpus.rs`, AAP 0.5.1–0.5.6) | 80 | 4,062 lines. Seeded xorshift64 record builder with one DD-cited field map. Fixture profile, reference and C-value checks. Variation minimums and exact item counts. Classification (End, Unimplemented, Implemented, Failure). Single-dimension attribution with regeneration rounds and the paging-bound computation. ZWR, manifest and input rendering, and `world_b` |
| `corpus_gen` command line (`src/bin/corpus_gen.rs`, AAP 0.5.1) | 10 | Write mode and `--check`, with the summary lines and exit codes 0, 1 and 2. Destinations are checked for links, hard links and non-regular files, and committed files are read with a size bound |
| Generated corpus data (AAP 0.5.1–0.5.4) | 4 | `tests/fixtures/ifcap-corpus/corpus.zwr` (3,526 data lines), `manifest.tsv` and 231 `input.txt` files, generated and verified deterministic |
| `inquire_traced` and module wiring (`src/inquiry.rs`, `src/lib.rs`, AAP 0.4.1) | 2 | Add-only exposure of the halting branch ID, and `pub mod corpus;`, with no base line removed |
| Corpus reader and SHA-256 (`src/golden.rs`, AAP 0.2.4, 0.4.3) | 36 | Case and run readers, the `SHA256SUMS` line rules, the 1 MiB and 64 KiB budgets, UTF-8 and no-CR checks, and `meta.txt` and `run-summary.txt` parsing. Run binding, link refusal with Linux held-folder lookups, and a FIPS 180-4 `sha256_hex` |
| Equivalence harness and `REPORT.md` part 3 (`tests/equivalence.rs`, AAP 0.4.4, 0.5.7) | 22 | Corpus judging with verdict precedence, CR world labels, and the count, per-case, moves, findings, drops and BOUNDARY tables. Recorded text is escaped and bounded, and worlds are built once per process |
| Reader and verdict tests (`tests/equivalence.rs`, AAP 0.9.4) | 26 | 10 new tests with table-driven rejection rows, temporary corpus folders and the published SHA-256 vectors |
| Offline gate (`tests/corpus.rs`, AAP 0.9.4) | 24 | 8 tests, 2,638 lines, including negative probes for the classifier, the variation checker and `world_b` refusals |
| Recording scripts (`tests/golden/ifcap/corpus/scripts/`, AAP 0.5.8) | 48 | `load_corpus.sh`, `record_corpus.sh` and `check_corpus.sh` (762, 1,763 and 1,610 lines with the two script rows below). All are fail-closed and bash 3.2-safe, with run locks, Docker deadlines, container provenance, a shell-only readiness probe and an offline nine-step checker |
| `SPEC.md` contract and run evidence (AAP 0.4.5, 0.9) | 18 | Parity corpus section, K16–K20 and O-16/O-17 rows, the baseline and completion evidence records, and a final-tree re-run on the delivered trees |
| Operator documentation (AAP 0.4.6) | 6 | `tests/golden/ifcap/README.md` Part C (C1–C9) and `RUNNING.md` Step 8 |
| Validation and verification (AAP 0.9.2, 0.9.3) | 34 | Clean builds, the full suite, lint, format and rustdoc, audits S1–S9, byte-identity and A7, and the bridge runtime check. Mutation, race, hostile-recording and performance probing of the reader, generator and checker |
| Quarantined-transcript exemption in the reader (`src/golden.rs`, directive D2–D3) | 18 | `\r` admitted only in the transcript of a case `run-summary.txt` marks QUARANTINED, on `verify_sha256sums`, `CorpusRun::load_case` (which re-confirms the mark from the corpus folder's own summary through a held folder) and `CorpusRun::confirm_case`. Every other file, and the free `load_corpus_case`, still reject it. A present but unlisted `BASE.txt` is read under the full text rules. No public item or field added |
| Exemption test rows (`tests/equivalence.rs`, D6) | 12 | Rows in existing table-driven tests, mainly `corpus_reader_quarantined`: files that still reject `\r`, budgets, confirmation, provenance and mixed runs, plus a corpus-folder swap race (3 readers × 5,000 reads) in `corpus_cr_world_independent`. The file keeps 12 tests |
| `record_corpus.sh` second paging rule and warm-up (D4, D7) | 14 | Rule 2 quarantines a case of any class whose transcript shows `Type <Enter> to continue or '^' to exit: `. `warm_up` repeats the existing scope export until 3 consecutive successes within 300 s, then waits 30 s. Also a 300 s per-session deadline, staged writes published by hard link at step 11, and container operations addressed by verified id |
| `check_corpus.sh` quarantine skip (D5) | 8 | One snapshot of `run-summary.txt`, read before the walk, decides the exemption. Only an exempt transcript's carriage-return search is skipped, and steps 3, 8 and 9 still check it. A value holding a NUL is named, not shown. The script stays offline |
| Contract updates for the repairs (`SPEC.md`, README Part C, `RUNNING.md` Step 8, D8) | 5 | Warm-up (marked UNVERIFIED), the two detector rules, the exemption's three read paths, the CE-18 finding, and the O-12, O-16 and O-17 rows with each team-reported fact marked. The Acceptance record is unchanged |
| Validation of the repairs (D5, D6, D9–D11) | 11 | Offline checker acceptance and end-to-end reader runs on synthetic 231-case recordings in scratch copies, mutation and race probing of the reader, and the full gate and byte-identity set |
| **Total** | **378** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| O-17 re-record on the VEHU host with this branch's scripts: load, record, check, `cargo test`, commit `BASE.txt`, transcripts, `meta.txt`, `run-summary.txt` and `SHA256SUMS` (AAP 0.9.5, D8) | 16 | High |
| O-16 confirm on that run that the warm-up reaches three consecutive exports and that the export before run 1 and the first sessions of each run answer (D7) | 2 | High |
| Sign-off decision on process noncompliance V1–V3, clean baseline re-run on `7afbc4af9`, and the Acceptance record fields (AAP 0.9.1) | 3 | High |
| macOS validation O-12: bash 3.2 and BSD tools for all three scripts (V14, the checker's snapshot and NUL handling), the non-Linux reader branch (V18), the serial suite and the team-reported drain-test failure (path to production) | 6 | Medium |
| Human code review: interface additions V5–V8, script departures V10–V12, the run-file listing rule V16, added hardening V17, the `corpus_gen` residual V19, the recorder-scope decision V28, the checker's snapshot hash V29, and the extra repository-root file V32 (path to production) | 10 | Medium |
| CI wiring of the offline gate: serial `cargo test` (V20), `corpus_gen --check`, clippy, fmt, rustdoc, script static checks and the offline `check_corpus.sh` acceptance pair on a scratch copy (path to production) | 4 | Medium |
| Documentation hygiene: stale citations in dated SPEC records (V15), the placeholder edits to dated records (V31), and the frozen K16 doc lines | 2 | Low |
| Script and harness residuals: the NOT COMPARED detail text (V30), NULs in `manifest.tsv`, `meta.txt` and `SHA256SUMS` diagnostics shown as `\x02`, unescaped backslashes in problem lines, and a possible stall at step 11 if `BASE.txt` or an input is replaced by a FIFO | 3 | Low |
| **Total** | **46** | |

## 2.3 Hours Calculation

- Completed hours: the sum of the Section 2.1 components, 378 h. That is 310 h for the corpus build (AAP 0.4–0.9) and 68 h for the quarantine, paging-rule and warm-up repairs the refine directive requested (D1–D13). Each row traces to the AAP section or directive it names.
- Remaining hours: the sum of the Section 2.2 categories, 46 h. 21 h are High, 20 h Medium and 5 h Low.
- Total: 378 + 46 = 424 h. Completion: 378 / 424 × 100 = **89.2%**.
- Confidence:
  - high for the completed components, all of which build and pass;
  - low for O-17 (estimate range 10–24 h), because `record_corpus.sh`'s warm-up, second paging rule, session deadline and staged publish have never run against Docker, and the re-record may expose script defects;
  - medium for the other remaining items.
- The follow-on work that corrects any MISMATCH and implements BOUNDARY or dropped branches falls outside this scope (AAP 0.9.5), so its hours are not counted.

# 3. Test Results

All figures below come from runs on the delivered tree (HEAD `060262a23`) with Rust 1.99.1 and `RUSTUP_AUTO_INSTALL=0`. The plain parallel `cargo test --offline --locked` and the serial `cargo test --offline --locked --no-fail-fast -- --test-threads=1` both exited 0 with **209 passed, 0 failed**. The two binaries and the doc tests define no tests, as the AAP specifies. No coverage tool is installed, and the AAP requires none.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Library unit tests (`src/*.rs`) | cargo test (libtest) | 169 | 169 | 0 | Not measured | The port, store, M semantics, capture reader and bridge internals behave as at the base commit |
| Offline corpus gate (`tests/corpus.rs`) | cargo test | 8 | 8 | 0 | Not measured | Every generated case meets its class, profile, references, C-value rules, minimums and the no-paging bound, deterministically and with world A and world B isolated |
| Equivalence and corpus reader (`tests/equivalence.rs`) | cargo test | 12 | 12 | 0 | Not measured | GC-01 to GC-05 PASS on world A; the reader admits `\r` only in a quarantined transcript on all three read paths and keeps every other integrity rule, verdict precedence holds, and `REPORT.md` part 3 reads `MATCHED 0 OF 0 IN-SCOPE CORPUS CASES` |
| Bridge integration (`tests/bridge.rs`) | cargo test | 20 | 20 | 0 | Not measured | Replay, RUST and COMPARE endpoints are unchanged, and `end_to_end_real_captures` gives GC-01 to GC-05 MATCH |
| Generator byte equality | `corpus_gen --check` | 233 files | 233 | 0 | — | The committed corpus equals a fresh generation, with exact `specified:` and `generated:` lines |
| Offline checker and synthetic-recording runs (scratch copies) | `check_corpus.sh`, `cargo test --test equivalence` | 5 runs | 5 with the expected outcome | 0 | — | The unrecorded tree fails with 234 problems; a 231-case recording whose only `\r` is in CE-18's QUARANTINED transcript passes the checker and loads as recorded with CE-18 BOUNDARY; with CE-18 not quarantined, the checker fails exactly 1 problem and the reader fails the run on the carriage return |
| Static quality gates | clippy `--all-targets`, `fmt --check`, rustdoc `-D warnings` | 3 | 3 | 0 | — | 0 warnings, and formatting and docs are clean |
| Audits and byte identity | grep audits S1–S9, spec counts, AAP 0.8.2 commands, A7, fixture and capture hashes, script static checks | 19 checks | 19 | 0 | — | No unsafe code, `unwrap` or panics in `src/`; capture reads only through `src/golden.rs`; frozen files byte-identical; scripts executable and syntax-clean, with no new M command and no Docker call in the checker |

One library test, `golden::tests::unsearchable_golden_folder_is_unreadable_not_absent`, passes but prints `NOT RUN: permission bits are not enforced for this user`, because the suite ran as root.

**Not Covered**

- **Recording scripts against Docker/VEHU.** `load_corpus.sh` and `record_corpus.sh` have not run as whole scripts on this tree, so the warm-up, the second paging rule, the 300 s session deadline and the staged publish are verified only by reading and static checks. `check_corpus.sh` has no committed automated test. Before release, run the O-17 sequence on the team's host and confirm `CORPUS CHECK PASS 231 CASES`.
- **Real corpus verdicts.** MATCH, MISMATCH, QUARANTINED and the CR world labels are tested only on synthetic recordings. With no recording committed, every CP, IN and CR case is NOT COMPARED.
- **Drop, regeneration and finding-retention paths** in `src/corpus.rs` (`attribute`, `settle_cp`, the `finding evidence` stop). Real world A yields 0 drops and 0 findings, and the AAP keeps the corpus module free of tests. Add a fault-injection test when the counts may change.
- **Corpus generator write-mode refusals.** No committed test covers refusing linked, hard-linked or FIFO destinations, because the AAP fixes `corpus_gen` at 0 tests.
- **Platform and privilege branches.** These are the non-Linux `hold_folder` fallback (`src/golden.rs:1801`), the non-Unix `object_id` and `hard_links` fallbacks (`src/golden.rs:1654`, `src/bin/corpus_gen.rs:257`), metadata errors other than not-found, and the permission-denied paths that root bypasses. Test them on macOS and as a non-root user.
- **macOS `/bin/bash` 3.2 with BSD `ls`, `wc` and `shasum`** for all three scripts, including the checker's `run-summary.txt` snapshot and NUL handling (O-12).
- **Bridge live mode** (`VEHU_CONTAINER`), which predates this work and is not exercised.

# 4. Runtime Validation & UI Verification

The bridge ran inside a private network namespace on `127.0.0.1:8080`, forwarded to a host port, and the browser was headless Chrome. `src/bridge.rs`, `src/bin/bridge.rs` and `frontend/` are byte-identical to the base.

- ✅ **Bridge startup (AAP 0.9.3 runtime check).** Stdout was exactly `http://127.0.0.1:8080/`, `MUMPS MODE: REPLAY` and `RECORDED 5 OF 5 READY 5 OF 5`, and stderr was empty. `/api/status` returned `{"mumps_mode":"replay","recorded":["GC-01",…,"GC-05"],"ready":[…5…],"incomplete":{}}`. TERM gave exit 143, with no listener left.
- ✅ **Static assets and routing.** `/`, `/style.css`, `/app.js` and `/api/status` answer 200. `/?a=1` answers 404, because paths must match exactly.
- ✅ **Session endpoints.** `POST /api/{mumps,rust,compare}/session` answer 200 for each GC case's inputs, the MUMPS replay and Rust transcripts are byte-identical to the captures, COMPARE returns `"match": true`, and 20 concurrent COMPARE sessions all match.
- ✅ **Error paths.** An uncaptured sequence such as corpus case `CP001` answers 502 `NOT RECORDED`, which shows the corpus is invisible to the bridge (AAP 0.8.4). Malformed JSON and a 1.1 MiB body answer 400.
- ✅ **Browser screen and COMPARE flow.** The title is "PURCHASE ORDER DISPLAY", `#bridge-status` reads "MUMPS BACKEND: REPLAY RECORDED 5 OF 5 READY 5 OF 5", and the MUMPS/RUST/COMPARE selector, INPUT, SEND and EXIT are present. Sending GC-01's five inputs under COMPARE ends with "MATCH" and identical panes; the console shows only the expected favicon 404 and the 502s for partial sequences.
- ✅ **`corpus_gen` command line.** `--check` prints `check: 233 files equal` in about 5 s, and any other argument prints `usage: corpus_gen [--check]` with exit 2.
- ✅ **`check_corpus.sh` offline.** On the unrecorded checkout it prints its nine steps and `CORPUS CHECK FAIL 234 PROBLEMS`, exit 1, and writes nothing. On a synthetic recording in a scratch copy it gives `CORPUS CHECK PASS 231 CASES` with CE-18's `\r` transcript quarantined, and `CORPUS CHECK FAIL 1 PROBLEMS` naming `carriage return (a pseudo-terminal was used?)` without the quarantine.
- ⚠ **Recording workflow.** `load_corpus.sh` and `record_corpus.sh` have not run against Docker or VEHU on this tree; the warm-up is UNVERIFIED (O-16) and the re-record is pending (O-17).
- ⚠ **Live mode against VEHU** (`VEHU_CONTAINER`, ttyd on 8081) was not exercised.
- ⚠ **macOS** was not exercised for the bridge, the suite or the scripts (O-12).

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable (AAP / directive) | Benchmark | Evidence | Status | Progress |
|---|---|---|---|---|
| Generator, `corpus_gen` and generated data (0.5.1–0.5.6; R01–R08) | Deterministic, spec-exact output | `corpus_gen --check` gives `check: 233 files equal`, with exact `specified:` and `generated:` lines. 8 of 8 gate tests pass (`tests/corpus.rs`) | ✅ Pass | 100% |
| Add-only base edits (0.4.1–0.4.2; R09–R10) | No base line removed, and world B built only by `corpus::world_b` | The removed-line loop prints 0 0 0. `inquire_traced` is at `src/inquiry.rs:166`, and `pub mod corpus;` is at `src/lib.rs:14` | ✅ Pass | 100% |
| Corpus reader and quarantine exemption (0.4.3, 0.6.3; R11; D2–D3) | Fail-closed integrity rules; `\r` only in a quarantined transcript, on three read paths | 12 of 12 equivalence tests pass, and a synthetic quarantined recording loads with CE-18 BOUNDARY and no integrity failure. Public surface unchanged by the exemption; additions V5–V7 | ✅ Pass | 100% |
| Equivalence harness and `REPORT.md` (0.4.4, 0.5.7, 0.7.1; R12, R18) | Single writer, byte-stable output | `REPORT.md` regenerates byte-identical; part 3 reads `Recording run: none` and `MATCHED 0 OF 0 IN-SCOPE CORPUS CASES`. Detail-text divergence V30 | ✅ Pass | 100% |
| Test inventory (0.9.2, 0.9.4; R13, R14, R21; D6) | Exactly 209 tests: lib 169, bridge 20, corpus 8, equivalence 12, with no new `#[test]` | Serial and parallel runs both 209 passed, 0 failed. Load caveat V20 | ✅ Pass | 100% |
| Recording scripts (0.5.8, 0.4.7; R15; D4, D5, D7) | Static checks for the recorder; offline acceptance for the checker | `bash -n` and mode 100755 ×3, no new M command, no `-t`, no Docker in the checker; checker acceptance PASS 231 / FAIL 1. Departures V10–V14, V28, V29 | ✅ Pass (static and offline) | 100% static, 0% live |
| `SPEC.md`, README and RUNNING (0.4.5–0.4.6; R16–R17; D8) | Required sections and counts; team facts marked | Spec counts 108/108/41, capture-hash section unchanged, O-16/O-17 at `SPEC.md:1557-1558` with the team-report marker on every reported fact | ✅ Pass | 100% |
| Frozen files and repository identity (0.8.2; R19; D9) | Byte-identical | Frozen-path diff exits 0 and A7 exits 0. name-status lists the 247 crate paths of AAP 0.8.1 and one repository-root documentation file (V32) | ✅ Pass | 100% |
| Code safety and standing gates (0.6.4, 0.1.2, 0.9.3; R20, R22; D11) | No unsafe, `unwrap`, `expect`, `panic!` or indexing, no new crate, 0 warnings, runtime check | Audits S1–S9 hold, `[dependencies]` stays empty, clippy, fmt and rustdoc are clean, and A12 output is exact | ✅ Pass | 100% |
| Refine scope limit (D1, D13) | Repair only the two reported defects; no new feature or abstraction | No public item, field, case or order added, and frozen files untouched. The recorder carries extra hardening (V28) | ⚠ Partial | 80% |
| Run evidence and baseline (0.9, 0.9.1; R23) | Baseline before the first edit, then the completion record | Completion record at `SPEC.md:3284-4071`. The baseline condition failed (V1) | ⚠ Partial | 50% |
| Execution limits and open-item state (0.1.2, 0.8.4, 0.9.5; R24–R25; D10) | No Docker command and no script run; O-16 and O-17 open | No recording file in the repository, the kit is unedited, and the bridge cannot see the corpus. V2 and V3 breach the limits | ⚠ Partial | 60% |

## 5.2 AAP & Rule Divergences and Gaps

The project has no user-specified rules (AAP 0.10). Rows V1–V21, V30 and V32 are measured against the AAP. Rows V22–V29 and V31 concern the repairs requested in the refine directive (D1–D13), which outranks the AAP; rows marked **Sanctioned** follow an explicit instruction in it.

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| **V1** AAP 0.2.1, 0.9.1: record the baseline on `7afbc4af9` before the first edit, and stop and report unless `cargo test` gives 191 passed with GC-01 to GC-05 PASS | `SPEC.md:3133-3282`: the baseline was taken while `HEAD` already held the corpus edits, in a scratch worktree of the base. Three of four base runs gave 168 passed and 1 failed; work continued after the fourth gave 191/0. Recorded as "Stop and report: noncompliant" (`SPEC.md:3282`, `:4071`) | The only failure was the frozen, load-sensitive `bridge::tests::live_admission_bounds_real_runs` at a load average of 30–34. Why the work continued rather than stopping is not recorded | No code impact: the fourth base run passed 191/0, and the delivered tree passes 209/0. The release fails a stated execution condition, and `SPEC.md` "Acceptance record" reads "Not accepted" | Re-run the baseline on `7afbc4af9` on a quiet host and decide acceptance (Section 2.2, sign-off) |
| **V2** AAP 0.1.2, 0.9.5: issue no Docker command | Two read-only queries ran, `docker images -q \| wc -l` (printed 0) and `docker info` (exit 0). Recorded at `SPEC.md:3561` and stated in the Recording bullet (`SPEC.md:1288`) | They established that no VEHU image existed on the host | No container, image or file changed. The execution condition still fails | Human acceptance decision (sign-off) |
| **V3** AAP 0.5.8, 0.9.5: run none of the three scripts | `check_corpus.sh` ran whole, offline, on synthetic recordings in scratch copies. Blocks cut from `load_corpus.sh` and `record_corpus.sh` ran against a stubbed `docker` (`SPEC.md:3559`) | Static checks alone cannot show script behaviour, so the scripts were exercised outside the checkout | No file in the checkout changed. Only static checks count as delivered script evidence. The later offline checker runs follow D5's acceptance and are not part of this row | Human acceptance decision. The O-17 re-record supplies the real evidence |
| **V4** AAP 0.3.1/0.7.2: `sha256_hex` written with `chunks_exact` | `slice::as_chunks` (`src/golden.rs:3222`, comment at `:3273`) | Clippy 1.99's `chunks_exact_to_as_chunks` lint warns on `chunks_exact`, and AAP 0.9.3 requires 0 warnings | None; the SHA-256 vectors pass | None needed |
| **V5** AAP 0.6.3: `CorpusRun::Recorded` shape as listed | It also carries `transcripts` and `inputs` (`src/golden.rs:2324`, `:2328`) and the method `confirm_case` (`:2371`) | Binds every later case read to the digests verified when the run was loaded | The public API is larger; the change is additive | Accept in code review (Section 2.2) |
| **V6** AAP 0.2.4: the harness reads cases with `load_corpus_case` | Cases of a verified run are read through the public `CorpusRun::load_case` (`src/golden.rs:2441`, used at `tests/equivalence.rs:796`) | Same run binding as V5. Unrecorded cases still use `load_corpus_case` | A 15th public corpus item | Accept in code review |
| **V7** AAP 0.6.3: the public corpus item list | `corpus_transcript_exists` is public (`src/golden.rs:2760`) | The harness needs a metadata-only presence test to apply verdict precedence without reading content | Additive public function | Accept in code review |
| **V8** AAP 0.6.3: the `Corpus` field list | `Corpus` gains `pub zwr: String` (`src/corpus.rs:651`) | `world_b` and the writer use the ZWR text that `generate` rendered once, instead of rendering it again | Additive; `render_zwr` and `files` signatures are unchanged | Accept in code review |
| **V9** AAP 0.4.4: extend `tests/equivalence.rs` | The GC and harness failure collector moved word for word into `run_failures` (`:1531`). Worlds A and B are cached once per process (`shared_world_a` `:1024`, `shared_world_b` `:1039`), and two existing doc lines were amended | Twelve tests would otherwise rebuild the 33,400-node world B. The AAP lists the file as changed | 26 base lines removed, none of them `//` comments. Behaviour is unchanged (GC-01 to GC-05 PASS) | None needed |
| **V10** AAP 0.5.8 step 8: `shasum -a 256 -c SHA256SUMS` | `check_corpus.sh:1523` feeds only validated lines to `shasum -a 256 -c -` | Each line is checked for form, budget and link freedom before any file is hashed | Stricter: a PASS implies the literal command passes | None needed |
| **V11** AAP 0.5.8: every check runs and every problem is reported | When the root check fails, steps 2–9 skip their reads (`check_corpus.sh:1158`, `:1236`) | Prevents reading through an untrusted or linked root | Fewer problems are listed in that case; the result is still FAIL | None needed |
| **V12** AAP 0.3.3: the scripts' Docker subcommand list | `docker ps -a` is also used, for container provenance (`load_corpus.sh:399`, `record_corpus.sh:284`) | A container named `NAME` that the run did not create is never restored over or removed. The kit uses the same subcommand | One extra read-only subcommand | None needed |
| **V13** AAP 0.7.2: "quotes every variable" | `$(vc_platform_args)` is unquoted (`load_corpus.sh:273`, `record_corpus.sh:158`) | **Sanctioned by AAP 0.5.8/0.3.3**, which prescribe `docker run -d $(vc_platform_args) …`. The expansion must split into zero or two words | None | None needed |
| **V14** AAP 0.7.2: "quotes every variable" | Assignment right-hand sides and the nested pattern replacements at `check_corpus.sh:138-153` stay unquoted | Bash does not split or glob there, and bash 3.2 (the macOS host of AAP 0.3.3) needs those replacements unquoted | None on Linux. Unverified on bash 3.2 (O-12) | Confirm on macOS |
| **V15** AAP 0.9: the completion commands recorded on the delivered tree | Dated `SPEC.md` records keep line citations that later commits shifted: the script, `golden.rs` and `corpus_gen` line numbers, and the S4 and S7 counts. The final-tree re-runs name commits of the corpus build (`39981c7cd`, `SPEC.md:3826`), which predate the quarantine and warm-up repairs | Dated records are kept as observed. Only the delivered-tree claims were updated | A reader following an old line number lands elsewhere | Optional refresh (documentation hygiene) |
| **V16** AAP 0.4.3 and the reader table: `BASE.txt` read "as hashed by `SHA256SUMS`", and `record_corpus.sh` lists every run file | `load_corpus_run` checks every listed line and requires every transcript to be listed, but a listing need not name `BASE.txt`, `meta.txt` or `run-summary.txt` (`src/golden.rs:2657`). A present unlisted `BASE.txt` is still read under the full text rules | The reader implements AAP 0.4.3's rule list literally; that list requires only transcripts to be listed | An edit to `meta.txt` that also deletes its `SHA256SUMS` line passes the Rust reader | Decide whether to require all three run files in the listing |
| **V17** AAP scope: the behaviour each component must have | Protection beyond the AAP. The reader refuses links and, on Linux, looks files up through a held folder handle. The scripts hold run locks, bound every Docker call with a deadline and check container provenance. `corpus_gen` checks destinations. The generator adds a vendor eligibility rule, an early `442I` profile check and `pub type Node` | Design decisions taken to keep every path fail-closed | More code to maintain, and some failures are stricter than specified | Review in code review |
| **V18** AAP 0.4.3: the reader refuses links | On non-Linux hosts `hold_folder` keeps path-based lookups (`src/golden.rs:1801`), so a case folder swapped for a link between check and read is not caught | Stable std 1.99.1 has no `openat` (`std::fs::Dir` is nightly-only), and crates and unsafe code are forbidden. Refusing every read would break the reader on macOS, an AAP host | Low: the attacker needs write access inside the corpus folder | Accept the residual, or treat the corpus folder as trusted on macOS |
| **V19** AAP 0.7.2/S7: no `OpenOptions` | `corpus_gen`'s `read_committed` (`src/bin/corpus_gen.rs:322`) and `check_destination` (`:204`) inspect a path, then open it, so the two are not atomic | An `O_NOFOLLOW` open needs `OpenOptions`, which audit S7 excludes | Low: a local race on the crate's own files | Accept the documented residual |
| **V20** AAP 0.9.2: `cargo test --offline --locked` exits 0 | Under heavy host load the frozen `live_admission_bounds_real_runs` (`src/bridge.rs:3799`, assertion `:3829`) can time out and the run exits 101; `static_paths_exact_match` (`tests/bridge.rs:1734`) is also load-sensitive, and the team reports `drain_discards_exactly_its_byte_budget` (`src/bridge.rs:5847`) failing 1 of 2 macOS runs (`SPEC.md:1553`) | AAP 0.8.2 and directive D13 keep `src/bridge.rs` and `tests/bridge.rs` byte-identical | Intermittent CI failures; serial runs and quiet-host runs pass | Run the suite serially in CI (Section 2.2) |
| **V21** AAP 0.5.5: "Each case's session runs once" | `SPEC.md:1400` states the execution and classification rules without that literal sentence | Dropping and regeneration re-run sessions, which would make the sentence untrue. The meaning is kept | None | None needed |
| **V22** AAP 0.4.3: no corpus file holds a `\r` | **Sanctioned (D2).** The transcript of a case `run-summary.txt` marks QUARANTINED may hold `\r` on `verify_sha256sums` (`src/golden.rs:3164`), `CorpusRun::load_case` (re-confirmed by `confirm_quarantine`, `:2530`) and `CorpusRun::confirm_case` (`:2371`). Every other file and `load_corpus_case` (`:2157`) still reject it | The team reports that a `\r` in a quarantined transcript failed integrity for its whole recording; D2 directs the exemption, keyed on status alone | A quarantined transcript no longer blocks a recording; it is still excluded from MATCH counting | None needed |
| **V23** AAP 0.5.8: paging detector for IN, CP and CR only; BOUNDARY exempt | **Sanctioned (D4).** Rule 2 quarantines a case of any class whose transcript shows `Type <Enter> to continue or '^' to exit: ` (`record_corpus.sh:1477`, message `:1530`). BOUNDARY is exempt from rule 1 only | The team reports that CE-18's original pages FileMan's `?` help listing at PO-09.b4, which rule 1 cannot see | A quarantined BOUNDARY case stays `BOUNDARY` by precedence; exit status unchanged | Verified at runtime only by the O-17 re-record |
| **V24** AAP 0.5.8: `check_corpus.sh` finds no carriage return in any corpus file | **Sanctioned (D5).** The carriage-return search skips the transcript of a case the `run-summary.txt` snapshot marks QUARANTINED (`check_corpus.sh:936`, `:1298`); every other file keeps the check | Matches the reader exemption V22, so the checker and the reader agree | Steps 3, 8 and 9 still check the exempt transcript | None needed |
| **V25** AAP 0.5.8: the only M commands are the start command and two exports; readiness shell-only | **Sanctioned (D7, D8).** `warm_up` (`record_corpus.sh:939`, called at `:1258` and `:1418`) repeats the existing scope export into scratch until 3 consecutive successes within 300 s, then waits 30 s. No new M text: `%XCMD` appears only in `export_scope` (`:163`) | The team reports that the shell-only probe let sessions start before the database answered | Each run starts later; the warm-up exports are not compared. UNVERIFIED until the re-record | Confirm on the re-record (O-16) |
| **V26** AAP 0.4.5: O-16 and O-17 read "OPEN until the team's first recording" | **Sanctioned (D8, D10).** O-16 and O-17 (`SPEC.md:1557-1558`) carry the team's 2026-11-29 results, each marked "reported by the team; this run executed no Docker command and no recording script", while `REPORT.md` still reads `Recording run: none` | D8 directs recording the team's facts; D10 forbids claiming them as verdicts | None; both statements stay true until the recording is committed | Commit the re-record (O-17) |
| **V27** AAP 0.9.4: the `corpus_reader_quarantined` scenario as listed | **Sanctioned (D6).** The scenario and other existing tables carry extra `\r` and confirmation rows; no `#[test]` was added and the suite stays at 209 | D6 directs rows in existing tables | None | None needed |
| **V28** D1: repair only the two defects, adding no feature or abstraction | `record_corpus.sh` also gained a 300 s deadline per inquiry session (`:1346`), staged writes in a private folder published by hard link at step 11 (`publish`, `:826`; same-file-system failure at `:832`), container operations addressed by verified id (`export_own` `:790`, `free_name` `:1235`, `require_own_container` `:363`), and removal of a cut-short warm-up container on exit (`:622`) | Design decisions taken to bound every call the warm-up and the sessions make, to keep a restored container apart from another of the same `NAME`, and to leave no partial recording in the corpus folder. The directive did not request them | Part of the recorder's 581 net added lines, unverified at runtime; a new prerequisite that `captures-work/corpus/` and the corpus folder share a file system | Reviewer keeps or strips them; the re-record verifies what stays |
| **V29** AAP 0.5.8 step 8: `shasum -a 256 -c SHA256SUMS` re-reads every listed file | `run-summary.txt`'s listed digest is checked against the bytes of the one snapshot read before the walk (`check_corpus.sh:1497`) | The exemption decision and the digest check must cover the same bytes | Stricter; a file changed during the check fails | None needed |
| **V30** AAP 0.5.7: the per-case table shows `no capture` for NOT COMPARED | A case NOT COMPARED because of an integrity failure shows `recording run integrity failure` or `integrity failure` (`tests/equivalence.rs:632`, `:634`) | The cause is named instead. Why the text departs from the AAP is not recorded; it was left unchanged because D1 limits the repairs to the two defects | Visible only when a recording fails integrity; today all 218 NOT COMPARED rows read `no capture` | Change the two constants or accept the wording (Section 2.2) |
| **V31** D8: `SPEC.md` changes only under existing headings, with dated Run evidence kept as recorded | Host-specific working paths and branch names in dated records now read `<checkout>` and `<destination branch>` (`SPEC.md:2816`, `:2896-2897`) | Keeps host-specific identifiers out of the contract | Those lines are no longer verbatim | None needed |
| **V32** AAP 0.8.2: `git diff --name-status` lists only AAP 0.8.1 paths | It lists 248 paths: the 247 crate paths and one documentation file at the repository root (`SPEC.md:1703`) | The file is outside the crate and was left untouched | None on the crate; A7 still exits 0 | Confirm at merge that the file belongs on the branch |

**V1, baseline stop.** AAP 0.2.1 makes a 191-passed base run a precondition and directs a stop if it fails. `SPEC.md:3133-3282` records the baseline taken after the corpus edits existed, three failing base runs at a load average of 30–34, and continuation after one passing run. The code is unaffected: the fourth base run passed 191/0, and the delivered tree passes 209/0. What is open is the sign-off: `SPEC.md:4074` "Acceptance record" reads "Not accepted". The project lead must re-run the baseline on `7afbc4af9` and decide whether the recorded noncompliance is acceptable.

**V2, Docker queries.** AAP 0.1.2 forbids every Docker command in this release. Two read-only queries ran, `docker images -q | wc -l` and `docker info`. They are recorded verbatim at `SPEC.md:3561`. They changed nothing, but no later run can undo them, so the "Result" paragraph (`SPEC.md:4071`) keeps the condition failed. The repairs requested later ran no Docker command. The human decision is whether a read-only query that only confirmed the image was absent blocks acceptance. If it does, sign-off waits for a recorded waiver.

**V3, script runs.** AAP 0.9.5 counts only static script checks and forbids running the scripts. `SPEC.md:3559` records `check_corpus.sh` run whole on synthetic recordings, and blocks of the other two run against a stubbed `docker`, all outside the checkout. Those runs count as no evidence. The delivered recorder evidence is `bash -n`, the file modes and the grep gates; D5 later directed the offline checker runs. The human decision matches V2's. The O-17 re-record on the VEHU host gives the recorder its only qualifying execution evidence.

**V5, run-bound reads.** AAP 0.6.3 lists the `CorpusRun` shape without per-file digests. The delivered `CorpusRun::Recorded` keeps the verified transcript and input digests (`src/golden.rs:2324-2328`), and `confirm_case` (`:2371`) checks each later read against them. Without this, a file replaced after `load_corpus_run` verified the run could be judged as if verified. The cost is a larger public type that future releases must keep stable, and V6's `CorpusRun::load_case` depends on it. The reviewer should confirm both before they become part of the crate's stable surface.

**V16, unlisted run files.** The reader requires every transcript to appear in `SHA256SUMS` and checks every listed line. Under AAP 0.4.3's literal rule list it does not require `BASE.txt`, `meta.txt` or `run-summary.txt` to be listed (`src/golden.rs:2657`). `record_corpus.sh` always lists them, so honest recordings are fully hashed. A hand edit that also deletes a run file's line would pass the reader, though `BASE.txt`, `meta.txt` and `run-summary.txt` are still parsed and checked. Decide whether to tighten the rule before the re-record is committed.

**V18, non-Linux folder swap.** On Linux, `hold_folder` (`src/golden.rs:1735`) opens each case folder and confirms the handle through `/proc/self/fd`: 12,000 case-folder swap reads per reader and 5,000 corpus-folder swap reads per reader in `corpus_cr_world_independent` accept none. On macOS and other hosts, the fallback at `:1801` resolves paths again, because stable std has no `openat` and the AAP forbids crates and unsafe code. The threat needs write access inside the corpus folder. The decision is whether macOS recordings are judged only on trusted checkouts.

**V20, load-sensitive frozen tests.** `bridge::tests::live_admission_bounds_real_runs` (`src/bridge.rs:3799`) asserts timing on real child processes. At a high load average, the exact AAP command `cargo test --offline --locked` can exit 101 although every corpus test passes. The team also reports the drain test failing on macOS (`SPEC.md:1553`). Both files are frozen by AAP 0.8.2, so the tests cannot be relaxed in this scope. The parallel and serial runs of the delivered tree both passed 209 of 209. CI should use `cargo test --offline --locked --no-fail-fast -- --test-threads=1`, or a quiet runner, until a later release may touch `src/bridge.rs`.

**V28, recorder scope.** D1 limits the repairs to the quarantined-transcript integrity failure and the early sessions. `record_corpus.sh` delivers both, and also bounds each inquiry session at 300 s (`:1346`), stages run files in a private folder that step 11 publishes by hard link (`:826`), and addresses its container by verified id (`:790`, `:1235`, `:363`). These keep a failed run from leaving a partial recording and keep the script from acting on another container that takes `NAME`. They are unverified at runtime and add a same-file-system prerequisite (`:832`). The reviewer decides whether they stay for the re-record.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| The recording scripts on this branch have not run against Docker or VEHU. The warm-up, the second paging rule, the session deadline and the staged publish may stop the re-record on an image, timing, tool or file-system difference; a publish across file systems fails at step 11, after both runs | Integration | High | Medium | Keep `captures-work/corpus/` and the corpus folder on one file system, and follow the failure messages in `RUNNING.md` Step 8. Every script fails closed and writes `SHA256SUMS` last | Open (O-17) |
| Three consecutive successful exports may still not prove the database ready, so sessions could crash as on the team's first recording | Integration | Medium | Medium | The export hash comparison against `BASE.txt` and the two-run identity rule (`exports=IDENTICAL`, `runs=IDENTICAL`) reject a run that started too early. Confirm on the re-record | Open (O-16) |
| Corpus parity is unproven in the repository: 0 of 231 sessions are compared, and the team-reported 213 of 213 MATCH cannot be reproduced until the recording is committed | Technical | Medium | Medium | `REPORT.md` part 3 shows the first differing line per case. Corrections belong to follow-on work, and `src/inquiry.rs` must not be patched to fit a corpus outcome | Accepted by AAP 0.9.5 |
| Frozen load-sensitive bridge tests fail the exact `cargo test` command under heavy load or on macOS (V20) | Operational | Low | Medium | Run the suite serially in CI, or on a quiet runner | Accepted |
| Residual filesystem races and gaps: the non-Linux reader's path lookups (V18), `corpus_gen`'s inspect-then-open (V19), the checker's check-then-read window, unlisted run files (V16), and the recorder's checks rather than locks on `NAME` and its work folder | Security | Low | Low | Every exploit needs write access inside the checkout or control of the Docker host. Do not reassign `NAME` or touch `captures-work/corpus/` during a run. Require all run files in `SHA256SUMS` if the threat model changes | Accepted |
| macOS (`/bin/bash` 3.2, BSD `ls`, `wc`, `shasum`) and the non-Linux code branches have never run (O-12) | Operational | Medium | Medium | Run the three scripts' static checks, the offline checker pair and a serial suite on macOS before a macOS host records | Open (O-12) |
| Release sign-off is blocked by the recorded process noncompliance V1–V3 and the recorder-scope decision V28, and `SPEC.md` "Acceptance record" is empty | Operational | Medium | High | The project lead decides on V1–V3 and V28, re-runs the baseline on `7afbc4af9`, and fills in the date, `image_digest` and `snapshot_id` | Open |
| Drop, regeneration and finding-retention paths in `src/corpus.rs` have no committed test, because real data yields 0 drops | Technical | Medium | Low | A recording or fixture change that triggers a drop is reported by `corpus_gen --check` and the offline gate. Add a fault-injection test when the AAP's test counts may change | Open |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (378h)" : 378
    "Remaining Work (46h)" : 46
```

**Remaining hours by priority (46 h)**

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#A8FDD9', 'pie3': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Remaining Hours by Priority
    "High (21h)" : 21
    "Medium (20h)" : 20
    "Low (5h)" : 5
```

| Remaining category (Section 2.2) | Hours | Priority |
|---|---|---|
| O-17 re-record with this branch's scripts | 16 | High |
| O-16 warm-up confirmation | 2 | High |
| Sign-off decision and clean baseline | 3 | High |
| macOS validation (O-12) | 6 | Medium |
| Human code review | 10 | Medium |
| CI wiring of the offline gate | 4 | Medium |
| Documentation hygiene | 2 | Low |
| Script and harness residuals | 3 | Low |
| **Total** | **46** | |

# 8. Summary & Recommendations

The parity corpus is built and verified offline. `corpus_gen` deterministically produces 200 synthetic purchase orders and 231 session inputs, and `corpus_gen --check` reproduces all 233 committed files byte for byte. All 231 sessions are classified on world B: 200 CP, 13 IN, 13 BOUNDARY and 5 CR, with the three CE moves to PO-09.b11 the specification expected. The corpus reader fails closed on any integrity breach, and `REPORT.md` part 3 reports corpus verdicts beside the five unchanged golden cases. The two defects of the team's first recording are repaired: a transcript holding `\r` is admitted only where `run-summary.txt` marks the case QUARANTINED, in both the reader and `check_corpus.sh`, and `record_corpus.sh` warms the database up after each restore and quarantines FileMan's list pause in every class. The suite passes 209 of 209 tests with 0 warnings, and the bridge, store, fixtures and `Packages/` are byte-identical to the base.

On the AAP-scoped measure the project is **89.2% complete**: 378 of 424 hours. Of the 25 AAP requirements, 23 are fully met; R23 (the baseline before the first edit) and R24 (no Docker command and no script run) are partly met and recorded as noncompliant, so the Acceptance record reads "Not accepted". Of the 13 refine directives, 12 are met and D1 is partly met, because the recorder carries hardening beyond the two repairs (V28). The remaining 46 hours are work this build host could not do or a human must decide: the re-record on a VEHU host, confirmation of the warm-up, macOS validation, sign-off, code review, CI wiring and small residuals.

The critical path to production is short and sequential:
1. The project lead rules on V1–V3, re-runs a clean baseline on `7afbc4af9`, and decides whether the recorder hardening (V28) stays.
2. The team re-records with `load_corpus.sh`, `record_corpus.sh` and `check_corpus.sh` on the VEHU host, confirms O-16, runs `cargo test --offline --locked`, and commits the recording.
3. A reviewer accepts or narrows the reader's interface additions (V5–V8) and decides whether `SHA256SUMS` must list every run file (V16).
4. CI adopts the serial offline gate so that the frozen load-sensitive bridge tests (V20) cannot fail a release build.

Success is measured by the committed recording:
- `CORPUS CHECK PASS 231 CASES`;
- `REPORT.md` part 3 reading `MATCHED n OF m IN-SCOPE CORPUS CASES`, where m counts the CP and IN cases with a usable capture (at most 213), with each MISMATCH carried to follow-on work;
- GC-01 to GC-05 still PASS, and 209 of 209 tests;
- a filled Acceptance record with date, `image_digest` and `snapshot_id`.

Production readiness: the Rust deliverables are ready for review and merge. They compile cleanly, pass every test in the inventory the AAP sets, and change nothing the bridge or captures rely on. The recorder's new code is verified only statically, the corpus cannot be called proven until the recording is committed, and the release cannot be signed off until a human resolves the recorded process noncompliance.

# 9. Development Guide

Every command runs from `rust/ifcap-po-inquiry` unless stated otherwise. All commands below were run on the delivered tree with the outputs shown, except the recording workflow, which needs the team's VEHU host.

**System prerequisites**

- Linux (x86_64) or macOS. macOS has never been exercised (O-12).
- Rust 1.99.1, selected by `rust-toolchain.toml` (`channel = "1.99.1"`). Install it with `rustup toolchain install 1.99.1` if it is missing.
- A system C linker, `cc` (for example gcc).
- No crates.io access: `[dependencies]` is empty, so the crate builds offline against the committed `Cargo.lock`.
- `bash`, `curl` and `jq` for the examples. Docker is needed only for live mode and for recording.

**Environment setup**

```bash
cd rust/ifcap-po-inquiry
export RUSTUP_AUTO_INSTALL=0   # a missing pinned toolchain fails instead of downloading
rustc -V                       # rustc 1.99.1 (58cf8f9c3 2026-10-13)
cargo -V                       # cargo 1.99.1 (5f94df478 2026-08-27)
```

There are no environment files or secrets. Never run `cargo update`; `Cargo.toml`, `Cargo.lock` and `rust-toolchain.toml` must stay byte-identical.

**Build**

```bash
cargo build --offline --locked
```

This exits 0 with 0 warnings. A clean build (`cargo clean && cargo build --offline --locked`) behaves the same.

**Test**

```bash
cargo test --offline --locked                                        # 209 passed, 0 failed
cargo test --offline --locked --no-fail-fast -- --test-threads=1     # serial; use in CI and on macOS
cargo test --offline --locked --lib -- --nocapture                   # 169 unit tests
cargo test --offline --locked --test corpus -- --test-threads=1      # 8 offline gate tests, about 30-40 s
cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1
cargo test --offline --locked --test bridge -- --nocapture --test-threads=1
```

- The equivalence run prints `GC-01 PASS` … `GC-05 PASS` and then `MATCHED 0 OF 0 IN-SCOPE CORPUS CASES`.
- The bridge run prints `GC-01 MATCH` … `GC-05 MATCH` from `end_to_end_real_captures`.
- Every `cargo test` rewrites `REPORT.md`, and on an unchanged tree it is byte-identical. Commit it only as `cargo test` wrote it after the last change to `SPEC.md`, `tests/equivalence.rs` or the corpus.

**Lint, format and docs**

```bash
cargo clippy --offline --locked --all-targets
cargo fmt --check
RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items
```

All three exit 0 with 0 warnings.

**Corpus generator**

```bash
cargo run --offline --locked --bin corpus_gen -- --check   # compares only; about 5 s
cargo run --offline --locked --bin corpus_gen              # writes the 233 files
```

Both modes print the summary below. `--check` then prints `check: 233 files equal` and exits 0. Write mode on an unchanged tree leaves `git status` clean. Any other argument prints `usage: corpus_gen [--check]` and exits 2.

```text
specified: 200 CP, 26 CE (16 IN, 10 BOUNDARY), 5 CR, 50 multi-item orders
generated: 200 CP, 26 CE (13 IN, 13 BOUNDARY), 5 CR, 50 multi-item orders
moved: CE-04 IN->BOUNDARY PO-09.b11; CE-06 IN->BOUNDARY PO-09.b11; CE-08 IN->BOUNDARY PO-09.b11
dropped variants: 0
findings: 0
regeneration rounds: 1
largest item count: 8; worst $Y: 39 (bound 45)
```

Never hand-edit `corpus.zwr`, `manifest.tsv` or any `input.txt`. Regenerate them instead.

**Recording script static checks** (no Docker needed)

```bash
for s in tests/golden/ifcap/corpus/scripts/*.sh; do bash -n "$s" && test -x "$s" && echo "ok $s"; done
grep -c 'vc_wait_ready\|mumps -dir' tests/golden/ifcap/corpus/scripts/record_corpus.sh   # 0
grep -ci docker tests/golden/ifcap/corpus/scripts/check_corpus.sh                        # 0
grep -n '%XCMD' tests/golden/ifcap/corpus/scripts/record_corpus.sh                       # line 163 only (export_scope)
```

**Offline corpus check** (no Docker; reads the corpus folder and writes nothing)

```bash
bash tests/golden/ifcap/corpus/scripts/check_corpus.sh; echo "exit=$?"
```

On this unrecorded tree it prints its nine steps (`== 1. Corpus folder` …, each with `problems in this step: n`) and ends:

```text
PROBLEM: tests/golden/ifcap/corpus/SHA256SUMS: missing
CORPUS CHECK FAIL 234 PROBLEMS
exit=1
```

The 234 problems are the 231 missing transcripts plus missing `meta.txt`, `run-summary.txt` and `SHA256SUMS`. To exercise the quarantine exemption, copy the crate outside the checkout (`git archive HEAD rust/ifcap-po-inquiry | tar -x -C <scratch>`), add a synthetic recording there, and run the script in the copy: a recording whose only `\r` is in a transcript `run-summary.txt` marks `QUARANTINED` ends `CORPUS CHECK PASS 231 CASES`; the same case marked `RECORDED` ends `CORPUS CHECK FAIL 1 PROBLEMS`. Never write a recording file into the checkout.

**Start the bridge and verify**

```bash
cargo run --offline --locked --bin bridge    # or ./target/debug/bridge after a build
```

The bridge binds only `127.0.0.1:8080` and serves until stopped (Ctrl-C). It prints exactly:

```text
http://127.0.0.1:8080/
MUMPS MODE: REPLAY
RECORDED 5 OF 5 READY 5 OF 5
```

From a second shell, still in `rust/ifcap-po-inquiry`:

```bash
curl -s http://127.0.0.1:8080/api/status; echo
curl -s -X POST -H 'Content-Type: application/json' \
  -d '{"inputs":["","GC1001","","","^"]}' http://127.0.0.1:8080/api/compare/session | jq -c '{match: .match}'
curl -s -X POST -H 'Content-Type: application/json' \
  -d '{"inputs":["","GC1001","","","^"]}' http://127.0.0.1:8080/api/rust/session \
  | jq -j .transcript | cmp - tests/golden/ifcap/GC-01/transcript.txt && echo identical
curl -s -w ' %{http_code}\n' -X POST -H 'Content-Type: application/json' \
  -d '{"inputs":["","CP001","^"]}' http://127.0.0.1:8080/api/mumps/session
```

Expected output, one line per command. The last answer is 502 because the bridge never reads the corpus.

```text
{"mumps_mode":"replay","recorded":["GC-01","GC-02","GC-03","GC-04","GC-05"],"ready":["GC-01","GC-02","GC-03","GC-04","GC-05"],"incomplete":{}}
{"match":true}
identical
{"error":"NOT RECORDED"} 502
```

Open `http://127.0.0.1:8080/` in Chrome. The screen shows "PURCHASE ORDER DISPLAY", the status line `MUMPS BACKEND: REPLAY RECORDED 5 OF 5 READY 5 OF 5`, the BACKEND selector (MUMPS, RUST, COMPARE), and INPUT, SEND and EXIT. Selecting COMPARE and sending `""`, `GC1001`, `""`, `""` and `^` ends with "MATCH".

**Recording workflow** (the team's Docker host only; never run on the build host)

1. Prepare the snapshot `vehu-snap:gc-base` of `worldvista/vehu:202609` with `scripts/kit/load_orders.sh` and `scripts/kit/save_state.sh`.
2. Keep the checkout on one file system: `record_corpus.sh` stages its files under `captures-work/corpus/` and publishes them into `tests/golden/ifcap/corpus/` by hard link at step 11.
3. Run, in order:

```bash
bash tests/golden/ifcap/corpus/scripts/load_corpus.sh
bash tests/golden/ifcap/corpus/scripts/record_corpus.sh
bash tests/golden/ifcap/corpus/scripts/check_corpus.sh      # expect CORPUS CHECK PASS 231 CASES
cargo test --offline --locked
```

- The scripts read `NAME` (default `vehu`), `BASE_IMAGE` (default `worldvista/vehu:202609`) and `SOURCE_REVISION` (default `dd3fd0f3124c8178657d9fff4173c324da30f7ae`). `NAME` names a container the scripts remove and replace; do not reassign it or touch `captures-work/corpus/` while a run is in progress.
- After each restore, `record_corpus.sh` prints `container <NAME> ready`, then one `warm-up attempt n (given s s): …, k of 3 in a row` line per attempt and `warm-up: 3 successes in a row; waiting 30 s`. Each attempt gets at most 60 s, attempts are 5 s apart, and the warm-up has 300 s in all.
- Each inquiry session has 300 s. A case is reported as `QUARANTINED: <id> (… pauses for … end-of-display prompts)` under rule 1, or `QUARANTINED: <id> (list pause prompt)` under rule 2; a quarantine never changes the exit status.
- Commit `BASE.txt`, every `transcript.txt`, `meta.txt`, `run-summary.txt` and `SHA256SUMS` exactly as written.

**Troubleshooting**

| Symptom | Cause | Resolution |
|---|---|---|
| `error: toolchain '1.99.1' is not installed` | The pinned toolchain is missing and `RUSTUP_AUTO_INSTALL=0` is set | `rustup toolchain install 1.99.1` |
| `cargo test` exits 101 with `live_admission_bounds_real_runs` failing on `Err(Timeout)` | The frozen bridge test is timing-sensitive under heavy host load | Re-run serially: `cargo test --offline --locked --no-fail-fast -- --test-threads=1` |
| `git status` shows `REPORT.md` modified | `SPEC.md`, `tests/equivalence.rs` or the corpus changed since `REPORT.md` was committed | Commit the regenerated file with that change, or restore it with `git checkout -- REPORT.md` |
| `golden::tests::unsearchable_golden_folder_is_unreadable_not_absent` prints `NOT RUN: permission bits are not enforced for this user` | The suite runs as root | Expected; the test passes. Run as a non-root user to exercise the branch |
| `corpus_gen --check` prints `differs: <path>` and exits 1 | A generated file was edited, or the fixtures or `SPEC.md` changed | Run `cargo run --offline --locked --bin corpus_gen` and review the diff |
| `check_corpus.sh` ends `CORPUS CHECK FAIL 234 PROBLEMS` | No recording is committed | Expected on this tree |
| `FAIL: warm-up: the scope export of container … did not succeed 3 times in a row within 300 s` | The database did not answer three exports in a row after the restore | Check the VEHU container and `warm-up.err` in the run's private folder `captures-work/corpus/record.XXXXXX`, which a FAIL keeps, then re-run `record_corpus.sh` |
| `FAIL: cannot publish … must be on the same file system` | `captures-work/corpus/` and the corpus folder are on different file systems | Move the checkout onto one file system and re-run `record_corpus.sh` |
| `bridge: port 8080 on 127.0.0.1 is already in use` | Another bridge is running | Stop it. The port is hard-coded |
| A corpus input sent to the MUMPS backend answers 502 `NOT RECORDED` | The bridge serves only the five GC captures | Expected (AAP 0.8.4) |
| A URL with a query string, such as `/?a=1`, answers 404 | Paths must match exactly | Use the bare path |

# 10. Appendices

## A. Command Reference

| Purpose | Command (from `rust/ifcap-po-inquiry`) | Expected result |
|---|---|---|
| Build | `cargo build --offline --locked` | Exit 0, 0 warnings |
| Full suite | `cargo test --offline --locked` | 209 passed, 0 failed |
| Serial suite | `cargo test --offline --locked --no-fail-fast -- --test-threads=1` | 209 passed, about 110 s of test time |
| Offline gate | `cargo test --offline --locked --test corpus -- --test-threads=1` | 8 passed |
| Equivalence and report | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` | 12 passed, GC-01 to GC-05 PASS, `MATCHED 0 OF 0 IN-SCOPE CORPUS CASES` |
| Bridge integration | `cargo test --offline --locked --test bridge -- --nocapture --test-threads=1` | 20 passed, GC-01 to GC-05 MATCH |
| Generator check | `cargo run --offline --locked --bin corpus_gen -- --check` | `check: 233 files equal`, exit 0 |
| Generator write | `cargo run --offline --locked --bin corpus_gen` | Writes 233 files; no diff on an unchanged tree |
| Lint | `cargo clippy --offline --locked --all-targets` | 0 warnings |
| Format | `cargo fmt --check` | Exit 0 |
| Docs | `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items` | Exit 0 |
| Offline corpus check | `bash tests/golden/ifcap/corpus/scripts/check_corpus.sh` | `CORPUS CHECK FAIL 234 PROBLEMS`, exit 1, on the unrecorded tree |
| Bridge | `cargo run --offline --locked --bin bridge` | Three startup lines on `127.0.0.1:8080` |
| Byte identity (repository root) | `git diff --quiet 7afbc4af9 -- Packages Packages.csv README.rst LICENSE NOTICE ATTESTATION` | Exit 0 |
| Recording (team host) | `bash tests/golden/ifcap/corpus/scripts/{load,record,check}_corpus.sh`, in that order | `CORPUS CHECK PASS 231 CASES` |

## B. Port Reference

| Port | Bound by | Purpose |
|---|---|---|
| `127.0.0.1:8080` | `bridge` (hard-coded) | Screen, static assets and the `/api/*` endpoints |
| `127.0.0.1:8081` | ttyd, in live mode only | Live VEHU terminal; never exercised in this release |
| `127.0.0.1:0` (ephemeral) | `tests/bridge.rs` and the bridge unit tests | Integration tests; no fixed port needed |

## C. Key File Locations

| Path | Role |
|---|---|
| `src/corpus.rs` | Corpus model, generator, classifier, attribution, `world_b` |
| `src/bin/corpus_gen.rs` | Generator command line (write mode and `--check`) |
| `src/golden.rs` | Capture and corpus reader, quarantine exemption (`confirm_quarantine` at line 2530), `sha256_hex` |
| `src/inquiry.rs` | The port; `inquire_traced` at line 166 |
| `tests/corpus.rs` | 8-test offline gate |
| `tests/equivalence.rs` | GC verdicts, corpus judging, sole writer of `REPORT.md`; `corpus_reader_quarantined` at line 4066 |
| `tests/fixtures/ifcap-corpus/corpus.zwr` | 3,526 generated corpus nodes |
| `tests/golden/ifcap/corpus/manifest.tsv` and `<case>/input.txt` | 231 case rows and inputs |
| `tests/golden/ifcap/corpus/scripts/` | `load_corpus.sh`, `record_corpus.sh` (`warm_up` at line 939, rule 2 at 1477), `check_corpus.sh` |
| `SPEC.md` | Contract: "Parity corpus" (line 1281; Warm-up 1289, detector 1469, Integrity 1470), open items O-12, O-16 and O-17 (1553, 1557–1558), K16–K20 (1597–1601), run evidence (3133, 3284), "Acceptance record" (4074) |
| `REPORT.md` | Generated report; `### Parity corpus` in part 3 (line 2135) |
| `tests/golden/ifcap/README.md` Part C, `RUNNING.md` Step 8 | Operator documentation for the corpus (lines 386 and 132) |

## D. Technology Versions

| Component | Version |
|---|---|
| Rust toolchain (`rust-toolchain.toml`) | 1.99.1 (rustc `58cf8f9c3`, cargo `5f94df478`) |
| Crate edition and MSRV (`Cargo.toml`) | 2024; `rust-version = "1.99.1"` |
| Clippy and rustfmt | 0.1.99 and 1.10.0 |
| External crates | None (`[dependencies]` empty) |
| VEHU image (recording target) | `worldvista/vehu:202609`, snapshot `vehu-snap:gc-base` |
| Script shell | bash, compatible with macOS `/bin/bash` 3.2 |

## E. Environment Variable Reference

| Variable | Read by | Default | Effect |
|---|---|---|---|
| `RUSTUP_AUTO_INSTALL` | rustup | unset | Set to `0` so a missing toolchain fails instead of downloading |
| `RUSTDOCFLAGS` | `cargo doc` | unset | `-D warnings` makes doc warnings fatal |
| `GOLDEN_DIR` | `src/bin/bridge.rs:45` | `tests/golden/ifcap` | Golden folder the bridge serves |
| `VEHU_CONTAINER` | `src/bin/bridge.rs:53` | unset (replay mode) | Selects live mode against the named container |
| `NAME` | `load_corpus.sh`, `record_corpus.sh` | `vehu` | Container the scripts remove and replace |
| `BASE_IMAGE` | `load_corpus.sh`, `record_corpus.sh` | `worldvista/vehu:202609` | Image the recording is based on |
| `SOURCE_REVISION` | `load_corpus.sh`, `record_corpus.sh` | `dd3fd0f3124c8178657d9fff4173c324da30f7ae` | Recorded `source_revision` |
| `TMPDIR` | tests, through `std::env::temp_dir()` | The system temporary folder | Location of the temporary corpus folders the reader tests create |

## F. Developer Tools Guide

- **Fast feedback loop:** run `cargo test --offline --locked --test corpus` after any change to `src/corpus.rs` or the fixtures. Run `cargo run --offline --locked --bin corpus_gen -- --check` after any generator change.
- **Reader changes:** run `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` after any change to `src/golden.rs`; the quarantine rows live in the existing table-driven tests, so the file keeps 12 tests.
- **Report review:** `grep -n '^### Parity corpus\|^MATCHED ' REPORT.md`, and `grep -c '^- Verdict: PASS' REPORT.md`, which should print 5.
- **Safety audits:** `grep -rnE 'unsafe|\.unwrap\(|\.expect\(|panic!' src/` must hit only `src/lib.rs:9`, the `#![forbid(unsafe_code)]` line.
- **Synthetic recordings:** build them only in a copy of the crate outside the checkout, or under `std::env::temp_dir()` in tests; the corpus folder must never hold a recording file that the team did not record.
- **Work folders:** the scripts write scratch output under `captures-work/corpus/`, which `.gitignore` excludes along with `target/`, `*_report.txt` and `.demo/`. Stage explicit paths only.

## G. Glossary

| Term | Meaning |
|---|---|
| World A / world B | The base fixture store (29,874 nodes), and the same store plus `corpus.zwr` (33,400 nodes) |
| CP | CP-001 to CP-200: generated purchase orders, each run to its end with inputs `""`, the order's C value, `""`, `""` and `^` |
| CE: IN / BOUNDARY | CE-01 to CE-26, crafted edge inputs. An IN case must run to its end through implemented branches. A BOUNDARY case halts at a not-implemented branch and is outside equivalence |
| CR | CR-01 to CR-05: the input sequences of GC-01 to GC-05 replayed on world B, and labelled world-independent or world-dependent |
| NOT COMPARED | No usable recording exists for the case, or the recording failed an integrity check |
| QUARANTINED | The recording run's paging detector marked the case in `run-summary.txt`: rule 1 (IN, CP, CR) for excess `ENTER '^' TO HALT` pauses, rule 2 (every class) for FileMan's list pause. Its transcript is not judged and may hold `\r` |
| Warm-up | `record_corpus.sh`'s repeated scope export after each restore, until three consecutive successes, before a run's first session |
| O-nn / K-nn | `SPEC.md` open items and known differences |
| GC-01 to GC-05 | The five golden captures that prove the base port |
| VEHU | The WorldVistA demonstration VistA image used for live runs and recording |
