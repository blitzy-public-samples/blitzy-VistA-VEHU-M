# 24 Pricing (P5-06)

Draft. Rates and terms require Blitzy commercial approval before release.

This document presents the two commercial options the plan offers — one that buys the outcome, one that buys platform usage for the remaining scope — and it presents them without a money figure in it. It is the eighth and last of the eight Outcome-proposal artifacts and the last of the seven decision-bearing ones, so a run that stops after it still leaves a customer able to compare the two options. It applies two formulas to quantities that other artifacts measure and own (CC-4): `blueprint/tools/plan/tiers.csv` classifies the options, `blueprint/tools/plan/work.csv` partitions them into work packages, `blueprint/plan/10-effort-estimation.md` (P4-04) owns the effort and usage quantities, and this artifact multiplies them by a rate neither it nor any other artifact supplies. Both rates are named and both are `UNSET` (PI-10).

## Purpose and scope

Five questions are answered, each from a quantity that already exists in the tree. What each of the two options delivers, stated in deliverables rather than money: section 1. Which inputs the plan fixes for pricing, `PI-1` to `PI-10`, and where each one's quantity comes from: section 2. What the quantities are in the formulas' own units — hours of engineering effort for the first option, lines of M and lines of Rust for the second — as a low, base and high table with every cell's derivation beside it: section 3. What the two price lines read, with the unset commercial input named on each: section 4. What this document deliberately does not do: section 5. What it cannot supply, and why: the Missing section.

Out of scope, and stated so that no reader takes this file for something larger. It sets no rate, converts no effort into money, commits to no duration of engagement, and prices neither the customer's own effort (`PI-7`) nor anything the scope excludes. It re-measures nothing: every count is quoted from a committed CSV or from the artifact that owns it, and a re-run of the three Plan measurement scripts corrects the whole document at once (CC-4). The effort quantity is `10-effort-estimation.md`'s alone and the order is `13-implementation-sequencing.md`'s; this artifact neither re-derives either nor offers a second version of it. The four exclusions and their consequences are `19-defined-scope-of-delivery.md`'s (P5-01) and are pointed at from section 5 rather than restated.

## Sources read

Every source below was read in this checkout while this document was written. The two plan CSVs and the one scope CSV were parsed with the Python `csv` module rather than by splitting a shell pipeline, because several option names carry a comma inside a quoted field.

| Source | Path | How read | What it supplied | Tag |
|---|---|---|---|---|
| The classification | `blueprint/tools/plan/tiers.csv` | read directly: the header, the `619` `OPTION` rows, the four `TIER` rows at `blueprint/tools/plan/tiers.csv:621-624`, the five `CENSUS` rows, the four `CALIBRATION` rows at `:630-633`, the three `RECONCILIATION` rows at `:634-636` and the `TOTAL` row at `:637` | every tier quantity of section 3.2, the population union of `52,594` lines, and the measured exercised closure of option `1901` at `blueprint/tools/plan/tiers.csv:630` that `PI-3` subtracts | VERIFIED |
| The partition | `blueprint/tools/plan/work.csv` | read directly: the header, the `18` `PACKAGE` rows at `blueprint/tools/plan/work.csv:621-638` and the `TOTAL` row at `:639` | the package-local line count `68,944` that section 3.3 quotes and deliberately does not price, and the `WP-IFCAP-PRCH` row at `:630` that holds both reference options (derivation: the `18` `PACKAGE` rows of that CSV summed for the line count) | VERIFIED |
| The scope measurement | `blueprint/tools/plan/scope.csv` | read directly: the twelve metric rows and the eligibility row at `blueprint/tools/plan/scope.csv:14` | every quantity of `PI-2` and `PI-4`: the `39,621` routine files, the `4,192,997` lines of M, the IFCAP slice's `1,640` routines and `118,645` lines, its `4.139` percent share, and the `95.861` percent outside it | VERIFIED |
| The effort estimate | `blueprint/plan/10-effort-estimation.md` | read directly, in full: the unit at `blueprint/plan/10-effort-estimation.md:172`, the rate ladder and contingencies at `:181-206`, the usage quantities at `:208-219`, the tier table at `:225-230`, the package table at `:242-262` and the programme figure at `:276-282` | the effort unit this document prices in, every low/base/high cell of section 3.2, the blended contingency `1.4100`, the projected `389,674` lines of Rust, and the statement that the population union and not the sums is the figure to price (derivation: the projected lines are `52,594 × 7.4091` at `blueprint/plan/10-effort-estimation.md:217`) | VERIFIED |
| The order | `blueprint/plan/13-implementation-sequencing.md` | read directly: the sequence, the parallel streams at `blueprint/plan/13-implementation-sequencing.md:189-201` and the critical path at `:221` | the timeline `PI-8` names, the five parallel streams and the one resource that limits each, and the critical path length `31,870` base hours that section 4 cites as the effort the first option's rate multiplies (derivation: artifact 10's package-row sum less the four rows the path does not carry, `160 + 11 + 59 + 84 = 314`, at `blueprint/plan/13-implementation-sequencing.md:221`) | VERIFIED |
| The durations | `blueprint/plan/14-transformation-roadmap.md` | read directly: the phase arithmetic at `blueprint/plan/14-transformation-roadmap.md:132-149` and the last finish at `:153` | the second route to the same `31,870` base hours, which is the check that the figure both artifacts carry is not a new estimate (derivation: the phase arithmetic at `blueprint/plan/14-transformation-roadmap.md:132-149`, whose `R11` row carries the same figure) | VERIFIED |
| Increment 1's size | `blueprint/plan/08-acceptance-criteria.md` | read directly: the increment's gate and its stated size at `blueprint/plan/08-acceptance-criteria.md:111` | `PI-3`'s second half: the increment delivered a gate record and no port, so it subtracts no scope beyond the closure both reference options share | VERIFIED |
| The delivery boundary | `blueprint/plan/19-defined-scope-of-delivery.md` | read directly: the four exclusions at `blueprint/plan/19-defined-scope-of-delivery.md:129-133` | the four things neither option buys, named in section 1 and excluded from every quantity here | VERIFIED |
| The ledger and the log | `blueprint/plan/STATUS.md`, `blueprint/plan/DEGRADATION-LOG.md` | read directly: the `P5-06` row at `blueprint/plan/STATUS.md:93` and the `DG-02` entry at `blueprint/plan/DEGRADATION-LOG.md:160-171` | this artifact's ledger row and the degradation entry that annotates its quantities | VERIFIED |
| The case record | `blueprint/plan/CASE.md` | read directly: the scope boundary at `blueprint/plan/CASE.md:123` and the parity reference at `:173` | the case this pricing belongs to, and the rule that a case with no recording is never a pass, which no option here prices as if it were | VERIFIED |
| The ported option | `Packages/Kernel/Globals/19+OPTION.zwr` | read directly at `Packages/Kernel/Globals/19+OPTION.zwr:14687` | option `1901` `PRCH DISPLAY PO`, type `R`, the option `PI-3` records as delivered and the calibration input | VERIFIED |
| The closed increment | `Packages/IFCAP/Routines/PRCHRPT.m` | read directly at `Packages/IFCAP/Routines/PRCHRPT.m:11` | the delivery-order screen the closed increment would have added, which is why `PI-3` subtracts one closure and not two | VERIFIED |
| The effort record | `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md` | read directly: the completion table at `blitzy/documentation/Project Guide - 98f410cb-da9c-4258-aa61-effc9de33dba.md:18-19` | the `424` total and `396` completed hours of the corpus record, one of the four records `PI-5`'s one-point calibration rests on | VERIFIED |

