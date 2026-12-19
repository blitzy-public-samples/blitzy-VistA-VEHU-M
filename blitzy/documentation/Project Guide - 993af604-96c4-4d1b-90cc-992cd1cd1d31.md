# 1. Executive Summary

## 1.1 Project Overview

Four Markdown documents and four tagged PDFs replace five predecessor documents. They give VA programme owners, architects and acceptance reviewers a plan to move VistA from MUMPS to Rust and retire M facility by facility. They trace the whole export through domains and packages to IFCAP, including its Generic Inventory Package, and the recorded purchase-order inquiry. The Markdown embeds figures for the VS Code preview; the issued PDFs stay unchanged. No application or deployment is delivered.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 89.3% Complete
    "Completed Work (234h)" : 234
    "Remaining Work (28h)" : 28
```

| Metric | Value |
|---|---:|
| Total Hours | 262 |
| Completed Hours (Baseline: Human with agentic-assist) | 234 |
| Remaining Hours | 28 |

**234 hours completed out of 262 total hours = 89.3% complete** (234 ÷ [234 + 28] × 100, rounded). The estimate covers the scoped documents, preview and publication, not the modernisation they specify.

## 1.3 Key Accomplishments

- [x] Catalogued current IFCAP rules and security findings separately from the whole-export census.
- [x] Traced future-state rules to enforcing components, requirements, backlog, observable tests and acceptance criteria.
- [x] Distinguished recorded read-only parity from customer acceptance and unproven write-path or facility behaviour.
- [x] Reconciled package ranking, domain totals and coexistence references to committed data without remeasuring source.
- [x] Defined facility onboarding, user routing, interface authority, writer authority and coordinated rollback.
- [x] Verified 28 inline renders and five self-contained SVG embeds with unchanged captions and breakdowns.
- [x] Preserved four issued Letter PDFs and ten CSV extracts byte-for-byte.

## 1.4 Critical Unresolved Issues

**4 of 4 requested documents** still need native preview sign-off. Three have presentation caveats in Chrome emulation; the fourth passed the headline layout check there. See §5.2 for the scope and release decisions.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| Business rules and security and Implementation plan (2 documents) | Clipped or crowded chart text and offset bar origins can mislead; breakdowns retain the exact values. | Documentation QA | Before native preview sign-off |
| Target design (1 document) | Narrow labels, occluded titles and a connector, and forced-dark contrast impair reading in the emulation. | Documentation and accessibility QA | Before native preview sign-off |
| Requirements and acceptance (1 document) | Chart labels pass the emulation; native rendering, navigation and assistive reading still need confirmation. | Documentation QA | Before native preview sign-off |

The original packaging exception still needs disposition if merge policy requires the original history contract. Existing PDF reader limitations affect supported-reader claims, not the Markdown compatibility gate (§5.2).

## 1.5 Access Issues

| System/Resource | Type of Access | Issue Description | Resolution Status | Owner |
|---|---|---|---|---|
| VS Code desktop preview | Local software and display | No native VS Code executable was available for the desktop check. The read-only checkout and preview bundle were usable; no service credentials were needed. | Use a supported desktop workstation for sign-off. | Documentation QA |

## 1.6 Recommended Next Steps

1. [High] Verify all four built-in previews in VS Code 1.121 or later at narrow and desktop widths.
2. [High] Check forced colours, keyboard access and screen-reader output; decide which native caveats block release.
3. [Medium] Decide the original publication exceptions and publish a preview verdict separate from PDF and migration acceptance.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---:|---|
| Business rules and security | 24 | Evidence review, current rules and reach, FBR mappings, security findings and export census (AAP §0.4.1). |
| Target design | 27 | Domain architecture, onboarding, shared responsibilities, IFCAP example, interfaces and gaps (AAP §0.4.2). |
| Requirements and acceptance | 26 | Read/write predicates, parity dispositions, trace joins and acceptance gates (AAP §0.4.3). |
| Implementation plan | 39 | Ranking reconciliation and dependencies, relative sizing, backlog, rollout order, migration, proof strategy and risks (AAP §§0.3.2–0.3.3, 0.4.4). |
| Figures and extracts | 20 | Author figure sources, pair renders with labels and breakdowns, and assemble the scoped machine-readable extracts (AAP §§0.4.6, 0.5.1). |
| Tagged PDF exports | 17 | Assemble the published Letter artifacts with selectable text, outlines, tags, internal destinations and metadata constraints (AAP §0.9.2). |
| Documentation verification | 36 | Exercise source facts, markup, links, print, reader flows and cross-document consistency (AAP §§0.7, 0.9.3). |
| Release scope audit | 7 | Verify the original technical path inventory and reconcile publication requirements (AAP §§0.8, 0.9.5). |
| Preview scope and source mapping | 5 | Match the former images to source bodies and establish byte-preservation controls (D1, D3–D4, D11). |
| Inline figures and chart fidelity | 15 | Embed exact and translated figures, verify their content, and name the eligible graphics (D2–D5, D8, D13). |
| Preview asset retirement and packaging | 4 | Remove obsolete assets and links, retain safe SVGs and frozen PDFs, and verify ordered change boundaries (D6–D12). |
| Preview verification | 14 | Check the exact renderer, browser presentation, accessible names, local navigation and preserved files (D5, D7–D11 and §§0.7, 0.9.3 as revised). |
| **Total** | **234** | |

Estimates represent equivalent engineering effort, not elapsed time. The original technical set accounts for 196 hours; preview work adds 38. Confidence is high on scope and medium on effort. Verification is separate from drafting, asset assembly and print preparation.

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---:|---|
| H1 — Native rendering, geometry and navigation (D5, D7–D8, D13) | 8 | High |
| H2 — Native contrast and assistive reading (D5, path to publication) | 4 | High |
| H3 — Preview caveat and release disposition (D1, D5, D13) | 3 | High |
| M1 — Original packaging and scope exceptions (AAP §§0.5, 0.8, 0.9.1, V1/V9) | 4 | Medium |
| M2 — Inquiry notation and facility rollback disposition (AAP §0.4.2, D1/D13) | 3 | Medium |
| M3 — Supported PDF reader decision (AAP §0.9.2, path to publication) | 3 | Medium |
| M4 — Verification and publication sign-off (D2, D5, D11–D13, AAP §0.9.5) | 2 | Medium |
| L1 — Legacy validation environment provenance (D5, AAP §0.6.1 as revised) | 1 | Low |
| **Total** | **28** | |

## 2.3 Prioritized Human Tasks

1. **H1 · Documentation QA:** At 100% editor zoom, inspect all 33 figures with native Markdown preview at narrow and desktop widths; use 375/768/1280/1920 CSS px where practical. Compare chart baselines, titles, labels and connectors with the captions and breakdowns. Verify anchors, CSV links and table scroll; note whether resizing requires reloading.
2. **H2 · Accessibility QA:** Exercise light, dark and forced-colour settings and an actual screen reader. Verify keyboard focus, graphic names and table headers. Document a readable alternative for any obscured cue.
3. **H3 · Documentation owner:** Record a verdict for each document from H1/H2. Accept a table or zoom workaround only if affected readers can use it; otherwise authorise a separate layout, renderer or format change. Do not alter the frozen assets.
4. **M1 · Release maintainer:** Obtain explicit acceptance of the original path, commit and gate exceptions. If policy requires a conforming historical candidate, get separate approval for it without rewriting the published branch.
5. **M2 · Architecture owner:** Approve the ordered inquiry flow and the arrows that mark prior facility states, or commission a separate revision with sequence notation and rollback semantics checked against Migration strategy.
6. **M3 · Accessibility QA:** With an approved PDF reader and screen reader, enter the tables on document 4 pp. 2 and 11, traverse the cells and listen for headers. Check heading landings in supported viewer modes, and document a supported reader or the Markdown route.
7. **M4 · Release owner:** Run the whole-package preview gate, confirm protected paths and publish the compatibility, exception and reviewer decisions. Keep PDF and migration acceptance separate.
8. **L1 · Publishing engineer:** Check for an authentic paired inventory or checksum comparison of the previous rendering environment. If historical identity cannot be certified, record that disposition; do not reinstall or alter the bundle.

H1 and H2 inform H3; M4 closes the handoff. The estimate covers verification and decisions, not a new design, a historical rebuild or PDF regeneration. Native accessibility effort has medium confidence and depends on the supported platform and reader.

# 3. Test Results

The release suite checks documentation artifacts, not application code. Counts are executed document or artifact checks, not code-coverage measurements. The whole-package gate passed, including the content limits, local links, text and security scans, six inline bar series, selected committed facts and the exact change boundary.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---:|---:|---:|---|---|
| Markdown preview contracts | `preview-check` / Pandoc GFM | 4 | 4 | 0 | Four Markdown documents | Each document converts without warnings and retains the required figure placement, captions, tables and links. |
| Inline diagram rendering | Mermaid CLI 11.12.0 / Mermaid 11.12.3 | 28 | 28 | 0 | Every inline figure | Every fence renders in the pinned engine and stays within its node limit. |
| Retained vector charts | `preview-check` / SVG XML | 5 | 5 | 0 | Every SVG embed | Each vector image is self-contained, tracked and consistent with its committed data. |
| Evidence extract contracts | Python `csv` / Git | 10 | 10 | 0 | Every supplied CSV | The extracts retain their exact bytes, UTF-8/LF encoding, headers and row counts. |
| Issued PDF preservation | Git / `cmp` | 4 | 4 | 0 | Every supplied PDF | The original PDFs are byte-identical, not new exports from the preview Markdown. |

**Not Covered**

- The native VS Code renderer, editor-specific focus order, dynamic resizing and theme behaviour are not covered by the CLI or browser emulation; verify them on the supported desktop version before sign-off.
- No actual screen reader exercised the preview or spoke the headers of the affected PDF tables. Test the equivalent reading paths listed in §2.3 before claiming assistive support.
- No current-Markdown PDF reprint or synchronisation test applies; the issued PDF bytes are deliberately frozen. An independently reproducible publication reprint would require a separate request.
- Application code, live interfaces, write transactions, other facility versions and re-recording are outside this documentation suite. The inquiry results are cited evidence, not cases rerun for the documentation.

# 4. Runtime Validation & UI Verification

- ✅ **Operational — Browser preview and local resources.** Chrome displayed the four GFM documents with caption/table companions. Charts and SVGs loaded locally without external resource requests; chart clicks were inert. Keyboard links reached the intended headings, Back restored context, and all ten distinct CSV routes returned their committed text. In controlled render or image failures, the companion text remained readable and normal render returned on reload.
- ⚠ **Partial — Business rules and security.** The three inline charts expose names and correct plotted endpoints. The stock horizontal renderer can clip categories, crowd titles/ticks and paint bars before zero; the breakdown, not bar length, is authoritative.
- ⚠ **Partial — Target design.** All ten visuals display, preserving node text, relationship data and wrapper placement. In Chrome emulation, narrow scaling makes dense labels small; later fills cover parts of group titles and the shared-transports connector. Forced dark makes fixed-fill labels and strokes difficult to distinguish.
- ✅ **Operational — Requirements and acceptance.** At 375, 768, 1280 and 1920 CSS px, the rule names are legible and the axis title is distinct. Plotted endpoints, parity chart, trace, lifecycle return and parity heading navigation agree with the source.
- ⚠ **Partial — Implementation plan.** The dependency routes and counts, coordinated fallback, risk points and the two milestone pairs display. At narrow widths, the backlog categories can crop and dense labels shrink; the maximum tick, stock zero origin, forced-colour graphics and wide risk tables need the checks in §2.3.
- ✅ **Operational — Issued print.** All 114 Letter pages (18, 28, 19 and 49) were checked for blank pages and margin ink. The unchanged exports retain embedded fonts, rasters at 192 ppi or above and caption-matching alternatives. Chrome opened all four and painted the published figure pages.
- ⚠ **Partial — PDF navigation and assistive exposure.** Chrome and PDF.js exercised bookmarks, internal links, Find and copy. Valid heading destinations can reposition on focus changes. The native Chrome viewer flattens the tagged requirements and lifecycle tables on document 4 pp. 2 and 11.
- ⚠ **Not exercised — Native editor and screen-reader speech.** No VS Code desktop preview or actual screen reader was exercised. Chrome accessibility-tree results do not establish native focus, announcements or forced-colour behaviour.
- ⚠ **Not exercised — Application runtime (outside scope).** No service startup, authentication, VEHU session, recorded-case replay, external interface exchange, facility switch or data migration was run. The release consists of static files.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

Here **D1–D13** are the approved preview directives; AAP citations refer to the original documentation specification. Status reflects the effective requirement unless a row explicitly assesses original delivery.

| Deliverable | AAP or directive scope | Status | Evidence and quality benchmark |
|---|---|---|---|
| Document structure and content preservation | §§0.1–0.3.1, 0.4.5, 0.6.2, 0.7; D1, D6, D8, D11 | ✅ Pass — Completed | Original headings, paragraphs, citations, tables and captions match after removing the authorised figure/link changes. Body counts are 5,560 / 7,765 / 6,005 / 9,996 (ceilings 6,700 / 10,500 / 6,500 / 10,000); largest table is 44 of 50 rows. |
| Business rules and security | §0.4.1 | ✅ Pass — Completed | `blueprint2/understand/2-business-rules-and-security.md`: 52 catalogued rules, 12 future rules, 13 findings, distinct static census and attributed stakeholder context. |
| Target architecture and interfaces | §0.4.2 | ⚠ Partial — Partially Completed | `blueprint2/understand/3-target-design.md`: facility onboarding, three authorities, distinct bridges, interfaces and evidence limits are present. The inherited notation and facility-state semantics are retained as authorised below. |
| Requirements, parity, trace and acceptance | §0.4.3 | ✅ Pass — Completed | `blueprint2/understand/4-requirements-and-acceptance.md`: 36 requirements, 65 parity rows, 51 criteria; all 14 future-rule requirements have an observable acceptance test. |
| Scope, dependencies and migration plan | §§0.3.2–0.3.3, 0.4.4 | ✅ Pass — Completed | `blueprint2/understand/5-implementation-plan.md`: ranking and static dependencies, IFCAP sizing, 12 programme and eight IFCAP milestones, test and rollback gates, and 25 risks. |
| Embed contracts and obsolete assets | §§0.4.6, 0.5.1, 0.7.3 as revised; D2–D4, D7, D9, D13 | ✅ Pass — Completed | 14 byte-exact bodies, 13 minimal type translations and one layout-only adjustment. All 33 figure slots retained; no source recovery, SVG re-export or omitted figure. |
| Renderer and native compatibility | §§0.6.1, 0.8.2, 0.9.3 V5 as revised; D5 | ⚠ Partial — Partially Completed | All 28 diagrams pass CLI, supported-type and inert-content checks; native editor and legacy environment byte-identity dispositions remain open. |
| Frozen publication and evidence extracts | §§0.5–0.6.2, 0.9.2 as revised; D7, D10–D11 | ✅ Pass — Completed | `blueprint2/understand/` retains four PDF snapshots, ten CSVs and five SVG/spec pairs with unchanged bytes. |
| Preview scope and history | §0.8.1, V1/V9 as revised; D11–D12 | ✅ Pass — Completed | `6ad10ea35..18f1e8504`: four Markdown edits, 56 chart deletions and no other paths. Four ordered document commits and five permitted follow-ups; original history preserved. |
| Original atomic replacement history | §§0.8.1, 0.9.1, V1/V9 | ❌ Fail — Not Started | No conforming four-slot candidate. `d58afb120..1ab0bd4aa` has the 84 additions and 26 deletions, but not the specified commit structure. |
| Publication verification and support | §§0.9.1–0.9.5; D5, D10 | ⚠ Partial — Partially Completed | Preview gate and issued-artifact checks support technical review. Original staged history, PDF reprint equivalence and supported-reader claims are separate dispositions. |
| PR and rules | §§0.9.5, 0.10; D2, D4–D5, D7, D13 | ✅ Pass — Completed | PR description carries the override, exact versions, translation notes and fallback dispositions. No additional user-specified rules apply. |

## 5.2 AAP & Rule Divergences and Gaps

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| §§0.1.1, 0.2.1, 0.4.6: PNG image lines with alt text equal to caption | **Sanctioned:** inline fences replace PNGs (e.g. `blueprint2/understand/2-business-rules-and-security.md:136`); captions and tables stay. | D2/D3 require in-page rendering; the image alt field does not apply to a diagram fence. | Preview depends on a renderer; text equivalents remain. | H2 qualifies programmatic reading; no format change. |
| §0.9.3 V3: reject `mermaid` and version-like tokens | **Sanctioned:** exact fence info string only; `stateDiagram-v2` is an allowed type (`blueprint2/understand/3-target-design.md:131–132`). | D2 allows the info string; D5 lists the state grammar. | Syntax matches are not prose violations. | Use the preview gate. |
| §§0.5.1–0.5.2, 0.8.1: keep 28 raster/source pairs | **Sanctioned:** both files per inline graphic are deleted (`6ad10ea35..18f1e8504`). | D3/D9 replace and retire them. | The former source and image paths are not current build inputs. | Do not restore deleted files. |
| §§0.6.1, 0.9.2 and V5: validate 12.x sources, PNGs and alt text | **Sanctioned:** CLI 11.12.0 with Mermaid 11.12.3 validates the inline bodies, including the 18-node container (`blueprint2/understand/3-target-design.md:202–270`). | D5 targets 11.x preview syntax and replaces the raster gate. | Rendering success does not certify native layout. | H1/H2 check native behaviour separately. |
| §§0.1.1, 0.5.2, 0.9.2 and V6: build and read back PDFs from final Markdown | **Sanctioned:** four PDFs retained byte-for-byte (`blueprint2/understand/4-requirements-and-acceptance.pdf` and its companions). | D10 explicitly forbids rebuilding. | PDFs keep their earlier raster figures and do not mirror the preview. | Label as issued snapshots; reprinting needs separate scope. |
| §0.8.1 and V1/V9: original subjects and exact original manifests | **Sanctioned for preview history:** `0f8be6f27`, `66e0224f2`, `77bcaff5f` and `e84cc5b9e` use new subjects and figure/deletion lists, with five permitted follow-ups. | D12 and the approved append-only interpretation set a distinct preview range. | The new commits do not certify the original range. | Apply the preview manifests without rewriting history. |
| §0.5.3: no edits in place | **Sanctioned:** four existing Markdown files edited. | D1/D3/D6/D8 require direct figure and link changes. | Document paths stay stable. | None. |
| §0.9.4 and §0.5.1: simplify, split or substitute figures on failure | **Sanctioned:** D13's renderability test and caption/table fallback govern; no split, restructuring, PDF work or omission. | The human limits changes to what rendering requires. | Layout work beyond permitted adjustments needs separate scope. | H3 assesses native results first. |
| §§0.4.6, 0.7.1: all named visuals remain visible | **Sanctioned conditional exception:** D7 allows removal after an unsuccessful SVG re-export; all five existing SVGs qualify (`blueprint2/understand/charts/`). | The preview must not load external SVG resources. | No delivered figure was lost. | No re-export or omission needed. |
| §0.6.1: only the original documentation dependencies | **Sanctioned:** isolated 11.12 renderer; no repository package or config. | D5 requires the compatible engine without changing the original setup. | No new product dependency. | Use the provisioned bundle. |
| §§0.7.1, 0.7.3: no code examples; exclude only image lines from body count | **Sanctioned:** fences are figures, not prose or code examples. | D2/D3 require fences; D11 compares text outside figures. | Original ceilings still apply. | Keep figures out of word counts. |
| D3: copy source bodies exactly; D5/D13: require compatible types and no redesign | **Sanctioned interpretation:** six horizontal bars and seven flowcharts replace disallowed block types. Waves 1–3 use explicit membership links (`blueprint2/understand/5-implementation-plan.md:382–417`). | Minimum translations preserve chart data and graph content. | Stock auto-layout, colour and tick formatting differ. | H1/H2 qualify readability, not pixel identity. |
| D3: preserve valid source bytes | **Sanctioned rendering exception:** one invisible link positions the dependency graph (`blueprint2/understand/5-implementation-plan.md:553`). | D13 permits layout-only work needed to keep a reference label and routes visible. | All 12 nodes, 21 visible routes and weights are unchanged. | No semantic rewrite. |
| D5: render in the built-in preview | Pinned CLI and Chrome GFM rendering pass; the native editor and a screen reader were not exercised. | The renderer can run independently of the desktop editor. | Native sign-off remains open for all four documents. | H1–H3; CLI exit zero is not user acceptance. |
| D5: isolate compatible renderer and preserve existing setup | The active 11.12 configuration is verified; historical byte identity of the legacy 12.x installation is not certified by the current bundle. | The current isolated configuration does not establish the historical comparison. | Non-blocking archival qualification; no defect shown in the active renderer. | L1; do not reinstall or modify the bundle. |
| §§0.4.1, 0.4.6 / D5: readable business-rules chart text | Future-rule categories/ticks clip, census ticks and titles crowd, and the severity title crowds Medium (`blueprint2/understand/2-business-rules-and-security.md:136–215`). Resize can retain narrow geometry. | The stock renderer positions ticks and axes independently of fitted width; scope excludes renderer configuration. | Text can be hard to read despite correct table values. | H1/H3; verify a table route or scope a renderer change. |
| §0.4.6 / D5: bar lengths convey magnitude on the stated axis | Stock rectangles start before zero; the census is most affected (`blueprint2/understand/2-business-rules-and-security.md:174–181`). The requirements and plan bars also have an origin offset. | Bar starts and axis zero use different positions in the renderer. | Relative widths can misrepresent ratios despite correct endpoints. | H1/H3; use breakdown values and require approval for a renderer or format change. |
| §§0.4.2, 0.4.6 / D5: readable architecture at supported widths | Dense diagrams shrink in narrow panes (e.g. `blueprint2/understand/3-target-design.md:202–270`). | The renderer fits wide graphs to the reading column; D3/D13 preserve valid source bodies. | Some labels are too small at normal zoom in Chrome emulation. | H1/H3; test native zoom or scope a separate layout change. |
| §0.4.2 / D5: architecture group names remain identifiable | Parts of titles in figures 4–7 are overpainted (`blueprint2/understand/3-target-design.md:202–521`). | Child fills overlap wrapped parent text in automatic layout. | Some grouping labels cannot be read in the emulation. | H1/H3; verify native paint before changing layout. |
| §0.4.2 / D5: interface map shows intended relationships | Part of the shared-transports-to-adapters connector sits behind the Common application box (`blueprint2/understand/3-target-design.md:483–521`). | Exact source fidelity keeps the renderer's automatic route and paint order. | The underlying relationship is intact but visually interrupted. | H1/H3; verify both ends and the visible route natively. |
| §§0.2.1, 0.4.6 / D5: legible non-colour cues | Forced-dark emulation makes some Target design labels white on white and dims strokes; some plan graphics have low contrast (`blueprint2/understand/3-target-design.md:258–263`; `blueprint2/understand/5-implementation-plan.md:1023–1116`). | Forced colour changes text and background paint differently; theme directives and class rewrites are outside scope. | Contrast can fail despite correct text and styles. | H2/H3; qualify supported modes or authorise accessibility changes. |
| §§0.4.4, 0.4.6 / D5: readable backlog chart labels | Backlog category prefixes crop in a narrow pane and the maximum `16` tick extends beyond the view (`blueprint2/understand/5-implementation-plan.md:201–208`). | Stock SVG insets are not adjustable in permitted chart syntax. | The graphic may not show a complete label or tick; tables do. | H1/H3; check native scale and table access. |
| §§0.4.4, 0.7 / D7–D8: readable roadmap and tables | The unchanged roadmap SVG text is small in narrow panes; some unchanged design and plan tables need horizontal scrolling (`blueprint2/understand/5-implementation-plan.md:771–802,1019–1129`). | D1/D7/D11 preserve the SVG and table bytes; the viewer sets the width. | Readers may need zoom or scrolling to reach all information. | H1/H2; verify access to the equivalent text. |
| §0.2.1: image alt supplies a graphic name | **Sanctioned limitation:** 11 translated figures have names; some exact-copy figures have no explicit SVG title (e.g. `blueprint2/understand/4-requirements-and-acceptance.md:160–177`). | D3 preserves valid bodies; an adjacent caption is not automatically an SVG name. | Graphic discoverability varies by reader. | H2/H3; qualify the text reading route. |
| §0.8.1 / V1: original replacements and predecessor deletions are atomic | Whole-range technical paths match, but `e3983fd2e` adds CSVs alone and `bba78ec56` deletes a predecessor PDF separately. | Original files were committed separately; published history is preserved. | Original individual commit manifests cannot pass. | M1; accept the exception or authorise a separate candidate. |
| §0.8.1 / V9: four original subjects and `Sections:`/`Removed:` bodies | `d58afb120..1ab0bd4aa` has 65 commits; `4240877f9` lacks the required subject and body. | An additional commit cannot change the original sequence. | The original subject/body gate fails irrespective of artifact quality. | M1; assess original policy separately from D12. |
| §§0.9.1–0.9.3: validate each complete original staged unit against its manifest | Current artifact checks pass, but `d58afb120..1ab0bd4aa` has no four original commit slots supporting the staged checks. | Individual changes preceded final assembly. | Current preview checks do not prove the original pre-commit controls. | M1/M4; document the exception. |
| §§0.5.1, 0.8.1–0.8.2: technical paths only | `6ad10ea35` adds a separate status document outside technical paths, before the preview range. | The handoff was published as a companion; D11 preserves outside paths from that commit. | A comparison with the original base includes a non-technical addition. | M1; disclose separately, exclude from delivery credit, leave unchanged here. |
| §0.4.2: inquiry and parity as a lifeline sequence | **Sanctioned retention:** a styled flow separates the served inquiry from independent replay (`blueprint2/understand/3-target-design.md:418–455`). | The original sequence style did not meet legibility and side-style needs; D1/D3/D13 retain the published body. | Roles and order are visible without lifelines. | M2; approve the flow or commission a sequence separately. |
| §0.4.2: switched facility states have actual rollback transitions | **Sanctioned retention:** three reverse arrows denote prior states, not authority changes; the writer arrow says “Not a rollback to M” (`blueprint2/understand/3-target-design.md:147–149`). | The diagram defers coordinated restoration to Migration strategy; D1/D3 preserve the figure. | A prior-state arrow does not authorise switching back in isolation. | M2; approve or reconcile the figure in a content change. |
| §0.4.6: roadmap breakdown accounts for spans and milestones | **Sanctioned retention:** two contiguous tables show 11 spans and 12 milestones (`blueprint2/understand/5-implementation-plan.md:771–802`). | D1/D11 preserve both; entries and slots are complete. | Layout differs, not content. | None. |
| §0.9.2: repeatable publication through the prescribed print pipeline | Issued PDFs use document-specific finishing for pagination, tags and read-back (`1ab0bd4aa`); stock proof is not equivalent. | The generic layout and tag workflow does not reproduce the published print. D10 freezes the artifacts. | A future PDF needs its own reproduction and approval. | No reprint here; qualify a separate print recipe when authorised. |
| §0.9.2: usable tagged tables for accessible reading | Chrome flattens the requirements and lifecycle table structure (`blueprint2/understand/4-requirements-and-acceptance.pdf`, pp. 2, 11). | The viewer does not expose valid cell/header relationships. | Valid tags alone do not give usable cell navigation. | M3; qualify a supported reader or provide the Markdown route. |
| §0.9.2: reliable heading navigation | Valid destinations can overscroll or reposition on focus in PDF.js or Chrome (`blueprint2/understand/5-implementation-plan.pdf`). | Viewer focus handling can follow destination resolution. | Some keyboard landings are less predictable. | M3; include in reader guidance, not a destination rewrite. |
| Fixed FBR-06 text versus the ban on citing the request's appendix | **Sanctioned:** “the five-group taxonomy from VA supply chain stakeholder input” (`blueprint2/understand/2-business-rules-and-security.md:160`). | AAP §0.1.2 changes only that parenthesis. | Attribution differs; the pilot obligation remains. | Preserve approved wording. |
| Stakeholder share versus the ban on percentages outside the ranking table | **Sanctioned:** module count and qualitative scope, no share (`blueprint2/understand/2-business-rules-and-security.md:347`). | AAP §§0.1.2, 0.4.1 omit the supplied percentage. | An unverified share does not become an inventory fact. | Preserve attribution and evidence limits. |

**Native release decision.** The supported parser proves that the four files use runnable inline syntax, and the GFM view confirms that replacing an image line does not displace its caption or breakdown. The decision is whether the desktop viewer keeps the rendered meaning readable and navigable in the layouts and modes users need. Record a native verdict for each document. If a display limitation reproduces, the owner can accept an equivalent table route or commission a separately authorised layout or accessibility change.

**Chart magnitude.** In `blueprint2/understand/2-business-rules-and-security.md:174–181`, census bars end at the correct values, but the renderer starts rectangles before the axis zero. The smallest counts can consequently look much closer together than they are. This differs from clipped text: a label pass alone cannot establish that the drawing faithfully conveys relative magnitude. Let the breakdown determine the counts and separately decide whether the chart is usable natively without a renderer or format change.

**Architecture visibility.** `blueprint2/understand/3-target-design.md:202–521` retains the compatible graph sources. This preserves meanings but leaves the emulated layout sensitive to pane width and paint order. At 375 CSS px, container labels measured about 2.5 effective px. Wider rendering does not guarantee unobscured group titles or the full connector. A native review should inspect every affected title and trace the connector end to end before accepting zoom or a table as the alternative.

**Forced-colour reading.** Fixed fills and strokes carry side and category conventions; forced dark can substitute light text without replacing white fills. This leaves some nodes and edges unreadable even though their text and relationships are correct. Inspect the diagrams and their companion tables under desktop settings readers use, including assistive reading. If the native result hides a required cue, qualify supported modes or separately approve a theme-aware solution rather than changing classes under a source-fidelity requirement.

**Original packaging decision.** The original replacement contract applies to each commit, not just the final directory. The CSV-only `e3983fd2e` and separate deletion `bba78ec56` show why the requirement cannot be met by the existing sequence. The preview commits comply with their own approved sequence. Confirm whether policy accepts the original exceptions; if not, authorise a distinct candidate and review its per-document manifests, resulting tree and staged verification without rewriting published history.

**Architecture notation decision.** The inquiry flow at `blueprint2/understand/3-target-design.md:418–455` separates the served request from the independent replay, but it does not provide lifeline notation. Lines 147–149 mark prior facility states, rather than authorising independent reversal of routing, interface or writer authority. Decide whether both representations are sufficient for reviewers. If not, commission a content change that reconciles the visuals with the coordinated rollback described in Implementation plan, Migration strategy.

**Supported PDF reading.** The frozen `blueprint2/understand/4-requirements-and-acceptance.pdf` retains table tags, yet Chrome does not expose the two target tables as navigable cells with context. Check the pages with an approved screen reader and alternate PDF reader before giving a reader-specific accessibility assurance. Have the tester enter each grid, move across columns, confirm announced headers and try the heading via a bookmark and an internal link. If needed, give readers the equivalent Markdown route without reprinting the PDF.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| A successful render still hides a label, connector or chart baseline | Technical | High | Observed in Chrome emulation | Compare painted geometry with the tabular values and verify the native viewer under H1. | Open |
| Reader or theme suppresses essential graphic text, focus or table context | Integration | High | Observed in emulation or Chrome PDF viewer | Verify desktop accessibility and qualify supported PDF readers under H2/M3; provide the companion tables. | Open |
| The wrong editor or a stock reprint is treated as the approved publication | Operational | High | Medium | Use the pinned preview gate and keep the issued PDFs immutable; qualify older-editor behaviour and any distinct print process. | Controlled by release scope |
| Merge policy rejects the original granular branch history | Operational | High | Depends on policy | Resolve M1 before declaring original contract compliance; preserve the existing branch. | Open |
| A future diagram edit introduces active markup or an external resource | Security | Medium | Low in the current tree | Retain strict rendering and the self-contained SVG/inline syntax checks; treat new external resources as a scope change. | Controlled in current tree |
| Static security findings are treated as deployment assurance | Security | High | Medium | Limit interpretation to the documented static scope; require separate deployment-control evidence for any eventual migration. | Bounded by scope |
| Handoff treats one recorded inquiry as IFCAP acceptance, or assumes interfaces and writer authority can switch together | Integration | High | Medium | Keep M-01, M-03, facility authorisation and the residual-write check distinct; require signed evidence for each applicable decision. | Bounded by scope |
| A prose change exceeds the implementation-plan body ceiling | Operational | Low | Medium | Recount after editing; trim explanatory prose before removing required breakdowns or evidence. | Monitor |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (234h)" : 234
    "Remaining Work (28h)" : 28
```

