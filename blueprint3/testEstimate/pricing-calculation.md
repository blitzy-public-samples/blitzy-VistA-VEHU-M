# Pricing calculation

Internal calculation record. It turns the effort the plan has already recorded into two prices under the commercial assumptions set out below, and it measures nothing new: every figure is quoted from the plan at a cited `file:line` or computed from those quotes, with the arithmetic printed beside it.

## Summary

Both prices rest on one basis, the plan's programme figure less the proven increment, and each is given for the low, base and high case.

| Line | Low | Base | High |
|---|---|---|---|
| Traditional hours, the programme figure | 9,986 | 31,133 | 52,279 |
| The proven increment, deducted once | 85 | 266 | 447 |
| The basis, in hours | 9,901 | 30,867 | 51,832 |
| Accelerated hours, the basis at the factor of 5 (commercial assumption, to be confirmed) | 1,980.2 | 6,173.4 | 10,366.4 |
| Path 1 labour at `$150` an hour (commercial assumption, to be confirmed) | $297,030 | $926,010 | $1,554,960 |
| Platform price (commercial assumption, to be confirmed) | $250,000 | $250,000 | $250,000 |
| **Path 1 price, the platform completes it** | **$547,000** | **$1,176,000** | **$1,805,000** |
| **Path 2 price, the customer's team on the platform** | **$250,000** | **$250,000** | **$250,000** |
| Duration at 4 engineers, in weeks, governed by the critical path (the engineer counts are commercial assumptions, to be confirmed) | 20.4 | 63.6 | 106.7 |
| Hours saved against traditional delivery | 7,920.8 | 24,693.6 | 41,465.6 |

The two paths buy different things. Path 1 buys the porting and the platform. Path 2 buys the platform alone and leaves the porting to the customer's own team.

## The pricing basis

The basis is the plan's programme figure less the proven increment, and it is the one effort quantity both prices are a function of.

| Step | Low | Base | High |
|---|---|---|---|
| Traditional hours, the programme figure, after the plan's blended contingency of `1.3926` and with no further contingency | 9,986 | 31,133 | 52,279 |
| The proven increment's own plan figure, deducted once | 85 | 266 | 447 |
| The basis, in hours, over `66,322` lines of M | 9,901 | 30,867 | 51,832 |
| A flat five per cent reading, traditional × 0.95, shown for reference and used in no result | 9,486.7 | 29,576.35 | 49,665.05 |

The subtraction, printed: `9,986 − 85 = 9,901`, `31,133 − 266 = 30,867` and `52,279 − 447 = 51,832`.

The flat reading is not used, because it deducts a share of the whole instead of the increment's own figure: it removes `499.3` / `1,556.65` / `2,613.95` hours, `9,986 × 0.05`, `31,133 × 0.05` and `52,279 × 0.05`, against the increment's `85` / `266` / `447`. It exceeds the plan's own deduction by `414.3` / `1,290.65` / `2,166.95` hours, so no result below takes it.

`66,322 = 66,894 − 572`: the `572`-line closure of the ported option comes off the population union once, because that display is not work a second purchase buys.

In the estimate's own units the basis is `0.149` / `0.465` / `0.782` hours per line of M, `9,901 ÷ 66,322`, `30,867 ÷ 66,322` and `51,832 ÷ 66,322`.

The rest of the export carries no plan hours and is not priced. The export holds `4,192,997` lines of M (`blueprint/tools/plan/scope.csv:3`), of which `4,074,352` sit outside IFCAP's routine folder (`blueprint/tools/plan/scope.csv:12`), and the plan sizes none of them.

## Path 1, the platform completes it

Path 1 multiplies the accelerated hours by the delivery rate and adds the platform price.

