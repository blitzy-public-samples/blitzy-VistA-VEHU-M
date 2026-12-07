#!/usr/bin/env python3
"""Measure per-package inventory and the repository-wide totals of the VistA export.

Ownership
---------
This script is the single source of the inventory numbers: for every package the
registry declares, its directory, prefixes, file numbers, registered global names,
VDL ID, routine count, lines of M and its on-disk ``Globals/*.zwr`` export count,
plus the repository-wide totals. Artifact 01
(``blueprint/understand/01-application-inventory.md``) and check 5 of
``blueprint/tools/understand/check_docs.py`` summarize and link the CSV written
here; neither measures these numbers again, so a second reading can never
produce a second answer.

Usage
-----
    python3 blueprint/tools/understand/measure_inventory.py <repository-root>

``<repository-root>`` is required: nothing about the checkout is hardcoded, and
the script reads only ``<root>/Packages.csv`` and ``<root>/Packages/``.

Output
------
Exactly one file, ``<root>/blueprint/understand/data/packages.csv``, with this
header and column order::

    record_type,package_name,directory_name,registration,on_disk,has_routines_dir,
    prefixes,prefix_count,file_numbers,file_number_count,globals_registered,vdl_id,
    routine_count,lines_of_m,globals_export_count,metric,value,detail

Row kinds, in file order:

``PACKAGE``
    One row per registered directory, plus one per on-disk ``Packages/*/``
    directory the registry does not name (``registration=UNREGISTERED``, with
    empty ``package_name``).  Sorted by ``directory_name`` case-insensitively,
    ties by raw bytes.  ``prefixes`` is the sorted-unique set of the Prefixes
    cells of the package's registration group; ``file_numbers`` keeps registry
    order with duplicates removed in first-seen order; ``globals_registered`` is
    the sorted-unique set of its non-empty Globals cells; ``vdl_id`` is the
    group's first non-empty VDL ID.  A registered directory absent from disk is
    still a row, with all three counts ``0``.

``DISCREPANCY``
    One row per gap between registry and disk, in both directions, carrying no
    counts at all so that a consumer summing ``routine_count`` over PACKAGE rows
    can never double count.  ``detail`` is ``registered directory absent on
    disk`` or ``on-disk directory not registered``.

``TOTAL``
    One row per repository metric, ``metric`` in lower_snake_case and ``value``
    the measured number, sorted by ``metric``.

Because the unregistered on-disk directory is itself a PACKAGE row, the sum of
``routine_count`` over PACKAGE rows equals the ``routine_files`` total; the
script fails closed if that sum disagrees with an independent ``os.walk`` of
``Packages/``.

Line counting
-------------
Lines of M in a routine file are the number of ``\\n`` bytes, plus one when the
file is non-empty and its last byte is not ``\\n``; an empty file is ``0``.  The
files are read in binary so no newline translation can change the answer, and
the totals reproduce what ``cat Packages/IFCAP/Routines/*.m | wc -l`` reports.

Failure behaviour
-----------------
The five Understand scripts share one failure contract.  Exit status ``0`` means
the measurement was written, exit status ``2`` means the run could not do its
work and nothing was published, and exit status ``1`` is never used here because
it is reserved for ``check_docs.py``'s report that holds a ``FAIL`` row.

Every fatal path exits ``2`` having written exactly one line to stderr, beginning
with this script's own file name and a colon -- ``measure_inventory.py:
<message>`` -- with no ``error:`` prefix and no second line, and it names the
input at fault: a missing or extra argument, a root that is not a directory, a
missing or unreadable ``Packages.csv``, a missing ``Packages/``, a package
directory under it that cannot be traversed, a registry that is internally
inconsistent (a malformed row, a package with no directory, a name or directory
that repeats against a different partner), or a routine total that disagrees
with an independent walk.  The output is written to a temporary file in the
destination directory and renamed with ``os.replace`` only after every check has
passed, so a failed run leaves the destination untouched.

Determinism
-----------
Fixed row order, ``\\n`` line endings, UTF-8, no timestamps, no absolute paths in
the output, no locale-dependent sorting and no version-dependent formatting: two
runs over the same tree produce byte-identical files.

Measured at base commit ``3c2d715`` (validation targets, derived from the tree on
every run and never hardcoded as assertions):

* 205 distinct package names and 205 distinct directory names over 3,215 data
  rows; ``IFCAP,IFCAP,PRC,410,CONTROL POINT ACTIVITY,,42`` at ``Packages.csv``
  line 971 heads a group of 137 registration rows with 4 prefixes, 137 file
  numbers, an empty Globals column and VDL ID 42.
* 177 ``Packages/*/`` directories on disk, 175 of them carrying ``Routines/``;
  the two without are ``Altoona VA`` and ``VA-DOD Sharing``.
* 39,621 ``Routines/*.m`` routines, 4,192,997 lines of M, 3,155 ``Globals/*.zwr``
  exports, 125 packages with a ``Globals/`` directory.
* IFCAP: 1,640 routines, 118,645 lines, 144 global exports.
* 29 registered directories have no on-disk folder; exactly one on-disk
  directory is unregistered, ``Uncategorized``, with 702 routines.
* 80 of the 205 packages have an empty VDL ID and 13 carry the registry's 21
  non-empty Globals values.  The registry holds 332 non-empty Prefixes cells
  (328 distinct values) and 3,124 non-empty File Numbers cells (3,120 distinct
  values); the widest aggregate, INTEGRATED BILLING with 233 distinct file
  numbers over 234 registration rows (1,551 characters), is written in full and
  never truncated.

The distinct counts above are derived from the tree on every run, and each is
four short of its cell count because four values occur twice: A1B2, !PRCA,
!PRQS and AUPN among the 332 non-empty Prefixes cells, 21603, 366.2, 404.54 and
6930 among the 3,124 non-empty File Numbers cells.  Artifact 01 carries the
measured values.
"""

