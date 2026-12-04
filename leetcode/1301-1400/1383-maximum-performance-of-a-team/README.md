# 1383. Maximum Performance of a Team

You are given two integers `n` and `k` and two integer arrays `speed`
and `efficiency` both of length `n`. There are `n` engineers numbered
from `1` to `n`. `speed[i]` and `efficiency[i]` represent the speed and
efficiency of the `i`th engineer respectively.

Choose at most `k` different engineers out of the `n` engineers to form
a team with the maximum performance.

The performance of a team is the sum of its engineers' speeds multiplied
by the minimum efficiency among its engineers.

Return the maximum performance of this team. Since the answer can be a
huge number, return it modulo `10^9 + 7`.

```
n = 6, speed = [2,10,3,1,5,8], efficiency = [5,4,3,9,7,2], k = 2  ->  60
n = 6, speed = [2,10,3,1,5,8], efficiency = [5,4,3,9,7,2], k = 3  ->  68
n = 6, speed = [2,10,3,1,5,8], efficiency = [5,4,3,9,7,2], k = 4  ->  72
```

**Constraints:** `1 <= k <= n <= 10^5`, `speed.length == n`,
`efficiency.length == n`, `1 <= speed[i] <= 10^5`, and `1 <=
efficiency[i] <= 10^8`.

Each arm is `fn max_performance(n: i32, speed: Vec[i32], efficiency:
Vec[i32], k: i32) -> i32`. The greatest performance, 10^10 times 10^8,
fits an `i64`, so every arm takes the modulus once, at the end.

## Approaches

| file | mechanism |
|---|---|
| `max_performance.kara` ★ | the engineers taken from the most efficient down, so the one just taken sets the team's efficiency; the fastest k so far kept in a `PriorityQueue`, which gives up its slowest when a k + 1-th joins. O(n log n) |
| `max_performance_counts.kara` | the same order, the fastest k kept as a count of each speed. Once the team is full, the slowest kept never gets slower, since a newcomer slower than it would leave again at once, so the slowest is found by stepping up the speeds from the last one. O(n log n) for the order, O(n + the greatest speed) after it |
| `max_performance_fenwick.kara` | each engineer in turn as the least efficient, with the fastest k - 1 of those before them in the order: their speeds kept in two Fenwick trees over the speeds' ranks, one counting and one summing, and the slowest beyond the fastest k - 1 found by walking down the tree. O(n log n) |
| `max_performance_sorted.kara` | the engineers as `(efficiency, speed)` pairs sorted and reversed, the fastest k kept in a `SortedMap` from speed to how many have it, the slowest given up from its first entry. O(n log n) |
| `max_performance_solution.kara` | a Rust solution as LeetCode's Rust users write it (the engineers zipped into `(efficiency, speed)` pairs and sorted with `sort_unstable_by`, a `BinaryHeap` of `Reverse(speed)` as the min-heap, `as i64` on each product), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 3 lines: LeetCode's three examples, one
engineer, three of one efficiency all taken, and a fast engineer slow to
work with beside two efficient ones (`60 68 72 63 45 102`); the
constraints' most, 10^5 engineers with speeds up to 10^5 and
efficiencies up to 10^8, in teams of at most 1, 1000 and 10^5, each
answer past the modulus (`10^5 engineers: 687321777 508764392
602723783`); and 2000 random teams of 1 to 60 engineers, at most 1 to n
of them, half with efficiencies up to 10^8 and half with speeds and
efficiencies up to 10 so that many are equal (`2000 random teams:
checksum 293602815`). `max_performance.py` mirrors the ★ arm, and its
output is byte-identical. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the counts, Fenwick and `SortedMap` arms check clean as
first written. The ★ arm's `let mut order: Vec[i64] =
(0..n).collect();`, with `n` an `i32`, is refused, since `collect` does
not convert its items, and `karac fix` widens them, `(0..n).map(|x| x as
i64).collect()`. Before kara 5bc0571e91 it wrote that `.map` inside the
parentheses, `(0..n.map(|x| x as i64))`, a second fix made it
`n.max(..)`, and the file was left with two errors and no fix (B-2026-12-04-11,
filed from this kata). The Rust solution takes one round of 22 fixes by
`karac fix`'s count, from 8 errors: the `use std::cmp::Reverse;` and
`use std::collections::BinaryHeap;` lines deleted, `struct Solution;` to
`struct Solution {}`, each `Vec<..>` to `Vec[..]`, `into_iter()` on the
two borrowed parameters to `clone().into_iter()`, `sort_unstable_by` to
`sort_by` and `&a.0` to `a.0`, `BinaryHeap::new()` to
`PriorityQueue.new()`, which gives up its least first, so `Reverse(s)`
to `s` and `Some(Reverse(x))` to `Some(x)`, and each `as i64` and `as
usize` dropped. Its output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every team of 1 to k engineers, its speeds summed and
multiplied by its least efficiency, the greatest kept. LeetCode's three
examples and 2000 teams of 1 to 9 engineers, at most 1 to n of them,
half with speeds up to 100 and efficiencies up to 1000 and half with
both up to 5, so that many are equal, each with an order to shuffle it
by. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the engineers in another order: the same |
| P3 | every speed doubled: the performance doubled |
| P4 | one more engineer allowed: at least as much |
| P5 | one engineer alone: the greatest speed times its own efficiency |
| P6 | the ★ arm's answer |

All 60,090 checks pass on every arm: `2003 teams: checksum 846061786,
60090 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, trying every
team, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the queue gives up its fastest, not its slowest | P1 413, P2 100, P5 791, P6 1652 |
| M2 | ★: k + 1 engineers kept | P1 695, P5 1522, P6 2780 |
| M3 | counts: no newcomer let in once the team is full | P1 413, P2 100, P5 791, P6 413 |
| M4 | counts: the speed given up not taken off the total | P1 546, P2 112, P5 1089, P6 546 |
| M5 | Fenwick: the least efficient engineer's own speed left out | P1 2003, P2 218, P5 2003, P6 2003 |
| M6 | Fenwick: the fastest k of those before, not k - 1 | P1 695, P5 1522, P6 695 |
| M7 | sorted: the engineers taken from the least efficient up | P1 1583, P5 1140, P6 1583 |
| M8 | sorted: the other engineers of the speed given up lost with it | P1 31, P5 44, P6 31 |
| M9 | solution: the last team's performance kept, not the best | P1 1565, P5 1670, P6 1565 |
| M10 | solution: k - 1 engineers kept | P1 1344, P5 2003, P6 1344 |

