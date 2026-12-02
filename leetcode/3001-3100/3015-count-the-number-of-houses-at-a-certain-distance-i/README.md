# 3015. Count the Number of Houses at a Certain Distance I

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

**Constraints:** `2 <= n <= 100`; `1 <= x, y <= n`.

## Approaches

| file | mechanism |
|---|---|
| `houses.kara` ★ | every pair i < j, the shortest way the least of three: along the street, across the extra street from x to y, or across it from y to x, and each pair counted twice, once for each order. O(n^2) |
| `houses_bfs.kara` | a breadth-first search from every house over an adjacency list `Vec[Vec[i64]]` on a `VecDeque`, each house's distance counted when first reached. O(n^2) |
| `houses_floyd.kara` | Floyd-Warshall on an n by n `Vec[Vec[i64]]`, then every ordered pair counted. O(n^3) |
| `houses_levels.kara` | level by level from every house, the frontier a `Vec` rebuilt from each house's neighbours, worked out where they are needed, with a `Vec[bool]` of houses already reached; each level's size is the count at its distance. O(n^2) |
| `houses_solution.kara` | a Rust solution as LeetCode's Rust users write it: the street's ends put in order as `usize`s, every pair taking the shorter of `j - i` and `i.abs_diff(x) + 1 + j.abs_diff(y)` into a `vec![0; n]`, carried to Kāra by `karac fix` and one edit by hand (see Writing it) |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100
houses, LeetCode's most, with the extra street closing them into a
ring and with one from house 50 to itself, each shown by its first four
counts and their sum; then the counts' sum and a checksum over 2000
random streets of 2 to 40 houses. `houses.py` mirrors the ★ arm and its
output is byte-identical.

```
[6, 0, 0] [10, 8, 2, 0, 0] [6, 4, 2, 0]
[200, 200, 200, 200] 9900 [198, 196, 194, 192] 9900
2000 random streets: 1094052 pairs, checksum 844649239
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every ordered pair of different houses, every walk
from the first to the second that passes no house twice, over the
street to each neighbour and the extra street from x to y, and the
fewest streets of any counted under that number. It draws 2000 random
streets of 2 to 8 houses, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | x and y swapped: the same counts |
| P3 | the houses numbered from the other end: the same counts |
| P4 | n counts, summing to n * (n - 1) |
| P5 | the count at 1 is twice the streets: n - 1, and the extra one when it joins two houses not already side by side |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 streets, pairs 47716: checksum 694662891,
60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same streets gives the
same sum and checksum. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M2 is killed by a crash under both: a pair at
both ends of the extra street comes to 0 streets, and `result[d - 1]` is
out of bounds.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the extra street taken only from x towards y | P1 412, P2 851, P3 851, P5 412, P6 412 |
| M2 | ★: the extra street costing nothing | killed under both: runtime error: index out of bounds |
| M3 | bfs: the extra street one way only | P1 851, P5 851, P6 851 |
| M4 | bfs: a house reached again counted again | P1 997, P4 997, P5 681, P6 997 |
| M5 | floyd: the last house never a midpoint | P1 124, P3 129, P6 124 |
| M6 | floyd: the walk back from each house left unset | P1 1842, P5 1842, P6 1842 |
| M7 | levels: the street back towards house 1 never taken | P1 1692, P3 906, P4 1290, P5 1692, P6 1692 |
| M8 | levels: a house counted at the level after its own | P1 2000, P4 2000, P5 1871, P6 2000 |
| M9 | solution: the ends of the extra street left in the given order | P1 412, P2 851, P3 851, P5 412, P6 412 |
| M10 | solution: each pair counted once | P1 2000, P4 2000, P5 2000, P6 2000 |

## Benchmarks

The bench draws 2000 random extra streets on 100 houses, LeetCode's
most, all first, then answers each 5 times by the ★ arm in all five
languages, every count folded into the checksum. Every implementation
prints `2000 streets of 100 houses, 5 rounds: checksum 641455271`.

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

Three arms of my own checked clean as written: `(x - i).abs()` chained
through `min`, a `Vec.filled(n, Vec.new())` adjacency list read by
`while let Some(at) = queue.pop_front()`, and Floyd-Warshall on
`Vec.filled(n, Vec.filled(n, n))`. The levels arm started its frontier
as Rust's `vec![start]`; the check warned that `vec![..]` is
deprecated, and `karac fix` made it the list literal `[start]`.

LeetCode's Rust template took 10 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]`; `vec![0; n]` became `Vec.filled(n, 0)`; the `as
usize` casts became `as i64`, and `Solution::` took `.`. That left one
error with no machine fix: on an `i64`, `abs_diff` gives a `u64`, as
Rust's does, so the `usize` arithmetic that was `(j - i).min(i.abs_diff(x)
+ 1 + j.abs_diff(y))` became an `i64` meeting a `u64`, refused E0200
("`min` expects an argument of type `i64`, got `u64`"). Fed back, it
took `as i64` on the sum by hand. The fix that made the `i64`s could
carry the cast itself; that gap is noted for a compiler fix. The
wrapper's `.into_iter().map(|c| c as i64).collect()` passed as written.
