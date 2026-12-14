# Timeline calculation

Internal calculation record. It turns effort the plan has already recorded into hours, milestone weeks and a duration, under the assumptions stated below, and it measures nothing new.

## Summary

The porting work carries `9,901`, `30,867` and `51,832` traditional hours at low, base and high, and the critical path turns those hours into a duration that governs at four engineers and above.

| Line | Low | Base | High |
|---|---|---|---|
| Traditional hours, the programme figure | 9,986 | 31,133 | 52,279 |
| The proven increment, deducted once | 85 | 266 | 447 |
| The basis, in traditional hours | 9,901 | 30,867 | 51,832 |
| Accelerated hours, the basis at the acceleration factor of 5 (commercial assumption, to be confirmed) | 1,980.2 | 6,173.4 | 10,366.4 |
| Work volume at 4 engineers, in weeks | 12.4 | 38.6 | 64.8 |
| Duration at 4 engineers, governed by the critical path (the engineer counts are commercial assumptions, to be confirmed) | 20.4 | 63.6 | 106.7 |

**The critical path governs from four engineers upwards**, because the chain through the eleven critical-path work packages is worked by two engineers at a time and its length does not fall as the team grows. At two engineers the work volume is the longer of the two readings in all three cases.

**Weeks count from the start of work, at zero.** No calendar date and no elapsed-time claim appears in this record, so a week figure is an effort reading and not a schedule.

**The rest of the export carries no plan hours.** The export holds `4,192,997` lines of M (`blueprint/tools/plan/scope.csv:3`), of which `4,074,352` sit outside IFCAP's routine folder (`blueprint/tools/plan/scope.csv:12`); no plan figure sizes them, so this record states no effort for them either.

## Allocated hours per work package

The plan's eighteen package rows are package-local, so a routine shared by two packages is counted in both, and each row is scaled once per case by an allocation factor that brings the rows down to the population-union figure the plan designates as the one to carry.

| Case | Programme figure | Package-local sum | Allocation factor |
|---|---|---|---|
| Low | 9,986 | 12,387 | 9,986 ÷ 12,387 = 0.806167757 |
| Base | 31,133 | 38,617 | 31,133 ÷ 38,617 = 0.806199342 |
| High | 52,279 | 64,849 | 52,279 ÷ 64,849 = 0.806165091 |

The three factors agree to within `0.00004`, the largest `0.806199342` less the smallest `0.806165091` being `0.000034251`. The spread comes from the plan's rounding of its printed sums, not from a second method.

