# 1. Executive Summary

## 1.1 Project Overview

Four technical plan documents — `blueprint2/understand/2-business-rules-and-security`, `3-target-design`, `4-requirements-and-acceptance` and `5-implementation-plan`, each as Markdown and a same-name PDF — plus an internal estimate under `blueprint3/testEstimate/`. They replace the first run's proposal-era set and hold the plan for modernising the ingested VistA estate in Rust, adopted facility by facility, with the ported IFCAP purchase-order inquiry (OPTION `1901`, `EN3^PRCHRPT`) as its proven increment: 213 of 213 in-scope recorded cases match. It is written for the technical reviewer who checks every claim against this repository.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 76% Complete
    "Completed Work (238h)" : 238
    "Remaining Work (76h)" : 76
```

| Metric | Value |
|---|---|
| Total Hours | 314 |
| Completed Hours (Baseline: Human with agentic-assist) | 238 |
| Remaining Hours | 76 |
| Completion | 238 ÷ (238 + 76) = 238 ÷ 314 = 75.8%, reported as 76% |

The percentage counts only the four documents, the estimate and the two path-to-production activities of Section 2.2.

## 1.3 Key Accomplishments

- Four documents complete at 26, 28, 22 and 36 Letter pages, every fixed section present, no superseded document retained.
- 36 figures — 30 Mermaid, 6 Vega-Lite — captioned above, alt text equal to the caption, broken down row by row, each reproducible byte-for-byte from its source.
- Seven CSV registers, 1,050 rows, from 52 rules to 49 dependency pairs.
- An internal estimate with a 14-step method, 36 milestone-by-engineer rows, 6 pricing rows and a ten-assumption sensitivity run.
- Four PDFs tagged, outlined, Letter-size, font-embedded, 192–215 ppi, one alt text per figure, no outbound link — reproducible from one command.
- Content constraints held: no price, effort, time or percentage in any document, 0 repeated sentences of 15+ words, the crate at 209 tests passing.

## 1.4 Critical Unresolved Issues

Eight open items remain of the 42 the work was scoped against — 40 requirements plus two path-to-production activities. Two requirements are partially complete; the rest is consistency and production work.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| Set palette cannot reach 14 Mermaid bar, mindmap and quadrant figures through the shared print theme | Those figures print in near-default fills; values stay readable in each breakdown table | Documentation engineer | 10h |
| Two breakdown tables and one label-plus-table pair start on the page after their visual | A printed copy splits a label from its table in three places | Documentation engineer | 8h |
| Four figures print below body text (Figures 3.3-1, 3.3-2, 5.6-1, 5.7-1; 2.7–6.1 pt) | A reader working from visuals alone cannot read those label sets | Documentation engineer | 12h |
| Document 4 alone carries 13 inline-style keep wrappers in its Markdown | Raw HTML in one source; it never reaches the PDF | Documentation engineer | with the keeps above |
| Internal references resolve only through the documented build, not in a plain Markdown render | Another reader shows roughly a third of the cross-references dead | Documentation engineer | 6h |
| Consistency polish outstanding across documents 2, 3 and 5 | Key Findings list form, Confidence wording, two Total rows, two short forms, caption hard breaks | Documentation engineer | 10h |
| Seven estimate inputs cite "Request" with no repository source | A reader cannot open the provenance of a commercial input | Commercial owner and engineer | 6h |
| No committed gate runs the document checks; no reader or assistive-technology pass | A later edit can regress a ceiling or caption silently; accessibility is unproven | Documentation engineer | 24h |

## 1.5 Access Issues

No access issues identified. Every command in Section 9 runs from the checkout without a credential, registry, container or network: the crate has zero dependencies and the corpus replays from committed files.

## 1.6 Recommended Next Steps

1. **[High]** Commit the document gates and the build command so a ceiling or a PDF property fails a build, not a memory (16h).
2. **[High]** Hold the figure palette and the print keeps in repository configuration and re-render the 14 affected figures (18h).
3. **[High]** Re-lay or split Figures 3.3-1, 3.3-2, 5.6-1 and 5.7-1 for body-text labels, then re-run the page checks (12h).
4. **[Medium]** One consistency pass over the Key Findings list form, Confidence wording, Total rows and caption hard breaks (10h).
5. **[Low]** Confirm the estimate's ten assumptions and each input's provenance, then audit the four PDFs with an independent reader and assistive technology (14h).

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Document 2 — Business Rules and Security | 42 | `2-business-rules-and-security.md` and its 26-page PDF: 52-row current-state rule register (26 preserved, 26 not yet ported), 12 future-state rules with classes 6/3/3, security assessment of 13 findings in six weakness classes, four figures, `data/2-current-rules.csv` and `data/2-security-findings.csv` |
| Document 3 — Target Design | 46 | `3-target-design.md` and its 28-page PDF: system context, facility onboarding and the three facility states, containers and 15 components, 17 interfaces, gap verdicts 1/1/69/218/330 by work package, 206 packages by role class, 12 figures and `data/3-package-scope.csv` |
| Document 4 — Requirements and Acceptance | 38 | `4-requirements-and-acceptance.md` and its 22-page PDF: 35 requirements, the parity matrix with dispositions 35/2/28, the traceability chain for one requirement, 42 acceptance criteria, 7 figures, `data/4-parity-matrix.csv` and `data/4-traceability-matrix.csv` |
| Document 5 — Implementation Plan | 50 | `5-implementation-plan.md` and its 36-page PDF: the scope split 1/70/218/330 of 619 options, a 623-story backlog over 18 work packages, four size classes, two work-breakdown figures, the 49-pair dependency matrix, 14 sequencing steps, nine milestones, cut-over and rollback, the master test method, a 20-risk register (11 High, 9 Medium) and 13 figures |
| Internal estimate | 26 | `timeline-calculation.md`, `pricing-calculation.md` and their four registers: the 14-step method from programme hours to accelerated hours, 36 milestone-by-engineer rows, 6 path-by-case pricing rows, a ten-assumption sensitivity run, a tier split and the anti-leakage rules that keep every figure out of the document folder |
| Print chain and PDF conformance | 18 | One reproducible build path for all four PDFs: caption and alt binding, raster density at 192–215 ppi, tagging with an outline equal to the heading count, margin and blank-page checks, and verification that a fresh build of each document reproduces its committed pages |
| Cross-document conformance | 12 | One home per fact with section-number citations, internal anchors resolving in the built documents, no repeated sentence of 15 or more words, the four word ceilings, and the three clean-text commands with the one sanctioned hit inside the `FBR-09` row |
| First-run retirement and commit hygiene | 6 | Removal of the 26 superseded first-run files with their replacements landing in the same commit, the five-commit history with its `Sections:`, `Removed:` and `PDF tools:` blocks, and the tool versions read back before each commit |
| **Total** | **238** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| Set palette on the 14 Mermaid figures the shared theme cannot colour (add the palette keys, re-render, re-verify print) | 10 | High |
| Page keeps for breakdown tables and label-plus-table pairs, retiring document 4's 13 inline wrappers behind a supported mechanism | 8 | High |
| Figure legibility at print size for Figures 3.3-1, 3.3-2, 5.6-1 and 5.7-1 | 12 | High |
| Provenance of the estimate's seven commercial inputs: state that no repository file supplies them and have the commercial owner confirm each value, together with the ten assumptions the two records rest on | 6 | High |
| Reference portability: make every internal reference resolve in any Markdown reader, not only in the documented print chain | 6 | Medium |
| Consistency pass: Figure 3.5-2 label case, Figure 3.5-1 stack order, the Total rows under Figures 3.5-1/5.2-1/5.3-1, the two short forms in 4.4.1, the Confidence wording across documents, the Key Findings list form, the 20 two-space caption hard breaks, document 5's VistA gloss, the label-size rule in `3-packages-by-role-class`, the "three are commercial" wording and the blank lines at end of file in documents 2 and 3 | 10 | Medium |
| Path to production: commit the document gates and the build command, and run them in CI | 16 | Low |
| Path to production: third-party reader and assistive-technology audit of the four PDFs | 8 | Low |
| **Total** | **76** | |

## 2.3 Estimation Basis and Confidence

Hours are human-equivalent effort for the deliverable each row produced, measured against the artefact in the tree: a document's hours cover its prose, its registers, its figures and their breakdown tables, and the verification its pages carry. The four documents and the estimate carry high confidence because their output is bounded and countable — word ceilings, row counts, page counts and reproduced rasters. The print chain carries medium confidence because it depends on host tooling versions. Of the remaining rows, the palette, keeps, portability and provenance figures are high confidence (each is a mechanical edit plus a rebuild and re-check), the consistency pass is high confidence because every item is a one-line change, while figure legibility is low confidence: making four dense figures readable at the 624-pixel print width needs a split or a placement change whose outcome is measured rather than known. The two path-to-production rows are medium confidence because the CI surface does not exist yet.

# 3. Test Results

Every figure below was produced by a run in this checkout, and the counts are the ones those runs reported.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Port logic (`rust/ifcap-po-inquiry/src/lib.rs`) | `cargo test`, Rust 1.99.1 | 169 | 169 | 0 | no coverage tool in the toolchain; the suite reports none | The purchase-order inquiry's rules, formatting and screen logic reproduce the recorded VistA behaviour, including the 108-row branch census with 47 branches exercised. |
| Bridge integration (`tests/bridge.rs`) | `cargo test` | 20 | 20 | 0 | — | The request bridge fronting the port answers the recorded request shapes and rejects the malformed ones. |
| Recorded corpus gates (`tests/corpus.rs`) | `cargo test` | 8 | 8 | 0 | 231 recorded cases, classes 200/13/13/5 | The corpus is well formed, deterministic and class-compliant; `GC-01` to `GC-05` read `PASS` and the in-scope line reads `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`. |
| Equivalence and report checks (`tests/equivalence.rs`) | `cargo test` | 12 | 12 | 0 | every report section and digest | `REPORT.md`'s verdicts, its known-answer digests and its corpus inputs agree with each other and with the committed recordings. |
| Upstream analysis checker | `blueprint/tools/understand/check_docs.py` | 8,385 row checks | 8,381 | 0 (4 skipped) | 6,734 citations | Every citation under `blueprint/` resolves to a live line and every figure the analysis publishes is backed by the repository, so the facts the four documents draw on are sound. |
| Document structure, length and clean text | `count_words.py` plus heading, caption, clean-text, percentage and repeat scripts | 36 checks over 4 documents | 36 | 0 | 4 ceilings, 36 figures, 363 long sentences | Each document holds its fixed section order, ends its key findings with one evidence-limits bullet, stays inside its ceiling (4,303 of 4,635; 3,479 of 4,509; 3,720 of 4,138; 4,683 of 5,000), names no tool in a caption, and carries no price, effort, time, run commentary or percentage. |
| Figure reproducibility | `mmdc` 12.2.0 (mermaid 12.4.1) and `vl_render.py` 1.9.0 (Vega-Lite 5.21) | 36 renders | 36 | 0 | all 72 chart files | Every committed figure is exactly the render of its committed source: 30 of 30 PNGs and 6 of 6 SVGs came back byte-identical. |
| PDF print and accessibility gates | `pdfinfo`, `pdffonts`, `pdfimages`, `pdftotext -bbox`, `pdftoppm` | 44 checks over 4 PDFs | 44 | 0 | 26/28/22/36 Letter pages, 24 rasters | Each PDF is Letter-size, tagged with an outline equal to its heading count, fully font-embedded, free of outbound links, without a blank page, with every word inside the margins and one alt text per figure equal to its caption. |

**Not Covered**

- No committed test asserts a figure's printed geometry, caption adjacency or page fill. Those properties are established by measurement on the delivered PDFs, so a later edit can move them without anything failing — the gap Section 2.2's CI row closes.
- The four PDFs were inspected with Chrome's print engine and Poppler only; no independent reader (Acrobat, Preview, an office suite) and no screen-reader session was exercised, so tagged-PDF structure and reading order are verified structurally rather than by use.
- The crate's corpus runs in replay mode. No live VistA recording, container or image was started here, so the recording path itself is outside what this suite exercises.
- The estimate's arithmetic is verified against its printed inputs and its own invariants; the commercial assumptions behind those inputs (acceleration factor, delivery rate, platform baseline, included lines, generated-line projection) cannot be verified from the repository and stay unconfirmed.
- The 52-rule register, the 13 security findings and the 206 package rows trace to the upstream analysis, whose own measurements are carried as final; no figure in this delivery was re-measured against the VistA export.

# 4. Runtime Validation & UI Verification

**What was driven, and what it showed**

- ✅ **Document 2 print rendering, in Chrome** — 0 console messages, 6 of 6 requests returned 200, all 4 figures painted at their intrinsic sizes (526×393, 1400×1000, 1568×1046, 1400×1000), the 52-row rule register showed 0 clipped cells of 371 at both 1886 px and the 624 px print width, the first and last rule IDs printed in full, and 41 anchor targets all resolved with 7 clicks landing on the named headings.
- ✅ **Document 4 print rendering, in Chrome** — 0 console messages, 9 of 9 requests 200, all 7 figures painted, 7 of 7 captions printed immediately above their images, and 29 anchors over 14 targets all resolved with 8 clicked.
- ✅ **Document 5 print rendering, in Chrome** — 0 console messages, 15 of 15 requests 200, all 13 figures painted, 13 of 13 captions above their images, 35 tables with 1,546 cells showing 0 overflow and 0 overlapping rows at both 1280 px and the 624 px print width, and 46 anchors over 14 targets resolved with 10 clicked. Figure 5.7-1 printed with its caption above it and its full 14-row breakdown table beneath.
- ✅ **Rebuild of all four documents** — one documented command produced each PDF with the same page count (26, 28, 22, 36), identical extracted text and identical page rasters (26 of 26 and 22 of 22 compared pixel for pixel).
- ✅ **PDF deliverable** — the four PDFs carry 612×792 pt pages, `Tagged: yes`, the document title as Title, no Author or Subject, `/Lang (en-US)`, all fonts embedded, raster images at 192–215 ppi, 0 `/URI` and 0 `file:` annotations, and alt text counts of 4, 12, 7 and 13 matching the figure counts.
- ✅ **Ported crate at runtime** — `cargo test --offline --locked` exits 0 with 209 tests in 41 s, and the corpus gates read `GC-01` to `GC-05` `PASS` in replay mode.
- ⚠ **Figure legibility** — four figures print below body text: Figure 3.3-1 at about 4.8 pt, Figure 3.3-2 at about 6.1 pt, Figure 5.6-1 at about 2.7 pt and Figure 5.7-1 at about 3.2 pt, the last capped to 331 px wide by its height.
- ⚠ **Set palette** — 14 Mermaid bar, mindmap and quadrant figures print in near-default fills rather than the set palette, because the shared print theme carries no colour for those chart families.
- ⚠ **Print composition** — two breakdown tables and one label-plus-table pair begin on the page after their visual, so three page spreads split a label from its table.
- ❌ **Nothing failed.** No flow, document or figure failed a runtime check.

**Never exercised at runtime**

- No independent PDF reader and no screen reader: page structure and reading order were verified through the tag tree, the outline and per-figure alt text, not by consuming the files with assistive technology.
- No live VistA session, container or image: the crate's parity suite replays committed recordings, and `GOLDEN_DIR` and `VEHU_CONTAINER` stayed unset throughout.
- No interaction with the port's own browser front end (`rust/ifcap-po-inquiry/frontend`): this delivery changes no application behaviour, and nothing it adds is served by the bridge.
- No external service of any kind: the documents cite plan files and crate evidence, and the estimate's commercial inputs have no repository source to consult.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable | Benchmark | Status | Evidence |
|---|---|---|---|
| Document 2 — Business Rules and Security | Fixed section order, 52-rule register, 12 future-state rules, security assessment | ✅ PASS | `blueprint2/understand/2-business-rules-and-security.md`; 52 rows, classes 6/3/3, 13 findings; clean text, ceilings and PDF gates all pass |
| Document 3 — Target Design | Fixed section order, 15 components, 17 interfaces, gap verdicts and the scope split | ✅ PASS | `blueprint2/understand/3-target-design.md`; verdicts 1/1/69/218/330; 206 packages by role class |
| Document 4 — Requirements and Acceptance | Fixed section order, verdict vocabulary in one home, recorded results, 42 criteria | ✅ PASS | `blueprint2/understand/4-requirements-and-acceptance.md`; dispositions 35/2/28; statuses 14/10/6/5 |
| Document 5 — Implementation Plan | Scope split, 623-story backlog, size classes, sequencing, milestones, migration, test method, risk register | ✅ PASS | `blueprint2/understand/5-implementation-plan.md`; 20 risks with 11 High, `R-15` absent; 13 figures |
| Internal estimate and its isolation | 14-step method, six files, no figure leaking into the documents | ⚠ PARTIAL | `blueprint3/testEstimate/`; 36 timeline rows and 6 pricing rows verified; 0 isolation hits; seven inputs lack a file-level source |
| Content constraints | No money, effort or time; no run commentary; no percentage; one home per fact | ✅ PASS | Clean-text commands return only the sanctioned `FBR-09` hit; 0 repeated sentences of 15+ words; 0 percentages |
| Visual system | Figure inventory, caption above, alt equal to caption, breakdown below, node caps, palette | ⚠ PARTIAL | 36 of 36 figures present and captioned; 14 figures cannot take the palette; 34 of 36 breakdown tables share their figure's page; four figures print small |
| Length and readability | Per-document word ceilings, largest body table within limits | ✅ PASS | 4,303/3,479/3,720/4,683 against 4,635/4,509/4,138/5,000; largest table 52 rows |
| PDF print and accessibility | Letter, tagged, outlined, embedded, in margin, alt text, internal links only | ✅ PASS | 44 of 44 gates over the four PDFs, verified with Poppler and Chrome |
| Change-set scope | Only the mapped paths change; protected trees byte-identical | ✅ PASS | 93 additions and 26 removals, all inside `blueprint2/understand/` and `blueprint3/testEstimate/`; 0 changed paths elsewhere |
| Commit contract | Five commits, fixed subjects, required body blocks, in the fixed order | ✅ PASS | `git log d58afb120..HEAD` shows the five commits with their `Sections:`, `Removed:` and `PDF tools:` blocks, no merge among them |
| Path to production | The document checks run automatically; the PDFs are consumed by a reader and assistive technology | ❌ NOT MET | The checks are run-time commands, not committed gates; no independent reader or screen-reader pass |

## 5.2 AAP & Rule Divergences and Gaps

| # | What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|---|
| 1 | §0.13.1 names a `/tmp` toolchain, `pandoc -f gfm` and a Chrome command-line print | The documents build through the host's single published command, which reads the Markdown with implicit figures and presets the print pass | The environment publishes one verified build for every clone and it ranks above the plan's literal command; `-f gfm` alone disables the implicit figures the alt-text check reads | None on content: all four PDFs reproduce identically and every page gate passes | None required; a maintainer who wants the literal filter must renormalise every anchor |
| 2 | §0.11.1 keeps a caption, its visual and its breakdown table together; §0.13.1 commits no stylesheet | 36 of 36 captions stay with their visuals and 34 of 36 breakdown tables do; document 4's Markdown carries 13 inline-style keep wrappers | The print stylesheet is shared, read-only host tooling, and no other mechanism binds a label to the table beneath it | Three page spreads split a label from its table, and one document's source carries raw HTML that never reaches the PDF | 8h: add a keep-together rule where the stylesheet is maintained, then retire the wrappers |
| 3 | §0.11.1 takes every theme setting from the shared configuration through `-c`, one palette across the set | 10 chart sources carry their own `config` block for label size, plot palette, note colours or clip insets | The shared theme sets no colour for Mermaid bar, mindmap or quadrant charts, an init directive is barred by the clean-text rule, and the configuration is read-only host tooling | 14 figures print in near-default fills instead of the set palette, and three figures need their in-source keys to reproduce | 10h: hold the palette in one committed render configuration and re-render |
| 4 | §0.13.1 renders every Mermaid source at scale 2 | Charts render at scale 3, and two tall figures at 1.5 and 1.53 | The environment's published command fixes scale 3; the two tall chains overflow the printed text area at a higher scale | None: raster density rises to 192–362 ppi, above the 150 ppi floor, at the same printed size | None |
| 5 | §0.11.2 fixes the figures' contents; §0.11.1 caps a visual at the 624 px text width; §0.13.2 wants nothing clipped | Figures 3.3-1, 3.3-2, 5.6-1 and 5.7-1 print whole and unclipped but with labels at about 4.8, 6.1, 2.7 and 3.2 pt | No layout of 24 containers, 15 components, a 12-node dependency graph or 14 steps in five waves fits 6.5 in at body-text size, and dropping nodes is forbidden | A reader working from the visuals alone cannot read those four label sets in print | 12h: split or re-lay those four figures and re-run the page and caption checks |
| 6 | §0.10.3 requires every relative link and image to resolve, and the documents rely on internal section references | Internal references resolve in the documented build and in each PDF; document 4 keeps 29 anchor links among 43 section references, the rest plain text | Heading identifiers differ between Markdown readers, so anchors were kept only where the documented build resolves them | A reader who renders the Markdown with another reader cannot follow roughly a third of the cross-references | 6h: make every reference resolve in any reader |
| 7 | §0.9.2 labels each commercial input as coming from the platform vendor's own return-on-investment analyses, confirmed by an internal desk | Both estimate registers label them "From the ROI analyses" and "to be confirmed by the commercial owner" | A higher-order constraint keeps the platform vendor's name and its internal desk out of work product | Cosmetic only: the provenance and the confirmation status still read off each row | None — sanctioned by that higher constraint |
| 8 | §0.9.1 defines a register's `source` cell as the label plus `file:line` | Seven commercial rows read `<label>; Request` with no file and line | No repository file states those inputs; they are supplied assumptions | A reader cannot open the provenance of a commercial input | 6h: state the absence explicitly and have the owner confirm each value |
| 9 | §0.9.1 and §0.9.3 describe a milestone Gantt | The milestone chart is a week-axis text chart inside the record | A Gantt needs calendar dates, and the record states that no date appears in it | None: the axis, the bars and the milestone markers carry the same information | None |
| 10 | §0.1.2's template specifies bulleted key findings | Documents 2, 3 and 4 use numbered lists (document 4 adds a separate evidence-limits bullet); document 5 uses bullets | The lists were written to read as ranked findings in the three analytical documents | Presentation only; the structure check still passes on all four | With the consistency pass in Section 2.2 |
| 11 | §0.5.1 fixes one three-value Confidence definition for every document | The Confidence rows word the three values differently in documents 2, 3 and 5 | Each document's conventions table was written to its own vocabulary | A reader comparing documents must reconcile three wordings for the same scale | With the consistency pass in Section 2.2 |

Two divergences block release as they stand: the figure palette (row 3) and the print keeps (row 2), because together they mean a printed review copy shows 14 figures in colours the set does not define and splits three labels from their tables. The palette has one cause: Mermaid reads bar, mindmap and quadrant colour only from theme variables the shared configuration does not set, and the clean-text rule forbids the one in-source channel that would reach them. The workaround — keys in ten chart sources — keeps every figure reproducible from the repository but leaves those 14 figures off-palette; the durable fix is a committed render configuration that carries the palette, after which the in-source keys can be removed.

Figure legibility (row 5) is the harder gap. The four figures are dense by design: Figure 3.3-1 draws the five required containers and 24 parts, Figure 5.6-1 the twelve work packages that cross a boundary, and Figure 5.7-1 fourteen steps in five wave bands. The specification fixes their contents and caps their printed width, so a faithful render at that width puts the labels at 2.7 to 6.1 pt. Mitigation must therefore come from the figures themselves — a split into two figures, or a wider placement where the page allows it — not from shrinking the text; each figure's breakdown table already carries every label as selectable text, which is why this is reported as degraded rather than failing.

Reference portability (row 6) is a smaller but real gap: the documents resolve their internal links through the documented build, which strips heading numbers from identifiers. A reader who renders the Markdown with a stock reader sees those links dead. Closing it means emitting explicit ids for numbered headings so both readers agree, which is a mechanical change across four files and does not alter a printed word.

Estimate provenance (row 8) is the only gap a reader cannot close from the repository alone. The seven commercial inputs — the acceleration factor, the hours in a week, the platform baseline and its included lines, the per-line rate, the delivery rate and the engineer counts — come from outside the checkout and are marked to be confirmed in both registers. Until the commercial owner confirms them, every price in `blueprint3/testEstimate/` moves with them; the records already name each one in their input registers, so the confirmation is a decision, not an analysis.

# 6. Risk Assessment

Forward-looking only: what can still go wrong with these documents in use.

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| No committed gate runs the document checks, and the analysis checker grades `blueprint/` only, so a later edit can break a word ceiling, a caption pairing or a PDF property without anything failing | Technical | High | High | Commit the build command and the property checks and run them in CI (Section 2.2, 16h) | Open |
| Print fidelity depends on host tooling the repository does not hold: the `pandoc` 3.14, Chrome 158, `mmdc` 12.2.0 and `vl-convert` 1.9.0 versions set the 26/28/22/36 pagination, and the theme colours 14 figures need are not in any committed file, so a re-render elsewhere reflows the pages and changes those fills | Technical | Medium | High | Pin the versions in a container image, carry the palette in one committed render configuration, and assert page counts and caption adjacency in the gate | Open |
| Four figures print below body text (2.7–6.1 pt), so a reader working from visuals alone cannot read them | Technical | Medium | High | Split or re-lay those figures (Section 2.2, 12h) | Open |
| Internal references resolve only through the documented build, so another Markdown reader shows dead links | Technical | Low | High | Emit explicit heading ids (Section 2.2, 6h) | Open |
| The estimate's pricing sits in `blueprint3/testEstimate/` and is kept out of the documents by convention and a text scan, not by access control; publishing the folder with the document set discloses commercial figures | Security | High | Low | Publish the estimate separately from `blueprint2/`, and keep the isolation check in the gate | Open |
| Document 2 records three High-severity findings in mutable VistA code with target verdicts, so a reader can mistake a documented finding for an accepted or remediated risk | Security | High | Medium | State the finding status explicitly wherever the findings are summarised for a decision-maker | Open |
| The estimate's commercial assumptions (acceleration factor, delivery rate, platform baseline and included lines, generated-line projection, engineer counts) are unconfirmed, and both prices move with every one of them | Integration | High | Medium | Have the commercial owner confirm each value before either price is quoted (Section 2.2, 6h) | Open |
| Every fact cites `blueprint/` by path and line (for example `blueprint/plan/10-effort-estimation.md:281-283`) and nothing checks those citations, so an upstream edit breaks a citation silently | Integration | Medium | High | Extend the citation check to the document folder, as the CI row does | Open |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (238h)" : 238
    "Remaining Work (76h)" : 76
```

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'xyChart': {'plotColorPalette': '#5B39F3'}, 'background': '#FFFFFF'}}}%%
xychart-beta
    title "Remaining hours (76h) by priority"
    x-axis [High, Medium, Low]
    y-axis "Hours" 0 --> 40
    bar [36, 16, 24]
