#!/usr/bin/env python3
"""Grade the Blueprint documents: their names, opening blocks, citations, tags and figures.

Ownership
---------
This script is the single document checker for the Blueprint set: the eight Step 2
artifacts under ``blueprint/understand/``, the 24 Part 1 artifacts under
``blueprint/plan/`` and the two ``00-index.md`` files that address them.  It grades the
whole set rather than a subset, and no other file re-implements one of its checks, so a
document that is added, renamed, deleted or left behind changes the report instead of
passing unnoticed.  It reads the checkout read-only and writes exactly one file: its own
report, beside itself.

Usage
-----
    python3 blueprint/tools/understand/check_docs.py <repository-root>

``<repository-root>`` is required and never hardcoded: every input is resolved against it,
so the checker runs over a miniature tree as readily as over the checkout.

Output
------
Exactly one file, ``<root>/blueprint/tools/understand/check_docs-report.csv``::

    check,path,line,result,detail

``check`` is ``1`` to ``7`` or ``SUMMARY``; ``path`` is the repository-relative path of the
graded file (or of the input CSV for a check-6 row) and is empty on a summary row; ``line``
is the 1-based line in that file and is empty where the row is about a whole file;
``result`` is ``PASS``, ``FAIL`` or ``SKIP``, and only ``FAIL`` fails a run; ``detail`` is
short evidence: the matched heading, the alias that matched, the offending token, the
metric with both values, the exemption applied.

One ``SUMMARY`` row per check follows the detail rows, in check order: its ``check`` cell
reads ``SUMMARY``, its ``path`` is empty, its result is the worst of that check's rows
(``FAIL`` if any row failed, else ``PASS`` if any row passed, else ``SKIP``), and its detail
opens with the check it summarises, states how many items the check examined -- for check 3
the citation count -- and gives the ``PASS``/``FAIL``/``SKIP`` counts and any note.

Exit codes
----------
The five Understand scripts share one failure contract: ``0`` means the run did its work
and published its output, ``2`` means the run could not do its work and published nothing,
and ``1`` is reserved for the one outcome only this script produces -- a written report
that holds a ``FAIL`` row.  Every fatal path exits ``2`` having written exactly one line to
stderr that begins with this script's own file name and a colon, with no ``error:`` prefix
and no second line.

``0``
    The report was written and holds no ``FAIL`` row.
``1``
    The report was written and holds at least one ``FAIL`` row.  A failing check still
    writes the report, atomically: the report is the deliverable either way.
``2``
    The checker cannot run at all: ``argv[1]`` is missing or is not a directory, neither
    ``blueprint/understand/`` nor ``blueprint/plan/`` exists, or an input CSV that check 6
    needs is missing or unparsable.  Exactly one line goes to stderr, ``check_docs.py:
    <message>``, naming the input at fault, and no report file is written, because a checker
    that cannot run is ``NOT RUN`` and never ``PASS``.

The seven checks
----------------
1.  Names.  The 34 documents are named literally: nine under ``blueprint/understand/`` and
    25 under ``blueprint/plan/``.  The run records (``STATUS.md`` in both folders,
    ``DEGRADATION-LOG.md`` and ``CASE.md``) sit beside them and are not flagged.  A folder
    is a closed set once its own ``00-index.md`` is committed -- the index is the set's
    closing artifact -- or once it holds every other name expected in it, because then only
    that index can still be missing: from then on every name expected in that folder must be
    present, the index included, and one that is absent is ``FAIL``.  ``SKIP`` is kept for
    the one state that is not a gap -- a name absent from a folder that is still being
    delivered, since the documents are committed one at a time -- while any other file, a
    named document that turns up in the wrong folder, and an expected name that is there but
    is not a regular file are ``FAIL``.
2.  Opening block.  Each artifact opens, within its first 80 lines, with a heading carrying
    its number (or its ``P1-01``-style ID) and every significant token of its name,
    followed by purpose/scope, sources read, how produced, assumptions and open questions.
3.  Citation liveness.  Every ``routine.m:line`` and ``path:line`` citation in the 34
    documents must resolve to a file and to a non-empty line.  Each cited file is streamed
    once and never read whole: ``DD.zwr`` alone is 45,879,440 bytes.  A citation that fills
    a whole inline code span is read as that span reads, so a cited path may hold spaces.
4.  Tag vocabulary.  In every table with a ``Tag`` column, each data row's tag is exactly
    ``VERIFIED``, ``INFERRED`` or ``NOT VERIFIED``.  A row is split on its unescaped pipes
    only, so a cell may hold the Markdown escape ``\\|`` that a shell pipeline needs.
5.  Counts.  The seven repository totals artifact 01 states are recounted here from
    ``Packages.csv`` and ``Packages/``, never from a committed CSV, and each must appear.
6.  Coverage.  Every option of type ``R`` or ``A`` in ``data/options.csv`` appears in
    artifact 04 under a read-only or writing marker, and the entry points of
    ``options.csv`` and ``closures.csv`` are the same set.
7.  Figures.  Every number of four digits or more in the 34 documents is backed by a
    committed measurement, by an ``INFERRED``/``NOT VERIFIED`` tag or by its own derivation,
    or it falls under one of the eight exemption classes, which are tested in a fixed order
    that puts every substantive justification before styling -- ``b, g, e, c, d, h, f, a``
    -- so a figure written as code fails unless an earlier class explains it.

Tolerance the report makes auditable
------------------------------------
Seven tolerances are deliberate, and each is visible in the row that uses it.  Check 2
strips a line's leading markup, steps past another element's own name when a connector
joins the two and re-tests what follows, so the single heading "Assumptions and open
questions" satisfies both elements; the alias that matched is reported.  Check 4 strips
one matched pair of surrounding backticks from a tag cell, so ``VERIFIED`` and
```VERIFIED``` are the same tag, while ``VERIFIED *``, ``VERIFIED (see note)``,
``Partial``, the common abbreviation for an unfinished item, and an empty cell all fail.
Check 3 resolves a name by basename only where that basename is unique in the repository;
an ambiguous basename is a failure rather than a guess.  Check 3 also indexes the tree
through ``walk_tree``, so a root that presents the tree through symlinks is indexed as the
tree it presents, and a symlink cycle is entered once and never again.  Check 3 reads a
citation that fills a whole inline code span as that span reads, so a path holding spaces
is one citation -- ``blitzy/documentation/Project Guide - <id>.md:195``, not the trailing
``.md`` token the path pattern can only see -- and the narrower match that pattern finds
inside the same span is dropped, so one citation is never reported twice.  Check 4 grades
a table row through ``split_table_row``, which states the escaping rule once for the whole
script.  What follows from it is that a backticked shell pipeline such as
``find Packages \\| wc -l`` stays inside its own cell, and a cell that ends in a doubled
backslash ``\\\\`` is still ended by the pipe that follows it.  Check 7
tests its eight exemption classes in the fixed order ``b, g, e, c, d, h, f, a``, so a
citation, a link target, a version or digest, an ``INFERRED``/``NOT VERIFIED`` tag, its
derivation, the measurement CSV a row names and a committed measurement are all tried
before the styling, and class (a) takes a fenced block and an inline code span that holds
more than a bare quantity: a span of nothing but digits, commas and spaces is a quantity
its code styling does not support, so the figure it holds fails unless an earlier class
explains it.

Not graded here
---------------
The four run records are named by check 1 so that they are never mistaken for artifacts,
but checks 2 to 7 grade the 32 artifacts and the two indexes only -- the set the acceptance
criterion names.  An artifact's own content is graded; the ledger that reports on it is not.

Redaction
---------
Credentials are recorded by location and type only, never by value.  Each ``detail`` is
flattened to one line, redacted, then truncated to 200 characters.  Redaction replaces any
run of 32 or more hexadecimal characters, any ``sha256:``/``sha256=`` value and any value
introduced by ``password``, ``passwd``, ``secret``, ``token``, ``apikey``, ``api_key`` or
``bearer`` followed by ``:`` or ``=`` with ``<redacted>``.  Redaction runs before
truncation so a cut can never leave half a digest visible, and the report can quote a
document without carrying a secret out of it.

Failure behaviour
-----------------
A missing or extra argument, a root that is not a directory, the absence of both document
folders and an unusable check-6 input stop the run before anything is written: one line on
stderr beginning with ``check_docs.py: ``, exit 2, no report.  A document, or a folder of
them, that cannot be read or listed is a ``FAIL`` row naming it and never a ``SKIP``.
``SKIP`` is kept for one state alone: an expected name absent from a folder that is still
being delivered, which ends when that folder's ``00-index.md`` is committed or when every
other name in it is present.  Once the set is closed an absent name is a ``FAIL`` row
naming what closed it.  No document is read past ``DOCUMENT_LIMIT`` bytes: a file over that
limit, or a name that is not a regular file, is a ``FAIL`` row naming the file and its size
against the limit or the kind of entry it is, never a crash.

Determinism
-----------
Fixed check order, rows sorted by path and then by line number, ``\\n`` endings, UTF-8, no
timestamps, no absolute paths and no locale-dependent sorting: two runs over the same tree
produce byte-identical reports.

Standard library only.  The measurement scripts beside this one are read for their
conventions and never imported: a convention this checker needs is carried here privately.
"""

import csv
import os
import re
import stat
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.
from collections.abc import Iterator, Sequence
from dataclasses import dataclass, field

PROGRAM = "check_docs.py"