| Step | Low | Base | High |
|---|---|---|---|
| Accelerated hours, the basis ÷ 5 (commercial assumption, to be confirmed) | 1,980.2 | 6,173.4 | 10,366.4 |
| Labour at `$150` an hour, unrounded (commercial assumption, to be confirmed) | $297,030 | $926,010 | $1,554,960 |
| Platform price (commercial assumption, to be confirmed) | $250,000 | $250,000 | $250,000 |
| Sum, unrounded | $547,030 | $1,176,010 | $1,804,960 |
| Sum, rounded to the nearest `$1,000` | $547,000 | $1,176,000 | $1,805,000 |

Each multiplication and addition, printed: `1,980.2 × $150 = $297,030`; `6,173.4 × $150 = $926,010`; `10,366.4 × $150 = $1,554,960`; then `$297,030 + $250,000 = $547,030 → $547,000`; `$926,010 + $250,000 = $1,176,010 → $1,176,000`; `$1,554,960 + $250,000 = $1,804,960 → $1,805,000`.

The accelerated hours are the basis divided by the factor of 5, as `timeline-calculation.md` records them: `9,901 ÷ 5 = 1,980.2`, `30,867 ÷ 5 = 6,173.4` and `51,832 ÷ 5 = 10,366.4`. The rate of `$150` an hour is a commercial assumption to be confirmed by the commercial owner.

The duration is the one `timeline-calculation.md` computes: `20.4` / `63.6` / `106.7` weeks at 4 engineers, governed by the critical path. Two engineers work one work package at a time, so a larger team does not shorten the chain.

## Path 2, the customer's team on the platform

Path 2 charges the platform price alone, and the platform price is a baseline fee plus a charge for each generated line above an included volume.

| Step | Value |
|---|---|
| The basis, in lines of M | `66,322` |
| Generated lines, projected at `7.4091` lines of Rust per line of M | `491,386` |
| The baseline, which covers `1,250,000` generated lines (commercial assumptions, to be confirmed) | `$250,000` |
| Lines above the baseline | `0` |
| Charge for the lines above the baseline | `$0` |
| The platform price, rounded to the nearest `$1,000` in all three cases (commercial assumption, to be confirmed) | `$250,000` |

The formula, with its own numbers in it: `$250,000 + max(0, 491,386 − 1,250,000) × $0.20 = $250,000`, the baseline and the rate both being commercial assumptions to be confirmed by the commercial owner. The charge is `0` because the projection sits below the included volume. A per-line charge arises only above `1,250,000` lines, which is `2.54` times the `491,386` projected here, `1,250,000 ÷ 491,386 = 2.54`.

The customer's own engineering hours equal the accelerated hours, `1,980.2` / `6,173.4` / `10,366.4`. They are shown and priced nowhere: Path 2 carries no rate for labour, and no figure is invented for those hours.

Path 2 buys no porting, so no porting duration is attached to it, and the duration column of [the pricing results](data/pricing-results.csv) is left empty for its three rows rather than carrying a number that would read as a measured duration.

The count carries no range. Low, base and high hold the same `491,386` lines, because a count has one value and spreading a projection across three cells would invent a spread the plan cannot compute.

## Hours saved

Hours saved are the basis less the accelerated hours.

| Case | Basis | Accelerated | Hours saved |
|---|---|---|---|
| Low | 9,901 | 1,980.2 | 7,920.8 |
| Base | 30,867 | 6,173.4 | 24,693.6 |
| High | 51,832 | 10,366.4 | 41,465.6 |

`9,901 − 1,980.2 = 7,920.8`, `30,867 − 6,173.4 = 24,693.6` and `51,832 − 10,366.4 = 41,465.6`.

The same three figures apply to both paths, because the comparison is the same one either way: the hours the ported work needs against the hours traditional delivery needs for it. The figure is an arithmetic consequence of the factor of 5, not a measurement of saved effort.

## Sensitivities