| Remaining work by priority | Hours |
|---|---:|
| High | 15 |
| Medium | 12 |
| Low | 1 |

# 8. Summary & Recommendations

The documentation delivery is **89.3% complete** and ready for technical review. The four plans describe the whole-export target, trace requirements to evidence and acceptance decisions, and specify how facilities can move without treating M coexistence as permanent. The Markdown preview compatibility gate passes; the issued PDFs remain the print reference. There is no application to deploy as part of this release.

Before claiming native preview support, verify each document in VS Code 1.121 or later. Success means all figures display at the intended locations, labels and critical connections remain legible at supported widths and settings, and users can navigate to every required table and evidence extract. Record which reader modes and alternatives are supported. If an opaque title, unreadable label or misleading bar remains material, do not widen this change silently: authorise separate scope. Do not rebuild the PDFs.

Keep the current preview scope decision distinct from the original publication exceptions. The release owner should accept or separately address the original Git packaging and architecture choices in §5.2 before claiming full conformance. Do not treat the legacy print recipe as equivalent to the issued files; any later reprint needs an independently verified publication procedure.

Keep document approval separate from migration approval. All 213 in-scope recorded read-only cases matched on one pinned image, but `blueprint2/understand/4-requirements-and-acceptance.md:318` records that the inquiry is not accepted. The missing material for OPTION 10270 and the PRCM options, the conditional purchasing-rule changes and the first write-path proof are programme decisions, not prerequisites to publish documentation that accurately describes them.

