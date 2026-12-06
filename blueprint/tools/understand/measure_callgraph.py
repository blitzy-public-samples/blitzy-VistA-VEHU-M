#!/usr/bin/env python3
"""Measure the export's routine call graph and the closure of every IFCAP option entry point.

Usage: measure_callgraph.py <repository-root>

Two CSVs are written under <repository-root>/blueprint/understand/data/:

  call-edges.csv  one row per distinct routine-to-routine reference in the export: the caller
                  routine, the caller's package, the label before the caret, the callee
                  routine, the callee's package, whether the export carries a file of that
                  name, and the first line of the caller where the pair appears.
  closures.csv    one row per distinct IFCAP option entry point, carrying the static closure
                  computed from the IFCAP edges and, for the one entry point that has a source
                  contract, the declared exercised closure.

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
DECLARED_EXERCISED with one citation per routine, measured from the tree and ASSERTED, because
the tier calibration (option 1901 must classify as Tier 1) and the parity artifacts rest on
that figure. The STATIC closure is the transitive closure of every resolved IFCAP-to-IFCAP
edge reachable from the entry routine. It is a different and larger number -- a prototype over
a slightly different grammar measured 18 routines and 1,725 lines for this same entry point --
it depends on this extractor's grammar, and it is therefore reported and never asserted. A
static count of 18 beside an exercised count of 5 is not a contradiction: the static closure
follows every branch the closure reaches, the exercised closure is what the recorded cases
drive.

Entry points. An IFCAP option is a ^DIC(19,<ien>,0) record whose first piece begins with PRC,
the prefix Packages.csv registers for the package; piece 5 is field 3.6 CREATOR, a pointer to
file 200, and piece 12 is field 12 PACKAGE, empty on OPTION 1901 itself, so neither can stand in
for the prefix. An option's entry point is the ^DIC(19,<ien>,25) value, or the ^DIC(19,<ien>,20)
entry action when field 25 is empty, resolved exactly as options.csv resolves it: a value
carrying a caret splits into tag and routine at the first caret, a value with no caret names the
routine itself, and a longer line of M takes the routine its last caret reference names. At the
base commit the 1,035 PRC options carry 670 distinct entry points, 584 derived from field 25 and
86 from field 20, of which 272 have no caret. Three values carry a parenthesised argument list
(EN^SCMCCV6(0,0), MAIN^SCMCHL(1), PRNTONLY^GMRCIR(120)); they are kept verbatim, so they resolve
to no file and say so, rather than being trimmed into a routine name the export does not state in
that column. A caretless value naming no existing routine is reported as "entry point without a
routine name"; five do, and they are the same five routines options.csv names without a file
under Packages/ (PRC, PRCMDOC, PRCMRD, PRCMTR and RC).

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

Closure grammar. The closure pass reads the IFCAP lines with the wider grammar a closure needs:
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
so two runs are byte-identical. Every precondition failure exits non-zero with exactly one line
on stderr and writes no CSV.

Standard library only. Writes nothing outside blueprint/understand/data/ and reads Packages/
read-only.
"""

import csv
import os
import re
import string
import sys
import tempfile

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
    "entry_point",
    "entry_tag",
    "entry_routine",
    "option_iens",
    "option_count",
    "basis",
    "exercised_routine_count",
    "exercised_line_count",
    "exercised_routines",
    "static_routine_count",
    "static_line_count",
    "static_routines",
    "unresolved_targets",
    "detail",
)

# The one entry point whose exercised closure the source contract states, with the citation for
# each routine's place in that closure. Asserted: a mismatch means the tree is not the tree the
# parity artifacts describe, and no CSV is written.
DECLARED_ENTRY_POINT = "EN3^PRCHRPT"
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
    """Report exactly one line on stderr and exit non-zero, having written no output."""
    sys.stderr.write(message + "\n")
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


def entry_point_name(source):
    """Resolve one OPTION action value to the entry point its closure is computed from.

    A bare routine name is its own entry point and a whole TAG^ROUTINE value keeps both halves.
    Anything else -- an entry action such as S PRCHDELV=1 or D VENEDITS^PRCHUTL -- names its
    routine after a caret, and the last such reference is the one the session ends in. A value
    naming no routine resolves to nothing rather than to a guess.
    """
    if not source:
        return ""
    if ENTRY_BARE_ROUTINE.match(source) or ENTRY_TAG_ROUTINE.match(source):
        return source
    references = ENTRY_ROUTINE_REFERENCE.findall(source)
    if references:
        return references[-1]
    return ""


