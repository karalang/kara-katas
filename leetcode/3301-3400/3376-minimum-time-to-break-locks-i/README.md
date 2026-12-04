# 3376. Minimum Time to Break Locks I

Bob must break `n` locks, the `i`-th of strength `strength[i]`, with a
sword whose energy starts at 0 and whose factor `x` starts at 1. Each
minute the energy grows by `x`. A lock breaks once the energy is at
least its strength; the energy then goes back to 0 and `x` grows by
`k`. Return the least number of minutes to break every lock, in any
order.

```
strength = [3,4,1], k = 1  ->  4
strength = [2,5,4], k = 2  ->  5
```

**Constraints:** `1 <= n <= 8`, `1 <= k <= 10`, `1 <= strength[i] <=
10^6`.

## Approaches

| file | mechanism |
|---|---|
| `locks.kara` ★ | a lock of strength `s` broken with factor `x` takes `ceil(s / x)` minutes, and the factor after `j` locks is `1 + jk`, so only the order matters; a table over the subsets of locks broken, each holding the least time to break them, the next lock's factor read from `mask.count_ones()`. O(2^n n) |
| `locks_backtrack.kara` | every order tried by backtracking: a lock not yet broken marked in a `mut ref Vec[bool]`, its minutes from `div_ceil`, the rest ordered by recursion, and the mark taken off again. O(n!) |
| `locks_perms.kara` | every order walked in lexicographic order by a next-permutation step of its own, ending in `order[i..].reverse()`; each order's minutes summed through `enumerate`, `(s + jk) / (1 + jk)` being the rounded-up quotient. O(n! n) |
| `locks_memo.kara` | by recursion over the locks still standing, a bitmask, the answer for each kept in a `Map[i64, i64]` read with `if let Some(known)`; the choices folded by `filter(..).map(..).min()`. O(2^n n) |
| `locks_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `vec![i32::MAX; 1 << n]` table, `0..(1usize << n)`, `mask.count_ones() as i32 * k`, and `dp[nm].min(..)`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (one lock, every lock the same, and strengths that reward breaking
the strongest last), on one line; then 8 locks, the constraints' most
(every lock `10^6` with `k` of 1, 8 random strengths up to `10^6` with
`k` of 10, and strengths 1 to 8 with `k` of 1), on one line; then 2000
random arrays of 1 to 8 strengths up to a top of 1 to 100, `k` from 1
to 10, folded into a sum and a checksum. `locks.py` mirrors the ★ arm,
and its output is byte-identical.

```
[4, 5, 7, 12, 40]
[2717859, 268962, 8]
2000 random arrays: sum 44731, checksum 33368986
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every order of the locks, made by recursion, and for
each the sword simulated minute by minute, its energy growing by the
factor, the next lock broken when the energy reaches its strength, the
energy then set to 0 and the factor raised by `k`; the fewest minutes
kept. It draws 2000 random arrays of 1 to 6 strengths up to a top of 1
to 30, `k` from 1 to 5, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | from the largest strength over `1 + (n - 1)k`, rounded up, to the sum of the strengths |
| P3 | the strengths reversed: the same answer |
| P4 | one strength raised by 1: an answer no less, and at most 1 more |
| P5 | `k` one more: an answer no greater |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 arrays, sum 19865: checksum 479533521, 60000 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same arrays, every order simulated minute by minute,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the factor read from one lock too many | P1 1608, P2 344, P6 1608 |
| M2 | ★: the minutes rounded down | P1 1521, P6 1521 |
| M3 | backtrack: a lock never marked as broken | P1 1011, P2 38, P4 79, P6 1011 |
| M4 | backtrack: the factor raised by 1, not k | P1 1128, P6 1128 |
| M5 | perms: the factor counted from the second lock | P1 1608, P2 344, P6 1608 |
| M6 | perms: the tail left unreversed | P1 531, P3 566, P6 531 |
| M7 | memo: the factor from the locks standing, not those broken | P1 1608, P2 344, P6 1608 |
| M8 | memo: the largest way kept, not the least | P1 1516, P6 1516 |
| M9 | solution: the first lock left out of the table's start | P1 2000, P2 2000, P6 2000 |
| M10 | solution: the minutes taken as the strength alone | P1 1564, P6 1564 |

## Benchmarks

The bench runs the ★ arm on 8 locks, the constraints' most, strengths
up to `10^6`, drawn once; then 20000 rounds, the r-th drawing one
strength anew and answering with `k = 1 + r % 10`, in all five
languages. Every implementation prints `20000 rounds over 8 locks: sum
7485052916, checksum 313760987`. Each call makes a fresh table, as the
★ arm does; C mallocs and frees it.

BENCHTAB

## Verification

All five arms print the same output as `locks.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

All four arms of my own checked clean as written: `Vec.filled(full,
i64.MAX)`, `mask.count_ones() * k`, `mask & (1 << i) == 0`, a recursive
function writing its marks through `mut ref Vec[bool]`,
`strength[i].div_ceil(x)`, `min(most_cheap, time)`, a `mut ref Vec[i64]`
step with `order.swap(i - 1, j)` and `order[i..].reverse()`, `let
total: i64 = order.iter().enumerate().map(|(j, i)| ..).sum()`, `if let
Some(known) = memo.get(left)` on a `Map[i64, i64]` passed as `mut ref`,
and `(0..n).filter(|i| left >> i & 1 == 1).map(..).min().unwrap()`, its
`map` closure recursing with `mut memo`.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 12 fixes; a second run found nothing left. `struct Solution
{}` was added; `Vec<i32>` became `Vec[i32]`; `vec![i32::MAX; 1 << n]`
became `Vec.filled(1 << n, i32.MAX)`; the other `i32::MAX` became
`i32.MAX`; and in the glue `&Vec<i64>` became `ref`, `|&x|` lost its
`&`, `Solution::` became `Solution.` and the closing `as i64` was
dropped. `0..(1usize << n)`, `mask.count_ones() as i32 * k`, `mask & (1
<< i) == 0` on a `usize` and `dp[nm].min(..)` passed as written.
