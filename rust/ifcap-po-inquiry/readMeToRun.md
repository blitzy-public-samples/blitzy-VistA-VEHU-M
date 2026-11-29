# Run the parity check: IFCAP `EN3^PRCHRPT` (MUMPS) vs. the Rust port

This page shows a reviewer how to see, in a terminal, that the Rust crate `rust/ifcap-po-inquiry` matches the recorded output of the original VistA IFCAP routine, on the committed 231-case corpus. Steps 1 to 5 run offline in about five minutes and need no Docker. Step 6 is optional and needs Docker and the VEHU image.

What "pass" means here: for the 213 in-scope corpus cases the crate's output equals the recorded output of the original MUMPS routine, byte for byte after the normalisation rules in `SPEC.md`. It is evidence for this corpus, on the pinned image `worldvista/vehu:202609`, and nothing wider.

## Before you start
- A stable Rust toolchain. `rust-toolchain.toml` pins the version, and `rustup` installs it on first use.
- macOS or Linux, with `bash` and `git`.
- All commands run from the crate folder:

```
cd rust/ifcap-po-inquiry
```

## Step 1. Confirm the checkout
```
git status --short
ls tests/golden/ifcap/corpus/*/transcript.txt | wc -l
```
Expect no modified files, and `231`.

## Step 2. Check the recording is intact (offline)
```
bash tests/golden/ifcap/corpus/scripts/check_corpus.sh 2>&1 | tail -4
```
Expect the last line to read `CORPUS CHECK PASS 231 CASES`. This checks every file against `SHA256SUMS` (465 files), the run summary and the case list. It never touches Docker.

## Step 3. Run the whole test suite (offline)
```
cargo test --offline --locked --no-fail-fast -- --test-threads=1 2>&1 | grep -E "test result|FAILED|failed"
```
Expect these `test result: ok` lines: 169 passed (library), 20 passed (bridge), 8 passed (corpus), 12 passed (equivalence). That is 209 tests with 0 failed. It takes a few minutes.

If one library test, `bridge::tests::drain_discards_exactly_its_byte_budget`, fails on its own, it is a known timing-sensitive test (open item O-12 in `SPEC.md`). Rerun that test alone with `cargo test --offline --locked --lib drain_discards`.

## Step 4. See the parity verdicts
```
cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1 2>&1 | grep -E "GC-0[1-5]|^MATCHED|test result"
```
Expect `GC-01 PASS` to `GC-05 PASS`, then `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, then `test result: ok. 12 passed`. The test run also rewrites `REPORT.md`.

## Step 5. Read the evidence
```
grep -n "^MATCHED" REPORT.md
grep -n "^Recording run:" REPORT.md | cut -c1-110
grep -n "QUARANTINED" tests/golden/ifcap/corpus/run-summary.txt
```
Expect the `MATCHED 213 OF 213` line, a `Recording run:` line that ends in `exports=IDENTICAL runs=IDENTICAL`, and one quarantined case, `CE-18`. CE-18 is a BOUNDARY case: the original pages a help listing and writes a carriage return, so it is recorded but never compared byte for byte. `REPORT.md` part 3 lists the BOUNDARY cases and any dropped variants, which are the cases outside the 213.

Optional quality gates, all offline:
```
cargo clippy --offline --locked --all-targets
cargo fmt --check
RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items
cargo run --offline --locked --bin corpus_gen -- --check
```
Expect no warnings and exit status 0 for the first three, and `check: 233 files equal` for the last.

## Step 6 (optional). Re-record from the original system
This needs Docker Desktop, and the local image `vehu-snap:gc-base` built from `worldvista/vehu:202609`. It takes about 15 minutes, and it rewrites the committed recording files.
```
NAME=vehu-corpus caffeinate -i bash tests/golden/ifcap/corpus/scripts/load_corpus.sh 2>&1 | tee ~/load.log
NAME=vehu-corpus caffeinate -i bash tests/golden/ifcap/corpus/scripts/record_corpus.sh 2>&1 | tee ~/record.log
tail -6 ~/record.log
```
Expect `RESULT: LOADED`, then `RESULT: RECORDED 231 CASES` with `exports=IDENTICAL`, `runs=IDENTICAL` and `quarantined: 1 of 231`. Then repeat steps 2 to 4. On Linux, drop `caffeinate -i`. If a run stops on a stale lock, check that nothing is running with `pgrep -fl record_corpus.sh`, then remove the folder the message names.

To go back to the committed recording afterwards:
```
git checkout -- tests/golden/ifcap/corpus REPORT.md
```

## Open items
- `SPEC.md` "Acceptance record" is not signed. The process points V1 to V3 and the run-file listing rule V16 await a human decision (Project Guide, Section 2.2).
- The recording was made by the team on one Apple Silicon host with the amd64 image under emulation. `SPEC.md` O-16 and O-17 record this.