def read_entry_points(root):
    """Return {entry_point: [IEN, ...]} for every IFCAP option carrying an entry point.

    An IFCAP option is a ^DIC(19,<ien>,0) record whose first piece begins with PRC, the prefix
    Packages.csv registers for the package. Its entry point is the ^DIC(19,<ien>,25) value, or,
    when field 25 is empty, the entry action in ^DIC(19,<ien>,20); both are resolved the same
    way, so this function's entry points are exactly the non-empty entry_point values of
    options.csv. The export holds bytes that are not UTF-8 and no measurement here uses an
    option name, so it is decoded with errors="replace".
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
    grouped = {}
    for ien, zero_node in options.items():
        if not piece(zero_node, 1).startswith(IFCAP_PREFIX):
            continue
        entry_point = entry_point_name(entry_nodes.get(ien, "") or entry_actions.get(ien, ""))
        if not entry_point:
            continue
        grouped.setdefault(entry_point, []).append(int(ien))
    for iens in grouped.values():
        iens.sort()
    return grouped


def build_routine_index(root):
    """Return ({routine: (package, path)}, [duplicate names]) over Packages/*/Routines/*.m."""
    index = {}
    duplicates = set()
    for dirpath, dirnames, filenames in os.walk(os.path.join(root, ROUTINES_ROOT)):
        dirnames.sort()
        if os.path.basename(dirpath) != "Routines":
            continue
        package = os.path.basename(os.path.dirname(dirpath))
        for filename in sorted(filenames):
            if not filename.endswith(".m"):
                continue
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


def count_source_lines(path, shown):
    """Number of logical lines in a routine: newline count plus a final unterminated line."""
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except OSError as error:
        fail("cannot read %s: %s" % (shown, error.strerror or error))
    if not data:
        return 0
    lines = data.count(b"\n")
    if not data.endswith(b"\n"):
        lines += 1
    return lines


def read_caller_routines(root):
    """Return {routine: path} for every routine under the caller directory."""
    caller_dir = os.path.join(root, CALLER_SUBDIR)
    try:
        names = sorted(os.listdir(caller_dir))
    except OSError as error:
        fail("cannot list %s: %s" % (CALLER_SUBDIR, error.strerror or error))
    routines = {}
    for name in names:
        path = os.path.join(caller_dir, name)
        if name.endswith(".m") and os.path.isfile(path):
            routines[name[:-2]] = path
    return routines


def collect_reference_edges(root, index):
    """Return the call-edges.csv rows for every routine the export carries.

    One row per distinct (caller, label, callee) pair, carrying the first line of the caller
    where the pair appears, so the table states the graph rather than every occurrence of it.
    The callee's package is joined by file name alone: a name the export carries no file for
    keeps an empty package and callee_is_routine_file=no.
    """
    rows = []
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
        for (tag, callee), number in first_line.items():
            callee_package = index[callee][0] if callee in index else ""
            rows.append(
                (
                    routine,
                    package,
                    tag,
                    callee,
                    callee_package,
                    "yes" if callee_package else "no",
                    number,
                )
            )
    rows.sort(key=lambda row: (row[0], row[6], row[3], row[2]))
    return rows


def collect_closure_edges(root, routines, index):
    """Return ({routine: [(target, resolved)]}, {routine: {(line, tag, target)}}) for IFCAP.

    Every occurrence is kept, because check_guards pins the line of each known reference and the
    static closure needs reachability rather than one row per pair. Targets resolve through
    resolve_target, which is the closure's own resolution and not the edge table's file-name
    join.
    """
    callers = {}
    per_routine = {}
    declared = {}
    for routine in sorted(routines):
        path = routines[routine]
        try:
            with open(path, encoding="utf-8", errors="replace") as handle:
                source = handle.read().split("\n")
        except OSError as error:
            fail("cannot read %s: %s" % (os.path.relpath(path, root), error.strerror or error))
        if source and source[-1] == "":
            source.pop()
        seen = set()
        targets = callers.setdefault(routine, [])
        for number, line in enumerate(source, 1):
            for _kind, tag, target in edges_from_line(mask_line(line)):
                targets.append((target, bool(resolve_target(target, index, declared))))
                seen.add((number, tag, target))
        per_routine[routine] = seen
    return callers, per_routine


def static_closure(entry, callers, ifcap_routines):
    """Return (routines reached, unresolved targets) for an entry routine inside the slice.

    Only targets that resolve inside the IFCAP slice are traversed: an out-of-slice target is
    recorded on its edge and never dragged into the closure.
    """
    reached = {entry}
    unresolved = set()
    queue = [entry]
    while queue:
        current = queue.pop()
        for target, resolved in callers.get(current, ()):
            if not resolved:
                unresolved.add(target)
            elif target in ifcap_routines and target not in reached:
                reached.add(target)
                queue.append(target)
    return reached, unresolved


def build_closure_rows(grouped, callers, index, line_counts):
    """Return the closures.csv data rows, sorted by entry point."""
    ifcap_routines = {name for name, (package, _) in index.items() if package == CALLER_PACKAGE}
    declared_routines = sorted(routine for routine, _, _ in DECLARED_EXERCISED)
    rows = []
    for entry_point in sorted(grouped):
        iens = grouped[entry_point]
        has_caret = "^" in entry_point
        if has_caret:
            entry_tag, entry_routine = entry_point.split("^", 1)
        else:
            entry_tag, entry_routine = "", entry_point
        entry_tag = entry_tag.strip()
        entry_routine = entry_routine.strip()
        static_routines = []
        static_lines = ""
        unresolved = set()
        detail = ""
        if not entry_routine:
            detail = "entry point without a routine name"
        elif entry_routine in ifcap_routines:
            reached, unresolved = static_closure(entry_routine, callers, ifcap_routines)
            static_routines = sorted(reached)
            static_lines = str(sum(line_counts[name] for name in static_routines))
        elif not has_caret and entry_routine not in index:
            detail = "entry point without a routine name"
        else:
            detail = "entry routine outside the IFCAP slice; no closure computed"
        if entry_point == DECLARED_ENTRY_POINT:
            basis = "DECLARED-EXERCISED"
            exercised_count = str(len(declared_routines))
            exercised_lines = str(sum(line_counts[name] for name in declared_routines))
            exercised_names = ";".join(declared_routines)
            detail = "declared exercised closure, asserted"
        else:
            basis = "STATIC"
            exercised_count = ""
            exercised_lines = ""
            exercised_names = ""
        rows.append(
            (
                entry_point,
                entry_tag,
                entry_routine,
                ";".join(str(ien) for ien in iens),
                str(len(iens)),
                basis,
                exercised_count,
                exercised_lines,
                exercised_names,
                str(len(static_routines)) if static_routines else "",
                static_lines,
                ";".join(static_routines),
                ";".join(sorted(unresolved)),
                detail,
            )
        )
    return rows


def check_declared(line_counts, routines):
    """Assert the declared exercised closure of EN3^PRCHRPT against the tree."""
    for routine, declared_lines, citation in DECLARED_EXERCISED:
        if routine not in routines:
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


def write_csvs(root, edge_rows, closure_rows):
    """Write both CSVs, replacing each output only once the whole pair is written."""
    data_dir = os.path.join(root, DATA_SUBDIR)
    try:
        os.makedirs(data_dir, exist_ok=True)
    except OSError as error:
        fail("cannot create %s: %s" % (DATA_SUBDIR, error.strerror or error))
    pending = []
    try:
        for name, header, rows in (
            (EDGES_CSV, EDGES_HEADER, edge_rows),
            (CLOSURES_CSV, CLOSURES_HEADER, closure_rows),
        ):
            handle = tempfile.NamedTemporaryFile(
                "w",
                encoding="utf-8",
                newline="",
                dir=data_dir,
                prefix="." + name + ".",
                suffix=".tmp",
                delete=False,
            )
            pending.append((handle.name, os.path.join(data_dir, name)))
            with handle:
                writer = csv.writer(handle, lineterminator="\n")
                writer.writerow(header)
                writer.writerows(rows)
        for temporary, target in pending:
            os.replace(temporary, target)
    except OSError as error:
        for temporary, target in pending:
            if not os.path.exists(temporary) and os.path.exists(target):
                os.unlink(target)
        fail("cannot write %s: %s" % (DATA_SUBDIR, error.strerror or error))
    finally:
        for temporary, _ in pending:
            if os.path.exists(temporary):
                os.unlink(temporary)


def main(argv):
    """Measure both dimensions, or exit non-zero with one stderr line naming the problem."""
    if len(argv) != 2:
        fail("usage: measure_callgraph.py <repository-root>")
    root = argv[1]
    if not os.path.isdir(root):
        fail("repository root is not a directory: %s" % root)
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
    routines = read_caller_routines(root)
    line_counts = {
        name: count_source_lines(path, "%s/%s.m" % (CALLER_SUBDIR, name))
        for name, path in routines.items()
    }
    grouped = read_entry_points(root)
    if DECLARED_ENTRY_POINT not in grouped:
        fail("declared entry point %s is not an IFCAP option entry point" % DECLARED_ENTRY_POINT)
    check_declared(line_counts, routines)
    callers, per_routine = collect_closure_edges(root, routines, index)
    check_guards(per_routine)
    closure_rows = build_closure_rows(grouped, callers, index, line_counts)
    edge_rows = collect_reference_edges(root, index)
    write_csvs(root, edge_rows, closure_rows)
    joined = sum(1 for row in edge_rows if row[5] == "yes")
    declared = sum(1 for row in closure_rows if row[5] == "DECLARED-EXERCISED")
    sys.stdout.write(
        "%s: %d edges (%d with a routine file, %d without), %d callers; "
        "%s: %d entry points, %d declared -> %s\n"
        % (
            EDGES_CSV,
            len(edge_rows),
            joined,
            len(edge_rows) - joined,
            len({row[0] for row in edge_rows}),
            CLOSURES_CSV,
            len(closure_rows),
            declared,
            DATA_SUBDIR,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

