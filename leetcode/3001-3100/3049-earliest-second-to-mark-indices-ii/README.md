# 3049. Earliest Second to Mark Indices II

You are given two **1-indexed** integer arrays, `nums` and,
`changeIndices`, having lengths `n` and `m`, respectively.

Initially, all indices in `nums` are unmarked. Your task is to mark
**all** indices in `nums`.

In each second, `s`, in **order** from `1` to `m` (**inclusive**), you
can perform **one** of the following operations:

- Choose an index `i` in the range `[1, n]` and **decrement**
  `nums[i]` by `1`.
- Set `nums[changeIndices[s]]` to any **non-negative** value.
- Choose an index `i` in the range `[1, n]`, where `nums[i]` is
  **equal** to `0`, and **mark** index `i`.
- Do nothing.

Return *an integer denoting the **earliest second** in the range* `[1,
m]` *when **all** indices in* `nums` *can be marked by choosing
operations optimally, or* `-1` *if it is impossible.*

```
nums = [3, 2, 3], changeIndices = [1, 3, 2, 2, 2, 2, 3]           ->  6
nums = [0, 0, 1, 2], changeIndices = [1, 2, 1, 2, 1, 2, 1, 2]     ->  7
nums = [1, 2, 3], changeIndices = [1, 2, 3]                       ->  -1
```

**Constraints:** `1 <= n == nums.length <= 5000`; `0 <= nums[i] <=
10^9`; `1 <= m == changeIndices.length <= 5000`; `1 <=
changeIndices[i] <= n`.

## Approaches

| file | mechanism |
|---|---|
| `mark.kara` ★ | a binary search on the answer. An index is best zeroed at its first naming second, and a zeroed index still needs a later free second for its mark. The check walks seconds s down to 1 counting the free ones; at an index's first naming second (worth it only for a value over 1) it is zeroed if a free second is left for its mark, and when none is the smallest value zeroed so far, from a min-first `PriorityQueue`, gives way. The rest costs its value in decrements and one mark, and it all must fit in s seconds. O((n + m log n) log m) |
| `mark_scan.kara` | every second tried in turn by `find`, the zeroed values kept in a `Vec` sorted by insertion, the smallest at the front. O(m (m + n) + m n) at worst |
| `mark_multiset.kara` | the zeroed values counted in a `SortedMap[i64, i64]` with their sum kept as they come and go, the smallest from `first()`; the first passing second by `partition_point`. O((n + m log n) log m) |
| `mark_plain.kara` | no heap: the zeroed values in a plain `Vec`, the smallest found by a linear scan and taken out with `swap_remove`. O((n + m n) log m) |
| `mark_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `BinaryHeap<Reverse<i64>>` as the min-heap, the check a nested `fn` over `&[i32]` slices, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 2500
indices holding 10^9 and 5000 seconds, LeetCode's most, each index
named twice in turn, and the same with 1000 of them holding 0; then a
sum and a checksum over 5000 random cases of 1 to 8 indices holding 0
to 5 and 1 to 40 seconds. `mark.py` mirrors the ★ arm and its output
is byte-identical.

```
6 7 -1
5000 4000
5000 random cases: second sum 32175, checksum 372916950
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every state the game can be in, each index's value (0
to 7) and whether it is marked packed four bits an index into an
`i64`, carried forward a second at a time in a `SortedSet` through
every move the statement allows (decrement any index, set the named one
to any value the state can hold, mark any index at 0, or do nothing),
until a state with every index marked is reached. It draws 2000 random
cases of indices holding 0 to 6, all before any arm answers: half of 1
to 3 indices and 1 to 12 seconds naming any, half of 2 or 3 indices
where index 1 is named for up to 8 seconds and the others then named
for the first time in a shuffled run at the end, where free seconds
are few and the choice of which zeroed value gives way decides the
answer.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the indices numbered from the other end: the same answer |
| P3 | one more second naming index 1: the same answer, or m + 1 where it was -1 |
| P4 | every value raised by one: no earlier, and -1 if it was |
| P5 | -1 only when n plus the values' sum passes m; otherwise at least n and at most n plus the sum |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, second sum 6674: checksum
832731516, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases, its states
tuples in a `set`, gives the same sum and checksum. Before any arm was
kept, the ★ arm's greedy was checked against that Python search on
3000 more random cases of up to 3 indices and 10 seconds, with no
difference. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M5 replaces an equivalent mutant (every copy of
the smallest dropped at once), as the notes above explain.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: no free second kept back for a zeroed index's mark | P1 395, P6 395 |
| M2 | ★: the zeroing seconds left out of the cost | P1 648, P4 3, P6 648 |
| M3 | scan: an index zeroed at every second naming it | P1 457, P4 22, P6 457 |
| M4 | scan: the largest zeroed value given way | P1 20, P6 20 |
| M5 | multiset: a value that gives way still counted as zeroed | P1 124, P5 20, P6 124 |
| M6 | multiset: the first passing second taken one late | P1 1490, P5 251, P6 1490 |
| M7 | plain: the smallest searched from the second value on | P1 5, P3 4, P6 5 |
| M8 | plain: each zeroed value saving all it holds | P1 648, P4 3, P6 648 |
| M9 | solution: the last naming second taken for the first | P1 1057, P3 241, P6 1057 |
| M10 | solution: one second short allowed | P1 815, P5 21, P6 815 |

