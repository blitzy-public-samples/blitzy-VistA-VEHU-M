# Data artefacts: the measurement CSVs beside these scripts

`scope.csv`, `tiers.csv` and `work.csv` are the committed outputs of the three measurement scripts
in this directory: `measure_scope.py`, `measure_tiers.py` and `measure_work.py`. They are data
artefacts and not documents. They hold the measured facts the Step 3 artifacts cite — the export's
size and the eligibility figure, the tier classification and the work-package partition — and they
are meant to be imported, with a CSV reader, a loader, a database's bulk-load step or a
spreadsheet's own data-import step, rather than opened directly in a spreadsheet that evaluates
formulas. Opening one of them by double-clicking it into a spreadsheet evaluates whatever formula a
copied value happens to spell.

Each script takes the repository root as its only argument and writes only its own CSV here. The
tier classification and the work-package partition read their option population from
`blueprint/understand/data/options.csv` rather than re-parsing the export, so each dimension is
measured once; a re-run over the same tree reproduces the committed bytes.

| File | Written by | What it holds |
|---|---|---|
| `scope.csv` | `measure_scope.py` | One row per scope metric, `S-01` to `S-12` and then `E-01` and `REC-01`: the export's own size in routine files, lines of M, `Routines/` directories, registered packages and global exports; the IFCAP slice's counts and its two shares; the non-IFCAP remainders; the OPTION export's byte size; the eligibility band; and the reconciliation against the totals row of `blueprint/understand/data/packages.csv`. The `derivation` cell carries the command or the arithmetic behind the value, and `verdict` reads `MEASURED`, `DERIVED`, `INSIDE_500K_50M` or `AGREES`. |
| `tiers.csv` | `measure_tiers.py` | One `OPTION` row per type-R IFCAP option — its IEN, its name, its tier, the exercised closure's routine count and lines of M, the marker the tier rests on, the routines of the closure and a verdict — followed by the `CENSUS`, `CALIBRATION`, `TIER`, `RECONCILIATION` and `TOTAL` rows that reconcile the classification with the population and with option 1901 and the three GIP reports. |
| `work.csv` | `measure_work.py` | One `OPTION` row per type-R IFCAP option placed in its work package, one `PACKAGE` row per work package with its option, routine and line counts and its three tier counts, and one `TOTAL` row: the work-package identifier and name, the family basis that placed the option, the option IEN and name, and the quantities the effort and pricing artifacts read. |

## Why a measured cell can be read as a formula

The three files copy the text they are built from and never rewrite it. Option names and IENs reach
`tiers.csv` and `work.csv` from `blueprint/understand/data/options.csv`, which carries them
verbatim from `Packages/Kernel/Globals/19+OPTION.zwr`; routine names and their line numbers reach
`tiers.csv` in the `basis` cell as the source states them, in the form `^DIE @ PRCHNPO.m:19 (label
V)`, and again in the `evidence` list of closure routines; work-package identifiers are taken from
the routine-name families they partition, as in `WP-IFCAP-PRCH`; and `scope.csv` carries
repository paths and shell commands in its `derivation` column. The cells that hold a derived
quantity hold the measured number, not a formula, so nothing here is recomputed by a consumer.

A spreadsheet does not read those cells as text. A cell whose first character is `=`, `+`, `-` or
`@` is read as a formula, so on opening one of these files with formula evaluation on:

- `=1+1` in an option name is evaluated to `2`, and the name that was measured is no longer what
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
each script here is the sole owner of the dimension it measures: no artifact re-measures a quantity
another owns, so a re-run of one script corrects every document that cites it, which the `How to read
this set` section of `blueprint/plan/00-index.md` states for the whole set. A cell rewritten to
defuse a formula would no longer be the measurement it reports; it would be a second answer to a
question the script has already answered, and the byte-for-byte reproduction that proves the
measurement still holds would fail. The control therefore belongs to the consumer of the file, and
it sits here, beside the files.

## How to open them without evaluating anything

- **A CSV reader.** Every cell then arrives as the string that was measured:

  ```python
  import csv

  with open("blueprint/tools/plan/tiers.csv", newline="", encoding="utf-8") as handle:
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

The artifacts under `blueprint/plan/` summarize these files and never recompute them: a figure a
document states is quoted from a cell here, so the only thing that changes a number is a re-run of
the script that wrote it.