| Work package | Package-local hours, low / base / high | Allocated hours, low / base / high | Accelerated hours, low / base / high, at the acceleration factor of 5 (commercial assumption, to be confirmed) |
|---|---|---|---|
| `WP-IFCAP-PRC1` | 4 / 11 / 19 | 3.22 / 8.87 / 15.32 | 0.64 / 1.77 / 3.06 |
| `WP-IFCAP-PRC2` | 19 / 59 / 99 | 15.32 / 47.57 / 79.81 | 3.06 / 9.51 / 15.96 |
| `WP-IFCAP-PRC5` | 26 / 81 / 136 | 20.96 / 65.30 / 109.64 | 4.19 / 13.06 / 21.93 |
| `WP-IFCAP-PRCA` | 1,800 / 5,612 / 9,423 | 1,451.10 / 4,524.39 / 7,596.49 | 290.22 / 904.88 / 1,519.30 |
| `WP-IFCAP-PRCB` | 580 / 1,809 / 3,039 | 467.58 / 1,458.41 / 2,449.94 | 93.52 / 291.68 / 489.99 |
| `WP-IFCAP-PRCD` | 133 / 415 / 697 | 107.22 / 334.57 / 561.90 | 21.44 / 66.91 / 112.38 |
| `WP-IFCAP-PRCE` | 792 / 2,470 / 4,147 | 638.48 / 1,991.31 / 3,343.17 | 127.70 / 398.26 / 668.63 |
| `WP-IFCAP-PRCF` | 1,453 / 4,530 / 7,608 | 1,171.36 / 3,652.08 / 6,133.30 | 234.27 / 730.42 / 1,226.66 |
| `WP-IFCAP-PRCG` | 160 / 498 / 837 | 128.99 / 401.49 / 674.76 | 25.80 / 80.30 / 134.95 |
| `WP-IFCAP-PRCH` | 3,479 / 10,846 / 18,213 | 2,719.66 / 8,478.04 / 14,235.68 | 543.93 / 1,695.61 / 2,847.14 |
| `WP-IFCAP-PRCM` | 0 / 0 / 0 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |
| `WP-IFCAP-PRCN` | 263 / 821 / 1,379 | 212.02 / 661.89 / 1,111.70 | 42.40 / 132.38 / 222.34 |
| `WP-IFCAP-PRCO` | 238 / 741 / 1,244 | 191.87 / 597.39 / 1,002.87 | 38.37 / 119.48 / 200.57 |
| `WP-IFCAP-PRCP` | 2,205 / 6,874 / 11,543 | 1,777.60 / 5,541.81 / 9,305.56 | 355.52 / 1,108.36 / 1,861.11 |
| `WP-IFCAP-PRCR` | 27 / 84 / 141 | 21.77 / 67.72 / 113.67 | 4.35 / 13.54 / 22.73 |
| `WP-IFCAP-PRCS` | 1,022 / 3,186 / 5,350 | 823.90 / 2,568.55 / 4,312.98 | 164.78 / 513.71 / 862.60 |
| `WP-IFCAP-PRCT` | 51 / 160 / 269 | 41.11 / 128.99 / 216.86 | 8.22 / 25.80 / 43.37 |
| `WP-IFCAP-PRCV` | 135 / 420 / 705 | 108.83 / 338.60 / 568.35 | 21.77 / 67.72 / 113.67 |
| Sum, 18 rows | 12,387 / 38,617 / 64,849 | 9,901.00 / 30,867.00 / 51,832.00 | 1,980.20 / 6,173.40 / 10,366.40 |

**The allocated column closes on the basis exactly.** Every intermediate in this record stays unrounded, the printed cells carry two decimals, and the sum row is computed from the unrounded values: `9,901.00`, `30,867.00` and `51,832.00` are the programme figure less the proven increment.

**`WP-IFCAP-PRCH` carries the deduction of the proven increment, made after allocation.** Allocation, deduction and acceleration, in that order, at base: `10,846 × 0.806199342 = 8,744.04`; `8,744.04 − 266 = 8,478.04`; `8,478.04 ÷ 5 = 1,695.61`. The low case reads `3,479 × 0.806167757 = 2,804.66`, then `2,804.66 − 85 = 2,719.66`, then `÷ 5 = 543.93`; the high case reads `18,213 × 0.806165091 = 14,682.68`, then `14,682.68 − 447 = 14,235.68`, then `÷ 5 = 2,847.14`.

**The `5` that divides in every chain above is the acceleration factor**, a commercial assumption to be confirmed by the commercial owner and the one operand in those chains that the plan does not state.

**`WP-IFCAP-PRCM` carries zero hours, and the zero is a named gap.** Its four options enter through routines that are files in no package directory, so the plan publishes no closure for them and the factor has nothing to weight. A reader is to read the zero as an unmeasured package and not as a confident one, and the package's own confidence is Low.

## Hours per milestone

Hours accumulate across the nine milestones in the order and under the identifiers the implementation plan's Section 5.8 gives them (`blueprint2/understand/5-implementation-plan.md`), and each row adds the accelerated hours of the work packages that milestone closes, divided by the acceleration factor of `5` that the assumptions mark as a commercial assumption to be confirmed.

| Milestone | Work packages it closes | Cumulative accelerated hours, low / base / high |
|---|---|---|
| `M-01` | None: the gate record, and the recording is customer work | 0.00 / 0.00 / 0.00 |
| `M-02` | None | 0.00 / 0.00 / 0.00 |
| `M-03` | None | 0.00 / 0.00 / 0.00 |
| `M-04` | None | 0.00 / 0.00 / 0.00 |
| `M-05` | `WP-IFCAP-PRCH` | 543.93 / 1,695.61 / 2,847.14 |
| `M-06` | `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCP` | 1,298.50 / 4,048.10 / 6,797.51 |
| `M-07` | `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCV`, `WP-IFCAP-PRCE`, `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5`, `WP-IFCAP-PRCD` | 1,631.29 / 5,085.51 / 8,539.63 |
| `M-08` | `WP-IFCAP-PRCT`, `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM`, `WP-IFCAP-PRCN` | 1,980.20 / 6,173.40 / 10,366.40 |
| `M-09` | Nothing new: equal to `M-08` | 1,980.20 / 6,173.40 / 10,366.40 |

