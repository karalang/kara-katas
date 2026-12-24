# 2548. Maximum Price to Fill a Bag

You are given a 2D array `items` where `items[i] =
[price_i, weight_i]` is the price and weight of the i-th
item, and a positive integer `capacity`. Each item may be
taken whole or split into two parts (each item split at
most once), the price and weight of a part scaling in
proportion. Fill the bag to exactly `capacity` weight
maximizing the total price, and return that price; if the
total weight of all items is below `capacity`, so the bag
cannot be filled exactly, return `-1`. Answers within
`10^-5` are accepted.
Constraints: `1 <= items.length <= 10^5`,
`items[i].length == 2`, `1 <= price_i, weight_i <= 10^4`,
`1 <= capacity <= 10^9`.

```
items = [[50, 1], [10, 8]], capacity = 5    ->  55.00000
items = [[100, 30]], capacity = 50          ->  -1.00000
```

In the first, the unit prices are 50 and 1.25, so the bag
takes the first item whole (weight 1, price 50) and 4 of
the second item's 8 weight for 5 more. In the second the
only item weighs 30, short of the capacity 50, so the
answer is `-1`. This is fractional knapsack: because
items split, every unit of weight competes at its item's
unit price, and filling greedily from the highest unit
price down is optimal -- at most one item, the last taken,
is split. A capacity of 0 answers `0` and a negative
capacity `-1` in all arms, outside the stated constraints,
so the harnesses can exercise them. The harness folds each
answer into its checksums scaled to the statement's
tolerance, `floor(ans * 100000 + 0.5)` with `-1` kept as
`-1`, via `(check * 131 + got) % 1000000007`.

Each arm is `fn max_price(items: Vec[Vec[i64]],
capacity: i64) -> f64` (the solution arm as
`Solution.max_price`; the brute arm as `max_price_brute`).

## Approaches

| file | mechanism |
|---|---|
| `max_price.kara` ★ | clone and sort by unit price descending, ratios compared exactly by cross-multiplication (`a.price * b.weight` against `b.price * a.weight`, both under `10^8` at these constraints), ties by larger price then smaller weight; greedy fill taking `min(weight, remaining)` of each. O(n log n) |
| `max_price_solution.kara` | the Solution template's arm: items decorated with their unit price as an `f64`, sorted by that float key through `partial_cmp`, a fold threading `(remaining, ans)`. Distinct ratios at these magnitudes differ by at least `10^-8`, so the float key cannot misorder them. O(n log n) |
| `max_price_brute.kara` | no sorting: each round scans the unused items for the highest unit price (cross-multiplication against the best so far, first wins a tie), marks it used, and takes it whole or split to fill the bag. O(n^2), harness keeps n <= 9 |
| `differential.kara` | the three arms against a dual-LP oracle (below), seven more properties |

Probing notes: the idiomatic forms all work as written --
`items.clone()` then `sorted.sort_by(|a, b| ...)` with a
block closure returning `left.cmp(right)` on the
cross-products, `item[1].min(remaining)`,
`take as f64 * item[0] as f64 / item[1] as f64`,
decorating into a `Vec[(f64, i64, i64)]` by
`items.iter().map(...).collect()` and sorting it with
`b.0.partial_cmp(a.0).unwrap()`, a fold threading a tuple
`(remaining, ans)`, `f"{v:.5}"` formatting (matching
Python's `f"{v:.5f}"` byte for byte on the shown line,
`-1.00000` included), `(ans * 100000.0 + 0.5).floor() as
i64` for the scaled checksum, and `b.abs()` in the
differential's tolerance. One borrow friction, caught by
the checker: in the differential's reversal,
`reversed.push(items[i]);` fails with `error[E0515]:
cannot move a non-Copy value out of a collection element`,
with the help text naming `.clone()` as the fix, which is
what the code does. No feature gap found; nothing here
needs a ledger row.

The three arms print the same 3 lines: the two examples
above plus the classic `[[60,10],[100,20],[120,30]]` at
capacity 50 (240), a single item split, taken whole, and
short of capacity, the constraint extremes `[[1,10000]]`
and `[[10000,1]]`, both extremes together at their total
weight, a three-item fill splitting the last, the empty
list, capacity 0 and -1, two items whose unit prices
cross, equal items split across the boundary, thirds of a
unit price at capacities 1 and 2, and a fill ending
exactly on an item boundary (`55.00000 -1.00000 240.00000
6.00000 10.00000 -1.00000 1.00000 10000.00000 10001.00000
10.33333 -1.00000 0.00000 -1.00000 3.66667 9.33333 0.33333
0.66667 17.00000`); every list of 1..3 items with price
and weight each in 1..3 at every capacity 1..6 (`big
sweep: 4914 combos, 1675899388 scaled in all, checksum
550003069`); and 2000 random cases from the LCG (1..9
items, price and weight mostly 1..20 with `10000` and `1`
mixed in, capacity 1..60, so infeasible `-1` cases occur)
(`2000 random cases: 501158440788 scaled in all, checksum
529774944`). `max_price.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
dual-LP oracle: the answer is the minimum over
`lambda >= 0` of `lambda * capacity + sum of max(0, price
- lambda * weight)`, a piecewise-linear convex function
whose breakpoints are the unit prices, so evaluating it
at 0 and at every unit price gives the optimum without
ever filling a bag. Arms and oracle are compared to a
tolerance (`10^-6` plus `10^-9` of the magnitude), since
each sums the same price in a different order. 1500
random cases from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the dual-LP oracle |
| P2 | the answer is `-1` exactly when total weight is below capacity |
| P3 | reversing the items changes nothing |
| P4 | tripling every price triples the answer (or keeps `-1`) |
| P5 | at capacity = total weight the answer is the sum of the prices |
| P6 | one more unit of capacity, while feasible, never lowers the price |
| P7 | appending an item never lowers the answer |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 708899328,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 random cases from the LCG
(1..32768 items each, 284165 items in all, price and
weight 1..10000, capacity half the total weight, so about
half the items are taken and the sort is the work). Every
implementation prints `20 random cases: checksum
392803263`; that sink was verified identical across the
Kara, Rust, C and Python mirrors. Generation is inside
the timed region for every implementation, so the numbers
are as much about building the workload from the LCG as
about the sort itself. BENCHTAB

Measured by hand under the build lock (load average about
2.7; mins in parentheses), whole-process medians of 5 runs
after warmup, Python 3 runs: Kara 83.9 ms (53.3), Rust
24.6 ms (24.1), C 71.4 ms (70.2), Python 1338.9 ms -- the
Kara sort over cloned `Vec[Vec[i64]]` rows is about 3.4x
Rust at the median under this load, and its wide spread
(53.3 to 99.5 ms) tracks the other kata work running
alongside. The Go mirror is written but untested -- no Go
toolchain on this machine.