REPORT_FILENAME = "check_docs-report.csv"
REPORT_HEADER: tuple[str, ...] = ("check", "path", "line", "result", "detail")
REPORT_DIRECTORIES: tuple[str, ...] = ("blueprint", "tools", "understand")
SUMMARY_CHECK = "SUMMARY"
DETAIL_LIMIT = 200
# The largest document this checker will read whole.  The largest delivered document is
# blueprint/plan/09-engineering-backlog.md at 277,800 bytes, so 8 MiB is about thirty times
# the biggest real document and far below any size that could exhaust memory.  A graded name
# carrying anything larger is a FAIL row naming it, never a whole read.
DOCUMENT_LIMIT = 8 << 20

RESULT_PASS = "PASS"
RESULT_FAIL = "FAIL"
RESULT_SKIP = "SKIP"
RESULTS: tuple[str, ...] = (RESULT_PASS, RESULT_FAIL, RESULT_SKIP)

# The checks run in this fixed order and report under these numbers.
CHECK_NAMES: dict[str, str] = {
    "1": "names",
    "2": "opening block",
    "3": "citation liveness",
    "4": "tag vocabulary",
    "5": "artifact-01 recount",
    "6": "option and closure coverage",
    "7": "unbacked numbers",
}
CHECKS: tuple[str, ...] = tuple(CHECK_NAMES)

# The two folders that hold documents, and the run records that sit beside them.
UNDERSTAND = "blueprint/understand"
PLAN = "blueprint/plan"
DATA_DIR = f"{UNDERSTAND}/data"
TOOLS_PLAN_DIR = "blueprint/tools/plan"
DOCUMENT_FOLDERS: tuple[str, ...] = (UNDERSTAND, PLAN)

UNDERSTAND_ARTIFACTS: tuple[str, ...] = (
    "01-application-inventory.md",
    "02-codebase-technical-documentation.md",
    "03-current-state-architecture-diagrams.md",
    "04-current-state-functional-specification.md",
    "05-component-dependency-maps.md",
    "06-api-and-integration-catalog.md",
    "07-business-rules-catalog.md",
    "08-security-and-vulnerability-assessment.md",
    "00-index.md",
)

PLAN_ARTIFACTS: tuple[str, ...] = (
    "01-target-state-architecture.md",
    "02-high-level-design.md",
    "03-target-integration-architecture.md",
    "04-current-to-future-gap-analysis.md",
    "05-functional-requirements.md",
    "06-functional-parity-matrix.md",
    "07-requirements-traceability-matrix.md",
    "08-acceptance-criteria.md",
    "09-engineering-backlog.md",
    "10-effort-estimation.md",
    "11-work-breakdown-structure.md",
    "12-work-dependency-matrix.md",
    "13-implementation-sequencing.md",
    "14-transformation-roadmap.md",
    "15-migration-strategy.md",
    "16-master-test-strategy.md",
    "17-transformation-feasibility-assessment.md",
    "18-risk-register.md",
    "19-defined-scope-of-delivery.md",
    "20-engineering-outcome-specification.md",
    "21-delivery-timeline.md",
    "22-customer-responsibilities.md",
    "23-validation-and-acceptance-framework.md",
    "24-pricing.md",
    "00-index.md",
)

EXPECTED_NAMES: dict[str, tuple[str, ...]] = {
    UNDERSTAND: UNDERSTAND_ARTIFACTS,
    PLAN: PLAN_ARTIFACTS,
}

# Files that legitimately sit beside the documents.  They are run records, not artifacts,
# and naming them here is what keeps them out of the "unknown file" failure.
RUN_RECORDS: dict[str, tuple[str, ...]] = {
    UNDERSTAND: ("STATUS.md",),
    PLAN: ("STATUS.md", "DEGRADATION-LOG.md", "CASE.md"),
}

INDEX_NAME = "00-index.md"
ARTIFACT_TOTAL = 32
INDEX_TOTAL = 2
DOCUMENT_TOTAL = ARTIFACT_TOTAL + INDEX_TOTAL
OPENING_BLOCK_LINES = 80
STOPWORDS = frozenset({"and", "of", "the", "for", "in"})

# The opening block's five prose elements and the aliases that may introduce each one,
# longest alias first so the reported match is the most specific.
OPENING_ELEMENTS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("purpose/scope", ("purpose and scope", "objective", "purpose", "scope")),
    ("sources read", ("sources consulted", "sources read", "sources")),
    ("how produced", ("how this was produced", "how produced", "method")),
    ("assumptions", ("assumptions", "assumption")),
    ("open questions", ("open questions", "open items", "questions")),
)

# Every alias any element recognises, longest first, so a heading that names one element
# and then a connector can be stepped past to test the element that follows it.
ALL_ALIASES: tuple[str, ...] = tuple(
    sorted(
        {alias for _element, aliases in OPENING_ELEMENTS for alias in aliases},
        key=len,
        reverse=True,
    )
)

# Leading markup stripped before an alias is tested: heading marks, list bullets, numbering,
# emphasis and table or definition-list punctuation.  Letters are never stripped.
LEADING_MARKUP = re.compile(r"^[\s#>*_\-–—:;.,()\[\]|0-9]+")
# A connector that may join two elements in one heading, as in "Assumptions and
# open questions".
CONNECTOR = re.compile(r"^\s*(?:and\b|&|,|/|;|—|–|-)\s*")
ARTIFACT_ID = re.compile(r"\bP[1-5]-\d{2}\b", re.IGNORECASE)

TAG_COLUMN_HEADER = "tag"
TAG_VALUES: tuple[str, ...] = ("VERIFIED", "INFERRED", "NOT VERIFIED")
TAG_HEADER_MARKUP = re.compile(r"^[\s*_`]+|[\s*_`]+$")
FENCE_MARKER = re.compile(r"^\s*(`{3,}|~{3,})")

ROUTINE_CITATION = re.compile(r"\b([A-Za-z%][A-Za-z0-9%]*\.m):(\d+)(?:-(\d+))?")
# The suffixes a cited path may end in, named once so the path pattern and the code-span
# pattern below can never disagree about what a cited path is.
CITED_SUFFIXES: tuple[str, ...] = ("md", "csv", "tsv", "rs", "toml", "zwr", "sh", "txt", "py")
CITED_SUFFIX = "(?:" + "|".join(CITED_SUFFIXES) + ")"
PATH_CITATION = re.compile(
    r"([A-Za-z0-9._+\-/]+\." + CITED_SUFFIX + r"):(\d+)(?:-(\d+))?"
)
# The same citation written as a whole inline code span.  The span is the unit there, so a
# path may hold the spaces its characters need, which the path pattern above cannot carry.
SPAN_CITATION = re.compile(r"(.+\." + CITED_SUFFIX + r"):(\d+)(?:-(\d+))?")
ROUTINE_SUFFIX = ".m"
ROUTINE_FOLDER = "Routines"
ROUTINE_GLOB_FOLDER = "Packages"
# Directories that never hold a citable document and are expensive or unstable to walk.
INDEX_SKIP_DIRECTORIES = frozenset(
    {".git", "target", "node_modules", "__pycache__", ".venv", "venv", ".mypy_cache"}
)

ALLOWLIST_CSV_DIRECTORIES: tuple[str, ...] = (DATA_DIR, TOOLS_PLAN_DIR)
ALLOWLIST_REPORT_EXCLUSION = REPORT_FILENAME

# Check 5's private copy of the registry conventions, so this checker shares no code with
# the measurement script whose figures it audits.
REGISTRY_FILENAME = "Packages.csv"
REGISTRY_HEADER: tuple[str, ...] = (
    "Package Name",
    "Directory Name",
    "Prefixes",
    "File Numbers",
    "File Names",
    "Globals",
    "VDL ID",
)
PACKAGES_DIRNAME = "Packages"
ROUTINES_DIRNAME = "Routines"
GLOBALS_DIRNAME = "Globals"
GLOBAL_EXPORT_SUFFIX = ".zwr"
READ_CHUNK = 1 << 20

ARTIFACT_ONE = f"{UNDERSTAND}/01-application-inventory.md"

# The seven figures artifact 01 must state, each recounted here from the tree.
RECOUNT_METRICS: tuple[tuple[str, str], ...] = (
    ("package_names", "distinct package names in Packages.csv"),
    ("directory_names", "distinct directory names in Packages.csv"),
    ("package_directories", "Packages/*/ directories on disk"),
    ("routines_directories", "Packages/*/Routines/ directories on disk"),
    ("routine_files", "Packages/*/Routines/*.m routine files"),
    ("lines_of_m", "lines of M across Packages/*/Routines/*.m"),
    ("global_exports", "Packages/*/Globals/*.zwr global exports"),
)

# Check 6's inputs, the artifact that must account for them, and the marker that shows
# whether an option only reads.
OPTIONS_CSV = f"{DATA_DIR}/options.csv"
CLOSURES_CSV = f"{DATA_DIR}/closures.csv"
FUNCTIONAL_SPEC = f"{UNDERSTAND}/04-current-state-functional-specification.md"
OPTIONS_REQUIRED_COLUMNS: tuple[str, ...] = ("ien", "type", "entry_point")
CLOSURES_REQUIRED_COLUMNS: tuple[str, ...] = ("entry_point",)
COVERED_OPTION_TYPES: tuple[str, ...] = ("R", "A")
ACCESS_MARKER = re.compile(r"read[\s\-]?only|writing|writes", re.IGNORECASE)

