# 1488. Avoid Flood in The City

Your country has an infinite number of lakes. Initially, all the
lakes are empty, but when it rains over the `n`th lake, the `n`th
lake becomes full of water. If it rains over a lake which is full
of water, there will be a flood. Your goal is to avoid the flood
in any lake.

Given an integer array `rains` where `rains[i] > 0` means there
will be rains over the `rains[i]` lake, and `rains[i] == 0` means
there are no rains this day and you can choose one lake this day
and dry it.

Return an array `ans` where `ans[i] == -1` if `rains[i] > 0`, and
`ans[i]` is the lake you choose to dry on a dry day. If there are
multiple valid answers return any of them. If it is impossible to
avoid flood return an empty array. Notice that if you chose to dry
a full lake, it becomes empty, but if you chose to dry an empty
lake, nothing happens.

```
rains = [1,2,3,4]        ->  [-1,-1,-1,-1]
rains = [1,2,0,0,2,1]    ->  [-1,-1,2,1,-1,-1]
rains = [1,2,0,1,2]      ->  []
rains = [69,0,0,0,69]    ->  [-1,69,1,1,-1]
```

**Constraints:** `1 <= rains.length <= 10^5`,
`0 <= rains[i] <= 10^9`. The harness stays inside the length
constraint; its big line uses 50000 rain/dry pairs (lakes 1..1000),
which is always solvable — drying the just-rained lake on the
paired dry day works.

Each arm is `fn avoid_flood(rains: Vec[i64]) -> Vec[i64]` (the
solution arm as `Solution.avoid_flood`, taking `own Vec[i64]`).
The canonical answer here: a repeat rain claims the smallest dry
day after that lake's previous rain (which must also be before the
repeat rain, else flood), and dry days nobody claims dry lake 1.
That makes all three arms print identical answers, though the
problem accepts any valid one.

## Approaches

| file | mechanism |
|---|---|
| `avoid_flood.kara` ★ | dry days in a `SortedSet`, each lake's last rain in a `Map`; on a repeat rain claim the first dry day of `range_inclusive(prev + 1, n)`. O(n log n) |
| `avoid_flood_solution.kara` | the Solution template's arm: dry days in a plain `Vec`, linear scan for the first dry day after the last rain, remove it. O(n^2) worst case |
| `avoid_flood_brute.kara` | backtracking search over repeat-rain events: each must claim a distinct dry day after its previous rain and before it, dry days tried ascending, complete assignments verified by simulation. Exponential worst case |
| `differential.kara` | the three arms validated by simulation, impossibility agreement, four more properties |

The ★ and solution arms print the same 3 lines: LeetCode's four
examples plus `[0,0]`, `[1,0,1]` and `[1,1]`
(`[-1,-1,-1,-1] | [-1,-1,2,1,-1,-1] | [] | [-1,69,1,1,-1] |
[1,1] | [-1,1,-1] | []`); 100000 days of rain/dry pairs
(`100000 days: checksum 886821978`); and 2000 random cases of 1 to
16 days with values 0 to 4 (`2000 random cases: checksum
495688346`). The brute arm prints the same first and third lines,
but its big line runs the same draws on their first 400 days only
(`first 400 of 100000 days: checksum 17871799`).
`avoid_flood.py` mirrors the ★ arm, and its output is
byte-identical.

A note on the ★ arm's API: `SortedSet` range iteration exists
(`range_inclusive`), but the iterator has no `first()`/`next()`
method — `dry.range_inclusive(prev + 1, n).first()` is rejected
with `error[E0236]: no method 'first' on type 'SortedSetIter'`.
The arm takes the first element with a `for` loop and `break`,
which is the idiomatic spelling available today; a
`first()`/`next()` on the range iterator would be the natural
addition.

## Differential

`differential.kara` holds copies of the three arms. 1500 random
cases of 1 to 12 days with values 0 to 3. Every case is drawn
before any arm answers. Answers are validated by simulating them
(full-lake set, rain on a full lake floods), not by exact match —
though the canonical choice makes the arms agree exactly, which
P3 also checks.

| | property |
|---|---|
| P1 | every arm's answer simulates without flood (or is empty) |
| P2 | impossibility agreement: all arms empty or all non-empty |
| P3 | canonical answers agree (★ fold = brute fold) |
| P4 | a trailing dry day changes solvability neither way |
| P5 | renaming every lake (+100) preserves solvability and validity |

All 13,500 checks pass: `1500 cases: checksum 616785186, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20 rounds of 100000 days: 50000
rain/dry pairs with lakes drawn from 1 to 10000 (always solvable,
as in the harness). Every implementation prints `20 rounds of
100000 days: checksum 471101833`. The Rust version uses a
`BTreeSet` + `HashMap`; C, Go and Python use a disjoint-set "next
free dry day" array/list/slice for the ordered dry-day set (C also
an array for last rain over the lake range, Go/Python a map/dict).

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
