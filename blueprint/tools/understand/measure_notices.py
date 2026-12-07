#!/usr/bin/env python3
"""Measure the VA directive notice census and the hard-MUMPS construct census.

Usage::

    python3 blueprint/tools/understand/measure_notices.py <repository root>

The input root is ``argv[1]`` and is never hardcoded. The script reads every
``Packages/<package>/Routines/<routine>.m`` under that root, read-only, and
writes exactly one file, ``<root>/blueprint/understand/data/notices.csv``,
whose parent directory it creates when absent. Nothing else is written and no
file under ``Packages/`` is touched.

This script is the sole owner of this measured dimension: the notice census and
the construct census below are quoted by the Understand artifacts and are never
recounted elsewhere.

Shape
-----

One row per measured metric, thirteen data rows in metric order, under this
header line::

    metric_id,metric_name,pattern_or_rule,files_matched,lines_matched,scope,derivation

``files_matched``
    The number of routine files holding at least one line that satisfies the
    row's rule; on N-01, the number of routine files scanned.
``lines_matched``
    The number of matching lines across the corpus. On N-01 it is the number of
    ``"\\n"`` bytes, the value ``wc -l`` reports for the corpus; on N-04 it is
    the complement defined on the row itself.
``scope``
    ``Packages/*/Routines/*.m`` on every row. The census spans the whole export,
    ``Uncategorized`` included, so no package can be excluded to lower a count.
``pattern_or_rule``
    The line-level test literally, never a parse of M, applied to the line's
    content without its terminating newline, so a pattern ending in ``\\s``
    cannot be satisfied by the line break. The patterns are
    deliberately simple and are an upper bound on the construct they name: a
    comment that mentions ``XECUTE`` counts, and a routine that cannot reach a
    construct still counts when the text is there.
``derivation``
    The step that produced the row, so a reader can re-derive the count without
    reading this file's source.

The rows
--------

One row per metric. N-01 to N-04 measure the VA directive notice, N-05 to N-12
the hard-MUMPS constructs that decide what can be ported, and N-13 the RPC
surface. Each row's identifier, name, rule and derivation are held in
``NOTICE_ROWS`` and ``PATTERN_ROWS``, their only written form because the CSV is
rendered from them, so this section names the groups and points at those
constants rather than repeating the rows.

N-10 to N-12 are the unguarded-global-write family: a SET, KILL or MERGE whose
argument begins with a global root is the write path a port must never
reproduce, and these counts are why the router of a ported display can be shown
to be read-only.

The notice is not one sentence. The corpus words it as ``Per VHA Directive
10-93-142``, ``Per VHA Directive 2004-038``, ``Per VA Directive 6402``,
``Per VHA Directive 97-033`` and further variants, with and without a trailing
full stop, and at least one routine misstates its own directive number. Matching
the phrase ``should not be modified`` counts every variant; matching one wording
undercounts badly.

How the published values are held
---------------------------------

The pattern published on a row is the authority for that row's count: each pair
is what the row's own expression measures over the corpus, and a figure is never
adjusted to match a prose statement of it. N-06 and N-12 are written at their
measured values on that rule. A reader re-derives a pair by running the row's
published pattern over ``Packages/*/Routines/*.m`` -- ``grep -lP`` counts the
files and ``grep -hP`` the lines -- rather than comparing it with a quoted total.

N-13 carries the open or proxy-enabled RPC context family no N-01 to N-12 row
measures. It is additive, and no citation of an earlier row moves because of it.

What the census deliberately does not record
--------------------------------------------

Counts only: no routine name, no routine text, no path and no timestamp. That
keeps the committed file free of routine content, and it keeps a scan of
``blueprint/`` for placeholder words from being tripped by a real routine name
whose last three letters spell the common abbreviation for an unfinished item.

Behaviour
---------

Fail-closed, on the family contract the five Understand scripts share. Exit status
``0`` means the census was written, exit status ``2`` means the run could not do
its work and leaves no output file, and exit status ``1`` is never used here
because it is reserved for ``check_docs.py``'s report that holds a ``FAIL`` row.
Every fatal path exits ``2`` having written exactly one line to stderr, beginning
with this script's own file name and a colon -- ``measure_notices.py: <message>``
-- with no ``error:`` prefix and no second line: when ``argv[1]`` is missing or is
not a directory, when ``Packages/`` is absent under it, when a directory under
``Packages/`` cannot be read, when a candidate ``.m`` path fails ``os.stat`` or
is not a regular file (a FIFO or a device node is refused rather than allowed to
block the run), when the walk finds no ``.m`` file at all (a zero-file census
means the wrong root, never an empty repository), when a routine file cannot be
read, when the CSV cannot be created, written or moved into place, or when the
counts fail their own cross-checks N-02 + N-04 = N-01, N-03 >= N-02 and
N-07 <= N-06.

Deterministic. Rows appear in metric order, line endings are ``"\\n"``, and no
timestamp, absolute path or locale-dependent ordering enters the file, so two
runs produce byte-identical output. The destination directory is resolved and
required to sit inside the input root before it is created and again afterwards,
so a symbolic link planted under the root cannot redirect the write outside it.
Output goes to a temporary file created with ``os.open`` and
``O_CREAT|O_EXCL|O_NOFOLLOW`` in that resolved directory, given the tree's 0644
mode, and moved into place with ``os.replace`` only after the whole scan and its
cross-checks have passed.

Quiet and bounded. One summary line on stdout on success. The scan holds one
line of source text at a time and never a whole routine file as text, reads
``Packages/`` only, and writes only the CSV, so no M global, no Docker command
and no recording script is involved.
"""

