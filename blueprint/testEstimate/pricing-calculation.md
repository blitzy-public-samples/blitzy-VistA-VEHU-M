# Pricing calculation

Internal calculation record. It turns effort and usage the plan has already recorded into two prices, under the commercial assumptions stated below, and it measures nothing new.

## Summary

Both prices are calculated on the 95 per cent basis: the full estimate less the 5 per cent deducted. Durations are counted from start, in effort-weeks of 40 hours.

| Line | Low | Base | High |
|---|---|---|---|
| Path 1 price, Blitzy completes it | $1,757,000 | $5,477,000 | $9,197,000 |
| Path 2 price, the customer's team completes it on the Blitzy platform | $471,000 | $471,000 | $471,000 |
| Path 1 duration from start, effort-weeks | 255.6 | 796.8 | 1,338.0 |

## Path 1, Blitzy completes it

The price multiplies effort in hours by $150 an hour. Effort is each tier's lines of M times hours per line of M for the case, grossed up once by that tier's contingency.

| Tier | Lines of M | Hours per line of M, low / base / high | Hours before contingency, low / base / high | Tier contingency | Hours after contingency, low / base / high |
|---|---|---|---|---|---|
| T1, read-only screen dialogue | 10,388 | 0.1072 / 0.3342 / 0.5612 | 1,113.6 / 3,471.7 / 5,829.7 | 15 per cent | 1,281 / 3,992 / 6,704 |
| T2, a FileMan facility | 26,163 | 0.1072 / 0.3342 / 0.5612 | 2,804.7 / 8,743.7 / 14,682.7 | 30 per cent | 3,646 / 11,367 / 19,087 |
| T3, a write path or an interface | 46,034 | 0.1072 / 0.3342 / 0.5612 | 4,934.8 / 15,384.6 / 25,834.3 | 50 per cent | 7,402 / 23,077 / 38,751 |

The delivery rate and the three tier contingencies are commercial assumptions, to be confirmed by Blitzy. The hours per line of M are the plan's rate ladder. The high rate is 321 completed hours divided by the option's 572 measured lines. The low rate is that high rate times the option's own 4,238 lines of the crate's 22,187. The base rate is the midpoint of the low and the high rate.

Hours before contingency are lines times hours per line: 10,388 × 0.1072 = 1,113.6, and the same for every cell. Hours after contingency are those hours times one plus the tier's contingency: 1,113.6 × 1.15 = 1,280.6, shown as 1,281. The contingency is applied once, to the base hours, and never to hours that already carry it.

The totals then follow the arithmetic in its own order.

| Step | Low | Base | High |
|---|---|---|---|
| Effort hours, full estimate: the three tiers summed | 12,329 | 38,436 | 64,543 |
| Effort hours, the 5 per cent deducted | 616 | 1,922 | 3,227 |
| Effort hours, the 95 per cent priced basis | 11,713 | 36,514 | 61,316 |
| Price at $150 an hour, unrounded | 1,756,879.01 | 5,477,135.87 | 9,197,392.74 |
| Price rounded to the nearest $1,000 | $1,757,000 | $5,477,000 | $9,197,000 |

Each total is summed from unrounded products and rounded only at the end. Unrounded, the full estimate is 12,328.97552, 38,436.04122 and 64,543.10692 hours; the deducted 5 per cent is 616.448776, 1,921.802061 and 3,227.155346 hours; the priced basis is 11,712.526744, 36,514.239159 and 61,315.951574 hours.

The priced basis splits across the tiers as follows, each cell being that tier's hours after contingency times 0.95.

| Tier | Low | Base | High |
|---|---|---|---|
| T1 | 1,217 | 3,793 | 6,369 |
| T2 | 3,464 | 10,798 | 18,133 |
| T3 | 7,032 | 21,923 | 36,814 |
| Sum of the three tiers | 11,713 | 36,514 | 61,316 |

The first cell works as 1,280.632640 × 0.95 = 1,216.60, shown as 1,217; the three rows sum to the priced basis above.

The full estimate is the sum of the three tier rows, so it counts a routine once per tier: 82,585 tier-local lines against the 66,894 lines the population union carries once. The same effort read on the population union is 9,986 / 31,133 / 52,279 hours, which is reported under Assumptions and is not the basis of this price.