**The milestone names are the implementation plan's.** `M-01` Increment 1 gate executed and recorded; `M-02` baseline re-confirmed; `M-03` fixture and hand-derived expected transcripts committed; `M-04` increment recorded with two byte-identical runs; `M-05` `WP-IFCAP-PRCH` closed; `M-06` the three foundations closed; `M-07` mid-chain and consumers closed and the critical path ended; `M-08` all 18 work packages closed; `M-09` readiness for acceptance.

**First invariant, repeatable by a reader.** The `M-07` row equals the eleven critical-path work packages' allocated hours divided by five. Those eleven are `WP-IFCAP-PRCH`, `WP-IFCAP-PRCF`, `WP-IFCAP-PRCS`, `WP-IFCAP-PRCP`, `WP-IFCAP-PRCO`, `WP-IFCAP-PRCB`, `WP-IFCAP-PRCV`, `WP-IFCAP-PRCE`, `WP-IFCAP-PRCG`, `WP-IFCAP-PRC5` and `WP-IFCAP-PRCD`; their allocated hours sum to `8,156.45` at low, `25,427.57` at base and `42,698.15` at high, and `25,427.57 ÷ 5 = 5,085.51` at base. The three sums are the unrounded ones; a reader adding the eleven two-decimal cells printed in the table above reaches `8,156.45`, `25,427.55` and `42,698.15`, the base case two cents lower because each of those cells is printed rounded.

**Second invariant, repeatable by a reader.** The `M-08` row equals the basis divided by five: `30,867 ÷ 5 = 6,173.40` at base, and the sum row of the package table is the same basis.

**The seven packages `M-08` adds are exactly the seven the critical path does not carry**: `WP-IFCAP-PRCT`, `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN`. That is why the chain ends at `M-07` and the last seven packages sit beside it rather than on it.

**A reader who repeats the method at base reaches four anchors**: `M-05` `1,695.61`, `M-06` `4,048.10`, `M-07` `5,085.51` and `M-08` `6,173.40` cumulative accelerated hours.

## Finish weeks

A finish week is the milestone's cumulative accelerated hours divided by the engineers times forty hours in a week, counted from the start of work.

| Milestone | Low | Base | High |
|---|---|---|---|
| `M-01` | 0.0 | 0.0 | 0.0 |
| `M-02` | 0.0 | 0.0 | 0.0 |
| `M-03` | 0.0 | 0.0 | 0.0 |
| `M-04` | 0.0 | 0.0 | 0.0 |
| `M-05` | 3.4 | 10.6 | 17.8 |
| `M-06` | 8.1 | 25.3 | 42.5 |
| `M-07` | 10.2 | 31.8 | 53.4 |
| `M-08` | 12.4 | 38.6 | 64.8 |
| `M-09` | 12.4 | 38.6 | 64.8 |

The table above is at four engineers, the count the commercial assumption sets. The other three counts are read at the last milestone, where the whole volume has accumulated.

| Engineers | Low | Base | High |
|---|---|---|---|
| 2 | 24.8 | 77.2 | 129.6 |
| 4 | 12.4 | 38.6 | 64.8 |
| 8 | 6.2 | 19.3 | 32.4 |
| 12 | 4.1 | 12.9 | 21.6 |

**`M-01` to `M-04` are zero hours and zero weeks at every engineer count**, because no porting work sits in them: the gate record, the baseline, the fixtures and the recording are evidence steps, and the recording is customer work.

**These weeks are a work-volume reading.** They assume every engineer can be applied to the volume at once, which no arrangement of the work allows; the next section shows the reading that does.

## Duration

The duration is the larger of two readings of the same hours: the work volume spread across the whole team, and the critical path worked by two engineers at a time.

