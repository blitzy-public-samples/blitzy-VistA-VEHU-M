# 02 High-level design (P3-06)

The Rust side of this migration already exists once, and the design that made that one option work is the design every later option inherits. This document states it as the three things a builder is held to: what each component is responsible for and what it must never do, how a ported option is entered and what it reuses on the way, and how its parity with the original is checked. Placement is not decided here. [01 Target state architecture](01-target-state-architecture.md) (P3-05) chooses the module group a ported family's code lives in and names the shared owners by path, and its section 7 delegates this layer — component responsibilities, the entry trace and the parity check — to this file (`blueprint/plan/01-target-state-architecture.md:218`).

## Purpose and scope

Six sections answer the three questions. Section 1 gives one row per component: its path, its single responsibility, what it must never do, and the section that fixes that rule. Section 2 traces the entry path once per ported option class — the read-only option the crate has ported (OPTION `1901`), the entry-action variant the build section names and the delivery-order gate closes (OPTION `10270`), and the design a later family's option would follow, which nothing in this tree instantiates — and every step names a component from the section 1 table. Section 3 states the parity check per option: the input class, the two output elements, the unchanged store, and the verdict vocabulary with `NOT COMPARED` never a pass. Section 4 lists what the design deliberately excludes and where `SPEC.md` states each exclusion. Section 5 draws the interaction. Section 6 names what this document leaves to its siblings.

Out of scope here, and named so that no reader takes this file for more than it is. No order of work: `13-implementation-sequencing.md` (P4-05) states it. No effort, duration or price: `10-effort-estimation.md` (P4-04), `21-delivery-timeline.md` (P5-03) and `24-pricing.md` (P5-06) state them. No future contract for an interface outside the crate: `03-target-integration-architecture.md` (P3-09), present in this tree at `blueprint/plan/03-target-integration-architecture.md`. No retain, modify, add or retire verdict: `04-current-to-future-gap-analysis.md` (P3-04), also present at `blueprint/plan/04-current-to-future-gap-analysis.md`. No recording procedure, no review window and no acceptance act: `16-master-test-strategy.md` (P4-10) and `23-validation-and-acceptance-framework.md` (P5-05) state them and both are present at `blueprint/plan/16-master-test-strategy.md` and `blueprint/plan/23-validation-and-acceptance-framework.md`; section 3.5 still states the check as the crate performs it today, in this document's own terms and quoting no row of either, and tags the acceptance act `NOT VERIFIED`.

## Sources read

Every source below was opened at the lines given while this document was written. The crate's own sources and tests are the primary evidence, because the design is what the code does rather than what a plan would like it to do.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The crate root | `rust/ifcap-po-inquiry/src/lib.rs` | read directly: `#![forbid(unsafe_code)]` at `rust/ifcap-po-inquiry/src/lib.rs:9`, the module declarations at `:13-18`, the private `mumps` module at `:17`, the two re-exports at `:20-21` | the public surface, and the fact that `mumps` is deliberately outside it | VERIFIED |
| The ported workflow | `rust/ifcap-po-inquiry/src/inquiry.rs` | read directly: the module doc at `:1-3` and `:13-20`, `InquiryOutput` at `:46-60`, `InquiryError` at `:70`, `STUB_CONTEXT` at `:117-122`, `inquire` at `:156`, `inquire_traced` at `:166`, the session entry at `:186-190`, the variant comment at `:397-400`, the index selection at `:715-716`, the screen predicate at `:1078-1091` | every row about `src/inquiry.rs`, trace A and trace B | VERIFIED |
| The session model | `rust/ifcap-po-inquiry/src/mumps.rs` | read directly: the output limit at `:544`, the `Session` doc and fields at `:586-598`, `new` at `:604`, `read` at `:630`, `output_limit_crossed` at `:651`, `write` at `:658`, `nl` at `:667`, `tab` at `:681`, `bell` at `:697`, `reset_position` at `:712`, `form_feed` at `:737`, `into_transcript_at_prompt` at `:776` | what the session owns and what no other component may re-implement | VERIFIED |
| The store | `rust/ifcap-po-inquiry/src/store.rs` | read directly: `StoreError` at `:144`, `Store` at `:176`, `Store::from_zwr` at `:198`, `load_fixtures` at `:345` | the two doors to the data and the immutability rule | VERIFIED |
| The capture and corpus reader | `rust/ifcap-po-inquiry/src/golden.rs` | read directly: `CAPTURE_FILES` at `:61`, `META_KEYS` at `:74`, `EXIT_INPUT` at `:89`, the six `CHECKS` at `:114`, `split_input_lines` at `:141`, `validate_context` at `:516`, `Readiness` at `:1198`, `readiness` at `:1217`, `CaseLoad` at `:1315`, `load_case` at `:1348`, `load_corpus_case` at `:2161`, `CorpusRun` at `:2298`, `load_corpus_run` at `:2676`, `sha256_hex` at `:3302` | the fail-closed contract of section 1 and section 3 | VERIFIED |
| The corpus model | `rust/ifcap-po-inquiry/src/corpus.rs` | read directly: `world_a_dir` at `:200`, `corpus_zwr_path` at `:209`, `run_case` at `:272`, `world_b` at `:391`, `Class` at `:508` | the world B path and the fact that the corpus runs the port through `inquire_traced` | VERIFIED |
| The offline corpus gate | `rust/ifcap-po-inquiry/tests/corpus.rs` | read directly: its module doc at `:1-20` and its import of `ifcap_po_inquiry::inquiry::inquire_traced` at `:35` | the rule that the gate reads no recording and writes nothing | VERIFIED |
| The bridge | `rust/ifcap-po-inquiry/src/bridge.rs` | read directly: `LIVE_TIMEOUT` at `:115`, `LIVE_OUTPUT_LIMIT` at `:116`, `MumpsMode` at `:142`, `serve` at `:169`, `is_loopback_host` at `:1007`, the replay adapter's `inquire` at `:1934` | the one Rust-only interface and its loopback bound | VERIFIED |
| The harness and report writer | `rust/ifcap-po-inquiry/tests/equivalence.rs` | read directly: the import at `:81`, `evaluate` at `:491`, `compare` at `:518`, the store clone at `:545` and the store-changed cause at `:565-569`, the verdict constants at `:621-624`, the in-scope count at `:845-853`, `session_verdict` at `:952`, the byte equality at `:958`, the report builder at `:1473`, `equivalence_report` at `:1937` | the parity check as it is actually performed, verdict by verdict | VERIFIED |
| The recorded instance | `rust/ifcap-po-inquiry/REPORT.md` | read directly: the part 2 heading at `:2079`, the GC-01 verdict at `:2083`, the corpus count table at `:2141-2144`, the `MATCHED` line at `:2146` | the instance section 3.4 quotes | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | read directly: workflow selection at `:42-59` with the `10270` row at `:53`, "Port rules" at `:1051-1060`, "Stubs" at `:1062`, "Flagged hard-MUMPS features" at `:1092`, "Unexercised branches" at `:1119`, "Scope statement" at `:1266`, "Exit input" at `:1277`, "Parity corpus" at `:1281`, "Delivery order variant" at `:4100-4199` | which rule fixes which prohibition in section 1 and section 4 | VERIFIED |
| The option records | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly: the OPTION `1901` record at `:14687-14691` and the OPTION `10270` record at `:81148-81153` | the entry action and action each trace starts from | VERIFIED |
| The variant's source | `Packages/IFCAP/Routines/PRCHRPT.m`, `Packages/IFCAP/Routines/PRCHPAT.m` | read directly: the screen and the entry call at `:9-13` of the first, the index selection and the screen string at `:78-84` of the second | the two operands trace B turns on | VERIFIED |
| The sibling that owns placement | `blueprint/plan/01-target-state-architecture.md` | read directly: the seven owners at `blueprint/plan/01-target-state-architecture.md:148-158`, the delegation to this file at `:218` | what this document must not restate, and what it owns | VERIFIED |
| The case record and the ledger | `blueprint/plan/CASE.md`, `blueprint/plan/STATUS.md`, `blueprint/plan/DEGRADATION-LOG.md` | read directly: the parity reference of the case at `blueprint/plan/CASE.md:171`, the `INC-1` row at `blueprint/plan/STATUS.md:102`, the increment's log entry at `blueprint/plan/DEGRADATION-LOG.md:137` and the absent recording at `:173` | the parity reference of section 3 and the closed increment of section 2.3 | VERIFIED |