Duration is the critical path in hours divided by 40 hours per effort-week: 10,223 ÷ 40 = 255.575, shown as 255.6; 31,870 ÷ 40 = 796.75, shown as 796.8; 53,519 ÷ 40 = 1,337.975, shown as 1,338.0. The 40-hour week converts effort into weeks and is not a staffing level: elapsed calendar time depends on how many engineers work the chain at once, which no input fixes.

## Path 2, the customer's team completes it on the Blitzy platform

Path 2 charges for usage over the same scope: the lines of M ingested, and the lines of Rust the platform is expected to generate from them.

| Quantity | Full | The 5 per cent deducted | On the 95 per cent basis |
|---|---|---|---|
| Lines of M | 66,894 | 3,345 | 63,549 |
| Lines of Rust expected | 495,624 | 24,781 | 470,843 |
| The customer's own engineering hours | not stated in any input | none | none |

Lines of Rust are projected at 7.4091 lines of Rust per line of M: 4,238 Rust lines divided by the 572 lines of M the one ported option's exercised closure holds, so 66,894 × 7.4091 = 495,624. The ratio rests on one ported option, so the Rust volume is a projection and not a measurement of the remaining work, and it carries Low confidence.

The rate is $1.00 per line generated, a commercial assumption to be confirmed by Blitzy. The price is the projected lines of Rust on the 95 per cent basis times that rate. The product is 495,624 × 0.95 × $1.00 = 470,842.80, rounded to the nearest $1,000 = $471,000. The table above shows that same 0.95 remainder as 470,843 lines, rounded to a whole line.

Low, base and high are equal. A count carries no range, and the plan holds one projection, so spreading a range across three cells would put an invented figure where a declared one belongs.

**The customer's own engineering hours are not priced.** Recording the captures, reviewing the evidence and signing it off are counted in hours and priced nowhere. The table above carries them as its last row, shown separately with no figure and no rate, so nothing is invented for them. Confidence: Low, because no input states the hours.

Path 2 carries no duration, and `none` is the value recorded for it. The duration in this record is the critical path of the porting work, which Path 1 buys and Path 2 leaves to the customer's own team, and no input states a chain for that team to work along.

## Assumptions

The base price is $5,477,000. Each row shows the effect on that figure of a 10 per cent change in the one assumption, with everything else held fixed.

| Assumption | Value | Source | Effect of a 10 per cent change on the base price |
|---|---|---|---|
| Delivery rate | $150 per hour | Commercial assumptions, to be confirmed by Blitzy | +$547,714 |
| Hours per line of M | 0.1072 / 0.3342 / 0.5612 | `blueprint/plan/10-effort-estimation.md:186-190`: the high rate is 321 completed hours ÷ 572 measured lines = 0.5612; the low rate is that high rate × 4,238 ÷ 22,187 = 0.1072; the base rate is the midpoint of the two = 0.3342 | +$547,714, the same as the rate because the two are multiplied together in one product |
| Tier 1 contingency | 15 per cent | Commercial assumptions, to be confirmed by Blitzy | +$7,421 |
| Tier 2 contingency | 30 per cent | Commercial assumptions, to be confirmed by Blitzy | +$37,379 |
| Tier 3 contingency | 50 per cent | Commercial assumptions, to be confirmed by Blitzy | +$109,615 |
| Tier 1 lines of M | 10,388 | the tier rows of the classification measurement | +$56,892 |
| Tier 2 lines of M | 26,163 | the tier rows of the classification measurement | +$161,977 |
| Tier 3 lines of M | 46,034 | the tier rows of the classification measurement | +$328,845 |
| Share deducted | 5 per cent | the pricing basis rule: the full estimate less 5 per cent is priced | −$28,827, the effect of deducting 5.5 per cent instead |
| Platform rate | $1.00 per line generated | Commercial assumptions, to be confirmed by Blitzy | Path 2: +$47,084 |
| Lines of Rust projected | 495,624, at 7.4091 lines of Rust per line of M | the plan's usage projection from the one ported option | Path 2: +$47,084 |
| Hours per effort-week | 40 | an assumption of this calculation: 40 hours of engineering effort per week | no price effect; at 44 hours a week the duration is 232.3 / 724.3 / 1,216.3 effort-weeks |