| Engineers | Work volume, low / base / high | Critical path, low / base / high | Governing figure |
|---|---|---|---|
| 2 | 24.8 / 77.2 / 129.6 | 20.4 / 63.6 / 106.7 | Work volume in all three cases: 24.8 against 20.4, 77.2 against 63.6, 129.6 against 106.7 |
| 4 | 12.4 / 38.6 / 64.8 | 20.4 / 63.6 / 106.7 | Critical path in all three cases |
| 8 | 6.2 / 19.3 / 32.4 | 20.4 / 63.6 / 106.7 | Critical path in all three cases |
| 12 | 4.1 / 12.9 / 21.6 | 20.4 / 63.6 / 106.7 | Critical path in all three cases |

**The work-volume figure is the `M-09` cumulative accelerated hours divided by the engineers times forty.** The critical-path figure is the `M-07` cumulative accelerated hours divided by two times forty, and the two is the limit of two engineers on one work package at a time: `1,631.29 ÷ 80 = 20.4`, `5,085.51 ÷ 80 = 63.6` and `8,539.63 ÷ 80 = 106.7`. Both readings rest on the commercial assumptions to be confirmed by the commercial owner: the acceleration factor of `5`, the four-engineer team and the limit of two engineers on one work package at a time. The `40`-hour week is quoted from the ROI analyses.

**The plan's own path length sits beside it and is larger.** `blueprint/plan/13-implementation-sequencing.md:221` gives `10,223` hours at low, `31,870` at base and `53,519` at high for the same eleven packages, against this record's allocated `8,156.45`, `25,427.57` and `42,698.15` for the chain. The plan's figure is package-local and counts a shared routine once in each package that reaches it, which is why its package rows sum to `83,244` lines against the population union's `66,894`; the allocated figure is the same chain read on the population union after the allocation factor.

**The duration depends on the two-engineers-per-work-package limit and not on the size of the team.** That is why the critical-path figure is identical at two, four, eight and twelve engineers, and why adding engineers beyond the point where the work volume falls below the chain buys nothing.

## Milestone Gantt at 4 engineers

**Figure 1. Milestone Gantt at four engineers, base case: one bar per milestone from week zero to the milestone's finish week on a week axis that runs to the governing duration at week 63.6**

```text
weeks from the start of work, one column per week, week 0 to week 63.6

      0         1         2         3         4         5         6
      0123456789012345678901234567890123456789012345678901234567890123
M-01  ································································
M-02  ································································
M-03  ································································
M-04  ································································
M-05  ███████████·····················································
M-06  █████████████████████████·······································
M-07  ████████████████████████████████································
M-08  ███████████████████████████████████████·························
M-09  ███████████████████████████████████████·························
Dur.  ·······························································┃
```

Each `█` is one week, and each bar runs from week zero to that milestone's cumulative finish week at four engineers, rounded to the nearest week. `M-01` to `M-04` close no work-package hours, so their bars are empty.

| Milestone | Cumulative accelerated hours, base | Finish week at 4 engineers, base | Marks |
|---|---|---|---|
| `M-01` | 0.00 | 0.0 | gate record |
| `M-02` | 0.00 | 0.0 | baseline |
| `M-03` | 0.00 | 0.0 | evidence fixtures |
| `M-04` | 0.00 | 0.0 | recording |
| `M-05` | 1,695.61 | 10.6 | first package closed |
| `M-06` | 4,048.10 | 25.3 | foundations closed |
| `M-07` | 5,085.51 | 31.8 | critical path ended |
| `M-08` | 6,173.40 | 38.6 | all 18 packages closed |
| `M-09` | 6,173.40 | 38.6 | readiness |
| Duration at 4 engineers, base | — | 63.6 | duration, governed by the critical path |

The row for the duration is not a milestone and carries no identifier. The nine bars and the nine weeks above them are the work-volume reading, in which the whole volume is treated as available to the team at once; the `┃` in the last column marks the governing duration at `63.6` weeks, the critical path at two engineers per work package.

## Assumptions

Nine assumptions carry every figure: three are commercial and to be confirmed, four are quoted from the plan, one is quoted from the ROI analyses, and the allocation factor is computed here rather than quoted, from the programme figure above and the plan's package-local sum.

