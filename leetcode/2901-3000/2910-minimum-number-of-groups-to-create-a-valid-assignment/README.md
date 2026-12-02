# 2910. Minimum Number of Groups to Create a Valid Assignment

You are given a collection of numbered `balls` and instructed to sort
them into boxes for a nearly balanced distribution. There are two rules
you must follow:

- Balls with the same box must have the same value. But, if you have
  more than one ball with the same number, you can put them in
  different boxes.
- The biggest box can only have one more ball than the smallest box.

Return *the fewest number of boxes* to sort these balls following these
rules.

```
balls = [3, 2, 3, 2, 3]         ->  2
balls = [10, 10, 10, 3, 1, 1]   ->  4
```

**Constraints:** `1 <= balls.length <= 10^5`; `1 <= balls[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `groups.kara` ★ | every value's count is split into boxes of size `k` or `k + 1`, and `k` can be no bigger than the smallest count. For each `k` from there down, a count `f` takes `ceil(f / (k + 1))` boxes, which works when they hold at least `k` each; the first `k` every count accepts gives the fewest boxes. Counts in a `Map`. O(n + d · m), d distinct values and m the smallest count, and d · m <= n |
| `groups_runs.kara` | the counts as the runs of the sorted numbers, no map, and each `k` tested the other way round: `f / k` boxes of `k` leave `f % k` over, one more for that many boxes, which works when `f % k <= f / k`. O(n log n) for the sort |
| `groups_tally.kara` | the counts counted again: a `SortedMap` from each count to how many values have it, fewer than sqrt(2n) keys, so each `k` is tested once per different count; its `first` key is the smallest count. O(n + sqrt(n) · m) |
| `groups_find.kara` | the search as iterator chains: `find_map` over `k` from the smallest count down, each `k` mapping the counts to their boxes, `zip` and `all` deciding whether every count accepts its share, and their `sum` the answer |
| `groups_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` of counts, `into_values` into a `Vec`, and `k` over `(1..=k_max).rev()` with a labeled `continue 'outer`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
copies of one number, and 10^5 distinct numbers; then the total and a
checksum of the answers to 3005 random cases, 3000 of 1 to 1000 numbers
and 5 of 10^5, LeetCode's most, drawn from a random number of distinct
values with skewed counts. `groups.py` mirrors the ★ arm and its output
is byte-identical.

```
2 4
1 100000
3005 random cases: groups total 719768, checksum 838278838
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for every smallest box size `s`, each value's count is
tried as 1, 2, 3, ... boxes until that many boxes of `s` or `s + 1` hold
it exactly; a size every value fits gives a total, and the smallest
total is the answer. It draws 2000 random cases of 1 to 60 numbers from
up to 12 distinct values with skewed counts, all before any arm
answers.

| | property |
|---|---|
| P1 | the answer equals the literal reading |
| P2 | every number doubled: the same answer |
| P3 | the numbers reversed: the same answer |
| P4 | one new number added once: no box can hold more than 2 now, so the answer is 1 more than every count halved, rounded up |
| P5 | the answer is at least the number of distinct values and at most the number of balls |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, groups total 18611: checksum
770796736, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed. Nine fail the
same way under both backends. M9 does not: once a refused `k` answers
with its partial total, the answer depends on the order the solution
walks the counts it took out of the `Map`, which is random per process,
so P3 and P5 counted differently from run to run. Pinned with
`KARAC_HASH_SEED=5`, two LLVM runs and an interpreter run all gave P1
538, P3 351, P5 426, P6 538, so this is the walk order and not a backend
divergence; the correct arms do not depend on the order.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: k tried from 1 up | P1 1397, P6 1397 |
| M2 | ★: groups of exactly k refused | P1 1309, P4 2000, P5 551, P6 1309 |
| M3 | runs: no group may take an extra one when the extras equal the groups | P1 619, P6 619 |
| M4 | runs: each new run counted from 0 | P1 1326, P4 1683, P5 503, P6 1326 |
| M5 | tally: each count's groups taken once | P1 873, P4 1033, P5 105, P6 873 |
| M6 | tally: each count's values tallied from 1 | P1 2000, P4 2000, P5 378, P6 2000 |
| M7 | find: k searched from 1 up | P1 1397, P6 1397 |
| M8 | find: groups of exactly k refused | P1 1309, P4 2000, P5 551, P6 1309 |
| M9 | solution: a refused k answered with its partial total | P1 538, P3 368, P5 450, P6 538 (LLVM run; see above) |
| M10 | solution: the groups rounded down | P1 2000, P4 2000, P5 846, P6 2000 |

## Benchmarks

The bench draws 100 cases of 10^5 numbers, LeetCode's most, from up to
1000 distinct values with skewed counts, all first, then answers each 3
times by the ★ arm in all five languages: Rust's `HashMap`, Go's `map`,
Python's `dict`, and in C an open-addressing table walked in slot
order. Every implementation prints `100 cases of 100000, 3 rounds:
groups total 2181378, checksum 745017262`. The answer does not depend
on the order the counts are walked in.

BENCHTAB

## Verification

All five arms print the same output as `groups.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four arms of my own checked clean as written; the ★ and tally arms
walk a `Map`, and nothing they print depends on its order.

LeetCode's Rust template took 20 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashMap` went, and `HashMap`
became `Map` with `Map[..]` type arguments; `struct Solution {}` came
for the `impl`; `Vec<..>` became `Vec[..]`; `for &b in balls.iter()`
lost its `&`, and `for &f in &freqs` became `for f in ref freqs`; `let
mut ans = 0` took `: i32`; `Solution::` took `.`; the `|&x|` lost its
`&`, and the `as i64` widening the answer was dropped as lossless. The
labeled `continue 'outer`, `(1..=k_max)` and `*freqs.iter().min().unwrap()`
were kept as they are.