**The 4.14-point note.** The 5 per cent deduction exceeds the delivered 0.86 per cent of in-scope lines by 4.14 percentage points, derivation 5 − 0.8551 = 4.1449. The delivered thin slice is 572 of the 66,894 in-scope lines, or 0.86 per cent, derivation 572 ÷ 66,894 = 0.8551 per cent, recorded at 321 completed hours. The 5 per cent deduction is larger than the effort proportional to that delivery: the deduction is 616 / 1,922 / 3,227 hours, while the delivered share of the full estimate is 105 / 329 / 552 hours, derivation 12,329 / 38,436 / 64,543 × 572 ÷ 66,894. The difference is 511 / 1,593 / 2,675 hours of work that is neither delivered nor inside the priced 95 per cent basis. Confidence: Low. It is a point for Blitzy to decide, not an error to correct: either the deduction or the delivered figure moves, and which one moves is a commercial choice.

**The union figure, and why it is not the basis.** The plan's programme figure over the population union is 9,986 / 31,133 / 52,279 hours, derivation 66,894 × the rate ladder × the blended contingency of 1.3926. It is not the basis here because the pricing method prices the per-tier rows, and the tier rows and the union differ only in how a shared routine is counted: the three tiers sum to 82,585 lines, while the union counts 66,894 lines once. Both readings are reported so that a reader sees the gap, and the union is not substituted for the basis.

## How to adjust

Every input the calculation uses is a row of `data/pricing-inputs.csv`. Changing one row changes the results this table names. The six result rows the calculation produces, one for each path and case, are in `data/pricing-results.csv`.

| Input | Value used | Results it changes |
|---|---|---|
| `t1_lines` | 10,388 | Tier 1 hours before and after contingency, and so every Path 1 total and price; not the duration |
| `t2_lines` | 26,163 | the same, for Tier 2 |
| `t3_lines` | 46,034 | the same, for Tier 3 |
| `hours_per_line_low` | 0.1072 | every low-case hour, the deducted hours and the low price |
| `hours_per_line_base` | 0.3342 | every base-case hour, the deducted hours and the base price |
| `hours_per_line_high` | 0.5612 | every high-case hour, the deducted hours and the high price |
| `contingency_t1` | 15 per cent | Tier 1 hours after contingency, and every Path 1 total and price |
| `contingency_t2` | 30 per cent | the same, for Tier 2 |
| `contingency_t3` | 50 per cent | the same, for Tier 3 |
| `delivery_rate_usd_per_hour` | $150 per hour | every Path 1 price, in all three cases |
| `share_deducted` | 5 per cent | the deducted hours and the priced basis on both paths |
| `m_lines_in_scope` | 66,894 | the Path 2 lines of M, and the Rust projection recomputed from them |
| `rust_lines_per_m_line` | 7.4091 | the Rust lines a recomputation of the projection produces |
| `rust_lines_projected` | 495,624 | the Path 2 deducted and remaining Rust lines, and the Path 2 price |
| `platform_rate_usd_per_line` | $1.00 | the Path 2 price |
| `critical_path_hours_low` | 10,223 | the low duration |
| `critical_path_hours_base` | 31,870 | the base duration |
| `critical_path_hours_high` | 53,519 | the high duration |
| `hours_per_effort_week` | 40 | all three durations; no price |

The three formulas, in words and symbols:

- Path 1 price = round to the nearest $1,000 of the sum over the three tiers of (tier lines of M × hours per line of M for the case × (1 + that tier's contingency) × (1 − 0.05) × $150 per hour).
- Path 2 price = round to the nearest $1,000 of (projected lines of Rust × (1 − 0.05) × $1.00 per line).
- Duration = the critical-path hours for the case ÷ 40, shown to one decimal.

Three things are each applied no more than once. The contingency is applied once, to the base hours. The 5 per cent deduction is applied once, on each path. The plan's own deduction of the delivered 572 lines is never applied as well, because the 5 per cent deduction replaces it; applying both would deduct the same work twice. Intermediate values stay unrounded, and only final prices are rounded, to the nearest $1,000. Hours and lines are shown as whole units, and weeks to one decimal.

## Evidence

**The effort unit and the rate ladder.** One hour of engineering effort is the unit every effort figure uses: `blueprint/plan/10-effort-estimation.md:173`. The ladder is at `blueprint/plan/10-effort-estimation.md:182-190`, with the low rate `0.1072` at `:188`, the base `0.3342` at `:189` and the high `0.5612` at `:190`; the ladder itself is the plan's inference from one record, so the rate values are VERIFIED as quoted and the derivation is INFERRED.

**The contingencies.** `blueprint/plan/10-effort-estimation.md:198-207`: Tier 1 at `:202`, Tier 2 at `:203`, Tier 3 at `:204`, and the blended `1.3926` at `:205`. The plan states them as an assumption rather than a measurement; the values quoted are VERIFIED and the assumption is INFERRED.

**The per-tier effort.** `blueprint/plan/10-effort-estimation.md:226-231`: Tier 1 at `:228`, Tier 2 at `:229`, Tier 3 at `:230`, and the tier-local sum row at `:231`. The hours before contingency, hours after contingency and the tier lines of M are quoted from those rows. VERIFIED as quotes; INFERRED as estimates.

**The calibration hours.** The `321` completed hours behind the high rate are at `blueprint/plan/10-effort-estimation.md:134`, with the division stated at `:194`. VERIFIED.

**The projected lines of Rust.** `blueprint/plan/10-effort-estimation.md:218`: `495,624 = 66,894 × 7.4091`, where `7.4091 = 4,238 ÷ 572`. The multiplication is VERIFIED as arithmetic and the projection is INFERRED.

**The population union.** `blueprint/plan/10-effort-estimation.md:277-283`, the low figure at `:281`, the base at `:282` and the high at `:283`. INFERRED, and reported here rather than priced.

**The critical path.** `blueprint/plan/13-implementation-sequencing.md:221` gives `10,223` / `31,870` / `53,519` hours. The second route to the same finish is `blueprint/plan/14-transformation-roadmap.md:151-153`, which reaches the same figure by adding the package rows along the prerequisite relation. Both become the durations shown here through the 40-hour week. VERIFIED as quotes.

**The customer's hours, and the two formula shapes.** The gap where the customer's own hours would sit is recorded at `blueprint/plan/24-pricing.md:65`. The two formula shapes this record evaluates are at `blueprint/plan/24-pricing.md:173` and `:177`. VERIFIED for the formula shapes; NOT VERIFIED for the customer's hours, because no input states them.

**The deduction the plan makes and this record does not.** The one-closure deduction of 572 lines is at `blueprint/plan/24-pricing.md:127`. It is not applied here, because the 5 per cent deduction replaces it. VERIFIED.

**The tier rows, the measured closure and the union.** `blueprint/tools/plan/tiers.csv:621-623` holds the three tier rows, with `10,388`, `26,163` and `46,034` lines of M. `blueprint/tools/plan/tiers.csv:629` holds option `1901`'s exercised closure: seven routines and `572` lines. `blueprint/tools/plan/tiers.csv:636` holds the population union: `619` options, `787` closure routines and `66,894` lines. VERIFIED.

**The package-local lines that are deliberately not the basis.** The `18` `PACKAGE` rows of `blueprint/tools/plan/work.csv:621-638` sum to `83,244` lines of M, and the `TOTAL` row at `blueprint/tools/plan/work.csv:639` states the union of `66,894` lines over `18` packages. Path 1 contrasts the tier-local sum of `82,585` lines with the `66,894` lines the union carries once. It states there that the union reading is not the basis of this price. The package-local sum is a third reading of the same population, recorded here and quoted nowhere as a basis. VERIFIED.

**Reconciliation of the printed tier-local sum.** The estimation prints the tier-local total as `12,329` / `38,436` / `64,542` hours at `blueprint/plan/10-effort-estimation.md:231` by adding cells that are each already rounded to the nearest hour. The unrounded products sum to `12,328.97552`, `38,436.04122` and `64,543.10692`, so the high figure this record uses is `64,543` hours and not the printed `64,542`. The difference is one hour of rounding and no input is in dispute. INFERRED, from the arithmetic of `:228-230`.

**How each derived figure was measured.** Nothing here was measured again. Every figure is taken from the lines above, or computed from them with the arithmetic printed in the section that shows it: the per-tier hours after contingency, the three totals, the deducted hours, the priced basis, the per-tier split of the priced basis, the two prices, the Path 2 lines and the three durations. The sensitivities in Assumptions are each one assumption moved by 10 per cent against the unrounded base figures, with everything else held fixed.