## How produced

| Step | Method | Result | Tag |
|---|---|---|---|
| Component rows | each row traced from a module's own declarations and doc comments, opened at the line cited in the table above; the prohibition taken from the rule that already exists in `SPEC.md` or in the sibling that names the owner, never invented for this document | `9` rows — eight of code and tests and the source contract — every path and line opened in this checkout | VERIFIED |
| Entry traces A and B | walked backwards from the harness call site to the option record, one step per component crossing, with the component named on every step | `11` steps for OPTION `1901` and `6` for OPTION `10270`, none unnamed | VERIFIED |
| Entry trace C | the same walk performed against the design rules of P3-05 section 1 for a family with no ported option, so that no step asserts code that does not exist | `8` steps, every row tagged `INFERRED`, because it is a design rather than a measurement | INFERRED |
| Parity rules | read from the harness and the reader as they are coded, not restated from a plan: the input class from `golden`, the two output elements from `InquiryOutput`, the unchanged store from the harness's clone compare, the verdicts from their constants | sections 3.1 to 3.3, one row per element | VERIFIED |
| The recorded instance | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` from `rust/ifcap-po-inquiry/`, run on this host while this document was written, with `sha256sum` over `REPORT.md` taken before and after the run | exit status `0`, `12` tests passed, `GC-01 PASS` to `GC-05 PASS` printed, `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` printed, and `REPORT.md` at `sha256 50a067009ff7af80efd98ec7ae8906956ae72267e6f4c21c05c47cc7e4b4d8e4` either side of the run | VERIFIED |

No figure in this document was measured twice: the crate's own tests measured the instance section 3.4 quotes, and the counts it states are the ones the committed evidence already holds.

## Assumptions

- A ported option's design is a property of the component that implements it, not of the option: every later option enters through the same public surface, reads the same store and writes through the same session, so a new option adds a contract set to a family module and changes no shared owner (`rust/ifcap-po-inquiry/src/lib.rs:20-21`, `blueprint/plan/01-target-state-architecture.md:148-158`). — VERIFIED
- The identity of every session is fixed at build time and no caller supplies one: `STUB_CONTEXT` holds `DUZ` `.5`, `IOF` `#`, `IOSL` `60` and `STATION` `500`, and the capture reader rejects a recorded context that differs key by key (`rust/ifcap-po-inquiry/src/inquiry.rs:117-122`; `validate_context` at `rust/ifcap-po-inquiry/src/golden.rs:516`). That is CC-1, and it is what makes two transcripts comparable at all. — VERIFIED
- The ported code performs no store write, so the design has no write path to audit: the inquiry takes `&Store`, and the original's own non-business writes — `^DISV`, the word-wrap scratch under `^UTILITY($J,"W")` and `^TMP($J,"W")`, the DEVICE open count — are documented and not reproduced (`rust/ifcap-po-inquiry/src/inquiry.rs:22-26`; `rust/ifcap-po-inquiry/SPEC.md:1266`). That is CC-2. — VERIFIED
- One component owns each shared behaviour and no family module copies it: the owners are `src/mumps.rs`, `src/store.rs`, `src/golden.rs`, `src/corpus.rs`, `tests/equivalence.rs` and `src/bridge.rs` (`blueprint/plan/01-target-state-architecture.md:150-158`). That is CC-4, and section 1.2 states the rule a builder must keep. — VERIFIED
- A branch is carried over only where the branch inventory resolves it and a case exercises it; a branch no case exercises is not implemented, and a session that reaches it ends after the last prompt written with nothing invented (`rust/ifcap-po-inquiry/src/inquiry.rs:13-20`; `rust/ifcap-po-inquiry/SPEC.md:1051-1060`). That is CC-5, and it is why trace B stops where it does rather than describing a variant. — VERIFIED
- The transcript belongs to the side the recording was made from: a recording of the original is evidence about the original and never a specification for Rust, and no Rust output becomes an expected value (`blueprint/plan/CASE.md:171`; `rust/ifcap-po-inquiry/SPEC.md:1281`). — VERIFIED

