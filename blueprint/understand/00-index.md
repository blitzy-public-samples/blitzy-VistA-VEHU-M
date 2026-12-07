# Step 2 — Understand your system: index

These eight artifacts describe VistA and the Rust port crate `rust/ifcap-po-inquiry` as they stand at base commit `3c2d7157`, one subject each: the inventory, the code, the architecture, the functions, the dependencies, the interfaces, the rules and the security surface. All eight are carried over rather than continued, because no earlier Understand run produced any of them — `blueprint/` does not exist at the base commit — so `STATUS.md` records the same reason for all eight, "No Understand run: written in this run". Each artifact has its own commit in `blueprint/understand/`, with each artifact's commit message recorded against its row in the `Commit` column of `STATUS.md`.

| # | Artifact | ID | What it records |
|---|---|---|---|
| 01 | [01 Application inventory](01-application-inventory.md) | P1-01 | The per-package inventory and the repository totals that every later document cites, with the component and version records for the export and the crate. |
| 02 | [02 Codebase technical documentation](02-codebase-technical-documentation.md) | P1-02 | How the code is organised: the routine layout, the IFCAP routine-name namespaces, the entry-point and tag conventions, the FileMan and Kernel call patterns, and the crate's modules. |
| 03 | [03 Current-state architecture diagrams](03-current-state-architecture-diagrams.md) | P1-03 | Three diagrams — the export in six layers, the IFCAP slice around the one ported option, and one session of that option from the menu to the exit input — with an evidence table for every node and arrow. |
| 04 | [04 Current-state functional specification](04-current-state-functional-specification.md) | P1-05 | What each registered package provides, and one entry for every IFCAP menu option of type R or type A, each marked read-only or writing with its evidence in the adjacent column. |
| 05 | [05 Component dependency maps](05-component-dependency-maps.md) | P1-06 | The routine-to-routine call graph, its package rollups, the global roots the M code reads and writes, and the call closure of every IFCAP option entry point. |
| 06 | [06 API and integration catalog](06-api-and-integration-catalog.md) | P1-08 | Every interface the export exposes or consumes — the RPC and Broker layer, HL7, the web-service registries, VistALink — and the crate's loopback bridge, each with its contract, direction, callers and implementing code. |
| 07 | [07 Business rules catalog](07-business-rules-catalog.md) | P1-04 | The business rules the IFCAP source enforces along the ported option's path, each with a `BR-<namespace>-<NNN>` identifier, the line that enforces it, the values it reads and changes, and whether the port reproduces it. |
| 08 | [08 Security and vulnerability assessment](08-security-and-vulnerability-assessment.md) | P2-04 | The census of constructs that turn data into code, the source-level findings with their severity, CWE, location and remediation, and a plain statement of what the review did not examine. |

## Supporting files

- [STATUS.md](STATUS.md) — the ledger of each artifact's state and the commit that delivered it; a later run reads it to keep every complete artifact unchanged and complete only what is missing.
- [data/](data/) — the committed measurement outputs `packages.csv`, `options.csv`, `call-edges.csv`, `closures.csv` and `notices.csv`, written once by the scripts under `blueprint/tools/understand/`, which the artifacts summarize and never recompute. Every cell of those CSVs that carries repository text is written as the repository holds it, with the derived cells carrying their measured numbers, so they are data artefacts to import rather than files to open with formula evaluation, which `blueprint/understand/data/README.md` states beside them.

## How to read this set

Every factual statement in the eight artifacts carries a tag — `VERIFIED`, `INFERRED` or `NOT VERIFIED` — in the `Tag` column of the table it sits in, or beside the sentence where no table holds it. Every citation of the form `routine.m:line` or `path:line` opens to a non-empty line of the file it names. Inventories live in the CSVs under `data/`; the artifacts summarize and link them rather than restating a figure, so one re-run of the measurement scripts corrects every document at once. The set describes the system as it is and prescribes nothing: it holds no target state, no reorganisation and no ranking of what is worth building.
