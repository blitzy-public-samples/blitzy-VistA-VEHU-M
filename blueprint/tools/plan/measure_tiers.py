#!/usr/bin/env python3
"""Classify every type-R IFCAP option into a port tier and write ``tiers.csv``.

This script owns one measured dimension: the Tier 1 / Tier 2 / Tier 3 classification of the
type-R options the IFCAP package registers in ``Packages/Kernel/Globals/19+OPTION.zwr``, and
the exercised routine closure every classification is computed over.  It writes
``blueprint/tools/plan/tiers.csv`` and nothing else, so the effort artifact and the pricing
artifact read one distribution instead of each deriving its own.

Population
----------
Type R only, 619 options at base commit 3c2d715.  ``blueprint/understand/data/options.csv``
already carries each option's resolved entry point -- ``entry_routine``, ``entry_tag``,
``entry_action`` and ``action`` -- so the export is never parsed here a second time: a second
measurement of the same dimension is a defect, not a cross-check.  The export itself is
required to be present and non-empty, because it is the authority the CSV's population came
from.  Type A, M, P, I, E, S and B rows are inventoried by artifact 04 and are not classified.

Marker source
-------------
``Packages/IFCAP/Routines/*.m``, 1,640 routines and 118,645 lines, for an option whose entry
routine is an IFCAP file; and for the rest, the ``Routines`` directory of the one package that
owns the option's entry routine, read on first use.  Every IFCAP file is plain ASCII, so the
``errors="replace"`` decode guards the package directories this script does not control rather
than the IFCAP one -- the export's two non-UTF-8 routine files are ``PSSPGX.m`` and ``PSSPGX1.m``
under Pharmacy Data Management, and no option's entry routine belongs to that package.  Line
counts are newline counts, which equal ``wc -l`` because no file lacks a final newline.

The exercised closure, and the trap it exists to close
------------------------------------------------------
A whole-routine marker scan puts the reference option 1901 ``PRCH DISPLAY PO`` in the wrong
tier twice over.  ``PRCHRPT.m:122`` holds ``D ^%ZTLOAD`` inside label ``MESS``, which only the
MailMan path at ``PRCHRPT.m:138`` reaches, while the option enters at ``EN3^PRCHRPT``
(``PRCHRPT.m:70``); and ``PRCHPAT.m:73`` writes a business global inside label ``EN1``, while
``EN3^PRCHPAT`` is called at ``PRCHRPT.m:13`` and never reaches it.  So markers are read only
on the labels reachable from the option's own entry tag, and reachability models M
fall-through: a label's body runs from its label line to the line before the next label, and
when that range's last executable line is not a terminator the body continues into the next
label's range -- which is what carries ``EN3`` (``PRCHRPT.m:70``) through ``D ST``
(``PRCHRPT.m:71``), ``EN30`` (``PRCHRPT.m:72``), ``PO`` and ``D ^PRCHDP1``
(``PRCHRPT.m:74``).  ``Q``, ``QUIT``, ``G``, ``GOTO``, ``J`` and ``JOB`` end a branch, but only
when they are unconditional: a postconditional (``Q:'$D(PRCHPO)`` at ``PRCHRPT.m:72``) or a
terminator on a line that also carries an ``I``/``ELSE`` guard (``PRCHDP1.m:9``) does not, and
treating either as one truncates the walk and loses ``PRCHPAT``.

Depth cap.  The walk stops two calls beyond the entry label.  That is the deepest cap at which
all four calibration points below hold, and the reason is a property of the source rather than
of this script: at three calls the walk from ``PRCPRDIN`` reaches ``PRCPUINV`` and then its
``ADDUSER^PRCPXTRM``, whose write of ``^PRCP`` at ``PRCPXTRM.m:54`` belongs to the
add-a-new-inventory-point path rather than to the report, and the three GIP reports would come
out Tier 3.  The calibration is run before anything is written, so a change to the walk that
breaks that equivalence stops the run instead of publishing a distribution.

Shims and external routines
---------------------------
The walk runs over one routine set: ``Packages/IFCAP/Routines`` for an option whose entry routine
is an IFCAP file, and otherwise the ``Routines`` directory of the single package that owns the
entry routine.  A call whose routine is not a file in that set leaves the ported slice: the
Kernel and FileMan services the crate stubs or reproduces (``^DIC``, ``^DIQ``, ``^%DT``,
``^%DTC``, ``^%ZIS``, ``^%ZISC``, ``^DIWP``, ``^DIWF``, ``%XY^%RCR``), every other package's
routines, and for a non-IFCAP option the IFCAP routines themselves.  Such a call is recorded as
external and is neither followed nor allowed to raise a tier, at any distance from the entry
point.  ``^PRCFSITE`` is stubbed by the crate as site context but is an IFCAP routine file, so it
is followed and counted like any other; what keeps it from deciding a tier is the marker rules
below, not an exclusion.

Tier rules
----------
Tier 3 -- a write, an RPC, HL7 or a background job on the exercised path: a ``SET``, ``KILL``
or ``MERGE`` whose target names a business global, ``^DIE``, ``^DIK``, ``^XWB*``, ``^HL*`` or
``^%ZTSCH``.  A business global is one whose root begins with ``PRC`` (the prefix
``Packages.csv`` registers for IFCAP) or is ``PROST``; ``^TMP``, ``^UTILITY``, ``^VA``,
``^XUTL``, ``^DIC``, ``^DD`` and ``^%Z*`` are scratch or Kernel state and never count as a
business write.  A write counts whether or not it carries a postconditional and whether or not it
sits on an ``I``/``ELSE``-guarded line.  The postconditional ``K`` at ``PRCH1E.m:14``, the form
``K:$P(^PRCH(440.6,PRCRI,0),"^",17) ^PRCH(440.6,"ST","N~",PRCRI)``, is a Tier 3 write exactly
as an unconditional ``K ^PRCH(...)`` is: a guard decides when the write runs, not whether the
option has a write path, and a write path the port cannot reproduce is what this tier prices.
The guard this rule is read against is the exercised-closure walk above, so a write in a label
the entry point never reaches lies outside the exercised path and decides nothing.  ``XECUTE``
and indirection are deliberately not tier markers: they are measured once, by
``measure_notices.py``, and a second measurement of that dimension here would make two answers.

Tier 2 -- FileMan print and sort templates (a call to routine ``DIP``, or a ``FLDS=`` / ``BY=``
template reference), TaskMan queueing (``%ZTLOAD``, ``%ZTSK``), List Manager (``^VALM*``),
ScreenMan (``^DDS*``, ``^DDST``), and a ``^%DT`` date prompt.  The last one is discriminated
from the shimmed date read by evidence on the exercise path: ``^%DT`` counts only when it is
called untagged and ``%DT("A")`` -- the prompt text -- is set on the call's line or the two
lines before it, so ``D ^%DT`` in ``PRCFSITE.m:15`` (site context, no prompt) is not a tier
marker while ``D ^%DT`` in ``PRCPRSSR.m:17`` is, and a tagged ``DD^%DT`` date format is never
one.

Tier 1 -- read-only roll-and-scroll: ``READ``, ``W !``, ``W ?n``, ``$C(7)``, a form feed, with
no template, date prompt, queue or screen control anywhere on the exercised closure.  It is the
fallback, so a closure with no marker at all is Tier 1 as well.

Every option of the population lands in one of those three tiers.  An option whose entry routine
is not an IFCAP file is measured over the routine files of the package that owns it, found through
the same name-to-package index, so one walk with one marker rule decides it: at 3c2d715 that is
85 of the 619, 50 under Accounts Receivable and 35 under Equipment Turn-In Request.  An option
whose entry routine is a file in no package directory at all -- four at 3c2d715: options 3094,
3095 and 3096, whose ``PRCMDOC``, ``PRCMTR`` and ``PRCMRD`` are in no package, and 3098, whose
``TESTN^PRCMTR`` is a tag in the absent ``PRCMTR`` -- has no closure that could be measured.  It
takes the Tier 1 fallback above, because a closure with no Tier 2 or Tier 3 feature is Tier 1;
its row says so in ``basis`` and carries verdict ``NOT VERIFIED``, and its closure and line cells
stay ``0`` rather than an invented closure.

Calibration
-----------
Four points are computed before the CSV is written and every one must reproduce:

| Option | Entry | Must be | Why |
|---|---|---|---|
| 1901 ``PRCH DISPLAY PO`` | ``EN3^PRCHRPT`` | T1 | read-only roll-and-scroll display, no template, queue or screen control |
| 9424 ``PRCP DUE-IN ITEM REPORT`` | ``PRCPRDIN`` | T2 | ``D EN1^DIP`` at ``PRCPRDIN.m:8`` with the ``[PRCP REPORT:DUEIN]`` print template and the ``BY=`` sort template at ``PRCPRDIN.m:6`` |
| 9388 ``PRCP EMERGENCY STOCK REPORT`` | ``PRCPREME`` | T2 | ``D EN1^DIP`` at ``PRCPREME.m:7`` with the ``[PRCP REPORT:EMERGENCY]`` print template |
| 9469 ``PRCP STOCK STATUS REPORT`` | ``PRCPRSSR`` | T2 | TaskMan queueing on the block that opens at ``PRCPRSSR.m:30``, with ``D ^%ZTLOAD`` at ``PRCPRSSR.m:31`` -- Tier 2 for the queueing, not for the ``^%DT`` date prompt at ``PRCPRSSR.m:17`` |

A failing point is fatal: the run exits non-zero naming the option and writes no CSV, because a
tier distribution that contradicts the reference option is worse than a declared gap.  The
1901 point additionally requires that all five published routines be reached, so a walk whose
fall-through handling is broken -- which silently loses ``PRCHPAT`` -- stops the run instead of
publishing a smaller closure and a Tier 1 verdict that looks just as good.

Census and reconciliation
-------------------------
Before the closure analysis, a first pass over the whole source -- each option's own ``action``
and ``entry_action`` plus every routine it names -- counts the four pre-closure classes the
effort artifact quotes.  Those classes are not the tiers: routine text an option names but no
case reaches does not decide its tier, which is the whole point of the walk above.  Where a
measured figure differs from the figure artifact 10 publishes, the reconciliation rows state
both and the measured value is used everywhere else; this script repeats the published numbers
as claims it reports on, never as targets it adjusts itself to.  ``closures.csv`` is read for one
comparison only -- the depth-3 static bound it lists for option 1901, which is not an exercised
closure -- and its absence is reported in that row rather than fatal, because no tier depends on
it.

Output contract
---------------
Columns, in order: ``row_kind``, ``key``, ``name``, ``tier``, ``option_count``,
``closure_routine_count``, ``lines_of_m``, ``basis``, ``evidence``, ``verdict``.  The row kinds
and their fixed order are: the ``OPTION`` rows sorted by numeric IEN, then the ``TIER`` rows in
tier order, the ``CENSUS`` rows with ``CENSUS_TOTAL`` last, the four ``CALIBRATION`` rows, the
``RECONCILIATION`` rows, and one ``TOTAL`` row.  Every cell is a string, and a cell is empty
where the row kind does not use it.

``row_kind`` -- one of ``OPTION``, ``TIER``, ``CENSUS``, ``CALIBRATION``, ``RECONCILIATION`` or
``TOTAL``.

``key`` -- the row's identity: the option IEN on an ``OPTION`` or ``CALIBRATION`` row, the tier
code on a ``TIER`` row, the class name on a ``CENSUS`` class row with ``CENSUS_TOTAL`` for the
summed row, ``AAP_PUBLISHED_CENSUS``, ``POPULATION`` or ``CLOSURE_1901`` on a ``RECONCILIATION``
row, and ``TOTAL`` on the total row.

``name`` -- the option name on an ``OPTION`` or ``CALIBRATION`` row, the tier's descriptive name
on a ``TIER`` row, ``pre-closure class`` on the four class rows, ``pre-closure classes summed``
on ``CENSUS_TOTAL``, the subject of the comparison on a ``RECONCILIATION`` row, and
``every classified option`` on ``TOTAL``.

``tier`` -- the assigned tier, one of ``T1``, ``T2`` or ``T3``, on an ``OPTION`` row; the tier
code again on a ``TIER`` row; the measured tier on a ``CALIBRATION`` row; empty on the
``CENSUS``, ``RECONCILIATION`` and ``TOTAL`` rows.

``option_count`` -- literally ``1`` on every ``OPTION`` and ``CALIBRATION`` row, so a consumer can
sum the column; the number of options the row covers on a ``TIER`` row and on ``CENSUS_TOTAL``;
the class count on a ``CENSUS`` class row; the measured census total on
``AAP_PUBLISHED_CENSUS`` and the measured population on ``POPULATION``; empty on
``CLOSURE_1901``; and the sum of the ``TIER`` rows on ``TOTAL``.

``closure_routine_count`` and ``lines_of_m`` -- the exercised closure of the option as a distinct
routine count and as the whole-file line count of those routines, on an ``OPTION`` or
``CALIBRATION`` row, ``0`` where the option has no entry point or its entry routine is absent from
the export, so no closure could be measured; the distinct union over the options of one tier on a
``TIER`` row, so a routine two tiers share is counted in each of them; empty on the ``CENSUS``
rows and on the ``AAP_PUBLISHED_CENSUS`` and ``POPULATION`` rows; the measured exercised closure
of option 1901 on ``CLOSURE_1901``; and the distinct union over every classified option on
``TOTAL``, which is smaller than the ``TIER`` rows add up to for exactly that reason.  A line
count is a whole-file newline count and never the lines one path executes.

``basis`` -- why the row says what it says: on an ``OPTION`` row, the deciding marker with its
file, line and enclosing label, the supporting citation it carries and, when the walk could not
resolve a node, ``; unresolvable <reference>``; on a ``TIER``, ``CENSUS``, ``CALIBRATION``,
``RECONCILIATION`` or ``TOTAL`` row, the derivation of the counts the row states, with the
published figure a calibration row is held against stated beside the measured one.

``evidence`` -- on an ``OPTION`` row, the exercised closure's routine names separated by ``;``;
empty on a row whose entry routine is absent from the export, which has no closure routine to
name and whose closure and line counts are ``0``; on a ``RECONCILIATION`` row, the published
claim as that artifact words it; empty on every other row kind.

``verdict`` -- ``VERIFIED`` or ``NOT VERIFIED`` on an ``OPTION`` row, the second when a reference
on the path could not be resolved; ``DERIVED`` on the ``TIER`` rows and the four ``CENSUS`` class
rows; ``AGREES`` or ``DIFFERS`` on ``CENSUS_TOTAL``, on the ``RECONCILIATION`` rows and on
``TOTAL``; and ``PASS`` on a ``CALIBRATION`` row, because a failing point stops the run before any
row is written, so a ``FAIL`` calibration row cannot appear in the file.

Determinism and failure behaviour
---------------------------------
Fixed row order -- the option rows by numeric IEN, then the tier, census, calibration,
reconciliation and total rows -- ``\\n`` line endings, UTF-8, no timestamps, no absolute paths,
no locale-dependent formatting and no dictionary-iteration order leaking into the output: two
runs over one tree produce byte-identical files.  The CSV is written to a temporary file beside
it and renamed only on success, so a failure leaves no half measurement behind.  A routine entry
that is not a regular file -- a FIFO, a device node or a socket a divergent ``Packages`` tree puts
at a ``.m`` name -- is refused before it is opened, because the read of it would never return.
Every failure is one line on stderr naming the input at fault, an unforeseen one included, with
no traceback, no script path and no source excerpt.  Every diagnosis renders control characters
escaped, so the root given on the command line cannot forge a second line or drive the terminal.
Standard library only; nothing is installed, imported or pinned.  No credential, secret or token
value is read, printed or written.
"""

