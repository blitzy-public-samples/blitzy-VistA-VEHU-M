#!/usr/bin/env python3
"""Measure the repository-level scope and eligibility figures of the VistA export.

Ownership
---------
This script is the single source of the repository-level scope numbers: the routine
files, the lines of M, the ``Routines/`` directories, the registered packages, the
global exports and the IFCAP slice, together with the shares those quantities give and
the eligibility band test applied to them.  ``blueprint/plan/19-defined-scope-of-delivery.md``
(P5-01) and ``blueprint/plan/17-transformation-feasibility-assessment.md`` (P2-08), and
through them ``blueprint/plan/24-pricing.md`` (P5-06), summarize and link the CSV written
here; none of them measures these numbers again, so a second reading can never produce a
second answer.  Per-package counts are owned by ``blueprint/understand/data/packages.csv``
and are not restated here: the one row this script reads from that file is the
reconciliation of its repository-wide line total, never a second measurement of it.

Usage
-----
    python3 blueprint/tools/plan/measure_scope.py <repository-root>

``<repository-root>`` is required: nothing about the checkout is hardcoded, and the script
reads only ``<root>/Packages/``, ``<root>/Packages.csv``, the size of
``<root>/Packages/Kernel/Globals/19+OPTION.zwr`` and, when it exists,
``<root>/blueprint/understand/data/packages.csv``.  No file is read beyond the bytes it is
counted, and no file part of a FileMan data dictionary is opened at all.

Output
------
Exactly one file, ``<root>/blueprint/tools/plan/scope.csv``, with this header and column
order::

    metric_id,metric,value,unit,derivation,verdict

Fourteen rows, in this fixed order, with the verdict each one carries:

``S-01`` ROUTINE_FILE_COUNT — files, ``MEASURED``
``S-02`` LINES_OF_M — lines, ``MEASURED``
``S-03`` ROUTINES_DIRECTORY_COUNT — directories, ``MEASURED``
``S-04`` REGISTERED_PACKAGE_COUNT — packages, ``MEASURED``
``S-05`` GLOBAL_EXPORT_COUNT — files, ``MEASURED``
``S-06`` IFCAP_ROUTINE_COUNT — files, ``MEASURED``
``S-07`` IFCAP_LINES_OF_M — lines, ``MEASURED``
``S-08`` IFCAP_ROUTINE_SHARE — percent, ``DERIVED``
``S-09`` IFCAP_LINE_SHARE — percent, ``DERIVED``
``S-10`` NON_IFCAP_ROUTINE_COUNT — files, ``DERIVED``
``S-11`` NON_IFCAP_LINES_OF_M — lines, ``DERIVED``
``S-12`` OPTION_FILE_BYTES — bytes, ``MEASURED``
``E-01`` ELIGIBILITY_BAND — band, ``INSIDE_500K_50M`` or ``OUTSIDE_500K_50M``
``REC-01`` PACKAGES_CSV_TOTAL_RECONCILIATION — verdict, ``AGREES``,
``DISAGREES(<value>)`` or ``NOT AVAILABLE``

``S-08``, ``S-09``, ``S-10`` and ``S-11`` are all ``DERIVED``, because all four are
arithmetic on measured rows, not readings of one: ``S-08`` and ``S-09`` are shares of the
measured counts, formatted to three decimal places, and ``S-10`` and ``S-11`` are the
difference between the repository total and the IFCAP slice.  ``E-01`` is the eligibility
band of the Agent Action Plan applied to ``S-02``: the band ``500000`` to ``50000000`` lines
of M, inclusive, stated in the AAP at section 0.7.2.4 in P2-08's evidence cell and nowhere
else, so the row records a measurement and no go/no-go opinion.  ``REC-01`` compares ``S-02``
with the ``lines_of_m`` total row of ``blueprint/understand/data/packages.csv``; it is a
cross-check carried out once, never a second measurement, and it reports ``NOT AVAILABLE`` —
never an error — when that file, its total row or its value is absent, because this CSV is
not downstream of it.  A disagreement is the finding to report, so ``S-02`` is never adjusted
to make the reconciliation agree.

Line counting
-------------
Lines of M in a routine file are the number of ``\\n`` bytes, plus one when the file is
non-empty and its last byte is not ``\\n``; an empty file is ``0``.  Files are opened in
binary and read in fixed-size chunks, so no decoding can fail on the two routine files of
the export that are not valid UTF-8, no newline translation can change the answer, and the
totals reproduce what ``find ... -exec cat {} + | wc -l`` reports.  The tree is walked once
and each routine file is read once, its lines added to both the repository total and the
IFCAP slice when it belongs to the slice.

Failure behaviour
-----------------
Any bad input stops the run with exactly one line on stderr, a non-zero exit status (2) and
no output file: a missing argument, a root that is not a directory, a missing ``Packages/``,
``Packages.csv``, ``Packages/IFCAP/Routines/`` or ``19+OPTION.zwr``, a registry whose header
row is not the seven columns this export ships or whose rows are wider than that header, an
unreadable directory during the walk, an unreadable routine file, a routine entry that is
not a regular file (a FIFO, a socket or a device node under a ``Routines/`` directory), and
a tree whose IFCAP slice exceeds its own totals.  A diagnosis renders a newline, a carriage
return and every other control or bidi character escaped, so a bad input always occupies
exactly one stderr line.
The CSV is written to a temporary file in the destination directory and renamed with
``os.replace`` only after every row has been computed, so a failed run leaves the
destination as it found it.

Determinism
-----------
Fixed row order, ``\\n`` line endings, UTF-8, no timestamps, no absolute paths, no host name,
integer counts and ``f"{x:.3f}"`` shares only.  Directory listings are sorted before use and
no output depends on set or dictionary iteration order, so two runs over the same tree
produce byte-identical files.

Measured at base commit ``3c2d715`` (validation targets, derived from the tree on every run
and never hardcoded as answers): 39,621 routine files, 4,192,997 lines of M, 175
``Routines/`` directories, 205 registered packages, 3,155 global exports, IFCAP at 1,640
routines and 118,645 lines — 4.139 % of the routines and 2.830 % of the lines, leaving
37,981 routines and 4,074,352 lines outside IFCAP — and 19,699,372 bytes of OPTION export,
which places the tree inside the eligibility band.
"""

