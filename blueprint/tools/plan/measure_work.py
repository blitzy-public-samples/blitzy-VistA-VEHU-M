#!/usr/bin/env python3
"""Partition the classified IFCAP options into work packages and write ``work.csv``.

This script owns one measured dimension: the work packages the work breakdown structure, the
engineering backlog and the pricing artifact schedule and price.  It writes
``blueprint/tools/plan/work.csv`` and nothing else, so those three artifacts read one partition
instead of each deriving its own.  It runs after ``measure_tiers.py``, because the population it
partitions is exactly the option rows that script classifies.

Population
----------
Exactly the ``row_kind=OPTION`` rows of ``blueprint/tools/plan/tiers.csv`` -- 619 type-R IFCAP
options at base commit 3c2d715.  ``blueprint/understand/data/options.csv`` is read for two
things only: the option's registered entry routine (``entry_routine``) and, where ``tiers.csv``
holds no name, its display name.  It is never the population, so an option absent from
``tiers.csv`` cannot enter a work package, and the population is not re-measured here (CC-4:
the tier classification is ``tiers.csv``'s dimension and is copied, not recomputed).

The family rule
---------------
Each option is placed in exactly one work package by the first rule that applies.

1. ``entry_routine_family`` -- the option's exercised-closure root routine, taken from the
   registered entry routine ``options.csv`` records for it.  Its four-character prefix is the
   family key when it begins ``PRC`` or ``PRX`` (``EN3^PRCHRPT`` -> ``PRCH``).  Where the file
   does not carry the option, or cannot be used at all, the closure list head stands in for the
   registered entry routine and the row carries ``closure_head_family`` instead, so a degraded
   partition never states that the registered entry routine decided the row.
2. ``option_name_family`` -- otherwise the first whitespace-delimited token of the option name,
   when that token begins ``PRC`` or ``PRX`` and is at least four characters (``PRCAC WAIVED
   PART`` -> ``PRCA``).
3. ``catch_all`` -- otherwise ``PRC-OTHER``, for an option whose entry point lives in another
   package (``PRCAC TR DECREASE`` enters ``DECREASE^RCBEADJ`` in Accounts Receivable) or whose
   name carries no ``PRC``/``PRX`` token.
4. ``WP-IFCAP-UNASSIGNED`` and a ``row_kind=UNASSIGNED`` row -- reserved for an option row whose
   IEN is empty, which no rule above can place.  It never fires on this tree; it exists so that a
   genuinely unplaceable row is visible rather than dropped.

Why the registered entry routine is the root routine
----------------------------------------------------
``tiers.csv`` lists each option's exercised closure alphabetically, so the closure's first entry
is the alphabetically first utility rather than its root: ``PRCFSITE`` (the site-context
wrapper) appears in most closures and sorts first in almost all of them.  Reading rule 1 off
that list head would put 279 of the 619 options in ``PRCF`` and only 50 in ``PRCH``, an artifact
of sort order rather than of the source.  The option's registered entry routine -- ``EN3^PRCHRPT``
for option 1901, so the reference option lands in ``PRCH`` -- gives the partition that matches
the routine census ``measure_inventory.py`` measures for the same prefixes (``PRCH`` 538 files,
``PRCP`` 384, ``PRCF`` 193, ``PRCS`` 152).  The closure list head is used only when
``options.csv`` does not carry the option, so the script still partitions without that optional
input; a family read from it is stamped ``closure_head_family``, never ``entry_routine_family``,
and an ``options.csv`` that exists but cannot be used also puts one warning line on stderr naming
the file and that fallback.

Work-package ids are ``WP-IFCAP-<family>``.  A package is named from its family key alone: the
most frequent second word is a numeric or abbreviated token in several families -- ``1358`` in
``PRC1``, ``CS`` in ``PRCF``, ``NX`` in ``PRCN``, ``REC.DATE`` in ``PRCS`` -- and a label built
from one would assert a business meaning the source does not support.  Only packages holding at
least one option are written, so every row of ``work.csv`` is work; a ``PRC-OTHER`` package
appears only when an option lands there.

Tier composition
----------------
``tier1_options``, ``tier2_options`` and ``tier3_options`` count the tiers ``measure_tiers.py``
assigned, and those three are the only classes it assigns.  For every package the identity
``tier1_options + tier2_options + tier3_options = option_count`` therefore holds from the row
itself, and across packages the three columns sum to the ``TIER`` rows of ``tiers.csv``.

Lines of M
----------
An ``OPTION`` row copies ``closure_routine_count`` and ``lines_of_m`` from ``tiers.csv``, which
counts the exercised closure.  A ``PACKAGE`` row instead counts the distinct closure routines
over its options and sums their whole-file line counts, each taken from the package that owns the
routine: ``Packages/IFCAP/Routines`` for an IFCAP routine, and otherwise the ``Routines``
directory of the package whose file carries that name, found through the same name-to-package
index ``measure_tiers.py`` builds.  The whole-file count is the newline count, which equals
``wc -l`` because no routine file lacks a final newline (1,640 IFCAP files, 118,645 lines).  Each
file is read as bytes, so the count is a byte-level newline count and no file's encoding can stop
the run.  A closure routine with a file in no package directory at all is named in the package
``note`` and counted in neither the routine count nor the line sum, so the two stay consistent
with each other.  No closure routine at this commit is in that state.

Output contract
---------------
Columns, in order: ``row_kind,work_package_id,work_package_name,family_basis,option_ien,
option_name,tier,option_count,closure_routine_count,lines_of_m,tier1_options,tier2_options,
tier3_options,note``.  Rows: the ``OPTION`` rows sorted by numeric IEN, then the ``PACKAGE`` rows
sorted by work-package id, then any ``UNASSIGNED`` rows, then one ``TOTAL`` row whose
``option_count`` is the number of ``OPTION`` rows and whose note reads
``packages=<n> unassigned=<n>``.  Rows are written with ``\\n`` line endings, UTF-8, no
timestamps, no absolute paths and no locale-dependent ordering, so two runs over one tree produce
byte-identical files.  The file is written to a temporary file beside it and renamed only on
success, so a failure leaves no half measurement behind.

``family_basis`` states which input placed the row's option: ``entry_routine_family`` for a
family read from the option's registered entry routine, ``closure_head_family`` for one read from
the exercised closure's first routine, ``option_name_family`` for one read from the option's
leading name token, and ``catch_all`` for an option none of those place.  A ``PACKAGE`` row states
the basis most of its options carry.  An ``options.csv`` that exists but cannot be read, or whose
header lacks one of ``ien``, ``name`` or ``entry_routine``, is reported in one warning line on
stderr naming the file, the reason and the closure-list-head fallback, and the run continues,
because that file is optional enrichment; an absent ``options.csv`` is not reported, the closure
list head being then the only source the tree offers.

Failure behaviour is closed.  A missing or empty ``tiers.csv``, a header that differs from the
published columns, no ``OPTION`` rows, a duplicated option IEN, a tier value outside ``T1``,
``T2`` and ``T3`` -- on an ``OPTION`` row or on a ``TIER`` row -- a non-integer count on an
``OPTION`` row, or a missing ``Packages`` or ``Packages/IFCAP/Routines`` directory stops the run
with one line naming the input and a non-zero exit, and nothing is written: the citing artifacts
then read the dimension as ``NOT STARTED`` rather than as a guessed partition.  An upstream
aggregate that contradicts the population it aggregates does not stop the run, because every
count this script writes is derived from the ``OPTION`` rows themselves: each ``TIER`` row's
``option_count`` is held against the number of ``OPTION`` rows carrying that tier, and the
upstream ``TOTAL`` row's ``option_count``, closure-routine count and line count against what this
run reads and counts, with one warning line on stderr naming both figures for each disagreement.
A diagnosis and a warning render the control characters they carry escaped, so each stays on the
one line it is read as even where the argument or the upstream value it names carries a newline,
a carriage return or an escape sequence.
Standard library only; nothing is installed, imported or pinned.  No credential, secret or token
value is read, printed or written.
"""