# Check 7: a figure is a maximal digit run, thousands separators allowed.
FIGURE_TOKEN = re.compile(r"\d{1,3}(?:,\d{3})+|\d+")
FIGURE_THRESHOLD = 4
BACKING_TAG = re.compile(r"INFERRED|NOT\s+VERIFIED|derivation", re.IGNORECASE)
DOTTED_VERSION = re.compile(r"\d+(?:\.\d+)+")
HEX_DIGEST = re.compile(r"[0-9a-fA-F]{32,}")
DIGEST_PREFIX = re.compile(r"sha256[:=]", re.IGNORECASE)
IMAGE_TAG = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._+\-/]*:\d{4,}")
ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
MARKDOWN_LINK_TARGET = re.compile(r"\]\(([^)]*)\)")
# A measurement CSV named on a line, as a bare file name or as a whole path, so a table row
# can be held to the figures of the CSV it names rather than to the fact that it names one.
CSV_NAME = re.compile(r"[A-Za-z0-9._+\-/]+\.csv\b")
# The content of an inline code span that carries only the line numbers of the citation
# before it, as in ``:14462`` or ``:14687-14693``.
CITATION_CONTINUATION = re.compile(r":\d+(?:-\d+)?")
# The content of an inline code span that holds nothing but a quantity: digits, thousands
# separators and spacing.  Such a span is styled, not supported, so class (a) never takes it.
BARE_QUANTITY = re.compile(r"[,\d\s]+")
# Documented exemption classes, in the order they are tested, so a figure is attributed to
# exactly one class and the report can name the class and count it per file.  Every
# substantive justification is tested before styling, and class (a) is last, so a figure
# styled as code is exempt only where an earlier class or a measurement CSV explains it.
EXEMPTION_CLASSES: tuple[tuple[str, str], ...] = (
    ("b", "inside a routine.m:line or path:line citation, or a code span continuing one"),
    ("g", "inside a Markdown link target"),
    ("e", "part of a dotted version, image tag, digest or date"),
    ("c", "in a table row whose Tag cell is INFERRED or NOT VERIFIED"),
    ("d", "on a line carrying INFERRED, NOT VERIFIED or derivation"),
    ("h", "in a table row naming a measurement CSV that holds the figure"),
    ("f", "present in a committed measurement CSV"),
    ("a", "in a fenced block, or inline code holding more than a bare quantity"),
)

REDACTIONS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"[0-9a-fA-F]{32,}"), "<redacted>"),
    (re.compile(r"sha256[:=]\S*", re.IGNORECASE), "<redacted>"),
    (
        re.compile(
            r"(?i)(?:password|passwd|secret|token|apikey|api_key|bearer)"
            r"\s*[:=]\s*[^\s'\";,]+"
        ),
        "<redacted>",
    ),
)


class CheckerError(Exception):
    """A condition that stops the run before any report is written."""


def fail(message: str) -> None:
    """Stop the run with a single diagnosis and no report."""
    raise CheckerError(message)


@dataclass(frozen=True)
class Row:
    """One report row: a check, the graded file, the line, the result and its evidence."""

    check: str
    path: str
    line: int | None
    result: str
    detail: str


@dataclass
class CheckOutcome:
    """Every row one check produced, with what the run needs to summarise it."""

    check: str
    rows: list[Row] = field(default_factory=list)
    examined: int = 0
    noun: str = "item"
    note: str = ""

    def add(self, path: str, line: int | None, result: str, detail: str) -> None:
        """Record one row of this check."""
        self.rows.append(Row(self.check, path, line, result, detail))

    def summary_row(self) -> Row:
        """The single ``SUMMARY`` row for this check, worst result first."""
        counts = {result: 0 for result in RESULTS}
        for row in self.rows:
            counts[row.result] = counts.get(row.result, 0) + 1
        if counts[RESULT_FAIL]:
            result = RESULT_FAIL
        elif counts[RESULT_PASS]:
            result = RESULT_PASS
        else:
            result = RESULT_SKIP
        examined = self.examined
        noun = self.noun if examined == 1 else self.noun + "s"
        detail = (
            f"check {self.check} ({CHECK_NAMES[self.check]}): examined {examined} {noun}; "
            f"{RESULT_PASS} {counts[RESULT_PASS]}, {RESULT_FAIL} {counts[RESULT_FAIL]}, "
            f"{RESULT_SKIP} {counts[RESULT_SKIP]}"
        )
        if self.note:
            detail = f"{detail}; {self.note}"
        return Row(SUMMARY_CHECK, "", None, result, detail)


def redact(detail: str) -> str:
    """Make one ``detail`` safe and short: no credential value, no line break, 200 chars."""
    text = " ".join(detail.split())
    # Redact before truncating: truncating first could cut a digest in half and leave the
    # remainder below the length its pattern matches.
    for pattern, replacement in REDACTIONS:
        text = pattern.sub(replacement, text)
    if len(text) > DETAIL_LIMIT:
        text = text[: DETAIL_LIMIT - 3].rstrip() + "..."
    return text


def render_report(outcomes: Sequence[CheckOutcome]) -> str:
    """Render the fixed report text: detail rows in check order, then the summaries."""
    buffer: list[str] = [",".join(REPORT_HEADER)]
    for outcome in outcomes:
        ordered = sorted(
            outcome.rows,
            key=lambda row: (row.path, -1 if row.line is None else row.line),
        )
        for row in ordered:
            buffer.append(
                _csv_line(
                    row.check,
                    row.path,
                    "" if row.line is None else str(row.line),
                    row.result,
                    redact(row.detail),
                )
            )
    for outcome in outcomes:
        summary = outcome.summary_row()
        buffer.append(
            _csv_line(
                summary.check,
                summary.path,
                "",
                summary.result,
                redact(summary.detail),
            )
        )
    return "\n".join(buffer) + "\n"


def _csv_line(*values: str) -> str:
    """Quote one CSV line the way the standard library writer would."""
    cells: list[str] = []
    for value in values:
        if any(character in value for character in (",", '"', "\n", "\r")):
            cells.append('"' + value.replace('"', '""') + '"')
        else:
            cells.append(value)
    return ",".join(cells)


def prepare_output_directory(root: str, parts: Sequence[str]) -> str:
    """Create the output directory inside the input root and return it fully resolved.

    The containment test runs before the directory is created and again after it, so a
    component swapped for a link between the two is refused rather than followed, and the
    returned path is the one every later write uses.
    """
    resolved_root = os.path.realpath(root)
    prefix = resolved_root if resolved_root.endswith(os.sep) else resolved_root + os.sep
    nominal = os.path.join(root, *parts)
    resolved = os.path.realpath(nominal)
    if resolved != resolved_root and not resolved.startswith(prefix):
        fail(
            f"{'/'.join(parts)}/ resolves outside the input root, so the write is refused: "
            f"{resolved}"
        )
    try:
        os.makedirs(nominal, exist_ok=True)
    except OSError as error:
        fail(f"{'/'.join(parts)}/ cannot be created: {error.strerror or error}")
    created = os.path.realpath(nominal)
    if created != resolved_root and not created.startswith(prefix):
        fail(
            f"{'/'.join(parts)}/ resolves outside the input root, so the write is refused: "
            f"{created}"
        )
    return created


def open_temporary(directory: str, prefix: str, suffix: str) -> tuple[int, str]:
    """Create a new temporary file under ``directory`` and return its descriptor and path.

    ``O_CREAT|O_EXCL`` never reuses an existing name, a planted symlink included, and
    ``O_NOFOLLOW`` means the final component can never be followed.
    """
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    while True:
        path = os.path.join(directory, prefix + os.urandom(8).hex() + suffix)
        try:
            return os.open(path, flags, 0o600), path
        except FileExistsError:
            continue


def write_report(root: str, outcomes: Sequence[CheckOutcome]) -> str:
    """Publish the report atomically beside this script; return its relative path."""
    relative_path = "/".join(REPORT_DIRECTORIES + (REPORT_FILENAME,))
    directory = prepare_output_directory(root, REPORT_DIRECTORIES)
    destination = os.path.join(directory, REPORT_FILENAME)
    text = render_report(outcomes)
    temporary_path = ""
    try:
        descriptor, temporary_path = open_temporary(
            directory, REPORT_FILENAME + ".", ".tmp"
        )
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
            # The file is created 0600 and the rename keeps that mode, so the tree's 0644 is
            # set on the descriptor before it closes.
            os.fchmod(handle.fileno(), 0o644)
        os.replace(temporary_path, destination)
        temporary_path = ""
    except OSError as error:
        fail(f"{relative_path} cannot be written: {error.strerror or error}")
    finally:
        if temporary_path and os.path.exists(temporary_path):
            try:
                os.remove(temporary_path)
            except OSError:
                pass
    return relative_path


def entry_kind(path: str) -> str:
    """Name what a directory entry is, for a failure row that has to say so."""
    try:
        status = os.lstat(path)
    except OSError as error:
        return f"an entry that cannot be examined: {error.strerror or error}"
    if stat.S_ISLNK(status.st_mode):
        try:
            target = os.stat(path)
        except OSError:
            return "a symbolic link whose target is missing"
        if stat.S_ISDIR(target.st_mode):
            return "a symbolic link to a directory"
        if stat.S_ISREG(target.st_mode):
            return "a symbolic link to a regular file"
        return "a symbolic link to a special file"
    if stat.S_ISDIR(status.st_mode):
        return "a directory"
    if stat.S_ISFIFO(status.st_mode):
        return "a FIFO"
    if stat.S_ISSOCK(status.st_mode):
        return "a socket"
    if stat.S_ISCHR(status.st_mode) or stat.S_ISBLK(status.st_mode):
        return "a device file"
    return "not a regular file"


@dataclass
class Document:
    """One graded document: its path, its lines and whether each line is inside a fence."""

    path: str
    lines: list[str]
    _fenced: list[bool] | None = None

    @property
    def fenced(self) -> list[bool]:
        """Per line, True where the line is in a fenced block, fences included."""
        if self._fenced is None:
            self._fenced = fence_flags(self.lines)
        return self._fenced

    def text(self) -> str:
        """The whole document as one string, for token searches that span lines."""
        return "\n".join(self.lines)


