#!/usr/bin/env python3
"""Measure the VA directive notice census and the hard-MUMPS feature census.

Usage::

    python3 blueprint/tools/understand/measure_notices.py <repository root>

The input root is ``argv[1]`` and is never hardcoded. The script reads every
``Packages/<package>/Routines/<routine>.m`` under that root, read-only, and
writes exactly one file, ``<root>/blueprint/understand/data/notices.csv``,
whose parent directory it creates when absent. Nothing else is written and no
file under ``Packages/`` is touched.

This script is the sole owner of this measured dimension: the notice census and
the feature census below are quoted by the Understand artifacts and are never
recounted elsewhere.

Columns, in this order, with this header line::

    package,routine,lines,notice_line3,notice_line,notice_text,directive,
    phrase_anywhere,phrase_line,xecute_count,indirection_count,zsystem_count,
    zf_count,rpc_context_count

``package``
    The package directory owning the routine, taken from
    ``Packages/<package>/Routines/<routine>.m``.
``routine``
    The file's basename without its ``.m`` suffix.
``lines``
    The number of ``"\\n"`` bytes, plus one when the file is non-empty and its
    last byte is not ``"\\n"``; zero for an empty file. The same rule the
    inventory script applies, so the two CSVs never disagree on a routine's
    size.
``notice_line3``
    ``yes`` when line 3 (1-based) contains the literal phrase below, else
    ``no``. This is the census the technology specification states as 8,084
    routines.
``notice_line``
    The 1-based number of the first line containing the phrase, empty when the
    phrase is absent. Files whose notice sits off line 3 are the 33 rows with
    ``notice_line3=no`` and a populated ``notice_line``.
``notice_text``
    That line's text with its leading M comment marker and surrounding
    whitespace removed, truncated to 200 characters; empty when the phrase is
    absent. The wording is otherwise kept byte for byte, because the directive
    number differs between routines ("Per VHA Directive 10-93-142",
    "Per VHA Directive 2004-038", "Per VA Directive 6402", and one routine's
    "10-92-142"), and the text field is the evidence for that difference.
``directive``
    The first match of ``Directive\\s+([0-9][0-9.\\-]*)`` inside
    ``notice_text`` (for example ``10-93-142``, ``2004-038``, ``6402``); empty
    when the notice names no directive.
``phrase_anywhere``
    ``yes`` when the phrase occurs anywhere in the file, else ``no``. With
    ``notice_line3`` this gives the two censuses the artifacts cite separately.
``phrase_line``
    The first line containing the phrase: the same value as ``notice_line``,
    carried as its own column so a reader can see that the two censuses are one
    measurement and not two.
``xecute_count``, ``indirection_count``, ``zsystem_count``, ``zf_count``,
``rpc_context_count``
    Integer textual occurrence counts over the whole file, defined exactly
    below. They are feature indicators for a security review, not findings: a
    non-zero counter never by itself means a routine is vulnerable.

Pattern definitions
-------------------

``should not be modified``
    Literal and case-sensitive: a line matches when it contains that exact
    character sequence.

``xecute_count``
    Two halves, both counted. The first is every case-sensitive occurrence of
    the string ``XECUTE`` on the line as written, comments included; it is a
    substring count, so it also counts ``XECUTE`` inside a comment, inside a
    longer identifier such as ``XECUTEd`` and inside a variable list such as
    ``N ...,XECUTE,ZZ``. A strict word-boundary match would count the same
    corpus as 47 routine files rather than the 199 this half reproduces, which
    is the figure the census is cited for. The second half is the abbreviated
    command form matched by ``(?:^|[\\s,(])X\\s+["$@%]`` on the line's code
    portion, with the trailing ``;`` comment removed first so that a comment
    such as ``;7/CLOSE EXECUTE*P98 - added X "..."`` cannot register as a
    command. That second half is an intentional over-approximation of the
    ``X `` command: it can match a line such as ``X "S X=1"``, and it cannot
    tell a command from a string that happens to open the same way.

``indirection_count``
    Every ``@`` outside a double-quoted string, tracked character by character
    with ``""`` inside a string treated as an escaped quote and the quote state
    reset at each line, since an M string does not span lines. Comments are not
    excluded, so ``W @IOF``, ``@IOF`` and other device-variable uses are
    included: this is an upper bound on name indirection, not a count of it.

``zsystem_count``
    Every occurrence of the token ``ZSYSTEM``, case-sensitive.

``zf_count``
    Every occurrence of the string ``$ZF``, case-sensitive.

``rpc_context_count``
    Every reference whose routine basename starts with ``XWB``, ``XOB``,
    ``XUP``, ``XUS`` or ``XQAL``, matched by
    ``\\^(?:XWB|XOB|XUP|XUS|XQAL)[%\\w]*``: an open or proxy-enabled RPC or
    VistALink context. References are counted, not files.

Behaviour
---------

Fail-closed. The script exits non-zero with exactly one line on stderr and
leaves no output file when ``argv[1]`` is missing or is not a directory, when
``Packages/`` is absent under it, when the ``Routines/`` walk finds no ``.m``
file at all (a zero-file census means the wrong root, never an empty
repository), or when a routine file cannot be read. Output goes to a temporary
file in the destination directory and is moved into place with ``os.replace``
only after the whole walk has completed.

Deterministic. Rows are ordered by package, case-insensitively with ties broken
by the raw name, then by routine name; line endings are ``"\\n"``; every field
is UTF-8 with undecodable bytes replaced; no timestamp, no absolute path and no
locale-dependent ordering enters the file, so two runs produce byte-identical
output.

Quiet. One summary line on stdout on success and nothing else. The script holds
one line of source text at a time and never a whole routine file as text, reads
``Packages/`` only, and writes only the CSV, so no M global, no Docker command
and no recording script is involved. The only source text it echoes is the
notice line, capped at 200 characters, and it never prints or writes a
credential.
"""