import csv
import io
import os
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import NoReturn

PROGRAM = "measure_inventory.py"

CSV_HEADER: tuple[str, ...] = (
    "record_type",
    "package_name",
    "directory_name",
    "registration",
    "on_disk",
    "has_routines_dir",
    "prefixes",
    "prefix_count",
    "file_numbers",
    "file_number_count",
    "globals_registered",
    "vdl_id",
    "routine_count",
    "lines_of_m",
    "globals_export_count",
    "metric",
    "value",
    "detail",
)

REGISTRY_HEADER: tuple[str, ...] = (
    "Package Name",
    "Directory Name",
    "Prefixes",
    "File Numbers",
    "File Names",
    "Globals",
    "VDL ID",
)

REGISTRY_FILENAME = "Packages.csv"
PACKAGES_DIRNAME = "Packages"
ROUTINES_DIRNAME = "Routines"
GLOBALS_DIRNAME = "Globals"
ROUTINE_SUFFIX = ".m"
GLOBAL_EXPORT_SUFFIX = ".zwr"
IFCAP_DIRNAME = "IFCAP"
OUTPUT_DIRECTORIES: tuple[str, ...] = ("blueprint", "understand", "data")
OUTPUT_FILENAME = "packages.csv"

DETAIL_ABSENT_ON_DISK = "registered directory absent on disk"
DETAIL_UNREGISTERED = "on-disk directory not registered"

RECORD_PACKAGE = "PACKAGE"
RECORD_DISCREPANCY = "DISCREPANCY"
RECORD_TOTAL = "TOTAL"
REGISTRATION_REGISTERED = "REGISTERED"
REGISTRATION_UNREGISTERED = "UNREGISTERED"

_NAME_INDEX = REGISTRY_HEADER.index("Package Name")
_DIRECTORY_INDEX = REGISTRY_HEADER.index("Directory Name")
_PREFIXES_INDEX = REGISTRY_HEADER.index("Prefixes")
_FILE_NUMBERS_INDEX = REGISTRY_HEADER.index("File Numbers")
_GLOBALS_INDEX = REGISTRY_HEADER.index("Globals")
_VDL_INDEX = REGISTRY_HEADER.index("VDL ID")

_READ_CHUNK = 1 << 20


class MeasurementError(Exception):
    """A fail-closed diagnosis: one stderr line, exit status 2, no output file."""


def fail(message: str) -> NoReturn:
    """Stop the run with a single-line diagnosis reported under exit status 2."""
    raise MeasurementError(message)