@dataclass
class Documents:
    """The documents of the run, read once and shared by every check."""

    root: str
    _cache: dict[str, Document | None] = field(default_factory=dict)
    errors: dict[str, str] = field(default_factory=dict)

    def get(self, path: str) -> Document | None:
        """Return the document at a repository-relative path, or None when it is absent."""
        if path in self._cache:
            return self._cache[path]
        absolute = os.path.join(self.root, *path.split("/"))
        if not os.path.isfile(absolute):
            self._cache[path] = None
            return None
        try:
            status = os.stat(absolute)
        except OSError as error:
            return self._refuse(path, error.strerror or str(error))
        # A graded name is read only as a document, so the inode behind it has to be one: a
        # FIFO would never end, and a file past the limit could exhaust this run's memory
        # before any check reports anything.  Both refusals become a check-1 FAIL row.
        if not stat.S_ISREG(status.st_mode):
            return self._refuse(path, f"not a regular file: {entry_kind(absolute)}")
        if status.st_size > DOCUMENT_LIMIT:
            return self._refuse(
                path,
                f"{status.st_size} bytes is over the {DOCUMENT_LIMIT}-byte document limit",
            )
        try:
            with open(
                absolute, "r", encoding="utf-8-sig", errors="replace", newline=""
            ) as handle:
                text = handle.read()
        except OSError as error:
            return self._refuse(path, error.strerror or str(error))
        document = Document(path=path, lines=text.split("\n"))
        self._cache[path] = document
        return document

    def _refuse(self, path: str, message: str) -> None:
        """Record why a named document cannot be read and cache its absence."""
        self.errors[path] = message
        self._cache[path] = None
        return None

    def graded(self) -> list[Document]:
        """Every document present, in check-1 order, for the checks that grade content."""
        found: list[Document] = []
        for folder in DOCUMENT_FOLDERS:
            for name in EXPECTED_NAMES[folder]:
                document = self.get(f"{folder}/{name}")
                if document is not None:
                    found.append(document)
        return found


def fence_flags(lines: Sequence[str]) -> list[bool]:
    """Mark every line that belongs to a fenced code block, the fence lines included."""
    flags: list[bool] = []
    open_marker = ""
    for line in lines:
        match = FENCE_MARKER.match(line)
        if open_marker:
            flags.append(True)
            if (
                match is not None
                and match.group(1)[0] == open_marker[0]
                and len(match.group(1)) >= len(open_marker)
            ):
                open_marker = ""
            continue
        if match is not None:
            open_marker = match.group(1)
            flags.append(True)
            continue
        flags.append(False)
    return flags


@dataclass(frozen=True)
class Table:
    """One Markdown table: where its header is, its header cells and its data rows."""

    header_line: int
    header: tuple[str, ...]
    rows: tuple[tuple[int, tuple[str, ...]], ...]


def split_table_row(line: str) -> tuple[str, ...]:
    """Split a Markdown table line into its cell texts.

    A pipe ends a cell unless an odd run of backslashes precedes it.  On an odd run the
    last backslash is the escape: it is consumed and the pipe stays in the cell it was
    written in, which is how a table writes a shell pipeline such as ``find Packages \\|
    wc -l``.  On an even run the whole run stays exactly as written, so the pipe after it
    ends the cell and a cell that ends in a doubled backslash ``\\\\`` is still ended by
    the pipe that follows it.  Every other backslash is left as written.
    """
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        # An odd run of backslashes before the final pipe escapes it, so the row ends
        # unterminated there and that pipe belongs to the last cell's text.
        backslashes = 0
        while backslashes < len(stripped) - 1 and stripped[-2 - backslashes] == "\\":
            backslashes += 1
        if backslashes % 2 == 0:
            stripped = stripped[:-1]
    cells: list[str] = []
    text: list[str] = []
    index = 0
    while index < len(stripped):
        if stripped[index] == "\\":
            end = index
            while end < len(stripped) and stripped[end] == "\\":
                end += 1
            # The parity of the run decides the pipe after it, exactly as the trailing
            # pipe above is decided: odd means the last backslash is the escape.
            if (
                end < len(stripped)
                and stripped[end] == "|"
                and (end - index) % 2 == 1
            ):
                text.append(stripped[index : end - 1] + "|")
                index = end + 1
            else:
                text.append(stripped[index:end])
                index = end
            continue
        character = stripped[index]
        index += 1
        if character == "|":
            cells.append("".join(text))
            text = []
            continue
        text.append(character)
    cells.append("".join(text))
    return tuple(cell.strip() for cell in cells)


def is_table_separator(line: str) -> bool:
    """True for the ``| --- | :--: |`` line that separates a table header from its rows."""
    stripped = line.strip()
    if "-" not in stripped:
        return False
    return re.fullmatch(r"\|?[\s:|\-]+\|?", stripped) is not None


def iter_tables(document: Document) -> Iterator[Table]:
    """Yield every Markdown table outside a fenced code block, in document order."""
    lines = document.lines
    fenced = document.fenced
    index = 0
    while index + 1 < len(lines):
        starts_table = (
            not fenced[index]
            and not fenced[index + 1]
            and lines[index].lstrip().startswith("|")
            and is_table_separator(lines[index + 1])
        )
        if not starts_table:
            index += 1
            continue
        rows: list[tuple[int, tuple[str, ...]]] = []
        cursor = index + 2
        while (
            cursor < len(lines)
            and not fenced[cursor]
            and lines[cursor].lstrip().startswith("|")
        ):
            rows.append((cursor + 1, split_table_row(lines[cursor])))
            cursor += 1
        yield Table(index + 1, split_table_row(lines[index]), tuple(rows))
        index = cursor


def tag_column(table: Table) -> int | None:
    """The position of the ``Tag`` column in a table header, or None when it has none."""
    for position, cell in enumerate(table.header):
        if TAG_HEADER_MARKUP.sub("", cell).strip().casefold() == TAG_COLUMN_HEADER:
            return position
    return None


def normalise_tag(cell: str) -> str:
    """A tag cell's value, with one pair of surrounding backticks tolerated."""
    # Backticks around the whole token are Markdown styling of the same tag; anything else
    # around it ("VERIFIED *", "VERIFIED (see note)") leaves a cell that carries no tag.
    value = cell.strip()
    if len(value) >= 2 and value.startswith("`") and value.endswith("`"):
        inner = value[1:-1]
        if "`" not in inner:
            value = inner.strip()
    return value


def count_lines(path: str) -> int:
    """Count a file's lines as ``wc -l`` plus a final unterminated line."""
    newlines = 0
    size = 0
    last_byte = b""
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(READ_CHUNK)
            if not chunk:
                break
            size += len(chunk)
            newlines += chunk.count(b"\n")
            last_byte = chunk[-1:]
    if size == 0:
        return 0
    return newlines if last_byte == b"\n" else newlines + 1


def states_number(text: str, value: int) -> bool:
    """True when ``text`` states the figure as a whole token, with or without separators."""
    target = str(value)
    for match in FIGURE_TOKEN.finditer(text):
        if match.group(0).replace(",", "") == target:
            return True
    return False


def relative(root: str, path: str) -> str:
    """A repository-relative path for a file found under the root, with forward slashes."""
    return os.path.relpath(path, root).replace(os.sep, "/")


def name_tokens(name: str) -> list[str]:
    """The significant tokens of a document's name, taken from its file name."""
    stem = name[:-3] if name.endswith(".md") else name
    if re.fullmatch(r"\d{2}-.*", stem):
        stem = stem[3:]
    tokens = [token for token in stem.split("-") if token]
    return [token for token in tokens if token.casefold() not in STOPWORDS]


def find_element(
    head: Sequence[str], aliases: Sequence[str]
) -> tuple[int, str, str] | None:
    """Locate an opening-block element by alias, reporting the line, alias and text."""
    for offset, line in enumerate(head, 1):
        text = LEADING_MARKUP.sub("", line).strip()
        while text:
            folded = text.casefold()
            for alias in aliases:
                if folded.startswith(alias):
                    return offset, alias, line.strip()
            # Step past another element's own name when a connector joins the two, so that
            # "Assumptions and open questions" answers for open questions as well.
            for candidate in ALL_ALIASES:
                if not folded.startswith(candidate):
                    continue
                remainder = text[len(candidate) :]
                connector = CONNECTOR.match(remainder)
                if connector is not None and connector.end() > 0:
                    text = remainder[connector.end() :].lstrip()
                    break
            else:
                connector = CONNECTOR.match(text)
                if connector is None or connector.end() == 0:
                    break
                text = text[connector.end() :].lstrip()
                continue
            continue
    return None


def closed_set(folder: str, present: set[str]) -> str:
    """Why a folder is a closed set, or ``""`` while it is still being delivered.

    A folder is closed once its own ``00-index.md`` is committed, because the index is the
    set's closing artifact, and also once it holds every other name expected in it, because
    then the only thing missing is that index.  Until one of those two holds, a name that is
    absent is the state of a set whose documents are committed one at a time.
    """
    if INDEX_NAME in present:
        return "the folder's 00-index.md is committed"
    if [name for name in EXPECTED_NAMES[folder] if name not in present] == [INDEX_NAME]:
        return f"only {INDEX_NAME} is missing from a folder that holds every other name"
    return ""