## Open questions

- Whether a later family's option can be entered through the same `InquiryOutput` and `InquiryError` shapes. Trace C assumes it can, so that the harness compares one shape for every option, but no second option is ported and nothing exercises the assumption (`rust/ifcap-po-inquiry/src/inquiry.rs:46-60`). — INFERRED
- Whether the option record has to be read at run time or only when the contract is derived. Trace A treats it as a build-time input, because the crate reads no `19+OPTION.zwr` and the option's entry action is empty, while OPTION `10270`'s non-empty entry action is precisely what a variant would need carried (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`; `:81148-81153`). — INFERRED
- Which artifact defines the act of acceptance, and therefore when a `MATCH` stops being evidence and becomes authority. `23-validation-and-acceptance-framework.md` (P5-05) does, at `blueprint/plan/23-validation-and-acceptance-framework.md`; section 3.5 states the preconditions in its own terms, quoting no row of it, and tags that step `NOT VERIFIED` for that reason. — NOT VERIFIED
- Whether the equivalence suite's verdicts can be claimed by this document or belong to the package-wide gate. `blueprint/plan/STATUS.md:110` records the `209`-test baseline `RUN`, measured on this tree and recorded at `blueprint/plan/DEGRADATION-LOG.md:47`, so the package-wide gate ran here and the verdicts it reaches are run results rather than another step's; the one act the boundary integration step owns is `SC-11`'s re-execution of that same set over the combined tree, the clause `SC-11` itself carries, so section 3.4 claims only the single equivalence target it ran itself and states its scope. — VERIFIED

## Missing

- `blueprint/plan/03-target-integration-architecture.md` (P3-09) owns the future contract of every interface outside the crate, and this document takes none from it: it names the crate's own interfaces — the public surface and the loopback bridge — and states no contract for any interface outside the crate, which is that artifact's subject.
- `blueprint/plan/04-current-to-future-gap-analysis.md` (P3-04) owns the package verdicts, and this document takes none from it: section 1 says what a component must never do; it says nothing about retaining, modifying, adding or retiring a package.
- `blueprint/plan/05-functional-requirements.md` (P3-02), `06-functional-parity-matrix.md` (P3-11), `07-requirements-traceability-matrix.md` (P3-12), `15-migration-strategy.md` (P4-07), `16-master-test-strategy.md` (P4-10), `22-customer-responsibilities.md` (P5-04) and `23-validation-and-acceptance-framework.md` (P5-05) are the owners of the requirements, the parity rows, the traceability rows, the switch-over rule, the test procedure, the customer obligations and the acceptance procedure, none of which this document states. `16` is the one this document leans on: it states the test procedure and who records a capture, so section 3 names that artifact as the owner of the procedure and states the check as the crate performs it in this document's own terms, quoting no row of it. Every claim in section 3 that turns on the acceptance act is tagged `NOT VERIFIED` for that reason.
- `blueprint/plan/00-index.md` is the artifact that addresses these 24 files. This document does not depend on it.

## 1 Component responsibilities on the Rust side

Nine rows follow. Eight are code and tests, and the ninth is the contract that fixes what they must do, because every prohibition below is already stated there and a builder reads the two together. The owner column is P3-05's: that artifact names the seven shared owners by path (`blueprint/plan/01-target-state-architecture.md:148-158`) and this one adds the responsibility and the prohibition, which is what a builder reads before adding a line.

### 1.1 The components

| Component | Path | Single responsibility | What it must never do | The section that fixes that rule | Tag |
|---|---|---|---|---|---|
| The crate root | `rust/ifcap-po-inquiry/src/lib.rs` | Declare the crate's modules and re-export the six symbols a caller outside the crate may name — `inquire`, `InquiryError`, `InquiryOutput`, `STUB_CONTEXT`, `Store` and `StoreError` — under the crate-wide `#![forbid(unsafe_code)]` at `rust/ifcap-po-inquiry/src/lib.rs:9` | Hold behaviour, or widen `mumps` past `pub(crate)`: the module is declared private because nothing in it is wider than the crate (`rust/ifcap-po-inquiry/src/lib.rs:11-17`) | Section 1.2; `rust/ifcap-po-inquiry/SPEC.md:1051-1060` Safety bullet; `blueprint/plan/01-target-state-architecture.md:157` | VERIFIED |
| The ported workflow | `rust/ifcap-po-inquiry/src/inquiry.rs` | The one inquiry operation and the contracts behind it: `inquire` at `:156` runs a session of OPTION `1901`'s entry point `EN3^PRCHRPT`, `inquire_traced` at `:166` returns the same session with the branch ID the corpus classifies by, and contracts PO-02 to PO-41 are the private functions it calls in the original's order (`:5-11`) | Write the store, evaluate M text, accept an identity from its caller, reproduce the original's non-business writes, or keep a byte written after the last prompt (`rust/ifcap-po-inquiry/src/inquiry.rs:13-26`) | `rust/ifcap-po-inquiry/SPEC.md:1051-1060` State and "Transcript versus `Err`" bullets; section 2.2 steps 5 to 9; CC-1, CC-2, CC-5 | VERIFIED |
| The session model | `rust/ifcap-po-inquiry/src/mumps.rs` | The principal device of one session: `read` without echo at `:630`, `write`, `nl`, `tab`, `bell`, `reset_position` and `form_feed` at `:658-737` as M's `WRITE` evaluates them, `$X` and `$Y` tracked as those writes move them, and the transcript cut at the last prompt, all bounded by `SESSION_OUTPUT_LIMIT` of `1,048,576` bytes at `:544`, derivation: the constant's own value | Echo input, parse or interpret M, expose a wider type than the crate, or let the transcript pass its limit | `rust/ifcap-po-inquiry/SPEC.md:1051-1060` READ and WRITE bullet; `blueprint/plan/01-target-state-architecture.md:152` | VERIFIED |
| The store | `rust/ifcap-po-inquiry/src/store.rs` | The immutable ZWR store and the only two doors to the data: `Store::from_zwr` at `:198` parses an export, `load_fixtures` at `:345` loads a fixture world, and a contract reads through a borrowed `&Store` | Take a write, open a capture, corpus or recording file, or become a second reader of a `.zwr` file beside those two functions | `rust/ifcap-po-inquiry/SPEC.md:1051-1060` State bullet; `blueprint/plan/01-target-state-architecture.md:153`; CC-3 | VERIFIED |
| The capture and corpus reader | `rust/ifcap-po-inquiry/src/golden.rs` | The only reader of any capture or corpus file, and the fail-closed contract behind a verdict: `readiness` at `:1217` evaluates the six checks of `:114`, `validate_context` at `:516` holds a recorded context to `STUB_CONTEXT`, `load_case` at `:1348` and `load_corpus_case` at `:2161` return `Absent`, `NotRecorded` or `Unreadable` rather than a pass, `load_corpus_run` at `:2676` verifies a recording run, and `sha256_hex` at `:3302` is the one digest | Return a pass for a case whose readiness or integrity check failed, normalise or edit a capture, or write anything at all | Section 3.2; `blueprint/plan/CASE.md:171`; `blueprint/plan/01-target-state-architecture.md:154` | VERIFIED |
| The corpus model and its gate | `rust/ifcap-po-inquiry/src/corpus.rs`, `rust/ifcap-po-inquiry/tests/corpus.rs` | The deterministic corpus: world A at `:200`, the committed corpus export at `:209`, the case runner at `:272`, world B at `:391` and the four case classes at `:508`; the offline gate proves the generator reproducible and every committed case ends as its class says (`rust/ifcap-po-inquiry/tests/corpus.rs:1-20`) | Read a recording, write a committed fixture or a capture, or become the origin of an expected value | `rust/ifcap-po-inquiry/SPEC.md:1281`; `blueprint/plan/01-target-state-architecture.md:155` | VERIFIED |
| The loopback bridge | `rust/ifcap-po-inquiry/src/bridge.rs` | The one server the crate has: `serve` at `:169` answers the page, the status route and the session endpoints, `MumpsMode` at `:142` selects the replay or the live back-end, and the live adapter is bounded by `LIVE_TIMEOUT` at `:115`, `LIVE_OUTPUT_LIMIT` at `:116` and its slot count | Bind anything other than a loopback address (`is_loopback_host`, `:1007`), run a container in replay mode, carry an identity of its own, or decide a parity verdict | `rust/ifcap-po-inquiry/SPEC.md:1266`; `blueprint/plan/01-target-state-architecture.md:158` | VERIFIED |
| The harness and report writer | `rust/ifcap-po-inquiry/tests/equivalence.rs` | The parity check and the only writer of `REPORT.md`: `evaluate` at `:491` and `compare` at `:518` judge a recorded case, `session_verdict` at `:952` judges a corpus case by byte equality, the verdict constants sit at `:621-624`, and `equivalence_report` at `:1937` writes parts 1 to 3 | Edit a capture so a case passes, derive an expected value from Rust output, or write `REPORT.md` from anything other than a comparison | Section 3.3; `blueprint/plan/01-target-state-architecture.md:156` | VERIFIED |
| The source contract | `rust/ifcap-po-inquiry/SPEC.md` | Documentation, not code: it holds what was derived from the M source and the data dictionary — the contract set PO-01 to PO-41 at `:249-276`, the port rules at `:1051-1060`, the stubs at `:1062`, the branch inventory at `:1119`, the flagged hard-MUMPS features at `:1092` and the gate records — and every rule in it carries a citation to a routine line or a dictionary node | State a rule without a citation, leave a departure the code makes uncorrected and unrecorded, or be edited to make a branch look implemented | `rust/ifcap-po-inquiry/SPEC.md:249-276` and `:1051-1092`; section 2 of this document | VERIFIED |

### 1.2 The rules the table imposes

- A caller outside the crate names only the public surface, and a module inside it calls an owner rather than wrapping one. A helper that "just" reformats a store lookup or re-derives `$X` is the beginning of a second answer to the same question, and the two answers disagree at the first capture that exercises the difference (`rust/ifcap-po-inquiry/src/lib.rs:20-21`). — VERIFIED
- A family module holds ported options and nothing shared: the behaviour it needs is already owned by one of the components above, and a copy of it in a family module is a defect rather than a style question (`blueprint/plan/01-target-state-architecture.md:160`). — VERIFIED
- A component that does not exist is added to one of these owners or to none. A family that needs a facility the crate lacks waits on the decision P3-05 section 4 states — the facility stays in M — rather than growing a local version of it (`blueprint/plan/01-target-state-architecture.md:162-176`). — VERIFIED
- Only the harness writes a verdict and only the reader reads a capture. A component that reported its own pass would break the one property the evidence chain has: that a case's state is decided in one place from files read in one place (`rust/ifcap-po-inquiry/tests/equivalence.rs:1937`; `rust/ifcap-po-inquiry/src/golden.rs:1348`). — VERIFIED

## 2 How a ported option is entered

An option is entered as a record and run as a session. The record says which routine runs and what is set before it runs; the session is what the crate reproduces. The traces below follow that path once per class of ported option, and every step names a component of section 1.1 or states that the step is the caller's.

### 2.1 Trace A — the ported read-only option, instantiated by OPTION 1901

OPTION `1901` `PRCH DISPLAY PO` is type `R`, has an empty entry action and runs `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`). It is the option the crate has ported, so this trace is the design in its realised form.

