#!/usr/bin/env python3
"""Measure the export's routine call graph and the closure of every IFCAP option entry point.

Usage: measure_callgraph.py <repository-root>

Two CSVs are written under <repository-root>/blueprint/understand/data/:

  call-edges.csv  one row per distinct routine-to-routine reference in the export: the caller
                  routine, the caller's package, the label before the caret, the callee
                  routine, the callee's package, whether the export carries a file of that
                  name, and the first line of the caller where the pair appears.
  closures.csv    one row per IFCAP-namespace option that resolves an entry routine, carrying
                  that option's routine closure to a fixed depth: the routine and line counts,
                  the routines the export does not carry, the deepest level reached and the
                  frontier the depth cap left.

Caller scope. call-edges.csv covers the whole export: callers are every routine under every
Packages/<package>/Routines/ (39,621 files in 175 folders at the base commit), because plan
artifact 12 needs the cross-package edges among all work packages and Step 2 artifact 05 needs
the package rollups, neither of which an IFCAP-only slice can supply. A callee joins by its own
file name against the unique basenames of those routines; the 435 callees the export carries no
file for -- the Kernel intrinsics %DT, %ZIS and %ZISC among them, since
Packages/*/Routines/%*.m matches no file -- are reported with callee_is_routine_file=no rather
than dropped, resolved by guess or invented.

closures.csv asks a different question and keeps its own resolution, because its readers are
the tier calibration and the security artifacts: there a '%' target resolves through the file
whose name drops the '%' (Packages/Kernel/Routines/ZIS.m declares %ZIS on its first line), and
only when that file declares the percent name. A closure that listed %ZIS among the routines
the IFCAP code calls but the export does not carry would misstate what it reaches.

Two closures, two different numbers. The DECLARED-EXERCISED closure of EN3^PRCHRPT is the five
routines and 455 lines of M that the source contract exercises. It is declared in
DECLARED_EXERCISED with one citation per routine and ASSERTED on every run, because the tier
calibration (option 1901 must classify as Tier 1) and the parity artifacts rest on that figure;
it is never written to closures.csv, because no static rule reproduces it and a static count
printed beside it would read as a contradiction. The closure closures.csv carries is the STATIC
one: a breadth-first walk over the routine-level adjacency this run builds from every routine in
the export, and it is a larger number for the same entry point.

Depth. The walk starts at depth 0 with the root itself and expands every node below DEPTH_LIMIT,
so a root's direct callees are depth 1. Unbounded, the closure of M saturates -- from PRCHRPT
alone it reaches 7,454 routines at depth 40, because FileMan and Kernel reach nearly everything --
so the cap, not convenience, is what keeps the figure discriminating between options instead of
converging on the whole repository. A node the export carries no file for is still visited: it
adds no lines and is counted in missing_routine_count, so frontier_at_limit = 0 states that a
closure was exhausted inside the cap rather than that a value is absent.

Entry points. An IFCAP option is a ^DIC(19,<ien>,0) record whose first piece begins with PRC,
the prefix Packages.csv registers for the package; piece 5 is field 3.6 CREATOR, a pointer to
file 200, and piece 12 is field 12 PACKAGE, empty on OPTION 1901 itself, so neither can stand in
for the prefix. An option's entry point is the ^DIC(19,<ien>,25) value, or the ^DIC(19,<ien>,20)
entry action when field 25 is empty, resolved exactly as options.csv resolves it: a value
carrying a caret splits into tag and routine at the first caret, a value with no caret names the
routine itself, and a longer line of M takes the routine its last caret reference names. At the
base commit the 1,035 PRC options name 670 distinct entry points, 584 reached through field 25
and 86 through field 20. A value carrying a parenthesised argument list (EN^SCMCCV6(0,0),
MAIN^SCMCHL(1), PRNTONLY^GMRCIR(120)) is reduced to the routine name it states, exactly as
options.csv records it, because the argument list belongs to the call and not to the option's
entry point. An option that names no routine at all gets no row: 195 of the 1,035 name none, so
closures.csv carries 840 rows and never a padded one. A routine the export carries no file for
still gets its row, with root_exists = no; the five are PRC, PRCMDOC, PRCMRD, PRCMTR and RC,
which are the same five options.csv names without a file under Packages/.

Edge grammar. call-edges.csv applies its rule exactly. A line is first cleaned by walking it
once: every character inside a double-quoted string is dropped (a doubled "" is an escaped
quote) and a ';' outside one ends the line, so neither the DIC("S") screens nor
ZTRTN="ZTSK^PRCHRPT" yields an edge. Every $$[tag]^routine in the cleaned line is an edge,
whatever follows it. Each D/DO, G/GOTO, J/JOB keyword not preceded by a word character, '%' or
'$' contributes the rest of the line, split on the commas outside parentheses, and each part
must start with [tag]^routine; a routine name followed by '(' or ',' is the global reference it
looks like -- D ^LA(T,"O") -- and is rejected. That asymmetry is the whole rule and is
load-bearing: a $$ reference legitimately carries an argument list, while a DO or GOTO
reference followed by one names a global's subscript. Filtering both forms costs every
$$TAG^RTN(args) call (122,616 rows instead of 193,183); filtering neither admits every global
root as a callee (245,429 rows, with DD, LA, LR, PS, VA and XG among them).

Closure grammar. The closure pass reads every routine's lines with the wider grammar a closure
needs:
a keyword counts only at a command position (index 0, or a character before it of space, '.' or
')', and a character after it of space, ':', '^', '$', '@', '%' or end of line, which rejects
the D of DIC= and of $D(); the argument list runs to the first space outside parentheses; an
element may carry a parenthesised argument list, because VistA passes parameters as
D EN^DDIOL("text") and D EDIT^PRC0B(.X,...); a ':' postconditional is cut before the target is
read, because M writes the condition after it (G W2^PRCSP1B:'$D(PRC("SITE"))); and a doubled
space after the keyword marks an empty argument list followed by another command
(I cond D  D EN^X). Under the edge grammar every parameterised call would drop out of the
closure and understate what an option reaches, so the two grammars answer two different
questions and each is pinned by the numbers in its own file.

Output is deterministic: rows sorted, '\n' endings, UTF-8, no timestamps and no absolute paths,
so two runs are byte-identical.

Failure behaviour follows the contract the five Understand scripts share. Exit status 0 means
the two CSVs were written; exit status 2 means the run could not do its work and did not
publish both CSVs, leaving the pair as it was or half updated; exit status 1 is never used
here, because it is reserved for check_docs.py's report that holds a FAIL row. Every fatal path
exits 2 having written exactly one line to stderr, beginning with this script's own file name
and a colon -- measure_callgraph.py: <message> -- with no 'error:' prefix and no second line,
and it names the input at fault: a missing or extra argument, a root that is not a directory, a
routine tree or the option export absent, an unreadable routine file, a routine directory the
walk cannot read, a routine file that is not a regular file or that holds more than the byte
limit, or a temporary that cannot be written or renamed.

Standard library only. Writes nothing outside blueprint/understand/data/ and reads Packages/
read-only.
"""