def check_names(documents: Documents) -> CheckOutcome:
    """Check 1: the exact document names, no extra file and nothing in the wrong folder."""
    outcome = CheckOutcome("1", noun="document name")
    listings: dict[str, set[str]] = {}
    entries_seen: dict[str, set[str]] = {}
    directories: dict[str, str] = {}
    unreadable: dict[str, str] = {}
    for folder in DOCUMENT_FOLDERS:
        directory = os.path.join(documents.root, *folder.split("/"))
        directories[folder] = directory
        try:
            entries = sorted(os.listdir(directory))
        except OSError as error:
            entries = []
            # A folder that is absent is a state: the documents are committed one at a time.
            # A folder that is there but cannot be listed is a failure, because not one of
            # its names could be verified, and a run that passed it would be passing on what
            # it could not open.
            if os.path.isdir(directory):
                unreadable[folder] = error.strerror or str(error)
        entries_seen[folder] = set(entries)
        listings[folder] = {
            name for name in entries if os.path.isfile(os.path.join(directory, name))
        }

    for folder in DOCUMENT_FOLDERS:
        if folder not in unreadable:
            continue
        outcome.examined += 1
        outcome.add(
            folder,
            None,
            RESULT_FAIL,
            f"document folder cannot be listed: {unreadable[folder]}",
        )

    for folder in DOCUMENT_FOLDERS:
        other_folder = next(
            candidate for candidate in DOCUMENT_FOLDERS if candidate != folder
        )
        other_expected = set(EXPECTED_NAMES[other_folder])
        other_present = listings[other_folder]
        closed = closed_set(folder, listings[folder])
        for name in EXPECTED_NAMES[folder]:
            outcome.examined += 1
            path = f"{folder}/{name}"
            if folder in unreadable:
                outcome.add(
                    path,
                    None,
                    RESULT_FAIL,
                    f"cannot be checked: {folder}/ cannot be listed: "
                    f"{unreadable[folder]}",
                )
            elif name in listings[folder]:
                if documents.get(path) is None:
                    outcome.add(
                        path,
                        None,
                        RESULT_FAIL,
                        "present but cannot be read: "
                        f"{documents.errors.get(path, 'unknown error')}",
                    )
                else:
                    outcome.add(path, None, RESULT_PASS, "named document present")
            elif name != INDEX_NAME and name in other_present:
                outcome.add(
                    path,
                    None,
                    RESULT_FAIL,
                    "named document in the wrong folder: found at "
                    f"{other_folder}/{name}",
                )
            elif name in entries_seen[folder]:
                outcome.add(
                    path,
                    None,
                    RESULT_FAIL,
                    "present but not a regular file: "
                    f"{entry_kind(os.path.join(directories[folder], name))}",
                )
            elif closed:
                # The set is closed: every name it addresses has to be there, so an
                # absence is a gap and not a state.
                outcome.add(
                    path,
                    None,
                    RESULT_FAIL,
                    f"absent from the delivered set: {closed}; every named document "
                    "must be present",
                )
            else:
                outcome.add(path, None, RESULT_SKIP, "absent at this commit")

        allowed = set(EXPECTED_NAMES[folder]) | set(RUN_RECORDS[folder])
        for name in sorted(listings[folder]):
            if name in allowed:
                continue
            outcome.examined += 1
            path = f"{folder}/{name}"
            if name != INDEX_NAME and name in other_expected:
                outcome.add(
                    path,
                    None,
                    RESULT_FAIL,
                    f"named document in the wrong folder: it belongs under {other_folder}",
                )
            else:
                outcome.add(
                    path, None, RESULT_FAIL, "not a named document and not a run record"
                )

        for name in RUN_RECORDS[folder]:
            if name in listings[folder]:
                outcome.examined += 1
                outcome.add(
                    f"{folder}/{name}",
                    None,
                    RESULT_PASS,
                    "run record, not a document: deliberately not flagged",
                )
    return outcome


def check_opening_block(documents: Documents) -> CheckOutcome:
    """Check 2: the opening block of every artifact that is present."""
    outcome = CheckOutcome("2", noun="artifact")
    for folder in DOCUMENT_FOLDERS:
        for name in EXPECTED_NAMES[folder]:
            path = f"{folder}/{name}"
            document = documents.get(path)
            if document is None:
                continue
            # An index file is a list of links with no opening block of its own, so the
            # six-element rule of this check would fail a document that meets its brief.
            if name == INDEX_NAME:
                outcome.add(
                    path,
                    None,
                    RESULT_SKIP,
                    "index file: no opening block is defined for it, so it is graded by "
                    "checks 1, 3, 4 and 7 only",
                )
                continue
            outcome.examined += 1
            head = document.lines[:OPENING_BLOCK_LINES]
            heading_line = 0
            heading_text = ""
            for offset, line in enumerate(head, 1):
                if line.startswith("#"):
                    heading_line, heading_text = offset, line.strip()
                    break
            number = name[:2]
            if not heading_line:
                outcome.add(
                    path,
                    None,
                    RESULT_FAIL,
                    f"no heading line beginning with '#' in the first "
                    f"{OPENING_BLOCK_LINES} lines",
                )
            else:
                problems: list[str] = []
                if not re.search(
                    rf"(?<!\d){re.escape(number)}(?!\d)", heading_text
                ) and not ARTIFACT_ID.search(heading_text):
                    problems.append(f"its number {number} or its ID")
                missing = [
                    token
                    for token in name_tokens(name)
                    if token.casefold() not in heading_text.casefold()
                ]
                if missing:
                    problems.append("name tokens " + ", ".join(missing))
                if problems:
                    outcome.add(
                        path,
                        heading_line,
                        RESULT_FAIL,
                        f"heading does not carry {'; '.join(problems)}: {heading_text}",
                    )
                else:
                    outcome.add(
                        path,
                        heading_line,
                        RESULT_PASS,
                        "heading carries the number and all name tokens of the "
                        f"file name: {heading_text}",
                    )
            for element, aliases in OPENING_ELEMENTS:
                match = find_element(head, aliases)
                if match is None:
                    outcome.add(
                        path,
                        None,
                        RESULT_FAIL,
                        f"opening block has no {element} element within "
                        f"{OPENING_BLOCK_LINES} lines",
                    )
                else:
                    line_number, alias, text = match
                    outcome.add(
                        path,
                        line_number,
                        RESULT_PASS,
                        f"{element} introduced by {alias!r}: {text}",
                    )
    return outcome


@dataclass(frozen=True)
class Citation:
    """One citation as a document writes it: the target, and the line range cited."""

    document: str
    document_line: int
    written: str
    target: str
    start: int
    end: int


def citation_at(
    match: re.Match[str], document: str, line_number: int, written: str
) -> Citation:
    """One citation from a pattern match, carrying the line range the match names."""
    start = int(match.group(2))
    end = int(match.group(3)) if match.group(3) else start
    return Citation(document, line_number, written, match.group(1), start, end)


def collect_citations(document: Document) -> list[Citation]:
    """Every routine and path citation of a document, in document order."""
    citations: list[Citation] = []
    for line_number, line in enumerate(document.lines, 1):
        routine_spans: list[tuple[int, int]] = []
        for match in ROUTINE_CITATION.finditer(line):
            routine_spans.append((match.start(), match.end()))
            citations.append(
                citation_at(match, document.path, line_number, match.group(0))
            )
        # A citation written as a whole inline code span is taken as that span reads, so a
        # path holding spaces -- blitzy/documentation/Project Guide - <id>.md:195 -- is one
        # citation and not the trailing .md token the path pattern can only see.  The
        # narrower match that pattern finds inside the same span is dropped below, so no
        # citation is reported twice.
        span_citations: list[tuple[int, int]] = []
        for span_start, span_end in code_spans(line):
            span_text = line[span_start:span_end]
            width = len(span_text) - len(span_text.lstrip("`"))
            written = span_text[width : len(span_text) - width]
            match = SPAN_CITATION.fullmatch(written)
            if match is None:
                continue
            span_citations.append((span_start, span_end))
            citations.append(citation_at(match, document.path, line_number, written))
        covered = routine_spans + span_citations
        for match in PATH_CITATION.finditer(line):
            if any(
                span_start < match.end() and match.start() < span_end
                for span_start, span_end in covered
            ):
                continue
            citations.append(
                citation_at(match, document.path, line_number, match.group(0))
            )
    return citations


def walk_tree(root: str) -> Iterator[tuple[str, list[str]]]:
    """Yield every directory under ``root`` with the regular files it holds.

    The tree is indexed as it presents itself: a symbolic link to a directory is walked, so
    a root that mirrors the checkout through links grades as the tree it mirrors, and a
    symbolic link to a regular file counts as that file.  A cycle cannot hang the walk: the
    identity (device and inode) of every directory on the current branch is remembered and
    never re-entered, so a link back to an ancestor stops there while two different links to
    the same directory on different branches are both indexed.  The names in
    ``INDEX_SKIP_DIRECTORIES`` are never entered, and a directory that cannot be listed
    raises :class:`CheckerError` naming it relative to ``root`` and the OS error, rather
    than indexing less than the tree holds.
    """
    pending: list[tuple[str, tuple[tuple[int, int], ...]]] = [(root, ())]
    while pending:
        directory, branch = pending.pop()
        try:
            status = os.stat(directory)
            with os.scandir(directory) as scan:
                entries = sorted(
                    (
                        entry.name,
                        entry.is_dir(follow_symlinks=True),
                        entry.is_file(follow_symlinks=True),
                    )
                    for entry in scan
                )
        except OSError as error:
            fail(
                f"{relative(root, directory)}: cannot be listed: "
                f"{error.strerror or error}"
            )
        identity = (status.st_dev, status.st_ino)
        if identity in branch:
            continue
        branch = branch + (identity,)
        filenames: list[str] = []
        subdirectories: list[str] = []
        for name, is_directory, is_file in entries:
            if is_directory:
                if name not in INDEX_SKIP_DIRECTORIES:
                    subdirectories.append(os.path.join(directory, name))
            elif is_file:
                filenames.append(name)
        yield directory, filenames
        # Last first, so the walk visits each directory's subdirectories in name order.
        for path in reversed(subdirectories):
            pending.append((path, branch))