# 9. Development Guide

**System prerequisites**

- For compatibility checks, use Bash on Linux with Git, Node.js, Python 3, Chrome and Liberation Sans. Appendix D lists the validated versions. Use the approved read-only documentation bundle; do not install dependencies into the checkout or modify the bundle.
- For native sign-off, use a workstation with VS Code 1.121 or later. No extension is needed. There is no project service, port, database, environment file, virtual environment or login. Do not run Cargo, the bridge, recording, Docker, VEHU or source measurement for this documentation change.

**Environment setup and per-change check**

Set `DOC_TOOL_ROOT` to the provisioned bundle and `DOC_BUILD_ROOT` to your private writable parent for outputs. From the repository root, run both blocks in the same Bash session. Build output stays private, and checks run serially in a checkout.

```bash
set -euo pipefail
: "${DOC_TOOL_ROOT:?Set DOC_TOOL_ROOT to the provisioned read-only documentation bundle}"
: "${DOC_BUILD_ROOT:?Set DOC_BUILD_ROOT to an owned writable directory}"
umask 077
D=blueprint2/understand
B=6ad10ea35
OUT=$(mktemp -d "$DOC_BUILD_ROOT/vista-preview.XXXXXXXX")
node --version
npm --version
python3 --version
google-chrome --version
"$DOC_TOOL_ROOT/mermaid-cli-11.12/node_modules/.bin/mmdc" --version
node -p 'require(process.argv[1]).version' "$DOC_TOOL_ROOT/mermaid-cli-11.12/node_modules/mermaid/package.json"
timeout 180 "$DOC_TOOL_ROOT/bin/preview-check" --document 4 --out "$OUT/per-change"
```