@dataclass
class PackageGroup:
    """One package of the registry: a name, a directory and its continuation rows."""

    package_name: str
    directory_name: str
    vdl_id: str = ""
    _prefixes: list[str] = field(default_factory=list)
    _file_numbers: list[str] = field(default_factory=list)
    _globals: list[str] = field(default_factory=list)

    def add_registration_row(self, row: Sequence[str]) -> None:
        """Fold one registry row, already forward-filled, into the group."""
        prefix = row[_PREFIXES_INDEX].strip()
        if prefix:
            self._prefixes.append(prefix)
        file_number = row[_FILE_NUMBERS_INDEX].strip()
        if file_number:
            self._file_numbers.append(file_number)
        globals_name = row[_GLOBALS_INDEX].strip()
        if globals_name:
            self._globals.append(globals_name)
        if not self.vdl_id:
            self.vdl_id = row[_VDL_INDEX].strip()

    @property
    def prefixes(self) -> list[str]:
        """Every Prefixes value of the group, sorted and unique."""
        return sorted(set(self._prefixes))

    @property
    def file_numbers(self) -> list[str]:
        """Every File Numbers value of the group, registry order, first occurrence only."""
        seen: set[str] = set()
        ordered: list[str] = []
        for value in self._file_numbers:
            if value in seen:
                continue
            seen.add(value)
            ordered.append(value)
        return ordered

    @property
    def globals_registered(self) -> list[str]:
        """Every non-empty Globals value of the group, sorted and unique."""
        return sorted(set(self._globals))


@dataclass(frozen=True)
class DirectoryInventory:
    """What one on-disk package directory holds."""

    routine_count: int
    lines_of_m: int
    globals_export_count: int
    has_routines_dir: bool


EMPTY_INVENTORY = DirectoryInventory(
    routine_count=0,
    lines_of_m=0,
    globals_export_count=0,
    has_routines_dir=False,
)


def count_lines(path: str) -> int:
    """Count the lines of a file as ``wc -l`` plus a final unterminated line."""
    newlines = 0
    size = 0
    last_byte = b""
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(_READ_CHUNK)
            if not chunk:
                break
            size += len(chunk)
            newlines += chunk.count(b"\n")
            last_byte = chunk[-1:]
    if size == 0:
        return 0
    return newlines if last_byte == b"\n" else newlines + 1


def read_registry(root: str) -> list[PackageGroup]:
    """Read ``Packages.csv`` into registration groups, forward-filling both name columns."""
    path = os.path.join(root, REGISTRY_FILENAME)
    if not os.path.isfile(path):
        fail(f"{REGISTRY_FILENAME} is missing from {root!r}")
    try:
        handle = open(path, "r", encoding="utf-8", errors="replace", newline="")
    except OSError as exc:
        fail(f"{REGISTRY_FILENAME} cannot be read: {exc.strerror or exc}")

    groups: list[PackageGroup] = []
    current: PackageGroup | None = None
    with handle:
        reader = csv.reader(handle)
        header = next(reader, None)
        if header is None:
            fail(f"{REGISTRY_FILENAME} holds no header row")
        if tuple(header) != REGISTRY_HEADER:
            fail(
                f"{REGISTRY_FILENAME} header is {','.join(header)!r}; "
                f"expected {','.join(REGISTRY_HEADER)!r}"
            )
        for row in reader:
            line_number = reader.line_num
            if not row or all(not value.strip() for value in row):
                continue
            if len(row) != len(REGISTRY_HEADER):
                fail(
                    f"{REGISTRY_FILENAME} line {line_number}: {len(row)} fields, "
                    f"expected {len(REGISTRY_HEADER)}"
                )
            package_name = row[_NAME_INDEX].strip()
            directory_name = row[_DIRECTORY_INDEX].strip()
            if package_name:
                if not directory_name:
                    fail(
                        f"{REGISTRY_FILENAME} line {line_number}: package "
                        f"{package_name!r} has no Directory Name"
                    )
                current = PackageGroup(package_name=package_name, directory_name=directory_name)
                groups.append(current)
            elif directory_name:
                if current is None:
                    fail(
                        f"{REGISTRY_FILENAME} line {line_number}: directory "
                        f"{directory_name!r} appears before any package"
                    )
                if directory_name != current.directory_name:
                    fail(
                        f"{REGISTRY_FILENAME} line {line_number}: directory "
                        f"{directory_name!r} contradicts package {current.package_name!r}, "
                        f"registered as directory {current.directory_name!r}"
                    )
            if current is None:
                fail(
                    f"{REGISTRY_FILENAME} line {line_number}: registration data appears "
                    "before any package"
                )
            current.add_registration_row(row)

    if not groups:
        fail(f"{REGISTRY_FILENAME} declares no package")
    return groups