from __future__ import annotations

import csv
import os
import re
import stat
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.
from typing import Iterator, NoReturn

PROGRAM = "measure_notices.py"
PHRASE = "should not be modified"
OUTPUT_RELATIVE = os.path.join("blueprint", "understand", "data", "notices.csv")
SCOPE = "Packages/*/Routines/*.m"
COLUMNS = (
    "metric_id",
    "metric_name",
    "pattern_or_rule",
    "files_matched",
    "lines_matched",
    "scope",
    "derivation",
)

#: The notice rows, assembled from the scan's own tallies rather than from one
#: pattern: (metric_id, metric_name, pattern_or_rule, derivation).
NOTICE_ROWS: tuple[tuple[str, str, str, str], ...] = (
    (
        "N-01",
        "routines scanned",
        "every Packages/<package>/Routines/<routine>.m file, sorted by path",
        "corpus walk of every Routine/ folder; lines_matched is the number of "
        "'\\n' bytes in the corpus, the value wc -l reports",
    ),
    (
        "N-02",
        "line-3 VA directive notice",
        "line index 2 contains 'should not be modified'",
        "line 3 (1-based) contains the phrase; a routine has at most one third "
        "line, so files_matched equals lines_matched",
    ),
    (
        "N-03",
        "notice text anywhere in the file",
        "any line contains 'should not be modified'",
        "any line contains the phrase, so a routine carrying it off line 3 "
        "counts here and not in N-02, and a routine carrying it twice adds two "
        "lines",
    ),
    (
        "N-04",
        "routines without a line-3 notice",
        "complement of N-02 over the corpus",
        "complement of N-02: each routine contributes one line-3 position, so "
        "files_matched and lines_matched are both the routines whose third line "
        "does not carry the notice",
    ),
)

#: The pattern rows: (metric_id, metric_name, pattern_or_rule, pattern,
#: derivation). The pattern_or_rule string is the row's evidence in the CSV, so
#: it is written exactly as compiled.
PATTERN_ROWS: tuple[tuple[str, str, str, re.Pattern[str], str], ...] = (
    (
        "N-05",
        "name indirection",
        r'(?<!"")@',
        re.compile(r'(?<!"")@'),
        "line holds an @ that two double quotes do not precede; an M string "
        "escapes a quote by doubling it, so the excluded form is an escaped "
        "quote rather than an indirection",
    ),
    (
        "N-06",
        "XECUTE, keyword or X command",
        r"(?<![\w%$])(?:XECUTE|X)\s",
        re.compile(r"(?<![\w%$])(?:XECUTE|X)\s"),
        "line holds XECUTE or the X command followed by whitespace, comments "
        "included; the pattern published on this row is the authority for the "
        "count, which is never adjusted to match a prose statement of it",
    ),
    (
        "N-07",
        "XECUTE keyword alone",
        "XECUTE",
        re.compile(r"XECUTE"),
        "any occurrence of the case-sensitive string XECUTE, inside a longer "
        "identifier or a comment included; N-07 never exceeds N-06",
    ),
    (
        "N-08",
        "ZSYSTEM, ZSY or $ZF",
        r"(ZSYSTEM|ZSY\b|\$ZF|\$ZSYSTEM)",
        re.compile(r"(ZSYSTEM|ZSY\b|\$ZF|\$ZSYSTEM)"),
        "line holds ZSYSTEM, a ZSY token, $ZF or $ZSYSTEM: the operating-system "
        "and special-function entry points",
    ),
    (
        "N-09",
        "OPEN command",
        r"(?<![\w%$])(?:OPEN|O)\s*[:\s]",
        re.compile(r"(?<![\w%$])(?:OPEN|O)\s*[:\s]"),
        "line holds OPEN or the O command, followed by an optional device "
        "parameter colon or by whitespace",
    ),
    (
        "N-10",
        "SET on a global root",
        r"(?<![\w%$])S\s+\^",
        re.compile(r"(?<![\w%$])S\s+\^"),
        "line holds the S command, whitespace and a global root: an unguarded "
        "global write",
    ),
    (
        "N-11",
        "KILL on a global root",
        r"(?<![\w%$])K(?:ILL)?\s+\^",
        re.compile(r"(?<![\w%$])K(?:ILL)?\s+\^"),
        "line holds the K or KILL command, whitespace and a global root: an "
        "unguarded global write",
    ),
    (
        "N-12",
        "MERGE on a global root",
        r"(?<![\w%$])M(?:MERGE)?\s+\^",
        re.compile(r"(?<![\w%$])M(?:MERGE)?\s+\^"),
        "line holds the M or MERGE command, whitespace and a global root: an "
        "unguarded global write; the pattern published on this row is the "
        "authority for the count, which is never adjusted to match a prose "
        "statement of it",
    ),
    (
        "N-13",
        "proxy-enabled RPC context reference",
        r"\^(?:XWB|XOB|XUP|XUS|XQAL)[%\w]*",
        re.compile(r"\^(?:XWB|XOB|XUP|XUS|XQAL)[%\w]*"),
        "line names a routine whose basename starts with XWB, XOB, XUP, XUS or "
        "XQAL: an open or proxy-enabled RPC or VistALink context",
    ),
)