Each assumption is moved by 10 per cent with everything else held fixed, and the effect is given on both prices and on the duration at 4 engineers. The engineer counts are whole engineers, so their move is read at the neighbouring whole count and touches the duration alone, where every other row moves its own value exactly. Each duration cell is recomputed with the assumption moved, the proven increment staying at its own figure, and rounded to one decimal only at the end; a cell scaled from the base duration would differ, because the increment does not scale with the programme figure.

| Assumption | Value | Effect of 10 per cent up | Effect of 10 per cent down | What it moves |
|---|---|---|---|---|
| Traditional hours, the programme figure | `9,986` / `31,133` / `52,279` | Path 1 `$577,000` / `$1,269,000` / `$1,962,000`; duration `22.5` / `70.0` / `117.5` weeks; Path 2 unmoved | Path 1 `$517,000` / `$1,083,000` / `$1,648,000`; duration `18.3` / `57.1` / `96.0` weeks; Path 2 unmoved | Path 1's labour and total and the duration; Path 2 unmoved |
| Acceleration factor | `5` | factor `5.5`: Path 1 `$520,000` / `$1,092,000` / `$1,664,000`; duration `18.5` / `57.8` / `97.0` weeks | factor `4.5`: Path 1 `$580,000` / `$1,279,000` / `$1,978,000`; duration `22.7` / `70.6` / `118.6` weeks | The accelerated hours, the hours saved, the Path 1 total and the duration; Path 2 unmoved |
| Hours per week | `40` | `44`: duration `18.5` / `57.8` / `97.0` weeks; neither price moves | `36`: duration `22.7` / `70.6` / `118.6` weeks; neither price moves | The duration only |
| Platform price baseline | `$250,000` | `$275,000`: Path 1 `$572,000` / `$1,201,000` / `$1,830,000`; Path 2 `$275,000` | `$225,000`: Path 1 `$522,000` / `$1,151,000` / `$1,780,000`; Path 2 `$225,000` | Both prices; the duration unmoved |
| Included lines | `1,250,000` | `1,375,000`: neither price moves | `1,125,000`: neither price moves | Nothing, because the projection sits below both volumes |
| Per-line rate above the baseline | `$0.20` | `$0.22`: neither price moves | `$0.18`: neither price moves | Nothing, because the charge above the baseline is `0` |
| Lines generated | `491,386` | `540,525`: neither price moves | `442,247`: neither price moves | Nothing, because the projection stays below the included volume in both directions |
| Delivery rate | `$150` an hour | `$165`: Path 1 `$577,000` / `$1,269,000` / `$1,960,000`; Path 2 unmoved | `$135`: Path 1 `$517,000` / `$1,083,000` / `$1,649,000`; Path 2 unmoved | Path 1 labour and total; the duration unmoved |
| Engineers | `2`, `4`, `8` and `12`, with `4` used for the prices | `4.4`, read at the neighbouring whole count of `5`: duration `20.4` / `63.6` / `106.7` weeks, and neither price moves | `3.6`, read at `3`: the work volume is `16.5` / `51.4` / `86.4` weeks and the chain is still the longer reading, so the duration stays `20.4` / `63.6` / `106.7` weeks | Nothing: the team size feeds the duration and not the price, and the critical path governs from 4 engineers upward |
| Engineers per work package at once | `2` | `2.2`, read at `3` engineers: duration `13.6` / `42.4` / `71.2` weeks | `1.8`, read at `1` engineer: duration `40.8` / `127.1` / `213.5` weeks | The duration only; a fractional value is not a team, so the effect is read at whole counts |

Of the ten assumptions moved here, the acceleration factor, the platform baseline with its included lines and its per-line rate, the delivery rate and the engineer counts are commercial assumptions to be confirmed by the commercial owner; the traditional hours and the generated lines come from the plan; and the hours in a week are quoted from the ROI analyses.

Four of these effects are nil, and the reason matters more than the nil.