| Step | What happens | Component that performs it | Evidence | Tag |
|---|---|---|---|---|
| 1 | The option record is read once, when the contract is derived rather than at run time: name, type, empty entry action, action `EN3^PRCHRPT` | `src/inquiry.rs`, which holds the result as contract PO-01 and names the option and its action in its module doc | `Packages/Kernel/Globals/19+OPTION.zwr:14687-14691`; `rust/ifcap-po-inquiry/src/inquiry.rs:1-3` | VERIFIED |
| 2 | The caller enters through the public surface, naming `inquire` and nothing else of the workflow | `src/lib.rs` re-exports it at `:20-21`; `inquire` itself is at `src/inquiry.rs:156` | `rust/ifcap-po-inquiry/src/lib.rs:20-21` | VERIFIED |
| 3 | The caller supplies the input class: the ordered answers to the option's READ prompts, one typed line each without its terminator, the last of them the exit input `^` | the caller; in the harness the lines come from the capture reader's splitter | `rust/ifcap-po-inquiry/src/golden.rs:89`; `split_input_lines` at `:141` | VERIFIED |
| 4 | The caller supplies the store as a borrowed `&Store`, loaded from a fixture world through the store's loader; no component below opens a `.zwr` file | `src/store.rs` | `load_fixtures` at `rust/ifcap-po-inquiry/src/store.rs:345` | VERIFIED |
| 5 | A session is opened over the input lines, and the fixed identity applies to it: no caller has a parameter for it | `src/mumps.rs` for the session; `src/inquiry.rs` for `STUB_CONTEXT` | `Session::new` at `rust/ifcap-po-inquiry/src/mumps.rs:604`; `rust/ifcap-po-inquiry/src/inquiry.rs:117-122` and `:186` | VERIFIED |
| 6 | The workflow runs the original's tags in the original's order, from the station stub to the order loop, and reaching an unimplemented branch ends the session after the last prompt written | `src/inquiry.rs` | `rust/ifcap-po-inquiry/src/inquiry.rs:186-190` with the contracts at `:5-11` | VERIFIED |
| 7 | The lookup is set up: the index the search starts on and the screen an entry must pass are the two parameters the flow holds | `src/inquiry.rs` | the index at `rust/ifcap-po-inquiry/src/inquiry.rs:715-716`; `screen_passes` at `:1078-1091` | VERIFIED |
| 8 | Every character the display writes goes through the session, which tracks `$X` and `$Y` as it goes and refuses the write that would pass its limit; every READ consumes one input line and echoes nothing | `src/mumps.rs` | `write` at `rust/ifcap-po-inquiry/src/mumps.rs:658`; `read` at `:630`; the limit at `:544` | VERIFIED |
| 9 | The session returns the transcript and the entry point's return value as one value, with the process-exit newline on normal completion and no byte after the last prompt on a cut session | `src/inquiry.rs` returns `InquiryOutput`; `src/mumps.rs` holds the cut transcript | `rust/ifcap-po-inquiry/src/inquiry.rs:46-60` and `:190`; `into_transcript_at_prompt` at `rust/ifcap-po-inquiry/src/mumps.rs:776` | VERIFIED |
| 10 | The harness loads the recorded case, validates its context, runs the same `inquire` over the same world and compares the two output elements | the harness: `src/golden.rs` for the case, `src/inquiry.rs` for the session, `tests/equivalence.rs` for the comparison | `evaluate` at `rust/ifcap-po-inquiry/tests/equivalence.rs:491`; `compare` at `:518`; `validate_context` at `rust/ifcap-po-inquiry/src/golden.rs:516` | VERIFIED |
| 11 | The verdict and the run evidence are written to the one report file | `tests/equivalence.rs` | `equivalence_report` at `rust/ifcap-po-inquiry/tests/equivalence.rs:1937`; the part 2 verdicts at `rust/ifcap-po-inquiry/REPORT.md:2081-2114` | VERIFIED |

