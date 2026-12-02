# 1942. The Number of the Smallest Unoccupied Chair

There is a party where `n` friends numbered from `0` to `n - 1` are
attending. There is an infinite number of chairs in this party that are
numbered from `0` to `infinity`. When a friend arrives at the party,
they sit on the unoccupied chair with the smallest number. For example,
if chairs `0`, `1`, and `5` are occupied when a friend comes, they will
sit on chair number `2`. When a friend leaves the party, their chair
becomes unoccupied at the moment they leave. If another friend arrives
at that same moment, they can sit in that chair. You are given a
0-indexed 2D integer array `times` where `times[i] = [arrival_i,
leaving_i]`, indicating the arrival and leaving times of the `i`th
friend respectively, and an integer `targetFriend`. All arrival times
are distinct. Return the chair number that the friend numbered
`targetFriend` will sit on.

```
times = [[1,4],[2,3],[4,6]], targetFriend = 1   ->  1
times = [[3,10],[1,5],[2,6]], targetFriend = 0  ->  2
```

**Constraints:** `n == times.length`, `2 <= n <= 10^4`, `times[i].length
== 2`, `1 <= arrival_i < leaving_i <= 10^5`, `0 <= targetFriend <=
n - 1`; each `arrival_i` is distinct.

The arms are `fn smallest_chair(times: Vec[Vec[i64]], target_friend:
i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `smallest_chair.kara` ★ | the friends taken in order of arrival, the free chairs in one smallest-first `PriorityQueue` and the taken ones in another by when they come free: at each arrival every chair freed by then goes back, and the friend takes the smallest free chair, or a new one. O(n log n) |
| `smallest_chair_sorted.kara` | only the friends arriving by the target, the free chairs in a `SortedSet` filled with every chair at the start, and the seated friends' leaving times in a `SortedMap` to the chairs freed then. O(n log n) |
| `smallest_chair_events.kara` | every arrival and leaving an `Event` enum value, sorted by time with the leavings first, so a chair freed at a moment is free to the friend who arrives at it. O(n log n) |
| `smallest_chair_scan.kara` | each chair's time it is next free, and each friend in order of arrival taking the first chair free by then, found by a scan. O(n^2) |
| `smallest_chair_solution.kara` | a Rust solution as LeetCode's Rust users write it (two `BinaryHeap`s of `Reverse`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`1 2`); five
edges, arriving as the only other friend leaves, arriving while the
other stays, the target listed first but arriving last, a low chair
freed just as the target comes, and the long stay of chair 0 under short
stays that keep freeing chair 1 (`0 1 1 1 1`); the constraints' most,
10^4 friends arriving at distinct times up to 10^5 and staying up to 2 ·
10^4, asked for the first, the middle and the last, and 10^4 friends who
all stay to the end, asked for the last (`the most: 561 561 404 9999`);
and 3000 random cases of 2 to 8 friends arriving at distinct times up to
20 and staying 1 to 10 (`3000 random cases: checksum 918876756`).
`smallest_chair.py` mirrors the ★ arm, and its output is byte-identical;
Python's literal reading, the party played out a moment at a time,
agrees with it on every case. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★, events and scan arms and the harness check clean
as first written. The sorted arm matched `leaving.first()` with
`Some((&when, _))`; check refuses the `&` with E0001, as a Kāra pattern
already matches through a reference, and `karac fix` drops it, 1 fix.
The Rust solution takes 33 fixes by `karac fix`'s count, and its diff
is: `use std::cmp::Reverse;` to `import std.cmp.Reverse;`, and `use
std::collections::BinaryHeap;` replaced by `struct Solution {}`;
`Vec<..>` to `Vec[..]` and `usize` to `i64`; `BinaryHeap<Reverse<..>>`
to `PriorityQueue[Reverse[..]]`, built with `PriorityQueue.max_first()`
and `max_first_from(..)`, as Kāra's queue pops the smallest first unless
asked otherwise; `.map(Reverse)` to `.map(|x| Reverse { value: x })`,
and each `Reverse(..)` built or matched as `Reverse { value: .. }`;
`Some(&Reverse((t, c))) = busy.peek()` to `Some(Reverse { value: (t, c)
}) = busy.peek().cloned()`; `|&i|` to `|i|`; and in the harness, the
answer's `as i64` dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the party played out a moment at a time, the chairs of those
leaving freed first, then whoever arrives taking the smallest chair
number nobody sits on. It runs 2000 random cases drawn as the harness's
random ones are. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the friends listed in reverse order, the target with them, give the same chair |
| P3 | every moment doubled and moved on by 3, which keeps every order and every tie, gives the same chair |
| P4 | the friends who arrive after the target, left out, change nothing |
| P5 | the chair is no higher than the count of friends seated when the target arrives |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 883415005,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a chair freed at the moment of an arrival not yet free to it | P1 345, P5 195, P6 1380 |
| M2 | ★: a chair kept only until its friend's arrival, not leaving | P1 859, P6 3436 |
| M3 | sorted: a chair freed at the moment of an arrival not yet free to it | P1 345, P5 195, P6 345 |
| M4 | sorted: the largest free chair taken | P1 1345, P5 881, P6 1345 |
| M5 | events: the leavings sorted after the arrivals at the same moment | P1 345, P5 195, P6 345 |
| M6 | events: chair 0 never freed | P1 1045, P5 944, P6 1045 |
| M7 | scan: a chair freed at the moment of an arrival passed over | P1 345, P5 195, P6 345 |
| M8 | scan: each chair kept one moment past its friend's leaving | P1 345, P5 195, P6 345 |
| M9 | solution: a chair freed at the moment of an arrival not yet free to it | P1 345, P5 195, P6 345 |
| M10 | solution: each chair kept one moment past its friend's leaving | P1 345, P5 195, P6 345 |

## Benchmarks

The bench builds ten parties of 10^4 friends arriving at distinct times
up to 10^5 and staying up to 2 · 10^4 once, and makes 300 calls of the ★
arm, each on the party and for the friend the checksum so far picks.
Rust uses two `BinaryHeap`s of `Reverse`, Go two `container/heap`s, and
C two hand-written binary heaps with `qsort` for the order of arrival.
Every implementation prints `300 calls: checksum 704061565`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.30 s against Rust's 0.32 s (0.21 s with overflow checks
on), C's 0.55 s and Go's 1.7 s; Python takes 5.0 s.