```

| Priority | Remaining hours | Where they sit |
|---|---|---|
| High | 36 | Figure palette 10, print keeps 8, figure legibility 12, estimate provenance 6 |
| Medium | 16 | Reference portability 6, consistency pass 10 |
| Low | 24 | Committed gates and CI 16, third-party reader and assistive-technology audit 8 |
| **Total** | **76** | |

| Status | Share of the work |
|---|---|
| Completed — 238 hours | 76% |
| Remaining — 76 hours | 24% |

# 8. Summary & Recommendations

**What was delivered.** The repository now holds a complete technical plan for modernising the ingested VistA estate in Rust: `2-business-rules-and-security` (52 current-state rules, 12 future-state rules, 13 security findings), `3-target-design` (context through components, 17 interfaces, gap verdicts 1/1/69/218/330), `4-requirements-and-acceptance` (35 requirements, a parity matrix of 65 rows, 35 traceability rows, 42 criteria) and `5-implementation-plan` (the scope split of 619 options, a 623-story backlog, four size classes, 14 steps, nine milestones, cut-over and rollback, the master test method, a 20-risk register), each as Markdown and a same-name PDF, with 36 figures, seven CSV registers holding 1,050 rows between them, and an internal estimate whose 14-step method turns the plan's hours into a duration and two prices.

**What was verified.** All four PDFs pass 44 print and accessibility gates, reproduce page for page from one documented build command, and render in a browser with no console message, no failed request and no clipped table cell at the 624 px print width. Every one of the 36 figures re-renders byte-identically from its committed source. The document checks confirm the fixed section order in all four, the four word ceilings (4,303/3,479/3,720/4,683), 0 repeated sentences of 15 or more words across 363 candidates, and the content constraints: no price, effort, time or percentage in any document. The ported crate still passes 209 tests with clippy, formatting and rustdoc clean.

**What remains.** The delivery is 76% complete by hours — 238 of 314. The open work is concentrated and mostly mechanical: the figure palette the shared theme cannot express (10h), the print keeps that leave three labels and two breakdown tables a page away from their visuals (8h), four figures that print below body text (12h), the seven commercial inputs that need a stated provenance and an owner's confirmation (6h), reference portability (6h), one consistency pass (10h), and two path-to-production activities — committed CI gates (16h) and a reader and assistive-technology audit (8h).

**Critical path to production.** First, commit the gates and the build command so the document properties stop depending on a reviewer's memory; nothing else protects the 4,683-word ceiling or the 36 caption pairings from a later edit. Then close the visual layer: a committed render configuration for the palette, the keep-together rule where the stylesheet is maintained, and the four dense figures re-laid. Then the estimate: confirm ten assumptions with the commercial owner and state each input's provenance, so the two prices rest on agreed numbers. Independent-reader and assistive-technology verification can run in parallel with the visual work.

**Production readiness assessment.** Content, structure, length, clean text, print properties, figure reproducibility and the crate's own tests are release-ready: a reviewer can check every claim against the repository, and the recorded evidence behind the parity figures — `MATCHED 213 OF 213 IN-SCOPE CORPUS CASES`, acceptance still "Not accepted." — is carried intact. The visual layer and the absence of committed gates are what keep this at 76%: neither is a content defect, both are visible in a printed review copy, and both have a bounded fix. On that basis the document set is fit for technical review now and fit for release once the eight open items in Section 1.4 are closed.

# 9. Development Guide

## 9.1 System Prerequisites

- Linux x86-64 host with a shell, and the repository checkout on the branch that carries this delivery.
- Rust 1.99.1 through `rustup` (the crate's `rust/ifcap-po-inquiry/rust-toolchain.toml` pins it). Never set `RUSTUP_HOME` or `CARGO_HOME`, and export `RUSTUP_AUTO_INSTALL=0` in every cargo command so a wrong pin fails instead of downloading a toolchain.
- The document toolchain, installed outside the repository: Mermaid CLI 12.2.0 bundling mermaid 12.4.1, `vl-convert-python` 1.9.0 at Vega-Lite 5.21, pandoc 3.14, Poppler 26.01.0, Node.js 22.23.5 and Google Chrome 158. On this host they live under `/opt/doc-tools`; the commands below use those paths.
- Python 3.13 for the standard-library check scripts.
- No database, container, service account or network access is needed. The crate declares zero dependencies, so cargo runs `--offline --locked`.

## 9.2 Environment Setup

```bash
# from the repository root; keep every build artefact outside the checkout
export OUT="$HOME/doc-build" && mkdir -p "$OUT"
export TMPDIR="$OUT"
# replay mode for the crate: both of these must stay unset
unset GOLDEN_DIR VEHU_CONTAINER
```

Nothing else is configured. There is no `.env`, no site generator and no root package manifest: the repository holds documents, the upstream analysis and the Rust crate, and every tool lives outside it.

## 9.3 Dependency Installation

```bash
# nothing to install for the crate: zero dependencies, a pinned toolchain, an offline build
cd rust/ifcap-po-inquiry && export RUSTUP_AUTO_INSTALL=0
cargo build --offline --locked          # exit 0 on a warm target in under a second
```

The document toolchain is shared host tooling; do not reinstall, upgrade or delete it. Confirm it before a build:

```bash
/opt/doc-tools/node_modules/.bin/mmdc --version                       # 12.2.0
node -p "require('/opt/doc-tools/node_modules/mermaid/package.json').version"   # 12.4.1
PYTHONPATH=/opt/doc-tools/py python3 -c "import vl_convert as v; print(v.__version__)"  # 1.9.0
/opt/doc-tools/pandoc-3.14/bin/pandoc --version | head -1             # pandoc 3.14
pdfinfo -v 2>&1 | head -1                                             # pdfinfo version 26.01.0
google-chrome --version                                               # Google Chrome 158.0.8127.88
```

## 9.4 Application Startup and Verification

The crate's suites are the application check; nothing needs to be served.

```bash
cd rust/ifcap-po-inquiry && export RUSTUP_AUTO_INSTALL=0
cargo test --offline --locked           # 209 tests pass in about 41 s; exit 0
cargo clippy --offline --locked --all-targets        # exit 0, zero warnings
cargo fmt --check                                    # exit 0
RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items
```

Expected output of the test run: four suites — `169 passed` (library), `20 passed` (bridge), `8 passed` (corpus), `12 passed` (equivalence) — with `0 failed`, and doc-tests `0`. The corpus suite prints the capture verdicts `GC-01` to `GC-05` `PASS`.

The repository analysis check:

```bash
cd <repository root>
python3 -B blueprint/tools/understand/check_docs.py .
# 7 checks, 8385 rows (8381 PASS, 0 FAIL, 4 SKIP), 6734 citations checked
```

## 9.5 Building a Document and Its Figures

```bash
cd <repository root>
/opt/doc-tools/build_doc.sh blueprint2/understand/4-requirements-and-acceptance.md \
    "$OUT/4-requirements-and-acceptance.pdf" "$OUT/build-4"
