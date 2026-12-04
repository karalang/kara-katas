# 3371. Identify the Largest Outlier in an Array

An array `nums` of `n` values holds `n - 2` special values, one value
that is their sum, and one outlier, a value that is neither a special
value nor the sum (it may equal either). The sum and the outlier are at
different places. Return the largest value that could be the outlier.

```
nums = [2,3,5,10]          ->  10
nums = [-2,-1,-3,-6,4]     ->  4
nums = [1,1,1,1,1,5,5]     ->  5
```

**Constraints:** `3 <= nums.length <= 10^5`, `-1000 <= nums[i] <=
1000`, at least one value could be the outlier.

## Approaches

| file | mechanism |
|---|---|
| `outlier.kara` ★ | with `S` the sum of all the values, a value `x` can be the outlier exactly when the rest, `S - x`, is twice another value, the sum of the special ones; the values counted in a `Map`, each `x` tried, a sum equal to `x` needing two of it, and the largest that works kept in an `Option`. O(n) |
| `outlier_sorted.kara` | the values sorted, then tried from the largest down as the outlier; the sum the rest needs looked for by binary search, through `partition_point`, a neighbour checked when it equals the outlier; the first that works is the answer. O(n log n) |
| `outlier_tally.kara` | the values, from -1000 to 1000, tallied in an `Array[i64, 2001]`; the outlier tried over every value present, from 1000 down, so the first that works is the largest. O(n + 2001) |
| `outlier_sums.kara` | the other way round: each distinct value `y` in a `SortedMap` of counts tried as the sum, which makes the outlier `S - 2y`; it must be in the map, twice when it equals `y`, and the largest found by `filter_map` and `max` is the answer. O(n log n) |
| `outlier_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<i32, i32>` of counts, the sum as `iter().sum::<i32>()`, `if let Some(&c) = cnt.get(&half)`, and the answer kept from `i32::MIN` with `ans.max(x)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples and three
more (the smallest array, an outlier equal to the sum, and every value
the same but one), on one line; then `10^5` values from -1000 to 1000,
the constraints' most (specials in pairs `v` and `-v` with an outlier
planted, the same with an odd count of specials, and 0s with one -1000,
the outlier), on one line; then 2000 random arrays of 3 to 30 values
with an outlier planted, from `-top` to `top`, a top of 0 to 20, folded
into a sum and a checksum. `outlier.py` mirrors the ★ arm, and its
output is byte-identical.

```
[10, 4, 5, 9, 6, -7]
[1000, 999, -1000]
2000 random arrays: sum 8821, checksum 308136891
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of places, one taken as the outlier and the
other as the sum, kept when the values at all the other places add up
to the sum; the largest outlier kept. It draws 2000 random arrays of 3
to 8 values from `-top` to `top`, a top of 0 to 10, each with an
outlier planted, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | one of the values, and no less than the planted outlier |
| P3 | the array reversed: the same answer |
| P4 | every value doubled: twice the answer |
| P5 | 7 and -7 added to the array: an answer no less |
| P6 | each arm agrees with at least three of the other four |

P5 holds because the added pair leaves the specials' sum as it was, so
every outlier that worked still does. It prints `2000 arrays, sum 1430:
checksum 537894213, 60000 checks over 5 arms: 0 failures` under every
lane in Verification. A Python reading of the same arrays, the same
pairs of places, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M8 was first "the outlier taken as S - y, not S
- 2y" (`total - 2 * y` made `total - y` in the sums arm). It crashed
rather than failing a property: for some arrays no value is then found
at S - y, and the arm's closing `.max().unwrap()` meets `None`, which
both backends stop as an unwrap of `None`. It was replaced by "the
smallest outlier found taken, not the largest".

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a sum equal to the outlier taken from the outlier's own place | P1 23, P6 23 |
| M2 | ★: the smallest outlier kept, not the largest | P1 604, P2 337, P5 203, P6 604 |
| M3 | sorted: the values tried from the smallest up | P1 604, P2 337, P5 203, P6 604 |
| M4 | sorted: a sum equal to the outlier never taken, even twice over | P1 329, P2 325, P4 338, P5 2, P6 329 |
| M5 | tally: a sum equal to the outlier taken from the outlier's own place | P1 23, P6 23 |
| M6 | tally: the values tried from -1000 up | P1 604, P2 337, P5 203, P6 604 |
| M7 | sums: an outlier equal to the sum taken from the sum's own place | P1 23, P6 23 |
| M8 | sums: the smallest outlier found taken, not the largest | P1 604, P2 337, P5 203, P6 604 |
| M9 | solution: a sum equal to the outlier taken from the outlier's own place | P1 23, P6 23 |
| M10 | solution: the smallest kept, from i32.MIN | P1 2000, P2 2000, P4 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on `10^5` values from -1000 to 1000, the
constraints' most, with an outlier planted, drawn once; then 240
rounds, the r-th swapping two places and answering again, in all five
languages. Every implementation prints `240 rounds over 100000 values:
sum 240000, checksum 835751283`. Kāra, Rust and Go count in their own
hash maps, as the ★ arm does; C in a table of its own, open addressing,
grown at half full.

BENCHTAB

## Verification

All five arms print the same output as `outlier.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

Three arms of my own checked clean as written:
`counts.get(half).unwrap_or(0)`, `best.map_or(true, |b| x > b)`, an
`Array[i64, 2001]` from `[0; 2001]` indexed by `x + 1000`,
`(-1000..1001).rev()`, an `if` used as the right side of `>`, and a
`SortedMap` read inside the `filter_map` closure over its own `iter()`,
with a `match` arm `Some(k) if outlier != y or k >= 2`. The sorted arm,
written with Rust's `if let Ok(at) = sorted.binary_search(half)`, drew
E0200: Kāra's `binary_search` returns an `Option`. `karac fix` rewrote
it through `partition_point(|y| y <= half)`, taking `at - 1`, the last
equal value, as Rust's `Ok` names it, inside a block of its own; the
parentheses of `(a and b) or (c and d)` in that block came back
without them, which reads the same. In the bench, `let (mut nums, _) =
planted(..)` drew E0001, and `karac fix` wrote `let mut (nums, _) =
..`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 25 fixes; a second run found nothing left. `use
std::collections::HashMap;` became `struct Solution {}`; `Vec<i32>`
became `Vec[i32]`; `sum::<i32>()` became `sum()`; `HashMap<i32, i32>`
became `Map[i32, i32]` and `HashMap::new()` `Map.new()`; both `for &x
in &nums` became `for x in ref nums`; `i32::MIN` became `i32.MIN`; `if
let Some(&c) = cnt.get(&half)` became `if let Some(c) =
cnt.get(half).cloned()`; `||` became `or`; and in the glue `&Vec<i64>`
became `ref`, `|&x|` lost its `&`, `Solution::` became `Solution.` and
the closing `as i64` was dropped. `ans.max(x)` and `rest % 2 != 0`
passed as written.
