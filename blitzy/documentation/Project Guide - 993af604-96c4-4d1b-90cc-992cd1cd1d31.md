# 1. Executive Summary

## 1.1 Project Overview

This documentation set gives VA programme owners, architects and acceptance reviewers a technical plan for moving VistA from MUMPS to Rust and retiring M facility by facility. Four Markdown and PDF pairs replace five predecessor documents. They trace the programme from the whole export through domains and packages to IFCAP, including its Generic Inventory Package, and the recorded purchase-order inquiry. The set defines what to preserve, what must be proved before a switch, and what still needs a customer decision. It delivers no new application or deployment.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 86.0% Complete
    "Completed Work (196h)" : 196
    "Remaining Work (32h)" : 32
```

| Metric | Value |
|---|---:|
| Total Hours | 228 |
| Completed Hours (Baseline: Human with agentic-assist) | 196 |
| Remaining Hours | 32 |

**196 hours completed out of 228 total hours = 86.0% complete** (196 ÷ [196 + 32] × 100, rounded). The estimate covers the technical documents and their publication, not the modernization they specify.

## 1.3 Key Accomplishments

- [x] Catalogued current IFCAP rules and security findings separately from the whole-export census.
- [x] Traced future-state rules to enforcing components, requirements, backlog, observable tests and acceptance criteria.
- [x] Distinguished recorded read-only parity from customer acceptance and from unproven write-path and facility behavior.
- [x] Reconciled package ranking, domain totals and coexistence references to committed data without remeasuring source.
- [x] Defined facility onboarding, user routing, interface authority, writer authority and coordinated rollback.
- [x] Published four tagged Letter PDFs, ten CSV extracts and 33 figures with accessible alternatives and breakdowns.

## 1.4 Critical Unresolved Issues

**4 of 4 requested document delivery units** are affected by open publication work. The five items below overlap in the units they affect. See §5.2 for the release decisions.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| Four-unit Git packaging and validation (4 units) | The current branch fails the per-commit manifest and exact history checks. | Release maintainer | Before merge |
| Inquiry diagram notation (1 unit) | The delivered flowchart needs approval as an equivalent or replacement with the specified sequence notation. | Architecture editor | Before publication approval |
| Reproducible PDF publication (4 units) | A stock reprint is not a drop-in replacement for the committed PDFs. | Publishing engineer | Before regenerating release PDFs |
| Table navigation in Chrome's PDF viewer (1 unit) | Valid table tags do not yield semantic cell and header traversal in the tested reader. | Accessibility QA | Before reader support sign-off |
| Variable raster output (2 units) | Two charts render successfully with differing pixels; review legibility before replacing approved images. | Publishing engineer | At the next render review |

## 1.5 Access Issues

No access issues identified. The checkout and documentation build inputs were readable; validation required no service credentials.

## 1.6 Recommended Next Steps

1. [High] Decide whether to accept the current history by exception or prepare a separate four-commit release candidate without rewriting the published branch.
2. [Medium] Confirm the inquiry diagram notation and approve a repeatable release-print procedure.
3. [Medium] Verify semantic table navigation with an approved PDF reader and screen reader, then run the publication checks and record sign-off.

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
| Release scope audit | 7 | Verify the final path inventory, attribution and branch-level change set; reconcile publication requirements (AAP §§0.8, 0.9.5). |
| **Total** | **196** | |

Estimates represent equivalent engineering effort, not elapsed time. Confidence is high on scope and medium on effort; the dedicated QA estimate is separate from drafting, asset assembly and print preparation.

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---:|---|
| **H1 — History disposition** (AAP §§0.8.1, 0.9.1). Release maintainer: obtain a written exception or build a separate authorized candidate from `d58afb120`. Verify the four subjects, both message sections, the exact add/delete lists and the approved final tree. Do not rewrite the existing branch. | 6 | High |
| **M1 — Inquiry diagram decision** (AAP §§0.4.2, 0.5.1). Architecture editor: approve the styled flow as equivalent or publish a legible sequence diagram. Verify the served request stays separate from the replay and regenerate the affected chart and PDF if needed. | 4 | Medium |
| **M2 — Repeatable release printing** (AAP §0.9.2). Publishing engineer: preserve the document-specific finishing procedure in the approved build environment. Recreate the PDFs, then check layout, tags, heading landings, complete selectable text and cleared metadata against the release artifacts. | 12 | Medium |
| **M3 — Supported reader check** (publication). Accessibility QA: exercise document 4 pp. 2 and 11 with a supported PDF reader and an actual screen reader. Verify table entry, cell traversal and announced headers; publish the supported reader or provide the equivalent Markdown route. | 4 | Medium |
| **M4 — Publication sign-off** (AAP §§0.9.3–0.9.5). QA and release owner: run the document and set checks appropriate to the approved candidate, declare any failed or unavailable checks explicitly, and record the release decision and evidence exceptions. | 4 | Medium |
| **L1 — Raster variation review** (publication). Publishing engineer: compare the system-context and IFCAP waves 1–3 rerenders with the approved PNGs and confirm labels and layout remain legible before replacing either. | 2 | Low |
| **Total** | **32** | |

H1 sets the candidate and validation contract. Complete M1 and M2 before signing off any regenerated PDF, and M3 before claiming supported assistive-reader behavior. The M2 estimate is most sensitive to the availability of an approved print profile and may vary by about four hours.

# 3. Test Results

The release suite checks documentation artifacts, not application code. Counts below are executed checks; no code-coverage measurement applies.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---:|---:|---:|---|---|
| Markdown structure, clean text and figure links | Python / Pandoc HTML | 12 | 12 | 0 | All four documents, three checks each | Headings and appendices are in order, the text stays within the agreed limits, and the figure captions and links resolve. |
| Extract contracts | Python `csv` | 10 | 10 | 0 | All ten CSVs | Each extract parses with its expected row count, consistent columns and UTF-8/LF encoding. |
| Evidence and trace joins | Python | 10 | 10 | 0 | Selected source-to-extract checks | Rule and finding splits, corpus entries, future-rule traces, ranked populations and dependency counts match their sources. |
| Figure renders | Mermaid CLI / Vega-Lite | 33 | 33 | 0 | All 28 Mermaid and five Vega-Lite sources | Every named chart can be rendered with the pinned toolchain. |
| PDF build, structure and page checks | Pandoc / Chrome / Poppler | 12 | 12 | 0 | All four proofs and committed exports | The proof builds run, and the released PDFs pass structure, font, raster density and page checks. |
| Ordered PDF read-back | Poppler / Python | 8 | 8 | 0 | Default and raw extraction for each PDF | All 753, 1,098, 860 and 2,606 normalized text blocks appear in source order in both modes. |
| Release path and history | Git | 6 | 1 | 5 | One path-union check, four commit-slot checks, one history check | The clean tree has the exact replacement paths, but no prescribed four-commit sequence. |

**Not Covered**

- Semantic table traversal and spoken header announcements with an actual screen reader and an approved alternate PDF reader. Verify the two target tables before making an accessibility support claim.
- A portable, end-to-end release reprint without the document-specific finishing procedure. Before regenerating artifacts, check the controlled recipe against the shipped layout and tagged text.
- Application behavior, vulnerability reproduction, other facility versions, write transactions and migrated interfaces are outside this documentation suite. Recorded inquiry results are cited evidence, not tests rerun here.

# 4. Runtime Validation & UI Verification

- ✅ **Operational — Markdown navigation.** Desktop and narrow layouts supported section-anchor navigation and figure reading. Standalone charts could be enlarged by keyboard and zoom controls or pinch/pan; Back returned to the source context.
- ✅ **Operational — Data extracts.** CSV links opened or downloaded the business-rule, parity, trace and planning data. The released extracts parse without an application or a database.
- ✅ **Operational — Published print.** All 114 Letter pages (18, 28, 19 and 49) were rasterized and checked for blank pages and margin ink. The exports carry embedded fonts at the required settings, raster images at 192 ppi or above, and caption-matching alternatives. Visual checks exercised dense tables, figure placement and the milestone pairs at shared steps.
- ⚠ **Partial — PDF navigation and selection.** Native Chrome and PDF.js exercised bookmarks, internal links, Find and copy. The destinations point to the intended headings; PDF.js can scroll past a valid destination after focus changes, and native Chrome may reposition after keyboard activation.
- ⚠ **Partial — Assistive exposure.** PDF structure and scoped accessibility-tree checks confirm headings, figure alternatives and semantic table tags. Chrome 159's native viewer flattens the requirements and lifecycle tables in `blueprint2/understand/4-requirements-and-acceptance.pdf` (pp. 2 and 11); speaking and traversing those cells in an alternate reader was not exercised.
- ⚠ **Not exercised — Application runtime (outside scope).** No service startup, authentication, VEHU session, recorded-case replay, external interface exchange, facility switch or data migration was run. The release consists of static files.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable | AAP scope | Status | Evidence and quality benchmark |
|---|---|---|---|
| Document set and writing contract | §§0.1, 0.2, 0.3.1, 0.4.5, 0.7 | ✅ Pass — Completed | All four follow the fixed openings, evidence limits and section order. Body counts are 5,583 / 7,765 / 6,005 / 9,996, within their respective ceilings. No table exceeds 50 data rows; the clean-text scans show only permitted terms and shares. |
| Business rules and security | §0.4.1 | ✅ Pass — Completed | `blueprint2/understand/2-business-rules-and-security.md`: 52 catalogued rules, 12 future rules, 13 findings, distinct static census and attributed stakeholder context. |
| Architecture and integration design | §0.4.2 | ✅ Pass — Completed | `blueprint2/understand/3-target-design.md`: role and authority separation, facility onboarding, target components, design-only adapters, interface ownership and evidence limits. Diagram notation is assessed below. |
| Requirements, parity, trace and acceptance | §0.4.3 | ✅ Pass — Completed | `blueprint2/understand/4-requirements-and-acceptance.md`: 36 requirements, 65 parity rows, 51 acceptance criteria and all 14 future-rule requirements linked to their acceptance tests. |
| Scope, dependency data and planning | §§0.3.3, 0.4.4 | ✅ Pass — Completed | `blueprint2/understand/5-implementation-plan.md`: ranked and unranked sets reconcile, IFCAP has relative sizing, and dependencies inform coexistence without changing rank. |
| Gates, migration and risks | §§0.3.2, 0.4.4 | ✅ Pass — Completed | The plan distinguishes source disposition, facility consent, interface switches and writer authority; it gives ordered rollback, per-case write comparison, 12 programme and eight IFCAP milestones, and a 25-entry risk register. |
| Visual and extract formats | §§0.4.6, 0.5.1, 0.7 | ⚠ Partial — Partially Completed | All assets and ten extract contracts are present; the inquiry replay figure uses a different notation from the specified lifeline sequence. |
| Publication-grade PDF exports | §§0.6, 0.9.2 | ⚠ Partial — Partially Completed | Title-only Info, language, outline, alt text, internal destinations and read-back pass on published files. The stock wrapper does not reproduce their release layout and tag finishing. |
| Final path scope | §§0.5, 0.8 | ✅ Pass — Completed | `d58afb120..1ab0bd4aa` adds 84 and deletes the exact 26 predecessors under `blueprint2/understand/`. No application code, build configuration or other repository paths changed. |
| Prescribed four-commit packaging | §§0.8.1, 0.9.1 | ❌ Fail — Not Started | No compliant four-slot candidate exists; the published branch retains separate asset, content and deletion commits. |
| Validation cadence and release disposition | §§0.9.3–0.9.5, 0.11 | ⚠ Partial — Partially Completed | Final artifact checks pass; the per-commit validation contract and exact history do not. The owner must accept an exception or approve a conforming candidate and its release checks. |

## 5.2 AAP & Rule Divergences and Gaps

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| §0.8.1 / V1: each replacement's assets and predecessor deletions in one manifest-exact commit | Correct whole-range paths, but `e3983fd2e` contains only the first two CSVs and `bba78ec56` removes a predecessor PDF separately. | Individual asset, writing and deletion changes were published independently. They were retained rather than rewriting shared history. | The package cannot pass the per-commit path check or be reviewed as four atomic replacements. | H1 — approve a scope-limited exception or create and verify a separate candidate. |
| §0.8.1 / V9: exactly four subjects in order, with `Sections:` and `Removed:` bodies | `d58afb120..1ab0bd4aa` has 65 commits. `4240877f9` lacks the prescribed subject and replacement body. | The existing granular history was preserved; §0.9.4 directs disclosure rather than an extra corrective commit. | A compliant subject list and removal audit cannot be obtained from this history. | H1 — verify the message schema and order on a separate authorized candidate, or record the exception. |
| §§0.9.1–0.9.3: validate each staged complete unit, use the prescribed manifest and set gates | The full artifact set can be checked now; its actual commit slots cannot establish the required staged-unit sequence. Equivalent read-only path, repetition and fact checks cover the current set. | Independent file commits preceded final assembly. The installed wrapper bundle did not include the suggested manifest, repeat and fact helper entry points. | Passing checks on the final tree do not establish the requested pre-commit controls. | H1/M4 — check staged manifests before each candidate commit and document exactly which gates ran. |
| §§0.4.2, 0.5.1: show the ported request and replay as a sequence | `blueprint2/understand/charts/3-ported-request-parity.mmd:1` uses a styled flowchart with the served request and recorded replay in separate groups. | The pinned sequence grammar did not give the required side-specific styling and readable white action boxes with the standard theme (`01cc3e557`). | The architecture distinction remains visible, but lifelines and message order are not expressed in the prescribed notation. | M1 — approve the equivalent diagram or render a legible sequence. |
| §0.9.2: build the tagged release from final Markdown through the prescribed print and scrub steps | The four committed PDFs use the same core stages plus document-specific print rules and tag, destination and selectable-text finishing. See `blueprint2/understand/4-requirements-and-acceptance.pdf` and `1ab0bd4aa`. | Stock reprints differ in pagination and emit inline structure diagnostics. The published layout and read-back require steps beyond the stock wrapper. | An ordinary proof build is not an approved release reprint. | M2 — version and verify the finishing procedure in the approved publishing environment. |
| §0.9.2: tagged tables usable for accessible reading | The PDF tags are present; native Chrome does not expose the document 4 tables on pp. 2 and 11 as navigable cells with header context. | The viewer's accessibility projection flattens valid PDF table structures. Reader implementation changes are outside §0.8.2. | The tested viewer does not support equivalent table navigation. | M3 — verify a supported reader and provide reader guidance or the Markdown alternative. |
| §0.9.2: reliable heading navigation | Named destinations and bookmarks resolve to the headings; PDF.js can overscroll after a valid jump and native Chrome can reposition on keyboard activation. See `blueprint2/understand/5-implementation-plan.pdf`. | Viewer focus handling occurs after destination resolution. Viewer code is outside §0.8.2. | Heading landings are less predictable in those modes despite correct destinations. | Accepted viewer caveat; include it in M3 reader guidance. No PDF destination change is indicated. |
| Fixed FBR-06 text versus the ban on referring to the request's appendix | **Sanctioned:** the rule uses “the five-group taxonomy from VA supply chain stakeholder input” at `blueprint2/understand/2-business-rules-and-security.md:157`. | AAP §0.1.2 explicitly replaces only that parenthesis to satisfy the customer-facing rule. | Attribution changes; the one-pilot-per-type obligation does not. | None. Preserve the approved wording. |
| Stakeholder scope statement versus the rule limiting percentages to the ranking table | **Sanctioned:** the module count and qualitative scope remain in the evidence appendix, without a percentage (`blueprint2/understand/2-business-rules-and-security.md`, Assumptions and open questions). | AAP §§0.1.2 and 0.4.1 explicitly omit the supplied share. | The document does not elevate an unverified proportion into an inventory fact. | None. Keep the scope statement attributed and unverified. |

**Atomic replacement.** The requested manifest is a commit-level contract, not just an inventory of the final checkout. The first CSV commit `e3983fd2e` and the standalone deletion `bba78ec56` demonstrate why the current range cannot satisfy that contract. The final file set is usable and does not need additional deletions. If the owner requires atomic replacements, prepare a separate candidate and compare its four path lists and resulting tree before approval.

**History format.** The required subjects and message bodies make it possible to see exactly which sections and predecessor files move together. The current sequence begins with the CSV-only subject and includes `4240877f9` rather than the required Business rules and security subject and body. An extra commit cannot alter the sequence. The release owner must explicitly accept the current history or authorize the separate candidate in H1.

**Gate timing.** On a strict candidate, compare the staged path list with the selected chart and PDF variants before running V2–V7 and V10. Run V1 and V9 after the four units are committed. A clean diff and passing artifact checks on `1ab0bd4aa` prove present-day scope and output integrity; they are not a substitute for checks attached to the four required commit boundaries. Record any exception alongside the release decision.

**Diagram notation.** The figure at `blueprint2/understand/3-target-design.md:213` represents the M option contract, Rust request and independent recorded replay. The separate groups make responsibilities legible, but they do not provide the lifelines requested by §0.4.2. If lifelines are material to architecture review, use an approved sequence theme and compare the caption, breakdown and tagged PDF to the new render. Otherwise record approval of the flowchart without changing the behavior it depicts.

**Print portability.** The versioned Markdown and chart sources are sufficient for a stock proof; they are not sufficient for an equivalent release PDF with just that command. The published exports use print layout, role mapping and text grouping suited to dense tables. Preserve the finishing procedure in the controlled publishing environment, then verify tag structure, exact caption alternatives, page bounds and ordered text on the resulting release PDFs. Retain the committed PDFs until those checks pass.

**Assistive-reader support.** The document 4 requirements and lifecycle tables have semantic tags, but the tested Chrome viewer does not expose the cell and header relationships to assistive navigation. Testing another approved reader with a screen reader is necessary before giving reader-specific support guidance. Verify both tables by entering the grid, changing columns and listening for the associated headers. Point users to the equivalent Markdown tables where the reader cannot expose them.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| Merge policy rejects the granular branch history | Operational | High | High | Resolve H1 before setting a publication date; retain the existing branch and verify the exact candidate tree separately. | Open |
| A future reprint changes reading order, tag exposure or layout | Technical | High | High | Preserve the approved finishing procedure and keep the committed PDFs as the publication reference until M2 passes. | Open |
| A reader projects structured tables as unstructured text | Integration | Medium | High in tested Chrome viewer | Run M3 and give reviewers an equivalent Markdown path. Do not promise universal PDF reader behavior. | Open |
| A render change moves or obscures labels while still exiting successfully | Technical | Medium | Medium | Compare the two variable rasters and inspect chart/label fit before replacing them. | Open |
| Static security findings are treated as deployment assurance | Security | High | Medium | Limit interpretation to the reviewed paths and static census. Require separate deployment-control evidence for the eventual migration. | Bounded by scope |
| A project handoff treats one recorded inquiry as IFCAP acceptance or assumes interfaces and writer authority can switch together | Integration | High | Medium | Keep M-01, M-03, facility authorization and the residual-write check distinct; require signed evidence for each applicable decision. | Bounded by scope |
| A future change exceeds the implementation-plan body ceiling | Operational | Low | Medium | Recount after editing, trim explanatory prose before removing required figure breakdowns or acceptance evidence. | Monitor |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (196h)" : 196
    "Remaining Work (32h)" : 32
```

