# 3117. Minimum Sum of Values by Dividing Array

You are given two arrays `nums` and `andValues` of length `n` and `m`
respectively. The **value** of an array is its last element.

Divide `nums` into `m` disjoint contiguous subarrays such that for the
`i`-th subarray `[l_i, r_i]`, the bitwise AND of its elements equals
`andValues[i]`. Return the **minimum** possible sum of the values of
the `m` subarrays, or -1 if no such division exists.

```
nums = [1,4,3,3,2],     andValues = [0,3,3,2]  ->  12
nums = [2,3,5,7,7,7,5], andValues = [0,7,5]    ->  17
nums = [1,2,3,4],       andValues = [2]        ->  -1
```

**Constraints:** `1 <= n <= 10^4`; `1 <= m <= min(n, 10)`; `1 <=
nums[i] < 10^5`; `0 <= andValues[j] < 10^5`.

## Approaches

A running AND only loses bits, so a piece that has lost a bit its
target needs can never meet it, and for a fixed piece and place only
about log(max) different running ANDs ever occur.

| file | mechanism |
|---|---|
| `split.kara` ★ | a recursive search over (place, piece, AND so far), memoized in a `Map`: the open piece either takes the value and goes on, or, when its AND is the target, ends there and pays the value. O(n m log max) |
| `split_forward.kara` | the same states pushed forward a value at a time: a `Map` from (piece, AND so far) to the cheapest finished sum. O(n m log max) |
| `split_table.kara` | a table of the cheapest cut of the first i values into j pieces, each piece grown leftwards from its last value until its AND drops a needed bit. O(n^2 m) at worst |
| `split_ranges.kara` | the good starts for a piece ending at `i - 1` form one run; two binary searches over a sparse table of ANDs find it, and a sparse table of minima over the previous layer answers the cheapest start. O(n m log n) |
| `split_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `fn dfs` over `(usize, usize, i32)` with a `HashMap` memo and `i32::MAX / 2` for no way; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a
planted split of 3000 values into 10 pieces; then 4000 planted splits
of 2 to 40 values into 1 to 6 pieces, the sums (or -1) summed and a
checksum. A planted split draws values, cuts them at random and takes
each piece's AND as its target; a quarter are then disturbed at one
place, which can make the answer -1 and can write a 0, below the
constraints' 1. `split.py` mirrors the ★ arm, and its output is
byte-identical.

```
12 17 -1
92
4000 planted splits: value sum 1297571, checksum 761972677
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every choice of `m - 1` cut places among the `n - 1`
gaps is formed, a choice kept when each piece's AND is its target, and
the cheapest sum of the pieces' last values wins; -1 when no choice is
kept. It draws 2000 planted splits of 1 to 9 values from 0 to 15 into
1 to 4 pieces, a quarter disturbed at one place, all before any arm
answers.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | bit 1024 set in every value and target: `1024 m` more, or still -1 |
| P3 | a sum is -1, or at least the last value and at least the targets' sum |
| P4 | one piece whose target is the AND of all: the last value |
| P5 | the array and the targets written twice: a sum no more than twice the sum, when there is one |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, value sum 25155: checksum
95057930, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading of the same arrays, every
`combinations` of cut places, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a piece ended while its AND still has extra bits | P1 226, P6 226 |
| M2 | ★: the dearer ending kept | P1 420, P5 494, P6 420 |
| M3 | ★: values left over after the last piece allowed | P1 563, P3 412, P4 1081, P5 108, P6 563 |
| M4 | forward: the next piece starts with the ended piece's AND | P1 1736, P4 2000, P6 1736 |
| M5 | forward: an ended piece pays its AND, not its last value | P1 1188, P3 663, P4 1571, P6 1188 |
| M6 | table: a piece pays its first value | P1 1268, P3 323, P4 1667, P6 1268 |
| M7 | table: the piece never takes its own last value | P1 1297, P3 9, P4 593, P6 1297 |
| M8 | ranges: a run of starts used even when none reaches the target | P1 128, P5 64, P6 128 |
| M9 | ranges: the piece's last value never paid | P1 1687, P2 1736, P3 1676, P4 1872, P6 1687 |
| M10 | solution: pruned when exactly enough values are left | P1 1736, P4 2000, P6 1736 |

## Benchmarks

The bench runs the ★ arm on 48 planted splits of 3000 values into 10
pieces, a quarter disturbed, built first, in all five languages, every
answer folded into the checksum. Each language memoizes in its own hash
map (`HashMap` in Rust, a `map` keyed by a struct in Go, a `dict` in
Python, a hand-written open-addressing table in C). Every
implementation prints `48 arrays of 3000 values in 10 pieces: checksum
2250178`.

BENCHTAB

## Verification

All five arms print the same output as `split.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ranges arm was first written with `let (mut a, mut b) = (0,
last);` twice; `karac check` names each `mut` inside the pattern with
E0001 and `karac fix` rewrote both as `let mut (a, b) = ..`. The ★
arm's memo parameter was first named `and`, which is a reserved word
in Kāra (`karac check` says so and offers `r#and`); it was renamed
`so_far`. The other two arms of my own and the differential checked
clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 50 fixes; a second run found nothing left. The nested
`fn dfs` was moved above `impl Solution` and `struct Solution {}`
added; the `use std::collections::HashMap` line was dropped,
`HashMap<(usize, usize, i32), i32>` became `Map[(i64, i64, i32), i32]`
and `HashMap::new()` `Map.new()`; `&mut HashMap<..>` became `mut ref
Map[..]` and the `memo` argument `mut memo`; `usize` became `i64`;
`i32::MAX` became `i32.MAX`; `if let Some(&v) = memo.get(&key)`
became `if let Some(v) = memo.get(key).cloned()`; `&nums` and
`&and_values` became plain `nums` and `and_values`; and in the glue
`&Vec<..>` became `ref Vec[..]`, `|&x|` became `|x|`, `Solution::`
became `Solution.`, and the `as i64` on the result was dropped.