import csv
import os
import re
import stat
import string
import sys
# Temporary files are created with os.open(..., O_NOFOLLOW), so tempfile is not used here.
from collections import deque

# Every failure line opens with the program's own file name, the shape all five Understand
# scripts share, so an operator can tell which script reported it from the line alone.
PROGRAM = "measure_callgraph.py"

ROUTINES_ROOT = "Packages"
CALLER_PACKAGE = "IFCAP"
CALLER_SUBDIR = os.path.join("Packages", CALLER_PACKAGE, "Routines")
OPTION_ZWR = os.path.join("Packages", "Kernel", "Globals", "19+OPTION.zwr")
DATA_SUBDIR = os.path.join("blueprint", "understand", "data")

# Name prefix that Packages.csv registers for the IFCAP package, applied to piece 1 of the zero
# node.  Neither pointer piece can stand in for it: piece 5 is field 3.6 CREATOR, a pointer to
# file 200, and piece 12 is field 12 PACKAGE, which is empty on OPTION 1901 itself.
IFCAP_PREFIX = "PRC"

EDGES_CSV = "call-edges.csv"
EDGES_HEADER = (
    "caller_routine",
    "caller_package",
    "tag",
    "callee_routine",
    "callee_package",
    "callee_is_routine_file",
    "first_line",
)

CLOSURES_CSV = "closures.csv"
CLOSURES_HEADER = (
    "option_ien",
    "option_name",
    "option_type",
    "entry_point",
    "root_routine",
    "root_exists",
    "depth_limit",
    "routine_count",
    "line_count",
    "missing_routine_count",
    "max_depth",
    "frontier_at_limit",
)

# The closure is taken to a fixed depth: the root at 0, its direct callees at 1. Unbounded the
# walk saturates the repository, so a cap that is too deep stops discriminating between options.
DEPTH_LIMIT = 3

# The largest routine file a run will read, in bytes. The export carries 39,621 routine files and
# its largest is 77,038 bytes (Packages/Scheduling/Routines/SCANTYPEDEFS.m), so 4 MiB is more than
# fifty times the largest routine any M file here reaches. A larger file is refused instead of
# being streamed into memory, which is what makes every later read of an indexed file bounded.
ROUTINE_BYTE_LIMIT = 4 << 20

# The one option and entry point whose exercised closure the source contract states, with the
# citation for each routine's place in that closure. Asserted: a mismatch means the tree is not
# the tree the parity artifacts describe, and no CSV is written.
DECLARED_OPTION_IEN = 1901
DECLARED_ENTRY_POINT = "EN3^PRCHRPT"
DECLARED_ROOT_ROUTINE = "PRCHRPT"
DECLARED_EXERCISED_LINES = 455
DECLARED_EXERCISED = (
    ("PRCHRPT", 139, "entry routine; option nodes 19+OPTION.zwr:14687-14691 and :81148-81153"),
    ("PRCFSITE", 54, "PRCHRPT.m:6"),
    ("PRCHPAT", 88, "PRCHRPT.m:13"),
    ("PRCHDP1", 72, "PRCHRPT.m:74"),
    ("PRCHDP2", 102, "PRCHDP1.m:64"),
)