## How produced

The document was written once, in this run, and no quantity in it was measured here. Each was quoted from a committed CSV or from the artifact that owns it, or computed from quoted quantities with the arithmetic printed beside it.

| Step | Method | Result | Tag |
|---|---|---|---|
| The formulas taken, not invented | `PI-8` and `PI-9` of the plan read as written, each kept in the units it names | two formulas, each written once, in section 4 | VERIFIED |
| The effort quantity quoted | the programme row of `blueprint/tools/plan/tiers.csv:637` multiplied by the rate ladder and the blended contingency, all three quoted from `blueprint/plan/10-effort-estimation.md` | section 3.2's option rows, every cell naming its factors | INFERRED |
| The delivered closure subtracted | the measured exercised closure of option `1901` at `blueprint/tools/plan/tiers.csv:630` taken from the population union, and the subtraction printed | `52,022` lines remaining, derivation `52,594 − 572` | INFERRED |
| The usage quantities quoted | the population union and the projected Rust lines read from `blueprint/plan/10-effort-estimation.md:212-217`, the package-local count from `blueprint/tools/plan/work.csv:639` | section 3.3, with the reason the package-local count is not priced | VERIFIED |
| The remaining-scope arithmetic worked | `S-01` to `S-11` of `blueprint/tools/plan/scope.csv` combined and the complement printed | `PI-4`'s `4.139` percent of routine files inside IFCAP and `95.861` percent outside it | VERIFIED |
| The price lines written, not evaluated | each formula rendered as one line with its commercial input named and marked `UNSET` | section 4's two lines, and no arithmetic past them | VERIFIED |
| Money searched for and not found | text searches of this file for a currency symbol, a currency code, the words the request forbids, and a figure in the form of an amount | no currency amount, no reduction, no duration of engagement, no rate other than the two names marked `UNSET` | VERIFIED |
| Placeholder, date and secret scan | text searches of this file for the three placeholder strings SC-12 forbids, for a calendar-date pattern and for a credential value | no placeholder string, no calendar date, no credential value | VERIFIED |
| Citation liveness | every `path:line` citation in this document opened at its line and tested for content | every citation resolves to a file in the tree and to a non-empty line, which is the pass bar of `blueprint/tools/understand/check_docs.py` check 3 for this file | VERIFIED |
| Figure backing | every figure of four digits or more in this document checked against a committed CSV or carried on a row tagged `INFERRED` or `NOT VERIFIED` or beside its derivation | every figure backed or exempt, which is the pass bar of check 7 for this file | VERIFIED |

