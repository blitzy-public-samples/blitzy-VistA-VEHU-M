# 1. Executive Summary

## 1.1 Project Overview

The VistA Implementation plan now compares two approaches to the same MUMPS-to-Rust modernization: an AI-enabled systems integrator and delivery with Blitzy. Both roadmaps end at code acceptance, not facility rollout, production data movement or M retirement. The plan gives customer and engineering reviewers a common basis for comparing effort, dependencies and acceptance, and defines the first IFCAP project at the purchasing family's Tier 1 disposition gate. The deliverables are standalone Markdown and a tagged PDF; no VistA software or production configuration changed.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 83.2% Complete
    "Completed Work (218h)" : 218
    "Remaining Work (44h)" : 44
```

| Metric | Value |
|---|---:|
| Total Hours | 262 h |
| Completed Hours (Baseline: Human with agentic-assist) | 218 h |
| Remaining Hours | 44 h |

218 hours completed out of 262 total (218 + 44) = **83.2% complete**. These estimates cover the document update and customer publication, not the modernization person-hours modeled inside the plan.

## 1.3 Key Accomplishments

- [x] Compared the same VistA inventory and acceptance requirements from notice to proceed through code modernization (M-13).
- [x] Defined the first purchasing project at IM-04, with 14 option dispositions and a separate path when delivery-order source cannot be supplied.
- [x] Distinguished the recorded inquiry evidence from customer acceptance and captured production authorization as risk R-22, not scheduled activity.
- [x] Delivered self-contained figures and a tagged print edition with readable charts, captions and navigation.

## 1.4 Critical Unresolved Issues

**3 of 5 requested deliverables have open release or acceptance conditions.** Each row covers one deliverable; see §5.2 for individual gaps.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| Roadmap comparison and first-project scope (R1; T1–T4) | IM-06 timing needs reconciliation; schedule assumptions, extrapolation and sign-off wording need confirmation before circulation | Schedule owner, customer planning lead and acceptance owner | Before release decision |
| Standalone figures (R3; T5, T7) | Published figures render; repeat conversion and compatibility on the final editor preview still need qualification | Publishing and documentation QA | Before release build and viewer qualification |
| Paired publication (R5; T5–T6) | Release needs a reproducible checked pair and a clean single-commit publication against the original base | Publishing and repository maintainer | After source sign-off |

## 1.5 Access Issues

No access issues identified. The committed files and documentation checks require no service credentials; customer inputs to the scenarios are planning decisions, not checkout permissions.

## 1.6 Recommended Next Steps

1. [High] Reconcile the IM-06 predecessor and duration, then replay the capacity model and floors.
2. [High] Confirm customer inputs and approve or qualify the duration and confidence claims.
3. [High] Rebuild and validate the release pair from the reviewed Markdown.
4. [High] Publish the approved pair as a clean single change without rewriting shared history.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---:|---|
| Source inventory and Evidence appendix | 38 | A04/A09: inventory reconciliation, recorded-case boundaries, risk counts and source attribution. |
| Dependency and capacity model | 44 | A05/A06/A08: dependency chain, shared resources, competing variants, base results and milestone floors. |
| Effort and activity sizing | 24 | A07/A09: owned package sizing, overlap and delivered-option credits, fixed review and machine-hour separation. |
| Roadmaps and Comparison | 32 | A05–A07: parallel scenario narratives, timings, paired grids, cumulative effort and meaningful constraints. |
| First-project specification | 16 | A10: option inventory, scoped work packages, conditional decisions, acceptance and calibration. |
| Retained document and structure | 12 | A02/A03/A14: editorial and structural alignment within the two-path scope. |
| Figures and print edition | 31 | A11/A12: embedded images, standalone chart tables, print counterparts, links, structure and alt text. |
| Verification and publication | 21 | A01/A13: source, browser, PDF, fairness and Git checks, and paired draft publication. |
| **Total** | **218** | Engineering-equivalent effort delivered. |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---:|---|
| T1 · Final model replay, IM-06 reconciliation and milestone floors (A05/A06/A08) | 14 | High |
| T2 · Customer validation of schedule inputs and extrapolation grade (A13; release) | 8 | High |
| T4 · First-project process wording and exclusions (A10) | 4 | High |
| T5 · Repeat conversion and hash-bound Markdown/PDF verification (A11/A12) | 10 | High |
| T6 · Approved single-commit publication and history hygiene (A01; release) | 2 | High |
| T3 · Full source recomputation and mapping sample (A09) | 4 | Medium |
| T7 · Final editor-preview qualification (A13; release) | 2 | Low |
| **Total** | **44** | **38 high, 4 medium, 2 low** |

## 2.3 Human Task List

| Task | Owner | Instructions and close criteria | Estimate confidence |
|---|---|---|---|
| T1 | Schedule lead | Replay both integrator variants and the assisted model at low, base and high inputs. Reconcile the last controlling IM-06 predecessor and bracket in both catalogs. Verify each floor independently, the shared-resource bookings, interface proof tails and the project handoff. | Medium: model input recovery |
| T2 | Customer planning lead | Confirm the reviewer and security roles, source disposition, recording environment, rank order, capacity and unsized closure windows with their owners. Sign off on the durations and decide whether to retain or qualify the Medium extrapolation grade. Keep the draft marking until the release decision. | Medium: customer coordination; excludes waiting time |
| T4 | Acceptance owner | Separate permission to run recorder checks from what evidence may count. Refer to the full unscheduled scope, including production authorization. Keep changes budget-neutral. | High |
| T5 | Publishing lead | Restore the conversion and print inputs, verify a second conversion changes no bytes, regenerate both artifacts from one approved source and verify the pair with SHA-256. Recheck source figures, the two density axes, all alt text, internal links, margins, type, tags and metadata. | Medium: source and build input recovery |
| T6 | Repository maintainer | Use an approved squash merge or clean publishing branch at the original base. Verify only the two plan paths, exact subject with no body and no host-local PDF links in outgoing history. Do not rewrite a shared branch without approval. | High after merge approval |
| T3 | Data QA | Recompute the full headline set and the package-to-wave sample from the committed sources. Compare the result with both artifacts, retaining the distinction between unknown and zero. | High |
| T7 | Documentation QA | Open only the final Markdown in the supported VS Code preview. Verify embedded images and figure types; if unsupported, specify the HTML or PDF alternative. | High once a supported viewer is available |

Start T1, T3 and T4 in parallel. T2 uses the reconciled results; T5 runs on approved source, then T6 publishes. T7 can run alongside publication review.

# 3. Test Results

Counts are executed check groups, not individual files, rows or recorded VistA cases. The two preview gates overlap by design. Source-code coverage does not apply to this publication.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---:|---:|---:|---|---|
| Implementation plan preview | Pandoc GFM static gate | 1 | 1 | 0 | Document 5, including image references and links | The standalone Markdown parses and passes local preview checks. |
| Planning package preview | Pandoc, Mermaid and CSV static gate | 1 | 1 | 0 | Four documents, five retained SVG/spec pairs, ten input CSVs | The scoped change leaves the planning package and input checks intact. |
| Structure and limits | Python assertions | 1 | 1 | 0 | Headings, markings, size and length | The document has 14 sections, 6,000 of 6,000 scenario words, 8,610 of 10,110 retained words and no table above 50 rows. |
| Figure payloads and PDF structure | Pillow, Poppler, pikepdf | 2 | 2 | 0 | All embedded PNGs and PDF pages; captions, dimensions, tags, metadata and fonts | Embedded figures match their printed pixels and the tagged Letter PDF keeps its figure alternatives and scenario notices. |
| Source and effort reconciliation | CSV/TSV and Python assertions | 2 | 2 | 0 | Census, tiers, purchasing option scope, corpus classes, overlap and sized totals | Selected source figures and published effort arithmetic agree without counting machine time as person-hours. |
| Milestone elapsed-span consistency | Python source cross-check | 1 | 0 | 1 | Both IM-05/IM-06 table pairs | A later controlling predecessor or a different duration is needed to reconcile the displayed IM-06 bracket. |

**Not Covered**

- Full final-source reproduction of the headline joins, package-to-wave sample, variant and sensitivity model, resource bookings and each independent floor (T1, T3). Published totals and ranges are not a substitute for this replay.
- Repeat-conversion byte identity and a complete final rebuild from model and chart inputs with paired hashes (T5). PNG pixel parity and PDF structure do not establish those properties.
- Executable VistA behavior, new ports, write-path and interface parity, rollout and production authorization were not tested. The plan relies on existing evidence for one read-only inquiry; it does not validate those future capabilities.

# 4. Runtime Validation & UI Verification

- ✅ Operational — The isolated Chrome preview decoded all 13 inline images with matching rendered captions and no console or resource errors; offline loading and white figure backgrounds were also exercised.
- ✅ Operational — At 1,440 and 390 CSS pixels all 37 nonempty bars stayed on one line. Wide tables could be panned without moving the page horizontally; desktop light and dark presentation and non-color equivalents were exercised.
- ✅ Operational — All 11 in-page link occurrences resolved. Keyboard activation reached the Evidence appendix and baseline roadmap headings; Back restored scroll, but not focus. Repository source links and public benchmark destinations were exercised in the linked preview, not in the isolated final replay.
- ✅ Operational — The comparative journey showed conditional M-13 finishes of Quarter 42 without Blitzy and Quarter 41 with it; gate labels, text state breakdowns and trace-only milestones distinguish timing from displayed chart placement.
- ✅ Operational — The first-project journey distinguished security and source gates, the independent NOT RUN disposition and the Month 4 IM-04 handoff. This was a reader journey, not execution of the ports or approvals.
- ✅ Operational — The print edition has 73 selectable Letter pages, 21 captioned images at no less than 197 ppi, seven embedded fonts, an outline and English-language tags. Printed readability, margins, annotation destinations and the distinction between the two small effort segments were checked.
- ⚠ Partial — VS Code decoded embedded images on an earlier revision; the final revision, other editor previews and assistive-technology behavior were not exercised. Compatibility is not universal.
- ⚠ Not exercised — There is no application startup, authentication, endpoint or backend integration in this change. No VistA control, recording, live interface, migration or production workflow was executed.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

The A01–A14 identifiers trace the hours and tasks to the specification; **Partial** means that some acceptance evidence or work remains. References to **MD** below mean `blueprint2/understand/5-implementation-plan.md`.

| Deliverable / requirement | Quality benchmark | Status | Evidence |
|---|---|---|---|
| A01 · Two-path publication (§§0.7, 0.10, 0.12; V1/V9) | Clean path delta, exact subject, one commit | ⚠ Partially Completed | Git confirms the two paths and exact subject; history differs from the one-commit rule (D6–D7). |
| A02/A03 · Structure and English (§§0.1.2, 0.4.2, 0.9; V2–V4/V7) | Ordered sections; bounded length, language and scope | ✅ Completed | MD:3–1466; structural gate, fixed text and link checks. |
| A04 · Supporting edits and provenance (§§0.2–0.4) | Scope finding, explicit evidence limits, R-22 and five Evidence parts | ✅ Completed | MD:15–19,1456,1466–1606. The register has 26 risks; R-22 is Medium likelihood and High impact. |
| A05/A06 · Comparable scenarios and integrator choice (§§0.3, 0.5.1–0.5.2) | Same population and proof bar; equal starting credit; credible baseline variant | ⚠ Partially Completed | MD:604–747 compares against Variant B; milestone timing and final variant replay remain open (D1–D2). |
| A07 · Assisted effort and comparison (§§0.5.2, 0.6.2) | Explicit activity classes, common review and customer workload, separate machine time | ✅ Completed | MD:749–786,940–1176; the published sized-work comparison reconciles. |
| A08/A09 · Schedule model and source reconciliation (§§0.2, 0.6; V10/V12) | Leveled dependencies, gate floors and reproducible effort inputs | ⚠ Partially Completed | MD:630–639,1105–1129,1555–1565; printed arithmetic and source spot checks pass, with remaining model and full verification work (D1–D3). |
| A10 · First project (§0.5.3) | IM-04, all 14 options, conditional dispositions, named approvals and calibration | ⚠ Partially Completed | MD:1178–1304 and purchasing register; process and exclusion wording needs tightening (D8–D9). |
| A11 · Figure portability and conversion (§§0.4.3, 0.11.1–0.11.3; V5/V11) | Retain 15 figures, add six; render independently and convert idempotently | ⚠ Partially Completed | MD:29–38,667–683,1645–1657; figure artifacts verified, repeat-conversion proof open (D4). |
| A12 · Print publication (§§0.11.3–0.12, V5/V6) | Same source revision; tagged print, image and metadata contract | ⚠ Partially Completed | `blueprint2/understand/5-implementation-plan.pdf`; physical and visual checks pass, hash-bound rebuild replay remains open (D5). |
| A13 · Review and release checks (§§0.8, 0.9.2, 0.11.4, 0.12.3) | Comparable scenarios, supported readers and customer release decision | ⚠ Partially Completed | MD:606,743,1180; final Chrome verified. Human decisions and final editor qualification remain (D10–D12). |
| A14 · Delivery boundaries (§§0.10, 0.14–0.15) | Frozen companions and no software execution or separate user rule | ✅ Completed | Original-base diff and clean checkout. Layout examples do not extend the deliverable. |

## 5.2 AAP & Rule Divergences and Gaps

No separate user rules were specified. The table distinguishes unmet acceptance conditions from explicit scope and release decisions.

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| D1 · §§0.5.1, 0.6.1: milestone bracket is the elapsed duration from the last prerequisite | Both catalogs list IM-05 at Month 7 as the sole IM-06 predecessor, but IM-06 finishes Month 10 with a one-month bracket (MD:728–729,927–928). | The catalogs do not identify a later controlling event. The reason for the mismatch is not recorded. | The stated predecessor and elapsed span cannot both explain the finish. | T1: reconcile the exact controlling event and every dependent display. |
| D2 · §0.6.1/V12: one leveled model across variants and bounds, plus independent floors | Base results and a floor method are published (MD:610–641,747–786,1105–1129,1561); the final pair was not checked by a full model replay. | Publication checks compared the displayed outputs. A full replay also needs the private model inputs. | Capacity conflicts and sensitivity may be hidden by rounded periods. | T1: replay and audit the full model and floor logic. |
| D3 · V10/V12: compare the intended headline set and package sample to committed sources | The artifact has sourced values and arithmetic checks, but the final end-to-end source reconciliation is incomplete (MD:1551–1565; `blueprint/tools/plan/work.csv`). | Complete recomputation was not carried out on the final publication; final checking was static and selective. | Upstream mapping or aggregation errors could survive agreement between the two deliverables. | T3: rerun full headline and package-use checks on the release revision. |
| D4 · §0.11.2/V11: the second conversion must leave Markdown byte-identical | The final image payloads and chart tables pass validation; the second conversion was not exercised (MD:1645–1657). | The converter and source map are private working inputs, separate from the two tracked outputs and standard preview. | An apparently successful repeat could change assets or chart data. | T5: recover the conversion inputs and run the byte-identity check. |
| D5 · §§0.11.3–0.12.1/V5: verify the rebuilt PDF against the exact Markdown and source/spec pair, bound to both hashes | The pair in `03f692b9c` passes direct artifact checks. Full spec-to-print validation with a paired build record was not repeated. | The installed preview and print commands do not generate the chart source set, full print projection or paired publication attestation. | Rendered text and sampled figures can pass even when the full publishing workflow is not repeatable. | T5: rebuild privately from approved inputs and verify both hashes and full parity. |
| D6 · §0.12.1/V9: one commit from the original starting revision | `02d316607..03f692b9c` contains five two-path commits with the prescribed subject and no body. | Each paired update was committed separately. The latest commit is one change from its immediate parent, not from the original base. | The branch does not satisfy the history contract even though the final path delta does. | T6: use an owner-approved squash or clean release branch. |
| D7 · §§0.1.2, 0.9.2: public PDF must not carry execution-local references | The PDF at `001ffb1e0` contains host-local link actions in reachable history; the current PDF has none. | The print engine resolved repository-relative links as local file destinations in that historical object. | Distributing full history would expose machine-specific link data and unusable destinations. | T6: publish only clean artifacts/history and verify the outgoing range. |
| D8 · §0.5.3: reviewer decides whether checks may run where only static inspection counts | MD:1243 says “static-only recorder-script checks.” | The shorthand does not say whether “static-only” governs permission to run the check or the evidence used to decide. | An approval could conflate permission and acceptable evidence. | T4: state the decision and evidence limit separately. |
| D9 · §0.5.3: first project excludes everything outside the scheduled scope | MD:1207 refers to unscheduled work in general; the complete exclusion row is at MD:851. | The scope label uses a shorter category without pointing to the full exclusion row. | Production authorization is a risk, not a scheduled activity, and is not plainly excluded at the point of use. | T4: refer to the complete exclusion row explicitly. |
| D10 · §0.5.1: human validation before customer use | MD:606,743,1180 carries the required draft warning; durations and closure inputs remain illustrative. | Named owners must validate operating capacity, source availability and closure windows; the scenario is not measured delivery. | Customer use could turn contingent dates into commitments. | T2: confirm assumptions and authorize publication explicitly. |
| D11 · §0.6.2: release review of the Medium extrapolation exception | MD:621,624,767,770 retains Medium for count-based and extrapolated estimates while the comparative proxy is Low. | The specification requires this grade despite its own usual treatment of extrapolation; only the customer can validate the proxy for release. | A reader may mistake a qualified grade for evidence of measured savings across VistA. | T2: approve or qualify the grade and retain the evidence limit. |
| D12 · §0.11.4: standalone behavior, with prescribed embedded PNGs and constrained viewer compatibility | Final Chrome works; VS Code qualification is limited to an earlier revision (see §4). | The specification gives the PNG data-URI form precedence over a promise that every viewer renders it. | Some viewers may refuse embedded figures; this is not a broken link in the document. | T7: check the supported editor and offer the PDF fallback. |

**D1 — IM-06 elapsed duration.** Both milestone tables show IM-05 in Month 7 and IM-06 in Month 10. Each lists only IM-05 in the Waits on cell, yet the IM-06 bracket is one month. Even allowing for the month buckets, the published predecessor alone cannot support that bracket. The schedule owner should check whether a PRCM decision or a later family evidence event actually controls the close, then correct either the predecessor disclosure or the bracket in both roadmaps and recheck the dependent displays.

**D2 — Schedule and floor replay.** The Evidence appendix explains a valid way to derive milestone-specific customer floors, including a shared-resource lower-bound fallback. The final numbers and charts agree at their published precision, but that does not show the underlying booking order or tie the rejected variant and sensitivity inputs to the selected baseline. The schedule owner should run all required scenarios and restore the connection from each gate to its latest predecessor before asking the customer to validate the displayed finishes.

**D4 — Repeatable figure conversion.** The Markdown figure references, PNG payloads and print counterparts pass their output checks. Idempotence is a separate property: a converter must recognize already converted figures, refresh stale figures and leave a second pass byte-identical. Before rebuilding the release, recover or recreate the caption-to-source map and conversion inputs in private working space. Test a second pass against the same source and figure data, and do not add the working sources to the two-path publication.

**D5 — Final paired verification.** The current PDF and Markdown were updated together in `03f692b9c`. The final artifact checks support the layout and figure claims, but the standard preview gate cannot establish exact spec-to-print provenance. The publisher should regenerate the print projection from the approved Markdown and matching chart data, bind the outputs with their two digests, and then perform PDF-inclusive figure and print checks. Preserve the digests with the release evidence so that a later Markdown or PDF edit cannot accidentally inherit a pass.

**D6 — Publication history.** The single-commit requirement applies from `02d316607`, not from the immediate parent of the last paired update. Every change uses the requested subject and modifies only the authorized pair; neither fact changes the branch-level count of five. The specification calls for disclosing a post-commit V9 failure, not making another repair commit to suggest the count is corrected. Use the repository owner's approved squash path, or publish an equivalent clean commit without changing the existing shared branch.

**D7 — Historical PDF annotations.** The tracked PDF at the release tip contains no host-local annotations, but `001ffb1e0` remains reachable from the draft branch and its PDF still carries such destinations. This matters only if the branch history is distributed, not when a reader opens the current file. The repository owner should choose a customer-facing distribution that excludes the historical PDF object and verify the outgoing revisions rather than relying only on inspection of the tip.

**D10 — Human duration validation.** The conditional finishes depend on named reviewers, recording data, APCD supply or an authorized disposition, package ranking and the assumed windows for unsized proof and porting. The customer planning lead should obtain evidence-backed decisions for those inputs and confirm or revise the durations with the schedule owner. Keep the notices in place until authorized. Approval of this document is not acceptance of OPTION 1901, the first project, or any later production release.

**D11 — Extrapolation review.** The tier register shows a heavy Tier 3 mix in IFCAP. It does not establish that other packages are easier or that the same savings per net line carry over. The required Medium grade is therefore a presentation exception, not a verified delivery result. Customer and engineering reviewers should accept it only with the Low-confidence premise visible, or agree on a revised treatment before publication. First-project calibration informs read-path estimates; it cannot validate wider write, interface or package throughput.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| A rounded schedule hides a later dependency or overbooked reviewer | Technical | High | Medium | Independently replay prerequisites, resource bookings and floors before validating the dates (T1). | Open |
| IFCAP rates and savings do not transfer to the wider package population | Technical | High | High | Validate the proxy separately from the measured inventory and disclose bounds rather than treating the savings as delivery evidence (T2–T3). | Open |
| Missing APCD source, ranking or acceptor availability delays disposition and closure | Integration | High | Medium | Assign decision owners; agree source or authorized set-aside at the first-project gate, and require evidence to close deferred work at M-13 (T1–T2). | Open |
| Publishing a mixed Markdown/PDF revision or stale print chart | Operational | High | Medium | Rebuild from the approved source, check both digests and keep the word ceiling under review (T5). | Open |
| Sharing the draft history exposes host-local link targets | Security | Medium | Medium if history is shared | Distribute the clean pair or an approved clean commit; validate the outgoing range (T6). | Open for distribution |
| Readers treat illustrative dates or technical parity as a commitment or approval | Operational | High | Medium | Keep the release markings and approval conditions visible; obtain named customer sign-off (T2, T4). | Open |
| An editor blocks inline PNGs or makes dense tables difficult to navigate | Integration | Low | Medium | Qualify supported readers and offer tagged PDF and Chrome HTML alternatives (T7). | Bounded |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (218h)" : 218
    "Remaining Work (44h)" : 44
```