| Assumption | Value | Source | What it moves |
|---|---|---|---|
| Traditional hours, the programme figure | 9,986 / 31,133 / 52,279 | `blueprint/plan/10-effort-estimation.md:281-283` | The basis, every allocation factor, every allocated and accelerated row, all nine cumulative rows and the duration |
| The proven increment, deducted once | 85 / 266 / 447 | `blueprint/plan/24-pricing.md:127` | The basis and the `WP-IFCAP-PRCH` allocated and accelerated cells, hence `M-05` onwards |
| Allocation factor, one per case | 0.806167757 / 0.806199342 / 0.806165091 | Computed, the programme figure divided by the package-local sum | Every allocated row and every figure downstream of it |
| Acceleration factor | 5 traditional hours per accelerated hour | Commercial assumption from the ROI analyses, to be confirmed by the commercial owner | Every accelerated figure, every finish week and the duration |
| Hours in a week | 40 | From the ROI analyses | Every finish week and the duration |
| Engineers assumed | 2, 4, 8 and 12, with four used for the milestone Gantt | Commercial assumption, to be confirmed by the commercial owner | The work-volume weeks and, at two engineers, the governing figure |
| Engineers on one work package at once | 2 | Commercial assumption, to be confirmed by the commercial owner | The critical-path figure, hence the duration |
| Rate ladder behind the plan's hours | 0.1072 / 0.3342 / 0.5612 hours per line of M | `blueprint/plan/10-effort-estimation.md:182-190` | Inherited through the plan's hours and not re-derived here |
| Blended contingency behind the plan's hours | 1.3926 | `blueprint/plan/10-effort-estimation.md:205` | Inherited through the plan's hours and not re-derived here |

The two-engineers-per-work-package limit does the most work of the four commercial assumptions: it is the only one that changes which of the two readings is the duration, and moving it moves no hour at all.

## How to adjust

Each row of the inputs file is listed here with the method steps it feeds and the figures it reaches, so changing that row tells a reader which steps to re-run and which cells of this record move. The steps are numbered as the method numbers them: step 1 the allocation factor, step 2 the allocation with `WP-IFCAP-PRCH`'s deduction of the proven increment, step 3 the acceleration, step 4 the cumulative hours, step 5 the finish weeks, step 6 the duration, step 7 the milestone Gantt, step 12 the sensitivity and step 13 the tier split.

This register owns the traditional hours, the proven increment, the basis, the acceleration factor, the hours in a week, the count of engineers on one work package at a time, the four engineer counts, the eighteen package-local rows, their sum and the critical-path row; the pricing record owns the platform rows, the delivery rate, the duration rows and the twelve tier-local rows. Every input has one home at which its value is changed. The 28 inputs both registers hold carry identical value, unit and source text in the two, so an edit applied to one register alone cannot stand; the other 60 inputs registered here appear in no pricing row, and the 11 inputs only the pricing register holds appear in no row here. The twelve tier-local rows are registered here as well because the estimate has one set of inputs and each register holds one row per input: they feed no figure in this record, being read here as the plan's cross-check, and their figures are used in the pricing record's tier split.

