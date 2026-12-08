#!/usr/bin/env python3
"""Measure the IFCAP option census of the OPTION global export.

This script owns one measured dimension and nothing else: the options in the IFCAP
namespace of ``Packages/Kernel/Globals/19+OPTION.zwr``.  It writes each one, with its entry
point and the OPTION-file values behind it, to ``blueprint/understand/data/options.csv``, so
that no other artifact has to re-parse the export by hand.

Population rule.  An option belongs to the IFCAP namespace when piece 1 of its zero node --
field .01 NAME -- begins with ``PRC``, the prefix ``Packages.csv`` registers for the IFCAP
package (row ``IFCAP,IFCAP,PRC,410,...``).  At base commit 3c2d715 that selects 1,035 options
out of the export's 13,257: type R 619, A 155, M 171, P 45, I 28, E 10, S 6 and B 1, so 774 of
them are type R or A.

Position coding.  The zero node is position-coded by the file-19 dictionary, not numbered by
field: piece 1 NAME (.01), 2 MENU TEXT (1), 3 OUT OF ORDER MESSAGE (2), 4 TYPE (4), 5 CREATOR
(3.6), 6 LOCK (3.7), 12 PACKAGE (12).  Two of those pieces look like a package pointer and
neither may be used as one.  ``^DD(19,3.6,0)="CREATOR^P200'^VA(200,^0;5^Q"`` puts CREATOR at
piece 5, whose value 11740 is ``^VA(200,11740,0)="RADTECH,TWENTYFOUR^..."``, a VEHU demo user;
selecting on it yields the 831 options that one user created across every package -- ``PSO
OUTPUTS``, ``ONCO LIST MENU``, ``RA PROFQUICK``, ``TIU`` and ``GMRC`` options among them --
and drops 388 options that do begin with PRC.  ``^DD(19,12,0)="PACKAGE^P9.4'^DIC(9.4,^0;12^Q"``
puts PACKAGE at piece 12, which is empty on 6,137 of the 13,257 options and on OPTION 1901
itself, so it cannot define the population either.  Both pointers are emitted, as
``creator_ien`` and ``package_ien``, so either rule stays auditable from the file.

Entry point.  Field 25 ROUTINE names the routine an option runs; when it is empty, the entry
action in field 20 carries the call.  ``entry_field`` records which node supplied the value,
``entry_routine`` the routine it resolves to and ``entry_tag`` the tag when the value states
one -- including a ``TAG^ROUTINE`` value whose argument list follows the routine, as in
``EN^RCRPDR(0)``, where the tag is stated and the routine is still what the entry point
resolves to; ``entry_point`` is the resolved target, the form a consumer matches against
``closures.csv``.  An option with neither node is a menu or a placeholder: 195 of the 1,035
rows carry no entry point, and those rows are exactly the ones absent from ``closures.csv``.

Every selected row is emitted, unfiltered.  A consumer counts the ``type`` column and filters
it; the file carries no totals row, no comment line and no extra column.  Values are preserved
verbatim -- one level of ZWR doubled-quote unescaping and nothing else, no trimming, no
normalisation, no case folding -- because a normalised cell cannot be checked against the
export it came from.

Usage: ``measure_options.py <repository root>``.

The script reads the export line by line and never holds it whole.  It exits 0 on success with
one summary line on stdout.

The five Understand scripts share one failure contract.  Exit status 2 means the run could not
do its work -- a missing or extra argument, a root that is not a directory, the option export
absent, the export unparsable, or any other failure before the CSV is published -- and nothing
was written, because a partial CSV would read as a complete measurement.  Exit status 1 is
never used here: it is reserved for ``check_docs.py``'s report that holds a ``FAIL`` row.  Every
fatal path writes exactly one line to stderr, beginning with this script's own file name and a
colon -- ``measure_options.py: <message>`` -- with no ``error:`` prefix and no second line, and
it names the path at fault.  Two runs over the same tree produce byte-identical output.
"""

import csv
import os
import re
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.

# Input and output locations are relative to the repository root given on the command line;
# they are never absolute, so the committed CSV and every message stay portable.
PROGRAM = "measure_options.py"
OPTION_EXPORT = "Packages/Kernel/Globals/19+OPTION.zwr"
OUTPUT_PATH = "blueprint/understand/data/options.csv"

# The IFCAP package's registered name prefix in Packages.csv, and thus the namespace this
# census measures.  Uppercase-sensitive, and applied to piece 1 of the zero node only.
IFCAP_PREFIX = "PRC"

HEADER = (
    "ien",
    "name",
    "menu_text",
    "type",
    "entry_action",
    "action",
    "entry_point",
    "entry_routine",
    "entry_tag",
    "entry_field",
    "package_ien",
    "creator_ien",
)

# ``^DIC(19,<ien>,<single numeric subscript>)="<value>"``.  Only nodes with one numeric
# subscript are matched, which is exactly what fields 0, 15, 20 and 25 are; the deeper nodes of
# the entry-point name, the menu tree and the word-processing text fall through.
_NUMERIC_NODE = re.compile(r"^\^DIC\(19,([0-9]+),([0-9]+)\)=(.*)$")