The bridge is the second caller and changes nothing in the trace: its replay adapter answers a session request from the recorded captures and reaches the same `inquire` over the same store, so steps 2 to 9 run unchanged (`rust/ifcap-po-inquiry/src/bridge.rs:1934`). — VERIFIED

### 2.2 Trace B — the entry-action variant, instantiated by OPTION 10270

OPTION `10270` `PRCH DISPLAY DELIVERY ORDER` is type `R`, sets `PRCHDELV=1` in its entry action, kills it on exit and runs the same `EN3^PRCHRPT` (`Packages/Kernel/Globals/19+OPTION.zwr:81148-81153`). With the flag set, the option replaces the default method-of-purchase screen with `$P($G(^(23)),U,11)="D"` (`Packages/IFCAP/Routines/PRCHRPT.m:11`) and takes the `APCD` arm of the index selection instead of `C` (`Packages/IFCAP/Routines/PRCHPAT.m:80`). It is the increment the build section names, and the delivery-order gate closes it on this tree, so this trace is the design of a class with no implementation.

| Step | What happens | Component that performs it | Evidence | Tag |
|---|---|---|---|---|
| 1 | The option record is read: type `R`, entry action `S PRCHDELV=1`, exit action `K PRCHDELV`, action `EN3^PRCHRPT` | the contract, which does not exist for this option | `Packages/Kernel/Globals/19+OPTION.zwr:81148-81153` | VERIFIED |
| 2 | The entry action would have to be carried into the session, and the crate carries no option record and no entry-action handling: the selection survives only as a comment above the fixed index, and the source says the variant needs locals this option never sets | `src/inquiry.rs` | `Packages/IFCAP/Routines/PRCHRPT.m:11`; `rust/ifcap-po-inquiry/src/inquiry.rs:397-400` and `:715-716` | VERIFIED |
| 3 | The screen and the index would be two parameters of the existing flow, not a second function copying it: the flow already holds both, at the index selection and in the screen predicate | `src/inquiry.rs` | `rust/ifcap-po-inquiry/src/inquiry.rs:715-716`; `:1078-1091` | VERIFIED |
| 4 | One of the two operands the variant turns on is absent from the export — the file-442 `APCD` cross-reference — while the other, the node-23 piece-11 field the screen tests, is present as 442,48 `TYPE OF ORDER` at `Packages/VA FileMan/Globals/DD.zwr:514968`, and that one absence closes the gate, so step 1 ends the trace: no store is read, no session opens, no transcript exists and no case exists | `rust/ifcap-po-inquiry/SPEC.md`, whose gate record is this increment's whole deliverable | `rust/ifcap-po-inquiry/SPEC.md:4117-4130`; `blueprint/plan/STATUS.md:102`; `Packages/VA FileMan/Globals/DD.zwr:514968` | VERIFIED |
| 5 | A delivery case, were one recorded, would be `NOT COMPARED` and never `PASS`, because no recording of the variant exists | `src/golden.rs`, whose default for a case with no recording is the non-pass state | `blueprint/plan/DEGRADATION-LOG.md:173`; `rust/ifcap-po-inquiry/src/golden.rs:2676` | VERIFIED |
| 6 | The increment's delivered form is the gate record itself: the one absent definition, the branch rows for the variant, the four statements verified before any change and the measured size of zero | `rust/ifcap-po-inquiry/SPEC.md` | `rust/ifcap-po-inquiry/SPEC.md:4100-4199` | VERIFIED |

