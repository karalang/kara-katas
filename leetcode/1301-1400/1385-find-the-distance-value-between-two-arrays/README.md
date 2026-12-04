# 1385. Find the Distance Value Between Two Arrays

Given two integer arrays `arr1` and `arr2`, and the integer `d`, return
the distance value between the two arrays.

The distance value is defined as the number of elements `arr1[i]` such
that there is not any element `arr2[j]` where `|arr1[i] - arr2[j]| <=
d`.

```
arr1 = [4,5,8],     arr2 = [10,9,1,8],            d = 2  ->  2
arr1 = [1,4,2,3],   arr2 = [-4,-3,6,10,20,30],    d = 3  ->  2
arr1 = [2,1,100,3], arr2 = [-5,-2,10,-3,7],       d = 6  ->  1
```

**Constraints:** `1 <= arr1.length, arr2.length <= 500`, `-1000 <=
arr1[i], arr2[j] <= 1000`, and `0 <= d <= 100`.

Each arm is `fn find_the_distance_value(arr1: Vec[i32], arr2: Vec[i32],
d: i32) -> i32`.

## Approaches

| file | mechanism |
|---|---|
| `find_the_distance_value.kara` ★ | `arr2` sorted once; for each value x of `arr1`, `partition_point` finds the first value of `arr2` at least x - d, and x counts when there is none or it is past x + d. O((n + m) log m) |
| `find_the_distance_value_brute.kara` | each value of `arr1` against every value of `arr2`, with `all` and `abs`. O(n m) |
| `find_the_distance_value_sweep.kara` | both arrays sorted, then one pointer into `arr2` that only moves forward, past the values below x - d, as x rises. O(n log n + m log m) |
| `find_the_distance_value_prefix.kara` | how many values of `arr2` lie at or below each value from -1000 - d to 1000 + d, as a prefix sum over a count of each value; x counts when as many lie at or below x + d as at or below x - d - 1. O(n + m + d) |
| `find_the_distance_value_solution.kara` | a Rust solution as LeetCode's Rust users write it (`filter` with `\|&&a\|`, `all` with `\|&b\|`, and `count() as i32`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 3 lines: LeetCode's three examples, d = 0 with
a value in both arrays, every value far apart, and the constraints'
ends, -1000 and 1000, 100 apart (`2 2 1 2 2 0`); the constraints' most,
500 values in each array from -1000 to 1000, at d 0, 1, 10, 50 and 100
(`500 by 500 at five d: 613 in all, checksum 64040848`); and 2000 random
pairs of 1 to 60 values, half from -1000 to 1000 and half from -30 to 30
so that many lie close, at d from 0 to 100 (`2000 random pairs: 11631 in
all, checksum 844473070`). `find_the_distance_value.py` mirrors the ★
arm, and its output is byte-identical. Every arm gives the same output
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the four Kāra arms check clean as first written. The Rust
solution takes one round of 7 fixes by `karac fix`'s count, from 5
errors: `struct Solution;` to `struct Solution {}`, each `Vec<i32>` to
`Vec[i32]`, and the patterns `|&&a|` and `|&b|` to `|a|` and `|b|`;
`count() as i32` stays, since `count` gives an `i64`. Its output matches
on the first run. In the differential, `cases.push(([4, 5, 8], [10, 9,
1, 8], 2))` into a `Vec[(Vec[i32], Vec[i32], i32)]` was refused when this kata was written, as `found '(Vec[i32], Vec[i32], i64)'`: the list literals
sent the tuple to its slot element by element, and the `2` beside them
kept its default type. Main has since accepted it: it checks at kara 3616b9111c. `karac fix`
dropped one cast there, `d as i64` in the checksum, which widens
implicitly.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each value of `arr1` against every value of `arr2`, with the
gap taken as the larger less the smaller. LeetCode's three examples and
2000 pairs of 1 to 12 values, half from -900 to 900 at d up to 99 and
half from -10 to 10 at d up to 9, so that d often decides; the room left
inside the constraints is for P2's shift and P4's wider d. Every case is
drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | both arrays moved up by 37: the same |
| P3 | both arrays negated: the same |
| P4 | d one larger: no more |
| P5 | `arr1` written twice: twice as many |
| P6 | the ★ arm's answer |

All 60,090 checks pass on every arm: `2003 pairs: checksum 81953149,
60090 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, reading the
statement literally, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the search passes a value at exactly x - d | P1 208, P3 248, P6 832 |
| M2 | ★: a value at exactly x + d taken as far | P1 217, P3 248, P6 868 |
| M3 | brute: the gap without `abs`, so only the values below x are looked at | P1 1209, P3 896, P6 1209 |
| M4 | brute: `any` for `all`, so x counts when some value is far | P1 1489, P6 1489 |
| M5 | sweep: `arr1` left unsorted under the pointer that only moves forward | P1 1069, P3 999, P5 606, P6 1069 |
| M6 | sweep: the pointer passes every value below x, not below x - d | P1 930, P3 1068, P6 930 |
| M7 | prefix: the values below x - d counted up to x - d, so one at x - d is missed | P1 208, P3 248, P6 208 |
| M8 | prefix: the values up to x + d - 1, so one at x + d is missed | P1 217, P3 248, P6 217 |
| M9 | solution: a gap of exactly d taken as far | P1 338, P6 338 |
| M10 | solution: the filter negated, so the near values are counted | P1 1868, P4 295, P6 1868 |

P1 and P6 kill all ten, P3 seven, P4 and P5 one each, and P2 none.
Negating both arrays (P3) swaps which side of x a value lies on, so it
catches every edit that treats the two sides differently: one edge at
x - d (M1, M7) or at x + d (M2, M8), the values below x alone (M3), and
the pointers that pass values on one side (M5, M6); M4 and M9 are the
same on both sides, and M10 counts exactly the values the true arm
leaves out, on either. A wider d (P4) catches only M10, whose count of
near values grows with d where every other edit's count of far ones
still shrinks. `arr1` written twice (P5) doubles every count that judges
each value on its own, and only M5 does not: the copy starts with the
pointer already at the end. No edit depends on where the values lie,
only on their gaps, so moving both arrays (P2) catches none.

## Benchmarks

The bench draws 500 values in each array, the constraints' most, from
-1000 to 1000, once. Then 40000 rounds, each giving one value of each
array a new value and asking the ★ arm at a new d from 0 to 100, all
drawn from the checksum so far. Every implementation prints `40000
rounds over 500 by 500 values: checksum 264034139`. The work is a copy
and sort of `arr2` and 500 binary searches, a round. The Rust function
takes slices, as the Kāra one borrows its `Vec`s, and uses `sort` and
`partition_point`; C sorts with `qsort` and searches with its own loop;
Go uses `sort.Slice` and `sort.Search`; Python uses `sorted` and
`bisect_left`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.31 s against Rust's 0.62 s (0.50 s with overflow checks on), C's 2.47 s and Go's 2.85 s; Python takes 5.8 s.