```

The script renders any Mermaid fence, copies the document's `charts/` and `data/` beside a print copy, runs pandoc, applies the print stylesheet, sizes every image to half its pixel width capped at 624 CSS pixels, and prints a tagged PDF with Chrome. Expect 1–5 s per document and page counts of 26 (document 2), 28 (document 3), 22 (document 4) and 36 (document 5).

Re-render one figure from its source and confirm it reproduces:

```bash
/opt/doc-tools/node_modules/.bin/mmdc -p /opt/doc-tools/config/puppeteer.json \
  -c /opt/doc-tools/config/mermaid.json \
  -i blueprint2/understand/charts/5-sequencing.mmd \
  -o "$OUT/5-sequencing.png" -s 2 -b white
cmp "$OUT/5-sequencing.png" blueprint2/understand/charts/5-sequencing.png   # identical

PYTHONPATH=/opt/doc-tools/py python3 /opt/doc-tools/bin/vl_render.py \
  blueprint2/understand/charts/2-current-rules-preserved.vl.json "$OUT/2-current-rules-preserved.svg"
cmp "$OUT/2-current-rules-preserved.svg" blueprint2/understand/charts/2-current-rules-preserved.svg
```

## 9.6 Validating a Document and Its PDF

```bash
python3 /opt/doc-tools/checks/count_words.py blueprint2/understand/*.md
# 4303  3479  3720  4683   against ceilings 4635 / 4509 / 4138 / 5000

# content constraints: only the sanctioned FBR-09 "dollar" may match command 1
grep -niE '\$[0-9]|\bUSD\b|\bprice|pricing|\bcosts?\b|budget|per hour|\bhours?\b|effort-weeks?|\bweeks?\b|\bmonths?\b|staffing|team size|engineer count|dollar|statement of work|\bSOW\b|proposal' \
  blueprint2/understand/*.md

# nothing about how the documents were produced
grep -niE 'mermaid|vega|render|could not be drawn|\bdeck\b|testEstimate|timeline-calculation|pricing-calculation|arc42|this run|this prompt' \
  blueprint2/understand/*.md

# no artefact codes, long identifiers or diagram comment lines
grep -nE 'P[0-9]-[0-9]{2}|DG-[0-9]|CC-[0-9]|PI-[0-9]|\b[0-9a-f]{9,40}\b|^\s*%%' \
  blueprint2/understand/*.md blueprint2/understand/charts/*.mmd

# PDF properties
pdfinfo blueprint2/understand/4-requirements-and-acceptance.pdf | grep -E 'Title|Pages|Page size|Tagged'
pdffonts blueprint2/understand/4-requirements-and-acceptance.pdf          # every row emb yes
pdfimages -list blueprint2/understand/4-requirements-and-acceptance.pdf   # every row >= 150 ppi
pdftotext -bbox blueprint2/understand/4-requirements-and-acceptance.pdf - | grep -c '<word'
```

## 9.7 Example Usage

```bash
# read the recorded result the documents carry
grep -n 'MATCHED 213 OF 213' rust/ifcap-po-inquiry/REPORT.md

# the scope split the three documents share
grep -n 'Total | 1 | 70 | 218 | 330' blueprint2/understand/5-implementation-plan.md

# the estimate's two prices, their duration and the hours saved
cat blueprint3/testEstimate/data/pricing-results.csv
```

## 9.8 Troubleshooting

- **`error: externally-managed-environment` on `pip`** — nothing here needs a pip install; if you add one, use a virtual environment rather than the system interpreter.
- **`cargo` tries to download a toolchain** — you are missing `RUSTUP_AUTO_INSTALL=0`, or `rust-toolchain.toml` was edited; the pin is 1.99.1.
- **A cargo command wants the network** — the crate has zero dependencies; a registry request means a manifest changed. Restore it and re-run with `--offline --locked`.
- **A PDF loses its pagination or a caption moves** — the print pass depends on the pandoc, Chrome and stylesheet versions above; compare `pdfinfo` page counts (26/28/22/36) before hunting the Markdown.
- **A figure renders in the wrong colours** — Mermaid reads bar, mindmap and quadrant colours only from theme variables; several sources carry their own `config` block for that reason, so render through the two configuration files shown above and never by hand.
- **`mmdc` prints dbus or sandbox noise** — harmless in headless Chrome; the exit code and the rendered PNG are what matter.
- **A document build writes into the checkout** — it should not: pass an output path and a work directory under `$OUT`, because nothing generated belongs in the repository.

# 10. Appendices

## A. Command Reference

| Purpose | Command |
|---|---|
| Build the crate | `cd rust/ifcap-po-inquiry && RUSTUP_AUTO_INSTALL=0 cargo build --offline --locked` |
| Run the crate suites | `cd rust/ifcap-po-inquiry && RUSTUP_AUTO_INSTALL=0 cargo test --offline --locked` |
| Lint, format and document | `cargo clippy --offline --locked --all-targets` · `cargo fmt --check` · `RUSTDOCFLAGS='-D warnings' cargo doc --offline --locked --no-deps --document-private-items` |
| Check the upstream analysis | `python3 -B blueprint/tools/understand/check_docs.py .` |
| Build one document | `/opt/doc-tools/build_doc.sh blueprint2/understand/<name>.md <out>.pdf <workdir>` |
| Render one Mermaid source | `/opt/doc-tools/node_modules/.bin/mmdc -p /opt/doc-tools/config/puppeteer.json -c /opt/doc-tools/config/mermaid.json -i <src>.mmd -o <out>.png -s 2 -b white` |
| Render one Vega-Lite spec | `PYTHONPATH=/opt/doc-tools/py python3 /opt/doc-tools/bin/vl_render.py <spec>.vl.json <out>.svg` |
| Count a document's words | `python3 /opt/doc-tools/checks/count_words.py blueprint2/understand/*.md` |
| Inspect a PDF | `pdfinfo` · `pdffonts` · `pdfimages -list` · `pdftotext -layout` · `pdftotext -bbox` · `pdftoppm -r 50 -png` |

## B. Port Reference

| Port | Owner | Note |
|---|---|---|
| 8080 | The crate's request bridge (`rust/ifcap-po-inquiry/src/bin/bridge.rs`) | Hard-coded loopback; run it only in a private network namespace, never on a shared host port |
| ephemeral | The bridge's integration tests | They bind `127.0.0.1:0` and need no fixed port |

No port is used by the documents or the estimate: nothing in this delivery serves traffic.

## C. Key File Locations

| Path | Holds |
|---|---|
| `blueprint2/understand/2-business-rules-and-security.md`, `.pdf` | Business rules and security, 26 pages |
| `blueprint2/understand/3-target-design.md`, `.pdf` | Target design, 28 pages |
| `blueprint2/understand/4-requirements-and-acceptance.md`, `.pdf` | Requirements and acceptance, 22 pages |
| `blueprint2/understand/5-implementation-plan.md`, `.pdf` | Implementation plan, 36 pages |
| `blueprint2/understand/charts/` | 30 `.mmd` sources with their `.png`, and 6 `.vl.json` specs with their `.svg` |
| `blueprint2/understand/data/` | The seven CSV registers |
| `blueprint3/testEstimate/` | `timeline-calculation.md`, `pricing-calculation.md` and their four registers |
| `blueprint/understand/`, `blueprint/plan/`, `blueprint/tools/plan/` | The upstream analysis the documents cite, unchanged by this delivery |
| `rust/ifcap-po-inquiry/` | The ported purchase-order inquiry, its bridge, its corpus and `REPORT.md` |
| `rust/ifcap-po-inquiry/REPORT.md` | The recorded results every parity figure in document 4 comes from |

## D. Technology Versions

| Tool | Version |
|---|---|
| Rust / cargo | 1.99.1 |
| Mermaid CLI / mermaid | 12.2.0 / 12.4.1 |
| Vega-Lite (vl-convert-python) | 5.21 (1.9.0) |
| pandoc | 3.14 |
| Google Chrome | 158.0.8127.88 |
| Poppler (`pdfinfo`) | 26.01.0 |
| Node.js | 22.23.5 |
| Python | 3.13.18 |

## E. Environment Variable Reference

| Variable | Value | Why |
|---|---|---|
| `RUSTUP_AUTO_INSTALL` | `0` | Makes a wrong toolchain pin fail instead of downloading one |
| `GOLDEN_DIR` | unset | Replay mode; setting it points the corpus at a recording directory |
| `VEHU_CONTAINER` | unset | Replay mode; setting it asks for a live container |
| `OUT` | any path outside the checkout | Where the PDF builds, rendered diagrams and page rasters go |
| `TMPDIR` | same as `OUT` | Keeps pandoc and Chrome temporaries out of shared directories |
| `PYTHONPATH` | `/opt/doc-tools/py` | Makes `vl_convert` importable for the spec renderer |

## F. Developer Tools Guide

| Task | Tool | Note |
|---|---|---|
| Read a rule or a requirement | any editor over `blueprint2/understand/*.md` | The CSV under `data/` holds the granular row a document summarises |
| Follow a citation | `grep -n '<fact>' blueprint/plan/<file>.md` | Documents cite plan files by path and line |
| Trace a parity figure | `rust/ifcap-po-inquiry/REPORT.md`, `tests/golden/ifcap/corpus/manifest.tsv`, `run-summary.txt` | The three files behind every recorded count |
| Inspect a figure's data | the `.vl.json` `data.values` or the `.mmd` labels | Each equals its breakdown table row for row |
| Review print output | `pdftoppm -r 50 -png` then open the page images | The fastest way to see a caption or a figure move |

## G. Glossary

| Term | Meaning |
|---|---|
| Thin slice | The one ported workflow — the IFCAP purchase-order inquiry, OPTION `1901` — that proves the method |
| Proven | An option accepted as ported on recorded parity; only OPTION `1901` is |
| Served by M until cut-over | An option still answered by the current M code at a facility until that facility's cut-over |
| Tier 1 / 2 / 3 | Options grouped by the machinery a port needs: read-only, FileMan facility access, and a mutable store |
| Golden capture | A recorded transcript of the original system, compared with the port's output byte for byte |
| Parity verdict | `MATCH`, `MISMATCH`, `BOUNDARY`, `QUARANTINED`, `NOT COMPARED`; only the first is a pass |
| Scope split | 1 Proven, 70 Served by M until cut-over, 218 Awaiting Tier 2 gate, 330 Awaiting Tier 3 gate |
| Size class | `XL`, `L`, `M`, `S` — a work package's closure size in lines of M, standing in for effort |
| Work package | One of 18 `WP-IFCAP-` units that partition IFCAP's 619 type R options |
| Evidence limits | The closing key-finding bullet that states what one recorded corpus on one image can and cannot support |
| M | MUMPS, the language VistA routines are written in |
| FileMan | VistA's database and file-access layer, which most routines call before they do any work |