import csv
import io
import os
import stat
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.
from collections.abc import Sequence
from dataclasses import dataclass
from typing import NoReturn

PROGRAM = "measure_scope.py"

CSV_HEADER: tuple[str, ...] = (
    "metric_id",
    "metric",
    "value",
    "unit",
    "derivation",
    "verdict",
)

PACKAGES_DIRNAME = "Packages"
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
IFCAP_DIRNAME = "IFCAP"
ROUTINES_DIRNAME = "Routines"
GLOBALS_DIRNAME = "Globals"
ROUTINE_SUFFIX = ".m"
GLOBAL_EXPORT_SUFFIX = ".zwr"

OPTION_EXPORT = "Packages/Kernel/Globals/19+OPTION.zwr"
INVENTORY_CSV = "blueprint/understand/data/packages.csv"
OUTPUT_DIRECTORIES: tuple[str, ...] = ("blueprint", "tools", "plan")
OUTPUT_FILENAME = "scope.csv"

INVENTORY_RECORD_TOTAL = "TOTAL"
INVENTORY_LINES_METRIC = "lines_of_m"

ELIGIBILITY_MINIMUM_LINES = 500_000
ELIGIBILITY_MAXIMUM_LINES = 50_000_000

VERDICT_MEASURED = "MEASURED"
VERDICT_DERIVED = "DERIVED"
VERDICT_INSIDE_BAND = "INSIDE_500K_50M"
VERDICT_OUTSIDE_BAND = "OUTSIDE_500K_50M"
VERDICT_AGREES = "AGREES"
VERDICT_NOT_AVAILABLE = "NOT AVAILABLE"

