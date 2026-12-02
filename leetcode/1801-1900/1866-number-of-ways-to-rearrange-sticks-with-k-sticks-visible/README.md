# 1866. Number of Ways to Rearrange Sticks With K Sticks Visible

There are `n` uniquely-sized sticks whose lengths are the integers from
`1` to `n`. Arrange them so that exactly `k` sticks are visible from the
left. A stick is visible from the left if no longer stick stands to its
left. For example, in the arrangement `[1,3,2,5,4]` the sticks of
lengths `1`, `3` and `5` are visible. Given `n` and `k`, return the
number of such arrangements, modulo `10^9 + 7`.

```
n = 3,  k = 2     ->  3
n = 5,  k = 5     ->  1
n = 20, k = 11    ->  647427950
```

**Constraints:** `1 <= n <= 1000`, `1 <= k <= n`.

The arms are `fn rearrange_sticks(n: i64, k: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `rearrange_sticks.kara` ★ | one row of counts by sticks seen, the sticks added shortest last; the new shortest stick is seen only at the left end and hidden behind any of the taller ones, so each count takes the count one to its left, plus `i - 1` times itself. O(n k) time, O(k) space |
| `rearrange_sticks_table.kara` | the whole table of counts by sticks and sticks seen, by the stick at the right end: the tallest, seen, or any of the shorter ones, hidden. O(n k) time and space |
| `rearrange_sticks_memo.kara` | the same recurrence top-down, by recursion with the counts kept in a `Map` keyed by `(n, k)`. O(n k) |
| `rearrange_sticks_poly.kara` | the counts as the coefficients of the rising product `x (x + 1) .. (x + n - 1)`, multiplied in one factor at a time; these are the unsigned Stirling numbers of the first kind. O(n^2) |
| `rearrange_sticks_solution.kara` | a Rust solution as LeetCode's Rust users write it (the table over `usize` indices, with a `const MOD` in the method), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`3 1
647427950`); four edges, one stick, two with one seen, four with only
the tallest seen, 3!, and six with two seen (`1 1 6 274`); the
constraints' most, 1000 sticks all seen, one seen, 999! modulo `10^9 +
7`, and half seen (`the most: 1 756641425 761367694`); and 3000 random
cases of 1 to 12 sticks (`3000 random cases: checksum 54943505`).
`rearrange_sticks.py` mirrors the ★ arm, and its output is
byte-identical; Python's `itertools.permutations` over every order of up
to 8 sticks agrees with it on every `k`. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 9 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `n as usize, k as usize` to `n as i64, k as
i64`, as Kāra indexes with `i64`; `vec![vec![0i64; k + 1]; n + 1]` to
`Vec.filled(n + 1, Vec.filled(k + 1, 0))`; `(i as i64 - 1)` to
`(i - 1)`; and in the harness, `Solution::` to `Solution.` and an `as
i64` dropped. The method's `const MOD: i64 = 1_000_000_007;` and its
`1..=n` ranges are Kāra as they stand. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every order of the `n` sticks built place by place, each
stick taller than every one before it counted as seen, and the orders
with exactly `k` seen counted. It runs 2000 random cases of 1 to 7
sticks. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the counts over every number seen add up to every order, `n!` |
| P3 | every stick seen in only the one rising order, and one seen in `(n - 1)!` orders, the tallest first |
| P4 | by the shortest stick: seen at the left end, or hidden behind any of the `n - 1` others |
| P5 | from two sticks on, the orders with an even number seen and with an odd number seen are as many |
| P6 | the ★ arm's answer |

As first written P4 asked for the count of `n - 1` sticks with `k` seen
also when `k` was `n`, outside the constraints, and the poly arm stopped
on an index past the end of its product; P4 now asks only within `1 <= k
<= n`. All 60,000 checks pass on every arm: `2000 cases: checksum
701913913, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a new stick hidden in `i` ways, not `i - 1` | P1 1228, P2 1724, P3 1724, P4 1228, P5 1724, P6 4912 |
| M2 | ★: the row updated left to right, so each count reads one already moved on | P1 1272, P2 1724, P3 1724, P4 1272, P5 1724, P6 5088 |
| M3 | table: the count with every stick seen never filled | P1 2000, P2 2000, P3 2000, P4 276, P6 2000 |
| M4 | table: a stick hidden in `i - 2` ways | P1 1228, P2 1724, P3 1724, P4 907, P5 265, P6 1228 |
| M5 | memo: `n` sticks all seen counted `n` ways, not 1 | P1 1272, P2 1724, P3 1724, P4 496, P5 1428, P6 1272 |
| M6 | memo: the last stick hidden in `n` ways, not `n - 1` | P1 1228, P2 1724, P3 1724, P4 1228, P5 1724, P6 1228 |
| M7 | poly: each factor's constant one too large, `x + c + 1` | P1 1228, P2 1724, P3 1724, P4 1228, P5 1724, P6 1228 |
| M8 | poly: each factor's `x` doubled | P1 2000, P2 2000, P3 2000, P4 1548, P5 265, P6 2000 |
| M9 | solution: the count with every stick seen never filled | P1 2000, P2 2000, P3 2000, P4 276, P6 2000 |
| M10 | solution: the table started at one stick, before any is placed | P1 2000, P2 2000, P3 2000, P4 276, P6 2000 |

## Benchmarks

The bench makes 600 calls of the ★ arm, each call's `n` from 500 to 1000
and `k` from 1 to `n` drawn from the checksum so far. It checks clean as
first written. Every implementation prints `600 calls: checksum
133978973`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.28 s, a little ahead of Rust's 0.32 s (0.34 s with overflow
checks on) and level with Go's 0.29 s; C takes 0.20 s and Python 17.4 s.