def _fail(message: str) -> NoReturn:
    """Report one failure line on stderr and stop the run with the family's exit status 2."""
    print(f"{PROGRAM}: {message}", file=sys.stderr)
    raise SystemExit(2)


def _walk_error(error: OSError) -> None:
    """Fail closed on a directory the walk cannot read."""
    path = error.filename or "directory"
    _fail(f"unreadable input: {path!r}: {error.strerror or error}")


def _resolve_root(argv: list[str]) -> str:
    """Return the validated repository root named by ``argv[1]``."""
    if len(argv) != 2:
        _fail("usage: <repository root>")
    root = argv[1]
    if not os.path.isdir(root):
        _fail(f"input root is not a directory: {root!r}")
    if not os.path.isdir(os.path.join(root, "Packages")):
        _fail(f"no Packages/ directory under input root: {root!r}")
    return root


def _routine_paths(root: str) -> Iterator[str]:
    """Yield every routine file under ``root`` in a stable order, refusing an unreadable corpus.

    A directory the walk cannot list, or a candidate that is not a regular file, is
    fatal rather than skipped: either one would publish a count smaller than the tree
    holds, or block the run on a FIFO or a device node.
    """
    for dirpath, dirnames, filenames in os.walk(
        os.path.join(root, "Packages"), onerror=_walk_error
    ):
        dirnames.sort()
        if os.path.basename(dirpath) != "Routines":
            continue
        for name in sorted(filenames):
            if not name.endswith(".m"):
                continue
            path = os.path.join(dirpath, name)
            relative = os.path.relpath(path, root)
            try:
                mode = os.stat(path).st_mode
            except OSError as error:
                _fail(f"cannot stat routine file {relative}: {error.strerror or error}")
            if not stat.S_ISREG(mode):
                _fail(f"not a regular file: {relative}")
            yield path


def _scan(root: str) -> dict[str, tuple[int, int]]:
    """Measure the corpus and return ``{metric_id: (files, lines)}``."""
    counts = {row[0]: [0, 0] for row in PATTERN_ROWS}
    files_scanned = 0
    newline_bytes = 0
    line3_files = 0
    phrase_files = 0
    phrase_lines = 0

    for path in _routine_paths(root):
        files_scanned += 1
        hit = dict.fromkeys(counts, False)
        notice_on_line3 = False
        file_phrase_lines = 0
        try:
            with open(path, "rb") as handle:
                for line_number, raw in enumerate(handle, start=1):
                    newline_bytes += raw.count(b"\n")
                    # The test runs on the line's content, not on its
                    # terminator: a trailing "\n" would otherwise satisfy a
                    # pattern ending in \s and count every line whose last token
                    # is the command letter, which `grep` never reports.
                    line = raw.rstrip(b"\n").decode("utf-8", errors="replace")
                    if PHRASE in line:
                        file_phrase_lines += 1
                        if line_number == 3:
                            notice_on_line3 = True
                    for metric_id, _name, _rule, pattern, _derivation in PATTERN_ROWS:
                        if pattern.search(line) is not None:
                            counts[metric_id][1] += 1
                            hit[metric_id] = True
        except OSError as error:
            relative = os.path.relpath(path, root)
            _fail(f"cannot read routine file {relative}: {error.strerror or error}")
        for metric_id, matched in hit.items():
            if matched:
                counts[metric_id][0] += 1
        if notice_on_line3:
            line3_files += 1
        if file_phrase_lines:
            phrase_files += 1
            phrase_lines += file_phrase_lines

    if files_scanned == 0:
        _fail(f"no routine files found under {os.path.join(root, 'Packages')!r}")

    measured = {
        metric_id: (values[0], values[1]) for metric_id, values in counts.items()
    }
    measured["N-01"] = (files_scanned, newline_bytes)
    measured["N-02"] = (line3_files, line3_files)
    measured["N-03"] = (phrase_files, phrase_lines)
    measured["N-04"] = (files_scanned - line3_files, files_scanned - line3_files)
    return measured