# The derivation strings published in scope.csv.  Each one names the command, the row or the
# file its value comes from, so the row can be checked by re-running that command or opening
# that file; the citing artifacts quote these rows and never re-measure them.
DERIVATION_ROUTINE_FILES = 'find Packages -path "*/Routines/*.m" | wc -l'
DERIVATION_LINES_OF_M = 'find Packages -path "*/Routines/*.m" -exec cat {} + | wc -l'
DERIVATION_ROUTINES_DIRECTORIES = "find Packages -type d -name Routines | wc -l"
DERIVATION_REGISTERED_PACKAGES = """awk -F, 'NR>1 && $1!=""' Packages.csv | wc -l"""
DERIVATION_GLOBAL_EXPORTS = 'find Packages -path "*/Globals/*.zwr" | wc -l'
DERIVATION_IFCAP_ROUTINES = "find Packages/IFCAP/Routines -name '*.m' | wc -l"
DERIVATION_IFCAP_LINES = "find Packages/IFCAP/Routines -name '*.m' -exec cat {} + | wc -l"
DERIVATION_IFCAP_ROUTINE_SHARE = "S-06 / S-01 * 100"
DERIVATION_IFCAP_LINE_SHARE = "S-07 / S-02 * 100"
DERIVATION_NON_IFCAP_ROUTINES = "S-01 - S-06"
DERIVATION_NON_IFCAP_LINES = "S-02 - S-07"
DERIVATION_OPTION_BYTES = "stat -c %s Packages/Kernel/Globals/19+OPTION.zwr"
DERIVATION_ELIGIBILITY_BAND = (
    f"AAP 0.7.2.4 (P2-08 evidence) eligibility band on S-02"
    f" ({ELIGIBILITY_MINIMUM_LINES} <= lines of M <= {ELIGIBILITY_MAXIMUM_LINES})"
)
DERIVATION_RECONCILIATION = (
    f"compare S-02 with the {INVENTORY_LINES_METRIC} total row of {INVENTORY_CSV}"
)

_READ_CHUNK = 1 << 20

# The characters a diagnosis escapes although they are not C0, C1 or DEL: the bidi controls
# that reorder printed text and the two Unicode line separators, either of which would let a
# value rearrange or split the line that names it.
_BIDI_CONTROLS = frozenset(
    {0x200E, 0x200F, *range(0x202A, 0x202F), *range(0x2066, 0x206A)}
)
_LINE_SEPARATORS = frozenset({0x2028, 0x2029})


class MeasurementError(Exception):
    """A fail-closed diagnosis: one stderr line, exit status 2, no output file."""


def fail(message: str) -> NoReturn:
    """Stop the run with a single-line diagnosis."""
    raise MeasurementError(message)


def sanitise(text: str) -> str:
    """Render a diagnosis on exactly one line, escaping what could forge or repaint one.

    A newline or a carriage return would end the line and let the rest of a value be read as
    a second log line, a C0, DEL or C1 control would drive the operator's terminal — the
    escape that begins a colour sequence included — and a bidi control would reorder the
    text around it, so each of those is published as its escaped spelling: ``\\n``, ``\\r``,
    ``\\xNN`` for a control byte and ``\\uNNNN`` for a separator or bidi code point.  Every
    other character passes through unchanged, so a diagnosis over a benign path stays
    byte-identical to the value it names.
    """
    pieces: list[str] = []
    for character in text:
        code = ord(character)
        if character == "\n":
            pieces.append("\\n")
        elif character == "\r":
            pieces.append("\\r")
        elif code < 0x20 or code == 0x7F or 0x80 <= code <= 0x9F:
            pieces.append(f"\\x{code:02x}")
        elif code in _LINE_SEPARATORS or code in _BIDI_CONTROLS:
            pieces.append(f"\\u{code:04x}")
        else:
            pieces.append(character)
    return "".join(pieces)