import csv
import os
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.

PROGRAM = "measure_work.py"

# Inputs and the single output, named relative to the repository root given on the command line
# so that the committed CSV and every message stay portable.
TIERS_PATH = "blueprint/tools/plan/tiers.csv"
OPTIONS_PATH = "blueprint/understand/data/options.csv"
PACKAGES_DIR = "Packages"
IFCAP_ROUTINES_DIR = "Packages/IFCAP/Routines"
OUTPUT_PATH = "blueprint/tools/plan/work.csv"

# The columns this script requires of its upstream measurement, and the columns it publishes.
TIERS_HEADER = (
    "row_kind",
    "key",
    "name",
    "tier",
    "option_count",
    "closure_routine_count",
    "lines_of_m",
    "basis",
    "evidence",
    "verdict",
)
OPTIONS_COLUMNS = ("ien", "name", "entry_routine")
HEADER = (
    "row_kind",
    "work_package_id",
    "work_package_name",
    "family_basis",
    "option_ien",
    "option_name",
    "tier",
    "option_count",
    "closure_routine_count",
    "lines_of_m",
    "tier1_options",
    "tier2_options",
    "tier3_options",
    "note",
)
# Positions of the three quantities the summary line restates, read from the header itself so
# that the message and the columns cannot drift apart.
COLUMN_OPTION_COUNT = HEADER.index("option_count")
COLUMN_CLOSURE_ROUTINES = HEADER.index("closure_routine_count")
COLUMN_LINES_OF_M = HEADER.index("lines_of_m")