| Remaining work by priority | Hours |
|---|---:|
| High | 6 |
| Medium | 24 |
| Low | 2 |

# 8. Summary & Recommendations

The documentation delivery is **86.0% complete**. It is ready for technical review: the documents describe the whole-export target, trace the requirements to decisions and acceptance evidence, and set out how facilities can move without treating M coexistence as permanent. The checked Markdown, CSVs and issued PDFs can be reviewed directly; there is no application to deploy as part of this release.

Do not mark the package compliant with the original Git contract until the owner approves a history exception or a separate candidate passes the four manifests and the ordered subject check. Before distributing regenerated outputs, confirm the inquiry figure notation, establish an equivalent print procedure, and verify the supported reader. Publication success means exact scoped paths, complete caption and text read-back, a documented reader choice, and an explicit release decision on any exception.

Keep approval of the documents separate from approval of the migration. All 213 in-scope recorded read-only cases matched on one pinned image, but `blueprint2/understand/4-requirements-and-acceptance.md:272` records that the inquiry is not accepted. The missing material for OPTION 10270 and the PRCM options, the conditional purchasing-rule changes, and the first write-path proof are decisions for the programme. They are not prerequisites for releasing documentation that accurately describes them.

# 9. Development Guide

**System prerequisites**

- Use Bash on Linux with Git, Node.js, Python 3, Chrome and Liberation Sans. The versioned render and print dependencies are listed in Appendix D. Provision the approved documentation bundle outside the checkout and use its wrappers rather than host Pandoc or Poppler.
- The checkout needs no dependency installation, virtual environment, application startup, service credentials or data preparation. Do not run Cargo, the bridge, recording scripts, Docker, VEHU or source measurement for this release.