- **The platform price, and with it both totals, is unmoved by the lines generated, the per-line rate and the included volume.** `491,386` sits far below `1,250,000`, so the charge above the baseline is `0` and no movement within these three assumptions reaches the baseline volume. A 10 per cent rise in the projection leaves `540,525` lines, still `709,475` short.
- **The duration is unmoved by the engineer count, because no more than two engineers work one work package at a time.** The chain sets the duration from four engineers upward. Only at two engineers does the work volume govern, at `24.8` / `77.2` / `129.6` weeks against the chain's `20.4` / `63.6` / `106.7`.
- **The duration moves inversely with hours per week and with the acceleration factor.** Both are arithmetic rather than new estimates: doubling the hours in a week halves the duration, and so does doubling the factor, because each divides the same hours.

| Acceleration factor | Accelerated hours of the basis, low / base / high | Path 1 price at `$150` an hour plus the platform price, low / base / high |
|---|---|---|
| `3` | 3,300.33 / 10,289.00 / 17,277.33 | $745,000 / $1,793,000 / $2,842,000 |
| `4` | 2,475.25 / 7,716.75 / 12,958.00 | $621,000 / $1,408,000 / $2,194,000 |
| `5` | 1,980.20 / 6,173.40 / 10,366.40 | $547,000 / $1,176,000 / $1,805,000 |
| `6` | 1,650.17 / 5,144.50 / 8,638.67 | $498,000 / $1,022,000 / $1,546,000 |

The table is a range of assumption values and not a schedule. Each accelerated cell is the basis divided by the factor, `9,901 ÷ 3 = 3,300.33` carried unrounded, and each price is that cell times `$150` plus `$250,000`, rounded at the end: `(9,901 ÷ 3) × $150 + $250,000 = $495,050 + $250,000 = $745,050 → $745,000`. A reader multiplying the printed two-decimal cell instead reaches `$745,049.50`, which rounds to the same `$745,000`. The factor of `5` and every factor in this table are commercial assumptions to be confirmed by the commercial owner.

## Tier split

The same basis is read tier by tier for reference, using the plan's tier-local rows and the programme figure that is computed on the population union.

| Case | Programme figure | Tier-local sum | Tier factor, to nine decimals |
|---|---|---|---|
| Low | 9,986 | 12,329 | `9,986 ÷ 12,329 = 0.809960256` |
| Base | 31,133 | 38,436 | `31,133 ÷ 38,436 = 0.809995837` |
| High | 52,279 | 64,542 | `52,279 ÷ 64,542 = 0.809999690` |

The tier-local sums count a routine once per tier, so each is larger than the population union the programme figure is computed on, and the factor brings a tier row onto that union.

| Tier | Tier-local hours, low / base / high | Allocated tier hours, low / base / high |
|---|---|---|
| `T1` | 1,281 / 3,992 / 6,704 | 952.56 / 2,967.50 / 4,983.24 |
| `T2` | 3,646 / 11,367 / 19,087 | 2,953.12 / 9,207.22 / 15,460.46 |
| `T3` | 7,402 / 23,077 / 38,751 | 5,995.33 / 18,692.27 / 31,388.30 |
| The three rows summed, printed cells | 12,329 / 38,436 / 64,542 | 9,901.01 / 30,866.99 / 51,832.00 |
| The same rows summed unrounded | 12,329 / 38,436 / 64,542 | 9,901.00 / 30,867.00 / 51,832.00 |
| Residual against the basis | — | −0.01 / +0.01 / 0.00 |

Each allocated cell is the tier-local hours times the factor, and `T1` carries the deduction of the proven increment: `1,281 × 0.809960256 = 1,037.56`, then `1,037.56 − 85 = 952.56`; `3,992 × 0.809995837 = 3,233.50`, then `3,233.50 − 266 = 2,967.50`; `6,704 × 0.809999690 = 5,430.24`, then `5,430.24 − 447 = 4,983.24`. The other two tiers carry no deduction: `3,646 × 0.809960256 = 2,953.12`, `11,367 × 0.809995837 = 9,207.22`, `19,087 × 0.809999690 = 15,460.46`, `7,402 × 0.809960256 = 5,995.33`, `23,077 × 0.809995837 = 18,692.27` and `38,751 × 0.809999690 = 31,388.30`.

