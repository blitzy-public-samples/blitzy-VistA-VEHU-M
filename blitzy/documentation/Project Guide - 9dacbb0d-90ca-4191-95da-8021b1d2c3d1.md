# 1. Executive Summary

## 1.1 Project Overview

This project adds a fourth display mode, **Modern Rust**, to the browser front end of `rust/ifcap-po-inquiry`, the standard-library-only Rust port of the VistA IFCAP purchase-order display (`EN3^PRCHRPT`). Modern Rust sends exactly the RUST request and shows exactly the RUST transcript, but renders them in the browser's native controls and system colours, light or dark. That lets the port be shown to people who do not read terminal screens. It claims no new parity evidence. Only `frontend/index.html`, `frontend/app.js`, `frontend/style.css` and `SPEC.md` change, and MUMPS, RUST and COMPARE are preserved.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 75.4% Complete
    "Completed Work (52h)" : 52
    "Remaining Work (17h)" : 17
```

| Metric | Value |
|---|---|
| Total Hours | 69 |
| Completed Hours (Baseline: Human with agentic-assist) | 52 |
| Remaining Hours | 17 |
| Percent Complete | 75.4% |

**52 hours completed out of 69 total hours = 75.4% complete** (52 ÷ 69 × 100). Most remaining hours are the team's by-hand and Firefox checks.

## 1.3 Key Accomplishments

- ✅ Fourth BACKEND option `Modern Rust`, after COMPARE, in every mode (`frontend/index.html:25`)
- ✅ Requests go to `POST /api/rust/session`; `modern-rust` never reaches a URL (`frontend/app.js:257`)
- ✅ Rendering, errors, selector changes and stale-response dropping identical to RUST
- ✅ 12-rule system-colour block, light and dark, scoped to Modern Rust (`frontend/style.css:314-376`)
- ✅ In Chrome: text contrast ≥5.33:1, 44 px targets, 2 px AccentColor focus ring, no motion
- ✅ MUMPS, RUST and COMPARE byte-identical to the base build
- ✅ `SPEC.md` items 12, 13, 15 and K21 recorded; Acceptance record untouched
- ✅ 209 of 209 tests pass; clippy, fmt and doc clean; `REPORT.md` unchanged

## 1.4 Critical Unresolved Issues

**4 open items, touching 3 of the 7 requirements (R4, R5, R7).** None stops the code from running. Items 2 and 3 block release sign-off.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| 1. Modern Rust → RUST focus-ring transient (R5), accepted and recorded (Section 5.2) | For up to 150 ms the retro RUST screen shows Modern Rust's blue ring before RUST's green glow, when a control is focused and motion is allowed | Product owner | 2h (decision) |
| 2. By-hand checklist items 1–15 not run in Chrome or Firefox, light or dark: 15 of 15 items (R4, `SPEC.md` item 15 Status) | The by-hand acceptance evidence the specification requires does not exist yet | QA team | 6h |
| 3. Firefox automated checks not run: headless comparison, colour-support probe, focus-outline probe, 3 of 3 (R7, R4) | Firefox rendering and behaviour are unverified | QA team | 2h |
| 4. CanvasText focus-ring fallback never exercised in an engine that lacks AccentColor (R4) | The fallback ring colour is proven by cascade order only, not at runtime | QA team | Part of the 3h platform check |

## 1.5 Access Issues

| System/Resource | Type of Access | Issue Description | Resolution Status | Owner |
|---|---|---|---|---|
| Firefox (current release) | Browser binary on the build/QA host | Firefox is not installed on the build host, so no Firefox check could run there | Open: run the Firefox checks on a workstation that has current Firefox | QA team |
| `cargo-audit` / `cargo-deny` | Developer tooling | Not installed, so no dependency audit ran. The crate has zero dependencies (`Cargo.toml` `[dependencies]` is empty) | Open, low impact | DevOps |

## 1.6 Recommended Next Steps

1. **[High]** Run checklist items 1–15 by hand in Chrome and Firefox, light and dark (`runPlaybook.md:107`).
2. **[High]** Run the headless comparison and both probes in Firefox.
3. **[Medium]** Accept the ring transient as recorded (`SPEC.md:1679`), or raise a follow-up request.
4. **[Medium]** Check OS themes, accent colours, forced colours, classic scrollbars and the CanvasText fallback.
5. **[Medium]** Review and merge the pull request.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Selector option and request mapping (R1, R2, R3) | 4 | One option line at `frontend/index.html:25` and the URL expression at `frontend/app.js:257`, after analysing selector-change handling, the `requestSeq` stale guard and the per-backend slide-in history key so that every other branch still sees `modern-rust` |
| Modern Rust presentation block (R4) | 10 | Twelve rules appended at `frontend/style.css:314-376`. They cover `color-scheme: light dark`, eight system colours, 0.5rem corners, 1 px borders, 1rem spacing, `system-ui` and `ui-monospace`, the hidden block cursor, and the AccentColor ring with its CanvasText fallback. They also neutralise every retro property the all-mode rules carry |
| Legacy preservation and scope confinement (R5, R8, R9, R12) | 3 | Every selector is scoped so that no MUMPS, RUST or COMPARE declaration changes. Lines 1–313 of `style.css` are byte-identical, and so are `EXIT_INPUT` and the three hashed style attributes. No `src/`, test, Cargo or bridge change. S8/S9-safe wording |
| Specification record (R6, R11) | 8 | `SPEC.md` item 12 heading (1665), item 13 mode list (1671), new item 15 (1673-1681) with its Status record, and conflict entry K21 (1602). The Acceptance record is byte-identical |
| Static gates and REPORT.md ownership (R7, R10) | 3 | V2–V5 run on the final bytes: exact-edit inspection, Acceptance-record `cmp`, S8/S9 audits, clippy, fmt, doc, name-status and exclusion diff. `REPORT.md` regenerated byte-identically |
| Runtime gates V6/V7 (R7) | 6 | Isolated loopback bridge, served-file `cmp`, forbidden-route probe, headless RUST against Modern Rust comparison, and colour-support and focus-outline probes in light and dark |
| Functional and cross-layer browser verification (R2, R3, R5) | 7 | Golden sequences GC-01–GC-05, SEND/EXIT/switch flows, stale-response races, verbatim error paths and head-versus-base legacy parity |
| Visual, UX and accessibility verification (R4, R5) | 7 | Contrast, target sizes at four breakpoints, focus ring drawing and order, motion under both preferences, forced colours, accessibility tree and Lighthouse audits |
| Security and API-contract verification (R2, R5) | 4 | CSP and hardening headers, the three inline-style hashes, markup through every rendering sink, Origin/Host/Content-Type refusals, and determinism of `/api/rust/session` |
| **Total** | **52** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| By-hand checklist items 1–15 in current Chrome and Firefox, light and dark (`SPEC.md` item 15 Status; `runPlaybook.md:107`) | 6 | High |
| Firefox automated checks: headless transcript comparison, colour-support probe, focus-outline probe | 2 | High |
| Decision on the Modern Rust → RUST ring transient (accept as recorded, or scope a follow-up request) | 2 | Medium |
| Platform and theme verification: OS themes and accent colours, forced colours, classic scrollbars, Chrome on macOS/Windows, CanvasText fallback in an engine without AccentColor | 3 | Medium |
| Pull-request review, merge and release sign-off | 2 | Medium |
| Dependency audit (`cargo audit` or `cargo deny`; zero dependencies today) | 1 | Low |
| Follow-up request to update the stale three-mode descriptions listed in K21 (`RUNNING.md:51,90,92`, `runPlaybook.md:103,107`, five front-end comments) | 1 | Low |
| **Total** | **17** | |

## 2.3 Hours Calculation and Confidence

- **Formula:** completed 52h ÷ (52h + 17h) × 100 = **75.4%**. Total project hours are 69.
- **Completed hours** count only AAP-scoped deliverables, and each row of 2.1 traces to R1–R12. Verification makes up 27 of the 52 hours, more than the usual 30–40%, because the AAP requires runtime evidence for every requirement.
- **Confidence:** high for the by-hand checklist, Firefox checks and sign-off, which are well-defined tasks. Medium for the platform and theme check: if a theme shows a contrast shortfall, closing it needs a follow-up request, because AAP 0.6.2.3 fixes the rule text. The ring-transient decision is low effort, but if the team chooses to remove the transient, the follow-up implementation is new scope outside these 17 hours.

# 3. Test Results

These results come from a full run at `cf71dc53e` from `rust/ifcap-po-inquiry`: `cargo test --offline --locked` exited 0, 209 passed, 0 failed, 0 ignored, in 48 s. The runtime gates ran in a private loopback namespace against the same build. No coverage tool is configured in the crate and the AAP requires none, so coverage is not measured.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Library unit tests (`src/`), including the front-end pins `inline_styles_of_index_html_are_the_hashed_ones`, `head_requests_answered_as_get_without_content` and `every_status_written_with_hardening_headers` | `cargo test` (Rust 1.99.1) | 169 | 169 | 0 | Not measured | The edited `index.html` keeps exactly its three CSP-hashed styles and adds no inline style or handler, and every answer still carries the hardening headers |
| Bridge integration (`tests/bridge.rs`), including `static_paths_exact_match` and `not_found_404_texts` | `cargo test` | 20 | 20 | 0 | Not measured | The bridge serves the edited front-end bytes exactly, `EXIT_INPUT` is intact, and routing stays exact-path |
| Corpus integration (`tests/corpus.rs`), including `corpus_gen_check_exits_zero` | `cargo test` | 8 | 8 | 0 | Not measured | The edited `SPEC.md` still parses for the branch inventory and the 233-file corpus check |
| Equivalence (`tests/equivalence.rs`), including `equivalence_report` and `spec_has_report_sections` | `cargo test`, serial with `--nocapture` | 12 | 12 | 0 | Not measured | GC-01 to GC-05 PASS, `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, and `REPORT.md` regenerates byte-identically (sha256 `50a06700…b4d8e4`) |
| Binaries and doc-tests (`bridge`, `corpus_gen`, doc) | `cargo test` | 0 | 0 | 0 | — | No tests are defined in these targets, unchanged from the base |
| Static quality gates | clippy 0.1.99, rustfmt 1.10.0, rustdoc with `-D warnings` | 3 | 3 | 0 | — | The crate lints, formats and documents with zero warnings |
| Served files and forbidden route (V6) | `curl` + `cmp`, isolated namespace | 6 | 6 | 0 | — | `/`, `/index.html`, `/style.css` and `/app.js` equal the files on disk, the option appears once, and `/api/modern-rust/session` answers 404 `{"error":"UNKNOWN BACKEND"}` |
| Headless RUST against Modern Rust comparison (V7) | Chrome 158.0.8127.88 over DevTools | 27 | 27 | 0 | — | Both modes send `{"inputs":[]}` then `{"inputs":[""]}` to `/api/rust/session` and render 7 identical rows. All 18 colour-support probes and 8 focus-outline probes pass in light and dark |