# Direct routine edges the extractor must find in PRCHRPT.m, as (line, tag, routine). Line 48
# carries two. A missing pair means the grammar regressed.
GUARD_ROUTINE = "PRCHRPT"
GUARD_EDGES = (
    (6, "", "PRCFSITE"),
    (13, "EN3", "PRCHPAT"),
    (28, "", "%ZIS"),
    (29, "", "%ZISC"),
    (44, "", "%ZISC"),
    (48, "", "%ZISC"),
    (48, "", "PRCHQUE"),
    (56, "", "PRCHQUE"),
    (64, "", "PRCHQUE"),
    (74, "", "PRCHDP1"),
    (80, "", "DIC"),
    (81, "", "PRCHQUE"),
    (122, "", "%ZTLOAD"),
    (135, "DECODEUP", "XMCU1"),
    (138, "ENT", "XMGAPI0"),
)

ROUTINE_NAME_CHARS = frozenset(string.ascii_letters + string.digits + "%")
# M command words. Used only to notice that a D/DO/G/GOTO occurrence was really the head of a
# command word standing as another command's argument, as in "K DO D FILE^DICN".
COMMAND_KEYWORDS = frozenset(
    (
        "B",
        "BREAK",
        "C",
        "CLOSE",
        "D",
        "DO",
        "E",
        "ELSE",
        "F",
        "FOR",
        "G",
        "GOTO",
        "H",
        "HALT",
        "I",
        "IF",
        "J",
        "JOB",
        "K",
        "KILL",
        "L",
        "LOCK",
        "M",
        "MERGE",
        "N",
        "NEW",
        "O",
        "OPEN",
        "Q",
        "QUIT",
        "R",
        "READ",
        "S",
        "SET",
        "T",
        "U",
        "USE",
        "V",
        "VIEW",
        "W",
        "WRITE",
        "X",
        "XECUTE",
    )
)
# Characters that may follow a D/DO/G/GOTO keyword standing as a command. A letter following it
# means the keyword was the head of a longer word, as in DIC= or D0=.
KEYWORD_FOLLOW = frozenset(" :^$@%")
CALL_ELEMENT = re.compile(r"^\+?([A-Za-z0-9%]*)\^([A-Za-z0-9%]+)(?:\(.*\))?$")
OPTION_ZERO = re.compile(r'^\^DIC\(19,(\d+),0\)=("(?:[^"]|"")*")$')
OPTION_ENTRY = re.compile(r'^\^DIC\(19,(\d+),25\)=("(?:[^"]|"")*")$')
OPTION_ENTRY_ACTION = re.compile(r'^\^DIC\(19,(\d+),20\)=("(?:[^"]|"")*")$')
# The three shapes an option's action value can take, tested in this order: a bare routine name,
# a whole TAG^ROUTINE value, or a longer line of M naming its routine after one or more carets.
ENTRY_BARE_ROUTINE = re.compile(r"^[%A-Za-z][%A-Za-z0-9]*$")
ENTRY_TAG_ROUTINE = re.compile(r"^[%A-Za-z][%A-Za-z0-9]*\^[%A-Za-z][%A-Za-z0-9]*$")
ENTRY_ROUTINE_REFERENCE = re.compile(r"\^([%A-Za-z][%A-Za-z0-9]*)")
MASK_CHAR = "\x00"

# The call-edges.csv rule. CALL_ELEMENT above belongs to the closure grammar; these three belong
# to the emitted edge table, whose numbers are published and must not drift. The two grammars are
# deliberately different -- see the module docstring -- so neither set of patterns may replace the
# other, and their asymmetry between the $$ form and the DO/GOTO form is what keeps global roots
# such as ^LA(T,"O") out of the callee column.
REFERENCE_FUNCTION = re.compile(r"\$\$([%A-Za-z][%A-Za-z0-9]*)?\^([%A-Za-z][%A-Za-z0-9]*)")
REFERENCE_COMMAND = re.compile(r"(?<![\w%$])(?:D|DO|G|GOTO|J|JOB)\s+")
REFERENCE_ELEMENT = re.compile(r"^\s*([%A-Za-z][%A-Za-z0-9]*)?\^([%A-Za-z][%A-Za-z0-9]*)")


def fail(message):
    """Report one prefixed line on stderr and exit with the family's failure status, 2."""
    sys.stderr.write(PROGRAM + ": " + message + "\n")
    raise SystemExit(2)