Expect CLI `11.12.0`, engine `11.12.3`, clean Pandoc conversion and `PASS` for one preview with three inline renders and one retained SVG. Use document number 2, 3 or 5 for changes in those files.

**Whole-package gate and a single-figure proof**

```bash
timeout 420 "$DOC_TOOL_ROOT/bin/preview-check" --out "$OUT/whole"
awk -v fence="$(printf '\140\140\140')" \
  '$0 == fence "mermaid" { f=1; next } f && $0 == fence { exit } f' \
  "$D/4-requirements-and-acceptance.md" > "$OUT/input.mmd"
test -s "$OUT/input.mmd"
timeout 90 "$DOC_TOOL_ROOT/bin/mermaid-render" "$OUT/input.mmd" "$OUT/proof.svg"
test -s "$OUT/proof.svg"
if grep -qi 'Syntax error' "$OUT/proof.svg"; then exit 1; fi
for pdf in "$D"/[2-5]-*.pdf; do git show "$B:$pdf" | cmp - "$pdf"; done
git diff --check "$B" HEAD
git diff --no-renames --name-status "$B" HEAD | cut -f1 | sort | uniq -c
git log --reverse --format='%h %s' "$B..HEAD"
git status --porcelain
```

The whole check prints `PASS` for four previews. The single-fence command produces a non-empty SVG in `OUT`; it does not change any figure file. At `18f1e8504` the PDF comparisons, whitespace check and status are silent; the path inventory prints `56 D` and `4 M`. The first four log subjects correspond to documents 2, 3, 4 and 5.