Step 3 is the design decision this document owes a later builder: a variant is a parameterisation of `en3_prchpat` and `screen_passes`, and a second function that re-runs the flow with a different index would be a second port of the same option (`rust/ifcap-po-inquiry/src/inquiry.rs:705-716`). — INFERRED

### 2.3 Trace C — a later family's option, which nothing in this tree instantiates

The target stated by P3-05 is one module group per work-package family, one entry point per ported option inside it, and the shared owners used as they stand (`blueprint/plan/01-target-state-architecture.md:75-77`). A later option would be entered like this, and no step below is realised anywhere in the crate.

| Step | What happens | Component that performs it | Evidence | Tag |
|---|---|---|---|---|
| 1 | The option is admitted only if its entry point resolves in the option register and a case exercises the branch, so the record and the closure are read before any code is written | the contract, `rust/ifcap-po-inquiry/SPEC.md`, for the rule; the closure data is `blueprint/understand/data/closures.csv` | `blueprint/plan/01-target-state-architecture.md:75`; `rust/ifcap-po-inquiry/SPEC.md:1051-1060` | INFERRED |
| 2 | Its contract set is derived from the M source and the dictionary, in the shape PO-01 to PO-41 already has, before any Rust is written | the contract document, `rust/ifcap-po-inquiry/SPEC.md` | `rust/ifcap-po-inquiry/SPEC.md:249-276` | INFERRED |
| 3 | The ported code lands in its family's module group, and the module is declared and re-exported at the crate root in the shape the reference already uses | the new family module plus `src/lib.rs` | `rust/ifcap-po-inquiry/src/lib.rs:13-21`; `blueprint/plan/01-target-state-architecture.md:77` | INFERRED |
| 4 | It reuses the shared session, so it writes through the same `$X`/`$Y` model, the same form feed and the same limit instead of growing its own | `src/mumps.rs` | `rust/ifcap-po-inquiry/src/mumps.rs:544-598` | INFERRED |
| 5 | It reuses the shared store and takes a borrowed `&Store`, so the read-only claim holds without a new statement | `src/store.rs` | `rust/ifcap-po-inquiry/src/store.rs:176-198` | INFERRED |
| 6 | It returns the same output shape, so the harness compares one value type for every option | `src/inquiry.rs` holds `InquiryOutput`; a later family reuses it | `rust/ifcap-po-inquiry/src/inquiry.rs:46-60` | INFERRED |
| 7 | Its cases are read through the one capture reader, which grows an add-only loader for the family rather than a reader of its own | `src/golden.rs` | `rust/ifcap-po-inquiry/src/golden.rs:1348`; `blueprint/plan/01-target-state-architecture.md:154` | INFERRED |
| 8 | Its verdicts use the vocabulary the harness already has, with a case that has no recording `NOT COMPARED` | `tests/equivalence.rs` | `rust/ifcap-po-inquiry/tests/equivalence.rs:621-624` | INFERRED |

### 2.4 The shape every trace shares

Read together, the three traces cross the same six links, and the last two columns name where a realised trace and a designed one stand. No link is unnamed in any of them.

| Link | What crosses it | Component that owns it | Realised in trace A at | Designed in trace C at | Tag |
|---|---|---|---|---|---|
| The record | the option, its type and its actions | the contract `rust/ifcap-po-inquiry/SPEC.md`, which holds what was derived from it | step 1 | steps 1 and 2 | VERIFIED |
| The surface | the one call a caller makes | `rust/ifcap-po-inquiry/src/lib.rs` | step 2 | step 3 | VERIFIED |
| The store | the immutable data the session reads | `rust/ifcap-po-inquiry/src/store.rs` | step 4 | step 5 | VERIFIED |
| The session | the transcript, `$X` and `$Y`, the limit | `rust/ifcap-po-inquiry/src/mumps.rs` | steps 5, 8 and 9 | step 4 | VERIFIED |
| The workflow | the original's tags in the original's order | `rust/ifcap-po-inquiry/src/inquiry.rs` | steps 6 and 7 | step 6 | VERIFIED |
| The evidence and the verdict | the capture read, the comparison made, the verdict written | `rust/ifcap-po-inquiry/src/golden.rs` and `rust/ifcap-po-inquiry/tests/equivalence.rs` | steps 10 and 11 | steps 7 and 8 | VERIFIED |

## 3 How parity is checked, per ported option

Parity is a claim about three things and nothing else: the inputs the session was given, the bytes and the return value it produced, and the store it left behind. Anything outside them — an internal data structure, a routine's line count, a log line — is not parity, and a case that differs there is not a mismatch. This is the parity reference the case record adopts (`blueprint/plan/CASE.md:171`) and the one the crate's evidence chain was built to serve (`rust/ifcap-po-inquiry/SPEC.md:1281`).

### 3.1 The input class

The input class is the ordered answers to the option's READ prompts, each one typed line without its terminator, ending with the exit input `^` where the option takes one (`rust/ifcap-po-inquiry/src/golden.rs:89`; `rust/ifcap-po-inquiry/SPEC.md:1277`). It is a file, not a procedure: a capture's `input.txt` is split by `golden::split_input_lines` (`rust/ifcap-po-inquiry/src/golden.rs:141`), and the readiness check `input_ends_with_exit` requires the last line to be the exit input (`rust/ifcap-po-inquiry/src/golden.rs:114`). For OPTION `1901` the class is an empty line at the station prompt, the order number at the order prompt, and then, depending on the prompts the display itself writes, further empty lines before the `^` that ends the lookup: `GC-03` is three lines and `GC-01` five (`rust/ifcap-po-inquiry/tests/golden/ifcap/GC-03/input.txt:2-3`; `rust/ifcap-po-inquiry/tests/golden/ifcap/GC-01/input.txt:2-5`); for the corpus it is the generated sequences the classes in `src/corpus.rs` name (`rust/ifcap-po-inquiry/src/corpus.rs:508`). — VERIFIED