ROW_OPTION = "OPTION"
ROW_TIER = "TIER"
ROW_PACKAGE = "PACKAGE"
ROW_UNASSIGNED = "UNASSIGNED"
ROW_TOTAL = "TOTAL"

# The tier values measure_tiers.py assigns, one column each in the published row contract.
TIER_ONE = "T1"
TIER_TWO = "T2"
TIER_THREE = "T3"
TIER_VALUES = (TIER_ONE, TIER_TWO, TIER_THREE)

# The four bases an OPTION row can carry.
BASIS_ENTRY = "entry_routine_family"
BASIS_CLOSURE_HEAD = "closure_head_family"
BASIS_NAME = "option_name_family"
BASIS_CATCH_ALL = "catch_all"

PACKAGE_PREFIX = "WP-IFCAP-"
CATCH_ALL_FAMILY = "PRC-OTHER"
UNASSIGNED_PACKAGE = PACKAGE_PREFIX + "UNASSIGNED"
TOTAL_PACKAGE = "TOTAL"

# IFCAP registers PRC as its routine prefix (Packages.csv) and PRX as its second namespace; a
# family key is the first four characters of the routine or the option's leading token.
FAMILY_PREFIXES = ("PRC", "PRX")
FAMILY_WIDTH = 4

# Code points a diagnostic renders as \uNNNN: the two Unicode line separators and the bidi
# controls, which split or reorder a stderr line without being a C0, C1 or DEL control character.
UNICODE_CONTROLS = (0x200E, 0x200F, 0x2028, 0x2029, 0x202A, 0x202B, 0x202C, 0x202D, 0x202E,
                    0x2066, 0x2067, 0x2068, 0x2069)


class Fatal(Exception):
    """An input problem that stops the run before any output is written."""


def sanitise(text):
    """Render one diagnostic on exactly one line, escaping what could forge or reorder a line.

    A newline, a carriage return, every other C0 control and DEL, every C1 control and the
    Unicode line separators and bidi controls are written as the characters that name them, so a
    value taken from an argument or from an upstream CSV stays inside the line the diagnosis or
    the warning about it occupies.  Every other character passes through unchanged, so a benign
    message stays byte-identical to the one this script published before the escaping was added.
    """
    rendered = []
    for character in text:
        code = ord(character)
        if character == "\n":
            rendered.append("\\n")
        elif character == "\r":
            rendered.append("\\r")
        elif code < 0x20 or 0x7F <= code <= 0x9F:
            rendered.append(f"\\x{code:02x}")
        elif code in UNICODE_CONTROLS:
            rendered.append(f"\\u{code:04x}")
        else:
            rendered.append(character)
    return "".join(rendered)