**Totals:** 209 of 209 automated tests pass, and 36 of 36 gate and runtime checks pass.

**Not Covered:**
- **Modern Rust behaviour in the automated suite.** No Rust test executes the `modern-rust` → `rust` mapping at `frontend/app.js:257` or any Modern Rust interaction. The suite pins front-end bytes only, so a behavioural regression would surface only in a browser run. AAP 0.7.4 forbids adding tests. Before release, repeat the V7 comparison on every front-end change.
- **Firefox.** No automated or by-hand check has run in Firefox. Run V7 and both probes there.
- **By-hand checklist items 1–15** in Chrome and Firefox, light and dark, including whether the focus ring is visibly drawn when judged by eye.
- **The CanvasText focus-ring fallback** in an engine without AccentColor.
- **Contrast under non-default system colours.** It was measured only with Chrome-on-Linux defaults; OS themes, accent settings, Chrome on macOS/Windows and classic scrollbars are unverified.
- **Live MUMPS mode** (`VEHU_CONTAINER`). Modern Rust never calls it, but no legacy live session was exercised against this build.

# 4. Runtime Validation & UI Verification

The bridge ran in replay mode inside a private loopback namespace, with `VEHU_CONTAINER` and `GOLDEN_DIR` unset, and was driven by `curl` and headless Chrome 158.0.8127.88 at 375, 768, 1280 and 1920 px in light and dark. Base build `4253a819e` ran alongside as the reference.