### 3.2 The two output elements and the unchanged store

| Element | What is compared | Where the comparison happens | Tag |
|---|---|---|---|
| The transcript | the bytes the original wrote, with no echo of input, compared exactly; for a capture, after the case's own recorded normalisation rules, which are read from the capture and never invented; for a corpus case, with no normalisation at all | `compare` at `rust/ifcap-po-inquiry/tests/equivalence.rs:518` for a capture; `session_verdict` at `:952` with the byte equality at `:958` for a corpus case | VERIFIED |
| The return value | the entry point's return value, `InquiryOutput.returned`, which is always absent for OPTION `1901` because the option enters `EN3^PRCHRPT` by `DO` and the routine quits without a value | `rust/ifcap-po-inquiry/tests/equivalence.rs:556`; `rust/ifcap-po-inquiry/src/inquiry.rs:56-59` | VERIFIED |
| The identity the session ran under | the recorded context against `STUB_CONTEXT`, key by key, every key present and no other | `validate_context` at `rust/ifcap-po-inquiry/src/golden.rs:516`, called from `rust/ifcap-po-inquiry/tests/equivalence.rs:536` | VERIFIED |
| The store | unchanged: the harness clones the store before the session and compares it after, and a difference is a named cause rather than a silent pass; a capture's own `db-before.zwr` and `db-after.zwr` must also be byte-identical | the clone at `rust/ifcap-po-inquiry/tests/equivalence.rs:545`, the cause at `:565-569`, the readiness check `db_before_equals_after` at `rust/ifcap-po-inquiry/src/golden.rs:114` | VERIFIED |

### 3.3 The verdict vocabulary

The vocabulary is the harness's, at `rust/ifcap-po-inquiry/tests/equivalence.rs:621-624`, and this design adds nothing to it.

| Verdict | What decides it | Effect on a run | A case with no recording | Tag |
|---|---|---|---|---|
| `PASS` | a capture of the five golden cases whose transcript and return value equal the recording after its documented normalisation rules, with every readiness check passed | reported in `REPORT.md` part 2; a regression fails the run | not possible: a capture-less case is `NOT COMPARED` | VERIFIED |
| `MATCH` | a corpus case whose recorded transcript equals the Rust transcript byte for byte | counted into the `MATCHED` line | `NOT COMPARED` | VERIFIED |
| `MISMATCH` | any other comparison, reported with its first differing line | fails the run; never patched by editing the recording | `NOT COMPARED` | VERIFIED |
| `BOUNDARY` | a case whose class is `BOUNDARY`, which halts at a not-implemented branch as its class says | reported, outside equivalence; never counted as a match | stays `BOUNDARY`, which is its corpus meaning | VERIFIED |
| `QUARANTINED` | a run's summary marks a case that is otherwise usable | a disposition with the review work attached, not a pass | `NOT COMPARED` | VERIFIED |
| `NOT COMPARED` | no usable recording, or an integrity or readiness check that failed | reported, and never counted as a pass | always the default | VERIFIED |

The `MATCHED` line counts the CP and IN cases alone: `in_scope` is the number of those that are `MATCH` or `MISMATCH`, which is why the count table's `CR` row and `BOUNDARY` row sit outside the figure (`rust/ifcap-po-inquiry/tests/equivalence.rs:845-853`; `rust/ifcap-po-inquiry/REPORT.md:2141-2144`). — VERIFIED

### 3.4 The recorded instance

The instance on this tree, measured by the crate's own equivalence target rather than quoted from a plan: `GC-01` to `GC-05` each report `Verdict: PASS` in part 2 (`rust/ifcap-po-inquiry/REPORT.md:2081-2114`), part 3 reports `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES` at `rust/ifcap-po-inquiry/REPORT.md:2146`, and the count table above it records `200` CP, `13` IN, `13` BOUNDARY and `5` CR cases (`rust/ifcap-po-inquiry/REPORT.md:2141-2144`). The run wrote `REPORT.md` and the file came back byte-identical, so the recorded instance is the committed one. — VERIFIED

The increment has no instance: OPTION `10270` has no port, no fixture, no expected output and no recording, so its parity is stated as absent rather than as zero (`blueprint/plan/DEGRADATION-LOG.md:173`; `rust/ifcap-po-inquiry/SPEC.md:4184-4193`). — VERIFIED

### 3.5 What parity never does, and what it still leaves open

Five things hold across every ported option and no degraded state relaxes them. No Rust output becomes an expected value, so a case that fails is never repaired by rewriting what it is compared against. No port is derived from a recording, so a capture is evidence about the original and never a specification for Rust. A case with no recording is never a pass. A loader or reader that cannot verify its input fails closed rather than returning a verdict. And an existing capture, test or verdict is never edited to make a run green (`rust/ifcap-po-inquiry/src/golden.rs:1315`; `rust/ifcap-po-inquiry/tests/equivalence.rs:621-624`; `blueprint/plan/CASE.md:171`). — VERIFIED

What this leaves open is the act of acceptance itself. A `MATCH` makes the Rust port a candidate; it does not make the Rust side authoritative for the option, and this document does not decide when it becomes so. That procedure belongs to `23-validation-and-acceptance-framework.md` (P5-05), which is present in this tree at `blueprint/plan/23-validation-and-acceptance-framework.md`; this paragraph states the preconditions in its own terms and quotes no row of it, and P3-05 states the same preconditions without performing the act (`blueprint/plan/01-target-state-architecture.md:137-144`). — NOT VERIFIED

## 4 What this design deliberately excludes

Each exclusion is a decision the design relies on, and each is stated in `SPEC.md` rather than implied by the absence of code.