Remaining by priority: **38 h high**, **4 h medium**, **2 h low**.

# 8. Summary & Recommendations

At **83.2% complete**, the project delivers a usable internal review draft. The two roadmaps account for 206 packages and the same 39,621 routines and 4,192,997 lines of M. The comparison estimates 1,927,108 versus 1,447,696 person-hours for sized modernization work only, a modeled difference of 479,412. It excludes unsized work and keeps 24,758 assisted machine-hours separate. The wider elapsed schedule changes much less than the sized effort because ranked acceptance and final serial contract proof still control the finish.

The distinction between evidence and estimates is central to the release. The existing OPTION 1901 inquiry shows 213 matching in-scope cases, with five separate CR matches and five separate golden capture passes; 13 boundary cases are outside parity and customer acceptance remains open. The first project gives the customer a usable decision point on purchasing read paths. Its set-aside can close a disposition without counting as acceptance, and does not remove the port from the modernization end state. The outside-view publications provide context, not productivity or duration inputs.

The critical path to publication is to reconcile the milestone chain and source inputs, get the customer's duration and extrapolation decisions, then generate a matching print edition on the approved revision. Release criteria are reconciled milestone spans and floors, a complete source and figure check, a conversion repeat that changes no bytes, a readable tagged PDF bound to its Markdown, and one clean publication change from the original base.