@dataclass
class Resolver:
    """Resolve a cited name to a repository-relative file, never guessing between two."""

    root: str
    _routines: dict[str, list[str]] | None = None
    _basenames: dict[str, list[str]] | None = None
    _tree: list[tuple[str, list[str]]] | None = None

    def tree(self) -> list[tuple[str, list[str]]]:
        """Every directory of the checkout with its files, walked once for both indexes."""
        if self._tree is None:
            self._tree = list(walk_tree(self.root))
        return self._tree

    def routine_index(self) -> dict[str, list[str]]:
        """Basename to path for every ``Packages/**/Routines/*.m`` file."""
        if self._routines is None:
            index: dict[str, list[str]] = {}
            packages = os.path.join(self.root, PACKAGES_DIRNAME)
            if os.path.isdir(packages):
                prefix = PACKAGES_DIRNAME + "/"
                for directory, filenames in self.tree():
                    if os.path.basename(directory) != ROUTINE_FOLDER:
                        continue
                    if not relative(self.root, directory).startswith(prefix):
                        continue
                    for name in filenames:
                        if not name.endswith(ROUTINE_SUFFIX):
                            continue
                        index.setdefault(name, []).append(
                            relative(self.root, os.path.join(directory, name))
                        )
            for paths in index.values():
                paths.sort()
            self._routines = index
        return self._routines

    def basename_index(self) -> dict[str, list[str]]:
        """Basename to path for every file of the checkout, minus build and VCS trees."""
        if self._basenames is None:
            index: dict[str, list[str]] = {}
            for directory, filenames in self.tree():
                for name in filenames:
                    index.setdefault(name, []).append(
                        relative(self.root, os.path.join(directory, name))
                    )
            for paths in index.values():
                paths.sort()
            self._basenames = index
        return self._basenames

    def inside(self, name: str) -> str | None:
        """An absolute path for a name inside the checkout, or None when it escapes it."""
        if not name or name.startswith("/"):
            return None
        root = os.path.normpath(self.root)
        candidate = os.path.normpath(os.path.join(root, *name.split("/")))
        if candidate != root and not candidate.startswith(root + os.sep):
            return None
        return candidate

    def resolve(self, target: str) -> tuple[str | None, str]:
        """Resolve a cited name; return the path found, or None and why it could not be."""
        if target.endswith(ROUTINE_SUFFIX):
            hits = self.routine_index().get(target, [])
            if not hits:
                return None, (
                    f"no {ROUTINE_GLOB_FOLDER}/**/{ROUTINE_FOLDER}/"
                    f"{target} routine file exists"
                )
            if len(hits) > 1:
                return None, (
                    f"ambiguous routine name: {len(hits)} files named {target} "
                    f"({', '.join(hits[:3])})"
                )
            return hits[0], ""
        candidate = self.inside(target)
        if candidate is not None and os.path.isfile(candidate):
            return relative(self.root, candidate), ""
        basename = target.rsplit("/", 1)[-1]
        hits = self.basename_index().get(basename, [])
        if not hits:
            return None, f"neither {target} nor any file named {basename} exists"
        if len(hits) > 1:
            return None, (
                f"ambiguous name: {len(hits)} files are named {basename} "
                f"({', '.join(hits[:3])})"
            )
        return hits[0], ""


def read_lines_at(path: str, wanted: set[int]) -> dict[int, bytes]:
    """Stream a file once and return the raw text of the requested line numbers."""
    if not wanted:
        return {}
    highest = max(wanted)
    found: dict[int, bytes] = {}
    with open(path, "rb") as handle:
        for number, raw in enumerate(handle, 1):
            if number > highest:
                break
            if number in wanted:
                found[number] = raw
    return found


def check_citations(documents: Documents) -> CheckOutcome:
    """Check 3: every cited file exists, and every cited line holds text."""
    outcome = CheckOutcome("3", noun="citation")
    resolver = Resolver(documents.root)
    resolved: dict[str, list[Citation]] = {}
    unresolved: list[tuple[Citation, str]] = []
    with_citations = 0

    for document in documents.graded():
        citations = collect_citations(document)
        if not citations:
            outcome.add(
                document.path,
                None,
                RESULT_SKIP,
                "no routine.m:line or path:line citation found",
            )
            continue
        with_citations += 1
        for citation in citations:
            outcome.examined += 1
            path, problem = resolver.resolve(citation.target)
            if path is None:
                unresolved.append((citation, problem))
            else:
                resolved.setdefault(path, []).append(citation)

    contents: dict[str, dict[int, bytes]] = {}
    for path in sorted(resolved):
        wanted: set[int] = set()
        for citation in resolved[path]:
            wanted.add(citation.start)
            wanted.add(citation.end)
        try:
            contents[path] = read_lines_at(
                os.path.join(documents.root, *path.split("/")), wanted
            )
        except OSError as error:
            contents[path] = {}
            error_message = error.strerror or str(error)
            for citation in resolved[path]:
                outcome.add(
                    citation.document,
                    citation.document_line,
                    RESULT_FAIL,
                    f"{citation.written}: {path} cannot be read: {error_message}",
                )
            resolved[path] = []

    for citation, problem in unresolved:
        outcome.add(
            citation.document,
            citation.document_line,
            RESULT_FAIL,
            f"{citation.written}: {problem}",
        )

    for path in sorted(resolved):
        found = contents.get(path, {})
        for citation in resolved[path]:
            defects: list[str] = []
            for number in sorted({citation.start, citation.end}):
                if number < 1:
                    defects.append(f"line {number} is not a line number")
                    continue
                raw = found.get(number)
                if raw is None:
                    defects.append(f"line {number} is beyond the end of the file")
                elif not raw.strip():
                    defects.append(f"line {number} is empty")
            if defects:
                outcome.add(
                    citation.document,
                    citation.document_line,
                    RESULT_FAIL,
                    f"{citation.written} -> {path}: {'; '.join(defects)}",
                )
            else:
                outcome.add(
                    citation.document,
                    citation.document_line,
                    RESULT_PASS,
                    f"{citation.written} -> {path}, every cited line non-empty",
                )

    outcome.note = (
        f"{with_citations} documents carry citations; each cited file streamed once; "
        "run records not graded"
    )
    return outcome


def check_tags(documents: Documents) -> CheckOutcome:
    """Check 4: every row of every ``Tag`` table carries one of the three tags."""
    outcome = CheckOutcome("4", noun="Tag table")
    for document in documents.graded():
        tagged_tables = 0
        for table in iter_tables(document):
            column = tag_column(table)
            if column is None:
                continue
            tagged_tables += 1
            outcome.examined += 1
            offenders = 0
            for line_number, cells in table.rows:
                value = normalise_tag(cells[column]) if column < len(cells) else ""
                if value in TAG_VALUES:
                    continue
                offenders += 1
                shown = value if value else "<blank>"
                outcome.add(
                    document.path,
                    line_number,
                    RESULT_FAIL,
                    f"tag cell reads {shown!r}; expected VERIFIED, INFERRED or "
                    "NOT VERIFIED",
                )
            if not offenders:
                outcome.add(
                    document.path,
                    table.header_line,
                    RESULT_PASS,
                    f"Tag column {column + 1}: all {len(table.rows)} rows carry "
                    "a valid tag",
                )
        if not tagged_tables:
            outcome.add(
                document.path, None, RESULT_SKIP, "no table with a Tag column"
            )
    outcome.note = "a document with no Tag table is not a failure"
    return outcome


def recount_repository(root: str) -> tuple[dict[str, int] | None, str]:
    """Recount the seven figures from ``Packages.csv`` and ``Packages/`` alone."""
    registry_path = os.path.join(root, REGISTRY_FILENAME)
    if not os.path.isfile(registry_path):
        return None, f"{REGISTRY_FILENAME} is missing"
    package_names: set[str] = set()
    directory_names: set[str] = set()
    try:
        with open(
            registry_path, "r", encoding="utf-8-sig", errors="replace", newline=""
        ) as handle:
            reader = csv.reader(handle)
            header = next(reader, None)
            if header is None or tuple(header) != REGISTRY_HEADER:
                return None, f"{REGISTRY_FILENAME} header is not the documented one"
            for row in reader:
                if not row or all(not value.strip() for value in row):
                    continue
                padded = list(row) + [""] * (len(REGISTRY_HEADER) - len(row))
                if padded[0].strip():
                    package_names.add(padded[0].strip())
                if padded[1].strip():
                    directory_names.add(padded[1].strip())
    except (OSError, csv.Error) as error:
        return None, f"{REGISTRY_FILENAME} cannot be read: {error}"

    packages_root = os.path.join(root, PACKAGES_DIRNAME)
    if not os.path.isdir(packages_root):
        return None, f"{PACKAGES_DIRNAME}/ is missing"
    package_directories = 0
    routines_directories = 0
    routine_files = 0
    lines_of_m = 0
    global_exports = 0
    try:
        with os.scandir(packages_root) as entries:
            package_entries = sorted(
                entry.name for entry in entries if entry.is_dir()
            )
        for name in package_entries:
            package_directories += 1
            routines_dir = os.path.join(packages_root, name, ROUTINES_DIRNAME)
            if os.path.isdir(routines_dir):
                routines_directories += 1
                with os.scandir(routines_dir) as entries:
                    routines = sorted(
                        entry.path
                        for entry in entries
                        if entry.is_file() and entry.name.endswith(ROUTINE_SUFFIX)
                    )
                routine_files += len(routines)
                for path in routines:
                    lines_of_m += count_lines(path)
            globals_dir = os.path.join(packages_root, name, GLOBALS_DIRNAME)
            if os.path.isdir(globals_dir):
                with os.scandir(globals_dir) as entries:
                    global_exports += sum(
                        1
                        for entry in entries
                        if entry.is_file()
                        and entry.name.endswith(GLOBAL_EXPORT_SUFFIX)
                    )
    except OSError as error:
        return None, f"{PACKAGES_DIRNAME}/ cannot be read: {error.strerror or error}"

    return {
        "package_names": len(package_names),
        "directory_names": len(directory_names),
        "package_directories": package_directories,
        "routines_directories": routines_directories,
        "routine_files": routine_files,
        "lines_of_m": lines_of_m,
        "global_exports": global_exports,
    }, ""


