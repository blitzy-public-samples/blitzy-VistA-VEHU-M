# Data artefacts: the checker's report in this directory

This directory holds the five Understand scripts — the four measurement scripts
`measure_inventory.py`, `measure_options.py`, `measure_callgraph.py` and `measure_notices.py`, and
the single document checker `check_docs.py` — and the one CSV they leave here,
`check_docs-report.csv`, which the checker writes. That report is a data artefact and not a
document. It records the checker's verdict on every graded Blueprint document, and it is meant to be
imported, with a CSV reader, a loader, a database's bulk-load step or a spreadsheet's own
data-import step, rather than opened directly in a spreadsheet that evaluates formulas. Opening it
by double-clicking it into a spreadsheet evaluates whatever formula a quoted value happens to spell.

The checker takes the repository root as its only argument, reads the tree read-only, and writes
this report and nothing else; a re-run over the same tree reproduces the committed bytes.

| File | Written by | What it holds |
|---|---|---|
| `check_docs-report.csv` | `check_docs.py` | One row per graded item of checks 1 to 7 — names, opening block, citation liveness, tag vocabulary, the artifact-01 recount, option and closure coverage, and unbacked numbers — carrying the check number, the graded document's repository path, the line it concerns where one applies, the result `PASS`, `FAIL` or `SKIP`, and a short `detail` beside it; then one `SUMMARY` row per check stating how many items it examined and its `PASS`, `FAIL` and `SKIP` counts. |

## Why a cell of the report can be read as a formula

The report quotes the documents it grades. The checker flattens each `detail` to one line, redacts a
credential-like value and truncates it to its length limit, but otherwise keeps the characters it
quotes as the graded document writes them, so the column carries that document's own text: a matched
heading, the alias that matched, the offending token, the metric with both values, the exemption
applied. Every one of those is drawn from a Blueprint document, and a Blueprint document quotes the
repository. The `path` column carries repository-relative paths for the same reason; a value that
begins with `=`, `+`, `-` or `@` reaches the report exactly as the document writes it.

A spreadsheet reads a cell whose first character is one of those four as a formula rather than as
text, so on opening the report with formula evaluation on:

- `=1+1` in a quoted token is evaluated to `2`, and the token that was quoted is no longer what the
  cell shows;
- `@SUM(2+2)` is read as a function call and evaluated;
- a leading `-` is read as a number or as the start of an operator rather than as the text it is;
- a crafted value can go further: a permissive client can be made to fetch a remote resource, or
  to run a command, as the file opens.

That is CSV formula injection, CWE-1236. None of the nine committed measurement CSVs holds such a
cell today — a scan of each with Python's `csv` reader finds no cell whose first character is one
of the four — but the hazard is realised by a value in a graded document, now or later, and not by
anything this delivery writes.

## Why the checker does not neutralise those cells

The committed report must reproduce byte for byte from the tree: `blueprint/plan/STATUS.md` records,
in its `SC-14` row, that the report is committed in the state the tree reproduces and that a second
run reproduces the committed copy byte for byte. The report is the record of what the checker found,
and a quoted token rewritten to defuse a formula would no longer be the token it found. The control
therefore belongs to the consumer of the file, and it sits here, beside the file.

## How to open it without evaluating anything

- **A CSV reader.** Every cell then arrives as the string that was recorded:

  ```python
  import csv

  REPORT = "blueprint/tools/understand/check_docs-report.csv"
  with open(REPORT, newline="", encoding="utf-8") as handle:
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

The artifacts under `blueprint/understand/` and `blueprint/plan/` cite this report for their
checker results and never recompute it: a count a document states is quoted from a `SUMMARY` row
here, so the only thing that changes a verdict is a re-run of the checker.