from __future__ import annotations

import csv
import os
import re
import sys
from typing import Iterator, NoReturn

PHRASE = "should not be modified"
NOTICE_TEXT_LIMIT = 200
OUTPUT_RELATIVE = os.path.join("blueprint", "understand", "data", "notices.csv")
COLUMNS = (
    "package",
    "routine",
    "lines",
    "notice_line3",
    "notice_line",
    "notice_text",
    "directive",
    "phrase_anywhere",
    "phrase_line",
    "xecute_count",
    "indirection_count",
    "zsystem_count",
    "zf_count",
    "rpc_context_count",
)

_XECUTE_COMMAND = re.compile(r'(?:^|[\s,(])X\s+["$@%]')
_X_BEFORE_SPACE = re.compile(r"X\s")
_DIRECTIVE = re.compile(r"Directive\s+([0-9][0-9.\-]*)")
_RPC_REFERENCE = re.compile(r"\^(?:XWB|XOB|XUP|XUS|XQAL)[%\w]*")


def _fail(message: str) -> NoReturn:
    """Report one failure line on stderr and stop with a non-zero status."""
    print(f"measure_notices: {message}", file=sys.stderr)
    raise SystemExit(1)


def _resolve_root(argv: list[str]) -> str:
    """Return the validated repository root named by ``argv[1]``."""
    if len(argv) != 2:
        _fail("usage: measure_notices.py <repository root>")
    root = argv[1]
    if not os.path.isdir(root):
        _fail(f"input root is not a directory: {root}")
    if not os.path.isdir(os.path.join(root, "Packages")):
        _fail(f"no Packages/ directory under input root: {root}")
    return root


def _routine_files(root: str) -> Iterator[tuple[str, str, str]]:
    """Yield ``(package, routine, path)`` for every routine file under root."""
    for dirpath, dirnames, filenames in os.walk(os.path.join(root, "Packages")):
        dirnames.sort()
        if os.path.basename(dirpath) != "Routines":
            continue
        package = os.path.basename(os.path.dirname(dirpath))
        for name in sorted(filenames):
            if name.endswith(".m"):
                yield package, name[:-2], os.path.join(dirpath, name)


def _notice_text(raw_line: str) -> str:
    """Return the notice line without its M comment marker, capped in length."""
    text = raw_line.strip()
    while text.startswith(";"):
        text = text[1:].lstrip()
    return text[:NOTICE_TEXT_LIMIT]