- ✅ **Start-up and shutdown.** Ready on the first poll, with `/api/status` returning 5 of 5 recorded and ready. Standard output is exactly `http://127.0.0.1:8080/`, `MUMPS MODE: REPLAY`, `RECORDED 5 OF 5 READY 5 OF 5`, and standard error is empty. The bridge exits 143 on stop and the port then refuses connections. No authentication exists, by design.
- ✅ **Served files and forbidden route.** The four static paths are byte-equal to disk (2306, 2306, 9790 and 15916 B), and the option appears once in `/`. `/api/modern-rust/session` and every case, encoding and traversal variant answer 404, the same as the base.
- ✅ **Modern Rust session journey.** Choosing the mode, SEND, Enter, EXIT and switching all post the whole sequence to `/api/rust/session`. GC-01 to GC-05 end at 44, 50, 10, 10 and 47 rows, byte-equal to `tests/golden/ifcap/GC-0N/transcript.txt`, and no request URL contains `modern-rust`.
- ✅ **Errors and races.** `400 BODY TOO LARGE`, `502` bodies, `REQUEST FAILED: TypeError: Failed to fetch` and `BRIDGE UNREACHABLE` are shown verbatim. Superseded responses, held and released out of order, never render, exactly as in RUST on the base build.
- ✅ **Presentation, light and dark.** System colours resolve to Canvas `#FFFFFF`/`#121212`, Field `#FFFFFF`/`#3B3B3B`, ButtonFace `#EFEFEF`/`#6B6B6B` and AccentColor `rgb(0,117,255)`. Text contrast for page, field and button text is 21, 21 and 18.26:1 in light and 18.73, 11.20 and 5.33:1 in dark. Every control is ≥44 × 44 px; EXIT is the smallest at 52.875 × 44. No animation, transition or block cursor appears under either motion preference.
- ✅ **Keyboard and accessibility.** Tab order is BACKEND → transcript → INPUT → SEND → EXIT, with no trap. A 2 px AccentColor ring is drawn at every stop (pixel-checked) and not on mouse-clicked buttons. Lighthouse accessibility scores 100 on desktop and mobile, light and dark, and the accessibility tree equals the base's apart from the new option.
- ✅ **Legacy MUMPS, RUST and COMPARE.** Requests, rendered rows, panes and verdicts are byte-identical to the base over 146 flow steps. Screens are pixel-identical except the closed selector, which widens from 89.25 to 127.25 px as AAP 0.3.3 anticipates. RUST's glow, hover, busy, slide-in and shake reactions are intact.
- ⚠ **Switch from Modern Rust to RUST.** With a focused control and motion allowed, the ring transitions from AccentColor to `#99FF99` over at most 150 ms. This is accepted and recorded (Section 5.2). It does not occur under reduced motion or on switches to MUMPS or COMPARE.
- ✅ **Security under the CSP.** All 16 header blocks are identical to the base, the three hashed inline styles apply in all four modes, and no CSP violation occurs in 4 modes × 2 schemes. Markup through every rendering sink stays literal text, and foreign Origin, Host and Content-Type requests are refused.
- **Never exercised at runtime:** Firefox; the by-hand checklist; an engine without AccentColor; OS themes and accent settings; classic scrollbars (headless Chrome draws none); physical devices and real browser zoom; and live MUMPS mode against a VEHU container.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| # | AAP Deliverable | Benchmark | Status | Evidence |
|---|---|---|---|---|
| R1 | Fourth selector option | Exactly one line after COMPARE; no other markup change | ✅ Pass (100%) | `frontend/index.html:25`; diff +1/−0; served once |
| R2 | Request path | `/api/rust/session` with the whole sequence; `modern-rust` never in a URL | ✅ Pass (100%) | `frontend/app.js:257` is the only changed line; V7 request log |
| R3 | Behaviour identical to RUST | Rendering, verbatim errors, selector change, stale drop; RUST-only reactions excluded | ✅ Pass (100%) | V7: 7 identical rows; golden-sequence flows; no animations |
| R4 | System-colour presentation | 12 scoped rules; WCAG AA in both appearances; ≥44 px; 2 px AccentColor ring; no motion | ✅ Pass in Chrome ⚠ Firefox/OS themes open | `frontend/style.css:314-376`; contrast minimum 5.33:1; probes pass |
| R5 | Legacy modes preserved | MUMPS, RUST, COMPARE look and act as before | ⚠ Pass with accepted caveat | Byte-identical legacy flows; ≤150 ms ring transient (5.2) |
| R6 | Specification record | Items 12, 13, 15 and K21; Acceptance record unchanged; by-hand checks NOT RUN | ✅ Pass (100%) | `SPEC.md:1602,1665,1671,1673-1681`; Acceptance-record `cmp` 0 |
| R7 | Evidence gates V0–V8 | Tests, lint, format, doc, diff confinement, S8/S9, V6, V7 | ✅ Pass (Firefox V7 NOT RUN, which R7 permits) | 209/209; 0 warnings; V6 6/6; V7 PASS |
| R8 | Scope confinement | Only the four permitted files plus test-written `REPORT.md`; no deps, tests or `src/` | ✅ Pass (100%) | `git diff --name-status 4253a819e`; exclusion diff exits 0; `Cargo.lock` unchanged |
| R9 | Wording audits | S8 keeps its 8 hits; S9 finds nothing | ✅ Pass (100%) | S8 output identical to base; S9 exits 1 |
| R10 | `REPORT.md` ownership | Written only by `cargo test`; byte-identical | ✅ Pass (100%) | sha256 `50a06700…b4d8e4` before and after |
| R11 | By-hand checks recorded | Items 1–15, Chrome and Firefox, light and dark, marked NOT RUN for the team | ✅ Recorded ⚠ Execution open | `SPEC.md:1681` Status bullet |
| R12 | Stale descriptions left as written | K21 lists them; files outside the permitted set untouched | ✅ Pass (100%) | `RUNNING.md:90`, `runPlaybook.md:103` unchanged; K21 at `SPEC.md:1602` |