## Assumptions

- The effort unit is one hour of engineering effort, and it is `blueprint/plan/10-effort-estimation.md:172`'s own declared unit rather than a unit chosen here. Every effort figure in section 3.2 is in it, and its contingency is a percentage applied to hours and produces hours. — VERIFIED
- The figure the first option's rate multiplies is the population union and not a sum of rows, because the `18` package rows and the three tier rows each count a shared closure routine more than once: `68,944` package-local and `62,512` tier-local lines against the `52,594` that must be ported once (`blueprint/tools/plan/work.csv:639`, `blueprint/tools/plan/tiers.csv:637`). Derivation: the `18` `PACKAGE` rows of `work.csv` summed and the three tier rows of `tiers.csv` summed, each against the population union those two files also state. — VERIFIED
- The deduction `PI-3` asks for is one closure and not two. Option `10270`'s exercised walk is the same seven routines and `572` lines as option `1901`'s (`blueprint/tools/plan/tiers.csv:489` against `:630`), so the increment that delivered no port removes nothing the delivered display had not already covered. — VERIFIED
- The deduction is an upper bound of what delivering option `1901` actually removed from the remaining work, because the union counts a closure routine once and the `572` lines are that option's whole exercised walk: if any of the seven routines is also exercised by another option, the true remaining lines are higher than `52,022` by those shared lines, and how many are shared is not measured. — INFERRED
- A usage quantity is a count and not an estimate, so the low, base and high cells of its row hold the same count and say so: lines of M processed are measured and lines of Rust generated are projected from the one ported option, and spreading a range over a projection the plan cannot compute would put an invented figure where a declared one belongs. — INFERRED
- The tier contingencies of `PI-6` — Tier 1 `15`, Tier 2 `30`, Tier 3 `50` per cent, blended `1.4100` over the tiers by lines of M — are the plan's assumption and not a measurement, and the option rows of section 3.2 inherit them from `blueprint/plan/10-effort-estimation.md:197-206` rather than setting a second set. — INFERRED
- The `89` options of the unclassifiable class carry no quantity in either formula: they name no routine under `Packages/IFCAP/Routines`, so they have no closure to weight and no line of M to process (`blueprint/tools/plan/tiers.csv:624`). Neither option is priced as if that work were free; it is outside both formulas and named under Missing. — VERIFIED
- This artifact is annotated by `DG-02` in `blueprint/plan/DEGRADATION-LOG.md:160-171`: the effort it prices rests on a calibration one option deep, so every figure in section 3 inherits a range about five times wide and the run that restores a second point re-derives this table from `tiers.csv` and `work.csv`. — VERIFIED
- Neither commercial input is a value this document may supply: `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` and Blitzy's commercial team sets them (`PI-10`), so every quantity here is stated in effort and usage units and section 4's two lines are formulas rather than amounts. — VERIFIED

## Open questions

