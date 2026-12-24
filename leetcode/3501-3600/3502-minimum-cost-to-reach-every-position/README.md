# 3502. Minimum Cost to Reach Every Position

You are given an integer array `cost` of size
`n`. You are currently at position `n` (at the
end of the line) in a line of `n + 1` people
(numbered from 0 to `n`). The cost to swap with
person `i` is given by `cost[i]`. You are
allowed to swap places with people as follows:

- If they are in front of you, you **must** pay
  them `cost[i]` to swap with them.
- If they are behind you, they can swap with
  you for free.

Return an array `answer` of size `n`, where
`answer[i]` is the **minimum** total cost to
reach each position `i` in the line.

```
cost = [5,3,4,1,3,2] -> [5,3,3,1,1,1]
cost = [1,2,4,6,7]   -> [1,1,1,1,1]
```

**Constraints:** `1 <= n == cost.length <=
100`; `1 <= cost[i] <= 100`. Each arm is `fn
min_cost(cost: ref Vec[i64]) -> Vec[i64]` (the
solution arm as `Solution.min_cost`; the brute
arm as `min_cost_brute`), keeping LeetCode's
own method name (`minCost`) for the question.
The arms also handle the out-of-constraint
empty array, returning an empty answer.

## Approaches

Paying any one person `j <= i` puts you at
position `j`, and from there every position
behind you -- in particular `i` -- is reachable
for free; paying anyone beyond `i` never helps
reach `i`, and one payment always suffices.
So `answer[i]` is the cheapest cost in the
prefix `cost[0..=i]`, a running minimum. The
three arms differ in how they obtain it: the
brute arm does not use the insight at all.

| file | mechanism |
|---|---|
| `min_cost.kara` ★ | one iterator pipeline: `cost.iter().scan(i64.MAX, ...)` carries the running minimum as the scan state, returning `Some((best, best))` per position, gathered by `.collect()`; O(n) time, O(n) space for the answer |
| `min_cost_solution.kara` | the Solution template's arm: an explicit loop over `cost.iter()` lowering a hand-carried `best` whenever a cheaper person appears and pushing it once per position; no iterator pipeline, no graph; O(n) time, O(n) space for the answer |
| `min_cost_brute.kara` | the statement literally as a graph: positions `0..=n`, start at `n`, swapping to a position in front pays that person's cost and swapping behind is free; Bellman-Ford relaxation over all ordered pairs of positions for `n + 1` rounds, answers `dist[0..n]`; no prefix-minimum insight; O(n^3) time, O(n) space |
| `differential.kara` | the three arms against a per-position prefix oracle (for each `i`, recompute `cost.iter().take(i + 1).min()` from scratch; no running state, no graph), thirteen more properties |

Idiomatic probing notes. The gap: the natural
Rust spelling of `scan`, writing the state in
place through `*best`, is rejected with
``error[E0200]: this closure writes the state
`best` through `*best`, as Rust's `scan` does;
Kāra's `scan` closure takes the state by value
and returns `Some((next_state, item))`, where
Rust's lends it to be written in place: write
`|best, c| { let best = best.min(*c);
Some((best, best)) }`` -- so the star arm uses
exactly that tuple-returning form, as written
above; no silent workaround is hidden anywhere
else. Everything else probed worked as
written: `i64.MAX` as the scan seed and
`best.min(*c)`, `Vec[Vec[i64]]` case literals
with an empty inner array, whole-`Vec`
equality, `cost.iter().take(i + 1).min()
.unwrap()` and `.any(...)` for the oracle and
the attainment property, `clone()` plus `push`
for the append and doubling properties,
`iter().take(n - 1).collect()` for prefixes,
`Vec.filled(n, 7)` for the constant lines,
`(0..n).map(...)` for the increasing and
decreasing lines, and elementwise
`map(|c| *c * 3)` / `(*c).min(50)` for the
scaling, shifting and capping properties.

All three arms print the same 3 lines: the two
examples above plus `[]`, `[1]`, `[100]`,
`[100,1]`, `[1,100]`, `[3,3,3]`, `[5,4,3,2,1]`
(decreasing: the answer is the array itself),
`[1,2,3,4]` (increasing: all 1s), `[2,1,2,1]`,
`[10,9,11,8,12]`, `[7,7,6,6,5]` and
`[100,99,100,99]`, flattened in order
(`5 3 3 1 1 1 1 1 1 1 1 1 100 100 1 1 1 3 3 3
5 4 3 2 1 1 1 1 1 2 1 1 1 10 9 9 8 8 7 7 6 6 5
100 99 99 99`); a big case, a cost array of
length 100 (the constraint maximum) with
values in `1..=100` from the LCG (seed
1234567), which answers `big case: checksum
62256123`; and 1000 random cases from the LCG
(seed 3502: length in `1..=20` drawn first,
then costs in `1..=100`) (`1000 random cases:
checksum 953237387`). The checksums fold in
each answer element in order as `check =
(check * 131 + got) % 1000000007`.
`min_cost.py` mirrors the ★ arm
(`itertools.accumulate(cost, min)`) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and a per-position prefix oracle: for each
position `i` it recomputes the minimum of the
whole prefix `cost[0..=i]` from scratch with
`take(i + 1).min()`, with no running state and
no graph relaxation. 1000 random cases from
the LCG (seed 3502, the same generation as the
harness: length in `1..=20`, costs in
`1..=100`).

| | property |
|---|---|
| P1 | the three arms equal the prefix oracle |
| P2 | shape: length `n`, first answer `cost[0]`, nonincreasing, each answer `<= cost[i]` and in `1..=100` |
| P3 | idempotent: the answer is its own answer |
| P4 | appending a person at 42 appends `min(last answer, 42)` |
| P5 | dropping the last person drops exactly the last answer |
| P6 | `n` people all charging 7 answer 7 everywhere |
| P7 | decreasing `n..1` is its own answer; increasing `1..n` answers 1 everywhere |
| P8 | scaling every cost by 3 scales every answer by 3 |
| P9 | shifting every cost up by 10 shifts every answer up by 10 |
| P10 | capping every cost at 50 caps every answer at 50 |
| P11 | the last answer is the global minimum, and every answer is attained by some person at or before that position |
| P12 | doubling the line: the second copy answers the global minimum throughout |
| P13 | the empty line answers empty |
| P14 | the arms agree |

All 19,000 checks pass: `1000 cases: checksum
953237387, 19000 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer element as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 random cost
arrays of length 100 (the constraint maximum)
with values in `1..=100` from the LCG (seed
3502), folding every answer element into the
checksum. Every implementation prints `20000
random cases: checksum 148557161`; that sink
was verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for
every implementation; per case it draws 100
costs and then runs the scan over them, so
generation and the checksum fold are comparable
shares. The Go mirror is written but untested
-- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock
(load about 3.4--3.6, sibling work on
the same VM, so medians are soft), one warmup
then medians of 5 whole-process runs (Python
3): Kara 31 ms, Rust 32 ms
(30 ms overflow-checks), C 28 ms, Python
1.49 s. Sinks identical across
Kara/Rust/C/Python; Go mirror untested, no Go
toolchain.