Keep the pair internal until those conditions are met. The documentation can be evaluated now; it does not authorize a VistA cut-over, certify write-path or interface parity, or represent a production deployment.

# 9. Development Guide

**System prerequisites**

- Use Bash on a Linux x86-64 workstation with the read-only documentation toolkit and a current Chrome or Chromium. Versions exercised are listed in Appendix D. Budget at least 2 GiB of free RAM for rendering; run one renderer at a time.
- No runtime service, port, database, container or credential is required. Do not run the VistA corpus, Cargo tests or security scanners for this documentation release.

**Environment setup and dependencies**

- In the repository, set `DOC_TOOLKIT` to the provisioned document toolkit root and `DOC_SCRATCH` to a writable private directory. Use a fresh shell and keep all generated files there. The toolkit supplies Pandoc, the publication Mermaid CLI, Python packages and print wrappers; do not install into its shared directories.

```bash
cd "$(git rev-parse --show-toplevel)"
: "${DOC_TOOLKIT:?Set DOC_TOOLKIT to the installed document toolkit root}"
: "${DOC_SCRATCH:?Set DOC_SCRATCH to a writable private directory}"
umask 077
W=$(mktemp -d "$DOC_SCRATCH/impl-plan.XXXXXXXX")
mkdir "$W/tmp"
export TMPDIR="$W/tmp" CI=true PYTHONDONTWRITEBYTECODE=1
export PATH="$DOC_TOOLKIT/venv/bin:$DOC_TOOLKIT/node_modules/.bin:$DOC_TOOLKIT/pandoc-3.14/bin:$PATH"
MD=blueprint2/understand/5-implementation-plan.md
PDF=${MD%.md}.pdf
pandoc --version | head -1
mmdc --version
python3 --version
```

