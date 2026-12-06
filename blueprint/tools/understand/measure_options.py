#!/usr/bin/env python3
"""Measure the IFCAP option population of the OPTION global export.

This script owns one measured dimension and nothing else: the options registered to
the IFCAP package in ``Packages/Kernel/Globals/19+OPTION.zwr``.  It writes each one,
with its entry point, entry action, exit action and description, to
``blueprint/understand/data/options.csv``, so that no other artifact has to re-parse
the 19,699,372-byte export by hand.

Population rule: an option belongs to IFCAP when piece 5 of its zero node
``^DIC(19,<ien>,0)`` is the package pointer ``11740``.  At base commit 3c2d715 that
selects 831 options: type R 619, M 126, A 43, P 31, E 8, S 3, B 1.

Two different populations of "IFCAP options" exist in this project, and they are not
interchangeable.  This CSV is defined by the package pointer and answers 831 options,
619 of them type R and 43 type A.  ``04-current-state-functional-specification.md``
measures a name-prefix population instead (options whose name starts with PRC) and
reports 1,035 options, 619 type R, 155 type A and 774 type R-or-A.  Both figures are
correct for what they measure; neither may be "fixed" into the other.  ``measure_tiers.py``
and the effort artifacts classify the population this script owns, so widening the
selection here would hand them a population the plan never classified.

Every selected row is emitted, unfiltered: the 662 type R-or-A options the blueprints
cite are derived from the ``type`` column, and the remaining 169 rows (types M, P, E,
S and B) stay in the file.  A consumer counts; it does not find a totals row.

Usage: ``measure_options.py <repository root>``.

The script reads the export line by line and never holds it whole.  It exits 0 on
success with one summary line on stdout; any input problem exits non-zero with exactly
one line on stderr and no output file, because a partial CSV would read as a complete
measurement.  Two runs over the same tree produce byte-identical output.
"""

import csv
import os
import re
import sys
import tempfile

# Input and output locations are relative to the repository root given on the command
# line; they are never absolute, so the committed CSV and every message stay portable.
OPTION_EXPORT = "Packages/Kernel/Globals/19+OPTION.zwr"
OUTPUT_PATH = "blueprint/understand/data/options.csv"

# The IFCAP package's file-number pointer in OPTION field 5 (piece 5 of the zero node).
IFCAP_PACKAGE_POINTER = "11740"

HEADER = (
    "ien",
    "option_name",
    "menu_text",
    "type",
    "package_pointer",
    "entry_point",
    "entry_action",
    "exit_action",
    "description",
    "zero_node_raw",
)

# ``^DIC(19,<ien>,<single numeric subscript>)="<value>"``.  Only nodes with one numeric
# subscript are matched, which is exactly what fields 0, 15, 20 and 25 are; the deeper
# nodes of the entry-point name, the menu tree and the word-processing text fall through.
_NUMERIC_NODE = re.compile(r"^\^DIC\(19,([0-9]+),([0-9]+)\)=(.*)$")

# The description is the first line of word-processing node 1; node 1,0 is that node's
# header (piece 3 of it is the line count), not the description itself.
_DESCRIPTION_NODE = re.compile(r"^\^DIC\(19,([0-9]+),1,1,0\)=(.*)$")

# Field number -> the column its value becomes.
_ACTION_SUBSCRIPTS = {"15": "exit_action", "20": "entry_action", "25": "entry_point"}


class Fatal(Exception):
    """An input problem that stops the run with one line on stderr."""


def _decode(raw):
    """Decode one line of the export, tolerating the legacy bytes it carries.

    Exactly one line of the base-commit export is not valid UTF-8: node
    ``^DIC(19,11229,1,6,0)`` at line 93338, whose byte 0xb7 is a Latin-1 middle dot in a
    word-processing sentence.  Latin-1 maps every byte to one character, so falling back
    to it for such a line loses nothing and guesses nothing.
    """
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def _value(raw, where):
    """Return the M value of a ZWR ``=`` item, unquoting a string literal.

    ZWR writes an embedded double quote as two, so ``""`` collapses to ``"``.  A value
    with unbalanced quoting cannot be read faithfully and is reported rather than guessed.
    """
    if raw.startswith('"'):
        if len(raw) < 2 or not raw.endswith('"'):
            raise Fatal(f"{where}: unterminated ZWR string value")
        return raw[1:-1].replace('""', '"')
    if raw.endswith('"'):
        raise Fatal(f"{where}: malformed ZWR value")
    return raw