## 5.2 AAP & Rule Divergences and Gaps

No user-specified rules exist (AAP 0.10), so every entry below is a divergence from the AAP.

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| R5: "MUMPS, RUST and COMPARE look and act as before" | Switching from Modern Rust to RUST with a `:focus-visible` control and motion allowed animates RUST's existing 150 ms outline transition from AccentColor to `#99FF99` (`frontend/style.css:253-256` with rule 9 at `:356-359`; the `data-mode` flip at `frontend/app.js:397-398`). Recorded at `SPEC.md:1679` and in K21 | The only permitted change sites cannot counter it. AAP 0.7.4 allows no change to an existing `style.css` line or to any `app.js` line but 257, and 0.6.2.3 allows no transition in the appended block | Cosmetic, ≤150 ms, RUST only; none under reduced motion or on switches to MUMPS/COMPARE | Product owner accepts it as recorded, or raises a follow-up request under AAP 0.7.3 to suppress the RUST outline transition on mode change (2h, Section 2.2) |
| AAP 0.8.2: item 15 "Other modes" lists **three** exceptions | `SPEC.md:1679` lists **four**, adding the ring transient, and K21 (`SPEC.md:1602`) carries the same qualifier, including the CanvasText case | Runtime showed the three-exception text untrue. AAP 0.9.1 accepts no unresolved mismatch, and 0.3.3 records R1's consequences rather than countering them | Documentation is accurate to behaviour; no code effect | None. Confirm the wording at review |
| AAP 0.8.2: K21's stale set is the `style.css` opening comment, `RUNNING.md` lines 51 and 92 and `runPlaybook.md` line 107 | K21 also names the headings at `RUNNING.md:90` ("Run the three modes") and `runPlaybook.md:103` ("Check the three modes and live mode"), and five front-end comments (`style.css` 1–3, 57–61, 66–69, 235–241; `app.js` 17–18, 53–56) | These texts also still describe three modes. Listing them keeps K21 a complete index while leaving each text unchanged, as AAP 0.7.4 requires | Doc-only; the stale texts remain in the repository | Optional follow-up request to update them (1h, Section 2.2) |
| AAP 0.8.2: item 15 Status carries the by-hand marks, headless result, probes and substitution | The Status (`SPEC.md:1681`) also names the `runPlaybook.md` Reviewer row (`runPlaybook.md:107`) as where the team runs items 1–15, and notes that the row still says three modes and 14 items | The handoff needed to name the workflow the team actually follows | Doc-only; clearer handoff | None |
| AAP 0.9.2 V0: `git rev-parse HEAD` prints `4253a819e…` and `git diff --quiet 99cce8e6d HEAD` exits 0, before any edit | V0 was satisfied by confirming `4253a819e` is an ancestor of a clean HEAD. V6/V7 were not repeated after the four `SPEC.md`-only commits | V0 is a pre-edit check and cannot hold on a branch that already carries the edits. AAP 0.9.2 repeats V6/V7 only when a front-end file changes, and front-end bytes are unchanged since `c995e5b87` | None. V3–V7 pass first-hand at final HEAD `cf71dc53e` | None |
| Request wording: visible text "MODERN RUST" | Visible text `Modern Rust` in every mode (`frontend/index.html:25`) | **Sanctioned.** AAP 0.3.3 settles the conflict in favour of the request's own markup line | None. Item 15 and K21 use the same label | None |