def require_regular_routine_file(root: str, path: str) -> None:
    """Refuse a routine entry no line count may open, before it is opened.

    A FIFO named like a routine blocks the open until a writer appears and a symlink to a
    device that never reaches end of file never returns, so neither is opened: an entry
    whose mode is not a regular file ends the run with one line instead.  The entry is named
    relative to ``root``, as every other failure line names the input at fault, and no size
    limit applies here, because the whole file's line count is what this dimension measures.
    """
    relative = os.path.relpath(path, root)
    try:
        status = os.stat(path)
    except OSError as exc:
        fail(f"cannot read {relative}: {exc.strerror or exc}")
    if not stat.S_ISREG(status.st_mode):
        fail(f"not a regular file: {relative}")


def count_lines(path: str) -> int:
    """Count the lines of a file as ``wc -l`` plus a final unterminated line."""
    newlines = 0
    size = 0
    last_byte = b""
    try:
        with open(path, "rb") as handle:
            while True:
                chunk = handle.read(_READ_CHUNK)
                if not chunk:
                    break
                size += len(chunk)
                newlines += chunk.count(b"\n")
                last_byte = chunk[-1:]
    except OSError as exc:
        fail(f"unreadable input: {path}: {exc.strerror or exc}")
    if size == 0:
        return 0
    return newlines if last_byte == b"\n" else newlines + 1


@dataclass(frozen=True)
class TreeTotals:
    """What one walk of ``Packages/`` counts."""

    routine_files: int
    lines_of_m: int
    routines_directories: int
    global_exports: int
    ifcap_routine_files: int
    ifcap_lines_of_m: int


def walk_error(exc: OSError) -> None:
    """Fail closed on a directory the walk cannot read."""
    fail(f"unreadable input: {exc.filename or 'directory'}: {exc.strerror or exc}")


def scan_packages(root: str) -> TreeTotals:
    """Walk ``Packages/`` once and count the quantities S-01 to S-07 report.

    A file belongs to the repository totals when a ``Routines`` directory appears among its
    path components and its name ends in ``.m``, which is the set ``find Packages -path
    "*/Routines/*.m"`` selects; a global export is the same rule with ``Globals`` and ``.zwr``.
    A file belongs to the IFCAP slice when it lies anywhere below
    ``Packages/IFCAP/Routines/``, which is what the slice commands select.
    """
    packages_root = os.path.join(root, PACKAGES_DIRNAME)
    if not os.path.isdir(packages_root):
        fail(f"missing input: {packages_root}")
    ifcap_routines_root = os.path.join(packages_root, IFCAP_DIRNAME, ROUTINES_DIRNAME)
    if not os.path.isdir(ifcap_routines_root):
        fail(f"missing input: {ifcap_routines_root}")
    prefix_length = len(packages_root) + len(os.sep)

    routine_files = 0
    lines_of_m = 0
    routines_directories = 0
    global_exports = 0
    ifcap_routine_files = 0
    ifcap_lines_of_m = 0

    for dirpath, dirnames, filenames in os.walk(packages_root, onerror=walk_error):
        dirnames.sort()
        filenames.sort()
        routines_directories += dirnames.count(ROUTINES_DIRNAME)
        relative = dirpath[prefix_length:] if len(dirpath) > prefix_length else ""
        parts = relative.split(os.sep) if relative else []
        in_routines_directory = ROUTINES_DIRNAME in parts
        in_globals_directory = GLOBALS_DIRNAME in parts
        in_ifcap_slice = (
            len(parts) >= 2
            and parts[0] == IFCAP_DIRNAME
            and parts[1] == ROUTINES_DIRNAME
        )
        for name in filenames:
            if in_globals_directory and name.endswith(GLOBAL_EXPORT_SUFFIX):
                global_exports += 1
            if not name.endswith(ROUTINE_SUFFIX):
                continue
            if not in_routines_directory and not in_ifcap_slice:
                continue
            routine_path = os.path.join(dirpath, name)
            require_regular_routine_file(root, routine_path)
            counted_lines = count_lines(routine_path)
            if in_routines_directory:
                routine_files += 1
                lines_of_m += counted_lines
            if in_ifcap_slice:
                ifcap_routine_files += 1
                ifcap_lines_of_m += counted_lines

    if routine_files == 0:
        fail(f"no {ROUTINE_SUFFIX} routine files under {packages_root}")
    if ifcap_routine_files > routine_files or ifcap_lines_of_m > lines_of_m:
        fail(
            f"malformed input: {packages_root}: the IFCAP slice of "
            f"{ifcap_routine_files} routines and {ifcap_lines_of_m} lines exceeds the "
            f"repository totals of {routine_files} routines and {lines_of_m} lines"
        )
    return TreeTotals(
        routine_files=routine_files,
        lines_of_m=lines_of_m,
        routines_directories=routines_directories,
        global_exports=global_exports,
        ifcap_routine_files=ifcap_routine_files,
        ifcap_lines_of_m=ifcap_lines_of_m,
    )


