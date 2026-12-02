# 3154. Find Number of Ways to Reach the K-th Stair

You are given a non-negative integer `k`. There exists a staircase with
an infinite number of stairs, with the lowest stair numbered 0. Alice
has an integer `jump`, with an initial value of 0. She starts on stair
1 and wants to reach stair `k` using any number of operations. If she
is on stair `i`, in one operation she can: go down to stair `i - 1`
(this operation cannot be used consecutively or on stair 0); or go up
to stair `i + 2^jump`, after which `jump` becomes `jump + 1`. Return the
total number of ways Alice can reach stair `k`. Alice may reach stair
`k` and perform some operations to reach stair `k` again.

```
k = 0  ->  2
k = 1  ->  4
```

**Constraints:** `0 <= k <= 10^9`.

## Approaches

After `j` ups Alice has climbed `1 + 2 + ... + 2^(j-1)`, so she stands
on `2^j` less one for each down. A way that ends on `k` after `j` ups
has therefore taken exactly `m = 2^j - k` downs, and since no two downs
are adjacent they sit in `m` of the `j + 1` gaps around the ups:
`C(j + 1, m)` ways. Only `j` up to about `log k` can bring `2^j` within
`j + 1` of `k`.

| file | mechanism |
|---|---|
| `stair.kara` ★ | every `j` to 31 tried, and `C(j + 1, 2^j - k)` read from a table of Pascal's triangle built to row 32. O(log^2 k) |
| `stair_product.kara` | the same count, each binomial built on the spot as the running product `c (n - i) / (i + 1)`; the ups stop once even `j + 1` downs leave `2^j` above `k`. O(log^2 k) |
| `stair_steps.kara` | the paths counted forward, operation by operation, by ups taken, downs taken and whether the last was a down; a state standing on `k` is one way, and a state more than one above `k` is dropped. O(log^2 k) |
| `stair_memo.kara` | the walk itself searched from stair 1 by stair, next jump and whether a down may come, nothing above `k + 1` entered, each state's count kept in a `Map` by an encoded key. O(log^2 k) states |
| `stair_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `dfs` nested in the method, memoised in a `HashMap` keyed by the tuple of stair, last move and jump; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; every
stair from 0 to 3000, the ways summed and folded into a checksum; then
every stair up to 10^9, the constraints' most, that a path can end on
at all (`2^j - m` with `m` at most `j + 1`), folded into a checksum, and
the ways to 10^9 itself. `stair.py` mirrors the ★ arm, and its output is
byte-identical.

```
2 4
stairs 0 to 3000: 8190 ways, checksum 210585172
495 reachable stairs: checksum 895529815; 0 ways to 10^9
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every sequence of operations is walked from stair 1
with jump 0, a down allowed only off a stair above 0 and never right
after another down, an up climbing `2^jump` and raising `jump`, and
every sequence that stands on `k` counted. The walk stops at 8 ups: by
then a path is past stair `2^8 - 9 = 247` and its next down cannot
bring it back under 100. It draws 2000 random stairs, half of 0 to 100
and half of the `2^j - m` that a path can end on, all before any arm
answers.

| | property |
|---|---|
| P1 | the ways are the literal reading's |
| P2 | some ways exactly when `k` is `2^j - m` for some `j` and `m` at most `j + 1` |
| P3 | past stair 4, on a stair that has ways: `2^j` more, one up further, has the ways of `k` and of `k + 1` together |
| P4 | past stair 8, on a stair that has ways: `2^j - (j + 1 - m)`, the downs mirrored, has the same ways |
| P5 | past stair 8: the stairs of `k`'s row, `2^j - m` for every `m` to `j + 1`, have `2^(j + 1)` ways together |
| P6 | each arm agrees with at least three of the other four |

Here `j` is the fewest ups that reach `k` or above and `m = 2^j - k`.
P3 to P5 hold only where one `j` alone reaches `k`: stair 4, for one,
is both `2^2` and `2^3 - 4`, so its ways are 2 where its mirror, stair
8, has 1. A first draft of P4 that applied past stair 4 failed on
exactly that pair in every arm and was moved past stair 8.

The differential prints `2000 stairs, 8811 ways in all: checksum
857062772, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same stairs, the same walk to 8
ups, gives the same sum and checksum. On a failure it prints the first
ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the downs allowed only into j of the j + 1 gaps | P1 336, P2 159, P4 112, P5 1423, P6 336 |
| M2 | ★: each row of the triangle built one entry short | P1 883, P3 100, P4 451, P5 1423, P6 883 |
| M3 | product: each factor of the binomial one too small | P1 1124, P2 159, P4 563, P5 1423, P6 1124 |
| M4 | product: the ups stopped at the last count that can still reach k | P1 336, P2 159, P4 112, P5 1423, P6 336 |
| M5 | steps: a down allowed right after a down | P1 879, P3 594, P4 663, P5 1423, P6 879 |
| M6 | steps: the stair just above k dropped | P1 1124, P2 159, P4 563, P5 1423, P6 1124 |
| M7 | memo: the key blind to whether a down may come | P1 879, P3 594, P4 663, P5 1423, P6 879 |
| M8 | memo: a down raising the next jump | P1 1382, P2 402, P3 1157, P4 513, P5 1423, P6 1382 |
| M9 | solution: a path that ends on a down not counted | P1 1124, P2 159, P4 563, P5 1423, P6 1124 |
| M10 | solution: no down allowed after an up | P1 1124, P2 594, P3 139, P4 203, P5 1423, P6 1124 |

## Benchmarks

The bench runs the ★ arm on 20000 stairs up to 10^9, the constraints'
most, half a stair that a path can end on and half any stair, all drawn
before any is answered, each answered 6 rounds over, in all five
languages. Every implementation prints `20000 stairs, 6 rounds:
139273093614 ways, checksum 258661004`.

BENCHTAB

## Verification

All five arms print the same output as `stair.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm and the differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 20 fixes; a second run found nothing left. The `dfs`
nested in the method was hoisted to the top level, ahead of a new
`struct Solution {}`, and the `use std::collections::HashMap;` line was
dropped; its `&mut HashMap<(i32, i32, i32), i32>` parameter became `mut
ref Map[(i32, i32, i32), i32]`, and each `f` passed on became `mut f`;
`if let Some(&v) = f.get(&(i, j, jump))` became `if let Some(v) =
f.get((i, j, jump)).cloned()`; `let mut ans = if i == k { 1 } else { 0
}` gained an `: i32`; `&&` became `and`; `HashMap::new()` became
`Map.new()` and `&mut f` became `mut f`; and in the glue `Solution::`
became `Solution.` and the `as i64` on the result was dropped. The `k
as i32` was kept as written.