## Benchmarks

The bench draws 200 cases of 1000 indices holding up to 10^9 and 5000
seconds, LeetCode's most, all first, then answers each 5 times by the ★
arm in all five languages, every answer folded into the checksum. The
Go twin's heap is `container/heap` and the C twin's an array sifted by
hand. Every implementation prints `200 cases of 1000 indices and 5000
seconds, 5 rounds: checksum 363229357`.

BENCHTAB

## Verification

All five arms print the same output as `mark.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ and plain arms checked clean as written. The scan arm placed each
value by `match zeroed.binary_search(v) { Ok(k) => k, Err(k) => k }`;
Kāra's `binary_search` gives an `Option`, so the check refused it
(E0200) and `karac fix` rewrote the `match` through `partition_point`:
the place after the last copy of the value, stepped back onto that copy
when there is one, an index Rust's `Ok` may also give. The multiset
arm asked a `SortedMap` for `first_key_value()`, Rust's name; Kāra's is
`first()` (E0236), and the fix renamed it. The differential's literal
reading cleared a value's bits with Rust's `& !(7 << ..)`; the check
refused the `!` on an integer (E0001), and `~` it named took its place.
The differential at first drew values of 0 to 2, where every zeroed
value is 2 and which one gives way cannot matter. Values of 0 to 4
still let two mutants through, both changing which value gives way: on
uniform random cases that small the choice decided no answer in 2000,
and a Python count put it at about 4 in 2000 even with values to 7. The
structured half of the cases, first namings bunched at the end, makes it
decide about one in 25, and kills M4 below. The other, every copy of the
smallest value dropped at once, is equivalent at these sizes: telling it
apart needs two give-ways after a duplicate, which takes more first
namings than three indices allow, so it was replaced as M5.

LeetCode's Rust template took 61 `karac fix` edits in one run, the
wrapper included: the nested `fn check` was hoisted to the top level,
its `&[i32]` and `&[usize]` parameters becoming `Slice[i32]` and
`Slice[i64]`; `use std::cmp::Reverse` became `import std.cmp.Reverse`
and `use std::collections::BinaryHeap` went, `BinaryHeap<Reverse<i64>>`
and `BinaryHeap::new()` becoming `PriorityQueue[Reverse[i64]]` and
`PriorityQueue.max_first()`, the same largest-first order Rust's heap
has; `Reverse(x)` became `Reverse { value: x }`, in the `push` and in
the `for Reverse { value: v } in pq.iter()` pattern; `usize::MAX`
became `i64.MAX` and the `as usize` casts `as i64`; `.sum::<i64>()`
lost its turbofish; `let (mut lo, mut hi)` became `let mut (lo, hi)`;
the `&nums` arguments lost their `&`, and `Solution::` took `.`. The
`nums[i] as i64` casts went as widenings the compiler does itself.
