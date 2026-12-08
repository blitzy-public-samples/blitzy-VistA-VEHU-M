# Data artefacts: the measurement CSVs in this directory

`packages.csv`, `options.csv`, `call-edges.csv`, `closures.csv` and `notices.csv` are the committed
outputs of the four measurement scripts under `blueprint/tools/understand/`. They are data
artefacts and not documents. They hold the measured facts the eight Understand artifacts
summarize, and they are meant to be imported — with a CSV reader, a loader, a database's
bulk-load step or a spreadsheet's own data-import step — rather than opened directly in a
spreadsheet that evaluates formulas. Opening one of them by double-clicking it into a
spreadsheet evaluates whatever formula a measured cell happens to spell.

Each script takes the repository root as its only argument, writes its own CSV here, and leaves
`Packages/` untouched; a re-run over the same tree reproduces the committed bytes.

| File | Written by | What it holds |
|---|---|---|
| `packages.csv` | `measure_inventory.py` | One `PACKAGE` row per package the registry lists or the tree carries, one `DISCREPANCY` row per disagreement between `Packages.csv` and `Packages/`, and one `TOTAL` row per repository total: each package's registered name, directory, prefixes, file numbers and globals as the registry states them, beside the routine count and lines of M measured under `Packages/`. |
| `options.csv` | `measure_options.py` | One row per IFCAP option of `Packages/Kernel/Globals/19+OPTION.zwr`: IEN, name, menu text, type, entry action, action, the resolved entry point with its routine and tag, and the creator and package pointers. |
| `call-edges.csv` | `measure_callgraph.py` | One row per distinct routine-to-routine reference in the export: caller routine and caller package, the label before the caret, callee routine and callee package, whether the export carries a file of that name, and the first line of the caller where the pair appears. |
| `closures.csv` | `measure_callgraph.py` | One row per IFCAP option that resolves an entry routine: option IEN, name and type, the entry point and root routine, whether that root exists, the depth limit, the closure's routine and line counts, the count of routines the export does not carry, the deepest level reached and the frontier the depth cap left. |
| `notices.csv` | `measure_notices.py` | One row per measured metric of the VA directive-notice census and the hard-MUMPS construct census: the pattern or rule behind the row, the routine files and lines that match it, the scope it was measured over and its derivation. |

## Why a measured cell can be read as a formula

Every cell that carries repository data is written as it stands: no trimming, no normalisation, no
prefixing, and no leading marker that a spreadsheet would read as text. Package names and
directory names reach `packages.csv` from `Packages.csv`; option names and menu text reach
`options.csv` from `Packages/Kernel/Globals/19+OPTION.zwr`; routine names and tags reach
`call-edges.csv`, `closures.csv` and `notices.csv` from the files under `Packages/`.
`measure_options.py` states the rule in its own module comment — values are preserved verbatim,
with one level of ZWR doubled-quote unescaping and nothing else, no trimming, no normalisation and
no case folding, because a normalised cell cannot be checked against the export it came from — and
the other three scripts copy their source text the same way.

A spreadsheet reads a cell whose first character is `=`, `+`, `-` or `@` as a formula rather than
as text, so on opening one of these files with formula evaluation on:

- `=1+1` in a package name is evaluated to `2`, and the name that was measured is no longer what
  the cell shows;
- `@SUM(2+2)` is read as a function call and evaluated;
- a leading `-` is read as a number or as the start of an operator rather than as the text it is;
- a crafted value can go further: a permissive client can be made to fetch a remote resource, or
  to run a command, as the file opens.

That is CSV formula injection, CWE-1236. None of the nine committed measurement CSVs holds such a
cell today — a scan of each with Python's `csv` reader finds no cell whose first character is one
of the four — but the hazard is realised by a value in the source data, now or later, and not by
anything this delivery writes.

## Why the producers do not neutralise those cells

Each committed CSV must reproduce byte for byte from the tree. The measurement is taken once, and
each of these four scripts is the sole owner of the dimension it measures: no artifact re-measures a
quantity another owns, so a re-run of one script corrects every document that cites it, which the
`How to read this set` section of `blueprint/plan/00-index.md` states for the whole set. A cell
rewritten to defuse a formula would no longer be the measurement it reports; it would be a second
answer to a question the script has already answered, and the byte-for-byte reproduction that proves
the measurement still holds would fail. The control therefore belongs to the consumer of the file,
and it sits here, beside the files.

## How to open them without evaluating anything

- **A CSV reader.** Every cell then arrives as the string that was measured:

  ```python
  import csv

  with open("blueprint/understand/data/options.csv", newline="", encoding="utf-8") as handle:
      rows = list(csv.DictReader(handle))
  ```

  With pandas, `pandas.read_csv(path, dtype=str)` keeps every column text, so `=1+1` stays the
  four characters it is.
- **A database.** Load the file with the store's own bulk-load step — PostgreSQL's
  `COPY ... FROM ... WITH (FORMAT csv, HEADER true)`, or the equivalent of the store in use — from
  a client that never evaluates a cell's text.
- **A spreadsheet.** Use its data-import step rather than its open step (in a typical client,
  *Data → From Text/CSV*), set every column's type to text, and turn automatic type detection and
  formula conversion off for the import. Do not use *Open*, which parses each cell as a value and
  runs what looks like a formula.
- **If the file must be opened directly,** import it into a scratch sheet, prefix the affected
  column with a text marker such as `'`, and copy from that sheet. Never save the result over the
  committed CSV, whose bytes are the measurement.

The artifacts under `blueprint/understand/` summarize these files and never recompute them: a
figure a document states is quoted from a cell here, so the only thing that changes a number is a
re-run of the script that wrote it.
