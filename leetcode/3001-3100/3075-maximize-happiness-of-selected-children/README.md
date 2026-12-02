# 3075. Maximize Happiness of Selected Children

You are given an array `happiness` of length `n`, and a positive
integer `k`.

There are `n` children standing in a queue, where the `i`th child has
happiness value `happiness[i]`. You want to select `k` children from
these `n` children in `k` turns.

In each turn, when you select a child, the happiness value of all the
children that have not been selected till now decreases by `1`. Note
that the happiness value cannot become negative and gets decremented
only if it is positive.

Return *the **maximum** sum of the happiness values of the selected
children you can achieve by selecting* `k` *children*.

```
happiness = [1, 2, 3], k = 2     ->  4
happiness = [1, 1, 1, 1], k = 2  ->  1
happiness = [2, 3, 4, 5], k = 1  ->  5
```

**Constraints:** `1 <= n == happiness.length <= 2 * 10^5`; `1 <=
happiness[i] <= 10^8`; `1 <= k <= n`.

## Approaches

The child chosen at turn i has lost i, but never below 0, so the best
is the happiest k, chosen happiest first, each worth its happiness less
its turn: every arm finds those k in order.

| file | mechanism |
|---|---|
| `happiness.kara` ★ | a copy sorted happiest first by `sort_by(\|a, b\| b.cmp(a))`, and the first k summed, each `(sorted[i] - i).max(0)`. O(n log n) |
| `happiness_heap.kara` | the children in `PriorityQueue.max_first_from(..)`, the happiest popped at each turn, stopping at the first worth nothing. O(n + k log n) |
| `happiness_take.kara` | an iterator chain: sorted, then `rev`, `take(k)`, `enumerate`, `map` to the worth, `take_while` it is positive, and `sum`. O(n log n) |
| `happiness_select.kara` | a quickselect gathers the happiest k at the front, each round a three-way partition around the middle value, and only those k are sorted. O(n + k log k) expected |
| `happiness_solution.kara` | a Rust solution as LeetCode's Rust users write it: `sort_unstable` and the happiest k read from the back, stopping at the first worth nothing, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 200000
children of happiness 10^8 all chosen, and 200000 of happiness 1 to
200000 all chosen; then 20000 random cases of 1 to 40 children,
happiness from 1 up to 3, 20 or 10^8, and k from 1 to n.
`happiness.py` mirrors the ★ arm with `sorted(.., reverse=True)`, and
its output is byte-identical.

```
4 1 5
19980000100000 10000100000
20000 random cases: happiness sum 4650670522504, checksum 394916123
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every order of choosing k of the children, each turn
lowering every child not yet chosen by one but not below 0, and the
largest sum of the happiness chosen. It draws 2000 random cases of 1 to
7 children, happiness from 1 up to 3, 8 or 50, and k from 1 to n, all
before any arm answers.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | the children given in reverse order: the same sum |
| P3 | one turn: the largest happiness |
| P4 | a child of happiness 1 appended: the same sum |
| P5 | one more turn, where there is a child for it: no smaller sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, happiness sum 60354: checksum
803698448, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over every order of choosing in the
same cases gives the same total and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M8 replaces a mutant that dropped the swap of a
less happy value to the back, which could leave the selection's bounds
where they were, so it never finished.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a child worth less than nothing counted | P1 332, P5 293, P6 332 |
| M2 | ★: the children sorted least happy first | P1 1424, P3 1657, P4 1543, P6 1424 |
| M3 | heap: each child one lower than its turn makes it | P1 2000, P3 2000, P6 2000 |
| M4 | heap: the last turn never taken | P1 1523, P3 2000, P6 1523 |
| M5 | take: the sorted children walked from the least happy | P1 1424, P3 1657, P4 1505, P6 1424 |
| M6 | take: one child more taken | P1 818, P3 1585, P6 818 |
| M7 | select: the least happy gathered at the front | P1 1030, P2 775, P3 1361, P4 1187, P6 1030 |
| M8 | select: a happier value counted at the front but never swapped there | P1 325, P2 440, P3 271, P4 368, P6 325 |
| M9 | solution: the children read from the least happy | P1 1424, P3 1657, P4 1505, P6 1424 |
| M10 | solution: the first turn skipped | P1 2000, P3 2000, P6 2000 |

## Benchmarks

The bench builds 20 cases of 200000 children of happiness up to 10^8,
each with a random k, all first, then answers each four times by the ★
arm in all five languages, every answer folded into the checksum: a
copy sorted happiest first by `sort_by` in Kāra and Rust, `qsort` in C,
`sort.Slice` in Go and `sorted(.., reverse=True)` in Python. Every
implementation prints `20 cases of 200000 children, 4 rounds: checksum
636223942`.

BENCHTAB

## Verification

All five arms print the same output as `happiness.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

`take_while` lends each item to its predicate as a bare `Self.Item`
(`docs/library/iterators.md`), and after `map` that item is an `i64`,
so the take arm's first `.take_while(|worth| *worth > 0)` was refused
with E0209 ("a 'i64' is copied, so drop the `*`"); `karac fix` dropped
it. The other three arms of my own checked clean as written, the select
arm's `values[0..k].to_vec()` and `values.swap(at, above)` included.
That arm first partitioned Lomuto's way, two-way around the middle
value, which is quadratic on equal values: the harness's 200000
children of happiness 10^8 took 12 s natively and over 4 minutes in
the interpreter. It now partitions three ways, so a run of equal values
is settled in one pass.

LeetCode's Rust template took 14 `karac fix` edits in one run, the glue
included: `struct Solution {}` was added; the parameter `mut happiness:
Vec<i32>` became `happiness: own Vec[i32]` with `let mut happiness =
happiness;` at the top of the body; `sort_unstable` became `sort`; `0..k
as usize` became `0..k as i64`, and `happiness[n - 1 - i] as i64 - i as
i64` lost both casts; `Vec<i32>` became `Vec[i32]`, `&Vec<i64>` became
`ref Vec[i64]`, `|&x|` became `|x|` and `Solution::` became
`Solution.`.