P1, P5 and P6 kill all ten, P2 four, and P3 and P4 none. One engineer
alone (P5) catches every edit, since with k = 1 the team is one engineer
and every edit gets that wrong: keeping two (M2, M6) or none (M10),
keeping the slowest (M1) or the first (M3), and so on. Another order
(P2) catches only the edits whose answer depends on which of the
engineers of one efficiency comes first: keeping the first k (M3) or the
slowest k (M1), which fail the same counts, a total that only grows
(M4), and an engineer's own speed left out (M5). M8 loses an engineer
only when the speed it gives up is shared, which is why it fails so few.
Doubling every speed (P3) and allowing one more (P4) catch none: each
edit scales with the speeds as the true arm does, and keeps its answer
from falling when one more engineer is allowed.

## Benchmarks

The bench draws 10^5 engineers, the constraints' most, with speeds up to
10^5 and efficiencies up to 10^8, once. Then 40 rounds, each giving one
engineer a new speed and efficiency and asking the ★ arm for the best
team of at most 1 to 10^5, all drawn from the checksum so far. Every
implementation prints `40 rounds over 10^5 engineers: checksum
429666104`. The work is the sort of 10^5 engineers by efficiency and
10^5 pushes onto the queue, a round. The Rust function takes slices, as
the Kāra one borrows its `Vec`s, and keeps `BinaryHeap<Reverse<i64>>`; C
sorts with `qsort` and keeps its own heap; Go uses `sort.Slice` and
`container/heap`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a
machine shared with a test run, Kāra takes 0.39 s against Rust's 0.35 s
(0.35 s with overflow checks on), C's 0.83 s and Go's 1.59 s; Python
takes 5.0 s.