def read_registry_package_count(root: str) -> int:
    """Count the registered packages: the registry rows whose Package Name is not empty.

    Continuation rows leave Package Name empty and belong to the package above them, so they
    add no package; the header row is skipped.  This is the set ``awk -F, 'NR>1 && $1!=""'
    Packages.csv | wc -l`` counts.
    """
    path = os.path.join(root, REGISTRY_FILENAME)
    if not os.path.isfile(path):
        fail(f"missing input: {path}")
    try:
        handle = open(path, "r", encoding="utf-8", errors="replace", newline="")
    except OSError as exc:
        fail(f"unreadable input: {path}: {exc.strerror or exc}")
    with handle:
        reader = csv.reader(handle)
        header = next(reader, None)
        if header is None:
            fail(f"malformed input: {path}: no header row")
        header_cells = tuple(cell.strip() for cell in header)
        if header_cells != REGISTRY_HEADER:
            fail(
                f"malformed input: {path}: header is {','.join(header_cells)!r}; "
                f"expected {','.join(REGISTRY_HEADER)!r}"
            )
        count = 0
        for row in reader:
            if not row or all(not cell.strip() for cell in row):
                continue
            if len(row) > len(REGISTRY_HEADER):
                fail(
                    f"malformed input: {path} line {reader.line_num}: {len(row)} fields, "
                    f"expected at most {len(REGISTRY_HEADER)}"
                )
            if row[0].strip():
                count += 1
    return count


def measure_option_export_bytes(root: str) -> int:
    """Read the size of the OPTION export; the file's contents are never opened."""
    path = os.path.join(root, *OPTION_EXPORT.split("/"))
    if not os.path.isfile(path):
        fail(f"missing input: {path}")
    try:
        return os.path.getsize(path)
    except OSError as exc:
        fail(f"unreadable input: {path}: {exc.strerror or exc}")


def read_inventory_lines_of_m(root: str) -> str | None:
    """Return the ``lines_of_m`` total published by the inventory CSV, or ``None``.

    ``None`` covers every reason the cross-check cannot be made — the inventory file absent,
    its header without the columns the total rows use, no ``lines_of_m`` total row, or a value
    that is not a plain integer — because a missing cross-check is reported as
    ``NOT AVAILABLE`` and never as an error: this script's own figures do not depend on it.
    """
    path = os.path.join(root, *INVENTORY_CSV.split("/"))
    if not os.path.isfile(path):
        return None
    try:
        handle = open(path, "r", encoding="utf-8", errors="replace", newline="")
    except OSError:
        return None
    with handle:
        reader = csv.reader(handle)
        header = next(reader, None)
        if header is None:
            return None
        columns = [cell.strip() for cell in header]
        try:
            record_index = columns.index("record_type")
            metric_index = columns.index("metric")
            value_index = columns.index("value")
        except ValueError:
            return None
        widest_index = max(record_index, metric_index, value_index)
        for row in reader:
            if len(row) <= widest_index:
                continue
            if row[record_index].strip() != INVENTORY_RECORD_TOTAL:
                continue
            if row[metric_index].strip() != INVENTORY_LINES_METRIC:
                continue
            value = row[value_index].strip()
            return value if value.isdigit() else None
    return None


