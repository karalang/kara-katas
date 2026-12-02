# 3020. Find the Maximum Number of Elements in Subset

You are given an array of **positive** integers `nums`.

You need to select a subset of `nums` which satisfies the following
condition:

- You can place the selected elements in a **0-indexed** array such
  that it follows the pattern: `[x, x^2, x^4, ..., x^(k/2), x^k,
  x^(k/2), ..., x^4, x^2, x]` (**Note** that `k` can be any
  **non-negative** power of `2`). For example, `[2, 4, 16, 4, 2]` and
  `[3, 9, 3]` follow the pattern while `[2, 4, 8, 4, 2]` does not.

Return *the **maximum** number of elements in a subset that satisfies
these conditions.*

```
nums = [5, 4, 1, 2, 2]  ->  3
nums = [1, 3, 2, 4]     ->  1
```

**Constraints:** `2 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`.

Every value but the top is used twice, and 1 squares to itself, so the
1s make a pattern of any odd length.

## Approaches

| file | mechanism |
|---|---|
| `subset.kara` ★ | counts in a `Map[i64, i64]`; from each value above 1, squaring while two copies are there, the top taken from one copy, or, when the next square is missing, the last pair given up to one; the 1s any odd number. O(n log log M) |
| `subset_sorted.kara` | no map: the values sorted, each value's count the width of its run between two `partition_point`s, and the chain squared from every distinct value. O(n log n) |
| `subset_down.kara` | largest first over a `SortedMap` of counts with `iter().rev()`: each value's longest pattern from its own is one, or two more than its square's when it has two copies and the square is there, kept in a `Map`. O(n log n) |
| `subset_roots.kara` | chain by chain from its root, a value that is not the square of another present, found with `isqrt` and a `Set`; the chain's counts listed once and every starting place tried with `take_while`. O(n log n) |
| `subset_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap<i64, i32>` of counts by `entry().or_insert(0)`, `while let Some(&c) = cnt.get(&v)` squaring each value, and one pair given up when the chain ran out, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
values, LeetCode's most, all 1, and the longest chain below 10^9, 2 4
16 256 65536, each twice but the top, among 10^9s; then the sizes' sum
and a checksum over 20000 random arrays of 2 to 30 values from a pool
of squares, powers and strays. `subset.py` mirrors the ★ arm and its
output is byte-identical.

```
3 1
99999 9
20000 random arrays: 72652 elements, checksum 353382954
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subset of `nums`, by bitmask, laid out sorted and
checked against the pattern its smallest value and its size call for,
and the largest that fits kept. It draws 2000 random arrays of 2 to 10
values from the same pool, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `nums` reversed: the same answer |
| P3 | every value squared, when all are below 31623: the same answer |
| P4 | a 7 added, which nothing squares to or from: the same answer |
| P5 | 1 <= the answer <= n, and odd |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, elements 3428: checksum
113569189, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same arrays gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a chain that runs out keeping its last pair | P1 879, P3 22, P5 879, P6 879 |
| M2 | ★: two copies taken as the top | P1 369, P6 369 |
| M3 | sorted: the 1s taken in an even number too | P1 223, P5 223, P6 223 |
| M4 | sorted: one copy enough for a pair | P1 735, P5 40, P6 735 |
| M5 | down: one copy enough for a pair | P1 735, P5 40, P6 735 |
| M6 | down: the 1s all taken | P1 223, P5 223, P6 223 |
| M7 | roots: a chain that runs out counting a top it lacks | P1 936, P5 31, P6 936 |
| M8 | roots: a square never a root | P1 100, P3 373, P6 100 |
| M9 | solution: no pair given up when the chain runs out | P1 936, P5 936, P6 936 |
| M10 | solution: a pair counted once | P1 508, P5 302, P6 508 |

## Benchmarks

The bench draws 50 arrays of 10^5 values, LeetCode's most, each a
random base up to 2000 or, one time in four, its square, all first,
then answers each 3 times by the ★ arm in all five languages, every
answer folded into the checksum. Every implementation prints `50 arrays
of 100000 values, 3 rounds: checksum 110452702`. C has no hash map, so
its twin writes out a small open-addressing table; the others use their
standard one.

BENCHTAB

## Verification

All five arms print the same output as `subset.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`. The arms walk a `Map`, but each takes the largest over the
walk, so its order changes nothing they print.

## Writing it

The four arms of my own checked clean as written:
`counts.get(x).cloned().unwrap_or(0) + 1`, a `loop` with two `break`s,
`sorted.partition_point(|x| x <= v)`, `for (x, c) in
counts.iter().rev()` on a `SortedMap`, `*counts.entry(x).or_insert(0)
+= 1`, `counts.keys().cloned().collect()` into a `Set`, `x.isqrt()`,
and `chain[start..].iter().take_while(|k| k >= 2).count()`.

LeetCode's Rust template took 29 `karac fix` edits in one run, the
wrapper included: the `use std::collections::HashMap` line went, as
`Map` is in the prelude, and `HashMap<..>` became `Map[..]`; `struct
Solution {}` came for the `impl`; `Vec<..>` became `Vec[..]`; `for &x
in &nums` became `for x in ref nums`, and the `x as i64` inside
`entry` went as lossless; the `&` on `cnt.get(&1)`, `cnt.get(&v)` and
`contains_key(&v)` went; `Some(&c)` lost its `&` in the `match` and,
in the `while let`, became `Some(c)` with `.cloned()` on the lookup;
`!` became `not`; `let mut t = 0` took `: i32`; the `&Vec<i64>`
parameter became `ref Vec[i64]`, the `|&x|` lost its `&`, `Solution::`
took `.`, and the final `as i64` went.