def check_recount(documents: Documents) -> CheckOutcome:
    """Check 5: artifact 01 states the seven figures this checker recounts itself."""
    outcome = CheckOutcome("5", noun="figure")
    document = documents.get(ARTIFACT_ONE)
    if document is None:
        outcome.add(ARTIFACT_ONE, None, RESULT_SKIP, "absent at this commit")
        return outcome
    values, problem = recount_repository(documents.root)
    if values is None:
        outcome.examined = len(RECOUNT_METRICS)
        outcome.add(
            ARTIFACT_ONE, None, RESULT_FAIL, f"the recount cannot run: {problem}"
        )
        return outcome
    text = document.text()
    for metric, description in RECOUNT_METRICS:
        outcome.examined += 1
        value = values[metric]
        if states_number(text, value):
            outcome.add(
                ARTIFACT_ONE, None, RESULT_PASS, f"{description}: {value:,} stated"
            )
        else:
            outcome.add(
                ARTIFACT_ONE,
                None,
                RESULT_FAIL,
                f"{description}: recounted {value:,}, but the document does not state it",
            )
    outcome.note = "recounted from Packages.csv and Packages/, never from a committed CSV"
    return outcome


@dataclass(frozen=True)
class CsvInput:
    """One measured CSV, read whole, with its rows keyed by column name."""

    path: str
    columns: tuple[str, ...]
    rows: tuple[dict[str, str], ...]


def load_csv(root: str, path: str, required: Sequence[str]) -> CsvInput:
    """Read a check-6 input, failing the run closed when it is missing or unparsable."""
    absolute = os.path.join(root, *path.split("/"))
    if not os.path.isfile(absolute):
        fail(f"required input {path} is missing")
    rows: list[dict[str, str]] = []
    try:
        with open(
            absolute, "r", encoding="utf-8-sig", errors="replace", newline=""
        ) as handle:
            reader = csv.DictReader(handle)
            raw_columns = reader.fieldnames
            if raw_columns is None:
                fail(f"required input {path} holds no header row")
            columns = tuple(name.strip() for name in raw_columns)
            absent = [name for name in required if name not in columns]
            if absent:
                fail(f"required input {path} lacks the column(s) {', '.join(absent)}")
            for row in reader:
                if not row:
                    continue
                rows.append(
                    {
                        (key or "").strip(): (value or "").strip()
                        for key, value in row.items()
                    }
                )
    except csv.Error as error:
        fail(f"required input {path} cannot be parsed: {error}")
    except OSError as error:
        fail(f"required input {path} cannot be read: {error.strerror or error}")
    return CsvInput(path, columns, tuple(rows))


def check_coverage(documents: Documents) -> CheckOutcome:
    """Check 6: options accounted for in artifact 04, and the two entry-point sets equal."""
    outcome = CheckOutcome("6", noun="option")
    options = load_csv(documents.root, OPTIONS_CSV, OPTIONS_REQUIRED_COLUMNS)
    closures = load_csv(documents.root, CLOSURES_CSV, CLOSURES_REQUIRED_COLUMNS)

    covered = [
        row
        for row in options.rows
        if (row.get("type") or "").strip() in COVERED_OPTION_TYPES
    ]
    document = documents.get(FUNCTIONAL_SPEC)
    if document is None:
        outcome.add(FUNCTIONAL_SPEC, None, RESULT_SKIP, "absent at this commit")
    else:
        wanted = {(row.get("ien") or "").strip() for row in covered}
        stated: dict[str, list[int]] = {}
        for line_number, line in enumerate(document.lines, 1):
            if not line:
                continue
            for match in re.finditer(r"[0-9]+", line):
                token = match.group(0)
                if token in wanted:
                    stated.setdefault(token, []).append(line_number)
        for row in covered:
            outcome.examined += 1
            ien = (row.get("ien") or "").strip()
            if not ien:
                outcome.add(
                    OPTIONS_CSV,
                    None,
                    RESULT_FAIL,
                    f"an option row of type {row.get('type')!r} carries no ien",
                )
                continue
            places = stated.get(ien, [])
            if not places:
                outcome.add(
                    FUNCTIONAL_SPEC,
                    None,
                    RESULT_FAIL,
                    f"option {ien} of type {row.get('type')} is not stated in the document",
                )
                continue
            marked = next(
                (
                    number
                    for number in places
                    if ACCESS_MARKER.search(document.lines[number - 1])
                ),
                None,
            )
            if marked is None:
                outcome.add(
                    FUNCTIONAL_SPEC,
                    places[0],
                    RESULT_FAIL,
                    f"option {ien} of type {row.get('type')} is stated without a "
                    "read-only or writing marker",
                )
            else:
                outcome.add(
                    FUNCTIONAL_SPEC,
                    marked,
                    RESULT_PASS,
                    f"option {ien} of type {row.get('type')} stated with an access marker",
                )

    option_points = {
        (row.get("entry_point") or "").strip() for row in options.rows
    } - {""}
    closure_points = {
        (row.get("entry_point") or "").strip() for row in closures.rows
    } - {""}
    missing = sorted(option_points - closure_points)
    extra = sorted(closure_points - option_points)
    for point in missing:
        outcome.add(
            CLOSURES_CSV,
            None,
            RESULT_FAIL,
            f"entry point {point!r} is in options.csv but not in closures.csv",
        )
    for point in extra:
        outcome.add(
            OPTIONS_CSV,
            None,
            RESULT_FAIL,
            f"entry point {point!r} is in closures.csv but not in options.csv",
        )
    if not missing and not extra:
        outcome.add(
            CLOSURES_CSV,
            None,
            RESULT_PASS,
            f"entry points match: {len(option_points)} in options.csv and "
            f"{len(closure_points)} in closures.csv",
        )
    outcome.note = (
        f"{len(covered)} options of type R or A; entry points: {len(option_points)} in "
        f"options.csv, {len(closure_points)} in closures.csv"
    )
    return outcome


DIGIT = re.compile(r"\d")


def figures_in(text: str) -> Iterator[str]:
    """Every figure of four digits or more in a text, separators removed."""
    if not text or DIGIT.search(text) is None:
        return
    normalised = re.sub(r"(?<=\d),(?=\d)", "", text) if "," in text else text
    for match in re.finditer(r"\d+", normalised):
        digits = match.group(0)
        if len(digits) >= FIGURE_THRESHOLD:
            yield digits


def figures_of(line: str) -> list[tuple[str, int, int]]:
    """Every figure of four digits or more in a document line, with its span in the line."""
    found: list[tuple[str, int, int]] = []
    for match in FIGURE_TOKEN.finditer(line):
        digits = match.group(0).replace(",", "")
        if len(digits) >= FIGURE_THRESHOLD:
            found.append((digits, match.start(), match.end()))
    return found


def measurement_csv_figures(root: str) -> dict[str, set[str]]:
    """Every figure each committed measurement CSV holds, keyed by the CSV's file name.

    The checker's own report is excluded, because it quotes every figure it grades and would
    otherwise back all of them.
    """
    csv_figures: dict[str, set[str]] = {}
    for directory_path in ALLOWLIST_CSV_DIRECTORIES:
        directory = os.path.join(root, *directory_path.split("/"))
        if not os.path.isdir(directory):
            continue
        for name in sorted(os.listdir(directory)):
            if name == ALLOWLIST_REPORT_EXCLUSION or not name.endswith(".csv"):
                continue
            path = os.path.join(directory, name)
            if not os.path.isfile(path):
                continue
            held: set[str] = set()
            try:
                with open(
                    path, "r", encoding="utf-8-sig", errors="replace", newline=""
                ) as handle:
                    for row in csv.reader(handle):
                        for cell in row:
                            held.update(figures_in(cell))
            except (OSError, csv.Error):
                continue
            csv_figures.setdefault(name, set()).update(held)
    return csv_figures


def span_content(line: str, span: tuple[int, int]) -> str:
    """The text an inline code span holds, its backtick delimiters and padding removed."""
    start, end = span
    return line[start:end].strip("`").strip()


def occupies(spans: Sequence[tuple[int, int]], start: int, end: int) -> bool:
    """True when the span between ``start`` and ``end`` lies inside one of ``spans``."""
    return any(span_start < end and start < span_end for span_start, span_end in spans)


def code_spans(line: str) -> list[tuple[int, int]]:
    """The spans of the inline code runs on a line, paired by backtick width."""
    runs = [(match.start(), match.end()) for match in re.finditer(r"`+", line)]
    spans: list[tuple[int, int]] = []
    index = 0
    while index + 1 < len(runs):
        start, end = runs[index]
        width = end - start
        for later in range(index + 1, len(runs)):
            if runs[later][1] - runs[later][0] == width:
                spans.append((start, runs[later][1]))
                index = later + 1
                break
        else:
            break
    return spans