def build_rows(
    totals: TreeTotals,
    registered_packages: int,
    option_export_bytes: int,
    inventory_lines_of_m: str | None,
) -> list[tuple[str, str, str, str, str, str]]:
    """Build the fourteen rows of ``scope.csv``, in the published order."""
    routine_files = totals.routine_files
    lines_of_m = totals.lines_of_m
    ifcap_routine_files = totals.ifcap_routine_files
    ifcap_lines_of_m = totals.ifcap_lines_of_m

    ifcap_routine_share = f"{ifcap_routine_files / routine_files * 100:.3f}"
    ifcap_line_share = f"{ifcap_lines_of_m / lines_of_m * 100:.3f}"
    inside_band = ELIGIBILITY_MINIMUM_LINES <= lines_of_m <= ELIGIBILITY_MAXIMUM_LINES
    eligibility_verdict = VERDICT_INSIDE_BAND if inside_band else VERDICT_OUTSIDE_BAND

    if inventory_lines_of_m is None:
        reconciliation_value = ""
        reconciliation_verdict = VERDICT_NOT_AVAILABLE
    else:
        reconciliation_value = inventory_lines_of_m
        if inventory_lines_of_m == str(lines_of_m):
            reconciliation_verdict = VERDICT_AGREES
        else:
            reconciliation_verdict = f"DISAGREES({inventory_lines_of_m})"

    return [
        (
            "S-01",
            "ROUTINE_FILE_COUNT",
            str(routine_files),
            "files",
            DERIVATION_ROUTINE_FILES,
            VERDICT_MEASURED,
        ),
        (
            "S-02",
            "LINES_OF_M",
            str(lines_of_m),
            "lines",
            DERIVATION_LINES_OF_M,
            VERDICT_MEASURED,
        ),
        (
            "S-03",
            "ROUTINES_DIRECTORY_COUNT",
            str(totals.routines_directories),
            "directories",
            DERIVATION_ROUTINES_DIRECTORIES,
            VERDICT_MEASURED,
        ),
        (
            "S-04",
            "REGISTERED_PACKAGE_COUNT",
            str(registered_packages),
            "packages",
            DERIVATION_REGISTERED_PACKAGES,
            VERDICT_MEASURED,
        ),
        (
            "S-05",
            "GLOBAL_EXPORT_COUNT",
            str(totals.global_exports),
            "files",
            DERIVATION_GLOBAL_EXPORTS,
            VERDICT_MEASURED,
        ),
        (
            "S-06",
            "IFCAP_ROUTINE_COUNT",
            str(ifcap_routine_files),
            "files",
            DERIVATION_IFCAP_ROUTINES,
            VERDICT_MEASURED,
        ),
        (
            "S-07",
            "IFCAP_LINES_OF_M",
            str(ifcap_lines_of_m),
            "lines",
            DERIVATION_IFCAP_LINES,
            VERDICT_MEASURED,
        ),
        (
            "S-08",
            "IFCAP_ROUTINE_SHARE",
            ifcap_routine_share,
            "percent",
            DERIVATION_IFCAP_ROUTINE_SHARE,
            VERDICT_DERIVED,
        ),
        (
            "S-09",
            "IFCAP_LINE_SHARE",
            ifcap_line_share,
            "percent",
            DERIVATION_IFCAP_LINE_SHARE,
            VERDICT_DERIVED,
        ),
        (
            "S-10",
            "NON_IFCAP_ROUTINE_COUNT",
            str(routine_files - ifcap_routine_files),
            "files",
            DERIVATION_NON_IFCAP_ROUTINES,
            VERDICT_DERIVED,
        ),
        (
            "S-11",
            "NON_IFCAP_LINES_OF_M",
            str(lines_of_m - ifcap_lines_of_m),
            "lines",
            DERIVATION_NON_IFCAP_LINES,
            VERDICT_DERIVED,
        ),
        (
            "S-12",
            "OPTION_FILE_BYTES",
            str(option_export_bytes),
            "bytes",
            DERIVATION_OPTION_BYTES,
            VERDICT_MEASURED,
        ),
        (
            "E-01",
            "ELIGIBILITY_BAND",
            f"{ELIGIBILITY_MINIMUM_LINES}-{ELIGIBILITY_MAXIMUM_LINES}",
            "band",
            DERIVATION_ELIGIBILITY_BAND,
            eligibility_verdict,
        ),
        (
            "REC-01",
            "PACKAGES_CSV_TOTAL_RECONCILIATION",
            reconciliation_value,
            "verdict",
            DERIVATION_RECONCILIATION,
            reconciliation_verdict,
        ),
    ]