def validate_registry(groups: Sequence[PackageGroup]) -> None:
    """Require a one-to-one mapping between package names and directory names."""
    directory_by_name: dict[str, str] = {}
    name_by_directory: dict[str, str] = {}
    for group in groups:
        known_directory = directory_by_name.get(group.package_name)
        if known_directory is None:
            directory_by_name[group.package_name] = group.directory_name
        elif known_directory != group.directory_name:
            fail(
                f"{REGISTRY_FILENAME} maps package {group.package_name!r} to two "
                f"directories: {known_directory!r} and {group.directory_name!r}"
            )
        known_name = name_by_directory.get(group.directory_name)
        if known_name is None:
            name_by_directory[group.directory_name] = group.package_name
        elif known_name != group.package_name:
            fail(
                f"{REGISTRY_FILENAME} maps directory {group.directory_name!r} to two "
                f"packages: {known_name!r} and {group.package_name!r}"
            )
    if len(directory_by_name) != len(groups):
        fail(
            f"{REGISTRY_FILENAME} holds {len(groups)} registration groups but only "
            f"{len(directory_by_name)} distinct package names"
        )
    if len(name_by_directory) != len(groups):
        fail(
            f"{REGISTRY_FILENAME} holds {len(groups)} registration groups but only "
            f"{len(name_by_directory)} distinct directory names"
        )


def measure_directory(directory: str) -> DirectoryInventory:
    """Count the routines, lines of M and global exports of one package directory."""
    # Opening the directory refuses one the run cannot traverse, before the ``isdir`` test
    # below can swallow the same error and report the package as holding no routines.  The
    # scan lists nothing and caches nothing, so no measurement depends on it.
    try:
        with os.scandir(directory):
            pass
    except OSError as exc:
        fail(f"unreadable input: {directory!r}: {exc.strerror or exc}")
    routines_dir = os.path.join(directory, ROUTINES_DIRNAME)
    globals_dir = os.path.join(directory, GLOBALS_DIRNAME)
    has_routines_dir = os.path.isdir(routines_dir)
    routine_count = 0
    lines_of_m = 0
    if has_routines_dir:
        try:
            with os.scandir(routines_dir) as entries:
                for entry in entries:
                    if not entry.name.endswith(ROUTINE_SUFFIX) or not entry.is_file():
                        continue
                    routine_count += 1
                    lines_of_m += count_lines(entry.path)
        except OSError as exc:
            fail(
                f"{ROUTINES_DIRNAME}/ under {os.path.basename(directory)!r} cannot be read: "
                f"{exc.strerror or exc}"
            )
    globals_export_count = 0
    if os.path.isdir(globals_dir):
        try:
            with os.scandir(globals_dir) as entries:
                for entry in entries:
                    if entry.name.endswith(GLOBAL_EXPORT_SUFFIX) and entry.is_file():
                        globals_export_count += 1
        except OSError as exc:
            fail(
                f"{GLOBALS_DIRNAME}/ under {os.path.basename(directory)!r} cannot be read: "
                f"{exc.strerror or exc}"
            )
    return DirectoryInventory(
        routine_count=routine_count,
        lines_of_m=lines_of_m,
        globals_export_count=globals_export_count,
        has_routines_dir=has_routines_dir,
    )


def scan_packages(root: str) -> dict[str, DirectoryInventory]:
    """Inventory every ``Packages/*/`` directory on disk, keyed by directory name."""
    packages_root = os.path.join(root, PACKAGES_DIRNAME)
    if not os.path.isdir(packages_root):
        fail(f"{PACKAGES_DIRNAME}/ is missing from {root!r}")
    try:
        entries = sorted(os.listdir(packages_root))
    except OSError as exc:
        fail(f"{PACKAGES_DIRNAME}/ cannot be listed: {exc.strerror or exc}")
    directories: dict[str, DirectoryInventory] = {}
    for entry in entries:
        directory = os.path.join(packages_root, entry)
        if not os.path.isdir(directory):
            continue
        directories[entry] = measure_directory(directory)
    if not directories:
        fail(f"{PACKAGES_DIRNAME}/ holds no package directory")
    return directories