The three rows close on the basis once the factor is carried unrounded: their unrounded sum is `9,901.0000`, `30,867.0000` and `51,832.0000`, the programme figure less the proven increment. The printed cells add to `9,901.01`, `30,866.99` and `51,832.00`, up to one cent either side, because each cell is printed to two decimals while the sum row is not; the residual row is the basis less those printed cells. The plan prints its tier-local hours rounded to the nearest hour while the programme figure is computed on the union: the unrounded tier-local sums are `12,328.97552`, `38,436.04122` and `64,543.10692` against the printed `12,329`, `38,436` and `64,542`. The factor is taken from the printed sums in both cases, so that rounding moves no cell, and no cell is adjusted to force the printed rows to add.

Path 1 labour per tier is the allocated hours divided by 5 and multiplied by `$150`, which is the allocated hours times `30`, and the allocated hours are carried unrounded: `952.55908833 × 30 = $28,576.77` at low. A reader multiplying the two-decimal allocated cell printed above instead reaches `$28,576.80`, the three cents being that cell's own printing; the other eight labour cells read the same way.

| Tier | Path 1 labour, low / base / high |
|---|---|
| `T1` | $28,576.77 / $89,025.10 / $149,497.14 |
| `T2` | $88,593.45 / $276,216.68 / $463,813.92 |
| `T3` | $179,859.77 / $560,768.22 / $941,648.94 |
| The three rows summed, printed cells | $297,029.99 / $926,010.00 / $1,554,960.00 |
| Path 1 labour | $297,030 / $926,010 / $1,554,960 |
| Residual | +$0.01 / $0.00 / $0.00 |

The platform price splits across the tiers by each tier's share of the basis, taken on the base case because the platform price is `$250,000` in all three cases.

| Tier | Share of the basis | Share of the platform price |
|---|---|---|
| `T1` | `2,967.50 ÷ 30,867.00 = 9.61` per cent | $24,034.60 |
| `T2` | `9,207.22 ÷ 30,867.00 = 29.83` per cent | $74,571.73 |
| `T3` | `18,692.27 ÷ 30,867.00 = 60.56` per cent | $151,393.67 |
| The three rows summed | 100.00 per cent | $250,000.00 |

Each amount is the unrounded share applied to `$250,000`, so the three shares add to the whole and the three amounts add to `$250,000.00` exactly.

## How to adjust

Every input is a row of [the pricing inputs](data/pricing-inputs.csv) and every result sits in a row of [the pricing results](data/pricing-results.csv), so a changed row of the inputs file is re-run from the steps this table names.

This register owns the platform rows, the delivery rate, the duration rows and the twelve tier-local rows; the timeline register owns the traditional hours, the proven increment, the basis, the acceleration factor, the hours in a week, the count of engineers on one work package at a time, the four engineer counts, the eighteen package-local rows, their sum and the critical-path row. Every input has one home at which its value is changed. The 28 inputs both registers hold carry identical value, unit and source text in the two, so an edit applied to one register alone cannot stand; the other 11 inputs registered here appear in no timeline row, and the 60 inputs only the timeline register holds appear in no row here. The twelve tier-local rows appear here because the tier split uses them; in the timeline record they are only a cross-check.