**Run the documentation gates**

- From the root in the same shell, run the focused gate for changes to document 5, then the whole package before handoff. Expect both commands to say `Static preview gate passed.` The second command also checks the frozen companions, charts and planning CSVs.

```bash
timeout 180 "$DOC_TOOLKIT/bin/preview-check" --document 5 --out "$W/per-change"
timeout 420 "$DOC_TOOLKIT/bin/preview-check" --out "$W/whole"
git diff --check origin/master...HEAD
```

**Example usage: read the standalone plan**

- Generate HTML from a copy of the Markdown alone. Open the printed filename in Chrome as a local file. Go to the Blitzy transformation roadmap, compare the two M-13 finishes, then follow the Evidence appendix link. Confirm figures load without companion assets and use table-local panning at phone width. Standalone mode is not meant to supply the linked CSV and Markdown files; inspect those in the checkout.

```bash
mkdir -p "$W/standalone"
cp "$MD" "$W/standalone/plan.md"
pandoc "$W/standalone/plan.md" -f gfm -t html5 -s --fail-if-warnings \
  --metadata 'pagetitle=Implementation plan' --metadata lang=en-US \
  -o "$W/standalone/plan.html"
printf 'Open in Chrome: %s\n' "$W/standalone/plan.html"
```

**Inspect the committed PDF**