# The two action nodes an option can be entered through: field 20 ENTRY ACTION and field 25
# ROUTINE.  Every other numeric subscript is ignored.
_ACTION_SUBSCRIPTS = ("20", "25")

# A bare routine name, a ``TAG^ROUTINE`` reference, and any ``^ROUTINE`` reference inside a
# longer line of M.  Used in this order to resolve one option's entry point.
_BARE_ROUTINE = re.compile(r"^[%A-Za-z][%A-Za-z0-9]*$")
_TAG_ROUTINE = re.compile(r"^[%A-Za-z][%A-Za-z0-9]*\^[%A-Za-z][%A-Za-z0-9]*$")
_TAG_ROUTINE_CALL = re.compile(r"^([%A-Za-z][%A-Za-z0-9]*)\^([%A-Za-z][%A-Za-z0-9]*)\s*\(")
_ROUTINE_REFERENCE = re.compile(r"\^([%A-Za-z][%A-Za-z0-9]*)")


class Fatal(Exception):
    """An input problem that stops the run with one line on stderr and exit status 2."""


def fail(message):
    """Report the family's single failure line on stderr and return the fatal exit status."""
    sys.stderr.write(f"{PROGRAM}: {message}\n")
    return 2


def _decode(raw):
    """Decode one line of the export, tolerating the legacy bytes it carries.

    Exactly one line of the base-commit export is not valid UTF-8: a word-processing sentence
    whose byte 0xb7 is a Latin-1 middle dot.  Latin-1 maps every byte to one character, so
    falling back to it for such a line loses nothing and guesses nothing.
    """
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def _value(raw, where):
    """Return the M value of a ZWR ``=`` item, unquoting a string literal.

    ZWR writes an embedded double quote as two, so ``""`` collapses to ``"``.  A value with
    unbalanced quoting cannot be read faithfully and is reported rather than guessed.
    """
    if raw.startswith('"'):
        if len(raw) < 2 or not raw.endswith('"'):
            raise Fatal(f"{where}: unterminated ZWR string value")
        return raw[1:-1].replace('""', '"')
    if '"' in raw:
        raise Fatal(f"{where}: malformed ZWR value")
    return raw


def _piece(pieces, number):
    """Return 1-based piece ``number`` of a zero node, or "" when the node is shorter."""
    if len(pieces) < number:
        return ""
    return pieces[number - 1]


def _resolve_entry_point(source):
    """Resolve one option's entry point to (entry_point, entry_routine, entry_tag).

    A bare routine name is its own entry point.  A whole ``TAG^ROUTINE`` value keeps both
    halves.  A ``TAG^ROUTINE`` value that carries a parenthesised argument list states a tag as
    plainly as one that does not, so the tag is kept, while the entry point stays the routine
    name that ``closures.csv`` matches.  Anything else -- an entry action such as
    ``S PRCHDELV=1`` or ``D EN^X`` -- names its routine after a caret, and the last such
    reference is the one the session ends in, whose tag no longer line of M can be attributed
    to the option.  A value naming no routine at all resolves to nothing rather than to a guess.
    """
    if not source:
        return "", "", ""
    if _BARE_ROUTINE.match(source):
        return source, source, ""
    if _TAG_ROUTINE.match(source):
        tag, _, routine = source.partition("^")
        return source, routine, tag
    call = _TAG_ROUTINE_CALL.match(source)
    if call:
        return call.group(2), call.group(2), call.group(1)
    references = _ROUTINE_REFERENCE.findall(source)
    if references:
        return references[-1], references[-1], ""
    return "", "", ""


def scan(export_path):
    """Read the export once and return (zero_nodes, population, fields).

    ``population`` maps an option IEN to its zero node's pieces and ``fields`` maps an action
    field number to ``{ien: value}`` for the nodes that were present.  Nodes are keyed by IEN
    rather than read in file order because the zero, action and text nodes of one option are
    not guaranteed to be contiguous.
    """
    zero_nodes = 0
    population = {}
    fields = {name: {} for name in _ACTION_SUBSCRIPTS}

    with open(export_path, "rb") as handle:
        for number, raw in enumerate(handle, 1):
            line = _decode(raw)
            if line.endswith("\n"):
                line = line[:-1]
            if line.endswith("\r"):
                line = line[:-1]
            match = _NUMERIC_NODE.match(line)
            if not match:
                continue

            where = f"{OPTION_EXPORT}:{number}"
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
                if pieces[0].startswith(IFCAP_PREFIX):
                    if ien in population:
                        raise Fatal(f"{where}: duplicate zero node for option IEN {ien}")
                    population[ien] = pieces
            elif subscript in _ACTION_SUBSCRIPTS:
                fields[subscript][ien] = _value(match.group(3), where)

    return zero_nodes, population, fields