def walk_error(error: OSError) -> None:
    """Fail closed on a directory the walk cannot read.

    ``os.walk`` reports a directory it could not list by calling this and then carries on, so
    without it an unreadable package would leave this count short, and the cross-check in
    ``verify_routine_totals`` would agree with the same short count instead of naming the path.
    """
    path = error.filename or PACKAGES_DIRNAME
    fail(f"unreadable input: {path!r}: {error.strerror or error}")


def count_routine_files_by_walk(root: str) -> int:
    """Count ``*.m`` files under any ``Routines`` directory, independently of the scan."""
    total = 0
    for directory, _subdirectories, filenames in os.walk(
        os.path.join(root, PACKAGES_DIRNAME), onerror=walk_error
    ):
        if os.path.basename(directory) != ROUTINES_DIRNAME:
            continue
        for filename in filenames:
            if filename.endswith(ROUTINE_SUFFIX):
                total += 1
    return total


def sort_key(name: str) -> tuple[str, bytes]:
    """Order names case-insensitively, breaking ties by raw bytes, without a locale."""
    return (name.casefold(), name.encode("utf-8"))


def empty_row() -> dict[str, str]:
    """A row with every column present and empty."""
    return {column: "" for column in CSV_HEADER}


def package_row(
    group: PackageGroup,
    inventory: DirectoryInventory,
    registration: str,
    on_disk: bool,
) -> dict[str, str]:
    """Build one PACKAGE row from a registration group and its on-disk inventory."""
    row = empty_row()
    row["record_type"] = RECORD_PACKAGE
    row["package_name"] = group.package_name
    row["directory_name"] = group.directory_name
    row["registration"] = registration
    row["on_disk"] = "yes" if on_disk else "no"
    row["has_routines_dir"] = "yes" if inventory.has_routines_dir else "no"
    prefixes = group.prefixes
    row["prefixes"] = ";".join(prefixes)
    row["prefix_count"] = str(len(prefixes))
    file_numbers = group.file_numbers
    row["file_numbers"] = ";".join(file_numbers)
    row["file_number_count"] = str(len(file_numbers))
    row["globals_registered"] = ";".join(group.globals_registered)
    row["vdl_id"] = group.vdl_id
    row["routine_count"] = str(inventory.routine_count)
    row["lines_of_m"] = str(inventory.lines_of_m)
    row["globals_export_count"] = str(inventory.globals_export_count)
    return row


def build_package_rows(
    groups: Sequence[PackageGroup],
    directories: dict[str, DirectoryInventory],
) -> list[dict[str, str]]:
    """One PACKAGE row per registered directory and per unregistered on-disk directory."""
    registered = {group.directory_name for group in groups}
    rows: list[dict[str, str]] = []
    for group in groups:
        rows.append(
            package_row(
                group,
                directories.get(group.directory_name, EMPTY_INVENTORY),
                REGISTRATION_REGISTERED,
                group.directory_name in directories,
            )
        )
    for directory_name in directories:
        if directory_name in registered:
            continue
        rows.append(
            package_row(
                PackageGroup(package_name="", directory_name=directory_name),
                directories[directory_name],
                REGISTRATION_UNREGISTERED,
                True,
            )
        )
    rows.sort(key=lambda row: sort_key(row["directory_name"]))
    return rows


def build_discrepancy_rows(
    groups: Sequence[PackageGroup],
    directories: dict[str, DirectoryInventory],
) -> list[dict[str, str]]:
    """One DISCREPANCY row per registry-versus-disk gap, carrying no counts."""
    registered = {group.directory_name for group in groups}
    rows: list[dict[str, str]] = []
    for group in groups:
        if group.directory_name in directories:
            continue
        row = empty_row()
        row["record_type"] = RECORD_DISCREPANCY
        row["package_name"] = group.package_name
        row["directory_name"] = group.directory_name
        row["registration"] = REGISTRATION_REGISTERED
        row["on_disk"] = "no"
        row["has_routines_dir"] = "no"
        row["detail"] = DETAIL_ABSENT_ON_DISK
        rows.append(row)
    for directory_name in directories:
        if directory_name in registered:
            continue
        row = empty_row()
        row["record_type"] = RECORD_DISCREPANCY
        row["directory_name"] = directory_name
        row["registration"] = REGISTRATION_UNREGISTERED
        row["on_disk"] = "yes"
        row["has_routines_dir"] = (
            "yes" if directories[directory_name].has_routines_dir else "no"
        )
        row["detail"] = DETAIL_UNREGISTERED
        rows.append(row)
    rows.sort(key=lambda row: sort_key(row["directory_name"]))
    return rows