def mask_line(line):
    """Return the statement part of a source line with quoted content replaced by MASK_CHAR.

    The statement part keeps every position it covers aligned with the input, so a position in
    the result is a position in the source. A ';' outside a string ends the statement; a ';'
    inside a string is data. Quote state toggles on every '"', which is correct for M because
    a quote inside a string is written as a doubled quote and therefore toggles twice.
    """
    pieces = []
    quoted = False
    pos = 0
    length = len(line)
    while pos < length:
        quote = line.find('"', pos)
        if quoted:
            stop = quote if quote >= 0 else length
            pieces.append(MASK_CHAR * (stop - pos))
            if quote < 0:
                break
            pieces.append(MASK_CHAR)
            pos = quote + 1
            quoted = False
            continue
        semicolon = line.find(";", pos)
        if semicolon >= 0 and (quote < 0 or semicolon < quote):
            pieces.append(line[pos:semicolon])
            break
        if quote < 0:
            pieces.append(line[pos:])
            break
        pieces.append(line[pos:quote])
        pieces.append(MASK_CHAR)
        pos = quote + 1
        quoted = True
    return "".join(pieces)


def follows_keyword(code, index):
    """True when the keyword ending just before index may stand as a command."""
    return index >= len(code) or code[index] in KEYWORD_FOLLOW


def scan_to_space(code, index):
    """Position of the first space outside parentheses at or after index, or len(code)."""
    depth = 0
    while index < len(code):
        char = code[index]
        if char == "(":
            depth += 1
        elif char == ")":
            if depth > 0:
                depth -= 1
        elif char == " " and depth == 0:
            return index
        index += 1
    return len(code)


def split_top_level(text):
    """Split an argument list on the commas that sit outside parentheses."""
    parts = []
    depth = 0
    start = 0
    for pos, char in enumerate(text):
        if char == "(":
            depth += 1
        elif char == ")":
            if depth > 0:
                depth -= 1
        elif char == "," and depth == 0:
            parts.append(text[start:pos])
            start = pos + 1
    parts.append(text[start:])
    return parts


def take_name(code, index):
    """Return the routine-name run that starts at index and the index just past it."""
    start = index
    while index < len(code) and code[index] in ROUTINE_NAME_CHARS:
        index += 1
    return code[start:index], index


def functions_in_statement(code):
    """Return the FUNCTION edges of every $$ reference in one masked source line."""
    found = []
    position = code.find("$$")
    while position >= 0:
        tag, cursor = take_name(code, position + 2)
        if cursor < len(code) and code[cursor] == "^":
            routine, cursor = take_name(code, cursor + 1)
            if routine:
                found.append(("FUNCTION", tag, routine))
        position = code.find("$$", cursor)
    return found


def cut_postconditional(element):
    """Return the part of a call element that precedes its ':' postconditional.

    M writes the condition after the target, as in G W2^PRCSP1B:'$D(PRC("SITE")), so the
    element has to lose it before the reference itself can be read.
    """
    depth = 0
    for pos, char in enumerate(element):
        if char == "(":
            depth += 1
        elif char == ")":
            if depth > 0:
                depth -= 1
        elif char == ":" and depth == 0:
            return element[:pos]
    return element


def edges_from_line(code):
    """Return [(statement_kind, target_tag, target_routine)] for one masked source line.

    D/DO/G/GOTO count only where they stand as a command, and each of their argument elements
    must be [+][tag]^routine with an optional parenthesised argument list: an indirection, an
    internal tag or a masked global yields no edge. $$ references are found anywhere in the
    statement.
    """
    found = []
    length = len(code)
    index = 0
    while index < length:
        char = code[index]
        if char in "DG" and (index == 0 or code[index - 1] in " .)"):
            kind = None
            after = index
            if code.startswith("DO", index) and follows_keyword(code, index + 2):
                kind, after = "DO", index + 2
            elif code.startswith("GOTO", index) and follows_keyword(code, index + 4):
                kind, after = "GOTO", index + 4
            elif char == "D" and follows_keyword(code, index + 1):
                kind, after = "DO", index + 1
            elif char == "G" and follows_keyword(code, index + 1):
                kind, after = "GOTO", index + 1
            if kind is not None:
                cursor = after
                if cursor < length and code[cursor] == ":":
                    cursor = scan_to_space(code, cursor + 1)
                spaces = 0
                while cursor < length and code[cursor] == " ":
                    cursor += 1
                    spaces += 1
                if spaces > 1:
                    # Two spaces separate an empty argument list from the next command:
                    # "I cond D  D EN^X" is a DO with no argument followed by a DO of EN^X.
                    index = cursor
                    continue
                stop = scan_to_space(code, cursor)
                elements = split_top_level(code[cursor:stop])
                references = []
                for element in elements:
                    match = CALL_ELEMENT.match(cut_postconditional(element).strip())
                    if match:
                        references.append((kind, match.group(1), match.group(2)))
                head = elements[0].strip() if elements else ""
                if not references and head in COMMAND_KEYWORDS:
                    # The occurrence was not this keyword standing as a command -- "K DO D
                    # FILE^DICN" KILLs a variable named DO, and the DO of FILE^DICN follows it.
                    # Rescan from the next character instead of swallowing the real call as
                    # this keyword's argument list.
                    index += 1
                    continue
                found.extend(references)
                index = stop
                continue
        index += 1
    found.extend(functions_in_statement(code))
    return found