- Expect portrait US Letter, tagged text, title `Implementation plan`, embedded fonts and both image-density columns above the 150 ppi minimum. Inspect the first, middle and last pages and any visually flagged page. The sample command renders the comparative chart page in the current edition. A checksum of the current pair identifies what you inspected; it is not proof that the PDF was built from that Markdown.

```bash
pdfinfo "$PDF"
pdftotext -layout "$PDF" "$W/plan.txt"
pdffonts "$PDF" > "$W/fonts.txt"
pdfimages -list "$PDF" > "$W/images.txt"
pdfinfo -struct "$PDF" > "$W/tags.txt"
pdftoppm -f 43 -l 43 -r 100 -png "$PDF" "$W/sample"
sha256sum "$MD" "$PDF" > "$W/artifacts.sha256"
sha256sum -c "$W/artifacts.sha256"
```

**Republish only after the release checks**

- T5 must supply the approved temporary print Markdown and stylesheet plus the chart conversion inputs. Replace the eight emoji chart presentations with the corresponding PNGs in the print copy; preserve the captions, notices, breakdowns and all other text. Keep the embedded diagram pixels intact. Use Letter portrait, one-inch margins and condensed fonts where needed for wide tables.
- Once `print.md` and `print.css` are prepared in a fresh `print` directory under the private workspace, use the verified render sequence below. It was exercised on a private excerpt; it is not a turnkey rebuild of the committed pair. Both output PDFs must be new.

