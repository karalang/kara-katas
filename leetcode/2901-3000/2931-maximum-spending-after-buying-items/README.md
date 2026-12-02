# 2931. Maximum Spending After Buying Items

You are given a **0-indexed** `m * n` integer matrix `values`,
representing the values of `m * n` different items in `m` different
shops. Each shop has `n` items where the `j`th item in the `i`th shop
has a value of `values[i][j]`. Additionally, the items in the `i`th shop
are sorted in non-increasing order of value: `values[i][j] >=
values[i][j + 1]`.

On each day, you would like to buy a single item from one of the shops.
On the `d`th day you can pick any shop `i` and buy its rightmost
available item `j` for the price of `values[i][j] * d`.

Return *the **maximum** amount of money that can be spent on buying all*
`m * n` *products*.

```
values = [[8, 5, 2], [6, 4, 1], [9, 7, 3]]   ->  285
values = [[10, 8, 6, 4, 2], [9, 7, 5, 3, 2]] ->  386
```

**Constraints:** `1 <= m == values.length <= 10`; `1 <= n ==
values[i].length <= 10^4`; `1 <= values[i][j] <= 10^6`; each row is
non-increasing.

Every item is bought on some day, and swapping a cheaper item onto the
later of two days never pays less, so the most is paid by buying in
rising order of value. Each shop's cheapest left is its rightmost, the
one on offer, so that order can always be followed.

## Approaches

| file | mechanism |
|---|---|
| `spending.kara` ★ | every value flattened with `flat_map` and sorted rising, the `d`th paid `d` times. O(mn log mn) |
| `spending_heap.kara` | the days played out: a `PriorityQueue` of each shop's item on offer as `(value, shop)`, the cheapest bought each day and its shop's next item put in. O(mn log m) |
| `spending_scan.kara` | the days played out with no heap: each day scans the shops' items on offer for the cheapest. O(mn * m) |
| `spending_merge.kara` | each row read backwards is already rising, so the rows are merged pairwise, halving their number each round, into one rising list. O(mn log m) |
| `spending_solution.kara` | a Rust solution as LeetCode's Rust users write it: the `i32` grid flattened with `into_iter().flatten()`, widened to `i64`, sorted with `sort_unstable` and folded with `enumerate`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10 shops of
10^4 items of 10^6, LeetCode's most; then a checksum of 2003 random
grids, 2000 of 1 to 10 shops of 1 to 30 items and 3 of 10 x 10^4, each
shop's items drawn up to a bound of 10, 1000 or 10^6 and sorted
falling. `spending.py` mirrors the ★ arm and its output is
byte-identical.

```
285 386
5000050000000000
2003 random grids: checksum 314656978
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every order of buying tried, each day any shop with an
item left selling its rightmost one, and the largest total kept. It
draws 1800 random grids of 1 to 3 shops of 1 to 3 items up to 9, each
shop's items falling, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the shops listed in reverse: the same answer |
| P3 | every value doubled: the answer doubles |
| P4 | every value raised by 5: the answer rises by 5 times the days' sum, `D (D + 1) / 2` for `D` items |
| P5 | the answer is at least what buying the shops out one after another pays, and at most the dearest value times the days' sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1800 grids: checksum 750610971, 54000 checks
over 5 arms: 0 failures` under every lane in Verification, and a Python
search over the same grids gives the same checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the days counted from 0 | P1 1800, P4 1800, P5 1662, P6 1800 |
| M2 | ★: the values reversed, not sorted | P1 1024, P2 1113, P5 585, P6 1024 |
| M3 | heap: each shop's last item never offered | P1 1259, P4 1259, P5 1259, P6 1259 |
| M4 | heap: each shop opens with its dearest item | P1 1235, P2 116, P6 1235 |
| M5 | scan: the dearest item on offer bought | P1 1201, P2 223, P5 659, P6 1201 |
| M6 | scan: the last day never comes | P1 1800, P4 1800, P5 1789, P6 1800 |
| M7 | merge: the larger head taken first | P1 1201, P2 223, P5 659, P6 1201 |
| M8 | merge: an odd run left over is dropped | P1 630, P2 601, P4 630, P5 628, P6 630 |
| M9 | solution: the days counted from 2 | P1 1800, P4 1800, P5 1079, P6 1800 |
| M10 | solution: the values reversed, not sorted | P1 1024, P2 1113, P5 585, P6 1024 |

## Benchmarks

The bench draws 40 grids of 10 shops of 10^4 items, LeetCode's most,
values up to 10^6 and each shop's sorted falling, all first, then
answers each 10 times by the ★ arm in all five languages; the C mirror
sorts with `qsort`, Go with `slices.Sort`. Every implementation prints
`40 grids of 10 x 10000, 10 rounds: checksum 632234444`.

BENCHTAB

## Verification

All five arms print the same output as `spending.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The heap arm was first written the Rust way, a `BinaryHeap` of
`Reverse((value, shop))` popped with `while let Some(Reverse(..))`. The
check refused it (E0100, six times): `BinaryHeap` is Rust's max-heap,
`Reverse` turns it into a min-heap, and Kāra's `PriorityQueue` pops the
smallest first already. The diagnostics named the type, the
constructor and each `Reverse`, and the fix rewrote them in one run to
a `PriorityQueue[(i64, i64)]` of plain pairs. The other three arms checked
clean as written.

LeetCode's Rust template took 19 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; the method's `values`, consumed by `into_iter()`,
became `own Vec[Vec[i32]]`; `.flatten()` became `.flat_map(|v|
v.into_iter())`; `sort_unstable` became `sort`; `(i as i64 + 1)` lost
its cast while the `v as i64` widening inside the `map` stayed; the
`|(i, &v)|` and `|&x|` patterns lost their `&`; and `Solution::` took
`.`.