def _code_portion(line: str) -> str:
    """Return the line up to its trailing ``;`` comment, respecting strings."""
    kept: list[str] = []
    in_string = False
    index = 0
    length = len(line)
    while index < length:
        char = line[index]
        if char == '"':
            if in_string and index + 1 < length and line[index + 1] == '"':
                kept.append('""')
                index += 2
                continue
            in_string = not in_string
            kept.append(char)
        elif char == ";" and not in_string:
            break
        else:
            kept.append(char)
        index += 1
    return "".join(kept)


def _count_indirection(line: str) -> int:
    """Count ``@`` characters that sit outside double-quoted strings."""
    count = 0
    in_string = False
    index = 0
    length = len(line)
    while index < length:
        char = line[index]
        if char == '"':
            if in_string and index + 1 < length and line[index + 1] == '"':
                index += 2
                continue
            in_string = not in_string
        elif char == "@" and not in_string:
            count += 1
        index += 1
    return count


def _measure(path: str) -> tuple[str, ...]:
    """Measure one routine file and return its twelve measured columns."""
    newline_bytes = 0
    last_byte = b""
    line_number = 0
    notice_line3 = "no"
    notice_line = ""
    notice_text = ""
    directive = ""
    xecute = 0
    indirection = 0
    zsystem = 0
    zf = 0
    rpc = 0

    with open(path, "rb") as handle:
        for raw in handle:
            line_number += 1
            newline_bytes += raw.count(b"\n")
            last_byte = raw[-1:]
            line = raw.decode("utf-8", errors="replace")

            if PHRASE in line:
                if not notice_line:
                    notice_line = str(line_number)
                    notice_text = _notice_text(line)
                    found = _DIRECTIVE.search(notice_text)
                    if found is not None:
                        directive = found.group(1)
                if line_number == 3:
                    notice_line3 = "yes"

            if "XECUTE" in line:
                xecute += line.count("XECUTE")
            if _X_BEFORE_SPACE.search(line) is not None:
                code = _code_portion(line) if ";" in line else line
                xecute += len(_XECUTE_COMMAND.findall(code))
            if "@" in line:
                indirection += _count_indirection(line)
            if "ZSYSTEM" in line:
                zsystem += line.count("ZSYSTEM")
            if "$ZF" in line:
                zf += line.count("$ZF")
            if "^X" in line:
                rpc += len(_RPC_REFERENCE.findall(line))

    if not last_byte:
        lines = 0
    elif last_byte != b"\n":
        lines = newline_bytes + 1
    else:
        lines = newline_bytes

    phrase_anywhere = "yes" if notice_line else "no"
    return (
        str(lines),
        notice_line3,
        notice_line,
        notice_text,
        directive,
        phrase_anywhere,
        notice_line,
        str(xecute),
        str(indirection),
        str(zsystem),
        str(zf),
        str(rpc),
    )


def _write(rows: list[tuple[str, ...]], out_path: str) -> None:
    """Write the census to ``out_path`` through a temporary file."""
    directory = os.path.dirname(out_path)
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError as error:
        _fail(f"cannot create {directory}: {error.strerror or error}")
    temporary = f"{out_path}.tmp.{os.getpid()}"
    try:
        with open(temporary, "w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(COLUMNS)
            writer.writerows(rows)
        os.replace(temporary, out_path)
    except BaseException as error:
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

    rows: list[tuple[str, ...]] = []
    for package, routine, path in _routine_files(root):
        try:
            measured = _measure(path)
        except OSError as error:
            relative = os.path.relpath(path, root)
            _fail(f"cannot read routine file {relative}: {error.strerror or error}")
        rows.append((package, routine) + measured)

    if not rows:
        _fail(f"no routine files found under {os.path.join(root, 'Packages')}")

    rows.sort(key=lambda row: (row[0].lower(), row[0], row[1]))
    _write(rows, os.path.join(root, OUTPUT_RELATIVE))

    line3 = sum(1 for row in rows if row[3] == "yes")
    anywhere = sum(1 for row in rows if row[7] == "yes")
    print(
        f"notices.csv: {len(rows)} routines, {line3} line-3 notices, "
        f"{anywhere} with the phrase anywhere -> {OUTPUT_RELATIVE}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