**Example usage and troubleshooting**

1. In VS Code open `blueprint2/understand/4-requirements-and-acceptance.md` and choose **Open Preview** (`Ctrl+Shift+V` on Linux). Under *Functional requirements*, expect 12 rule bars, FBR-09 at 3 and the rest at 1. Tab to the parity link, activate it, check the four case classes and open a Data files extract. Use §2.3 for native acceptance.
2. If diagrams appear as code, check the editor version, use the built-in preview and rerun the isolated-fence command. If it returns a syntax error, check the exact fence and supported types; do not add an init directive or restore obsolete PNGs.
3. If text or a connection is obscured even with a passing gate, use the adjacent breakdown and compare the same view at a wider pane. Capture the native result for the release decision; the gate does not check painted layout.
4. If an extract is plain text in PDF, use its Markdown Data files link. Local CSV links are intentionally not active in the issued PDFs; internal heading links remain active. A PDF byte mismatch indicates an unintended change, not a request to regenerate the file.

# 10. Appendices

**A. Command Reference**

| Operation | Command or entry point |
|---|---|
| Preview validation | `preview-check` in the approved bundle; see §9 for per-document and whole-package invocations. |
| Inspect preview change paths | `git diff --no-renames --name-status 6ad10ea35 HEAD` |
| Inspect original technical delivery | `git log --reverse --format=%s d58afb120..1ab0bd4aa` |
| Read an issued PDF | Use an approved PDF reader; independent text and structure inspection uses Poppler `pdftotext` and `pdfinfo -struct` when provisioned. |