import csv
import os
import re
import stat
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.

PROGRAM = "measure_tiers.py"

# Inputs and the single output, all named relative to the repository root given on the command
# line so that the committed CSV and every message stay portable.
OPTIONS_PATH = "blueprint/understand/data/options.csv"
CLOSURES_PATH = "blueprint/understand/data/closures.csv"
OPTION_EXPORT = "Packages/Kernel/Globals/19+OPTION.zwr"
PACKAGES_DIR = "Packages"
IFCAP_ROUTINES_DIR = "Packages/IFCAP/Routines"
OUTPUT_PATH = "blueprint/tools/plan/tiers.csv"

HEADER = (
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

ROW_OPTION = "OPTION"
ROW_TIER = "TIER"
ROW_CENSUS = "CENSUS"
ROW_CALIBRATION = "CALIBRATION"
ROW_RECONCILIATION = "RECONCILIATION"
ROW_TOTAL = "TOTAL"

TIER_ONE = "T1"
TIER_TWO = "T2"
TIER_THREE = "T3"
TIER_ORDER = (TIER_ONE, TIER_TWO, TIER_THREE)

VERIFIED = "VERIFIED"
NOT_VERIFIED = "NOT VERIFIED"
DERIVED = "DERIVED"
PASS = "PASS"
FAIL = "FAIL"
AGREES = "AGREES"
DIFFERS = "DIFFERS"

# Two calls beyond the entry label; see the module docstring for the measurement that fixes it.
DEPTH_LIMIT = 2
# Bounds a pathological walk without affecting any measured closure (the largest is 48 nodes).
NODE_LIMIT = 200

# AAP 0.11.1's four calibration points -- option 1901 as the Tier 1 reference and its three Tier 2
# GIP reports -- each with the tier AAP 0.11.2's one-point calibration fixes for it.
CALIBRATION = (
    ("1901", "PRCH DISPLAY PO", TIER_ONE),
    ("9424", "PRCP DUE-IN ITEM REPORT", TIER_TWO),
    ("9388", "PRCP EMERGENCY STOCK REPORT", TIER_TWO),
    ("9469", "PRCP STOCK STATUS REPORT", TIER_TWO),
)

# The pre-closure census the effort artifact publishes, reported against the measurement.
PUBLISHED_CENSUS = {
    "CENSUS_T3_MARKED": 175,
    "CENSUS_T2_MARKED": 103,
    "CENSUS_NO_MARKER_IFCAP_ROUTINE": 50,
    "CENSUS_NO_IFCAP_ROUTINE": 291,
}
PUBLISHED_CENSUS_TOTAL = 619
PUBLISHED_POPULATION = 619

# The exercised closure artifact 10 publishes for the reference option, as five routines.
PUBLISHED_CLOSURE_1901 = (
    ("PRCHRPT", 139),
    ("PRCFSITE", 54),
    ("PRCHPAT", 88),
    ("PRCHDP1", 72),
    ("PRCHDP2", 102),
)

CENSUS_T3_MARKED = "CENSUS_T3_MARKED"
CENSUS_T2_MARKED = "CENSUS_T2_MARKED"
CENSUS_NO_MARKER_IFCAP_ROUTINE = "CENSUS_NO_MARKER_IFCAP_ROUTINE"
CENSUS_NO_IFCAP_ROUTINE = "CENSUS_NO_IFCAP_ROUTINE"
CENSUS_ORDER = (
    CENSUS_T3_MARKED,
    CENSUS_T2_MARKED,
    CENSUS_NO_MARKER_IFCAP_ROUTINE,
    CENSUS_NO_IFCAP_ROUTINE,
)

# M command words, by the abbreviations the source uses.  A token is a command only when its
# word is one of these and the word is followed by nothing, ':', '%' or '(' -- which is what
# keeps an argument such as 'X=""' or 'I=1:1:80' from reading as a command.
COMMAND_WORDS = frozenset({
    "B", "BREAK", "C", "CLOSE", "D", "DO", "E", "ELSE", "F", "FOR", "G", "GOTO",
    "H", "HALT", "I", "IF", "J", "JOB", "K", "KILL", "L", "LOCK", "M", "MERGE",
    "N", "NEW", "O", "OPEN", "Q", "QUIT", "R", "READ", "S", "SET", "T", "TCOMMIT",
    "TROLLBACK", "TSTART", "U", "USE", "V", "VIEW", "W", "WRITE", "X", "XECUTE",
})
GUARD_WORDS = frozenset({"I", "IF", "E", "ELSE"})
TERMINATOR_WORDS = frozenset({"Q", "QUIT", "G", "GOTO", "J", "JOB"})
SET_WORDS = frozenset({"S", "SET"})
WRITE_WORDS = frozenset({"K", "KILL", "M", "MERGE"})
CALL_WORDS = frozenset({"D", "DO", "G", "GOTO", "J", "JOB"})

# Tier 3 routine names, matched on the whole name after the caret so that ^DIE never matches
# ^DIC, ^DIQ or ^DIWP and ^HL7 never matches an unrelated routine.
TIER_THREE_ROUTINES = frozenset({"DIE", "DIK", "DIK1", "XWB", "%ZTSCH"})
TIER_THREE_PREFIXES = ("XWB", "HL")
TIER_TWO_QUEUE_ROUTINES = frozenset({"%ZTLOAD", "%ZTSK", "%ZTM", "%ZTMON"})
TIER_TWO_TEMPLATE_ROUTINES = frozenset({"DIP"})
TIER_TWO_PREFIXES = ("VALM", "DDS")

LABEL_START = re.compile(r"([A-Za-z%][A-Za-z0-9]*)")
CALL_TARGET = re.compile(
    r"^(?P<tag>[A-Za-z%][A-Za-z0-9]*)?\^(?P<routine>[A-Za-z%][A-Za-z0-9]*)$"
)
SAME_ROUTINE_LABEL = re.compile(r"^(?P<tag>[A-Za-z%][A-Za-z0-9]*)$")
EXTRINSIC = re.compile(r"\$\$?([A-Za-z%][A-Za-z0-9]*)\^([A-Za-z%][A-Za-z0-9]*)")
GLOBAL_REFERENCE = re.compile(r"\^([A-Za-z%][A-Za-z0-9%]*)")
TEMPLATE_REFERENCE = re.compile(r"\b(FLDS|BY)\s*=")
PROMPT_TEXT = re.compile(r"%DT\(\"A\"\)")
TAGGED_DATE = re.compile(r"[A-Za-z%][A-Za-z0-9]*\^%DT(?![A-Za-z0-9%])")
UNTAGGED_DATE = re.compile(r"(?<![A-Za-z0-9%])\^%DT(?![A-Za-z0-9%])")
READ_WRITE = re.compile(r"(?:^|\s)(?:W|WRITE)\s+!")
READ_POSITION = re.compile(r"(?:^|\s)(?:W|WRITE)\s+\?")
BELL = re.compile(r"\$(?:C|CHAR)\(7\)")
FORM_FEED = re.compile(r"(?:^|\s)(?:W|WRITE)\s+#|@IOF")
QUEUE_DECLARATION = re.compile(r"ZTDESC|ZTRTN|ZTSAVE|ZTDTH")



class Fatal(Exception):
    """An input problem that stops the run before any output is written."""


class Command:
    """One M command on one line: its word, whether it is postconditional, and its extent.

    ``start`` and ``end`` bound the command word itself, so the text between one command's
    ``end`` and the next command's ``start`` is that command's argument list.
    """

    __slots__ = ("word", "postconditional", "start", "end")

    def __init__(self, word, postconditional, start, end):
        self.word = word
        self.postconditional = postconditional
        self.start = start
        self.end = end


def strip_comment(text):
    """The code part of a routine line: everything before its ``;`` comment.

    A ``;`` inside a quoted string is not a comment, and a doubled quote inside a string is an
    escaped quote rather than the end of the literal.  The routine version line's leading
    ``;;`` is therefore a comment starting at the first semicolon, which leaves no code.
    """
    kept = []
    in_string = False
    index = 0
    length = len(text)
    while index < length:
        char = text[index]
        if in_string:
            if char == '"':
                if index + 1 < length and text[index + 1] == '"':
                    kept.append('""')
                    index += 2
                    continue
                in_string = False
            kept.append(char)
        elif char == '"':
            in_string = True
            kept.append(char)
        elif char == ";":
            break
        else:
            kept.append(char)
        index += 1
    return "".join(kept)


def blank_strings(text):
    """``text`` with the contents of every string literal replaced by spaces.

    Marker searches run over this form, so a literal that happens to read like a call -- DIC
    write masks such as ``"D ADJCHK^PRCHDP2"``, or a template name -- can never be taken for
    code, while the positions of everything outside the literals are kept.
    """
    kept = []
    in_string = False
    index = 0
    length = len(text)
    while index < length:
        char = text[index]
        if in_string:
            if char == '"':
                if index + 1 < length and text[index + 1] == '"':
                    kept.append("  ")
                    index += 2
                    continue
                in_string = False
                kept.append('"')
            else:
                kept.append(" ")
        elif char == '"':
            in_string = True
            kept.append('"')
        else:
            kept.append(char)
        index += 1
    return "".join(kept)


def tokens(text):
    """The ``(start, end)`` spans of the whitespace-separated tokens of ``text``.

    A quoted string is one token however many spaces it holds, which is what keeps the words of
    a written message out of command detection.
    """
    spans = []
    start = None
    in_string = False
    index = 0
    length = len(text)
    while index < length:
        char = text[index]
        if in_string:
            if char == '"':
                if index + 1 < length and text[index + 1] == '"':
                    index += 2
                    continue
                in_string = False
            index += 1
            continue
        if char == '"':
            in_string = True
            if start is None:
                start = index
            index += 1
            continue
        if char in " \t":
            if start is not None:
                spans.append((start, index))
                start = None
            index += 1
            continue
        if start is None:
            start = index
        index += 1
    if start is not None:
        spans.append((start, length))
    return spans


def leading_word(token):
    """The alphabetic run a token starts with, or the empty string."""
    match = re.match(r"[A-Za-z]+", token)
    return match.group(0) if match else ""


def line_commands(text):
    """The M commands of one routine line, in source order.

    A token opens a command only when its word is a command word and the character that follows
    the word is nothing, ``:``, ``%`` or ``(``.  That is what separates ``S X=1`` (one command)
    from ``S X=I`` (a command and an argument that starts with a command letter), and
    ``F I=1:1:80`` from a line that would otherwise read as a FOR followed by an IF.
    """
    commands = []
    for start, end in tokens(text):
        token = text[start:end]
        word = leading_word(token)
        if not word:
            continue
        upper = word.upper()
        remainder = token[len(word):]
        if upper not in COMMAND_WORDS and not (len(upper) > 1 and upper.startswith("Z")):
            continue
        if remainder and remainder[0] not in ":%(":
            continue
        commands.append(Command(upper, remainder.startswith(":"), start, end))
    return commands


def terminates(text):
    """Whether a routine line ends its branch.

    True only when the line's last command is an unconditional ``Q``/``QUIT``/``G``/``GOTO``/
    ``J``/``JOB`` and no earlier command on the line is an ``I``/``ELSE`` guard: a conditional
    ``Q:'$D(PRCHPO)`` and a terminator inside an IF are how the display path continues past a
    label boundary, and reading either as a terminator loses ``PRCHPAT``.
    """
    commands = line_commands(strip_comment(text))
    if not commands:
        return False
    last = commands[-1]
    if last.word not in TERMINATOR_WORDS or last.postconditional:
        return False
    return not any(command.word in GUARD_WORDS for command in commands)


def split_top_level(text, separator):
    """``text`` split on ``separator`` at parenthesis depth zero and outside quoted strings."""
    parts = []
    depth = 0
    in_string = False
    current = []
    index = 0
    length = len(text)
    while index < length:
        char = text[index]
        if in_string:
            current.append(char)
            if char == '"':
                if index + 1 < length and text[index + 1] == '"':
                    current.append('"')
                    index += 2
                    continue
                in_string = False
            index += 1
            continue
        if char == '"':
            in_string = True
            current.append(char)
        elif char == "(":
            depth += 1
            current.append(char)
        elif char == ")":
            depth -= 1
            current.append(char)
        elif char == separator and depth == 0:
            parts.append("".join(current))
            current = []
        else:
            current.append(char)
        index += 1
    parts.append("".join(current))
    return parts


def strip_arguments(item):
    """``TAG^ROUTINE`` from ``TAG^ROUTINE(ARGS)``: the argument list is cut, not parsed."""
    if not item.endswith(")"):
        return item
    depth = 0
    for index in range(len(item) - 1, -1, -1):
        char = item[index]
        if char == ")":
            depth += 1
        elif char == "(":
            depth -= 1
            if depth == 0:
                return item[:index]
    return item


def first_top_level_equals(text):
    """The index of the first ``=`` at parenthesis depth zero outside a string, or ``-1``.

    The text before it is a SET command's target, so a global named there is written to rather
    than read from.
    """
    depth = 0
    in_string = False
    for index, char in enumerate(text):
        if in_string:
            if char == '"':
                in_string = False
            continue
        if char == '"':
            in_string = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        elif char == "=" and depth == 0:
            return index
    return -1


def line_label(text):
    """The label a routine line defines, or ``None`` when the line defines none.

    Column one is what decides: a line whose first character is a space continues the label
    above it, and a line whose first character is ``;`` is a comment.
    """
    if not text or text[0] in " ;":
        return None
    match = LABEL_START.match(text)
    return match.group(1) if match else None


def call_targets(window):
    """The call targets named by one ``D``/``G``/``J`` argument list.

    Each target is ``(routine, tag)``: ``routine`` is ``None`` for a label of the calling routine
    and ``tag`` is ``None`` for a whole-routine call such as ``D ^PRCHDP1``, which enters at the
    routine's first label.
    """
    targets = []
    for item in split_top_level(window, ","):
        item = strip_arguments(item.strip()).strip()
        if not item:
            continue
        match = CALL_TARGET.match(item)
        if match:
            targets.append((match.group("routine"), match.group("tag")))
            continue
        match = SAME_ROUTINE_LABEL.match(item)
        if match:
            targets.append((None, match.group("tag")))
    return targets


def calls_on_line(text):
    """Every call a routine line makes: ``D``/``G``/``J`` targets and extrinsic functions."""
    code = strip_comment(text)
    if not code.strip():
        return ()
    targets = []
    commands = line_commands(code)
    for position, command in enumerate(commands):
        if command.word not in CALL_WORDS:
            continue
        end = commands[position + 1].start if position + 1 < len(commands) else len(code)
        targets.extend(call_targets(code[command.end:end]))
    for match in EXTRINSIC.finditer(code):
        targets.append((match.group(2), match.group(1)))
    return tuple(targets)


class Routine:
    """One IFCAP routine file: its lines, its labels, and the reachable body of a label."""

    __slots__ = ("name", "lines", "labels", "enclosing", "first_label", "next_label",
                 "_bodies", "_calls", "_markers", "_features")

    def __init__(self, name, lines):
        self.name = name
        self.lines = lines
        labels = {}
        enclosing = [""] * len(lines)
        first = ""
        current = ""
        for index, text in enumerate(lines):
            label = line_label(text)
            if label is not None:
                if not first:
                    first = label
                if label not in labels:
                    labels[label] = index
                current = label
            enclosing[index] = current
        next_label = [len(lines)] * (len(lines) + 1)
        upcoming = len(lines)
        for index in range(len(lines) - 1, -1, -1):
            next_label[index] = upcoming
            if line_label(lines[index]) is not None:
                upcoming = index
        self.labels = labels
        self.enclosing = enclosing
        self.first_label = first
        self.next_label = next_label
        self._bodies = {}
        self._calls = {}
        self._markers = {}
        self._features = {}

    def body(self, label):
        """The line indices the label can execute, following M fall-through.

        The label's own range runs to the line before the next label.  When the range's last
        executable line does not end the branch the walk continues into the next label's range,
        which is how ``EN3`` reaches ``EN30`` and ``D ^PRCHDP1`` on ``PRCHRPT.m``; it stops at
        the first range whose last executable line terminates, or at the end of the routine.
        """
        if label not in self.labels:
            return None
        cached = self._bodies.get(label)
        if cached is not None:
            return cached
        indices = []
        start = self.labels[label]
        total = len(self.lines)
        while True:
            end = self.next_label[start]
            indices.extend(range(start, end))
            last = None
            for index in range(end - 1, start - 1, -1):
                if line_commands(strip_comment(self.lines[index])):
                    last = index
                    break
            if last is not None and terminates(self.lines[last]):
                break
            if end >= total:
                break
            start = end
        body = tuple(indices)
        self._bodies[label] = body
        return body

    def calls(self, index):
        """The calls one line makes, extracted once and reused by every option that walks it."""
        cached = self._calls.get(index)
        if cached is None:
            cached = calls_on_line(self.lines[index])
            self._calls[index] = cached
        return cached

    def marker_fields(self, tag):
        """The marker constructor arguments of one label, scanned once for every option.

        Cached as immutable argument tuples rather than as ``Marker`` objects, because
        ``scan_closure`` sets each marker's ``depth`` for one option's closure: handing out one
        set of instances would carry one option's depth into another option's deciding basis.
        """
        cached = self._markers.get(tag)
        if cached is None:
            cached = scan_label_markers(self, tag)
            self._markers[tag] = cached
        return cached

    def feature_hits(self, tag):
        """The roll-and-scroll features the label's body carries, each with its first line.

        Only the scan of the label's own body is cached: the closure walk still chooses which
        node's citation wins, so the (depth, position) selection and its early exit stay there.
        """
        cached = self._features.get(tag)
        if cached is not None:
            return cached
        found = {}
        for index in self.body(tag) or ():
            code = blank_strings(strip_comment(self.lines[index]))
            if not code.strip():
                continue
            for name, detects in ROLL_AND_SCROLL:
                if name in found or not detects(code):
                    continue
                found[name] = index
            if len(found) == len(ROLL_AND_SCROLL):
                break
        hits = tuple((name, found[name]) for name, _ in ROLL_AND_SCROLL if name in found)
        self._features[tag] = hits
        return hits

    def line_count(self):
        """The whole-file line count, which is the newline count and so equals ``wc -l``."""
        return len(self.lines)


class Marker:
    """One tier marker: what it is, where it was read, and the citation that supports it.

    ``depth`` is the label's distance from the option's entry label, so the marker that decides
    a tier is the one nearest the entry point: the stock status report is Tier 2 for the
    ``^%ZTLOAD`` in its own ``PRCPRSSR.m:31``, not for the one the secondary-inventory branch
    reaches a call later in ``PRCPRSSP.m:15``.  ``priority`` orders the Tier 2 features that
    share a depth -- queueing, then the print template call, then a template reference, then the
    screen and list managers, then a date prompt.
    """

    __slots__ = ("tier", "text", "routine", "line", "label", "support", "priority", "depth")

    def __init__(self, tier, text, routine, line, label, support, priority=0):
        self.tier = tier
        self.text = text
        self.routine = routine
        self.line = line
        self.label = label
        self.support = support
        self.priority = priority
        self.depth = 0

    def sort_key(self):
        return (self.priority, self.depth, self.routine, self.line)


def load_routine_directory(root, relative):
    """Every routine file in one ``Routines`` directory, keyed by routine name, read once.

    Every ``*.m`` entry is stat-ed before it is opened and refused unless it is a regular file:
    a FIFO or a device node a divergent tree puts at a routine name would block or grow the read
    for ever, and a symlink to a regular routine is read through, as the sibling measurement
    tools read it.  The refusal names the entry relative to the root, like every other input
    failure, so the message stays portable.
    """
    directory = os.path.join(root, *relative.split("/"))
    if not os.path.isdir(directory):
        raise Fatal(f"missing input directory: {relative}")
    routines = {}
    for filename in sorted(os.listdir(directory)):
        if not filename.endswith(".m"):
            continue
        path = os.path.join(directory, filename)
        try:
            status = os.stat(path)
        except OSError as error:
            raise Fatal(f"cannot read {relative}/{filename}: {error.strerror or error}")
        if not stat.S_ISREG(status.st_mode):
            raise Fatal(f"not a regular file: {relative}/{filename}")
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as handle:
                text = handle.read()
        except OSError as error:
            raise Fatal(f"cannot read {relative}/{filename}: {error.strerror or error}")
        lines = text.split("\n")
        if lines and lines[-1] == "":
            lines.pop()
        name = filename[:-2]
        routines[name] = Routine(name, [line.rstrip("\r") for line in lines])
    if not routines:
        raise Fatal(f"no routine files under {relative}")
    return routines


def load_catalogue(root):
    """Every IFCAP routine, keyed by its routine name, read once for the whole run."""
    return load_routine_directory(root, IFCAP_ROUTINES_DIR)


def load_package(root, package):
    """Every routine file under one package's ``Routines`` directory, keyed by routine name."""
    return load_routine_directory(root, f"{PACKAGES_DIR}/{package}/Routines")


def package_index(root):
    """The package directory that holds each routine name, for every package in the export.

    Used to find the routine files an option whose entry routine is not an IFCAP file is measured
    over, and to say in that row's basis which package holds it.  A name two package directories
    share resolves to the alphabetically first of them, which is why ``RoutineSets`` consults the
    IFCAP catalogue before this index rather than after it.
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


class RoutineSets:
    """The routine files one option's walk is measured over, loaded one package at a time.

    An option whose entry routine is an IFCAP file is measured over the IFCAP catalogue, and one
    whose entry routine belongs to another package over that package's routine files, read on
    first use and cached, so a walk that leaves IFCAP never costs a read of all 39,621 routines.
    A routine name held by no package directory has no set at all, which is what makes its option
    unmeasurable rather than merely external.
    """

    __slots__ = ("root", "ifcap", "packages", "_loaded")

    def __init__(self, root, ifcap, packages):
        self.root = root
        self.ifcap = ifcap
        self.packages = packages
        self._loaded = {}

    def base(self, routine_name):
        """The routine set the walk from ``routine_name`` runs over, or ``None`` if it has none."""
        if routine_name in self.ifcap:
            return self.ifcap
        package = self.packages.get(routine_name)
        if package is None:
            return None
        return self.package(package)

    def package(self, package):
        """One package's routine files, keyed by routine name, read on first use."""
        loaded = self._loaded.get(package)
        if loaded is None:
            loaded = load_package(self.root, package)
            self._loaded[package] = loaded
        return loaded


class Closure:
    """What the walk from one entry label reaches.

    ``nodes`` maps each reachable ``(routine, label)`` to its distance from the entry label in
    insertion order, ``routines`` is the distinct routine list a caller counts, ``missing`` names
    every reference that could not be resolved -- which is what turns a row's verdict to
    ``NOT VERIFIED`` -- and ``external`` names the calls that leave the routine set the walk runs
    over.
    """

    __slots__ = ("nodes", "routines", "missing", "external")

    def __init__(self, nodes, routines, missing, external):
        self.nodes = nodes
        self.routines = routines
        self.missing = missing
        self.external = external


def exercised_closure(entry_routine, entry_tag, catalogue):
    """The tag-scoped, fall-through-aware closure of an option's entry point.

    ``catalogue`` is the one routine set the option is measured over: the IFCAP catalogue for an
    IFCAP entry routine, otherwise the owning package's routine files.  A call whose routine is
    not a file in that set leaves the ported slice: it is recorded as external and neither
    followed nor allowed to decide a tier.  The walk stops ``DEPTH_LIMIT`` calls beyond the entry
    label and holds at most ``NODE_LIMIT`` labels, and both bounds are recorded through ``missing``
    when they bite so a truncated walk can never read as verified.
    """
    nodes = {}
    missing = []
    external = set()
    queue = [(entry_routine, entry_tag, 0)]
    while queue:
        routine_name, tag, depth = queue.pop(0)
        routine = catalogue.get(routine_name)
        if routine is None:
            missing.append(f"{tag}^{routine_name}" if tag else f"^{routine_name}")
            continue
        if not tag:
            tag = routine.first_label
        if tag not in routine.labels:
            missing.append(f"{tag}^{routine_name}")
            continue
        key = (routine_name, tag)
        if key in nodes:
            continue
        if len(nodes) >= NODE_LIMIT:
            missing.append(f"node limit {NODE_LIMIT} reached at {tag}^{routine_name}")
            continue
        nodes[key] = depth
        for index in routine.body(tag):
            for callee, callee_tag in routine.calls(index):
                if callee is None:
                    target = routine_name
                else:
                    target = callee
                    if callee not in catalogue:
                        external.add(f"{callee_tag}^{callee}" if callee_tag else f"^{callee}")
                        continue
                if depth + 1 > DEPTH_LIMIT:
                    continue
                queue.append((target, callee_tag, depth + 1))
    routines = tuple(sorted({name for name, _ in nodes}))
    return Closure(nodes, routines, tuple(missing), tuple(sorted(external)))


BUSINESS_PREFIX = "PRC"
BUSINESS_ROOTS = frozenset({"PROST"})


def is_business_global(root):
    """Whether a global root is IFCAP business data rather than scratch or Kernel state."""
    upper = root.upper()
    return upper.startswith(BUSINESS_PREFIX) or upper in BUSINESS_ROOTS


def written_globals(code):
    """The ``(command, root)`` pairs where a SET, KILL or MERGE writes a business global.

    A SET's target is the text before its first top-level ``=``, so ``S X=^PRC(442,DA,7)`` is a
    read and ``S $P(^PRC(442,D0,15,9999999,0),U,1)=9999999`` is a write.  A KILL or MERGE treats
    its whole argument list as targets, which is what catches ``K ^PRC(441,PRCHU)``.
    """
    written = []
    commands = line_commands(code)
    for position, command in enumerate(commands):
        if command.word not in SET_WORDS and command.word not in WRITE_WORDS:
            continue
        end = commands[position + 1].start if position + 1 < len(commands) else len(code)
        for item in split_top_level(code[command.end:end], ","):
            target = item
            if command.word in SET_WORDS:
                cut = first_top_level_equals(item)
                if cut >= 0:
                    target = item[:cut]
            for match in GLOBAL_REFERENCE.finditer(target):
                if is_business_global(match.group(1)):
                    written.append((command.word, match.group(1)))
    return written


def queue_block_open(routine, body, position):
    """The line that opens the TaskMan queue block a ``^%ZTLOAD`` call sits in, if it is visible.

    The block opens on the line that first declares ``ZTDESC``/``ZTRTN``/``ZTSAVE``/``ZTDTH``
    above the call, which is ``PRCPRSSR.m:30`` for the stock status report: the citation the
    evidence asks for is the block, not the call alone.
    """
    earliest = None
    for step in range(position - 1, -1, -1):
        if QUEUE_DECLARATION.search(routine.lines[body[step]]):
            earliest = body[step]
        else:
            break
    return earliest


def template_support(routine, body, marker_index):
    """A print or sort template reference elsewhere in the body, as a supporting citation."""
    for index in body:
        if index == marker_index:
            continue
        code = blank_strings(strip_comment(routine.lines[index]))
        match = TEMPLATE_REFERENCE.search(code)
        if not match:
            continue
        kind = match.group(1)
        noun = "sort template" if kind == "BY" else "print template"
        return f"{noun} {kind}= @ {routine.name}.m:{index + 1} (label {routine.enclosing[index]})"
    return ""


def scan_label_markers(routine, tag):
    """The marker constructor arguments of one label, scanned once for every option.

    Kept apart from ``scan_body`` so the scan itself can be cached per label while each caller
    still gets its own ``Marker`` instances, whose ``depth`` ``scan_closure`` sets per closure.
    """
    three = []
    two = []
    body = routine.body(tag)
    if not body:
        return (), ()
    codes = [blank_strings(strip_comment(routine.lines[index])) for index in body]
    for position, index in enumerate(body):
        code = codes[position]
        if not code.strip():
            continue
        label = routine.enclosing[index]
        line = index + 1
        for word, root in written_globals(code):
            three.append((TIER_THREE, f"{word} ^{root}", routine.name, line, label, "", 0))
        for match in GLOBAL_REFERENCE.finditer(code):
            name = match.group(1).upper()
            if name in TIER_THREE_ROUTINES or name.startswith(TIER_THREE_PREFIXES):
                three.append((TIER_THREE, f"^{name}", routine.name, line, label, "", 0))
            elif name in TIER_TWO_QUEUE_ROUTINES:
                opening = queue_block_open(routine, body, position)
                support = (
                    f"queue block opens at {routine.name}.m:{opening + 1}"
                    if opening is not None
                    else ""
                )
                two.append((TIER_TWO, f"queueing ^{name}", routine.name, line, label,
                            support, 0))
            elif name in TIER_TWO_TEMPLATE_ROUTINES:
                two.append((TIER_TWO, f"template ^{name}", routine.name, line, label,
                            template_support(routine, body, index), 1))
            elif name.startswith("VALM"):
                two.append((TIER_TWO, f"List Manager ^{name}", routine.name, line, label,
                            "", 3))
            elif name.startswith(TIER_TWO_PREFIXES):
                two.append((TIER_TWO, f"ScreenMan ^{name}", routine.name, line, label,
                            "", 4))
        match = TEMPLATE_REFERENCE.search(code)
        if match:
            kind = match.group(1)
            two.append((TIER_TWO, f"template reference {kind}=", routine.name, line, label,
                        "", 2))
        if UNTAGGED_DATE.search(code) and not TAGGED_DATE.search(code):
            window = list(range(max(0, position - 2), position + 1))
            for step in window:
                if not PROMPT_TEXT.search(codes[step]):
                    continue
                prompt_index = body[step]
                support = (
                    f"%DT(\"A\") prompt text set at {routine.name}.m:{prompt_index + 1} "
                    f"(label {routine.enclosing[prompt_index]})"
                )
                two.append((TIER_TWO, "date prompt ^%DT", routine.name, line, label,
                            support, 5))
                break
    return tuple(three), tuple(two)


def scan_body(routine, tag):
    """The tier markers reachable from one label of one routine."""
    fields_three, fields_two = routine.marker_fields(tag)
    return (
        [Marker(*fields) for fields in fields_three],
        [Marker(*fields) for fields in fields_two],
    )


def scan_closure(closure, catalogue):
    """The tier markers of a whole exercised closure, deduplicated and in a fixed order.

    Each marker carries the depth of the label it was read on, and the deciding marker is the
    lowest tuple of ``(priority, depth, routine, line)`` -- so a shallower marker always outranks
    a deeper one and two runs over one tree always pick the same marker.
    """
    three = {}
    two = {}
    for routine_name, tag in closure.nodes:
        depth = closure.nodes[(routine_name, tag)]
        body_three, body_two = scan_body(catalogue[routine_name], tag)
        for marker in body_three:
            marker.depth = depth
            three[(marker.text, marker.routine, marker.line)] = marker
        for marker in body_two:
            marker.depth = depth
            two[(marker.text, marker.routine, marker.line)] = marker
    return (
        sorted(three.values(), key=Marker.sort_key),
        sorted(two.values(), key=Marker.sort_key),
    )



TIER_NAMES = {
    TIER_ONE: "Tier 1 read-only roll-and-scroll",
    TIER_TWO: "Tier 2 FileMan template date prompt queue or screen control",
    TIER_THREE: "Tier 3 write RPC HL7 or background job",
}


class Classification:
    """What one option's exercised path decides about it.

    ``line_counts`` maps each routine of the exercised closure to its whole-file line count as
    read from the set the walk ran over, so the tier and total roll-ups never look a routine up in
    the IFCAP catalogue and a routine the closure reaches in another package counts like any
    other.  ``call_sites`` maps each callee routine in the closure to the ``(routine, line)`` that
    first calls it, so a reconciliation row can say where a routine the published closure does not
    name is reached from instead of leaving the difference unexplained.
    """

    __slots__ = ("tier", "basis", "routines", "line_counts", "verdict", "call_sites")

    def __init__(self, tier, basis, routines, line_counts, verdict, call_sites=None):
        self.tier = tier
        self.basis = basis
        self.routines = routines
        self.line_counts = line_counts
        self.verdict = verdict
        self.call_sites = call_sites or {}

    @property
    def line_total(self):
        """The whole-file line count of the exercised closure."""
        return sum(self.line_counts.values())


def classification_basis(marker):
    """The citation form every decidable row carries: marker, file, line and enclosing label."""
    basis = f"{marker.text} @ {marker.routine}.m:{marker.line} (label {marker.label})"
    if marker.support:
        basis = f"{basis}; {marker.support}"
    return basis


ROLL_AND_SCROLL = (
    ("READ", lambda code: any(command.word in ("R", "READ") for command in line_commands(code))),
    ("W !", READ_WRITE.search),
    ("W ?n", READ_POSITION.search),
    ("form feed", FORM_FEED.search),
    ("$C(7)", BELL.search),
)


def roll_and_scroll(closure, catalogue):
    """The roll-and-scroll features on the closure, shallowest citation first.

    A prompt-driven display is what makes an option Tier 1, so ``READ`` outranks the column and
    line writes even where a write is read first in source order, and the shallowest label that
    carries each feature is the one cited.
    """
    found = {}
    for position, (routine_name, tag) in enumerate(closure.nodes):
        depth = closure.nodes[(routine_name, tag)]
        routine = catalogue[routine_name]
        for name, index in routine.feature_hits(tag):
            if name in found:
                continue
            label = routine.enclosing[index]
            found[name] = (depth, position, f"{name} @ {routine_name}.m:{index + 1} "
                                            f"(label {label})")
        if len(found) == len(ROLL_AND_SCROLL):
            break
    citations = []
    for name, _ in ROLL_AND_SCROLL:
        if name in found:
            citations.append(found[name][2])
        if len(citations) == 2:
            break
    return citations


def classify(option, routine_sets):
    """Classify one type-R option from the markers on its exercised closure.

    The walk runs over the IFCAP catalogue when the option's entry routine is an IFCAP file and
    otherwise over the routine files of the package that owns it, so the marker rules, the depth
    cap and the basis text come from the same code paths either way.  An option with no entry
    point, or one whose entry routine is a file in no package directory, has no closure that could
    be measured: it takes the Tier 1 fallback with a basis that says so and a ``NOT VERIFIED``
    verdict, and its closure stays empty rather than invented.  One whose routine set exists but
    whose entry tag is no label in it has an empty closure as well, and that one is fatal: the run
    stops naming the option and the entry it could not measure, because a tier assigned there
    would price a walk that never started.
    """
    routine_name = option["entry_routine"]
    if not routine_name:
        return Classification(
            TIER_ONE,
            "no entry point: the action and the entry action are both empty, so no exercised "
            "closure could be measured and Tier 1 is the rule's fallback rather than a "
            "measurement",
            (),
            {},
            NOT_VERIFIED,
        )
    catalogue = routine_sets.base(routine_name)
    if catalogue is None:
        return Classification(
            TIER_ONE,
            f"entry routine absent from the export: ^{routine_name} is a file in no package "
            "directory, so no exercised closure could be measured and Tier 1 is the rule's "
            "fallback rather than a measurement",
            (),
            {},
            NOT_VERIFIED,
        )

    closure = exercised_closure(routine_name, option["entry_tag"] or None, catalogue)
    three, two = scan_closure(closure, catalogue)
    verdict = NOT_VERIFIED if closure.missing else VERIFIED
    if three:
        tier = TIER_THREE
        basis = classification_basis(three[0])
    elif two:
        tier = TIER_TWO
        basis = classification_basis(two[0])
    else:
        tier = TIER_ONE
        features = roll_and_scroll(closure, catalogue)
        if features:
            basis = (
                f"roll-and-scroll {'; '.join(features)}; no template, date prompt, queue or "
                f"screen control in the exercised closure"
            )
        else:
            if not closure.nodes:
                entry = (
                    f"{option['entry_tag']}^{routine_name}"
                    if option["entry_tag"]
                    else f"^{routine_name}"
                )
                raise Fatal(
                    f"option {option['ien']} {option['name']}: the exercised closure of "
                    f"{entry} is empty, so no tier can be assigned"
                )
            first_routine, first_tag = next(iter(closure.nodes))
            label_line = catalogue[first_routine].labels[first_tag]
            basis = (
                f"no Tier 2 or Tier 3 marker in the exercised closure; first reachable line "
                f"{first_routine}.m:{label_line + 1} (label {first_tag})"
            )
    if closure.missing:
        basis = f"{basis}; unresolvable {closure.missing[0]}"
    sites = {}
    for routine_name, tag in closure.nodes:
        routine = catalogue[routine_name]
        for index in routine.body(tag):
            for callee, _ in routine.calls(index):
                if callee is not None and callee not in sites:
                    sites[callee] = (routine_name, index + 1)
    return Classification(
        tier,
        basis,
        closure.routines,
        {name: catalogue[name].line_count() for name in closure.routines},
        verdict,
        sites,
    )


def named_routines(option):
    """The routines an option names, through its entry routine and its action code."""
    names = []

    def remember(name):
        if name and name not in names:
            names.append(name)

    remember(option["entry_routine"])
    for text in (option.get("entry_action") or "", option.get("action") or ""):
        code = strip_comment(text)
        if not code.strip():
            continue
        for match in re.finditer(r"([A-Za-z%][A-Za-z0-9]*)\^([A-Za-z%][A-Za-z0-9]*)", code):
            remember(match.group(2))
        for match in re.finditer(r"(?:^|\s)\^([A-Za-z%][A-Za-z0-9]*)", code):
            remember(match.group(1))
    return names


def text_tier_flags(code):
    """Whether one piece of M code carries a Tier 3 or a Tier 2 marker."""
    three = bool(written_globals(code))
    two = False
    for match in GLOBAL_REFERENCE.finditer(code):
        name = match.group(1).upper()
        if name in TIER_THREE_ROUTINES or name.startswith(TIER_THREE_PREFIXES):
            three = True
        elif (
            name in TIER_TWO_QUEUE_ROUTINES
            or name in TIER_TWO_TEMPLATE_ROUTINES
            or name.startswith("VALM")
            or name.startswith(TIER_TWO_PREFIXES)
        ):
            two = True
    if TEMPLATE_REFERENCE.search(code):
        two = True
    if UNTAGGED_DATE.search(code) and PROMPT_TEXT.search(code):
        two = True
    return three, two


def whole_routine_flags(routine, cache):
    """The pre-closure marker flags of a whole routine, computed once and reused."""
    flags = cache.get(routine.name)
    if flags is not None:
        return flags
    three = False
    two = False
    for text in routine.lines:
        code = blank_strings(strip_comment(text))
        if not code.strip():
            continue
        line_three, line_two = text_tier_flags(code)
        three = three or line_three
        two = two or line_two
        if three:
            break
    flags = (three, two)
    cache[routine.name] = flags
    return flags


def census_class(option, catalogue, cache):
    """The pre-closure class of one option: whole text, whole named routines, no closure."""
    three = False
    two = False
    for text in (option.get("entry_action") or "", option.get("action") or ""):
        code = blank_strings(strip_comment(text))
        if not code.strip():
            continue
        line_three, line_two = text_tier_flags(code)
        three = three or line_three
        two = two or line_two
    ifcap_named = False
    for name in named_routines(option):
        routine = catalogue.get(name)
        if routine is None:
            continue
        ifcap_named = True
        if three:
            break
        line_three, line_two = whole_routine_flags(routine, cache)
        three = three or line_three
        two = two or line_two
    if three:
        return CENSUS_T3_MARKED
    if two:
        return CENSUS_T2_MARKED
    if ifcap_named:
        return CENSUS_NO_MARKER_IFCAP_ROUTINE
    return CENSUS_NO_IFCAP_ROUTINE


def read_options(root):
    """The type-R options, sorted by numeric IEN, with the full row count beside them."""
    path = require_file(root, OPTIONS_PATH)
    required = (
        "ien",
        "name",
        "type",
        "entry_action",
        "action",
        "entry_routine",
        "entry_tag",
    )
    rows = []
    try:
        with open(path, "r", encoding="utf-8", errors="replace", newline="") as handle:
            reader = csv.DictReader(handle)
            columns = reader.fieldnames or ()
            absent = [name for name in required if name not in columns]
            if absent:
                raise Fatal(
                    f"malformed {OPTIONS_PATH}: missing column {', '.join(absent)}"
                )
            rows = list(reader)
    except csv.Error as error:
        raise Fatal(f"malformed {OPTIONS_PATH}: {error}")
    selected = [row for row in rows if (row.get("type") or "").strip() == "R"]
    if not selected:
        raise Fatal(f"malformed {OPTIONS_PATH}: no type R rows")
    return selected, len(rows)


def read_static_closure(root):
    """Option 1901's depth-3 static bound from ``closures.csv``, as a comparison only.

    That file's figure is a frontier-capped static closure keyed by option IEN; it is reported
    beside the exercised closure and is never labelled exercised, because the depth-3 static walk
    of the display reaches the 207 routines that row states while the exercised closure reaches
    7 routines and 572 lines, of which the five published routines account for 455.  The
    exercised figures are this module's ``CALIBRATION`` row for option 1901 in the ``tiers.csv``
    it writes; the 207 is what this function reads.
    """
    path = os.path.join(root, *CLOSURES_PATH.split("/"))
    if not os.path.isfile(path):
        return None
    try:
        with open(path, "r", encoding="utf-8", errors="replace", newline="") as handle:
            for row in csv.DictReader(handle):
                if (row.get("option_ien") or "").strip() == "1901":
                    return row
    except (OSError, csv.Error):
        return None
    return None


def require_file(root, relative):
    """The absolute path of a required input, or a ``Fatal`` naming the missing file."""
    path = os.path.join(root, *relative.split("/"))
    if not os.path.isfile(path):
        raise Fatal(f"missing input file: {relative}")
    if os.path.getsize(path) == 0:
        raise Fatal(f"empty input file: {relative}")
    return path


def option_sort_key(option):
    try:
        return (0, int(option["ien"]), "")
    except (TypeError, ValueError):
        return (1, 0, option["ien"] or "")


def measure(root):
    """Classify the population and build every row of ``tiers.csv``."""
    require_file(root, OPTION_EXPORT)
    options, total_rows = read_options(root)
    catalogue = load_catalogue(root)
    routine_sets = RoutineSets(root, catalogue, package_index(root))

    ordered = sorted(options, key=option_sort_key)
    results = []
    flags = {}
    for option in ordered:
        results.append(
            (option, classify(option, routine_sets), census_class(option, catalogue, flags))
        )

    calibration_rows = []
    for ien, name, required_tier in CALIBRATION:
        match = next((item for item in results if item[0]["ien"] == ien), None)
        if match is None:
            raise Fatal(f"calibration failed: option {ien} {name} is not in the type R population")
        option, result, _ = match
        basis = calibration_basis(ien, name, required_tier, result, catalogue)
        unreached = [
            routine
            for routine in PUBLISHED_CLOSURE_1901
            if ien == "1901" and routine[0] not in result.routines
        ]
        verdict = PASS if result.tier == required_tier and not unreached else FAIL
        if unreached:
            basis = (
                f"{basis}; the published closure also requires "
                f"{', '.join(name for name, _ in unreached)} on the exercised path and the walk "
                f"does not reach it, which is the fall-through failure the closure exists to "
                f"prevent"
            )
        calibration_rows.append(
            [ROW_CALIBRATION, ien, option["name"], result.tier, "1", str(len(result.routines)),
             str(result.line_total), basis, "", verdict]
        )
        if verdict == FAIL:
            missing_routines = (
                f"; routines not reached: {', '.join(name for name, _ in unreached)}"
                if unreached
                else ""
            )
            raise Fatal(
                f"calibration failed: option {ien} {name} must be {required_tier} but the "
                f"exercised closure gives {result.tier} ({result.basis}){missing_routines}"
            )

    rows = []
    for option, result, _ in results:
        rows.append([
            ROW_OPTION,
            option["ien"],
            option["name"],
            result.tier,
            "1",
            str(len(result.routines)),
            str(result.line_total),
            result.basis,
            ";".join(result.routines),
            result.verdict,
        ])

    present = [tier for tier in TIER_ORDER if any(result.tier == tier for _, result, _ in results)]
    tier_totals = {}
    for tier in present:
        members = [result for _, result, _ in results if result.tier == tier]
        counts = {}
        for result in members:
            for name, count in result.line_counts.items():
                counts.setdefault(name, count)
        tier_totals[tier] = len(members)
        rows.append([
            ROW_TIER,
            tier,
            TIER_NAMES[tier],
            tier,
            str(len(members)),
            str(len(counts)),
            str(sum(counts.values())),
            "distinct routines over the tier so a utility shared by two options is counted once "
            "and no line of M is counted twice",
            "",
            DERIVED,
        ])

    census_counts = {name: 0 for name in CENSUS_ORDER}
    for _, _, census in results:
        census_counts[census] += 1
    census_total = sum(census_counts.values())
    for name in CENSUS_ORDER:
        rows.append([
            ROW_CENSUS,
            name,
            "pre-closure class",
            "",
            str(census_counts[name]),
            "",
            "",
            "first pass over the option's own action and entry action and every routine it "
            "names scanned whole; a class count and not a tier",
            "",
            DERIVED,
        ])
    rows.append([
        ROW_CENSUS,
        "CENSUS_TOTAL",
        "pre-closure classes summed",
        "",
        str(census_total),
        "",
        "",
        "the four pre-closure classes summed; they are not the tiers",
        "",
        AGREES if census_total == len(results) else DIFFERS,
    ])

    rows.extend(calibration_rows)
    rows.extend(reconciliation_rows(results, len(ordered), total_rows, catalogue, root))

    total_count = sum(tier_totals.values())
    all_counts = {}
    for _, result, _ in results:
        for name, count in result.line_counts.items():
            all_counts.setdefault(name, count)
    rows.append([
        ROW_TOTAL,
        "TOTAL",
        "every classified option",
        "",
        str(total_count),
        str(len(all_counts)),
        str(sum(all_counts.values())),
        "the option_count cell is the sum of the tier rows; the closure-routine and line cells "
        "are the population-wide distinct figures over every classified option's exercised "
        "closure, which the tier rows over-count because each TIER row is distinct only within "
        "its own tier; AGREES only when it equals the measured type R population and the count "
        "of OPTION rows",
        "",
        AGREES
        if total_count == len(results) == len(ordered)
        else DIFFERS,
    ])

    summary = (
        f"tiers.csv: {len(ordered)} type R options ("
        + ", ".join(f"{tier} {tier_totals[tier]}" for tier in present)
        + f"), calibration {sum(1 for row in calibration_rows if row[9] == PASS)} of "
        f"{len(calibration_rows)} PASS -> {OUTPUT_PATH}"
    )
    return rows, summary


def calibration_basis(ien, name, required_tier, result, catalogue):
    """The evidence a calibration row carries, including the published figure it is held to."""
    published = ""
    if ien == "1901":
        parts = " + ".join(f"{routine} {count}" for routine, count in PUBLISHED_CLOSURE_1901)
        published_total = sum(count for _, count in PUBLISHED_CLOSURE_1901)
        measured = " + ".join(
            f"{routine} {catalogue[routine].line_count()}"
            for routine in result.routines
            if routine in catalogue
        )
        published = (
            f"published exercised closure {parts} = {published_total} lines over "
            f"{len(PUBLISHED_CLOSURE_1901)} routines; measured {measured} = "
            f"{result.line_total} lines over {len(result.routines)} routines; "
        )
    return (
        f"{published}required {required_tier} for {name}; measured tier {result.tier} from "
        f"{result.basis}"
    )


def reconciliation_rows(results, population, total_rows, catalogue, root):
    """The three rows that hold the measurement against the figures the artifacts publish."""
    census_counts = {name: 0 for name in CENSUS_ORDER}
    for _, _, census in results:
        census_counts[census] += 1
    carried_over = {
        "CENSUS_T3_MARKED": census_counts[CENSUS_T3_MARKED],
        "CENSUS_T2_MARKED": census_counts[CENSUS_T2_MARKED],
        "CENSUS_NO_MARKER_IFCAP_ROUTINE": census_counts[CENSUS_NO_MARKER_IFCAP_ROUTINE],
        "CENSUS_NO_IFCAP_ROUTINE": census_counts[CENSUS_NO_IFCAP_ROUTINE],
    }
    same = all(carried_over[name] == PUBLISHED_CENSUS[name] for name in PUBLISHED_CENSUS)
    rows = [[
        ROW_RECONCILIATION,
        "AAP_PUBLISHED_CENSUS",
        "pre-closure census",
        "",
        str(sum(carried_over.values())),
        "",
        "",
        "measured "
        + " / ".join(f"{name} {carried_over[name]}" for name in CENSUS_ORDER)
        + " = "
        + str(sum(carried_over.values()))
        + "; a class is decided by marker text in the option's own action and in every routine "
        "it names, so a routine named but never reached still marks its option here while it "
        "cannot decide the tier; the published classes differ because this pass counts a "
        "business write in every form that names a ^PRC* or ^PROST target, a write through "
        "$P( or $E( included, where the published rule names the literal forms S ^PRC and "
        "K ^PRC, and because it treats a named routine as IFCAP's only when a file of that name "
        "exists under Packages/IFCAP/Routines, so an option whose action names a Kernel routine "
        "contributes no IFCAP routine here; neither choice reaches the tier rows, which are "
        "settled by the exercised closure",
        "artifact 10 publishes "
        + " / ".join(f"{name} {PUBLISHED_CENSUS[name]}" for name in CENSUS_ORDER)
        + f" = {PUBLISHED_CENSUS_TOTAL}",
        AGREES if same else DIFFERS,
    ]]
    rows.append([
        ROW_RECONCILIATION,
        "POPULATION",
        "type R options",
        "",
        str(population),
        "",
        "",
        f"measured {population} type R rows of {total_rows} PRC-prefixed rows in {OPTIONS_PATH}; "
        f"the population the tier counts sum to, read from {OPTION_EXPORT} by that measurement",
        f"artifact 10 expects {PUBLISHED_POPULATION} type R options",
        AGREES if population == PUBLISHED_POPULATION else DIFFERS,
    ])
    reference = next((result for option, result, _ in results if option["ien"] == "1901"), None)
    published_names = tuple(name for name, _ in PUBLISHED_CLOSURE_1901)
    published_lines = sum(count for _, count in PUBLISHED_CLOSURE_1901)
    measured_names = reference.routines if reference else ()
    measured_lines = reference.line_total if reference else 0
    static = read_static_closure(root)
    if static is None:
        static_note = f"{CLOSURES_PATH} does not list option 1901"
    else:
        static_note = (
            f"{CLOSURES_PATH} gives the depth-{static.get('depth_limit', '?')} frontier-capped "
            f"static bound of {static.get('routine_count', '?')} routines and "
            f"{static.get('line_count', '?')} lines for the same option, which is not an "
            f"exercised closure"
        )
    extra = [name for name in measured_names if name not in published_names]
    absent = [name for name in published_names if name not in measured_names]
    if extra or absent:
        delta = []
        for name in extra:
            site = reference.call_sites.get(name) if reference else None
            where = f", called at {site[0]}.m:{site[1]}" if site else ""
            delta.append(f"adds {name} {catalogue[name].line_count()}{where}")
        for name in absent:
            delta.append(f"does not reach {name}")
        delta_note = "the difference is reconciled as: " + "; ".join(delta)
    else:
        delta_note = "the measured closure is the published closure"
    rows.append([
        ROW_RECONCILIATION,
        "CLOSURE_1901",
        "exercised closure of option 1901",
        "",
        "",
        str(len(measured_names)),
        str(measured_lines),
        "measured exercised closure "
        + (" + ".join(f"{name} {catalogue[name].line_count()}" for name in measured_names)
           or "none")
        + f" = {measured_lines} lines over {len(measured_names)} routines; {delta_note}; "
        f"{static_note}",
        "artifact 10 publishes five routines "
        + " + ".join(f"{name} {count}" for name, count in PUBLISHED_CLOSURE_1901)
        + f" = {published_lines} lines and reconciles a six-routine 490-line walk as 490 - 35 "
        "(the PRCUTL word-wrap wrapper) = 455",
        AGREES
        if tuple(measured_names) == published_names and measured_lines == published_lines
        else DIFFERS,
    ])
    return rows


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
    descriptor, temporary = open_temporary(directory, ".tiers-", ".csv")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(HEADER)
            writer.writerows(rows)
            # The temporary is created 0600 and the rename keeps it, so set the tree's 0644
            # before publishing.
            os.fchmod(stream.fileno(), 0o644)
        os.replace(temporary, os.path.join(directory, OUTPUT_PATH.split("/")[-1]))
    except OSError as error:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise Fatal(f"cannot write {OUTPUT_PATH}: {error.strerror or error}")


# Line separators and the bidirectional overrides: each would break one diagnosis into two lines
# or reorder the text a reader sees, so each is rendered as its escape rather than passed through.
LINE_AND_BIDI_CONTROLS = frozenset(
    {0x2028, 0x2029, 0x200E, 0x200F}
    | set(range(0x202A, 0x202F))
    | set(range(0x2066, 0x206A))
)


def sanitise(text):
    """Render one diagnosis on one line, with every control character escaped.

    The root comes from the command line, so a newline or a carriage return in it would forge a
    second diagnostic line and an ANSI escape would drive the operator's terminal.  Each such
    character becomes the escape a reader can still see, ``\\n`` and ``\\r`` as themselves, every
    other C0 control, DEL and every C1 control as ``\\xNN``, and a line separator or a
    bidirectional override as ``\\uNNNN``.  Every other character passes through unchanged, so a
    message made only of printable text is byte-identical to the text it was built from.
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
        elif code in LINE_AND_BIDI_CONTROLS:
            rendered.append(f"\\u{code:04x}")
        else:
            rendered.append(character)
    return "".join(rendered)


def main(argv):
    """Run the measurement and return the process exit status."""
    if len(argv) != 2:
        sys.stderr.write(sanitise(f"error: usage: {PROGRAM} <repository root>") + "\n")
        return 2
    root = argv[1]
    if not os.path.isdir(root):
        sys.stderr.write(sanitise(f"error: input root is not a directory: {root}") + "\n")
        return 2
    try:
        rows, summary = measure(root)
        write_csv(root, rows)
    except Fatal as error:
        sys.stderr.write(sanitise(f"error: {error}") + "\n")
        return 1
    except OSError as error:
        sys.stderr.write(sanitise(f"error: {error.strerror or error}") + "\n")
        return 1
    except Exception as error:
        # A failure the code above did not foresee is reported the way a measured one is: one
        # line naming the root, never a traceback with this script's path and source in it.
        # KeyboardInterrupt and SystemExit are not Exception, so signal and exit behaviour is
        # unchanged.
        sys.stderr.write(
            sanitise(f"error: measurement of {root} failed: {type(error).__name__}: {error}")
            + "\n"
        )
        return 1
    print(summary)
    return 0




if __name__ == "__main__":
    sys.exit(main(sys.argv))