def _verify(measured: dict[str, tuple[int, int]]) -> None:
    """Stop the run when the census contradicts its own cross-checks."""
    total_files = measured["N-01"][0]
    line3_files, line3_lines = measured["N-02"]
    phrase_files, phrase_lines = measured["N-03"]
    complement_files = measured["N-04"][0]
    xecute_files = measured["N-06"][0]
    keyword_files = measured["N-07"][0]

    if line3_files + complement_files != total_files:
        _fail(
            f"N-02 ({line3_files}) + N-04 ({complement_files}) do not cover "
            f"N-01 ({total_files})"
        )
    if phrase_files < line3_files or phrase_lines < line3_lines:
        _fail(
            f"N-03 ({phrase_files} files, {phrase_lines} lines) is smaller than "
            f"N-02 ({line3_files} files, {line3_lines} lines)"
        )
    if keyword_files > xecute_files:
        _fail(f"N-07 ({keyword_files}) exceeds N-06 ({xecute_files})")


def _rows(measured: dict[str, tuple[int, int]]) -> list[tuple[str, str, str, str, str, str, str]]:
    """Return the census rows, one per metric, in metric order."""
    rows: list[tuple[str, str, str, str, str, str, str]] = []
    for metric_id, name, rule, derivation in NOTICE_ROWS:
        files_matched, lines_matched = measured[metric_id]
        rows.append(
            (
                metric_id,
                name,
                rule,
                str(files_matched),
                str(lines_matched),
                SCOPE,
                derivation,
            )
        )
    for metric_id, name, rule, _pattern, derivation in PATTERN_ROWS:
        files_matched, lines_matched = measured[metric_id]
        rows.append(
            (
                metric_id,
                name,
                rule,
                str(files_matched),
                str(lines_matched),
                SCOPE,
                derivation,
            )
        )
    rows.sort(key=lambda row: row[0])
    return rows


def prepare_output_directory(root: str, parts: list[str]) -> str:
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
        _fail(
            f"{'/'.join(parts)}/ resolves outside the input root, so the write is refused: "
            f"{resolved}"
        )
    try:
        os.makedirs(nominal, exist_ok=True)
    except OSError as error:
        _fail(f"cannot create {nominal!r}: {error.strerror or error}")
    created = os.path.realpath(nominal)
    if created != resolved_root and not created.startswith(prefix):
        _fail(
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


def _write(rows: list[tuple[str, str, str, str, str, str, str]], root: str) -> None:
    """Write the census under ``root`` through a temporary file."""
    name = OUTPUT_RELATIVE.split("/")[-1]
    directory = prepare_output_directory(root, OUTPUT_RELATIVE.split("/")[:-1])
    out_path = os.path.join(directory, name)
    temporary = ""
    try:
        descriptor, temporary = open_temporary(directory, name + ".", ".tmp")
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(COLUMNS)
            writer.writerows(rows)
            # The file is created 0600 and the rename keeps that mode, so the tree's 0644 is
            # set on the descriptor before publishing.
            os.fchmod(handle.fileno(), 0o644)
        os.replace(temporary, out_path)
    except BaseException as error:
        if temporary:
            try:
                os.unlink(temporary)
            except OSError:
                pass
        if isinstance(error, OSError):
            _fail(f"cannot write {OUTPUT_RELATIVE}: {error.strerror or error}")
        raise


def main(argv: list[str]) -> int:
    """Measure the census under ``argv[1]`` and report it in one summary line."""
    root = _resolve_root(argv)
    measured = _scan(root)
    _verify(measured)
    _write(_rows(measured), root)
    print(
        f"notices.csv: {measured['N-01'][0]} routines, "
        f"{measured['N-02'][0]} line-3 notices, "
        f"{measured['N-03'][0]} with the phrase anywhere -> {OUTPUT_RELATIVE}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
