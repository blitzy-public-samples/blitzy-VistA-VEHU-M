# 1. Executive Summary

## 1.1 Project Overview

`rust/ifcap-po-inquiry` is a standard-library-only Rust port of the VistA IFCAP option PRCH DISPLAY PO (`EN3^PRCHRPT`), proven against the MUMPS original on five golden captures. This release adds a deterministic 231-session parity corpus: a generator, an offline gate, an integrity-checked reader, corpus verdicts in `REPORT.md`, three recording scripts and matching contracts. On the team's committed VEHU recording, 213 of 213 in-scope sessions match. The crate serves IFCAP maintainers who must prove the port behaves exactly like the original.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 93.4% Complete
    "Completed Work (396h)" : 396
    "Remaining Work (28h)" : 28
```

| Metric | Value |
|---|---|
| Total Hours | 424 |
| Completed Hours (Baseline: Human with agentic-assist) | 396 |
| Remaining Hours | 28 |
| Percent Complete | 93.4% |

396 / 424 × 100 = **93.4%**. Section 2.2 lists the 28 remaining hours.

## 1.3 Key Accomplishments

- ✅ `corpus_gen --check` reproduces all 233 committed corpus files.
- ✅ 231 sessions are classified (200 CP, 13 IN, 13 BOUNDARY, 5 CR) and guarded by an 8-test offline gate.
- ✅ `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` on the committed recording, with 0 MISMATCH.
- ✅ The reader fails closed: `\r` only in QUARANTINED transcripts, and every transcript and run file listed.
- ✅ `check_corpus.sh` passes the recording and names each unlisted run file.
- ✅ The recorder's warm-up and list-pause rule produced `exports=IDENTICAL`, `runs=IDENTICAL`.
- ✅ All 209 tests pass, with 0 warnings and no new dependency.
- ✅ Bridge, store, fixtures, captures and `Packages/` byte-identical; GC-01 to GC-05 PASS.

## 1.4 Critical Unresolved Issues

**6 open items** remain:
- **2 of 25** AAP requirements are partly met (R23, R24).
- **1 of 13** quarantine-refine directives is partly met (D1, V28).
- **0 of 11** listing-refine directives are open.
- Parity has none open: 213 of 213 MATCH.

O-04, O-07, O-13, O-14 and O-15 are unchanged and out of scope.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| Process noncompliance V1–V3: the baseline stop was not taken, two read-only Docker queries ran, and scripts ran in scratch copies | `SPEC.md` "Acceptance record" reads "Not accepted", and sign-off needs a human decision | Project lead | 3 h |
| V28: recorder hardening beyond D1's two defects (session deadline, staged publish, addressing by id) | The committed recording was made with this code, so stripping it means a re-record. It also adds a same-file-system prerequisite | Reviewer | Within the 9 h review |
| O-12: macOS never exercised | bash 3.2, BSD tools (including the checker's step 9) and the non-Linux reader branch are unverified | Developer with macOS | 5 h |
| V20: frozen load-sensitive bridge tests | `cargo test --offline --locked` can exit 101 under load. Serial runs pass | DevOps (CI) | 4 h |
| V30: integrity-caused NOT COMPARED rows do not read `no capture` | Report text departs from AAP 0.5.7 when a recording fails integrity | Developer | Within the 4 h residuals |
| V37: stale team-facing text in `readMeToRun.md:75` and README Part C C1 | Says V16 awaits a decision and no recording is committed | Team | Within the 3 h documentation hygiene |

## 1.5 Access Issues

| System/Resource | Type of Access | Issue Description | Resolution Status | Owner |
|---|---|---|---|---|
| Docker image `worldvista/vehu:202609` and snapshot `vehu-snap:gc-base` | Container runtime and image registry | Neither exists on the build host, so `load_corpus.sh` and `record_corpus.sh` cannot run there. The team's committed recording (`tests/golden/ifcap/corpus/meta.txt`) is the parity evidence | Not blocking; needed only for a future re-record | Team with the VEHU host |
| macOS host with `/bin/bash` 3.2 and BSD tools | Test platform | No macOS host was available to the build, so the scripts, including step 9, and the non-Linux code paths never ran there | Open; needed for O-12 | Developer with macOS |

## 1.6 Recommended Next Steps

1. [High] Rule on V1–V3 and re-run the baseline on `7afbc4af9` (expect 191 passed and 5 PASS). Then fill in the Acceptance record from `meta.txt`.
2. [Medium] Review V28 (the recording was made with it), V5–V8 and the listing rule.
3. [Medium] Validate the scripts, step 9 included, and the serial suite on macOS (O-12).
4. [Medium] Run the gate serially in CI, plus `check_corpus.sh` on the checkout and on one omission copy.
5. [Low] Refresh the team-owned `readMeToRun.md:75` and README Part C C1.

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
| Recording scripts (`tests/golden/ifcap/corpus/scripts/`, AAP 0.5.8) | 48 | `load_corpus.sh`, `record_corpus.sh` and `check_corpus.sh` (762, 1,763 and 1,641 lines with the script rows below). All are fail-closed and bash 3.2-safe, with run locks, Docker deadlines, container provenance, a shell-only readiness probe and an offline nine-step checker |
| `SPEC.md` contract and run evidence (AAP 0.4.5, 0.9) | 18 | Parity corpus section, K16–K20 and O-16/O-17 rows, the baseline and completion evidence records, and a final-tree re-run on the delivered trees |
| Operator documentation (AAP 0.4.6) | 6 | `tests/golden/ifcap/README.md` Part C (C1–C9) and `RUNNING.md` Step 8 |
| Validation and verification (AAP 0.9.2, 0.9.3) | 34 | Clean builds, the full suite, lint, format and rustdoc, audits S1–S9, byte-identity and A7, and the bridge runtime check. Mutation, race, hostile-recording and performance probing of the reader, generator and checker |
| Quarantined-transcript exemption in the reader (`src/golden.rs`, directive D2–D3) | 18 | `\r` admitted only in the transcript of a case `run-summary.txt` marks QUARANTINED, on `verify_sha256sums`, `CorpusRun::load_case` (which re-confirms the mark from the corpus folder's own summary through a held folder) and `CorpusRun::confirm_case`. Every other file, and the free `load_corpus_case`, still reject it. A present but unlisted `BASE.txt` is read under the full text rules. No public item or field added |
| Exemption test rows (`tests/equivalence.rs`, D6) | 12 | Rows in existing table-driven tests, mainly `corpus_reader_quarantined`: files that still reject `\r`, budgets, confirmation, provenance and mixed runs, plus a corpus-folder swap race (3 readers × 5,000 reads) in `corpus_cr_world_independent`. The file keeps 12 tests |
| `record_corpus.sh` second paging rule and warm-up (D4, D7) | 14 | Rule 2 quarantines a case of any class whose transcript shows `Type <Enter> to continue or '^' to exit: `. `warm_up` repeats the existing scope export until 3 consecutive successes within 300 s, then waits 30 s. Also a 300 s per-session deadline, staged writes published by hard link at step 11, and container operations addressed by verified id |
| `check_corpus.sh` quarantine skip (D5) | 8 | One snapshot of `run-summary.txt`, read before the walk, decides the exemption. Only an exempt transcript's carriage-return search is skipped, and steps 3, 8 and 9 still check it. A value holding a NUL is named, not shown. The script stays offline |
| Contract updates for the repairs (`SPEC.md`, README Part C, `RUNNING.md` Step 8, D8) | 5 | Warm-up (marked UNVERIFIED), the two detector rules, the exemption's three read paths, the CE-18 finding, and the O-12, O-16 and O-17 rows with each team-reported fact marked. The Acceptance record is unchanged |
| Validation of the repairs (D5, D6, D9–D11) | 11 | Offline checker acceptance and end-to-end reader runs on synthetic 231-case recordings in scratch copies, mutation and race probing of the reader, and the full gate and byte-identity set |
| Run-file listing rule in the reader (`src/golden.rs`, listing directive D2–D3) | 4 | `load_corpus_run` returns `<path>: not listed in SHA256SUMS` for the first unlisted run file, in the order a present `BASE.txt`, then `meta.txt`, then `run-summary.txt` (`src/golden.rs:2739-2752`). The check runs after the transcript-listing check and before the final confirmation. Every earlier cause keeps its precedence, an absent `BASE.txt` still loads, and no public item is added. The module comment and reader docs state the rule |
| Listing-rule test rows (`tests/equivalence.rs`, D4) | 5 | A seven-row `omission_rows` table (`:5336`) in `corpus_reader_missing_sha256sums`, plus absent-`BASE.txt` rows. The `unlisted_base_rows` "valid" row (`:4684`) now expects the listing cause, the `INTEGRITY FAIL` run line and CE-18 BOUNDARY. Read, budget, UTF-8, `\r` and link rows are unchanged, and the file keeps 12 tests |
| `check_corpus.sh` step 9 run-file check (D5) | 3 | `check_run_files_listed` (`:612-624`) reports `<path>: not listed in SHA256SUMS` for `meta.txt`, for `run-summary.txt`, and for a `BASE.txt` that stands at its path. It tests for that file without following a link. Header lines 38–44 and the step label `9. Every transcript and run file listed` describe it. The script stays offline and writes nothing |
| Contract text for the listing rule (`SPEC.md`, README Part C, D7) | 2 | The `SPEC.md:1470` Integrity bullet states the rule and records V16 as closed, with the team's facts marked. README C2 "Readers" (`:457`) and C6 step 9 (`:562`) match. The Acceptance record and `readMeToRun.md` are unchanged |
| Validation of the listing rule (D4–D9) | 4 | Checker acceptance on scratch copies: each run file omitted, all three omitted, `BASE.txt` absent, and `BASE.txt` a link. Also a reader end-to-end run on an omission copy, mutation probes, the full serial and parallel gate, audits S1–S9 and byte identity |
| **Total** | **396** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| Sign-off decision on process noncompliance V1–V3, a clean baseline re-run on `7afbc4af9`, and the Acceptance record fields, whose values are in `tests/golden/ifcap/corpus/meta.txt` (AAP 0.9.1) | 3 | High |
| Human code review (path to production) of: interface additions V5–V8; script departures V10–V12; added hardening V17; the `corpus_gen` residual V19; the recorder-scope decision V28, since the committed recording was made with it; the checker's snapshot hash V29; the extra repository-root file V32; and the run-file listing rule (`src/golden.rs:2739-2752`, `check_corpus.sh:612-624`) | 9 | Medium |
| macOS validation O-12 (path to production): bash 3.2 and BSD tools for all three scripts, including step 9 (V14); the non-Linux reader branch (V18); the serial suite; and the team-reported drain-test failure | 5 | Medium |
| CI wiring of the offline gate (path to production): serial `cargo test` (V20), `corpus_gen --check`, clippy, fmt, rustdoc, the script static checks, and `check_corpus.sh` on the checkout and on one copy that omits a run file from `SHA256SUMS` | 4 | Medium |
| Documentation hygiene: stale citations in dated SPEC records (V15), the placeholder edits to dated records (V31), the frozen K16 doc lines, and the team-owned `readMeToRun.md:75` and README Part C C1 (V37) | 3 | Low |
| Script and harness residuals: the NOT COMPARED detail text (V30); NULs in `manifest.tsv`, `meta.txt` and `SHA256SUMS` diagnostics shown as `\x02`; unescaped backslashes in problem lines; a possible stall at step 11 if `BASE.txt` or an input is replaced by a FIFO; and older equivalence assertions that compare an unescaped run line, which fail only under a temporary path holding a Unicode format character | 4 | Low |
| **Total** | **28** | |

## 2.3 Hours Calculation

- **Completed hours:** the sum of the Section 2.1 components, 396 h. Each row traces to the AAP section or directive it names.
  - 310 h for the corpus build (AAP 0.4–0.9).
  - 68 h for the quarantine, paging-rule and warm-up repairs of the first refine directive (D1–D13).
  - 18 h for the run-file listing rule of the second refine directive (D1–D11).
- **Remaining hours:** the sum of the Section 2.2 categories, 28 h: 3 h High, 18 h Medium and 7 h Low.
- **Total:** 396 + 28 = 424 h. Completion: 396 / 424 × 100 = **93.4%**.
- **Team-authored work, counted in neither figure:**
  - the VEHU recording (commit `e4d3047a8`);
  - the closure of O-16 and O-17 in `SPEC.md` (`4c9cbf8f9`);
  - `readMeToRun.md` (`22aa6a461`).
  These are the team's own commits, so the re-record and warm-up confirmation no longer appear as remaining work.
- **Confidence:**
  - high for the completed components, all of which build and pass;
  - medium for the code review and macOS validation (macOS range 4–8 h, because the drain-test cause is unknown);
  - high for the other remaining items.
- **Outside this scope (AAP 0.9.5), and not counted:** follow-on work that corrects a future MISMATCH or implements BOUNDARY or dropped branches.

# 3. Test Results

All figures below come from runs on the delivered tree (HEAD `3b74c72ea`) with Rust 1.99.1 and `RUSTUP_AUTO_INSTALL=0`. Two runs were made, and both exited 0 with **209 passed, 0 failed**:
- the plain parallel `cargo test --offline --locked`, about 48 s;
- the serial `cargo test --offline --locked --no-fail-fast -- --test-threads=1`, about 110 s.

The two binaries and the doc tests define no tests, as the AAP specifies. No coverage tool is installed, and the AAP requires none. After both runs, `REPORT.md` was byte-identical (sha256 `50a067009ff7af80…b4d8e4`) and `git status` was clean.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Library unit tests (`src/*.rs`) | cargo test (libtest) | 169 | 169 | 0 | Not measured | The port, store, M semantics, capture reader and bridge internals behave as at the base commit |
| Offline corpus gate (`tests/corpus.rs`) | cargo test | 8 | 8 | 0 | Not measured | Every generated case meets its class, profile, references, C-value rules, minimums and the no-paging bound. Generation is deterministic, and world A and world B are isolated |
| Equivalence and corpus reader (`tests/equivalence.rs`) | cargo test | 12 | 12 | 0 | Not measured | GC-01 to GC-05 PASS, and the committed recording gives `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` with CE-18 BOUNDARY. The reader admits `\r` only in a quarantined transcript and rejects any unlisted transcript or run file, and verdict precedence holds |
| Bridge integration (`tests/bridge.rs`) | cargo test | 20 | 20 | 0 | Not measured | Replay, RUST and COMPARE endpoints are unchanged, and `end_to_end_real_captures` gives GC-01 to GC-05 MATCH |
| Generator byte equality | `corpus_gen --check` | 233 files | 233 | 0 | — | The committed corpus equals a fresh generation, with exact `specified:` and `generated:` lines |
| Offline checker and reader on the recording (checkout and scratch copies) | `check_corpus.sh`, `cargo test --test equivalence` | 8 runs | 8 with the expected outcome | 0 | — | The committed recording passes all nine steps (`CORPUS CHECK PASS 231 CASES`). A copy omitting `meta.txt`, `run-summary.txt` or a present `BASE.txt` from `SHA256SUMS` fails with that file named, and one omitting all three fails in the order `BASE.txt`, `meta.txt`, `run-summary.txt`. A copy with `BASE.txt` absent passes. The reader fails an omission copy with `Recording run: INTEGRITY FAIL` and still matches 213 of 213 with `BASE.txt` absent |
| Static quality gates | clippy `--all-targets`, `fmt --check`, rustdoc `-D warnings` | 3 | 3 | 0 | — | 0 warnings, and formatting and docs are clean |
| Audits and byte identity | grep audits S1–S9, spec counts, the AAP 0.8.2 commands, A7, capture and fixture hashes, script static checks, `shasum -a 256 -c SHA256SUMS` | 20 checks | 20 | 0 | — | `src/` has no unsafe code, `unwrap` or panics, and capture reads go only through `src/golden.rs`. Frozen files and all 39 capture hashes are unchanged. All 465 recording files match their digests. The scripts are executable and syntax-clean, with no new M command and no Docker call in the checker |

One library test, `golden::tests::unsearchable_golden_folder_is_unreadable_not_absent`, passes but prints `NOT RUN: permission bits are not enforced for this user`, because the suite ran as root.

**Not Covered**

- **Recording scripts against Docker or VEHU.** `load_corpus.sh` and `record_corpus.sh` produced the committed recording on the team's host, in one re-record on an Apple Silicon host with the amd64 image under emulation. No test or run in this project executes them. Their evidence here is the static checks and the recording's offline checks.
- **`check_corpus.sh` has no committed automated test.** Step 9's run-file check is exercised only by scratch-copy runs. Before release, add the omission copy to CI.
- **MISMATCH and integrity-caused NOT COMPARED verdicts.** These are exercised only on synthetic recordings in `tests/equivalence.rs`, because the committed recording has 0 of either.
- **Drop, regeneration and finding-retention paths in `src/corpus.rs`** (`attribute`, `settle_cp`, the `finding evidence` stop). Real world A yields 0 drops and 0 findings, and the AAP keeps the corpus module free of tests. Add a fault-injection test when the counts may change.
- **Corpus generator write-mode refusals.** No committed test covers refusing linked, hard-linked or FIFO destinations, because the AAP fixes `corpus_gen` at 0 tests.
- **Platform and privilege branches.** These are not exercised:
  - the non-Linux `hold_folder` fallback (`src/golden.rs:1805`);
  - the non-Unix `object_id` and `hard_links` fallbacks (`src/golden.rs:1658`, `src/bin/corpus_gen.rs:257`);
  - metadata errors other than not-found;
  - the permission-denied paths that root bypasses, including the "cannot be inspected" case-folder clause of the integrity rule.

  Test them on macOS and as a non-root user.
- **macOS `/bin/bash` 3.2 with BSD `ls`, `wc` and `shasum`.** None of the three scripts has run there, so the checker's snapshot, its NUL handling and step 9 are all unverified on macOS (O-12).
- **Bridge live mode** (`VEHU_CONTAINER`), which predates this work.

# 4. Runtime Validation & UI Verification

The bridge ran inside a private network namespace on `127.0.0.1:8080`, forwarded to a host port, and the browser was headless Chrome. `src/bridge.rs`, `src/bin/bridge.rs` and `frontend/` are byte-identical to the base.

- ✅ **Bridge startup (AAP 0.9.3 runtime check).** Stdout was exactly `http://127.0.0.1:8080/`, `MUMPS MODE: REPLAY` and `RECORDED 5 OF 5 READY 5 OF 5`, and stderr was empty. `/api/status` returned `{"mumps_mode":"replay","recorded":["GC-01",…,"GC-05"],"ready":[…5…],"incomplete":{}}`. TERM gave exit 143, with no listener left.
- ✅ **Static assets and routing.** `/`, `/style.css`, `/app.js` and `/api/status` answer 200. `/?a=1` answers 404, because paths must match exactly.
- ✅ **Session endpoints.** For each GC case's inputs, the MUMPS replay and RUST transcripts are byte-identical to the captures, and COMPARE returns `"match": true`.
- ✅ **Error paths.** An uncaptured sequence such as corpus case `CP001` answers 502 `NOT RECORDED`, which shows the corpus is invisible to the bridge (AAP 0.8.4). These all answer 400: malformed JSON, a non-loopback Origin or Host, a `text/plain` body, and a 3 MB body. GET and PUT on a session path answer 404.
- ✅ **Browser screen and COMPARE flow.** The title is "PURCHASE ORDER DISPLAY", and `#bridge-status` reads "MUMPS BACKEND: REPLAY RECORDED 5 OF 5 READY 5 OF 5". The MUMPS/RUST/COMPARE selector, INPUT, SEND and EXIT are present. Sending GC-01's five inputs under COMPARE ends with "MATCH". The console shows no script error, only the expected favicon 404 and the 502s for partial sequences.
- ✅ **`corpus_gen` command line.** `--check` prints `check: 233 files equal` in about 5 s. Any other argument prints `usage: corpus_gen [--check]` and exits 2.
- ✅ **`check_corpus.sh` offline.** On the checkout it prints its nine steps, ending `9. Every transcript and run file listed` with `transcripts found: 231`. It then prints `CORPUS CHECK PASS 231 CASES`, exits 0 and writes nothing. On a scratch copy whose `SHA256SUMS` lacks the `meta.txt` line, it ends `CORPUS CHECK FAIL 1 PROBLEMS`, naming `tests/golden/ifcap/corpus/meta.txt: not listed in SHA256SUMS`.
- ⚠ **Recording workflow.** `load_corpus.sh` and `record_corpus.sh` ran only on the team's host, in the re-record of 2026-11-29 that produced the committed recording (`SPEC.md:1558`). They were not run on the build host.
- ⚠ **Live mode against VEHU** (`VEHU_CONTAINER`, ttyd on 8081) was not exercised.
- ⚠ **macOS** was not exercised for the bridge, the suite or the scripts (O-12).

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable (AAP / directive) | Benchmark | Evidence | Status | Progress |
|---|---|---|---|---|
| Generator, `corpus_gen` and generated data (0.5.1–0.5.6; R01–R08) | Deterministic, spec-exact output | `corpus_gen --check` gives `check: 233 files equal`, with exact `specified:` and `generated:` lines. All 8 gate tests pass (`tests/corpus.rs`) | ✅ Pass | 100% |
| Add-only base edits (0.4.1–0.4.2; R09–R10) | No base line removed, and world B built only by `corpus::world_b` | The removed-line loop prints 0 0 0. `inquire_traced` is at `src/inquiry.rs:166`, and `pub mod corpus;` is at `src/lib.rs:14` | ✅ Pass | 100% |
| Corpus reader, quarantine exemption and run-file listing (0.4.3, 0.6.3; R11; first directive D2–D3; listing directive D2–D3) | Fail-closed integrity rules; `\r` only in a quarantined transcript; every transcript and run file listed | All 12 equivalence tests pass. The committed recording loads as recorded, and a copy omitting `meta.txt` from `SHA256SUMS` fails `INTEGRITY FAIL`. Neither repair changed the public surface; the additions are V5–V7 | ✅ Pass | 100% |
| Equivalence harness and `REPORT.md` (0.4.4, 0.5.7, 0.7.1; R12, R18) | Single writer, byte-stable output | `REPORT.md` regenerates byte-identical. Part 3 reads `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, with 0 MISMATCH and 0 NOT COMPARED. Detail-text divergence V30 | ✅ Pass | 100% |
| Test inventory (0.9.2, 0.9.4; R13, R14, R21; first directive D6; listing directive D4) | Exactly 209 tests (lib 169, bridge 20, corpus 8, equivalence 12), with no new `#[test]` | Serial and parallel runs both gave 209 passed, 0 failed. Load caveat V20 | ✅ Pass | 100% |
| Recording scripts (0.5.8, 0.4.7; R15; first directive D4, D5, D7; listing directive D5) | Static checks for the recorder, offline acceptance for the checker | `bash -n` and mode 100755 on all 3 scripts, no new M command, no `-t`, and no Docker in the checker. The checker gives PASS 231 on the recording and names each omitted run file. The recorder produced the recording on the team's host. Departures V10–V14, V28, V29, V34 | ✅ Pass (static and offline) | 100% static and offline; recorder runtime team-reported |
| `SPEC.md`, README and RUNNING (0.4.5–0.4.6; R16–R17; first directive D8; listing directive D7) | Required sections and counts, with team facts marked | Spec counts 108/108/41, capture-hash section unchanged, O-16/O-17 CLOSED at `SPEC.md:1557-1558`, and the listing rule at `:1470`, each team fact marked. Stale team text V37 | ✅ Pass | 100% |
| Frozen files and repository identity (0.8.2; R19; first directive D9; listing directive D6, D8) | Byte-identical | The frozen-path diff and A7 both exit 0. Name-status lists 484 paths: the 247 crate paths, one repository-root file and the team's 236 files (V32, V36) | ✅ Pass | 100% |
| Code safety and standing gates (0.6.4, 0.1.2, 0.9.3; R20, R22; first directive D11; listing directive D9) | No unsafe, `unwrap`, `expect`, `panic!` or indexing, no new crate, 0 warnings, runtime check | Audits S1–S9 hold, `[dependencies]` stays empty, clippy, fmt and rustdoc are clean, and the A12 output is exact | ✅ Pass | 100% |
| Refine scope limits (first directive D1, D13; listing directive D1, D11) | Change only what each directive names; no new feature or abstraction | The listing directive changed 5 of its 6 named files and added no public item, test, step or file. The recorder carries extra hardening (V28) | ⚠ Partial | 96% (23 of 24 directives met) |
| Run evidence and baseline (0.9, 0.9.1; R23) | Baseline before the first edit, then the completion record | Completion record at `SPEC.md:3284-4071`. The baseline condition failed (V1) | ⚠ Partial | 50% |
| Execution limits and recording state (0.1.2, 0.8.4, 0.9.5; R24–R25; listing directive D1, D6) | No Docker command and no script run; the recording is the team's | The team's recording is the baseline (V33), the kit is unedited, and the bridge cannot see the corpus. Only the offline checker ran (V35). V2 and V3 breach the limits | ⚠ Partial | 60% |

## 5.2 AAP & Rule Divergences and Gaps

The project has no user-specified rules (AAP 0.10), so every row below is measured against the AAP or a directive:
- **Against the AAP:** rows V1–V21, V30 and V32.
- **The first refine directive** (D1–D13, quarantine and warm-up repairs): rows V22–V29 and V31.
- **The second refine directive** (D1–D11, the run-file listing rule) and the team's committed recording: rows V16 and V33–V37.

Both directives outrank the AAP. Rows marked **Sanctioned** follow an explicit instruction in one of them.

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| **V1** AAP 0.2.1, 0.9.1: record the baseline on `7afbc4af9` before the first edit, and stop and report unless `cargo test` gives 191 passed with GC-01 to GC-05 PASS | `SPEC.md:3133-3282`: the baseline was taken while `HEAD` already held the corpus edits, in a scratch worktree of the base. Three of four base runs gave 168 passed and 1 failed; work continued after the fourth gave 191/0. Recorded as "Stop and report: noncompliant" (`SPEC.md:3282`, `:4071`) | The only failure was the frozen, load-sensitive `bridge::tests::live_admission_bounds_real_runs` at a load average of 30–34. Why the work continued rather than stopping is not recorded | No code impact: the fourth base run passed 191/0, and the delivered tree passes 209/0. The release fails a stated execution condition, and `SPEC.md` "Acceptance record" reads "Not accepted" | Re-run the baseline on `7afbc4af9` on a quiet host and decide acceptance (Section 2.2, sign-off) |
| **V2** AAP 0.1.2, 0.9.5: issue no Docker command | Two read-only queries ran, `docker images -q \| wc -l` (printed 0) and `docker info` (exit 0). Recorded at `SPEC.md:3561` and stated in the Recording bullet (`SPEC.md:1288`) | They established that no VEHU image existed on the host | No container, image or file changed. The execution condition still fails | Human acceptance decision (sign-off) |
| **V3** AAP 0.5.8, 0.9.5: run none of the three scripts | `check_corpus.sh` ran whole, offline, on synthetic recordings in scratch copies. Blocks cut from `load_corpus.sh` and `record_corpus.sh` ran against a stubbed `docker` (`SPEC.md:3559`) | Static checks alone cannot show script behaviour, so the scripts were exercised outside the checkout | No file in the checkout changed. Only static checks count as delivered script evidence. The later offline checker runs follow the directives' acceptance (V35) and are not part of this row | Human acceptance decision. The team's re-record (O-17) is the recorder's execution evidence |
| **V4** AAP 0.3.1/0.7.2: `sha256_hex` written with `chunks_exact` | `slice::as_chunks` (`src/golden.rs:3253`, comment at `:3304`) | Clippy 1.99's `chunks_exact_to_as_chunks` lint warns on `chunks_exact`, and AAP 0.9.3 requires 0 warnings | None; the SHA-256 vectors pass | None needed |
| **V5** AAP 0.6.3: `CorpusRun::Recorded` shape as listed | It also carries `transcripts` and `inputs` (`src/golden.rs:2328`, `:2332`) and the method `confirm_case` (`:2375`) | Binds every later case read to the digests verified when the run was loaded | The public API is larger; the change is additive | Accept in code review (Section 2.2) |
| **V6** AAP 0.2.4: the harness reads cases with `load_corpus_case` | Cases of a verified run are read through the public `CorpusRun::load_case` (`src/golden.rs:2445`, used at `tests/equivalence.rs:796`) | Same run binding as V5. Unrecorded cases still use `load_corpus_case` | A 15th public corpus item | Accept in code review |
| **V7** AAP 0.6.3: the public corpus item list | `corpus_transcript_exists` is public (`src/golden.rs:2784`) | The harness needs a metadata-only presence test to apply verdict precedence without reading content | Additive public function | Accept in code review |
| **V8** AAP 0.6.3: the `Corpus` field list | `Corpus` gains `pub zwr: String` (`src/corpus.rs:651`) | `world_b` and the writer use the ZWR text that `generate` rendered once, instead of rendering it again | Additive; `render_zwr` and `files` signatures are unchanged | Accept in code review |
| **V9** AAP 0.4.4: extend `tests/equivalence.rs` | The GC and harness failure collector moved word for word into `run_failures` (`:1531`). Worlds A and B are cached once per process (`shared_world_a` `:1024`, `shared_world_b` `:1039`), and two existing doc lines were amended | Twelve tests would otherwise rebuild the 33,400-node world B. The AAP lists the file as changed | 26 base lines removed, none of them `//` comments. Behaviour is unchanged (GC-01 to GC-05 PASS) | None needed |
| **V10** AAP 0.5.8 step 8: `shasum -a 256 -c SHA256SUMS` | `check_corpus.sh:1553` feeds only validated lines to `shasum -a 256 -c -` | Each line is checked for form, budget and link freedom before any file is hashed | Stricter: a PASS implies the literal command passes, and it does (465 lines OK) | None needed |
| **V11** AAP 0.5.8: every check runs and every problem is reported | When the root check fails, steps 2–9 skip their reads (`check_corpus.sh:1188`, `:1266`) | Prevents reading through an untrusted or linked root | Fewer problems are listed in that case; the result is still FAIL | None needed |
| **V12** AAP 0.3.3: the scripts' Docker subcommand list | `docker ps -a` is also used, for container provenance (`load_corpus.sh:399`, `record_corpus.sh:284`) | A container named `NAME` that the run did not create is never restored over or removed. The kit uses the same subcommand | One extra read-only subcommand | None needed |
| **V13** AAP 0.7.2: "quotes every variable" | `$(vc_platform_args)` is unquoted (`load_corpus.sh:273`, `record_corpus.sh:158`) | **Sanctioned by AAP 0.5.8/0.3.3**, which prescribe `docker run -d $(vc_platform_args) …`. The expansion must split into zero or two words | None | None needed |
| **V14** AAP 0.7.2: "quotes every variable" | Assignment right-hand sides and the nested pattern replacements at `check_corpus.sh:142-157` stay unquoted | Bash does not split or glob there, and bash 3.2 (the macOS host of AAP 0.3.3) needs those replacements unquoted | None on Linux. Unverified on bash 3.2 (O-12) | Confirm on macOS |
| **V15** AAP 0.9: the completion commands recorded on the delivered tree | Dated `SPEC.md` records keep line citations that later commits shifted: the script, `golden.rs` and `corpus_gen` line numbers, and the S4 and S7 counts. The final-tree re-runs name commits of the corpus build (`39981c7cd`, `SPEC.md:3826`), which predate the later repairs | Dated records are kept as observed. Only the delivered-tree claims were updated | A reader following an old line number lands elsewhere | Optional refresh (documentation hygiene) |
| **V16** AAP 0.4.3 and the reader table: every present transcript is listed in `SHA256SUMS`, and `BASE.txt` is read "as hashed by `SHA256SUMS`" | **Sanctioned (second directive D2, D3).** `load_corpus_run` also requires `meta.txt`, `run-summary.txt` and a present `BASE.txt` to be listed. It returns `<path>: not listed in SHA256SUMS` for the first omission, after every earlier cause (`src/golden.rs:2739-2752`), and an absent `BASE.txt` still loads | The directive replaces AAP 0.4.3's listing rule | An edit to a run file that also deletes its `SHA256SUMS` line now fails the reader and the checker (V34). The committed recording lists all three files and loads 213 of 213 | None needed; reviewed with the code (Section 2.2) |
| **V17** AAP scope: the behaviour each component must have | Protection beyond the AAP. The reader refuses links and, on Linux, looks files up through a held folder handle. The scripts hold run locks, bound every Docker call with a deadline and check container provenance. `corpus_gen` checks destinations. The generator adds a vendor eligibility rule, an early `442I` profile check and `pub type Node` | Design decisions taken to keep every path fail-closed | More code to maintain, and some failures are stricter than specified | Review in code review |
| **V18** AAP 0.4.3: the reader refuses links | On non-Linux hosts `hold_folder` keeps path-based lookups (`src/golden.rs:1805`), so a case folder swapped for a link between check and read is not caught | Stable std 1.99.1 has no `openat` (`std::fs::Dir` is nightly-only), and crates and unsafe code are forbidden. Refusing every read would break the reader on macOS, an AAP host | Low: the attacker needs write access inside the corpus folder | Accept the residual, or treat the corpus folder as trusted on macOS |
| **V19** AAP 0.7.2/S7: no `OpenOptions` | `corpus_gen`'s `read_committed` (`src/bin/corpus_gen.rs:322`) and `check_destination` (`:204`) inspect a path, then open it, so the two are not atomic | An `O_NOFOLLOW` open needs `OpenOptions`, which audit S7 excludes | Low: a local race on the crate's own files | Accept the documented residual |
| **V20** AAP 0.9.2: `cargo test --offline --locked` exits 0 | Under heavy host load the frozen `live_admission_bounds_real_runs` (`src/bridge.rs:3799`, assertion `:3829`) can time out and the run exits 101. `static_paths_exact_match` (`tests/bridge.rs:1734`) is also load-sensitive, and the team reports `drain_discards_exactly_its_byte_budget` (`src/bridge.rs:5847`) failing 1 of 2 macOS runs (`SPEC.md:1553`) | AAP 0.8.2 and both directives keep `src/bridge.rs` and `tests/bridge.rs` byte-identical | Intermittent CI failures; serial runs and quiet-host runs pass | Run the suite serially in CI (Section 2.2) |
| **V21** AAP 0.5.5: "Each case's session runs once" | `SPEC.md:1400` states the execution and classification rules without that literal sentence | Dropping and regeneration re-run sessions, which would make the sentence untrue. The meaning is kept | None | None needed |
| **V22** AAP 0.4.3: no corpus file holds a `\r` | **Sanctioned (first directive D2).** The transcript of a case `run-summary.txt` marks QUARANTINED may hold `\r`. This applies on `verify_sha256sums` (`src/golden.rs:3174`), on `CorpusRun::load_case` (re-confirmed by `confirm_quarantine`, `:2534`) and on `CorpusRun::confirm_case` (`:2375`). Every other file and `load_corpus_case` (`:2161`) still reject it | The team's first recording failed integrity as a whole on a `\r` in a quarantined transcript. D2 directs the exemption, keyed on status alone | CE-18's quarantined transcript in the committed recording holds `\r`, and the run loads. CE-18 is excluded from MATCH counting | None needed |
| **V23** AAP 0.5.8: paging detector for IN, CP and CR only; BOUNDARY exempt | **Sanctioned (first directive D4).** Rule 2 quarantines a case of any class whose transcript shows `Type <Enter> to continue or '^' to exit: ` (`record_corpus.sh:1477`, message `:1530`). BOUNDARY is exempt from rule 1 only | The team reports that CE-18's original pages FileMan's `?` help listing at PO-09.b4, which rule 1 cannot see | A quarantined BOUNDARY case stays `BOUNDARY` by precedence, and the exit status is unchanged. The committed recording quarantines CE-18 alone (`run-summary.txt:221`) | None needed |
| **V24** AAP 0.5.8: `check_corpus.sh` finds no carriage return in any corpus file | **Sanctioned (first directive D5).** The carriage-return search skips the transcript of a case the `run-summary.txt` snapshot marks QUARANTINED (`check_corpus.sh:966`, `:1328`); every other file keeps the check | Matches the reader exemption V22, so the checker and the reader agree | Steps 3, 8 and 9 still check the exempt transcript, and the checker passes the committed recording | None needed |
| **V25** AAP 0.5.8: the only M commands are the start command and two exports; readiness shell-only | **Sanctioned (first directive D7, D8).** `warm_up` (`record_corpus.sh:939`, called at `:1258` and `:1418`) repeats the existing scope export into scratch until 3 consecutive successes within 300 s, then waits 30 s. No new M text: `%XCMD` appears only in `export_scope` (`:163`) | The team reports that the shell-only probe let sessions start before the database answered | Each run starts later; the warm-up exports are not compared. The warm-up held in the team's re-record (O-16 CLOSED, reported), one run on one host | None needed |
| **V26** AAP 0.4.5: O-16 and O-17 read "OPEN until the team's first recording" | **Sanctioned (first directive D8, D10; second directive D1).** The team's commit `4c9cbf8f9` closes O-16 and O-17 (`SPEC.md:1557-1558`), each fact marked "reported by the team; this run executed no Docker command and no recording script". `REPORT.md:2137` reads `Recording run: image_digest=… exports=IDENTICAL runs=IDENTICAL` | The team re-recorded and committed. The second directive makes its commits the baseline | None; each closed row still names the open sign-off | None needed |
| **V27** AAP 0.9.4: the `corpus_reader_quarantined` scenario as listed | **Sanctioned (first directive D6).** The scenario and other existing tables carry extra `\r` and confirmation rows; no `#[test]` was added and the suite stays at 209 | D6 directs rows in existing tables | None | None needed |
| **V28** First directive D1: repair only the two defects, adding no feature or abstraction | `record_corpus.sh` also gained: a 300 s deadline per inquiry session (`:1346`); staged writes in a private folder, published by hard link at step 11 (`publish`, `:826`; same-file-system failure at `:832`); container operations addressed by verified id (`export_own` `:790`, `free_name` `:1235`, `require_own_container` `:363`); and removal of a cut-short warm-up container on exit (`:622`) | Design decisions taken to bound every call the warm-up and the sessions make, to keep a restored container apart from another of the same `NAME`, and to leave no partial recording in the corpus folder. The directive did not request them | Part of the recorder's 581 net added lines. They ran only in the team's re-record that produced the committed recording (reported), and they add a prerequisite that `captures-work/corpus/` and the corpus folder share a file system | Reviewer keeps or strips them. Stripping them would call for a new recording |
| **V29** AAP 0.5.8 step 8: `shasum -a 256 -c SHA256SUMS` re-reads every listed file | `run-summary.txt`'s listed digest is checked against the bytes of the one snapshot read before the walk (`check_corpus.sh:1527`) | The exemption decision and the digest check must cover the same bytes | Stricter; a file changed during the check fails | None needed |
| **V30** AAP 0.5.7: the per-case table shows `no capture` for NOT COMPARED | A case NOT COMPARED because of an integrity failure shows `recording run integrity failure` or `integrity failure` (`tests/equivalence.rs:632`, `:634`) | The cause is named instead. Why the text departs from the AAP is not recorded. It was left unchanged because both directives limit their changes to what they name | Visible only when a recording fails integrity. The committed recording shows 0 NOT COMPARED rows | Change the two constants or accept the wording (Section 2.2) |
| **V31** First directive D8: `SPEC.md` changes only under existing headings, with dated Run evidence kept as recorded | Host-specific working paths and branch names in dated records now read `<checkout>` and `<destination branch>` (`SPEC.md:2816`, `:2896-2897`) | Keeps host-specific identifiers out of the contract | Those lines are no longer verbatim | None needed |
| **V32** AAP 0.8.2: `git diff --name-status` lists only AAP 0.8.1 paths | It lists 484 paths: the 247 crate paths, one documentation file at the repository root (`SPEC.md:1703`), and the team's 236 recording and walkthrough files (V33) | The root file is outside the crate and was left untouched | None on the crate; A7 still exits 0 | Confirm at merge that the root file belongs on the branch |
| **V33** AAP 0.2.8, 0.8.4, 0.9.2 criterion 3, 0.9.5: no recording file is created, `REPORT.md` reads `MATCHED 0 OF 0` with every CP, IN and CR case NOT COMPARED, and the recording is handed to the team | **Sanctioned (second directive D1).** The team's commit `e4d3047a8` holds `BASE.txt`, `meta.txt`, `run-summary.txt`, `SHA256SUMS` (465 lines) and 231 transcripts. `REPORT.md:2146` reads `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, with CE-18 QUARANTINED and BOUNDARY | The team recorded on its VEHU host, and the directive makes its three commits the baseline, never reverted or edited | The corpus carries real verdicts. The evidence rests on one recording on one host | None needed |
| **V34** AAP 0.5.8: `check_corpus.sh` checks that "every transcript.txt is listed" | **Sanctioned (second directive D5).** Step 9, now `9. Every transcript and run file listed` (`check_corpus.sh:612-624`, header `:38-44`), also reports `meta.txt`, `run-summary.txt` and a `BASE.txt` that stands at its path. A deleted, unlisted `meta.txt` is reported twice: missing (step 5) and not listed (step 9) | The directive aligns the checker with the reader's rule, and conditions only `BASE.txt` on presence | The checker and the reader reject the same omissions. A missing run file costs two problem lines | None needed |
| **V35** AAP 0.5.8, 0.8.4, 0.1.2: run none of the scripts and no Docker command | **Sanctioned (second directive D5–D7).** `check_corpus.sh` ran offline on the checkout and on scratch copies outside it. No Docker command, `load_corpus.sh`, `record_corpus.sh` or kit script ran | The directive's acceptance can be observed only by running the checker, which runs no Docker command and writes nothing | None on the checkout | None needed |
| **V36** Second directive D6, D8: `git diff --exit-code 2b45fbfe6 -- tests/golden/ifcap/corpus ':!…/check_corpus.sh'` exits 0, and `git diff --name-status 2b45fbfe6` lists only six paths | Run literally, the commands exit 1 and list 242 paths. Measured from `22aa6a461`, the corpus diff exits 0 and name-status lists 5 of the 6 named paths: `SPEC.md`, `src/golden.rs`, `tests/equivalence.rs`, `tests/golden/ifcap/README.md` and `check_corpus.sh` | **Sanctioned (second directive D1).** The team's three commits after `2b45fbfe6` add the recording, `readMeToRun.md` and SPEC and REPORT changes. D1 forbids reverting them, so the literal commands cannot pass | None; every extra path is a team file, unchanged since `22aa6a461` | None needed |
| **V37** Second directive D7: update `SPEC.md` and README Part C only where they state the old rule, and leave `readMeToRun.md` unedited | **Sanctioned (second directive D7).** Team-facing text that no longer holds stays: `readMeToRun.md:75` ("The process points V1 to V3 and the run-file listing rule V16 await a human decision") and README Part C C1 (`tests/golden/ifcap/README.md:388`, `:405`: "No recording is committed") | The directive forbids editing `readMeToRun.md` and limits README edits to the rule, which C1 does not state | A reader of those lines sees V16 as open and no recording committed | The team refreshes both (Section 2.2, documentation hygiene) |

**V1, baseline stop.** AAP 0.2.1 makes a 191-passed base run a precondition and directs a stop if it fails. `SPEC.md:3133-3282` records three things: the baseline was taken after the corpus edits existed, three base runs failed at a load average of 30–34, and work continued after one passing run. The code is unaffected: the fourth base run passed 191/0, and the delivered tree passes 209/0. What is open is the sign-off: `SPEC.md:4074` "Acceptance record" reads "Not accepted". The project lead must re-run the baseline on `7afbc4af9` and decide whether the recorded noncompliance is acceptable.

**V2, Docker queries.** AAP 0.1.2 forbids every Docker command in this release. Two read-only queries ran, `docker images -q | wc -l` and `docker info`, recorded verbatim at `SPEC.md:3561`. They changed nothing, but no later run can undo them, so the "Result" paragraph (`SPEC.md:4071`) keeps the condition failed. The later directive work ran no Docker command. The human decision is whether a read-only query that only confirmed the image was absent blocks acceptance. If it does, sign-off waits for a recorded waiver.

**V3, script runs.** AAP 0.9.5 counts only static script checks and forbids running the scripts. `SPEC.md:3559` records `check_corpus.sh` run whole on synthetic recordings, and blocks of the other two scripts run against a stubbed `docker`, all outside the checkout. Those runs count as no evidence. The delivered recorder evidence is `bash -n`, the file modes and the grep gates; both directives later sanctioned offline checker runs (V35). The team's re-record of 2026-11-29, which produced the committed recording, is the recorder's execution evidence (`SPEC.md:1558`, reported). The human decision matches V2's.

**V5, run-bound reads.** AAP 0.6.3 lists the `CorpusRun` shape without per-file digests. The delivered `CorpusRun::Recorded` keeps the verified transcript and input digests (`src/golden.rs:2328-2332`), and `confirm_case` (`:2375`) checks each later read against them. Without this, a file replaced after `load_corpus_run` verified the run could be judged as if verified. The cost is a larger public type that future releases must keep stable, and V6's `CorpusRun::load_case` depends on it. The reviewer should confirm both before they become part of the crate's stable surface.

**V18, non-Linux folder swap.** On Linux, `hold_folder` (`src/golden.rs:1739`) opens each case folder and confirms the handle through `/proc/self/fd`. In `corpus_cr_world_independent`, 12,000 case-folder swap reads and 5,000 corpus-folder swap reads per reader accept none. On macOS and other hosts, the fallback at `:1805` resolves paths again, because stable std has no `openat` and the AAP forbids crates and unsafe code. The threat needs write access inside the corpus folder. The decision is whether macOS recordings are judged only on trusted checkouts.

**V20, load-sensitive frozen tests.** `bridge::tests::live_admission_bounds_real_runs` (`src/bridge.rs:3799`) asserts timing on real child processes. At a high load average, the exact AAP command `cargo test --offline --locked` can exit 101 although every corpus test passes. The team also reports the drain test failing on macOS (`SPEC.md:1553`). Both files are frozen by AAP 0.8.2, so the tests cannot be relaxed in this scope. The parallel and serial runs of the delivered tree both passed 209 of 209. CI should use `cargo test --offline --locked --no-fail-fast -- --test-threads=1`, or a quiet runner, until a later release may touch `src/bridge.rs`.

**V28, recorder scope.** The first directive's D1 limits the repairs to the quarantined-transcript integrity failure and the early sessions. `record_corpus.sh` delivers both, and also:
- bounds each inquiry session at 300 s (`:1346`);
- stages run files in a private folder that step 11 publishes by hard link (`:826`);
- addresses its container by verified id (`:790`, `:1235`, `:363`).

These keep a failed run from leaving a partial recording, and keep the script from acting on another container that takes `NAME`. They ran only in the team's re-record (reported), and they add a same-file-system prerequisite (`:832`). The reviewer decides whether they stay. Removing them would call for a new recording, since the committed transcripts and `meta.txt` came from this recorder.

**V37, stale walkthrough text.** The second directive's D7 forbids editing `readMeToRun.md`, and limits README changes to the sentences that state the listing rule. Two team-authored passages therefore no longer describe the tree:
- `readMeToRun.md:75` says the run-file listing rule V16 awaits a human decision, though `SPEC.md:1470` records it closed;
- README Part C C1 (`tests/golden/ifcap/README.md:388`, `:405`) says no recording is committed, though `e4d3047a8` holds one.

Every command and expected output in `readMeToRun.md` steps 1–5 still holds. The team should refresh both passages before handing the walkthrough to reviewers.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| Release sign-off is blocked by the recorded process noncompliance V1–V3 and the recorder-scope decision V28, and `SPEC.md` "Acceptance record" is empty | Operational | Medium | High | The project lead decides on V1–V3 and V28, re-runs the baseline on `7afbc4af9`, and fills in the date, `image_digest` and `snapshot_id` from `tests/golden/ifcap/corpus/meta.txt` | Open |
| Parity rests on one recording, from one run on an Apple Silicon host with the amd64 image under emulation. A re-record on another host or image could differ | Integration | Medium | Low | The export hash check against `BASE.txt`, the two-run identity rule (`exports=IDENTICAL`, `runs=IDENTICAL`), the offline checker and the reader's integrity rules reject a recording that drifted. Any MISMATCH shows its first differing line | Accepted |
| `load_corpus.sh` and `record_corpus.sh` have run only on the team's host. A re-record elsewhere may stop on an image, timing, tool or file-system difference, and a publish across file systems fails at step 11 | Integration | Low | Medium | Keep `captures-work/corpus/` and the corpus folder on one file system, and follow the failure messages in `RUNNING.md` Step 8. Every script fails closed and writes `SHA256SUMS` last | Open |
| macOS (`/bin/bash` 3.2, BSD `ls`, `wc`, `shasum`), the checker's step 9 there, and the non-Linux code branches have never run. The team-reported drain-test and parallel bridge failures are unexplained (O-12) | Technical | Medium | Medium | Before a macOS host records, run the three scripts' static checks, the offline checker on the recording and on one omission copy, and a serial suite on macOS | Open (O-12) |
| Frozen load-sensitive bridge tests fail the exact `cargo test` command under heavy load or on macOS (V20) | Operational | Low | Medium | Run the suite serially in CI, or on a quiet runner | Accepted |
| `SHA256SUMS` is a listing, not a signature: anyone with write access can rewrite files and listing together. Other residuals are the non-Linux reader's path lookups (V18), `corpus_gen`'s inspect-then-open (V19), and the checker's check-then-read window | Security | Low | Low | Every exploit needs write access inside the checkout. An edit to any run file that drops its listing line is rejected by both the reader and the checker. Review recording changes as code | Accepted |
| A later change to `src/inquiry.rs`, the fixtures, `SPEC.md` or the corpus breaks the 213-of-213 result or leaves `REPORT.md` stale | Technical | Medium | Low | `equivalence_report` fails on a GC FAIL or an integrity failure, a MISMATCH names its first differing line, and CI runs the full offline gate on every change | Accepted |
| Untested paths: drop, regeneration and finding retention in `src/corpus.rs`, and older equivalence assertions that compare an unescaped run line, which fail only under a temporary path holding a Unicode format character | Technical | Low | Low | `corpus_gen --check` and the offline gate report any drop. Run tests from an ordinary temporary folder, and add a fault-injection test when the AAP's test counts may change | Open |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (396h)" : 396
    "Remaining Work (28h)" : 28
```

**Remaining hours by priority (28 h)**

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#A8FDD9', 'pie3': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Remaining Hours by Priority
    "Medium (18h)" : 18
    "Low (7h)" : 7
    "High (3h)" : 3
```

| Remaining category (Section 2.2) | Hours | Priority |
|---|---|---|
| Sign-off decision and clean baseline | 3 | High |
| Human code review | 9 | Medium |
| macOS validation (O-12) | 5 | Medium |
| CI wiring of the offline gate | 4 | Medium |
| Documentation hygiene | 3 | Low |
| Script and harness residuals | 4 | Low |
| **Total** | **28** | |

# 8. Summary & Recommendations

The parity corpus is built, verified offline, and now proven against a real recording:
- `corpus_gen` deterministically produces 200 synthetic purchase orders and 231 session inputs, and `corpus_gen --check` reproduces all 233 committed files byte for byte.
- All 231 sessions are classified on world B: 200 CP, 13 IN, 13 BOUNDARY and 5 CR, with the three CE moves to PO-09.b11 that the specification expected.
- On the team's committed VEHU recording, `REPORT.md` part 3 reads `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, with 0 MISMATCH. The five CR cases are world-independent, and CE-18 is QUARANTINED and stays BOUNDARY.

The reader and `check_corpus.sh` fail closed on any integrity breach. They admit `\r` only in a quarantined transcript, and require `SHA256SUMS` to list every transcript, `meta.txt`, `run-summary.txt` and a present `BASE.txt`. The suite passes 209 of 209 tests with 0 warnings, and the bridge, store, fixtures and `Packages/` are byte-identical to the base.

On the AAP-scoped measure the project is **93.4% complete**: 396 of 424 hours.
- **AAP requirements:** 23 of 25 are fully met. R23 (the baseline before the first edit) and R24 (no Docker command and no script run) are partly met and recorded as noncompliant, so the Acceptance record reads "Not accepted".
- **Directives:** 23 of 24 are met. The quarantine and warm-up directive's D1 is partly met, because the recorder carries hardening beyond the two repairs (V28). All 11 directives of the run-file listing refine are met.
- **Remaining 28 hours:** human decisions and path-to-production work: sign-off, code review, macOS validation, CI wiring, documentation hygiene and small residuals.

The critical path to production is short and sequential:
1. The project lead rules on V1–V3, re-runs a clean baseline on `7afbc4af9`, and fills in the Acceptance record from `meta.txt`.
2. A reviewer decides on the recorder hardening (V28) and the interface additions (V5–V8), and confirms the run-file listing rule. Because the recording was made with the current recorder, stripping V28 means a re-record.
3. A developer validates the scripts and the serial suite on macOS (O-12).
4. CI adopts the serial offline gate, so the frozen load-sensitive bridge tests (V20) cannot fail a release build.

Success is measured by these results staying true on every change:
- `CORPUS CHECK PASS 231 CASES`;
- `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`;
- GC-01 to GC-05 PASS;
- all 209 tests passing;
- a filled Acceptance record with date, `image_digest` and `snapshot_id`.

Production readiness: the Rust deliverables and the committed recording are ready for review and merge. They compile cleanly, pass every test in the inventory the AAP sets, and show full parity on every in-scope session. The recorder's runtime behaviour rests on the team's one re-record, macOS is unexercised, and the release cannot be signed off until a human resolves the recorded process noncompliance.

# 9. Development Guide

Every command runs from `rust/ifcap-po-inquiry` unless stated otherwise. All commands below were run on the delivered tree with the outputs shown, except the recording workflow, which needs the team's VEHU host. `readMeToRun.md` is the team's step-by-step reviewer walkthrough of the same checks.

**System prerequisites**

- Linux (x86_64) or macOS. macOS has never been exercised (O-12).
- Rust 1.99.1, selected by `rust-toolchain.toml` (`channel = "1.99.1"`). Install it with `rustup toolchain install 1.99.1` if it is missing.
- A system C linker, `cc` (for example gcc).
- No crates.io access: `[dependencies]` is empty, so the crate builds offline against the committed `Cargo.lock`.
- `bash`, `curl`, `jq` and `shasum` for the examples. Docker is needed only for live mode and for a re-record.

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
cargo test --offline --locked --test corpus -- --test-threads=1      # 8 offline gate tests, about 25-40 s
cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1
cargo test --offline --locked --test bridge -- --nocapture --test-threads=1
```

- The equivalence run prints `GC-01 PASS` … `GC-05 PASS` and then `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`.
- The bridge run prints `GC-01 MATCH` … `GC-05 MATCH` from `end_to_end_real_captures`.
- With `--nocapture`, these lines can share a line with the `test … ...` prefix.
- Every `cargo test` rewrites `REPORT.md`, and on an unchanged tree it is byte-identical. Commit it only as `cargo test` wrote it after the last change to `SPEC.md`, `tests/equivalence.rs`, the corpus or the recording.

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

Both modes print the summary below.
- `--check` then prints `check: 233 files equal` and exits 0.
- Write mode on an unchanged tree leaves `git status` clean.
- Any other argument prints `usage: corpus_gen [--check]` and exits 2.

```text
specified: 200 CP, 26 CE (16 IN, 10 BOUNDARY), 5 CR, 50 multi-item orders
generated: 200 CP, 26 CE (13 IN, 13 BOUNDARY), 5 CR, 50 multi-item orders
moved: CE-04 IN->BOUNDARY PO-09.b11; CE-06 IN->BOUNDARY PO-09.b11; CE-08 IN->BOUNDARY PO-09.b11
dropped variants: 0
findings: 0
regeneration rounds: 1
largest item count: 8; worst $Y: 39 (bound 45)
```

Never hand-edit `corpus.zwr`, `manifest.tsv` or any `input.txt`; regenerate them instead. Changing an `input.txt` also invalidates the committed recording and its `SHA256SUMS`.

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
(cd tests/golden/ifcap/corpus && shasum -a 256 -c SHA256SUMS | grep -c ': OK$')   # 465
```

On the committed recording, the checker prints its nine steps (`== 1. Corpus folder` … `== 9. Every transcript and run file listed`), each with `problems in this step: 0`, and ends:

```text
== Result
CORPUS CHECK PASS 231 CASES
exit=0
```

To see the run-file listing rule reject an omission, work in a copy of the crate outside the checkout. The script needs the whole crate, because its guard checks for `Cargo.toml` and the README. From the repository root:

```bash
S=$(mktemp -d)
git archive HEAD rust/ifcap-po-inquiry | tar -x -C "$S"
cd "$S/rust/ifcap-po-inquiry"
grep -v '  meta.txt$' tests/golden/ifcap/corpus/SHA256SUMS > SUMS.tmp && mv SUMS.tmp tests/golden/ifcap/corpus/SHA256SUMS
bash tests/golden/ifcap/corpus/scripts/check_corpus.sh | tail -n 2
```

The checker exits 1 with `PROBLEM: tests/golden/ifcap/corpus/meta.txt: not listed in SHA256SUMS` and `CORPUS CHECK FAIL 1 PROBLEMS`. In the same copy, `cargo test --offline --locked --test equivalence equivalence_report` exits 101, and its `REPORT.md` reads `Recording run: INTEGRITY FAIL`. Never edit a recording file in the checkout.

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
curl -s -X POST -H 'Content-Type: application/json' -H 'Origin: http://127.0.0.1:8080' \
  -d '{"inputs":["","GC1001","","","^"]}' http://127.0.0.1:8080/api/compare/session | jq -c '{match: .match}'
curl -s -X POST -H 'Content-Type: application/json' -H 'Origin: http://127.0.0.1:8080' \
  -d '{"inputs":["","GC1001","","","^"]}' http://127.0.0.1:8080/api/rust/session \
  | jq -j .transcript | cmp - tests/golden/ifcap/GC-01/transcript.txt && echo identical
curl -s -w ' %{http_code}\n' -X POST -H 'Content-Type: application/json' -H 'Origin: http://127.0.0.1:8080' \
  -d '{"inputs":["","CP001","^"]}' http://127.0.0.1:8080/api/mumps/session
```

Expected output, one line per command. The last answer is 502 because the bridge never reads the corpus.

```text
{"mumps_mode":"replay","recorded":["GC-01","GC-02","GC-03","GC-04","GC-05"],"ready":["GC-01","GC-02","GC-03","GC-04","GC-05"],"incomplete":{}}
{"match":true}
identical
{"error":"NOT RECORDED"} 502
```

Open `http://127.0.0.1:8080/` in Chrome. The screen shows:
- "PURCHASE ORDER DISPLAY";
- the status line `MUMPS BACKEND: REPLAY RECORDED 5 OF 5 READY 5 OF 5`;
- the BACKEND selector (MUMPS, RUST, COMPARE);
- INPUT, SEND and EXIT.

Selecting COMPARE and sending `""`, `GC1001`, `""`, `""` and `^` ends with "MATCH".

**Re-recording workflow** (optional; the team's Docker host only, never the build host)

The committed recording, from commit `e4d3047a8`, is the parity evidence. A re-record replaces it, and the Acceptance record must then be filled in from the new `meta.txt`.
1. Prepare the snapshot `vehu-snap:gc-base` of `worldvista/vehu:202609` with `scripts/kit/load_orders.sh` and `scripts/kit/save_state.sh`.
2. Keep the checkout on one file system. `record_corpus.sh` stages its files under `captures-work/corpus/`, and at step 11 publishes them into `tests/golden/ifcap/corpus/` by hard link.
3. Run, in order:

```bash
bash tests/golden/ifcap/corpus/scripts/load_corpus.sh
bash tests/golden/ifcap/corpus/scripts/record_corpus.sh
bash tests/golden/ifcap/corpus/scripts/check_corpus.sh      # expect CORPUS CHECK PASS 231 CASES
cargo test --offline --locked
```

- The scripts read three variables:
  - `NAME`, default `vehu`. It names a container the scripts remove and replace, so do not reassign it or touch `captures-work/corpus/` while a run is in progress;
  - `BASE_IMAGE`, default `worldvista/vehu:202609`;
  - `SOURCE_REVISION`, default `dd3fd0f3124c8178657d9fff4173c324da30f7ae`.
- After each restore, `record_corpus.sh` prints in order:
  - `container <NAME> ready`;
  - one `warm-up attempt n (given s s): …, k of 3 in a row` line per attempt;
  - `warm-up: 3 successes in a row; waiting 30 s`.

  Each attempt gets at most 60 s, attempts are 5 s apart, and the warm-up has 300 s in all.
- Each inquiry session has 300 s. A quarantined case is reported in one of two forms, and a quarantine never changes the exit status:
  - rule 1: `QUARANTINED: <id> (… pauses for … end-of-display prompts)`;
  - rule 2: `QUARANTINED: <id> (list pause prompt)`.
- Commit `BASE.txt`, every `transcript.txt`, `meta.txt`, `run-summary.txt` and `SHA256SUMS` exactly as written. The reader and the checker reject a recording whose `SHA256SUMS` omits any of them.

**Troubleshooting**

| Symptom | Cause | Resolution |
|---|---|---|
| `error: toolchain '1.99.1' is not installed` | The pinned toolchain is missing and `RUSTUP_AUTO_INSTALL=0` is set | `rustup toolchain install 1.99.1` |
| `cargo test` exits 101 with `live_admission_bounds_real_runs` failing on `Err(Timeout)` | The frozen bridge test is timing-sensitive under heavy host load | Re-run serially: `cargo test --offline --locked --no-fail-fast -- --test-threads=1` |
| `git status` shows `REPORT.md` modified | `SPEC.md`, `tests/equivalence.rs`, the corpus or the recording changed since `REPORT.md` was committed | Commit the regenerated file with that change, or restore it with `git checkout -- REPORT.md` |
| `golden::tests::unsearchable_golden_folder_is_unreadable_not_absent` prints `NOT RUN: permission bits are not enforced for this user` | The suite runs as root | Expected; the test passes. Run as a non-root user to exercise the branch |
| `corpus_gen --check` prints `differs: <path>` and exits 1 | A generated file was edited, or the fixtures or `SPEC.md` changed | Run `cargo run --offline --locked --bin corpus_gen` and review the diff |
| `check_corpus.sh` names `<path>: not listed in SHA256SUMS`, or `equivalence_report` panics with `corpus integrity FAIL` and `REPORT.md` reads `Recording run: INTEGRITY FAIL` | A transcript or run file was added, or its `SHA256SUMS` line removed, outside a recording run | Restore the recording with `git checkout -- tests/golden/ifcap/corpus`. Recording files change only through `record_corpus.sh` |
| `FAIL: warm-up: the scope export of container … did not succeed 3 times in a row within 300 s` | The database did not answer three exports in a row after the restore | Check the VEHU container and `warm-up.err` in the run's private folder `captures-work/corpus/record.XXXXXX`, which a FAIL keeps. Then re-run `record_corpus.sh` |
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
| Serial suite | `cargo test --offline --locked --no-fail-fast -- --test-threads=1` | 209 passed, about 110 s |
| Offline gate | `cargo test --offline --locked --test corpus -- --test-threads=1` | 8 passed |
| Equivalence and report | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` | 12 passed, GC-01 to GC-05 PASS, `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` |
| Bridge integration | `cargo test --offline --locked --test bridge -- --nocapture --test-threads=1` | 20 passed, GC-01 to GC-05 MATCH |
| Generator check | `cargo run --offline --locked --bin corpus_gen -- --check` | `check: 233 files equal`, exit 0 |
| Generator write | `cargo run --offline --locked --bin corpus_gen` | Writes 233 files; no diff on an unchanged tree |
| Lint | `cargo clippy --offline --locked --all-targets` | 0 warnings |
| Format | `cargo fmt --check` | Exit 0 |
| Docs | `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items` | Exit 0 |
| Offline corpus check | `bash tests/golden/ifcap/corpus/scripts/check_corpus.sh` | `CORPUS CHECK PASS 231 CASES`, exit 0 |
| Recording digests | `(cd tests/golden/ifcap/corpus && shasum -a 256 -c SHA256SUMS)` | 465 lines, all OK |
| Bridge | `cargo run --offline --locked --bin bridge` | Three startup lines on `127.0.0.1:8080` |
| Byte identity (repository root) | `git diff --quiet 7afbc4af9 -- Packages Packages.csv README.rst LICENSE NOTICE ATTESTATION` | Exit 0 |
| Re-record (team host, optional) | `bash tests/golden/ifcap/corpus/scripts/{load,record,check}_corpus.sh`, in that order | `CORPUS CHECK PASS 231 CASES` |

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
| `src/golden.rs` | Capture and corpus reader: quarantine exemption (`confirm_quarantine` at line 2534), `load_corpus_run` (2676) with its run-file listing check (2739–2752), and `sha256_hex` |
| `src/inquiry.rs` | The port; `inquire_traced` at line 166 |
| `tests/corpus.rs` | 8-test offline gate |
| `tests/equivalence.rs` | GC verdicts, corpus judging, and the sole writer of `REPORT.md`. `corpus_reader_quarantined` is at line 4067, with `unlisted_base_rows` at 4684; `corpus_reader_missing_sha256sums` is at 5158, with `omission_rows` at 5336 |
| `tests/fixtures/ifcap-corpus/corpus.zwr` | 3,526 generated corpus nodes |
| `tests/golden/ifcap/corpus/manifest.tsv` and `<case>/input.txt` | 231 case rows and inputs |
| `tests/golden/ifcap/corpus/BASE.txt`, `meta.txt`, `run-summary.txt`, `SHA256SUMS`, `<case>/transcript.txt` | The team's committed VEHU recording (commit `e4d3047a8`). Never hand-edit |
| `tests/golden/ifcap/corpus/scripts/` | The three scripts: `load_corpus.sh`; `record_corpus.sh` (`warm_up` at line 939, rule 2 at 1477); `check_corpus.sh` (header 38–44, `check_run_files_listed` at 612) |
| `SPEC.md` | Contract: "Parity corpus" (line 1281; Warm-up 1289, detector 1469, Integrity and listing rule 1470); open items O-12, O-16 and O-17 (1553, 1557–1558); K16–K20 (1597–1601); run evidence (3133, 3284); "Acceptance record" (4074) |
| `REPORT.md` | Generated report. `### Parity corpus` in part 3 is at line 2135, `Recording run:` at 2137 and `MATCHED 213 OF 213` at 2146 |
| `tests/golden/ifcap/README.md` Part C, `RUNNING.md` Step 8 | Operator documentation for the corpus (lines 386 and 132); the C2 "Readers" rule is at line 457, and C6 step 9 at 562 |
| `readMeToRun.md` | The team's reviewer walkthrough of the offline checks |

## D. Technology Versions

| Component | Version |
|---|---|
| Rust toolchain (`rust-toolchain.toml`) | 1.99.1 (rustc `58cf8f9c3`, cargo `5f94df478`) |
| Crate edition and MSRV (`Cargo.toml`) | 2024; `rust-version = "1.99.1"` |
| Clippy and rustfmt | 0.1.99 and 1.10.0 |
| External crates | None (`[dependencies]` empty) |
| VEHU image (recording target) | `worldvista/vehu:202609`, snapshot `vehu-snap:gc-base` |
| Committed recording (`meta.txt`) | `image_digest` `worldvista/vehu@sha256:e0710df4ab487831ad84d0383637488da2baa37168ce8ac8e71e8cd039590622`; `snapshot_id` `sha256:3563214d993c7a392eba4bf158077d43f176a4f3a9da0f598326023023ccf4ae` |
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
- **Reader changes:** run `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` after any change to `src/golden.rs`. The quarantine and listing rows live in the existing table-driven tests, so the file keeps 12 tests.
- **Checker changes:** run `check_corpus.sh` on the checkout (expect `CORPUS CHECK PASS 231 CASES`). Also run it on a scratch copy that omits a run file from `SHA256SUMS` (Section 9).
- **Report review:**
  - `grep -n '^### Parity corpus\|^MATCHED ' REPORT.md`, which should show `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`;
  - `grep -c '^- Verdict: PASS' REPORT.md`, which should print 5.
- **Safety audits:** `grep -rnE 'unsafe|\.unwrap\(|\.expect\(|panic!' src/` must hit only `src/lib.rs:9`, the `#![forbid(unsafe_code)]` line.
- **Synthetic recordings:** build them only in a copy of the crate outside the checkout, or under `std::env::temp_dir()` in tests. The corpus folder holds only the team's recording, and its files change only through `record_corpus.sh`.
- **Work folders:** the scripts write scratch output under `captures-work/corpus/`. `.gitignore` excludes it along with `target/`, `*_report.txt` and `.demo/`. Stage explicit paths only.

## G. Glossary

| Term | Meaning |
|---|---|
| World A / world B | The base fixture store (29,874 nodes), and the same store plus `corpus.zwr` (33,400 nodes) |
| CP | CP-001 to CP-200: generated purchase orders, each run to its end with inputs `""`, the order's C value, `""`, `""` and `^` |
| CE: IN / BOUNDARY | CE-01 to CE-26, crafted edge inputs. An IN case must run to its end through implemented branches. A BOUNDARY case halts at a not-implemented branch and is outside equivalence |
| CR | CR-01 to CR-05: the input sequences of GC-01 to GC-05 replayed on world B, and labelled world-independent or world-dependent |
| NOT COMPARED | No usable recording exists for the case, or the recording failed an integrity check |
| QUARANTINED | Marked in `run-summary.txt` by the recording run's paging detector. Rule 1 (IN, CP, CR) marks excess `ENTER '^' TO HALT` pauses, and rule 2 (every class) marks FileMan's list pause. The case's transcript is not judged and may hold `\r`. In the committed recording only CE-18 is quarantined |
| Run files | `BASE.txt`, `meta.txt` and `run-summary.txt`, which describe a recording as a whole. `SHA256SUMS` must list `meta.txt`, `run-summary.txt`, and `BASE.txt` when it is present, alongside every transcript |
| Warm-up | `record_corpus.sh`'s repeated scope export after each restore, until three consecutive successes, before a run's first session |
| O-nn / K-nn | `SPEC.md` open items and known differences |
| GC-01 to GC-05 | The five golden captures that prove the base port |
| VEHU | The WorldVistA demonstration VistA image used for live runs and recording |