**Modern Rust → RUST ring transient (decision required).** The retro RUST screen briefly shows Modern Rust's blue focus ring, because RUST's own `outline-color 150ms ease-out` transition (`frontend/style.css:253-256`) starts from whatever colour the focused control held when `data-mode` changed (`frontend/app.js:397-398`). Steady-state RUST is pixel-identical to the base, and the transient never appears under `prefers-reduced-motion: reduce`. Removing it needs a change to a frozen RUST rule or to an `app.js` line other than 257, which this request forbids. The product owner must accept it as recorded at `SPEC.md:1679`, or open a follow-up request that suppresses the outline transition for the frame in which the mode changes.

**Stale three-mode descriptions (follow-up optional).** K21 (`SPEC.md:1602`) is the single index of the texts that still describe three modes or fourteen items. They are `RUNNING.md:51,90,92`, `runPlaybook.md:103,107`, and comments in `frontend/style.css` and `frontend/app.js`. They stay as written because this request permits changes only to four files. A reader following `runPlaybook.md:107` alone would check three modes and 14 items, not four and 15. Decide whether to update these texts in a follow-up request, then remove them from K21's list.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| Users switching from Modern Rust to RUST with a focused control see a ≤150 ms blue-to-green ring transition | Technical | Low | High | Recorded at `SPEC.md:1679`; product owner accepts it, or a follow-up request suppresses the outline transition on mode change | Accepted |
| Firefox renders system colours, the select popup or the focus ring differently from Chrome | Integration | Medium | Medium | Run V7, both probes and checklist items 1–15 in current Firefox, light and dark | Open |
| A future front-end edit breaks the `modern-rust` → `rust` mapping without any test failing, because the suite pins bytes rather than behaviour | Technical | Medium | Low | Treat the V7 headless comparison as a mandatory gate for every front-end change | Open |
| Non-default OS themes or accent colours give lower contrast than measured (dark GrayText border against Field is 2.84:1, which falls short of WCAG 1.4.11's 3:1 non-text guideline, informational only under the AAP) | Technical | Low | Medium | Check OS dark themes, custom accents and forced colours on macOS/Windows; any rule change needs a follow-up request | Open |
| Load-sensitive frozen tests (`drain_discards_exactly_its_byte_budget`, `live_admission_bounds_real_runs`, `static_paths_exact_match`) fail on a loaded or macOS host | Operational | Medium | Low | Re-run alone or serially (`--test-threads=1`); never patch, per AAP 0.9.3 | Monitor |
| Error detail in the frozen bridge code (`src/bridge.rs`) exposes internal causes if the bridge is ever bound beyond loopback; identical on the base build | Security | Medium | Low | Keep the bridge bound to `127.0.0.1` only, as it is today; address in the port's own backlog | Pre-existing |
| A hung bridge leaves the page pending (no client fetch timeout), and an oversize input locks the session until reload; identical in RUST on the base | Operational | Low | Low | Reload the page; consider a client timeout in a future request | Pre-existing |
| Dependency vulnerabilities go undetected because no audit tool runs | Security | Low | Low | Add `cargo audit` or `cargo deny` to the gate; exposure is minimal with zero dependencies | Open |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (52h)" : 52
    "Remaining Work (17h)" : 17
```

**Remaining hours by priority (17h total):**

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#B23AF2', 'pie2': '#A8FDD9', 'pie3': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Remaining Hours by Priority
    "High (8h)" : 8
    "Medium (7h)" : 7
    "Low (2h)" : 2
```

| Remaining Category | Hours | Priority |
|---|---|---|
| By-hand checklist, Chrome and Firefox | 6 | High |
| Firefox automated checks | 2 | High |
| Platform and theme verification | 3 | Medium |
| Ring-transient decision | 2 | Medium |
| Review, merge and sign-off | 2 | Medium |
| Dependency audit | 1 | Low |
| Stale-description follow-up | 1 | Low |
| **Total** | **17** | |

# 8. Summary & Recommendations

The Modern Rust display mode is delivered and verified in headless Chrome. With 52 of 69 hours complete, the project stands at **75.4%**. Four permitted files changed, with 77 lines added and 3 removed. The fourth option is at `frontend/index.html:25`, the single URL mapping is at `frontend/app.js:257`, the 12-rule presentation block is at `frontend/style.css:314-376`, and the specification record is items 12, 13 and 15 plus conflict entry K21 in `SPEC.md`. Modern Rust reuses RUST's session path and rendering, so it shows exactly the RUST answer with no new backend, route, Rust code or dependency. All 209 tests pass, the static gates are clean, and `REPORT.md` regenerates byte-identically with GC-01 to GC-05 PASS.

Runtime evidence covers every requirement. Served bytes match disk, the alias route is refused, and RUST and Modern Rust render identical transcripts. In Chrome the system-colour presentation meets WCAG AA text contrast in light and dark, keeps 44 px targets at every breakpoint, and draws a 2 px AccentColor focus ring with no motion. MUMPS, RUST and COMPARE are byte-identical to the base in requests and rendering. The only visible differences are the wider closed selector, which the AAP anticipates, and a ≤150 ms ring transition when switching from Modern Rust to RUST, which is accepted and recorded.

The remaining 17 hours are on the critical path to production. The team must run by-hand checklist items 1–15 in current Chrome and Firefox, light and dark (6h), and run the headless comparison and both probes in Firefox (2h). Those 8 High-priority hours carry the release decision. The Medium items are a product decision on the ring transient (2h), a platform and theme check that includes the CanvasText fallback (3h), and review and merge (2h). The Low items are a dependency audit and an optional follow-up to refresh the stale three-mode descriptions K21 indexes.

**Production readiness:** ready for release on Chrome in local replay use once the by-hand checks pass. It is not yet ready for a Firefox audience. Success at sign-off means 15 of 15 checklist items pass in both browsers and both appearances, the Firefox comparison is PASS with all nine support probes true, and the transient decision is recorded. The `SPEC.md` Acceptance record concerns the port as a whole and remains the team's to sign.

| Metric | Value |
|---|---|
| Completion | 75.4% (52h of 69h) |
| Automated tests | 209 passed, 0 failed |
| Gate and runtime checks | 36 of 36 pass |
| Open items | 4, touching 3 of 7 requirements |
| Divergences | 6 (1 sanctioned; 2 need a human decision) |

# 9. Development Guide

Every command runs from the crate folder, `rust/ifcap-po-inquiry`, unless marked otherwise. Each was run against this build, with two qualifications: the bridge was started as `./target/debug/bridge`, the binary `cargo run --bin bridge` launches, and the toolchain-install fallback under Troubleshooting was not run.

**System prerequisites**

- Linux or macOS with `bash`, `git`, `curl` and `jq`.
- Rust **1.99.1** through `rustup`, with `clippy`, `rustfmt` and a C linker (`cc`). `rust-toolchain.toml` pins `channel = "1.99.1"`.
- Current Chrome and current Firefox for the screen and the by-hand checklist. The build host used Chrome 158.0.8127.88.
- No other runtime: the crate has zero dependencies (`[dependencies]` in `Cargo.toml` is empty), so there is no virtual environment and no npm or pip step. Docker and the VEHU image are needed only for live MUMPS mode, which Modern Rust does not use.

**Environment setup**

```bash
cd rust/ifcap-po-inquiry
export RUSTUP_AUTO_INSTALL=0          # a missing pinned toolchain fails instead of downloading
export OUT="$HOME/ifcap-po-inquiry-out"  # logs and helper output, kept outside the checkout
mkdir -p "$OUT"
rustc --version                      # expect: rustc 1.99.1 (58cf8f9c3 2026-10-13)
cargo --version                      # expect: cargo 1.99.1 (5f94df478 2026-08-27)
```

**Build and test**

```bash
cargo build --offline --locked                       # exit 0, no warnings
cargo test --offline --locked > "$OUT/test.log" 2>&1; echo "test-exit=$?"
grep -E '^test result' "$OUT/test.log"               # 169, 0, 0, 20, 8, 12, 0 passed
cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1 \
  | grep -E 'GC-0[1-5]|^MATCHED|test result'        # GC-01..GC-05 PASS, MATCHED 213 OF 213
cargo clippy --offline --locked --all-targets        # exit 0, 0 warnings
cargo fmt --check                                    # exit 0
RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items
```

`cargo test` rewrites `REPORT.md` on every run. The file should stay byte-identical, so `git status` shows no change. To confirm the five verdicts:

```bash
awk '/^## /{p=($0=="## Part 2: Case results"); id=""; next} p&&/^### GC-0[1-5]$/{id=$2; next} p&&/^#/{id=""; next} p&&id!=""&&/^- Verdict:/{print id, $3}' REPORT.md | sort | uniq -c
# expect five lines: "1 GC-01 PASS" … "1 GC-05 PASS"
```

**Application startup**

```bash
cargo run --offline --locked --bin bridge
# stdout:
#   http://127.0.0.1:8080/
#   MUMPS MODE: REPLAY
#   RECORDED 5 OF 5 READY 5 OF 5
```

- The bridge binds `127.0.0.1:8080` only and serves until Ctrl-C. Open `http://127.0.0.1:8080/` and choose **Modern Rust** in the BACKEND selector. `file://` is not supported.
- On a shared host where port 8080 may be taken, run the bridge in a private network namespace instead (Linux, unprivileged):

```bash
cargo build --offline --locked
unshare -rn bash -c 'ip link set lo up && (env -u VEHU_CONTAINER -u GOLDEN_DIR ./target/debug/bridge & P=$!; \
  for i in $(seq 1 40); do curl -s -o /dev/null http://127.0.0.1:8080/api/status && break; sleep 0.5; done; \
  curl -s -o /dev/null -w "GET / -> %{http_code}\n" http://127.0.0.1:8080/; kill $P; wait $P; echo "bridge exit=$?")'
# expect the three startup lines, "GET / -> 200", then "bridge exit=143"
```

**Verification steps**

```bash
curl -s http://127.0.0.1:8080/api/status
# {"mumps_mode":"replay","recorded":["GC-01",…,"GC-05"],"ready":["GC-01",…,"GC-05"],"incomplete":{}}
curl -s http://127.0.0.1:8080/ | grep -n 'modern-rust'
# 25:        <option value="modern-rust">Modern Rust</option>
cmp <(curl -s http://127.0.0.1:8080/style.css) frontend/style.css && echo served-equal
```

In the browser, choose Modern Rust and press SEND with INPUT empty. Expect 7 rows ending `P.O./REQ.NO.: `, an empty error line, system colours that follow the OS light or dark setting, and a 2 px blue ring as you Tab through BACKEND, the transcript, INPUT, SEND and EXIT.

**Example usage (the requests Modern Rust sends)**

```bash
curl -s -X POST -H 'Content-Type: application/json' -d '{"inputs":[""]}' http://127.0.0.1:8080/api/rust/session
# {"transcript":"\n\n\nSelect STATION NUMBER ('^' TO EXIT): 500//       CAMP MASTER\n\n\nP.O./REQ.NO.: ","returned":null}
curl -s -w ' %{http_code}\n' -X POST -H 'Content-Type: application/json' -d '{"inputs":[""]}' http://127.0.0.1:8080/api/modern-rust/session
# {"error":"UNKNOWN BACKEND"} 404   (the page never sends this path)
curl -s -w ' %{http_code}\n' -X POST -H 'Content-Type: text/plain' -d '{"inputs":[""]}' http://127.0.0.1:8080/api/rust/session
# {"error":"BAD REQUEST: CONTENT-TYPE APPLICATION/JSON REQUIRED"} 400
```

**Troubleshooting**

- `bridge: port 8080 on 127.0.0.1 is already in use` (exit 1): another bridge holds the port. Stop it, or use the namespace form above.
- `error: toolchain '1.99.1…' is not installed`: the pinned toolchain is missing. Install it with `rustup toolchain install 1.99.1 --component clippy rustfmt` on a networked machine, then retry offline.
- `BRIDGE UNREACHABLE` in the page's status line: the bridge is not running, or the page was not opened from `http://127.0.0.1:8080/`. Start the bridge and reload.
- `BAD REQUEST: HOST NOT ALLOWED` or `ORIGIN NOT ALLOWED`: open the page through `127.0.0.1` or `localhost`. The bridge answers only loopback hosts and same-origin requests.
- `bridge::tests::drain_discards_exactly_its_byte_budget` fails on a loaded or macOS host: it is timing-sensitive. Re-run it alone with `cargo test --offline --locked --lib drain_discards`, or run the suite serially with `-- --test-threads=1`. Never edit the test.
- A browser console `404` for `/favicon.ico` is expected. The bridge serves only `/`, `/index.html`, `/style.css` and `/app.js`.
- MUMPS and COMPARE answer `502 {"error":"NOT RECORDED"}` for sequences that no capture records. This is replay behaviour, not a fault.

# 10. Appendices

## A. Command Reference

| Purpose | Command (from `rust/ifcap-po-inquiry`) | Expected |
|---|---|---|
| Build | `cargo build --offline --locked` | Exit 0 |
| Full test suite | `cargo test --offline --locked` | 209 passed (169/0/0/20/8/12/0) |
| Serial diagnostic run | `cargo test --offline --locked --no-fail-fast -- --test-threads=1` | 209 passed |
| Parity verdicts | `cargo test --offline --locked --test equivalence -- --nocapture --test-threads=1` | GC-01..GC-05 PASS; `MATCHED 213 OF 213` |
| Front-end pinning tests | `cargo test --offline --locked --test bridge -- --test-threads=1` | 20 passed |
| Lint | `cargo clippy --offline --locked --all-targets` | 0 warnings |
| Format | `cargo fmt --check` | Exit 0 |
| Docs | `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items` | Exit 0 |
| Corpus check | `cargo run --offline --locked --bin corpus_gen -- --check` | `check: 233 files equal` |
| Run bridge | `cargo run --offline --locked --bin bridge` | Serves `http://127.0.0.1:8080/` |
| Diff confinement (repository root) | `git diff --name-status 4253a819e` | Only `SPEC.md` and the three `frontend/` files |
| S8 wording audit | `grep -rniE 'create\|edit\|cancel\|delete' frontend/` | 8 hits, all in `app.js` |
| S9 method audit | `grep -rnE 'method: *"(PUT\|PATCH\|DELETE)"' frontend/` | No output, exit 1 |

## B. Port Reference

| Port | Bound by | Notes |
|---|---|---|
| 8080 | `bridge` | `127.0.0.1` only, fixed; one bridge per network namespace |
| 9222 | Headless Chrome DevTools (optional) | Used only to drive the headless comparison; keep it inside the same private namespace |

## C. Key File Locations

| Path | Role |
|---|---|
| `rust/ifcap-po-inquiry/frontend/index.html` | Page markup; Modern Rust option at line 25 |
| `rust/ifcap-po-inquiry/frontend/app.js` | Client logic; URL mapping at line 257; selector-change handler at 397–408 |
| `rust/ifcap-po-inquiry/frontend/style.css` | Retro styles at lines 1–313; Modern Rust block at 314–376 |
| `rust/ifcap-po-inquiry/SPEC.md` | K21 at 1602; checklist items 12 (1665), 13 (1671) and 15 (1673–1681); Acceptance record at the end |
| `rust/ifcap-po-inquiry/REPORT.md` | Written only by `tests/equivalence.rs`; Part 2 holds the GC verdicts |
| `rust/ifcap-po-inquiry/src/bridge.rs` | Unchanged HTTP bridge: routes, CSP, hardening headers |
| `rust/ifcap-po-inquiry/tests/` | `bridge.rs`, `corpus.rs`, `equivalence.rs`; golden captures under `tests/golden/ifcap/` |
| `rust/ifcap-po-inquiry/RUNNING.md`, `runPlaybook.md`, `readMeToRun.md` | Operator documentation; the three-mode texts are indexed in K21 |

## D. Technology Versions

| Component | Version |
|---|---|
| rustc / cargo | 1.99.1 (`58cf8f9c3` 2026-10-13) / 1.99.1 (`5f94df478` 2026-08-27) |
| clippy / rustfmt | 0.1.99 / 1.10.0 |
| Crate edition / rust-version | 2024 / 1.99.1 |
| C linker | gcc / cc 15.2.0 |
| Browser used for headless evidence | Chrome 158.0.8127.88 (Linux) |
| Crate dependencies | None (standard library only) |

## E. Environment Variable Reference

| Variable | Used by | Effect |
|---|---|---|
| `RUSTUP_AUTO_INSTALL=0` | `rustc`, `cargo` | A missing pinned toolchain fails instead of downloading |
| `VEHU_CONTAINER` | `bridge` | A non-empty value selects live MUMPS mode against that container; empty or unset means replay |
| `GOLDEN_DIR` | `bridge` | Golden capture folder; default `tests/golden/ifcap`. The tests ignore it |
| `RUSTDOCFLAGS='-D warnings'` | `cargo doc` | Turns documentation warnings into errors for the doc gate |
| `OUT` | Developer shell | Any directory outside the checkout for logs and helper output |

## F. Developer Tools Guide

- **Checking the page in Chrome DevTools:** in the Rendering panel, set `prefers-color-scheme` to light and then dark to see Modern Rust follow the system appearance. Set `prefers-reduced-motion` to confirm that Modern Rust has no motion while RUST's reactions are gated.
- **Colour-support probe (Console, Modern Rust selected):** `['Canvas','CanvasText','Field','FieldText','ButtonFace','ButtonText','GrayText','AccentColor'].map(k => [k, CSS.supports('color', k)])` and `CSS.supports('color-scheme','light dark')`. All should be true in current Chrome and Firefox.
- **Focus-ring probe:** Tab to each control and run `getComputedStyle(document.activeElement).outline`. Expect `solid 2px` in the AccentColor value, which is `rgb(0, 117, 255)` in Chrome on Linux.
- **Request check:** in the Network panel, filter `api/`. Modern Rust should show only `GET /api/status` and `POST /api/rust/session`.
- **Keeping the tree clean:** browser screenshots and logs belong in `$OUT`. `git status --porcelain --ignored` should list only `rust/ifcap-po-inquiry/target/`.

## G. Glossary

| Term | Meaning |
|---|---|
| Modern Rust | Fourth BACKEND option: RUST's answer in native controls and system colours |
| MUMPS / RUST / COMPARE | Existing modes: replayed VistA output, the Rust port, and both side by side with a MATCH verdict |
| Bridge | The crate's loopback HTTP server (`src/bin/bridge.rs`) that serves the page and the session APIs |
| Replay mode | Bridge mode that answers MUMPS from committed golden captures instead of a live VEHU container |
| GC-01 … GC-05 | The five golden cases whose transcripts `REPORT.md` verifies |
| System colours | CSS keywords such as Canvas, CanvasText, Field and AccentColor, whose values the browser and OS supply |
| K21 | `SPEC.md` conflict-register entry for the Modern Rust request and the stale three-mode descriptions |
| V0–V8 | The AAP's ordered acceptance gates, from base precondition to evidence recording |
| S8 / S9 | Wording audit for create/edit/cancel/delete, and the audit for PUT/PATCH/DELETE requests |