| Value used | Steps it feeds | Inputs and the rows and figures they change |
|---|---|---|
| 9,986 / 31,133 / 52,279 | 1, 2, 3, 4, 5, 6 and 12 | `traditional_hours_low`, `traditional_hours_base`, `traditional_hours_high`: the summary basis line, the allocation factor, every allocated and accelerated cell, all nine cumulative rows, the duration |
| 85 / 266 / 447 | 2, 3, 4, 5 and 6 | `proven_increment_hours_low`, `proven_increment_hours_base`, `proven_increment_hours_high`: the basis line of the summary, the `WP-IFCAP-PRCH` cells, `M-05` to `M-09` |
| 9,901 / 30,867 / 51,832 | 2, the sum row; 3, the total; and 11 in the pricing record | `pricing_basis_hours_low`, `pricing_basis_hours_base`, `pricing_basis_hours_high`: the basis line of the summary, the acceleration sensitivity table, `M-08` and `M-09` |
| 4 / 11 / 19 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prc1_low`, `package_local_hours_wp-ifcap-prc1_base`, `package_local_hours_wp-ifcap-prc1_high`: the `WP-IFCAP-PRC1` cells and, through them, `M-08` |
| 19 / 59 / 99 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prc2_low`, `package_local_hours_wp-ifcap-prc2_base`, `package_local_hours_wp-ifcap-prc2_high`: the `WP-IFCAP-PRC2` cells and, through them, `M-08` |
| 26 / 81 / 136 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prc5_low`, `package_local_hours_wp-ifcap-prc5_base`, `package_local_hours_wp-ifcap-prc5_high`: the `WP-IFCAP-PRC5` cells and, through them, `M-07`, `M-08` |
| 1,800 / 5,612 / 9,423 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prca_low`, `package_local_hours_wp-ifcap-prca_base`, `package_local_hours_wp-ifcap-prca_high`: the `WP-IFCAP-PRCA` cells and, through them, `M-08` |
| 580 / 1,809 / 3,039 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcb_low`, `package_local_hours_wp-ifcap-prcb_base`, `package_local_hours_wp-ifcap-prcb_high`: the `WP-IFCAP-PRCB` cells and, through them, `M-07` to `M-09` |
| 133 / 415 / 697 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcd_low`, `package_local_hours_wp-ifcap-prcd_base`, `package_local_hours_wp-ifcap-prcd_high`: the `WP-IFCAP-PRCD` cells and, through them, `M-07` to `M-09` |
| 792 / 2,470 / 4,147 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prce_low`, `package_local_hours_wp-ifcap-prce_base`, `package_local_hours_wp-ifcap-prce_high`: the `WP-IFCAP-PRCE` cells and, through them, `M-07` to `M-09` |
| 1,453 / 4,530 / 7,608 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcf_low`, `package_local_hours_wp-ifcap-prcf_base`, `package_local_hours_wp-ifcap-prcf_high`: the `WP-IFCAP-PRCF` cells and, through them, `M-06` to `M-09`; the largest single move in `M-06` |
| 160 / 498 / 837 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcg_low`, `package_local_hours_wp-ifcap-prcg_base`, `package_local_hours_wp-ifcap-prcg_high`: the `WP-IFCAP-PRCG` cells and, through them, `M-07` to `M-09` |
| 3,479 / 10,846 / 18,213 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prch_low`, `package_local_hours_wp-ifcap-prch_base`, `package_local_hours_wp-ifcap-prch_high`: the `WP-IFCAP-PRCH` cells, `M-05` to `M-09` and the duration |
| 0 / 0 / 0 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcm_low`, `package_local_hours_wp-ifcap-prcm_base`, `package_local_hours_wp-ifcap-prcm_high`: the `WP-IFCAP-PRCM` cells and `M-08`; a published closure for this package would move both |
| 263 / 821 / 1,379 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcn_low`, `package_local_hours_wp-ifcap-prcn_base`, `package_local_hours_wp-ifcap-prcn_high`: the `WP-IFCAP-PRCN` cells and, through them, `M-08` and `M-09` |
| 238 / 741 / 1,244 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prco_low`, `package_local_hours_wp-ifcap-prco_base`, `package_local_hours_wp-ifcap-prco_high`: the `WP-IFCAP-PRCO` cells and, through them, `M-07` to `M-09` |
| 2,205 / 6,874 / 11,543 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcp_low`, `package_local_hours_wp-ifcap-prcp_base`, `package_local_hours_wp-ifcap-prcp_high`: the `WP-IFCAP-PRCP` cells and, through them, `M-06` to `M-09` |
| 27 / 84 / 141 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcr_low`, `package_local_hours_wp-ifcap-prcr_base`, `package_local_hours_wp-ifcap-prcr_high`: the `WP-IFCAP-PRCR` cells and, through them, `M-08` |
| 1,022 / 3,186 / 5,350 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcs_low`, `package_local_hours_wp-ifcap-prcs_base`, `package_local_hours_wp-ifcap-prcs_high`: the `WP-IFCAP-PRCS` cells and, through them, `M-06` to `M-09` |
| 51 / 160 / 269 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prct_low`, `package_local_hours_wp-ifcap-prct_base`, `package_local_hours_wp-ifcap-prct_high`: the `WP-IFCAP-PRCT` cells and, through them, `M-08` |
| 135 / 420 / 705 | 1, 2 and 3 | `package_local_hours_wp-ifcap-prcv_low`, `package_local_hours_wp-ifcap-prcv_base`, `package_local_hours_wp-ifcap-prcv_high`: the `WP-IFCAP-PRCV` cells and, through them, `M-07` to `M-09` |
| 12,387 / 38,617 / 64,849 | 1 | `package_local_hours_sum_low`, `package_local_hours_sum_base`, `package_local_hours_sum_high`: the allocation factor, and through it every allocated and accelerated cell |
| 1,281 / 3,992 / 6,704 | 13, in the pricing record; no step in this record | `tier_local_hours_t1_low`, `tier_local_hours_t1_base`, `tier_local_hours_t1_high`: nothing in this record: the tier rows are read here as the plan's cross-check, not summed into a figure |
| 3,646 / 11,367 / 19,087 | 13, in the pricing record; no step in this record | `tier_local_hours_t2_low`, `tier_local_hours_t2_base`, `tier_local_hours_t2_high`: nothing in this record: the same cross-check |
| 7,402 / 23,077 / 38,751 | 13, in the pricing record; no step in this record | `tier_local_hours_t3_low`, `tier_local_hours_t3_base`, `tier_local_hours_t3_high`: nothing in this record: the same cross-check |
| 12,329 / 38,436 / 64,542 | 13, in the pricing record, as its factor; no step in this record | `tier_local_hours_sum_low`, `tier_local_hours_sum_base`, `tier_local_hours_sum_high`: nothing in this record: the tier-local sum is `7,303` hours above the programme figure at base because it counts a routine once per tier |
| 10,223 / 31,870 / 53,519 | 6, as the comparison shown beside the duration | `critical_path_package_local_hours_low`, `critical_path_package_local_hours_base`, `critical_path_package_local_hours_high`: the comparison shown beside the duration; the duration itself uses the allocated chain, not this package-local one |
| 5 (commercial assumption, to be confirmed) | 3, 4, 5, 6 and 12 | `acceleration_factor`: every accelerated figure, every finish week, the duration and the sensitivity table below |
| 40 (quoted from the ROI analyses) | 5, 6 and 12 | `hours_per_week`: every finish week and the duration; the critical-path figure divides by two engineers times this value |
| 2 (commercial assumption, to be confirmed) | 5 and 6 at that count | `engineers_2`: the two-engineer row of the duration table, and the governing figure in that row |
| 4 (commercial assumption, to be confirmed) | 5, 6 and 7 at that count | `engineers_4`: the four-engineer row of the duration table, the finish-week table and the milestone Gantt |
| 8 (commercial assumption, to be confirmed) | 5 and 6 at that count | `engineers_8`: the eight-engineer row of the duration table |
| 12 (commercial assumption, to be confirmed) | 5 and 6 at that count | `engineers_12`: the twelve-engineer row of the duration table |
| 2 (commercial assumption, to be confirmed) | 6 and 12 | `engineers_per_work_package_at_once`: the critical-path figure at every engineer count, and therefore the duration |

The four formulas, once, in the order they are applied:

- Allocated hours = the package's package-local hours × the case's allocation factor.
- Accelerated hours = the allocated hours ÷ 5, after the proven increment is subtracted from `WP-IFCAP-PRCH`.
- Finish week = the milestone's cumulative accelerated hours ÷ (engineers × 40).
- Duration = the larger of the work volume and the critical-path figures.

The acceleration factor is the one assumption whose effect is worth reading at more than one value, and the next table holds everything else fixed while it moves. It is a commercial assumption, to be confirmed by the commercial owner.

| Acceleration factor | Accelerated hours of the basis, low / base / high | Work volume at 4 engineers, weeks, low / base / high |
|---|---|---|
| 3 | 3,300.33 / 10,289.00 / 17,277.33 | 20.6 / 64.3 / 108.0 |
| 4 | 2,475.25 / 7,716.75 / 12,958.00 | 15.5 / 48.2 / 81.0 |
| 5 | 1,980.20 / 6,173.40 / 10,366.40 | 12.4 / 38.6 / 64.8 |
| 6 | 1,650.17 / 5,144.50 / 8,638.67 | 10.3 / 32.2 / 54.0 |

Each accelerated cell is the basis divided by the factor and each week cell is that figure divided by four engineers times forty hours. At every factor in the table the critical path still governs at four engineers, because the chain moves with the same divisor as the volume and stays the longer reading.

## Evidence

**The effort unit.** One hour of engineering effort, `blueprint/plan/10-effort-estimation.md:173`; every hour in this record is in that unit and none is money. Verified as a quote.

**The rate ladder behind those hours.** `0.1072` / `0.3342` / `0.5612` hours per line of M, `blueprint/plan/10-effort-estimation.md:182-190`, with the low rate at `:188`, the base at `:189` and the high at `:190`, derived from `321` completed hours over the `572` measured lines of the ported option's exercised closure. Verified as a quote.

**The tier contingencies behind those hours.** `15` / `30` / `50` per cent, and the blended `1.3926`, `blueprint/plan/10-effort-estimation.md:198-207`, blended at `:205`. Verified as a quote.

**The per-tier rows, and the one hour of rounding in them.** `blueprint/plan/10-effort-estimation.md:228-231`, the tier-local sum at `:231`. The printed `64,542` at high is the sum of cells each already rounded to the nearest hour; the unrounded products sum to `12,328.97552`, `38,436.04122` and `64,543.10692`, so the difference is one hour of rounding and no input is in dispute. Inferred from the plan's own derivation cells.

**The eighteen package rows and their sum.** `blueprint/plan/10-effort-estimation.md:245-262`, the package-local sum at `:263`, whose relationship to the population union `blueprint/plan/11-work-breakdown-structure.md:190` records. Verified as a quote.

**The programme figure, and why it is the one to carry.** `9,986` / `31,133` / `52,279` hours at `blueprint/plan/10-effort-estimation.md:281-283`, with the reasoning that makes the population union the figure to carry at `:273-291`. The package-local sum is larger because it counts a shared routine once per package, and the tier-local sum for the same reason. Verified as a quote.

**The deduction of the proven increment.** `blueprint/plan/24-pricing.md:127`, which gives the basis `9,901` / `30,867` / `51,832` hours over `66,322` lines of M and states the deduction: `9,986 − 9,901 = 85`, `31,133 − 30,867 = 266` and `52,279 − 51,832 = 447`. Verified as a quote.

**The critical path, its length and the seven packages it leaves out.** `blueprint/plan/13-implementation-sequencing.md:203-221`, the figures at `:221`, where the path carries eleven of the eighteen packages and the seven it does not carry are `WP-IFCAP-PRCT`, `WP-IFCAP-PRC1`, `WP-IFCAP-PRC2`, `WP-IFCAP-PRCR`, `WP-IFCAP-PRCA`, `WP-IFCAP-PRCM` and `WP-IFCAP-PRCN`. Verified as a quote.

**The nine milestones and their order.** Section 5.8 of `blueprint2/understand/5-implementation-plan.md`, the section this record takes the identifiers, the names and their order from. The roadmap's own table at `blueprint/plan/14-transformation-roadmap.md:222-240` states at `:240` that no milestone is a date and none is reached by elapsed time. Verified as a quote.

**The work-package rows and their total.** `blueprint/tools/plan/work.csv:621-638` for the eighteen `PACKAGE` rows and `:639` for the `TOTAL` row; `blueprint/tools/plan/tiers.csv:621-623` for the three tier rows and `:636` for the population union. Verified as a quote.

**The rest of the export.** `4,192,997` lines of M across the export and `4,074,352` outside IFCAP's routine folder, `blueprint/tools/plan/scope.csv:3` and `:12`, with no plan figure sizing either. Not verified as an effort, because the plan states none.

**How each derived figure was measured.** Nothing was measured again in this record. Every figure is either taken from the lines named above or computed from them by the arithmetic printed in the section that shows it: the allocation factor in the section on allocated hours, the allocation and deduction and acceleration on the `WP-IFCAP-PRCH` row, the two invariants under the milestone table, the two readings of the duration, and the acceleration sensitivity.

The inputs sit one row per input in [the timeline inputs](data/timeline-inputs.csv) and the results sit one row per milestone and engineer count in [the timeline results](data/timeline-results.csv).