class Option:
    """One ``row_kind=OPTION`` row of ``tiers.csv``, with what the partition and roll-ups need."""

    __slots__ = ("ien", "name", "tier", "closure", "closure_routine_count", "lines_of_m",
                 "entry_routine", "family", "basis")

    def __init__(self, ien, name, tier, closure, closure_routine_count, lines_of_m):
        self.ien = ien
        self.name = name
        self.tier = tier
        self.closure = closure
        self.closure_routine_count = closure_routine_count
        self.lines_of_m = lines_of_m
        self.entry_routine = ""
        self.family = ""
        self.basis = ""

    @property
    def work_package_id(self):
        """The work package this option belongs to."""
        return PACKAGE_PREFIX + self.family


def require_file(root, relative):
    """The absolute path of a required input, or a ``Fatal`` naming the missing file."""
    path = os.path.join(root, *relative.split("/"))
    if not os.path.isfile(path):
        raise Fatal(f"missing input file: {relative}")
    if os.path.getsize(path) == 0:
        raise Fatal(f"empty input file: {relative}")
    return path


def option_sort_key(option):
    """Numeric IEN order, with a non-numeric IEN after every numeric one and never by locale."""
    try:
        return (0, int(option.ien), "")
    except (TypeError, ValueError):
        return (1, 0, option.ien or "")


def read_tiers(root):
    """The option rows of ``tiers.csv``, validated, with its aggregate rows beside them."""
    path = require_file(root, TIERS_PATH)
    rows = []
    total = None
    try:
        with open(path, "r", encoding="utf-8", errors="replace", newline="") as handle:
            reader = csv.reader(handle)
            header = next(reader, None)
            if header is None:
                raise Fatal(f"empty input file: {TIERS_PATH}")
            if tuple(header) != TIERS_HEADER:
                raise Fatal(
                    f"malformed {TIERS_PATH}: header is not the published tier columns"
                )
            for record in reader:
                if not record:
                    continue
                if len(record) != len(TIERS_HEADER):
                    raise Fatal(
                        f"malformed {TIERS_PATH}: {len(record)} fields in a "
                        f"{len(TIERS_HEADER)}-column row"
                    )
                rows.append(dict(zip(TIERS_HEADER, record)))
    except csv.Error as error:
        raise Fatal(f"malformed {TIERS_PATH}: {error}")
    except OSError as error:
        raise Fatal(f"cannot read {TIERS_PATH}: {error.strerror or error}")

    options = []
    tiers = {}
    seen = {}
    for row in rows:
        kind = (row.get("row_kind") or "").strip()
        if kind == ROW_TOTAL:
            total = row
            continue
        if kind == ROW_TIER:
            tier = (row.get("key") or "").strip()
            if tier not in TIER_VALUES:
                raise Fatal(
                    f"malformed {TIERS_PATH}: TIER row {tier or '(empty)'} is not a published "
                    "tier"
                )
            tiers[tier] = (row.get("option_count") or "").strip()
            continue
        if kind != ROW_OPTION:
            continue
        ien = (row.get("key") or "").strip()
        tier = (row.get("tier") or "").strip()
        if tier not in TIER_VALUES:
            raise Fatal(
                f"malformed {TIERS_PATH}: option {ien or '(no IEN)'} carries tier "
                f"{tier or '(empty)'}"
            )
        closure = [
            name.strip() for name in (row.get("evidence") or "").split(";") if name.strip()
        ]
        option = Option(
            ien=ien,
            name=(row.get("name") or "").strip(),
            tier=tier,
            closure=sorted(set(closure)),
            closure_routine_count=_count(
                row.get("closure_routine_count"), ien, "closure_routine_count"
            ),
            lines_of_m=_count(row.get("lines_of_m"), ien, "lines_of_m"),
        )
        if not ien:
            options.append(option)
            continue
        if ien in seen:
            raise Fatal(f"malformed {TIERS_PATH}: duplicate option IEN {ien}")
        seen[ien] = option
        options.append(option)
    if not options:
        raise Fatal(f"malformed {TIERS_PATH}: no OPTION rows")
    return options, tiers, total


