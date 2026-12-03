# 3202. Find the Maximum Length of Valid Subsequence II

You are given an integer array `nums` and a **positive** integer `k`. A
subsequence `sub` of `nums` with length `x` is called **valid** if it
satisfies:

`(sub[0] + sub[1]) % k == (sub[1] + sub[2]) % k == ... == (sub[x - 2] + sub[x - 1]) % k`

Return the length of the **longest valid** subsequence of `nums`.

```
nums = [1, 2, 3, 4, 5],     k = 2  ->  5
nums = [1, 4, 2, 3, 1, 4],  k = 3  ->  4
```

**Constraints:** `2 <= nums.length <= 10^3`, `1 <= nums[i] <= 10^7`,
`1 <= k <= 10^3`.

## Approaches

Neighbouring sums with one remainder `s` mean each value's residue is
`s` less the one before, so a valid subsequence uses one residue or two
that alternate. The arms differ in how they search those.

| file | mechanism |
|---|---|
| `valid.kara` ★ | `best[a][b]`, a `Vec.filled` table of k by k, the longest so far ending in residue `b` right after residue `a`; a value of residue `x` sets every `best[y][x]` from `best[x][y]`. O(n * k) |
| `valid_sums.kara` | each target remainder `s` in turn, with only k counts kept: `ending[r]` is the longest ending in residue `r`, and a value of residue `r` follows one of residue `(s - r) mod k`. O(k * n) |
| `valid_chains.kara` | `chains[i]`, a `Map` per index from sum remainder to the longest subsequence ending at `i` with that remainder; every earlier `j` is extended by the remainder of `nums[j] + nums[i]`, a pair being a chain of 2. O(n * n) |
| `valid_residues.kara` | the indices grouped by residue; one residue gives its whole group, and each pair of residues present is merged along the array, counting the switches between them. O(n * the residues present) |
| `valid_solution.kara` | a Rust solution as LeetCode's Rust users write it: `vec![vec![0; k]; k]` over `usize` residues, `f[x][y] = f[y][x] + 1` for each remainder `j`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and two
more (k of 1, and three equal values); three arrays of 1000 values, the
constraints' longest (of 1 to 10^7 with k of 1000, of 1 to 30 with k of
7, and counting up from 1 with k of 1000); then 1000 random arrays of 2
to 40 values, half of 1 to 10^7 with k of 1 to 1000 and half of 1 to 20
with k of 1 to 10, folded into a checksum. `valid.py` mirrors the ★
arm, and its output is byte-identical.

```
[5, 4, 2, 3]
[8, 177, 2]
1000 random arrays: length sum 6288, checksum 152442616
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subsequence of two or more values, one choice to
keep or drop each value, is kept when all its neighbouring sums leave
one remainder mod k, and the longest kept is the answer. It draws 2000
random arrays of 2 to 10 values, half of 1 to 5 * 10^6 with k of 1 to
500 and half of 1 to 20 with k of 1 to 6, all before any arm answers,
so that raised by k or doubled they stay inside the constraints.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | the array reversed: the same length |
| P3 | every value raised by k: the same length |
| P4 | every value and k doubled: the same length |
| P5 | between 2 and n, and at least the most values sharing a residue |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, length sum 6193: checksum
379952196, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays, every `combinations`
of the values tried from the longest down, gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a value extending its own residue's row | P1 1392, P5 979, P6 1392 |
| M2 | ★: residue 0 never paired | P1 451, P4 175, P5 326, P6 451 |
| M3 | sums: a value following residue s + r, not s - r | P1 439, P6 439 |
| M4 | sums: the last target sum never tried | P1 315, P4 315, P5 214, P6 315 |
| M5 | chains: a pair counted as one value | P1 2000, P5 1587, P6 2000 |
| M6 | chains: the value just before never extended | P1 912, P5 650, P6 912 |
| M7 | residues: the repeats counted, not the switches | P1 1392, P5 979, P6 1392 |
| M8 | residues: neighbouring residues never paired | P1 364, P5 160, P6 364 |
| M9 | solution: a residue extending its own row, not its partner's | P1 1392, P5 979, P6 1392 |
| M10 | solution: only sums divisible by k tried | P1 1349, P5 1114, P6 1349 |

## Benchmarks

The bench runs the ★ arm on 4 arrays of 1000 values of 1 to 10^7 with
k of 1000, the constraints' largest, all drawn before any is answered,
each answered 12 rounds over on a fresh table, in all five languages.
Every implementation prints `4 arrays of 1000 values with k of 1000, 12
rounds: length sum 396, checksum 580042064`.

BENCHTAB

## Verification

All five arms print the same output as `valid.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Three arms checked clean as written: the table and sums arms' indexing
by `v % k` and `(s - r + k) % k`, and the chains arm's
`Vec[Map[i64, i64]]` read with `get(s).unwrap_or(1)`. The residues arm
was first written with Rust's `let (mut i, mut j) = (0, 0)`; the check
refused it (E0001), and `karac fix` rewrote it to `let mut (i, j) = (0,
0)`, reporting 3 fixes for the one line. Its tuple of borrows, `let
(first, second) = (ref groups[..], ref groups[..])`, passed as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 16 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; `vec![vec![0;
k]; k]` became `Vec.filled(k, Vec.filled(k, 0i32))`; the two `as
usize` casts were refused (E0200: `usize` is for FFI, and sizes and
indices are `i64`) and became `k as i64` and a plain `x % k`; `ans`
was declared `i32`, since its literal kept the default `i64` (E0200,
design.md §8 Literals); and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&x|` lost its `&`, `Solution::` became `Solution.` and the
`as i64` on the result was dropped. The `as i32` casts were kept as
written.
