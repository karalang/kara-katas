# 3017. Count the Number of Houses at a Certain Distance II

You are given three **positive** integers `n`, `x`, and `y`.

In a city, there exist houses numbered `1` to `n` connected by `n`
streets. There is a street connecting the house numbered `i` with the
house numbered `i + 1` for all `1 <= i <= n - 1`. An additional street
connects the house numbered `x` with the house numbered `y`.

For each `k`, such that `1 <= k <= n`, you need to find the number of
**pairs of houses** `(house1, house2)` such that the **minimum** number
of streets that need to be traveled to reach `house2` from `house1` is
`k`.

Return *a **1-indexed** array* `result` *of length* `n` *where*
`result[k]` *represents the **total** number of pairs of houses such
that the **minimum** streets required to reach one house from the other
is* `k`.

**Note** that `x` and `y` can be **equal**.

```
n = 3, x = 1, y = 3  ->  [6, 0, 0]
n = 5, x = 2, y = 4  ->  [10, 8, 2, 0, 0]
n = 4, x = 1, y = 1  ->  [6, 4, 2, 0]
```

**Constraints:** `2 <= n <= 10^5`; `1 <= x, y <= n`.

The same problem as 3015 with `n` up to 10^5, so every arm here is
linear or close to it.

## Approaches

| file | mechanism |
|---|---|
| `houses.kara` ★ | with x <= y the street is a cycle of the houses x to y, l of them, with a tail of x - 1 houses off x and one of n - y off y. From each house the distances to the others fall into a few runs, each added at once to a difference array: the houses along its own tail, the cycle seen from the house or from the end its tail hangs off, and the far tail across the extra street. O(n) |
| `houses_pieces.kara` | by pieces rather than by house: within a tail of t houses, distance k joins t - k pairs; within the cycle each house sees the same spread; a tail house q deep sees the cycle's spread moved q along; and the two tails meet across the extra street, one run per house of the first. O(n) |
| `houses_earlier.kara` | each house against only the houses before it, every pair counted for both orders: a cycle house sees the cycle houses before it, near ones along and far ones back round, then the tail off x beyond them; the differences summed with `scan`. O(n) |
| `houses_spread.kara` | the distance from house i to house j, the least of the three ways, is piecewise linear in j: the corners are 1, x, y, n, i and where two of the ways cross, and between corners a run that slopes all the way is added at once, anything else house by house. O(n) corners in all, and the corners leave no run that bends (see Mutation testing) |
| `houses_solution.kara` | a Rust solution as LeetCode's Rust users write it: one `vec![0i64; n]` of differences, seven updates per house from `min`, `max` and `abs` of its place against x and y, and a running sum, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's three examples; 10^5
houses, LeetCode's most, with the extra street closing them into a
ring, and with one from house 50000 to itself, each shown by its first
three counts, three counts at its far end, and their sum; then the
counts' sum and a checksum over 2000 random streets of 2 to 200 houses.
`houses.py` mirrors the ★ arm and its output is byte-identical; it also
matches 3015's pairwise count on every street of 2 to 30 houses.

```
[6, 0, 0] [10, 8, 2, 0, 0] [6, 4, 2, 0]
[200000, 200000, 200000] [200000, 100000, 0] 9999900000
[199998, 199996, 199994] [4, 2, 0] 9999900000
2000 random streets: 26518718 pairs, checksum 944599973
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally, as in 3015: for every ordered pair of different houses,
every walk from the first to the second that passes no house twice, and
the fewest streets of any counted under that number. It draws 2000
random streets of 2 to 8 houses, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | x and y swapped: the same counts |
| P3 | the houses numbered from the other end: the same counts |
| P4 | n counts, summing to n * (n - 1) |
| P5 | the count at 1 is twice the streets: n - 1, and the extra one when it joins two houses not already side by side |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 streets, pairs 49444: checksum 447471408,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same streets gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. A first M8, every run taken as straight without
the check, was not killed: the corners leave no run that bends on these
streets, so the house-by-house branch never runs. It is replaced by an
edit to the straight run itself.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the cycle seen from a tail missing its near end | P1 1678, P4 1678, P5 1678, P6 1678 |
| M2 | ★: the far tail reached without the extra street | P1 464, P6 464 |
| M3 | pieces: a tail one house short within itself | P1 1115, P4 1115, P5 557, P6 1115 |
| M4 | pieces: an even cycle counting its far house twice | P1 1002, P4 1002, P5 684, P6 1002 |
| M5 | earlier: a cycle house never seeing x round the back | P1 848, P4 848, P5 848, P6 848 |
| M6 | earlier: a house after the cycle seeing y one street off | P1 1170, P3 1478, P5 1170, P6 1170 |
| M7 | spread: the last house never counted as a corner | P1 2000, P3 585, P4 2000, P5 2000, P6 2000 |
| M8 | spread: a straight run reaching one house too far | P1 853, P3 469, P4 853, P6 853 |
| M9 | solution: the cycle halves both rounded down | P1 1002, P4 1002, P5 684, P6 1002 |
| M10 | solution: the running sum started one late | P1 2000, P4 2000, P6 2000 |

## Benchmarks

The bench draws 20 random extra streets on 10^5 houses, LeetCode's
most, all first, then answers each 3 times by the ★ arm in all five
languages, every count folded into the checksum. Every implementation
prints `20 streets of 100000 houses, 3 rounds: checksum 335251294`.

BENCHTAB

## Verification

All five arms print the same output as `houses.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

Three arms of my own checked clean as written: a helper `add(mut diff,
lo, hi, times)` on a `mut ref Vec[i64]`, `for t in [a, b]` over a list
literal, a `Vec[(i64, i64)]` built by `map` with an `if` in the tuple,
and `corners.windows(2).into_iter()` with `sort` and `dedup`. The
earlier arm summed its differences as Rust does, `scan(0, |run, d| {
*run += d; Some(*run) })`; the check refused the write through `*run`
(E0200), since Kāra's `scan` takes the state by value and returns
`Some((next_state, item))`, and `karac fix` rewrote the closure to `{
let run = run + d; Some((run, run)) }`.

LeetCode's Rust template took 9 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![0i64; n as usize]` became `Vec.filled(n, 0)`,
and `Solution::` took `.`. The `as usize` indices, `for i in 1..=n` and
`for i in 1..n as usize` passed as written.