def _count(text, ien, column):
    """One integer count from ``tiers.csv``, or a ``Fatal`` naming the row and column."""
    value = (text or "").strip()
    try:
        return int(value)
    except (TypeError, ValueError):
        raise Fatal(
            f"malformed {TIERS_PATH}: option {ien or '(no IEN)'} has {column} "
            f"{value or '(empty)'}"
        )


def routine_basename(text):
    """A routine reference from the export or a closure list, reduced to its bare name.

    An entry point is written either as a bare routine name (``PRCHE1``) or as a tag and a
    routine (``EN3^PRCHRPT``), so only the part after the last ``^`` can be a routine.
    """
    value = (text or "").strip()
    if "^" in value:
        value = value.rsplit("^", 1)[1]
    return value.strip().lstrip("^").strip().upper()


def read_option_index(root):
    """Option IEN to its registered entry routine and display name, from ``options.csv``.

    The file is optional enrichment, never the population: where it is absent, unreadable or
    missing a column, the partition falls back to the closure list head and the option name, and
    no option is lost.  The second return value says which case it is: ``""`` when the file is
    used or is legitimately absent, and a phrase naming why an ``options.csv`` that does exist
    cannot be used, so the caller can warn about the degradation without restating this path
    logic.
    """
    path = os.path.join(root, *OPTIONS_PATH.split("/"))
    if not os.path.isfile(path):
        return {}, ""
    index = {}
    try:
        with open(path, "r", encoding="utf-8", errors="replace", newline="") as handle:
            reader = csv.DictReader(handle)
            columns = reader.fieldnames or ()
            absent = [column for column in OPTIONS_COLUMNS if column not in columns]
            if absent:
                return {}, "its header lacks the column(s) " + ", ".join(absent)
            for row in reader:
                ien = (row.get("ien") or "").strip()
                if not ien or ien in index:
                    continue
                index[ien] = (
                    routine_basename(row.get("entry_routine")),
                    (row.get("name") or "").strip(),
                )
    except OSError as error:
        return {}, f"it cannot be read: {error.strerror or error}"
    except csv.Error as error:
        return {}, f"it cannot be parsed: {error}"
    return index, ""


def family_of_name(name):
    """The family key the option's leading name token gives, or ``""``.

    The token must begin ``PRC`` or ``PRX`` and be at least four characters, so ``PRCAC`` gives
    ``PRCA`` while a package abbreviation such as ``RA`` gives nothing.
    """
    tokens = (name or "").split()
    if not tokens:
        return ""
    token = tokens[0].upper()
    if len(token) < FAMILY_WIDTH or token[:3] not in FAMILY_PREFIXES:
        return ""
    return token[:FAMILY_WIDTH]


def family_of_routine(routine):
    """The family key the routine's four-character prefix gives, or ``""``."""
    name = routine_basename(routine)
    if len(name) < FAMILY_WIDTH or name[:3] not in FAMILY_PREFIXES:
        return ""
    return name[:FAMILY_WIDTH]


def assign_family(option, index):
    """Apply the partition rule to one option: its family key and the basis that decided it."""
    entry, name = index.get(option.ien, ("", ""))
    if entry:
        option.entry_routine = entry
    if not option.name:
        option.name = name
    # The registered entry routine is the closure's root.  The closure list head is only a
    # fallback: tiers.csv stores the closure alphabetically, so its first entry is the
    # alphabetically first utility (PRCFSITE) rather than the routine the option enters at.  The
    # two are kept apart here so that the row's basis states which one decided it.
    if entry:
        root, root_basis = entry, BASIS_ENTRY
    elif option.closure:
        root, root_basis = option.closure[0], BASIS_CLOSURE_HEAD
    else:
        root, root_basis = "", ""
    family = family_of_routine(root)
    if family:
        option.family = family
        option.basis = root_basis
        return
    family = family_of_name(option.name)
    if family:
        option.family = family
        option.basis = BASIS_NAME
        return
    option.family = CATCH_ALL_FAMILY
    option.basis = BASIS_CATCH_ALL


