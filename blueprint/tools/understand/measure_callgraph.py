#!/usr/bin/env python3
"""Measure the IFCAP call graph and the closure of every IFCAP option entry point.

Usage: measure_callgraph.py <repository-root>

Two CSVs are written under <repository-root>/blueprint/understand/data/:

  call-edges.csv  one row per D/DO, G/GOTO and $$ routine reference whose caller is a
                  routine under Packages/IFCAP/Routines/, with the target resolved against a
                  repository-wide index of routine basenames.
  closures.csv    one row per distinct IFCAP option entry point, carrying the static closure
                  computed from those edges and, for the one entry point that has a source
                  contract, the declared exercised closure.

Caller scope. Callers are the routines under Packages/IFCAP/Routines/ (1,640 at the base
commit); targets are resolved against every Packages/<package>/Routines/<name>.m in the
repository. Cross-package dependencies (IFCAP -> VA FileMan, IFCAP -> Kernel) are therefore
fully recorded, which is what the plan's dependency artifacts need, while the edge table stays
small enough to consume. Widening the caller filter to the other 174 Routines/ folders is a
change to CALLER_SUBDIR here, not a redesign. A target resolves by its own name against the
unique basenames of all 39,621 routines in the repository; a target beginning with '%' also
resolves through the file whose name drops the '%' (Packages/Kernel/Routines/ZIS.m declares
%ZIS on its first line), and only when that file declares the percent name. A target the export
does not carry -- %DT, %DTC and %RCR among them -- stays UNRESOLVED, with one row per
occurrence.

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

Grammar. Each source line is masked in one pass: a ';' outside a double-quoted string ends the
statement, and every character inside a string becomes NUL. Quoted data therefore never yields
an edge -- neither the DIC("S") screens nor ZTRTN="ZTSK^PRCHRPT". A D/DO/G/GOTO keyword counts
only at a command position, meaning index 0 or a character before it of space, '.' or ')', and
only when the character after it is a space, ':', '^', '$', '@', '%' or end of line; that
rejects the D of DIC= and the D of $D(. The argument list runs to the first space outside
parentheses and is split on top-level commas. An element is [+][tag]^routine with an optional
parenthesised argument list -- VistA passes parameters as D EN^DDIOL("text") and
D EDIT^PRC0B(.X,...) -- so an indirection such as @PRCHQ and an internal tag such as D K never
become an edge, and a routine named by a quoted global (^PRCS(410, inside "410;^PRCS(410,;")
never does either, because the quotes are masked first. An element's ':' postconditional is cut
before the reference is read, because M writes the condition after the target
(G W2^PRCSP1B:'$D(PRC("SITE"))), and a doubled space after the keyword means an empty argument
list followed by a new command (I cond D  D EN^X). $$ references are located anywhere in the
statement, so a call nested inside another command's argument list is still one FUNCTION
edge.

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
    "caller_package",
    "caller_routine",
    "caller_line",
    "statement_kind",
    "target_tag",
    "target_routine",
    "target_package",
    "resolution",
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
    for dirpath, dirnames, filenames in os.walk(os.path.join(root, "Packages")):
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
    """Return the package declaring a routine target, or "" when the tree declares none.

    A target is resolved by its own name. VistA exports a percent routine under a file name with
    the '%' dropped -- Packages/Kernel/Routines/ZIS.m holds %ZIS -- so a target beginning with
    '%' also resolves through that file, and only when the file's own first line declares the
    percent name. Nothing is resolved on the strength of a similar-looking file name, and a
    target the export does not carry stays UNRESOLVED rather than being invented.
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


def collect_edges(index, routines):
    """Return (edge rows, {routine: {(line, tag, target)}}) for every caller routine."""
    rows = []
    per_routine = {}
    declared = {}
    for routine in sorted(routines):
        shown = "%s/%s.m" % (CALLER_SUBDIR, routine)
        try:
            with open(routines[routine], encoding="utf-8", errors="replace") as handle:
                source = handle.read().split("\n")
        except OSError as error:
            fail("cannot read %s: %s" % (shown, error.strerror or error))
        if source and source[-1] == "":
            source.pop()
        seen = set()
        for number, line in enumerate(source, 1):
            for kind, tag, target in edges_from_line(mask_line(line)):
                package = resolve_target(target, index, declared)
                rows.append(
                    (
                        CALLER_PACKAGE,
                        routine,
                        number,
                        kind,
                        tag,
                        target,
                        package,
                        "RESOLVED" if package else "UNRESOLVED",
                    )
                )
                seen.add((number, tag, target))
        per_routine[routine] = seen
    rows.sort(key=lambda row: (row[1], row[2], row[3], row[5]))
    return rows, per_routine


def build_callers(edge_rows):
    """Return {caller: [(target, resolved)]} from the edge rows."""
    callers = {}
    for row in edge_rows:
        callers.setdefault(row[1], []).append((row[5], bool(row[6])))
    return callers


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
    if not os.path.isdir(os.path.join(root, CALLER_SUBDIR)):
        fail("missing IFCAP routine directory: %s" % CALLER_SUBDIR)
    if not os.path.isfile(os.path.join(root, OPTION_ZWR)):
        fail("missing option export: %s" % OPTION_ZWR)
    index, duplicates = build_routine_index(root)
    if duplicates:
        fail("routine basenames are not unique, so target resolution would be ambiguous: %s"
             % ", ".join(duplicates[:5]))
    routines = read_caller_routines(root)
    line_counts = {
        name: count_source_lines(path, "%s/%s.m" % (CALLER_SUBDIR, name))
        for name, path in routines.items()
    }
    edge_rows, per_routine = collect_edges(index, routines)
    grouped = read_entry_points(root)
    if DECLARED_ENTRY_POINT not in grouped:
        fail("declared entry point %s is not an IFCAP option entry point" % DECLARED_ENTRY_POINT)
    check_declared(line_counts, routines)
    check_guards(per_routine)
    closure_rows = build_closure_rows(grouped, build_callers(edge_rows), index, line_counts)
    write_csvs(root, edge_rows, closure_rows)
    resolved = sum(1 for row in edge_rows if row[7] == "RESOLVED")
    declared = sum(1 for row in closure_rows if row[5] == "DECLARED-EXERCISED")
    sys.stdout.write(
        "%s: %d edges (%d resolved, %d unresolved); %s: %d entry points, %d declared -> %s\n"
        % (
            EDGES_CSV,
            len(edge_rows),
            resolved,
            len(edge_rows) - resolved,
            CLOSURES_CSV,
            len(closure_rows),
            declared,
            DATA_SUBDIR,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