def render_csv(rows: Sequence[Sequence[str]]) -> str:
    """Render the rows as the committed CSV text: fixed header, ``\\n`` endings, UTF-8."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(CSV_HEADER)
    writer.writerows(rows)
    return buffer.getvalue()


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
    except OSError as exc:
        fail(f"{'/'.join(parts)}/ cannot be created: {exc.strerror or exc}")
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


def write_output(root: str, text: str) -> str:
    """Create the output directory and publish the CSV atomically; return its relative path."""
    relative_path = "/".join(OUTPUT_DIRECTORIES + (OUTPUT_FILENAME,))
    destination_directory = prepare_output_directory(root, OUTPUT_DIRECTORIES)
    destination = os.path.join(destination_directory, OUTPUT_FILENAME)
    temporary_path = ""
    try:
        descriptor, temporary_path = open_temporary(
            destination_directory, OUTPUT_FILENAME + ".", ".tmp"
        )
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
            os.fchmod(handle.fileno(), 0o644)
        os.replace(temporary_path, destination)
        temporary_path = ""
    except OSError as exc:
        fail(f"{relative_path} cannot be written: {exc.strerror or exc}")
    finally:
        if temporary_path and os.path.exists(temporary_path):
            try:
                os.remove(temporary_path)
            except OSError:
                pass
    return relative_path


def main(argv: Sequence[str]) -> int:
    """Measure the tree, write ``scope.csv`` and report one summary line."""
    try:
        if len(argv) != 2:
            fail(f"usage: {PROGRAM} <repository root>")
        root = os.path.realpath(argv[1])
        if not os.path.isdir(root):
            fail(f"missing input: {root}")
        packages_root = os.path.join(root, PACKAGES_DIRNAME)
        if not os.path.isdir(packages_root):
            fail(f"missing input: {packages_root}")
        registry_path = os.path.join(root, REGISTRY_FILENAME)
        if not os.path.isfile(registry_path):
            fail(f"missing input: {registry_path}")
        totals = scan_packages(root)
        registered_packages = read_registry_package_count(root)
        option_export_bytes = measure_option_export_bytes(root)
        inventory_lines_of_m = read_inventory_lines_of_m(root)
        rows = build_rows(
            totals, registered_packages, option_export_bytes, inventory_lines_of_m
        )
        written = write_output(root, render_csv(rows))
    except MeasurementError as exc:
        sys.stderr.write(f"{PROGRAM}: {sanitise(str(exc))}\n")
        return 2
    verdicts = {row[0]: row[5] for row in rows}
    print(
        f"{OUTPUT_FILENAME}: {len(rows)} metrics, {totals.routine_files} routines and "
        f"{totals.lines_of_m} lines of M, IFCAP {totals.ifcap_routine_files} routines, "
        f"eligibility {verdicts['E-01']}, reconciliation {verdicts['REC-01']}"
        f" -> {written}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