def work_package_name(family):
    """The published label of a work package, derived from its family key alone."""
    if family == CATCH_ALL_FAMILY:
        return "IFCAP catch-all option family"
    if family == "UNASSIGNED":
        return "IFCAP option not placed by the family rules"
    return f"IFCAP {family} option family"


def package_index(root):
    """The package directory that holds each routine name, for every package in the export.

    The same name-to-package index ``measure_tiers.py`` builds, so a closure routine the
    classification reached in another package is counted from the file that produced it.  A name
    two package directories share resolves to the alphabetically first of them; the IFCAP
    directory is consulted before this index, so an IFCAP routine is always counted from IFCAP.
    """
    index = {}
    packages = os.path.join(root, *PACKAGES_DIR.split("/"))
    if not os.path.isdir(packages):
        raise Fatal(f"missing input directory: {PACKAGES_DIR}")
    for entry in sorted(os.listdir(packages)):
        directory = os.path.join(packages, entry, "Routines")
        if not os.path.isdir(directory):
            continue
        try:
            names = os.listdir(directory)
        except OSError:
            continue
        for filename in names:
            if filename.endswith(".m"):
                index.setdefault(filename[:-2], entry)
    return index


def routine_line_counts(root, wanted, packages):
    """Whole-file line counts for the closure routines, and the names with no file to count.

    Each routine is counted from the package that owns it: ``Packages/IFCAP/Routines`` for an
    IFCAP routine, and otherwise the ``Routines`` directory of the package ``packages`` maps the
    name to.  The count is the newline count, which equals ``wc -l`` because no routine file
    lacks a final newline.  Each file is read as bytes, so the count is a byte-level newline count
    and no file's encoding can stop the run.
    """
    directory = os.path.join(root, *IFCAP_ROUTINES_DIR.split("/"))
    if not os.path.isdir(directory):
        raise Fatal(f"missing input directory: {IFCAP_ROUTINES_DIR}")
    counts = {}
    missing = []
    for name in sorted(wanted):
        relative = f"{IFCAP_ROUTINES_DIR}/{name}.m"
        path = os.path.join(directory, name + ".m")
        if not os.path.isfile(path):
            package = packages.get(name)
            if package is None:
                missing.append(name)
                continue
            relative = f"{PACKAGES_DIR}/{package}/Routines/{name}.m"
            path = os.path.join(root, *relative.split("/"))
            if not os.path.isfile(path):
                missing.append(name)
                continue
        try:
            with open(path, "rb") as handle:
                counts[name] = handle.read().count(b"\n")
        except OSError as error:
            raise Fatal(f"cannot read {relative}: {error.strerror or error}")
    return counts, missing


def package_rows(options, counts, missing):
    """One ``PACKAGE`` row per work package, sorted by work-package id."""
    packages = {}
    for option in options:
        packages.setdefault(option.work_package_id, []).append(option)
    rows = []
    for package_id in sorted(packages):
        members = packages[package_id]
        closure = set()
        for option in members:
            closure.update(option.closure)
        counted = sorted(name for name in closure if name in counts)
        found_missing = sorted(name for name in closure if name in missing)
        tiers = {tier: 0 for tier in TIER_VALUES}
        bases = {}
        for option in members:
            tiers[option.tier] += 1
            bases[option.basis] = bases.get(option.basis, 0) + 1
        dominant = sorted(bases.items(), key=lambda item: (-item[1], item[0]))[0][0]
        note = []
        if found_missing:
            note.append(
                "closure routines without a file under any package's Routines directory: "
                f"{', '.join(found_missing)}"
            )
        rows.append([
            ROW_PACKAGE,
            package_id,
            work_package_name(members[0].family),
            dominant,
            "",
            "",
            "",
            str(len(members)),
            str(len(counted)),
            str(sum(counts[name] for name in counted)),
            str(tiers[TIER_ONE]),
            str(tiers[TIER_TWO]),
            str(tiers[TIER_THREE]),
            "; ".join(note),
        ])
    return rows, len(packages)