```bash
P="$W/print"
( cd "$P" && pandoc print.md -f gfm -t html5 -s --fail-if-warnings \
  --metadata 'pagetitle=Implementation plan' --metadata lang=en-US \
  --css print.css --embed-resources -o print.html ) &&
timeout 90 "$DOC_TOOLKIT/bin/chrome-print" "$P/print.html" "$P/print.pdf" &&
"$DOC_TOOLKIT/bin/finish-pdf" "$P/print.pdf" "$P/cleaned.pdf"
```

- Compare the candidate against the approved source, verify figure alternatives, outline, navigation and metadata, then run the complete checks in §2.3. Rebuild after every source change. Only the approved Markdown and final PDF belong in the publication change. Never hand-edit the PDF or regenerate the companion PDFs.

**Troubleshooting**

- **Preview executable not found:** verify `DOC_TOOLKIT` and the version output; use the provisioned toolchain rather than substituting a different Markdown renderer silently.
- **Wide tables or blocked images:** pan the table rather than the page; use the Chrome HTML preview or tagged PDF in place of a viewer that blocks embedded data. Do not add network-hosted images.
- **Warning or timed-out print:** verify output existence and exit status. Use a fresh workspace for a retry and one renderer at a time. Headless desktop-bus diagnostics alone do not invalidate a produced PDF that passes inspection.
- **Scenario word limit exceeded:** make a budget-neutral edit; do not remove a required evidence gate, warning or breakdown just to lower the count.