def build_rows(population, fields):
    """Return the CSV rows, ordered by IEN as an integer so 1803 precedes 10270."""
    rows = []
    for ien in sorted(population):
        pieces = population[ien]
        entry_action = fields["20"].get(ien, "")
        action = fields["25"].get(ien, "")
        if action:
            entry_field = "25"
        elif entry_action:
            entry_field = "20"
        else:
            entry_field = ""
        entry_point, entry_routine, entry_tag = _resolve_entry_point(action or entry_action)
        rows.append(
            (
                str(ien),
                _piece(pieces, 1),
                _piece(pieces, 2),
                _piece(pieces, 4),
                entry_action,
                action,
                entry_point,
                entry_routine,
                entry_tag,
                entry_field,
                _piece(pieces, 12),
                _piece(pieces, 5),
            )
        )
    return rows


def validate(rows, zero_nodes, population):
    """Refuse to write a CSV whose counts and keying do not hold together."""
    if zero_nodes == 0:
        raise Fatal(f"{OPTION_EXPORT}: no ^DIC(19,<ien>,0) node found")
    if not rows:
        raise Fatal(f"{OPTION_EXPORT}: no option name begins with {IFCAP_PREFIX}")
    if len(rows) != len(population):
        raise Fatal(
            f"{OPTION_EXPORT}: {len(population)} options in the population, {len(rows)} rows"
        )
    if len({row[0] for row in rows}) != len(rows):
        raise Fatal(f"{OPTION_EXPORT}: duplicate option IEN in the measured population")

    type_counts = {}
    for row in rows:
        type_counts[row[3]] = type_counts.get(row[3], 0) + 1
    if sum(type_counts.values()) != len(rows):
        raise Fatal(f"{OPTION_EXPORT}: option type counts do not sum to the row count")

    # ``entry_field`` must name the node the entry point was read from, and a row that names a
    # field must carry that node's value.  A mismatch means the action nodes and the rows
    # drifted apart, which no reader of the CSV could detect.
    for row in rows:
        if row[9] == "25" and not row[5]:
            raise Fatal(f"{OPTION_EXPORT}: option IEN {row[0]} claims field 25 with no value")
        if row[9] == "20" and not row[4]:
            raise Fatal(f"{OPTION_EXPORT}: option IEN {row[0]} claims field 20 with no value")
        if not row[9] and (row[4] or row[5]):
            raise Fatal(
                f"{OPTION_EXPORT}: option IEN {row[0]} carries an action node it names no field for"
            )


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
            "%s/ resolves outside the input root, so the write is refused: %s"
            % ("/".join(parts), resolved)
        )
    try:
        os.makedirs(nominal, exist_ok=True)
    except OSError as error:
        raise Fatal(
            "%s/ cannot be created: %s" % ("/".join(parts), error.strerror or error)
        )
    created = os.path.realpath(nominal)
    if created != resolved_root and not created.startswith(prefix):
        raise Fatal(
            "%s/ resolves outside the input root, so the write is refused: %s"
            % ("/".join(parts), created)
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
    """Write the CSV beside a temporary file and publish it only once complete.

    A destination directory that cannot be created, or a file that cannot be published,
    raises ``Fatal`` naming the output path, so the message never names an export that was
    read successfully.
    """
    parts = OUTPUT_PATH.split("/")[:-1]
    directory = prepare_output_directory(root, parts)
    target = os.path.join(directory, OUTPUT_PATH.split("/")[-1])

    temporary = ""
    try:
        descriptor, temporary = open_temporary(directory, ".options-", ".csv")
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(HEADER)
            writer.writerows(rows)
            # The temporary is created 0600 and the rename keeps it, so set the tree's 0644
            # before publishing.
            os.fchmod(stream.fileno(), 0o644)
        os.replace(temporary, target)
    except OSError as error:
        raise Fatal(f"{OUTPUT_PATH} cannot be written: {error.strerror or error}")
    finally:
        if temporary and os.path.exists(temporary):
            # A cleanup that cannot finish must not replace the failure already being reported
            # with an exception of its own, which would leave the run with no single line.
            try:
                os.unlink(temporary)
            except OSError:
                pass


def main(argv):
    """Run the measurement and return the process exit status."""
    if len(argv) != 2:
        return fail("usage: <repository root>")

    root = argv[1]
    if not os.path.isdir(root):
        return fail(f"input root is not a directory: {root!r}")

    export_path = os.path.join(root, *OPTION_EXPORT.split("/"))
    if not os.path.isfile(export_path):
        return fail(f"missing input file: {OPTION_EXPORT}")

    try:
        zero_nodes, population, fields = scan(export_path)
    except Fatal as error:
        return fail(str(error))
    except OSError as error:
        return fail(f"{OPTION_EXPORT}: {error.strerror or error}")

    try:
        rows = build_rows(population, fields)
        validate(rows, zero_nodes, population)
        write_csv(root, rows)
    except Fatal as error:
        return fail(str(error))

    counts = {}
    for row in rows:
        counts[row[3]] = counts.get(row[3], 0) + 1
    reports = counts.get("R", 0)
    actions = counts.get("A", 0)
    entry_points = sum(1 for row in rows if row[6])
    print(
        f"options.csv: {len(rows)} {IFCAP_PREFIX} options (R {reports}, A {actions}, "
        f"others {len(rows) - reports - actions}), {entry_points} with an entry point"
        f" -> {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