def strip_strings(line):
    """Return one source line with quoted data dropped and a trailing comment cut.

    The edge table's rule deletes rather than masks, so a character inside a string survives
    nowhere and a ';' inside a string is data rather than the start of a comment.
    """
    pieces = []
    quoted = False
    pos = 0
    length = len(line)
    while pos < length:
        char = line[pos]
        if quoted:
            if char == '"':
                if pos + 1 < length and line[pos + 1] == '"':
                    pos += 2
                    continue
                quoted = False
            pos += 1
            continue
        if char == '"':
            quoted = True
            pos += 1
            continue
        if char == ";":
            break
        pieces.append(char)
        pos += 1
    return "".join(pieces)


def reference_edges(code):
    """Return [(tag, routine)] for the routine references one cleaned line states.

    A routine name followed by '(' or ',' is a global reference and yields nothing; the $$
    form keeps its argument list, which is why only the DO/GOTO form carries that filter.
    """
    found = []
    for match in REFERENCE_FUNCTION.finditer(code):
        found.append((match.group(1) or "", match.group(2)))
    for match in REFERENCE_COMMAND.finditer(code):
        for argument in split_top_level(code[match.end():]):
            element = REFERENCE_ELEMENT.match(argument)
            if element is None:
                continue
            if argument[element.end():][:1] in ("(", ","):
                continue
            found.append((element.group(1) or "", element.group(2)))
    return found


def unquote(zwr_value):
    """Decode a ZWR string literal, including its doubled-quote escape."""
    return zwr_value[1:-1].replace('""', '"')


def piece(value, number):
    """Return the 1-based ^-delimited piece of a value, or "" when the value is shorter."""
    parts = value.split("^")
    if len(parts) < number:
        return ""
    return parts[number - 1]


def entry_point_reference(source):
    """Resolve one OPTION entry value to (entry point, routine), or ("", "") when it names none.

    A bare routine name is its own entry point and a whole TAG^ROUTINE value keeps both halves,
    which is how options.csv names an entry point too. Anything else -- an entry action such as
    S PRCHDELV=1 or D VENEDITS^PRCHUTL -- leaves the routine in the last caret reference of the
    value, and that routine is the entry point as well, because no tag of a longer line of M can
    be attributed to the option. A value carrying a parenthesised argument list keeps only the
    routine name. A value naming no routine resolves to nothing rather than to a guess.
    """
    text = source.strip()
    if not text:
        return "", ""
    if ENTRY_BARE_ROUTINE.match(text):
        return text, text
    if ENTRY_TAG_ROUTINE.match(text):
        return text, text.split("^", 1)[1]
    references = ENTRY_ROUTINE_REFERENCE.findall(text)
    if references:
        return references[-1], references[-1]
    return "", ""


def read_option_population(root):
    """Return [(ien, name, type, entry_point, root_routine)] in ascending option IEN order.

    An IFCAP option is a ^DIC(19,<ien>,0) record whose first piece begins with PRC, the prefix
    Packages.csv registers for the package. Its entry value is the ^DIC(19,<ien>,25) value, or,
    when field 25 is empty, the entry action in ^DIC(19,<ien>,20); both resolve the same way, so
    this function's entry points are exactly the non-empty entry_point values of options.csv, and
    the routine it returns is that file's entry_routine. An option naming no routine is left out
    rather than given a placeholder row. No measurement here uses an option name, so bytes that
    are not UTF-8 are decoded with errors="replace".
    """
    options = {}
    entry_nodes = {}
    entry_actions = {}
    try:
        with open(os.path.join(root, OPTION_ZWR), encoding="utf-8", errors="replace") as handle:
            for line in handle:
                text = line.rstrip("\r\n")
                match = OPTION_ZERO.match(text)
                if match:
                    options[match.group(1)] = unquote(match.group(2))
                    continue
                match = OPTION_ENTRY.match(text)
                if match:
                    entry_nodes[match.group(1)] = unquote(match.group(2))
                    continue
                match = OPTION_ENTRY_ACTION.match(text)
                if match:
                    entry_actions[match.group(1)] = unquote(match.group(2))
    except OSError as error:
        fail("cannot read %s: %s" % (OPTION_ZWR, error.strerror or error))
    population = []
    for ien, zero_node in options.items():
        name = piece(zero_node, 1)
        if not name.startswith(IFCAP_PREFIX):
            continue
        entry_point, routine = entry_point_reference(
            entry_nodes.get(ien, "") or entry_actions.get(ien, "")
        )
        if not routine:
            continue
        population.append((int(ien), name, piece(zero_node, 4), entry_point, routine))
    population.sort()
    return population


def walk_error(exc):
    """Fail closed on a routine directory the walk cannot read.

    os.walk reports a directory it could not list by calling this and then carrying on, so
    without it an unreadable directory would leave the census short and the run would publish a
    smaller call-edges.csv and closures.csv as though it had measured the whole tree.
    """
    fail("unreadable routine directory %s: %s"
         % (exc.filename or ROUTINES_ROOT, exc.strerror or exc))