- What the two commercial inputs will be. Until `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are set, both options carry a quantity and no amount, and a reader who needs an amount reads section 4 as the form the answer will take rather than as an answer. — NOT VERIFIED
- Whether the customer's own hours are stated anywhere the plan can read them yet. `PI-7` names the activities — recording, reviews and sign-off — and states them in hours and priced nowhere; the hours themselves are `22-customer-responsibilities.md`'s (P5-04) to state, and that artifact is in the tree and enumerates the activities as its `P-01` to `P-07` rows at `blueprint/plan/22-customer-responsibilities.md:81-87` while stating no hour figure for them: `grep -niE hour blueprint/plan/22-customer-responsibilities.md` returns nothing, so this document names none of its own. — NOT VERIFIED
- Whether a second calibration point will arrive and narrow the effort range that both options inherit. `DG-02` records the absence and its restore step is the increment's build; nothing in this document narrows a range the estimate does not narrow. — NOT VERIFIED
- Whether the `89` unclassifiable options enter the build at all, which would add scope to the second option's usage and to the first option's effort without either having a line of M to weight today. It is a customer decision that `19-defined-scope-of-delivery.md` and `18-risk-register.md` (P2-10) also wait on. — NOT VERIFIED
- Whether a shared closure routine makes the `572`-line deduction over-state what delivery removed, and by how much. The measurement that would answer it — which routines more than one option's exercised walk reaches — is not one the plan holds, and `blueprint/tools/understand/data/closures.csv` is a static bound rather than an exercised walk. — NOT VERIFIED

## 1 What the two options buy, in deliverables rather than money

The two options are not two amounts for the same thing. The first buys a finished outcome; the second buys the platform usage that produces it and leaves the engineering to the customer's own team. A customer comparing them is therefore choosing who carries the estimate risk, and the table states the difference that way because no amount exists to state it with.

| Dimension | Option 1 — the outcome | Option 2 — platform usage with the customer's own engineering | Tag |
|---|---|---|---|
| What the customer receives | the ported and proven work packages of `blueprint/plan/11-work-breakdown-structure.md` (P4-01), worked in the order `blueprint/plan/13-implementation-sequencing.md` (P4-05) fixes and measured against the criteria of `blueprint/plan/08-acceptance-criteria.md` (P4-09) | platform usage across the same remaining scope — the lines of M processed and the lines of Rust generated that section 3.3 states — plus its own engineering effort, counted in hours by `PI-7` and priced by neither option | VERIFIED |
| The quantity each amount is a function of | effort in hours after the tier contingencies of `PI-6`, from section 3.2 | usage in lines of M and lines of Rust, from section 3.3 | VERIFIED |
| Who carries the estimate risk | Blitzy: the contingency sits inside the quantity the commercial rate multiplies, so an option that proves dearer than its tier allowance is carried inside the outcome | the customer: usage is charged by volume, so a scope larger than the projection is carried by whoever consumes the platform | INFERRED |
| What the customer supplies either way | the recordings, the reviews and the sign-off of `PI-7`, and the named decisions of `blueprint/plan/22-customer-responsibilities.md` (P5-04) | the same, and the engineering team that works the same scope | VERIFIED |
| What neither option buys | the four exclusions of `19-defined-scope-of-delivery.md` (P5-01): data migration, infrastructure or hosting moves, new business capability and UI redesign, and replacement of VistA functions by VA's iFAMS programme | the same four | VERIFIED |
| What the comparison is not | not a preference between two amounts, and not a choice of delivery speed: both options carry a quantity and neither carries an amount until `PI-10`'s two inputs are set | the same | VERIFIED |

One thing the table makes plain and the rest of this document depends on: neither option is cheaper or dearer than the other in this artifact, because "cheaper" is a statement about two amounts and there are no amounts here. What the plan can state is the quantity each option's amount will be a function of, and that is what sections 3 and 4 supply.

## 2 The inputs the plan fixes, `PI-1` to `PI-10`

Ten inputs, each with the value or rule the plan gives it and, where it carries a quantity, that quantity's derivation on the same row. Nothing here is chosen in this artifact: `PI-1` to `PI-4` are the plan's scope arithmetic, `PI-5` and `PI-6` are its calibration and its assumption, `PI-7` is what the customer carries, `PI-8` and `PI-9` are the two formulas, and `PI-10` is the pair of inputs no artifact may supply.

| ID | Input | Value or rule, with the derivation of any quantity it carries | Tag |
|---|---|---|---|
| `PI-1` | Unit of scope | one `OPTION` with its routine closure, weighted by lines of M and classified Tier 1, 2 or 3. The classes and their counts are `blueprint/tools/plan/tiers.csv:621-624`'s, and the clause that produces them is stated once at `blueprint/plan/10-effort-estimation.md:70` | VERIFIED |
| `PI-2` | Total scope | the whole export, measured once by `measure_scope.py` and quoted: `39,621` routine files (`S-01`), `4,192,997` lines of M (`S-02`), `175` `Routines/` directories (`S-03`), `205` registered packages (`S-04`) and `3,155` global exports (`S-05`) at `blueprint/tools/plan/scope.csv:2-6`, the whole inside the eligibility band `E-01` at `:14` | VERIFIED |
| `PI-3` | Already delivered | option `1901` `PRCH DISPLAY PO`: `455` lines over five routines as its published closure, reconciled by the measurement to a seven-routine, `572`-line exercised walk at `blueprint/tools/plan/tiers.csv:630`. Increment 1, option `10270`: a gate record and **no port**, so it subtracts scope without adding a calibration point, which `blueprint/plan/08-acceptance-criteria.md:111` states as zero routines touched and zero lines of M newly covered | VERIFIED |
| `PI-4` | Remaining scope | IFCAP is `1,640` routines (`S-06`) and `118,645` lines of M (`S-07`) at `blueprint/tools/plan/scope.csv:7-8`, which is `4.139` percent of the routine files (`S-08`, `:9`) — the portion the request calls "about 4.1%" — so `95.861` percent of routine files and `97.170` percent of lines, derivation `100 − 4.139` and `100 − 2.830`, lie outside it: `37,981` routines (`S-10`) and `4,074,352` lines (`S-11`) at `:11-12`. The "remaining 95 percent" the plan speaks of is that routine-count complement, and the line-count complement is wider | VERIFIED |
| `PI-5` | Calibration | one option deep, not two. The input is option `1901`'s effort record — `321` completed hours of `390` total, the record `blueprint/plan/10-effort-estimation.md:133` names — divided by that option's `572` measured lines, and the increment of `PI-3` contributed no second point. The depth is named as one point here and at `blueprint/plan/10-effort-estimation.md:144-154`, and never as two | VERIFIED |
| `PI-6` | Contingency, an assumption | Tier 1 `15`, Tier 2 `30`, Tier 3 `50` per cent of the base effort at the tier, and `1.4100` blended over the three tiers weighted by their lines of M, derivation `(5,839 × 1.15 + 17,910 × 1.30 + 38,763 × 1.50) ÷ 62,512`, all quoted from `blueprint/plan/10-effort-estimation.md:197-206` and set nowhere else | INFERRED |
| `PI-7` | Customer effort | recording the captures, reviewing the evidence and signing it off, counted in hours and priced nowhere. The activities are `blueprint/plan/22-customer-responsibilities.md`'s (P5-04) to enumerate, which it does as its `P-01` to `P-07` rows at `blueprint/plan/22-customer-responsibilities.md:81-87`, and the hours are its to state; that artifact is in the tree and states no hour figure for them — `grep -niE hour blueprint/plan/22-customer-responsibilities.md` returns nothing — so this document names none rather than inventing one and the row stays tagged `NOT VERIFIED` | NOT VERIFIED |
| `PI-8` | Option 1's formula | the outcome formula: each work package's base effort grossed up by its tier contingency, summed over the work packages, multiplied by the commercial rate `BLITZY_OUTCOME_RATE`. It is written symbolically once, as option 1's price line in section 4, so that no reader has two versions of one formula to reconcile. Its timeline is `blueprint/plan/13-implementation-sequencing.md`'s (P4-05), whose five parallel streams and the one resource limiting each are at `:189-201` and are stated again in section 4 | VERIFIED |
| `PI-9` | Option 2's formula | the usage formula: platform usage over the remaining scope — lines of M processed and lines of Rust generated, from `blueprint/plan/10-effort-estimation.md:212-217` — multiplied by the commercial rate `PLATFORM_UNIT_PRICE`, plus the customer's own engineering effort counted in hours and priced nowhere. Written symbolically once, as option 2's price line in section 4, and no third version of it exists | VERIFIED |
| `PI-10` | The rates | `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET`, and Blitzy's commercial team sets them. No amount, no reduction and no duration of engagement is stated anywhere in this document, because supplying one is the thing the request forbids and the thing neither rate's absence permits | VERIFIED |

Two of the ten are worth reading twice, because they are where a pricing document usually goes wrong. `PI-3`'s increment delivered no port, so it removes no second closure from the remaining scope: the only closure the work has delivered is option `1901`'s `572` lines, and section 3.2 subtracts exactly that. And `PI-5`'s calibration is one point deep, so the range in section 3 is the honest width of what one measured option supports rather than a precision the evidence does not carry.


## 3 The low, base and high table, in the formulas' own units

### 3.1 The unit each formula works in

| Quantity | Unit | Where it is used | Tag |
|---|---|---|---|
| Effort | hours of engineering effort, `blueprint/plan/10-effort-estimation.md:172`'s unit | the effort cells of section 3.2, and the quantity option 1's price line multiplies | INFERRED |
| Contingency | per cent of the base effort at a tier | section 3.2's contingency column, applied to hours and producing hours | INFERRED |
| Usage | lines of M processed, and lines of Rust generated from them | section 3.3, and the quantity option 2's price line multiplies | VERIFIED |

No currency is the unit of any figure in this document. The two commercial rate names appear only in section 4 and in `PI-10`, and each is followed by `UNSET` there.

### 3.2 Effort, in hours: one row per tier and one row per option

The three tier rows show what the contingency does inside each class; the two option rows are the quantities the first option's amount is a function of. Every cell is quoted from the artifact that owns the quantity or computed from quoted factors printed beside it, and no cell is recomputed a second time from lines of M: that derivation was made once, at `blueprint/plan/10-effort-estimation.md:225-230` and `:276-282`.

| Row | What it covers | Options | Lines of M | Contingency | Low, hours | Base, hours | High, hours | Derivation | Tag |
|---|---|---|---|---|---|---|---|---|---|
| `T1` | read-only roll-and-scroll, the class the delivered option calibrates | `55` | `5,839` | `15` per cent | `720` | `2,244` | `3,768` | `5,839 × 0.1072 × 1.15 = 720`, `5,839 × 0.3342 × 1.15 = 2,244`, `5,839 × 0.5612 × 1.15 = 3,768`; the cells are quoted from `blueprint/plan/10-effort-estimation.md:227` | INFERRED |
| `T2` | a FileMan template, a date prompt, queueing, List Manager or ScreenMan | `185` | `17,910` | `30` per cent | `2,496` | `7,781` | `13,066` | the same three rate factors with `1.30`, quoted from `blueprint/plan/10-effort-estimation.md:228` | INFERRED |
| `T3` | a write path, an RPC, an HL7 driver or a background job | `290` | `38,763` | `50` per cent | `6,233` | `19,432` | `32,631` | the same three rate factors with `1.50`, quoted from `blueprint/plan/10-effort-estimation.md:229` | INFERRED |
| `T0` | not classifiable from source: the entry point names no closure to weight | `89` | `0` | none applied | `0` | `0` | `0` | no line of M exists to multiply, so no estimate is stated and the zero is not a confident one: `blueprint/tools/plan/tiers.csv:624`, discussed at `blueprint/plan/10-effort-estimation.md:232` | NOT VERIFIED |
| Option 1, whole classified population | the population union of closure routines, which is the figure `10-effort-estimation.md` designates to price | `530` | `52,594` | `1.4100` blended | `7,950` | `24,783` | `41,617` | `52,594 × 0.1072 × 1.4100 = 7,950`, `52,594 × 0.3342 × 1.4100 = 24,783`, `52,594 × 0.5612 × 1.4100 = 41,617`, quoted from `blueprint/plan/10-effort-estimation.md:280-282` | INFERRED |
| Option 1, remaining after `PI-3` | the same population less the one closure the work has delivered | `528` | `52,022` | `1.4100` blended | `7,863` | `24,514` | `41,165` | `52,022 × 0.1072 × 1.4100 = 7,863`, `52,022 × 0.3342 × 1.4100 = 24,514`, `52,022 × 0.5612 × 1.4100 = 41,165`, where `52,022 = 52,594 − 572`; the deduction is the difference between the two option rows above, `7,950 − 7,863 = 87`, `24,783 − 24,514 = 269` and `41,617 − 41,165 = 452` hours, and the delivered closure priced on its own gives `86.46` / `269.54` / `452.62` hours, derivation `572 × 0.1072 × 1.4100`, `572 × 0.3342 × 1.4100` and `572 × 0.5612 × 1.4100`, each row rounding its cells to the nearest hour | INFERRED |

**The row option 1's price line multiplies is the last one, `7,863` / `24,514` / `41,165` hours at low, base and high**, because the delivered display is not work the first option buys a second time. The whole-population row above it is stated so that a reader can see what the subtraction removed and can price the population instead by taking that row, and the two differ only by the delivered closure. Derivation: the remaining row of section 3.2, `52,022 × 0.1072 × 1.4100 = 7,863` and the same product at the other two rates.

Four statements make the table checkable rather than merely arithmetic.

- **The tier rows are read, not summed.** They count a utility once per tier, so they total `9,449` / `29,457` / `49,465` hours at `blueprint/plan/10-effort-estimation.md:230`, which over-states the population by the `9,918` lines two tiers share, derivation `62,512 − 52,594`. The package rows over-state it by more, `10,324` / `32,184` / `54,047` hours at `:262` over `68,944` lines, derivation `68,944 − 52,594 = 16,350`. Neither sum is a quantity either option carries, and the union row is the one that charges each routine once.
- **The deduction is two options and one closure.** `530` classified options carry a tier and `528` remain: option `1901` and option `10270` are both classified `T1` in the population (`blueprint/tools/plan/tiers.csv:69`, `:489`) and both exercise the same seven routines and `572` lines, so `530 − 2 = 528` options remain while the lines removed are `572` and not twice that. The soundness of subtracting a closed increment that built nothing is exactly this: it would have exercised a closure the delivered display already covers.
- **The range is wide because the calibration is one point deep.** At base the remaining effort is `46.4` hours per classified option, derivation `24,514 ÷ 528 = 46.428`, and `0.471` hours per line of M, derivation `24,514 ÷ 52,022`; the high end is `41,165` hours, a factor of `5.2` above the low, derivation `41,165 ÷ 7,863`, which is `DG-02`'s one-point calibration showing in the arithmetic rather than a precision the evidence supports.
- **Nothing in the table is an amount.** Hours are effort, the contingency is a share of effort, and the only figures a reader may multiply by a commercial input are the hours themselves — which is what section 4's first line states and does not evaluate.

### 3.3 Usage, in lines of M and lines of Rust: the option-2 row

The second option's amount is a function of volume, so its table is in lines and not in hours. The lines of M are measured; the lines of Rust cannot be measured before anything is ported and are projected from the one ported option, at `7.4091` Rust lines per line of its M closure, derivation `4,238 ÷ 572` at `blueprint/plan/10-effort-estimation.md:217`.

| Row | What it counts | Lines of M processed | Lines of Rust generated | Low / base / high | Derivation | Tag |
|---|---|---|---|---|---|---|
| Option 2, whole classified population | the population union, `blueprint/tools/plan/tiers.csv:637` | `52,594` | `389,674` | the same count in all three cells, `389,674` | `52,594 × 7.4091 = 389,674`, quoted from `blueprint/plan/10-effort-estimation.md:217` | INFERRED |
| Option 2, remaining after `PI-3` | the union less the delivered closure | `52,022` | `385,436` | the same count in all three cells, `385,436` | `52,022 × 7.4091 = 385,436`, with `52,022 = 52,594 − 572` | INFERRED |
| Not priced: tier-local lines | the three tier rows, which count a routine once per tier | `62,512` | not projected | — | `blueprint/plan/10-effort-estimation.md:213`; higher than the union by `9,918`, derivation `62,512 − 52,594` | VERIFIED |
| Not priced: package-local lines | the `18` package rows, which count a routine once per package | `68,944` | not projected | — | `blueprint/tools/plan/work.csv:639`; higher than the union by `16,350`, derivation `68,944 − 52,594` | VERIFIED |

**The row option 2's price line multiplies is the second one, `52,022` lines of M and `385,436` lines of Rust**, for the same reason section 3.2 gives: the delivered closure is not usage the customer pays for again. Derivation: the remaining row of section 3.3, `52,022 = 52,594 − 572` lines of M at `7.4091` lines of Rust each.

Three properties of a usage quantity belong beside the table, because a reader will otherwise read the empty low and high columns as missing work.

- **A count has one value and not a range.** The low, base and high cells hold the same count on purpose: lines of M are measured, and a projection replicated into three cells would suggest a spread the plan cannot compute. The uncertainty in the Rust figure is the projection's, and it is named rather than spread.
- **The projection inherits the calibration's weakness.** `7.4091` is one ported option's ratio, so the Rust volume is a projection in exactly the way the effort range is an estimate, and `DG-02` annotates both. It is the only figure in this document that describes work not yet done.
- **Neither sum in the not-priced rows is usage.** They are quoted so that a reader who reaches for `68,944` or `62,512` sees why the plan charges each routine once instead, and so that a later run that re-measures one of them knows which row it may multiply. Derivation: the `18` package rows of `work.csv` summed, and the three tier rows of `tiers.csv` summed.

### 3.4 What no cell holds

| Exclusion from every cell | Why it is excluded | Tag |
|---|---|---|
| An amount in a currency, and any figure shaped like one | neither commercial input is supplied (`PI-10`), and a cell holding an amount would be a rate invented in the wrong artifact | VERIFIED |
| A reduction of any kind on either quantity | the plan holds no such input and states none; the contingencies of `PI-6` widen effort where the evidence is thin and are not reductions | VERIFIED |
| A duration of engagement | no phase, milestone or delivery interval is priced here; the durations in hours are `blueprint/plan/14-transformation-roadmap.md`'s and `blueprint/plan/21-delivery-timeline.md`'s (P5-03), counted from start | VERIFIED |
| A percentage of an amount | the plan's percentages are shares of effort at a tier and of lines of M in the blend, and none is applied to anything priced | VERIFIED |
| The customer's own hours or the excluded scope | `PI-7` is counted and priced nowhere, and the four exclusions of `19-defined-scope-of-delivery.md` are outside both quantities | VERIFIED |

## 4 The two price lines

Each formula is written once in this document, here. `PI-8` and `PI-9` name each one and point at it rather than restating it, so a reader who multiplies has one formula and not two versions to reconcile. Neither line is evaluated: each ends where its commercial input begins, and that input is `UNSET`.

**Option 1 — the outcome.**

`Price = Σ (base effort × (1 + tier contingency)) × BLITZY_OUTCOME_RATE with BLITZY_OUTCOME_RATE UNSET`

**Option 2 — platform usage for the remaining scope.**

`Price = platform usage for the remaining scope (lines of M processed and lines of Rust generated from P4-04) × PLATFORM_UNIT_PRICE with PLATFORM_UNIT_PRICE UNSET`

| Line | The quantity it multiplies, from this document | The input that is unset | What a reader supplies to complete it | Tag |
|---|---|---|---|---|
| Option 1 | derivation: the remaining effort row of section 3.2: `7,863` / `24,514` / `41,165` hours, already after the tier contingency of `PI-6` | `BLITZY_OUTCOME_RATE` | the rate, set by Blitzy's commercial team (`PI-10`), applied to whichever of the three hours a reader selects | VERIFIED |
| Option 2 | derivation: the remaining usage row of section 3.3: `52,022` lines of M processed and `385,436` lines of Rust generated | `PLATFORM_UNIT_PRICE` | the rate, set by Blitzy's commercial team (`PI-10`), applied to the lines | VERIFIED |

**The timeline that belongs to option 1 is not in its formula.** Effort in hours is not elapsed time, and the elapsed figure needs a staffing level the plan does not fix; what the plan fixes is the order and the streams. `blueprint/plan/13-implementation-sequencing.md` (P4-05) is that timeline, and its five parallel streams, each limited by one resource rather than a list, are quoted below from `:189-201` so that a reader comparing the two options sees what the first one's hours are worked inside.

| Stream, `blueprint/plan/13-implementation-sequencing.md:189-201` | The one resource that limits it | Tag |
|---|---|---|
| The increment chain | one Rust toolchain host carrying the pinned `1.99.1` toolchain and a C linker, because every step builds and tests one crate against the same reader, harness and fixtures | VERIFIED |
| The recording stream | one customer-owned Docker host carrying `worldvista/vehu:202609`; while it is unavailable every dependent case stays `NOT COMPARED` and is never a pass | NOT VERIFIED |
| The self-contained families | the same Rust toolchain host, which is why three families that need nothing from the chain still do not overlap with it in practice | VERIFIED |
| The customer's decisions | one named customer reviewer, because the same body takes the decisions the later steps read | NOT VERIFIED |
| The measurement and documentation stream | nothing further: its scripts and their committed CSVs are already in the tree, so the sequence waits on no measurement | VERIFIED |

The critical path through that order is `10,223` / `31,870` / `53,519` hours at low, base and high (`blueprint/plan/13-implementation-sequencing.md:221`), and `blueprint/plan/14-transformation-roadmap.md:153` reaches the same last finish by adding the package rows along the prerequisite relation, which is the check that neither route is wrong. That figure and section 3.2's are not two readings of one measure and must not be subtracted from each other: the path is counted package-locally over the whole classified population, so a package row counts a shared routine once in each package that calls it, while option 1's quantity is counted on the population union and on the scope the work has not yet delivered. A reader who needs elapsed time reads `21-delivery-timeline.md` (P5-03), which states durations from start for a staffing level the plan fixes there; this document states the quantity an amount is a function of and the order the work is worked in. Derivation: the phase durations along artifact 13's critical path, summed at `blueprint/plan/13-implementation-sequencing.md:221`, and the same last finish reached at `blueprint/plan/14-transformation-roadmap.md:153` by adding the package rows along the prerequisite relation.

## 5 What this artifact does not do

| Not done here | Where it is done, or why it is not done at all | Tag |
|---|---|---|
| Sets a commercial rate | nowhere in this set: `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` and Blitzy's commercial team sets them (`PI-10`), which is why both price lines are stated and neither is evaluated | VERIFIED |
| Converts effort into an amount | nowhere: effort is hours, usage is lines, and no figure in this document is money | VERIFIED |
| Fixes a duration of engagement | nowhere: durations in hours belong to `blueprint/plan/14-transformation-roadmap.md` (P4-06) and `blueprint/plan/21-delivery-timeline.md` (P5-03), both counted from start | VERIFIED |
| Prices the customer's own effort | `PI-7` counts recording, reviews and sign-off in hours and prices none of them; the hours are `22-customer-responsibilities.md`'s (P5-04) to state | NOT VERIFIED |
| Prices any excluded scope | the four exclusions — data migration, infrastructure or hosting moves, new business capability and UI redesign, and replacement by VA's iFAMS programme — are `19-defined-scope-of-delivery.md`'s (P5-01) and appear in neither formula's quantity | VERIFIED |
| Restates the estimate, the order, the durations or the criteria | `blueprint/plan/10-effort-estimation.md` (P4-04), `blueprint/plan/13-implementation-sequencing.md` (P4-05), `blueprint/plan/14-transformation-roadmap.md` (P4-06) and `blueprint/plan/08-acceptance-criteria.md` (P4-09) own them; this document quotes and never re-derives (CC-4) | VERIFIED |
| Charges coexistence work as a second product | work that stays in M during coexistence is inside option 1's work packages and is not a separate line: a FileMan facility the crate does not have widens a Tier 2 or Tier 3 contingency rather than becoming an item to price (CC-3) | VERIFIED |
| Reproduces the plan's review table or fills its reviewer column | both belong to the plan's own review, whose rows Rule 1 fixes and whose reviewer column stays empty for the human reviewer | VERIFIED |

## Missing

- **The two commercial inputs.** `BLITZY_OUTCOME_RATE` and `PLATFORM_UNIT_PRICE` are `UNSET` (`PI-10`), so neither option carries an amount at this commit. This is the one gap that no later artifact can close: it is the customer's and Blitzy's commercial team's to fill, and until they do, section 4 is the form the answer will take rather than an answer.
- **The customer's hours.** `PI-7` counts recording, reviews and sign-off and prices none of them, and `22-customer-responsibilities.md` (P5-04) is in the tree and enumerates those activities as its `P-01` to `P-07` rows at `blueprint/plan/22-customer-responsibilities.md:81-87`, but states no hour figure for them: `grep -niE hour blueprint/plan/22-customer-responsibilities.md` returns nothing. No hour figure is invented in its place, and the row is tagged `NOT VERIFIED`.
- **A second calibration point.** The effort the first option's amount is a function of inherits a calibration one option deep: option `1901`'s record over its `572` measured lines, with the increment of `PI-3` contributing none because it built nothing. `DG-02` at `blueprint/plan/DEGRADATION-LOG.md:160-171` holds the entry, its restore step is the increment's build, and the range in section 3.2 stays about five times wide until that step lands.
- **An effort and a usage quantity for the `89` unclassifiable options.** They name no closure routine, so neither formula has a line of M to weight or to process for them, and neither option charges them. Whether they enter the build is a customer decision that `19-defined-scope-of-delivery.md` and `18-risk-register.md` (P2-10) also wait on, and the row above them in each table is tagged `NOT VERIFIED` rather than carrying a confident zero.
- **A measurement of how much of the delivered closure other options share.** The deduction of `572` lines is an upper bound: if any of option `1901`'s seven routines is also exercised by another option, the remaining lines are higher than `52,022` by those shared lines and both options' quantities with them. The exercised-closure data the plan holds is per option, so the question is stated and not answered here. Derivation: `52,022 = 52,594 − 572`, the remaining row of section 3.3.
- Nothing else. `blueprint/tools/plan/tiers.csv`, `blueprint/tools/plan/work.csv`, `blueprint/tools/plan/scope.csv` and `blueprint/plan/10-effort-estimation.md` are all present and readable, so every quantity in sections 2 and 3 derives from a measurement that exists in the tree, and no `DG-NN` entry beyond `DG-02` attaches to this artifact.