# 10. Appendices

## A. Command Reference

| Purpose | Command from the repository root, with §9 variables set |
|---|---|
| Compare publication scope | `git diff --name-status origin/master...HEAD` |
| Check the one-commit rule | `git rev-list --count origin/master..HEAD` |
| Inspect commit subjects and bodies | `git log --format='%h %s%n%b' origin/master..HEAD` |
| Check image densities on both axes | `pdfimages -list "$PDF"` |
| Review PDF tags and text | `pdfinfo -struct "$PDF"`; `pdftotext -layout "$PDF" "$W/plan.txt"` |

Branch baseline: `02d316607`; reviewed tip: `03f692b9c`. The Markdown delta is 951 added and 553 removed lines; the PDF is a binary update. No file was added or deleted.

## C. Key File Locations

| Repository-relative path | Use |
|---|---|
| `blueprint2/understand/5-implementation-plan.md` | Authoritative narrative, comparison, chart tables and inline figure definitions |
| `blueprint2/understand/5-implementation-plan.pdf` | Tagged reading and print edition |
| `blueprint2/understand/4-requirements-and-acceptance.md` | Functional parity, acceptance and customer sign-off definitions |
| `blueprint2/understand/data/5-vista-package-ranking.csv` | Supplied package order and domain, not the measured sizing authority |
| `blueprint/understand/data/packages.csv` | Measured per-package routines and M lines |
| `blueprint/tools/plan/tiers.csv` and `blueprint/tools/plan/work.csv` | Classified union and IFCAP option/work-package registers |
| `blueprint/plan/10-effort-estimation.md` | Calibration and IFCAP sizing assumptions |
| `blueprint2/understand/charts/` | Unchanged source specs for committed charts |
| `rust/ifcap-po-inquiry/tests/golden/ifcap/corpus/manifest.tsv` | Existing read-only inquiry case classes, not a release test instruction |