def require_regular_routine_file(root, path):
    """Refuse a candidate no later read may open, before the routine index holds it.

    A FIFO named like a routine would block the open forever and a symlink to a device file
    would grow until memory ran out, so neither is opened: both are refused here. Checking once,
    at index construction, bounds every later read, because each path the index carries is then
    a regular file of at most ROUTINE_BYTE_LIMIT bytes. The path is named relative to root, as
    every other failure line names the input at fault.
    """
    try:
        status = os.stat(path)
    except OSError as error:
        fail("cannot read %s: %s" % (os.path.relpath(path, root), error.strerror or error))
    relative = os.path.relpath(path, root)
    if not stat.S_ISREG(status.st_mode):
        fail("not a regular file: %s" % relative)
    if status.st_size > ROUTINE_BYTE_LIMIT:
        fail("%s is %d bytes, over the %d-byte routine file limit"
             % (relative, status.st_size, ROUTINE_BYTE_LIMIT))


def build_routine_index(root):
    """Return ({routine: (package, path)}, [duplicate names]) over Packages/*/Routines/*.m.

    Every candidate passes require_regular_routine_file before it enters the index, and an
    unreadable directory stops the walk through walk_error, so the index is either the whole
    export or the run has already failed with one line naming what it could not read.
    """
    index = {}
    duplicates = set()
    for dirpath, dirnames, filenames in os.walk(
        os.path.join(root, ROUTINES_ROOT), onerror=walk_error
    ):
        dirnames.sort()
        if os.path.basename(dirpath) != "Routines":
            continue
        package = os.path.basename(os.path.dirname(dirpath))
        for filename in sorted(filenames):
            if not filename.endswith(".m"):
                continue
            require_regular_routine_file(root, os.path.join(dirpath, filename))
            name = filename[:-2]
            if name in index:
                duplicates.add(name)
                continue
            index[name] = (package, os.path.join(dirpath, filename))
    return index, sorted(duplicates)


def declared_routine_name(path):
    """Return the routine name a file declares on its first line, or "" when it cannot be read."""
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            first = handle.readline()
    except OSError:
        return ""
    return first.split(" ")[0].split(";")[0].strip()


def resolve_target(target, index, declared):
    """Return the package of a routine target for the closure, or "" when none declares it.

    A target is resolved by its own name. VistA exports a percent routine under a file name with
    the '%' dropped -- Packages/Kernel/Routines/ZIS.m holds %ZIS -- so a target beginning with
    '%' also resolves through that file, and only when the file's own first line declares the
    percent name. Nothing is resolved on the strength of a similar-looking file name, and a
    target the export does not carry stays unresolved rather than being invented. This is the
    closure's resolution rather than the call-edges.csv join, which matches file names alone.
    """
    entry = index.get(target)
    if entry is not None:
        return entry[0]
    if not target.startswith("%"):
        return ""
    entry = index.get(target[1:])
    if entry is None:
        return ""
    package, path = entry
    if path not in declared:
        declared[path] = declared_routine_name(path)
    return package if declared[path] == target else ""




def collect_reference_edges(root, index):
    """Yield the call-edges.csv rows for every routine the export carries, in table order.

    One row per distinct (caller, label, callee) pair, carrying the first line of the caller
    where the pair appears, so the table states the graph rather than every occurrence of it.
    The callee's package is joined by file name alone: a name the export carries no file for
    keeps an empty package and callee_is_routine_file=no.

    The rows are yielded rather than collected, so memory holds one routine's references instead
    of the export's 193,183 edges. Routine names are visited in sorted order and each routine's
    rows are ordered by (first line, callee, tag), which is exactly the (caller, first line,
    callee, tag) order the table is published in, so the stream is the sorted table.
    """
    for routine in sorted(index):
        package, path = index[routine]
        first_line = {}
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                for number, line in enumerate(handle, 1):
                    for tag, callee in reference_edges(strip_strings(line.rstrip("\r\n"))):
                        if (tag, callee) not in first_line:
                            first_line[(tag, callee)] = number
        except OSError as error:
            fail("cannot read %s: %s" % (os.path.relpath(path, root), error.strerror or error))
        for (tag, callee), number in sorted(
            first_line.items(), key=lambda item: (item[1], item[0][1], item[0][0])
        ):
            callee_package = index[callee][0] if callee in index else ""
            yield (
                routine,
                package,
                tag,
                callee,
                callee_package,
                "yes" if callee_package else "no",
                number,
            )