def build_total_rows(
    groups: Sequence[PackageGroup],
    directories: dict[str, DirectoryInventory],
) -> list[dict[str, str]]:
    """One TOTAL row per repository metric, sorted by metric."""
    registered = {group.directory_name for group in groups}
    ifcap = directories.get(IFCAP_DIRNAME, EMPTY_INVENTORY)
    metrics = {
        "directories_unregistered_on_disk": sum(
            1 for directory_name in directories if directory_name not in registered
        ),
        "global_exports": sum(
            inventory.globals_export_count for inventory in directories.values()
        ),
        "ifcap_lines_of_m": ifcap.lines_of_m,
        "ifcap_routine_files": ifcap.routine_count,
        "lines_of_m": sum(inventory.lines_of_m for inventory in directories.values()),
        "package_dirs_on_disk": len(directories),
        "package_dirs_registered": len(groups),
        "package_names_registered": len(groups),
        "routine_files": sum(inventory.routine_count for inventory in directories.values()),
        "routines_dirs_on_disk": sum(
            1 for inventory in directories.values() if inventory.has_routines_dir
        ),
    }
    rows: list[dict[str, str]] = []
    for metric in sorted(metrics):
        row = empty_row()
        row["record_type"] = RECORD_TOTAL
        row["metric"] = metric
        row["value"] = str(metrics[metric])
        rows.append(row)
    return rows


def verify_routine_totals(
    root: str,
    package_rows: Sequence[dict[str, str]],
    total_rows: Sequence[dict[str, str]],
) -> None:
    """Require the PACKAGE-row sum, the independent walk and the recorded total to agree."""
    from_package_rows = sum(int(row["routine_count"]) for row in package_rows)
    from_walk = count_routine_files_by_walk(root)
    recorded = next(
        int(row["value"]) for row in total_rows if row["metric"] == "routine_files"
    )
    if from_package_rows != from_walk or from_package_rows != recorded:
        fail(
            f"routine totals disagree: {from_package_rows} from PACKAGE rows, "
            f"{from_walk} from an os.walk of {PACKAGES_DIRNAME}/, {recorded} recorded "
            "as the routine_files total"
        )


def render_csv(rows: Sequence[dict[str, str]]) -> str:
    """Render the rows as the committed CSV text: fixed header, ``\\n`` endings, UTF-8."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(CSV_HEADER), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({column: row.get(column, "") for column in CSV_HEADER})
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
        fail(
            f"{'/'.join(parts)}/ cannot be created: {exc.strerror or exc}"
        )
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
    """Create the data directory and publish the CSV atomically; return its relative path."""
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
            # The file is created 0600 and the rename keeps that mode, so the tree's 0644 is
            # set on the descriptor before it closes.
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


def count_noun(count: int, singular: str, plural: str) -> str:
    """Format a count with the noun that agrees with it."""
    return f"{count} {singular if count == 1 else plural}"


def main(argv: Sequence[str]) -> int:
    """Measure the tree, write ``packages.csv`` and report one summary line."""
    try:
        if len(argv) != 2:
            fail("usage: <repository root>")
        root = argv[1]
        if not os.path.isdir(root):
            fail(f"input root is not a directory: {root!r}")
        groups = read_registry(root)
        validate_registry(groups)
        directories = scan_packages(root)
        package_rows = build_package_rows(groups, directories)
        discrepancy_rows = build_discrepancy_rows(groups, directories)
        total_rows = build_total_rows(groups, directories)
        verify_routine_totals(root, package_rows, total_rows)
        text = render_csv(package_rows + discrepancy_rows + total_rows)
        written = write_output(root, text)
    except MeasurementError as exc:
        sys.stderr.write(f"{PROGRAM}: {exc}\n")
        return 2
    registered = sum(
        1 for row in package_rows if row["registration"] == REGISTRATION_REGISTERED
    )
    unregistered = len(package_rows) - registered
    summary = ", ".join(
        (
            count_noun(registered, "package", "packages"),
            count_noun(unregistered, "unregistered directory", "unregistered directories"),
            count_noun(len(discrepancy_rows), "discrepancy", "discrepancies"),
            count_noun(len(total_rows), "total", "totals"),
        )
    )
    print(f"{OUTPUT_FILENAME}: {summary} -> {written}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