def option_rows(options):
    """One ``OPTION`` row per classified option, sorted by numeric IEN."""
    rows = []
    for option in sorted(options, key=option_sort_key):
        rows.append([
            ROW_OPTION,
            option.work_package_id,
            work_package_name(option.family),
            option.basis,
            option.ien,
            option.name,
            option.tier,
            "1",
            str(option.closure_routine_count),
            str(option.lines_of_m),
            "",
            "",
            "",
            "",
        ])
    return rows


def unassigned_rows(unplaced):
    """One ``UNASSIGNED`` row per option row the family rules could not place at all."""
    rows = []
    for option in sorted(unplaced, key=option_sort_key):
        rows.append([
            ROW_UNASSIGNED,
            UNASSIGNED_PACKAGE,
            work_package_name("UNASSIGNED"),
            "",
            "",
            option.name,
            option.tier,
            "1",
            str(option.closure_routine_count),
            str(option.lines_of_m),
            "",
            "",
            "",
            "option row of "
            f"{TIERS_PATH} carries no IEN, so no entry routine, option name or family key "
            "places it",
        ])
    return rows


def total_row(placed, unassigned, counts, package_count):
    """The single ``TOTAL`` row: the partition's own arithmetic, stated once."""
    closure = set()
    tiers = {tier: 0 for tier in TIER_VALUES}
    for option in placed:
        closure.update(option.closure)
        tiers[option.tier] += 1
    counted = sorted(name for name in closure if name in counts)
    return [
        ROW_TOTAL,
        TOTAL_PACKAGE,
        "total of every work package",
        "",
        "",
        "",
        "",
        str(len(placed)),
        str(len(counted)),
        str(sum(counts[name] for name in counted)),
        str(tiers[TIER_ONE]),
        str(tiers[TIER_TWO]),
        str(tiers[TIER_THREE]),
        f"packages={package_count} unassigned={len(unassigned)}",
    ]