def collect_closure_graph(root, index):
    """Return (adjacency, line counts, {IFCAP routine: {(line, tag, target)}}) in one pass.

    The adjacency a closure needs reaches past the IFCAP slice, because a walk confined to it
    would report an option's own calls and nothing those calls reach, so every routine in the
    export is a node. A node is the routine a reference names, canonicalised to the file that
    declares it: a target written %ZIS is the ZIS.m node, resolved through resolve_target's
    declaration check rather than by file name alone. A target the export carries no file for
    keeps the name as written, which is what missing_routine_count reports. A file's line count
    is its number of newline bytes, which is what wc -l reports; every routine in the export
    ends with one. Occurrences are kept for the IFCAP routines only, because check_guards pins
    the line of each known reference.
    """
    adjacency = {}
    line_counts = {}
    per_routine = {}
    declared = {}
    for routine in sorted(index):
        package, path = index[routine]
        try:
            with open(path, "rb") as handle:
                data = handle.read()
        except OSError as error:
            fail("cannot read %s: %s" % (os.path.relpath(path, root), error.strerror or error))
        line_counts[routine] = data.count(b"\n")
        source = data.decode("utf-8", errors="replace").split("\n")
        if source and source[-1] == "":
            source.pop()
        targets = set()
        seen = set()
        for number, line in enumerate(source, 1):
            for _kind, tag, target in edges_from_line(mask_line(line)):
                if resolve_target(target, index, declared) and target not in index:
                    targets.add(target[1:])
                else:
                    targets.add(target)
                if package == CALLER_PACKAGE:
                    seen.add((number, tag, target))
        adjacency[routine] = sorted(targets)
        if package == CALLER_PACKAGE:
            per_routine[routine] = seen
    return adjacency, line_counts, per_routine


def closure_metrics(root_routine, adjacency, line_counts):
    """Return (routine_count, line_count, missing, max_depth, frontier) for one closure.

    The walk starts at depth 0 with the root itself and expands every node whose depth is below
    DEPTH_LIMIT, following each node's neighbours in sorted order so the frontier count is stable
    from run to run. A node with no file is visited, adds no lines and is counted as missing;
    frontier_at_limit is the number of nodes discovered exactly at the cap.
    """
    depths = {root_routine: 0}
    queue = deque([(root_routine, 0)])
    max_depth = 0
    while queue:
        node, depth = queue.popleft()
        if depth == DEPTH_LIMIT:
            continue
        for target in adjacency.get(node, ()):
            if target in depths:
                continue
            depths[target] = depth + 1
            if depth + 1 > max_depth:
                max_depth = depth + 1
            queue.append((target, depth + 1))
    line_count = sum(line_counts.get(node, 0) for node in depths)
    missing = sum(1 for node in depths if node not in line_counts)
    frontier = sum(1 for depth in depths.values() if depth == DEPTH_LIMIT)
    return len(depths), line_count, missing, max_depth, frontier


def build_closure_rows(population, adjacency, line_counts):
    """Return the closures.csv data rows, in ascending option IEN order.

    A closure depends on the option's root routine alone, so each distinct root is walked once
    and its five metrics are reused by every option that enters it: 474 roots stand behind the
    840 rows at the base commit.
    """
    rows = []
    metrics = {}
    for ien, name, option_type, entry_point, root_routine in population:
        if root_routine not in metrics:
            metrics[root_routine] = closure_metrics(root_routine, adjacency, line_counts)
        routine_count, line_count, missing, max_depth, frontier = metrics[root_routine]
        rows.append(
            (
                ien,
                name,
                option_type,
                entry_point,
                root_routine,
                "yes" if root_routine in line_counts else "no",
                DEPTH_LIMIT,
                routine_count,
                line_count,
                missing,
                max_depth,
                frontier,
            )
        )
    return rows


def check_declared(line_counts, index):
    """Assert the declared exercised closure of EN3^PRCHRPT against the tree."""
    for routine, declared_lines, citation in DECLARED_EXERCISED:
        if routine not in index:
            fail("declared exercised routine %s has no file under %s (%s)"
                 % (routine, CALLER_SUBDIR, citation))
        measured = line_counts[routine]
        if measured != declared_lines:
            fail("declared exercised closure mismatch: %s has %d lines of M, declared %d (%s)"
                 % (routine, measured, declared_lines, citation))
    total = sum(line_counts[routine] for routine, _, _ in DECLARED_EXERCISED)
    if total != DECLARED_EXERCISED_LINES:
        fail("declared exercised closure mismatch: %d routines total %d lines of M, declared %d"
             % (len(DECLARED_EXERCISED), total, DECLARED_EXERCISED_LINES))


def check_guards(per_routine):
    """Assert the extractor still finds every known direct edge in PRCHRPT.m."""
    found = per_routine.get(GUARD_ROUTINE, set())
    for number, tag, routine in GUARD_EDGES:
        if (number, tag, routine) not in found:
            fail("edge grammar regression: %s.m:%d should yield %s^%s and did not"
                 % (GUARD_ROUTINE, number, tag, routine))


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
        fail("%s/ resolves outside the input root, so the write is refused: %s"
             % ("/".join(parts), resolved))
    try:
        os.makedirs(nominal, exist_ok=True)
    except OSError as error:
        fail("cannot create %s: %s" % ("/".join(parts), error.strerror or error))
    created = os.path.realpath(nominal)
    if created != resolved_root and not created.startswith(prefix):
        fail("%s/ resolves outside the input root, so the write is refused: %s"
             % ("/".join(parts), created))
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