**Environment setup**

- Set `DOC_TOOL_ROOT` to the provisioned read-only documentation bundle, and `DOC_BUILD_ROOT` to a writable directory assigned to you. Use a short parent path: the full `TMPDIR` must be at most 66 bytes. Use a different private output directory for each concurrent build and run the Chrome-backed steps serially within that directory.
- From the repository root, run the following in one Bash session. The example renders one chart of each format, creates a document 4 proof, and checks the **committed** PDF against HTML from the current Markdown.

```bash
set -euo pipefail
: "${DOC_TOOL_ROOT:?Set DOC_TOOL_ROOT to the installed documentation bundle}"
: "${DOC_BUILD_ROOT:?Set DOC_BUILD_ROOT to an owned writable directory}"
umask 077
D="$PWD/blueprint2/understand"
W="$(mktemp -d "$DOC_BUILD_ROOT/vista.XXXXXX")"
export TMPDIR="$DOC_BUILD_ROOT/t" XDG_CONFIG_HOME="$W/config" XDG_CACHE_HOME="$W/cache"
mkdir -p "$TMPDIR" "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME" "$W/proof"
(( ${#TMPDIR} <= 66 )) || { printf '%s\n' 'Choose a shorter private DOC_BUILD_ROOT.' >&2; exit 2; }

node --version
python3 --version
google-chrome --version
"$DOC_TOOL_ROOT/bin/poppler" pdfinfo -v

base=4-requirements-and-acceptance
timeout 90 "$DOC_TOOL_ROOT/bin/mermaid-render" \
  "$D/charts/5-ifcap-size-classes.mmd" "$W/5-ifcap-size-classes.png"
timeout 90 "$DOC_TOOL_ROOT/bin/vl-render" \
  "$D/charts/5-milestones.vl.json" "$W/5-milestones.svg"
timeout 120 "$DOC_TOOL_ROOT/bin/build-pdf" \
  "$D/$base.md" "$W/proof/$base.pdf" "$W/proof"
python3 -B "$DOC_TOOL_ROOT/scripts/pdfcheck.py" \
  "$D/$base.pdf" "$W/proof/print.html"
"$DOC_TOOL_ROOT/bin/poppler" pdftotext "$D/$base.pdf" "$W/proof/readback.txt"
"$DOC_TOOL_ROOT/bin/poppler" pdftoppm -r 60 -png "$D/$base.pdf" "$W/proof/page"

git diff --check d58afb120 HEAD
git status --porcelain
git rev-list --count d58afb120..HEAD
```