| Exclusion | How the design relies on it | Where `SPEC.md` states it | Tag |
|---|---|---|---|
| No second crate and no workspace | the crate root stays a declaration list and the shared owners live in one crate, so a second port adds a module rather than a second architecture | `rust/ifcap-po-inquiry/SPEC.md:1266`, "must not be built" list | VERIFIED |
| No external dependency | every function a session needs is in `src/mumps.rs`, so `[dependencies]` stays empty and the build stays offline | `rust/ifcap-po-inquiry/SPEC.md:1051-1060`, Safety bullet; `blueprint/plan/01-target-state-architecture.md:220` | VERIFIED |
| No async runtime and no network service beyond the loopback bridge | the session is a straight-line call, and the only server binds loopback and refuses any other host | `rust/ifcap-po-inquiry/SPEC.md:1266`; `is_loopback_host` at `rust/ifcap-po-inquiry/src/bridge.rs:1007` | VERIFIED |
| No FFI | the crate forbids `unsafe` outright, so no C binding can enter without breaking the build | `rust/ifcap-po-inquiry/src/lib.rs:9`; `rust/ifcap-po-inquiry/SPEC.md:1051-1060`, Safety bullet | VERIFIED |
| No caller-supplied identity, and no capture value that overrides a fixed one | every session runs under the constants of "Stubs" — `DUZ` `.5`, `IOF` `#`, `IOSL` `60`, `STATION` `500` — so a caller has no parameter for an identity and a recording cannot change one | `rust/ifcap-po-inquiry/SPEC.md:1062` | VERIFIED |
| No interpreter or parser for M | a hard feature whose operand is a literal fixed in the pinned source or dictionary becomes a rule equivalent cited to that literal's line, and a branch whose operand depends on run-time state is not implemented: the session ends after the last prompt written | `rust/ifcap-po-inquiry/SPEC.md:1051-1060`, Hard features bullet; `:1092` | VERIFIED |
| No conversion of a hard feature | every indirection, XECUTE, LOCK and device-control site on the call tree stays flagged "requires runtime shim, not converted", and the flags are visible evidence rather than closed issues | `rust/ifcap-po-inquiry/SPEC.md:1092` | VERIFIED |
| No write path and no data migration | the store is borrowed and immutable and the data stays in FileMan globals, so the design has no write to authorise or roll back | `rust/ifcap-po-inquiry/SPEC.md:1266`; `rust/ifcap-po-inquiry/src/store.rs:176` | VERIFIED |
| No branch that no case exercises | the design says where such a branch ends the session rather than what it would have written | `rust/ifcap-po-inquiry/SPEC.md:1119`; `rust/ifcap-po-inquiry/src/inquiry.rs:13-20` | VERIFIED |

## 5 The interaction, drawn

One diagram, with the same six links the traces cross: the option record, the public surface, the store and the session the workflow uses, the transcript it returns, the harness that compares it, and the one report file the harness writes.

```mermaid
flowchart TB
    REC["OPTION record<br/>Packages/Kernel/Globals/19+OPTION.zwr<br/>type R, entry action, action EN3^PRCHRPT"]
    subgraph crate["the crate: rust/ifcap-po-inquiry"]
        LIB["src/lib.rs<br/>public surface"]
        INQ["src/inquiry.rs<br/>inquire and the contract set"]
        STORE["src/store.rs<br/>immutable ZWR store"]
        SESS["src/mumps.rs<br/>Session: READ, WRITE, X, Y, limit"]
        GOLD["src/golden.rs<br/>the only capture and corpus reader"]
        CORP["src/corpus.rs<br/>world B and the case model"]
        BRIDGE["src/bridge.rs<br/>loopback bridge"]
    end
    subgraph harness["the harness: tests/equivalence.rs"]
        LOAD["load a recorded case"]
        CMP["compare transcript and returned"]
        VERD["verdict: PASS, MATCH, MISMATCH, BOUNDARY, QUARANTINED, NOT COMPARED"]
    end
    OUT["InquiryOutput<br/>transcript and returned"]
    REPORT["REPORT.md<br/>parts 1 to 3"]
    REC -->|"the entry the record names"| LIB
    LIB --> INQ
    INQ --> STORE
    INQ --> SESS
    SESS --> OUT
    INQ --> OUT
    OUT --> CMP
    GOLD --> LOAD
    LOAD --> CMP
    CORP --> CMP
    CMP --> VERD
    VERD --> REPORT
    BRIDGE --> INQ
    STORE --> INQ
```

The diagram's two callers are the harness and the bridge, and neither is a second design: both reach the same `inquire` over the same store, which is why a change inside a shared owner moves every caller at once (`rust/ifcap-po-inquiry/src/bridge.rs:1934`; `rust/ifcap-po-inquiry/tests/equivalence.rs:546`). The store edge is drawn in both directions because the workflow reads it and never writes it; the immutability is what lets the harness clone it before a session and compare it after. — VERIFIED

## 6 What this document does not decide

- Which module group a ported family's code lives in, and which families keep a group at all: `blueprint/plan/01-target-state-architecture.md:71-105` states it, and section 2.3 only follows the rule it sets.
- The order in which options are ported, the parallel streams and the critical path: `13-implementation-sequencing.md` (P4-05). Trace C states a shape, not a sequence.
- Any effort, duration or price: `10-effort-estimation.md` (P4-04), `21-delivery-timeline.md` (P5-03) and `24-pricing.md` (P5-06).
- The future contract of any interface outside the crate, and its coexistence stance: `03-target-integration-architecture.md` (P3-09), present in this tree.
- Which packages are retained, modified, extended or retired: `04-current-to-future-gap-analysis.md` (P3-04), present in this tree.
- The recording procedure, who records, how `NOT COMPARED`, `BOUNDARY` and `QUARANTINED` are reviewed, and when parity is accepted: `16-master-test-strategy.md` (P4-10) and `23-validation-and-acceptance-framework.md` (P5-05), both present in this tree; section 3 states the check as the crate performs it, in this document's own terms, and tags the acceptance act `NOT VERIFIED`.
- Whether OPTION `10270` is ever built. The gate closes it (`rust/ifcap-po-inquiry/SPEC.md:4117-4130`) and its restore step is a gate re-run (`blueprint/plan/DEGRADATION-LOG.md:137-158`); this document states the design the increment would have to meet and builds nothing.