def write_table(data_dir, name, header, rows, pending):
    """Write one CSV's header and rows to a temporary and register the rename it needs.

    The temporary is registered in pending before the first row is written, so the caller's
    cleanup covers it however the write ends.
    """
    descriptor, temporary = open_temporary(data_dir, "." + name + ".", ".tmp")
    pending.append((temporary, os.path.join(data_dir, name)))
    with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
        # The file is created 0600 and the rename keeps that mode, so the tree's 0644 is set
        # on the descriptor before it closes.
        os.fchmod(handle.fileno(), 0o644)


def tally_edge_rows(rows, tally):
    """Yield each edge row unchanged, adding it to tally = [rows, joined, callers] as it passes.

    The rows arrive grouped by caller, so the caller count is the number of times the caller
    name changes and no set of caller names is held in memory.
    """
    caller = None
    for row in rows:
        tally[0] += 1
        if row[5] == "yes":
            tally[1] += 1
        if row[0] != caller:
            tally[2] += 1
            caller = row[0]
        yield row


def write_csvs(root, edge_rows, closure_rows):
    """Write both CSVs, replacing each output only once the whole pair is written.

    The edge table is written first, its rows read while its temporary is open, and the closure
    table second. Both temporaries are completed before either target is renamed, so a failure
    before the first rename leaves both targets as they were. A failure of the second rename
    happens after call-edges.csv was replaced, so on that path call-edges.csv holds its
    complete new content while closures.csv still holds its previous content: the pair is never
    destroyed, but it can be left half updated. No failure deletes a target or leaves a
    temporary behind -- the cleanup below removes temporaries only and never a target, and a
    temporary whose rename succeeded is already gone. The edge rows are counted as they are
    written and never held; the counts are returned as (rows, rows whose callee is a routine
    file, distinct callers).
    """
    data_dir = prepare_output_directory(root, DATA_SUBDIR.split("/"))
    tally = [0, 0, 0]
    pending = []
    try:
        write_table(data_dir, EDGES_CSV, EDGES_HEADER, tally_edge_rows(edge_rows, tally), pending)
        write_table(data_dir, CLOSURES_CSV, CLOSURES_HEADER, closure_rows, pending)
        for temporary, target in pending:
            os.replace(temporary, target)
    except OSError as error:
        fail("cannot write %s: %s" % (DATA_SUBDIR, error.strerror or error))
    finally:
        for temporary, _ in pending:
            try:
                os.unlink(temporary)
            except OSError:
                # A temporary that is already gone was renamed into place; one that cannot be
                # removed must not mask the failure being reported, and no target is touched.
                pass
    return tally[0], tally[1], tally[2]


def main(argv):
    """Measure both dimensions, or exit 2 with one stderr line naming the problem."""
    if len(argv) != 2:
        fail("usage: <repository root>")
    root = argv[1]
    if not os.path.isdir(root):
        fail("input root is not a directory: %s" % root)
    if not os.path.isdir(os.path.join(root, ROUTINES_ROOT)):
        fail("missing routine tree: %s" % ROUTINES_ROOT)
    if not os.path.isdir(os.path.join(root, CALLER_SUBDIR)):
        fail("missing IFCAP routine directory: %s" % CALLER_SUBDIR)
    if not os.path.isfile(os.path.join(root, OPTION_ZWR)):
        fail("missing option export: %s" % OPTION_ZWR)
    index, duplicates = build_routine_index(root)
    if not index:
        fail("no routine files under %s" % ROUTINES_ROOT)
    if duplicates:
        fail("routine basenames are not unique, so target resolution would be ambiguous: %s"
             % ", ".join(duplicates[:5]))
    adjacency, line_counts, per_routine = collect_closure_graph(root, index)
    population = read_option_population(root)
    if not population:
        fail("no %s-named option in %s names an entry routine" % (IFCAP_PREFIX, OPTION_ZWR))
    declared = [row for row in population if row[0] == DECLARED_OPTION_IEN]
    if not declared:
        fail("option %d, the option the source contract covers, has no measured row"
             % DECLARED_OPTION_IEN)
    if (declared[0][3], declared[0][4]) != (DECLARED_ENTRY_POINT, DECLARED_ROOT_ROUTINE):
        fail("declared entry point changed: option %d enters %s -> %s, declared %s -> %s"
             % (DECLARED_OPTION_IEN, declared[0][3], declared[0][4],
                DECLARED_ENTRY_POINT, DECLARED_ROOT_ROUTINE))
    check_declared(line_counts, index)
    check_guards(per_routine)
    closure_rows = build_closure_rows(population, adjacency, line_counts)
    edge_count, joined, caller_count = write_csvs(
        root, collect_reference_edges(root, index), closure_rows
    )
    no_root = sum(1 for row in closure_rows if row[5] == "no")
    sys.stdout.write(
        "%s: %d edges (%d with a routine file, %d without), %d callers; "
        "%s: %d options at depth %d, %d with a root the export does not carry -> %s\n"
        % (
            EDGES_CSV,
            edge_count,
            joined,
            edge_count - joined,
            caller_count,
            CLOSURES_CSV,
            len(closure_rows),
            DEPTH_LIMIT,
            no_root,
            DATA_SUBDIR,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