**Verification and example usage**

- Expect a PNG and an SVG in `W`. The document 4 PDF check prints 19 Letter pages, title-only Info, no metadata stream, tagged en-US, seven outline items, four exact alternatives and one internal destination. The diff and working-tree checks print nothing on the clean assessed branch; the count prints `65`.
- Open the committed PDF at *Functional parity matrix*. Use the bookmark and body link to reach the same heading, then inspect the comparable Markdown section and its Data files extract. The parity matrix distinguishes in-scope comparison, boundary and recovery cases. The acceptance section records the separate reviewer decision.
- For a full package check, apply the same wrappers to the other document stems and chart sources. For each PDF inspect structure, fonts, image density, extracted text in both modes and page images. Compare the applicable add/delete list before staging an authorized candidate. Validate the scoped Git range only after the four ordered commits are in place.

**Troubleshooting**

- **Chrome rejects `TMPDIR`:** use a shorter owned directory and rerun; do not redirect multiple builds into a shared profile.
- **The stock proof has different pagination or inline-role diagnostics:** validate the committed export separately, as shown. Use the approved release procedure for a replacement rather than treating the stock proof as the released artifact.
- **An extract link becomes plain text in PDF:** use the Markdown Data files link. Local CSV links are intentionally not active in PDF; internal heading links remain active.
- **The exact-history check does not match:** follow H1. An additional commit cannot turn this branch into the prescribed four-commit sequence.