| Value used | Steps it feeds | Inputs and the results they change |
|---|---|---|
| 9,986 / 31,133 / 52,279 | The basis, then the accelerated hours | `traditional_hours_low`, `traditional_hours_base`, `traditional_hours_high`: the basis, the accelerated hours, Path 1 labour and total, the hours saved, the tier factor and every sensitivity |
| 85 / 266 / 447 | The basis, then the accelerated hours | `proven_increment_hours_low`, `proven_increment_hours_base`, `proven_increment_hours_high`: the basis, Path 1 labour and total, the hours saved, the `T1` row of the tier split |
| 9,901 / 30,867 / 51,832 | The accelerated hours, the labour, the hours saved, the tier factor | `pricing_basis_hours_low`, `pricing_basis_hours_base`, `pricing_basis_hours_high`: both prices, the hours saved, the tier factor and the acceleration table |
| 1,281 / 3,992 / 6,704 | The `T1` allocated hours | `tier_local_hours_t1_low`, `tier_local_hours_t1_base`, `tier_local_hours_t1_high`: the `T1` row, the `T1` labour and its share of the platform price |
| 3,646 / 11,367 / 19,087 | The `T2` allocated hours | `tier_local_hours_t2_low`, `tier_local_hours_t2_base`, `tier_local_hours_t2_high`: the `T2` row, the `T2` labour and its share of the platform price |
| 7,402 / 23,077 / 38,751 | The `T3` allocated hours | `tier_local_hours_t3_low`, `tier_local_hours_t3_base`, `tier_local_hours_t3_high`: the `T3` row, the `T3` labour and its share of the platform price |
| 12,329 / 38,436 / 64,542 | The tier factor | `tier_local_hours_sum_low`, `tier_local_hours_sum_base`, `tier_local_hours_sum_high`: every allocated tier row and everything read from it |
| 7.4091 | The generated lines | `rust_lines_per_m_line`: nothing while the projection stays below the included volume |
| 66,322 | The generated lines | `m_lines_basis`: the line count Path 2 carries; no price until the count passes the included volume |
| 491,386 | The lines above the baseline and the per-line charge | `rust_lines_generated_basis`: the platform price, once the count passes `1,250,000` lines |
| 495,624 | Nothing: a reference figure beside the basis | `rust_lines_generated_whole_population`: nothing in this record |
| `$250,000` (commercial assumption, to be confirmed) | The platform price, then both totals | `platform_price_baseline`: Path 1 and Path 2 in all three cases |
| 1,250,000 (commercial assumption, to be confirmed) | The lines above the baseline | `platform_included_lines`: the platform price, only once the projection exceeds the volume |
| `$0.20` (commercial assumption, to be confirmed) | The charge for the lines above the baseline | `platform_rate_per_line_above_baseline`: the platform price, only above the included volume |
| `$150` an hour (commercial assumption, to be confirmed) | Path 1 labour | `delivery_rate`: the Path 1 price; Path 2 unmoved |
| 2 / 4 / 8 / 12 (commercial assumption, to be confirmed) | The duration reading at each count | `engineers_2`, `engineers_4`, `engineers_8`, `engineers_12`: the duration reported; no price |
| 2 (commercial assumption, to be confirmed) | The critical-path reading of the duration | `engineers_per_work_package_at_once`: the duration; no price |
| 5 (commercial assumption, to be confirmed) | The accelerated hours, then the labour, the hours saved and the duration | `acceleration_factor`: Path 1 labour and total, the hours saved, the duration, the acceleration table |
| 40 (quoted from the ROI analyses) | The duration | `hours_per_week`: the duration only |
| 20.4 / 63.6 / 106.7 | Nothing: the duration is read from them | `duration_weeks_4_engineers_low`, `duration_weeks_4_engineers_base`, `duration_weeks_4_engineers_high`: the duration row of the summary, the Path 1 duration and the duration column of every sensitivity |

The formulas, once:

- Accelerated hours = the basis ÷ 5, where the basis = the programme figure − the proven increment's own figure.
- Platform price = `$250,000 + max(0, generated lines − 1,250,000) × $0.20`.
- Path 1 price = the nearest `$1,000` of (accelerated hours × `$150` + the platform price).
- Path 2 price = the nearest `$1,000` of the platform price.
- Hours saved = the basis − the accelerated hours.
- Allocated tier hours = the tier-local hours × the tier factor, less the proven increment for `T1`.