def measure(root):
    """Partition the population and build every row of ``work.csv``."""
    options, upstream_tiers, upstream_total = read_tiers(root)
    index, options_problem = read_option_index(root)

    # A row whose IEN is empty is placed by no rule: rule 4 carries it to UNASSIGNED instead, so
    # it is a visible row rather than a silently dropped one and never joins a work package.
    placed = [option for option in options if option.ien]
    unplaced = [option for option in options if not option.ien]
    for option in placed:
        assign_family(option, index)

    wanted = set()
    for option in placed:
        wanted.update(option.closure)
    counts, missing = routine_line_counts(root, wanted, package_index(root))

    packages, package_count = package_rows(placed, counts, missing)
    rows = option_rows(placed)
    rows.extend(packages)
    rows.extend(unassigned_rows(unplaced))
    total = total_row(placed, unplaced, counts, package_count)
    rows.append(total)

    tier_totals = {
        tier: sum(1 for option in placed if option.tier == tier) for tier in TIER_VALUES
    }
    summary = (
        f"work.csv: {total[COLUMN_OPTION_COUNT]} options in {package_count} work packages ("
        + ", ".join(f"{tier} {tier_totals[tier]}" for tier in TIER_VALUES)
        + f"), {total[COLUMN_CLOSURE_ROUTINES]} closure routines, "
        f"{total[COLUMN_LINES_OF_M]} lines of M, unassigned {len(unplaced)} -> {OUTPUT_PATH}"
    )
    warnings = []
    # An options.csv that exists but cannot be used is a declared degradation and not a failure:
    # the rows it would have decided are stamped closure_head_family, and this line states it.
    if options_problem:
        warnings.append(
            f"warning: {OPTIONS_PATH} could not be used ({options_problem}); the family of an "
            "option it does not supply is read from the closure list head instead of the "
            "registered entry routine\n"
        )
    if missing:
        warnings.append(
            "warning: no file under any package's Routines directory for closure routines "
            f"{', '.join(sorted(missing))}, which are counted in neither the routine count nor "
            "the line sum\n"
        )
    # An upstream aggregate row that contradicts the option rows it aggregates is a declared
    # disagreement and not a failure: every count this script writes is derived from the OPTION
    # rows, so the warning names both figures and the partition still lands.
    for tier in TIER_VALUES:
        if tier not in upstream_tiers:
            continue
        counted = sum(1 for option in options if option.tier == tier)
        if upstream_tiers[tier] != str(counted):
            warnings.append(
                f"warning: {TIERS_PATH} TIER row {tier} counts "
                f"{upstream_tiers[tier] or '(empty)'} options, this run reads {counted} OPTION "
                f"rows at {tier}\n"
            )
    if upstream_total is not None:
        upstream = (
            (upstream_total.get("closure_routine_count") or "").strip(),
            (upstream_total.get("lines_of_m") or "").strip(),
        )
        measured = (total[COLUMN_CLOSURE_ROUTINES], total[COLUMN_LINES_OF_M])
        if upstream != measured:
            warnings.append(
                f"warning: {TIERS_PATH} TOTAL rows {upstream[0]} closure routines and "
                f"{upstream[1]} lines of M, this run counts {measured[0]} and {measured[1]}\n"
            )
        upstream_count = (upstream_total.get("option_count") or "").strip()
        if upstream_count != str(len(options)):
            warnings.append(
                f"warning: {TIERS_PATH} TOTAL row counts {upstream_count or '(empty)'} options, "
                f"this run reads {len(options)} OPTION rows\n"
            )
    return rows, summary, warnings


def prepare_output_directory(root, parts):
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
        raise Fatal(
            f"{'/'.join(parts)}/ resolves outside the input root, so the write is refused: "
            f"{resolved}"
        )
    try:
        os.makedirs(nominal, exist_ok=True)
    except OSError as error:
        raise Fatal(f"cannot create {'/'.join(parts)}: {error.strerror or error}")
    created = os.path.realpath(nominal)
    if created != resolved_root and not created.startswith(prefix):
        raise Fatal(
            f"{'/'.join(parts)}/ resolves outside the input root, so the write is refused: "
            f"{created}"
        )
    return created


def open_temporary(directory, prefix, suffix):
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


def write_csv(root, rows):
    """Write the rows beside the script, through a temporary file and a rename."""
    directory = prepare_output_directory(root, OUTPUT_PATH.split("/")[:-1])
    descriptor, temporary = open_temporary(directory, ".work-", ".csv")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(HEADER)
            writer.writerows(rows)
            os.fchmod(stream.fileno(), 0o644)
        os.replace(temporary, os.path.join(directory, OUTPUT_PATH.split("/")[-1]))
    except OSError as error:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise Fatal(f"cannot write {OUTPUT_PATH}: {error.strerror or error}")


def main(argv):
    """Run the measurement and return the process exit status."""
    if len(argv) != 2:
        sys.stderr.write(f"error: usage: {PROGRAM} <repository root>\n")
        return 2
    root = argv[1]
    if not os.path.isdir(root):
        sys.stderr.write(f"error: input root is not a directory: {sanitise(root)}\n")
        return 2
    try:
        rows, summary, warnings = measure(root)
        write_csv(root, rows)
    except Fatal as error:
        sys.stderr.write(f"error: {sanitise(str(error))}\n")
        return 1
    except OSError as error:
        sys.stderr.write(f"error: {sanitise(str(error.strerror or error))}\n")
        return 1
    for warning in warnings:
        # Each warning carries its own terminator, so the text is escaped and that one line kept.
        sys.stderr.write(sanitise(warning.rstrip("\n")) + "\n")
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