**C. Key File Locations**

| Path | Purpose |
|---|---|
| `blueprint2/understand/` | Four Markdown previews and four frozen, same-basename PDFs. |
| `blueprint2/understand/data/` | Ten extracts for rules, findings, acceptance, ranking, backlog and dependencies. |
| `blueprint2/understand/charts/` | Five retained Vega-Lite specifications and their SVG exports; all other figures live in Markdown. |
| `blueprint/understand/data/` | Committed export, package, interface and reference evidence. |
| `blueprint/tools/plan/` | Existing IFCAP scope, tier and work-package inputs; use the committed CSVs. |
| `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/` | Existing corpus manifest and recorded verification inputs. |
| `Packages/` | Unchanged VistA M routine and FileMan global export sources. |

At `18f1e8504`, the checkout has 43,443 tracked files, of which 28 are in the technical delivery directory. The preview range has 754 added and 821 removed text lines, plus the 28 retired binary rasters. Those are change-volume counts, not source-code measurements for the plan.

**D. Technology Versions**

| Component | Verified environment |
|---|---|
| Git | 2.56.1 |
| Node.js / npm | 22.24.0 / 11.21.3 |
| Python | 3.13.18 |
| Mermaid CLI / Mermaid / Puppeteer | 11.12.0 / 11.12.3 / 23.11.1 |
| Pandoc | 3.14 |
| Chrome | 159.0.8154.58 |
| Original issued-artifact formats | Vega-Lite 5.21; Poppler 24.02.0 for print inspection. |
| Native preview target | VS Code 1.121 or later; desktop verification pending. |

**E. Environment Variable Reference**

| Setting | Purpose |
|---|---|
| `DOC_TOOL_ROOT` | Provisioned read-only directory containing the pinned preview wrappers. |
| `DOC_BUILD_ROOT` | Owned writable parent directory for private preview proofs. |

**G. Glossary**

| Term | Meaning |
|---|---|
| IFCAP / GIP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement; its Generic Inventory Package is included in the sample. |
| Thin slice | The recorded read-only purchase-order inquiry, OPTION 1901, not an IFCAP-wide or multi-facility baseline. |
| Coexistence | Proposed per-facility routing that lets accepted Rust paths and residual M paths serve side by side while authority moves separately. |
| Static reference | A distinct recorded routine-to-routine reference; not a runtime call count. |
| Set-aside | Named reviewer disposition for a missing source; closes only the recording prerequisite, keeps the path in residual M scope and does not confer acceptance. |