The `$250,000` baseline, the `$0.20` a line above it, the `$150` an hour and the factor of `5` in these formulas are commercial assumptions to be confirmed by the commercial owner; the traditional hours, the proven increment, the generated lines and the tier-local hours come from the plan.

The rounding discipline: intermediate values stay unrounded, prices are rounded to the nearest `$1,000`, weeks to one decimal, and both only at the end.

## Evidence

**The programme figure.** `9,986` / `31,133` / `52,279` hours at `blueprint/plan/10-effort-estimation.md:281-283`, one line per case. Verified as a quote.

**Why the programme figure is the one to price.** `blueprint/plan/10-effort-estimation.md:273-291` designates the population union, because the tier-local sum over-counts a shared routine once per tier, by the `15,691` lines of `82,585 − 66,894`, and the package-local sum by the `16,350` lines of `83,244 − 66,894`. Verified as a quote.

**The rate ladder and the contingencies behind those hours.** `0.1072` / `0.3342` / `0.5612` hours per line of M at `blueprint/plan/10-effort-estimation.md:182-190`, the tier contingencies at `:198-207` and the blended `1.3926` at `:205`. Verified as a quote; the shares themselves are the plan's assumption and not a measurement.

**The deduction and the basis.** `blueprint/plan/24-pricing.md:127` gives `66,322` lines of M over `617` options remaining, the basis `9,901` / `30,867` / `51,832` hours, and the deduction `85` / `266` / `447`. Verified as a quote.

**The generated-lines projection.** `blueprint/plan/24-pricing.md:145` gives `66,322 × 7.4091 = 491,386`. The whole-population figure is `495,624` at `blueprint/plan/10-effort-estimation.md:218`. The ratio `7.4091 = 4,238 ÷ 572` rests on the one ported option, so the projection carries Low confidence. Verified as a quote and inferred as a projection.

**The tier rows.** `blueprint/plan/10-effort-estimation.md:228-231`, the tier-local sum at `:231`. The printed `12,329` / `38,436` / `64,542` are sums of cells each already rounded to the nearest hour, and the unrounded products sum to `12,328.97552`, `38,436.04122` and `64,543.10692`; the difference is rounding, and no input is in dispute. Inferred from the plan's own derivation cells.

**The tier and population rows of the measurement files.** `blueprint/tools/plan/tiers.csv:621-623` holds the three tier rows and `:636` the population union of `619` options over `787` closure routines and `66,894` lines; `blueprint/tools/plan/work.csv:621-638` holds the eighteen package rows and `:639` the `TOTAL` row. Verified as a quote.

**The critical path and the duration.** `blueprint/plan/13-implementation-sequencing.md:203-221`, the figures at `:221`: `10,223` / `31,870` / `53,519` package-local hours for the eleven-package chain. The duration used here is the one `timeline-calculation.md` computes from the same chain read on the population union, `20.4` / `63.6` / `106.7` weeks at 4 engineers; the milestones that record accumulates are Section 5.8 of `blueprint2/understand/5-implementation-plan.md`. Verified as a quote; inferred as a duration.

**The commercial assumptions.** The factor of `5`, the `40`-hour week, the `$250,000` baseline over `1,250,000` generated lines, the `$0.20` a line above it, the `$150` an hour and the engineer counts are the rows of [the pricing inputs](data/pricing-inputs.csv), each marked as coming from the ROI analyses or as to be confirmed by the commercial owner. Not verified, because no file of the plan states them.

**How each derived figure was measured.** Nothing was measured again in this record. Every figure is either taken from the lines named above or computed from them by the arithmetic printed in the section that shows it: the basis and its subtraction, the accelerated hours, the Path 1 labour and total, the platform price, the hours saved, the nil effects and the rest of the sensitivity table, the tier factors and the allocated tier rows, and the split of the platform price.