def scan(export_path):
    """Read the export once and return (zero_nodes, population, fields, descriptions).

    ``population`` maps an option IEN to a ``(pieces, zero_node_value)`` pair, ``fields``
    maps a field number to ``{ien: value}`` for the nodes that were present, and
    ``descriptions`` maps an option IEN to its node 1,1,0 text.  Nodes are keyed by IEN
    rather than read in file order because the value, action and description nodes of one
    option are not guaranteed to be contiguous.
    """
    zero_nodes = 0
    population = {}
    fields = {name: {} for name in _ACTION_SUBSCRIPTS}
    descriptions = {}

    with open(export_path, "rb") as handle:
        for number, raw in enumerate(handle, 1):
            line = _decode(raw)
            if line.endswith("\n"):
                line = line[:-1]
            if line.endswith("\r"):
                line = line[:-1]
            where = f"{OPTION_EXPORT}:{number}"

            match = _NUMERIC_NODE.match(line)
            if match:
                ien = int(match.group(1))
                subscript = match.group(2)
                if subscript == "0":
                    zero_nodes += 1
                    value = _value(match.group(3), where)
                    pieces = value.split("^")
                    if len(pieces) < 5:
                        raise Fatal(
                            f"{where}: zero node has {len(pieces)} pieces, expected at least 5"
                        )
                    if pieces[4].rstrip(" ") == IFCAP_PACKAGE_POINTER:
                        if ien in population:
                            raise Fatal(f"{where}: duplicate zero node for option IEN {ien}")
                        population[ien] = (pieces, value)
                elif subscript in _ACTION_SUBSCRIPTS:
                    fields[subscript][ien] = _value(match.group(3), where)
                continue

            match = _DESCRIPTION_NODE.match(line)
            if match:
                descriptions[int(match.group(1))] = _value(match.group(2), where)

    return zero_nodes, population, fields, descriptions


def build_rows(population, fields, descriptions):
    """Return the CSV rows, ordered by IEN as an integer so 1803 precedes 10270."""
    rows = []
    for ien in sorted(population):
        pieces, zero_node_raw = population[ien]
        rows.append(
            (
                str(ien),
                pieces[0].rstrip(" "),
                pieces[1].rstrip(" "),
                pieces[3].rstrip(" "),
                pieces[4].rstrip(" "),
                fields["25"].get(ien, ""),
                fields["20"].get(ien, ""),
                fields["15"].get(ien, ""),
                descriptions.get(ien, ""),
                zero_node_raw,
            )
        )
    return rows


def validate(rows, zero_nodes, population, fields):
    """Refuse to write a CSV whose counts and keying do not hold together."""
    if zero_nodes == 0:
        raise Fatal(f"{OPTION_EXPORT}: no ^DIC(19,<ien>,0) node found")
    if len({row[0] for row in rows}) != len(rows):
        raise Fatal(f"{OPTION_EXPORT}: duplicate option IEN in the measured population")

    type_counts = {}
    for row in rows:
        type_counts[row[3]] = type_counts.get(row[3], 0) + 1
    if sum(type_counts.values()) != len(rows):
        raise Fatal(f"{OPTION_EXPORT}: option type counts do not sum to the row count")

    # An entry-point node whose option is in the population but has no row would mean the
    # IEN keying above is broken; catch it here rather than emit an inconsistent CSV.
    emitted = {row[0] for row in rows}
    for ien in fields["25"]:
        if ien in population and str(ien) not in emitted:
            raise Fatal(f"{OPTION_EXPORT}: entry-point node for option IEN {ien} has no row")


def write_csv(root, rows):
    """Write the CSV beside a temporary file and publish it only once complete."""
    target = os.path.join(root, *OUTPUT_PATH.split("/"))
    directory = os.path.dirname(target)
    os.makedirs(directory, exist_ok=True)

    descriptor, temporary = tempfile.mkstemp(prefix=".options-", suffix=".csv", dir=directory)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(HEADER)
            writer.writerows(rows)
        os.chmod(temporary, 0o644)
        os.replace(temporary, target)
    except BaseException:
        if os.path.exists(temporary):
            os.unlink(temporary)
        raise


def main(argv):
    """Run the measurement and return the process exit status."""
    if len(argv) != 2:
        sys.stderr.write("error: usage: measure_options.py <repository root>\n")
        return 2

    root = argv[1]
    if not os.path.isdir(root):
        sys.stderr.write(f"error: input root is not a directory: {root}\n")
        return 2

    export_path = os.path.join(root, *OPTION_EXPORT.split("/"))
    if not os.path.isfile(export_path):
        sys.stderr.write(f"error: missing input file: {OPTION_EXPORT}\n")
        return 1

    try:
        zero_nodes, population, fields, descriptions = scan(export_path)
        rows = build_rows(population, fields, descriptions)
        validate(rows, zero_nodes, population, fields)
        write_csv(root, rows)
    except Fatal as error:
        sys.stderr.write(f"error: {error}\n")
        return 1
    except OSError as error:
        sys.stderr.write(f"error: {OPTION_EXPORT}: {error.strerror or error}\n")
        return 1

    counts = {}
    for row in rows:
        counts[row[3]] = counts.get(row[3], 0) + 1
    reports = counts.get("R", 0)
    actions = counts.get("A", 0)
    others = len(rows) - reports - actions
    print(
        f"options.csv: {len(rows)} IFCAP options (R {reports}, A {actions}, others {others})"
        f" -> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