# 10. Appendices

**A. Command Reference**

| Operation | Command or wrapper |
|---|---|
| Text and structure review | `pdfinfo -struct`, `pdftotext`, `pdftotext -raw` through the bundle's `poppler` wrapper |
| Font and image inventory | `pdffonts` and `pdfimages -list` through the same wrapper |
| Inspect actual changed paths | `git diff --no-renames --name-status d58afb120 HEAD` |
| Inspect commit subjects | `git log --reverse --format=%s d58afb120..HEAD` |

**C. Key File Locations**

| Path | Purpose |
|---|---|
| `blueprint2/understand/` | Four final Markdown/PDF pairs and their scoped assets |
| `blueprint2/understand/data/` | CSV extracts for the rules, findings, acceptance, ranking, backlog and dependency tables |
| `blueprint2/understand/charts/` | Editable figure sources and committed PNG/SVG outputs |
| `blueprint/understand/data/` | Committed export, package, interface and reference evidence |
| `blueprint/tools/plan/` | Existing IFCAP scope, tier and work-package inputs; use the committed CSVs |
| `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/` | Existing corpus manifest and recorded verification inputs |
| `Packages/` | Unchanged VistA M routine and FileMan global export sources |

**D. Technology Versions**

| Component | Verified environment |
|---|---|
| Node.js / npm | 22.24.0 / 11.21.3 |
| Python | 3.13.18 |
| Mermaid CLI / Mermaid / Puppeteer | 12.2.0 / 12.4.1 / 25.19.0 |
| vl-convert-python / Vega-Lite | 1.9.0.post1 / 5.21 |
| Pandoc / Poppler | 3.14 / 24.02.0 |
| Chrome | 159.0.8154.58 |

**E. Environment Variable Reference**

| Setting | Purpose |
|---|---|
| `DOC_TOOL_ROOT` | Read-only directory containing the pinned wrappers and validation scripts |
| `DOC_BUILD_ROOT` | Owned writable parent directory for release proofs |
| `TMPDIR`, `XDG_CONFIG_HOME`, `XDG_CACHE_HOME` | Private temporary and browser state directories; no service credentials required |

**G. Glossary**

| Term | Meaning |
|---|---|
| IFCAP / GIP | Integrated Funds Distribution, Control Point Activity, Accounting and Procurement; its Generic Inventory Package is included in the sample. |
| Thin slice | The recorded read-only purchase-order inquiry, OPTION 1901, not an IFCAP-wide or multi-facility baseline. |
| Coexistence | Proposed per-facility routing that lets accepted Rust paths and residual M paths serve side by side while authority moves separately. |
| Static reference | A distinct recorded routine-to-routine reference; not a runtime call count. |
| Set-aside | Named reviewer disposition for a missing source; closes only the recording prerequisite, keeps the path in residual M scope and does not confer acceptance. |