def citation_spans(line: str) -> list[tuple[int, int]]:
    """The spans of the routine and path citations on a line."""
    spans = [(match.start(), match.end()) for match in ROUTINE_CITATION.finditer(line)]
    for match in PATH_CITATION.finditer(line):
        if any(start < match.end() and match.start() < end for start, end in spans):
            continue
        spans.append((match.start(), match.end()))
    return spans


def version_form(token: str) -> bool:
    """True when a token is a dotted version, a digest, an image tag or a date."""
    return any(
        pattern.search(token) is not None
        for pattern in (DOTTED_VERSION, HEX_DIGEST, DIGEST_PREFIX, IMAGE_TAG, ISO_DATE)
    )


def token_around(line: str, start: int, end: int) -> str:
    """The whitespace-delimited token that holds a figure."""
    left = start
    while left > 0 and not line[left - 1].isspace():
        left -= 1
    right = end
    while right < len(line) and not line[right].isspace():
        right += 1
    return line[left:right]


def table_evidence(document: Document) -> tuple[dict[int, str], set[int]]:
    """Per line: the Tag cell of a table row, and every line that is a table row."""
    tag_by_line: dict[int, str] = {}
    table_lines: set[int] = set()
    for table in iter_tables(document):
        column = tag_column(table)
        for line_number, cells in table.rows:
            table_lines.add(line_number)
            if column is not None:
                tag_by_line[line_number] = (
                    normalise_tag(cells[column]) if column < len(cells) else ""
                )
    return tag_by_line, table_lines


def check_figures(documents: Documents) -> CheckOutcome:
    """Check 7: every figure of four digits or more is backed or exempt, class by class."""
    outcome = CheckOutcome("7", noun="figure")
    csv_figures = measurement_csv_figures(documents.root)
    backed: set[str] = set()
    for held in csv_figures.values():
        backed |= held
    class_totals: dict[str, int] = {identifier: 0 for identifier, _ in EXEMPTION_CLASSES}
    class_labels = dict(EXEMPTION_CLASSES)

    for document in documents.graded():
        tag_by_line, table_lines = table_evidence(document)
        class_counts: dict[str, int] = {}
        class_examples: dict[str, tuple[int, str]] = {}
        unbacked = 0
        examined = 0
        for line_number, line in enumerate(document.lines, 1):
            figures = figures_of(line)
            if not figures:
                continue
            fenced = document.fenced[line_number - 1]
            codes = code_spans(line)
            cites = citation_spans(line)
            # A span holding only a colon and line numbers continues the citation the line
            # already carries, so it is exempt as a citation and only on such a line.
            continuations = (
                [
                    span
                    for span in codes
                    if CITATION_CONTINUATION.fullmatch(span_content(line, span))
                ]
                if cites
                else []
            )
            # A span holding a path, a command or a digest is quoted text; one holding
            # nothing but a quantity is styled, and that styling supports nothing.
            verbatim = [
                span
                for span in codes
                if BARE_QUANTITY.fullmatch(span_content(line, span)) is None
            ]
            links = [
                (match.start(1), match.end(1))
                for match in MARKDOWN_LINK_TARGET.finditer(line)
            ]
            named_csvs = [
                csv_figures[match.group(0).rsplit("/", 1)[-1]]
                for match in CSV_NAME.finditer(line)
                if match.group(0).rsplit("/", 1)[-1] in csv_figures
            ]
            is_table_row = line_number in table_lines
            tag_value = tag_by_line.get(line_number, "")
            for digits, start, end in figures:
                examined += 1
                identifier = ""
                if occupies(cites, start, end) or occupies(continuations, start, end):
                    identifier = "b"
                elif occupies(links, start, end):
                    identifier = "g"
                elif version_form(token_around(line, start, end)):
                    identifier = "e"
                elif tag_value in TAG_VALUES[1:]:
                    identifier = "c"
                elif BACKING_TAG.search(line) is not None:
                    identifier = "d"
                elif is_table_row and any(digits in held for held in named_csvs):
                    identifier = "h"
                elif digits in backed:
                    identifier = "f"
                elif fenced or occupies(verbatim, start, end):
                    identifier = "a"
                if not identifier:
                    unbacked += 1
                    outcome.add(
                        document.path,
                        line_number,
                        RESULT_FAIL,
                        f"figure {digits} is neither in a committed measurement nor tagged "
                        "INFERRED or NOT VERIFIED nor given its derivation",
                    )
                    continue
                class_counts[identifier] = class_counts.get(identifier, 0) + 1
                class_totals[identifier] = class_totals.get(identifier, 0) + 1
                class_examples.setdefault(identifier, (line_number, digits))
        outcome.examined += examined
        for identifier, _description in EXEMPTION_CLASSES:
            count = class_counts.get(identifier, 0)
            if not count:
                continue
            line_number, example = class_examples[identifier]
            outcome.add(
                document.path,
                line_number,
                RESULT_PASS,
                f"exemption ({identifier}) {class_labels[identifier]}: {count} figure(s), "
                f"e.g. {example}",
            )
        if not unbacked:
            outcome.add(
                document.path,
                None,
                RESULT_PASS,
                f"{examined} figure(s) examined, every one backed or exempt",
            )

    order = ",".join(identifier for identifier, _description in EXEMPTION_CLASSES)
    counts = " ".join(
        f"{identifier}{class_totals[identifier]}"
        for identifier, _description in EXEMPTION_CLASSES
    )
    # The note shares the 200-character detail limit with the summary's own counts, so the
    # class order and the rule come before the per-class counts: a report cut short loses
    # digits from the counts and never the order it grades by.
    outcome.note = (
        f"order {order}; a code span no earlier class explains fails; counts {counts}"
    )
    return outcome


def validate_whitelist() -> None:
    """Require the whitelist to be exactly the eight Step 2 and 24 Part 1 artifacts."""
    artifacts = 0
    indexes = 0
    for folder in DOCUMENT_FOLDERS:
        for name in EXPECTED_NAMES[folder]:
            if name == INDEX_NAME:
                indexes += 1
            else:
                artifacts += 1
    if artifacts != ARTIFACT_TOTAL or indexes != INDEX_TOTAL:
        fail(
            f"the whitelist holds {artifacts} artifacts and {indexes} indexes; expected "
            f"{ARTIFACT_TOTAL} and {INDEX_TOTAL} ({DOCUMENT_TOTAL} documents)"
        )


def resolve_root(argv: Sequence[str]) -> str:
    """Validate the argument and the two document folders; nothing runs without them."""
    if len(argv) != 2:
        fail("usage: <repository root>")
    root = argv[1]
    # The root is caller text, so both diagnostics below render it with its repr: a
    # newline, carriage return or escape byte then prints escaped, and can neither
    # forge a second line in the operator's log nor reach the terminal raw.
    if not os.path.isdir(root):
        fail(f"input root is not a directory: {root!r}")
    # One normalisation, here: a bare "." stays "." under normpath, so a root-relative name
    # joined to it never carried the separator Resolver.inside() tests for.  Every consumer
    # below takes this absolute root, and relative() turns what it reports back into a
    # repository-relative path, so the report depends on the tree and not on the spelling.
    root = os.path.abspath(root)
    validate_whitelist()
    if not any(
        os.path.isdir(os.path.join(root, *folder.split("/")))
        for folder in DOCUMENT_FOLDERS
    ):
        folders = " or ".join(f"{folder}/" for folder in DOCUMENT_FOLDERS)
        fail(f"neither {folders} exists under {root!r}")
    return root


def run_checks(documents: Documents) -> list[CheckOutcome]:
    """Run the seven checks in their fixed order and return one outcome per check."""
    outcomes = [
        check_names(documents),
        check_opening_block(documents),
        check_citations(documents),
        check_tags(documents),
        check_recount(documents),
        check_coverage(documents),
        check_figures(documents),
    ]
    if tuple(outcome.check for outcome in outcomes) != CHECKS:
        fail("the checks did not run in their fixed order")
    return outcomes


def main(argv: Sequence[str]) -> int:
    """Grade the documents, publish the report and return the process exit status."""
    try:
        root = resolve_root(argv)
        outcomes = run_checks(Documents(root))
        written = write_report(root, outcomes)
    except CheckerError as error:
        sys.stderr.write(f"{PROGRAM}: {error}\n")
        return 2
    except OSError as error:
        sys.stderr.write(f"{PROGRAM}: {error.strerror or error}\n")
        return 2

    counts = {result: 0 for result in RESULTS}
    for outcome in outcomes:
        for row in outcome.rows:
            counts[row.result] = counts.get(row.result, 0) + 1
    citations = next(
        (outcome.examined for outcome in outcomes if outcome.check == "3"), 0
    )
    total = counts[RESULT_PASS] + counts[RESULT_FAIL] + counts[RESULT_SKIP]
    print(
        f"{REPORT_FILENAME}: {len(outcomes)} checks, {total} rows "
        f"({counts[RESULT_PASS]} {RESULT_PASS}, {counts[RESULT_FAIL]} {RESULT_FAIL}, "
        f"{counts[RESULT_SKIP]} {RESULT_SKIP}), {citations} citations checked -> {written}"
    )
    for outcome in outcomes:
        summary = outcome.summary_row()
        print(
            f"check {outcome.check} {CHECK_NAMES[outcome.check]}: {summary.result} - "
            f"{redact(summary.detail)}"
        )
    return 1 if counts[RESULT_FAIL] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