## D. Technology Versions

| Component | Version or family used |
|---|---|
| Pandoc | 3.14 (GFM HTML/AST and print projection) |
| Mermaid CLI | 12.2.0 publication; 11.12.0 companion preview |
| Vega-Lite | 5.21 through `vl-convert-python` 1.9.0.post1 |
| Python / PDF and image libraries | CPython 3.12.16; pikepdf 10.18.5; Pillow 13.0.0 |
| Chrome / Poppler | 159.0.8154.58 / 26.01.0 |
| Fonts | Liberation Sans and Liberation Sans Narrow |

## E. Environment Variable Reference

| Variable | Purpose |
|---|---|
| `DOC_TOOLKIT` | Provisioned read-only documentation toolkit root |
| `DOC_SCRATCH` | Private writable parent for independent runs |
| `TMPDIR` | Set by §9 to keep temporary output in the private workspace |
| `CI`, `PYTHONDONTWRITEBYTECODE` | Noninteractive mode and no Python bytecode writes |

## F. Developer Tools Guide

| Tool | Boundary |
|---|---|
| `preview-check` | GFM and static package checks; not a full schedule or print validator |
| `chrome-print` and `finish-pdf` | Render the prepared print projection, preserve tags and normalize metadata |
| Poppler and pikepdf | Inspect the delivered PDF's dimensions, font embedding, images, metadata, links and structure |

## G. Glossary

| Term | Meaning |
|---|---|
| M-13 | Code modernization complete: scoped M code ported to Rust and accepted on recorded evidence; no production switch implied |
| IM-04 | Disposition of purchasing-family Tier 1 options, distinct from passing all Tier 1 acceptance clauses |
| Set-aside | Authorized disposition for a missing input; remains NOT RUN and is not a parity match |
| Gate-bound floor | A milestone-specific customer constraint bound with engineering duration removed; not a forecast |
| Sized work | Work with an effort basis. Unverified effort is not zero. |
