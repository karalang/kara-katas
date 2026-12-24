# 3540. Minimum Time to Visit All Houses

There are `n` houses arranged in a circle.
You are given two arrays `forward` and
`backward`, each of length `n`, where
`forward[i]` is the time to go from house
`i` to house `(i + 1) % n` and
`backward[i]` is the time to go from house
`i` to house `(i - 1 + n) % n`. You start
at house 0. You are also given an array
`queries`, the houses to visit in order.
For each leg you may travel in either
direction around the circle. Return the
minimum total time to visit every house
in `queries` in order.

```
forward = [1, 4, 4], backward = [4, 1, 2],
queries = [1, 2, 0, 2] -> 12
forward = [1, 1, 1, 1],
backward = [2, 2, 2, 2],
queries = [1, 2, 3, 0] -> 4
```

In the first example the legs cost
`min(1, 4 + 2) = 1` (0 to 1 forward),
`min(4, 1 + 4) = 4` (1 to 2 forward),
`min(4, 2 + 1) = 3` (2 to 0 backward
through house 1), and `min(1 + 4, 4) = 4`
(0 to 2 backward), totalling 12. Note
`backward[2] = 2` is the step from house
2 to house 1; the backward step out of
house 0 costs `backward[0] = 4`. In the
second example every leg is one forward
step of cost 1.

**Constraints:** `2 <= n <= 10^5`; `forward`
and `backward` have length `n` with values
in `1..=10^5`; `1 <= queries.length <=
10^5`; adjacent queries differ and
`queries[0] != 0`. Each arm is `fn
min_time(forward: Vec[i64], backward:
Vec[i64], queries: Vec[i64]) -> i64` (the
solution arm as `Solution.min_time`; the
brute arm as `min_time_brute`), keeping
LeetCode's own method name (`minTime`) for
the question. The answer can reach about
`10^5` legs of `10^5` steps of `10^5`
time, far past 32 bits, hence `i64`
throughout.

## Approaches

Each leg is independent: where you stand
after a leg is the query just served, and
the only choice is which way around the
circle to walk, so a leg costs the cheaper
of its clockwise and counterclockwise
arcs. The three arms price those arcs
three different ways; only the brute arm
walks them.

| file | mechanism |
|---|---|
| `min_time.kara` ★ | prefix sums in both directions: `pref_f` over `forward`, `pref_b` over `backward`; a clockwise leg is a difference of `pref_f` entries (wrapping through the total), a counterclockwise leg a difference of `pref_b` entries shifted by one, since it spends `backward[cur]` down to `backward[t + 1]`; O(n + q) time, O(n) space |
| `min_time_solution.kara` | the Solution template's arm: doubled-array prefix sums -- `forward` repeated for the clockwise direction and `backward` reflected and repeated for the counterclockwise one, so each leg is located by its step count (`(t - cur + n) % n` or `(cur - t + n) % n`) with no case split on which house is larger; O(n + q) time, O(n) space |
| `min_time_brute.kara` | the statement literally: for each leg, walk house by house in both directions summing the edge times stepped over, and pay the cheaper walk; no prefix sums, no step-count arithmetic; O(n * q) time, O(1) extra space |
| `differential.kara` | the three arms against an independent oracle (Dijkstra's algorithm, O(n^2) form, on the cycle graph, run per leg), fourteen more properties |

Idiomatic probing notes. Everything probed
worked as written, so there is no gap to
document: `cost_f.min(cost_b)` on `i64`
values, `Vec.filled(n + 1, 0)` for the
prefix arrays (and `Vec.filled(n, false)`
for the oracle's visited set), struct
literals collected into a `Vec[Case]` for
the harness cases, `queries.clone()` before
appending in the differential, `+=` on an
indexed element, and if/else expressions
for the two arc costs. Passing the `Vec`
arguments by name borrows them, so the
harness and differential hand the same
arrays to arm after arm without cloning;
the compiler's `redundant_clone` warning
confirmed that reading when probed with
explicit clones.

All three arms print the same 3 lines: the
two examples above plus a two-house circle
visited once and there-and-back, a leg
where one backward step beats two forward
steps and its mirror image, five houses
walked counterclockwise one step at a
time, one expensive forward edge that is
still worth taking, a single cheap
adjacent query, a tie between the two
arcs, maximum-size edges, and a route
revisiting houses in alternation, in
order: `12 4 3 10 1 4 15 104 1 4 300000
203`; a big case (n = 1000 houses, 1000
queries stepping 919 houses at a time,
edges from a fixed formula up to 100000,
raw answer 3682152282, past 2^31) (`big
case: checksum 682152261`); and 1000
random cases from the LCG (seed `3540`:
n in `2..=10`, edges in `1..=20`, 1..=12
queries, each different from the previous
house) (`1000 random cases: checksum
775164652`). Every checksum folds as
`check = (check * 131 + got) % 1000000007`
(the big case folds its single answer).
`min_time.py` mirrors the ★ arm (the same
two prefix sums) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle:
Dijkstra's algorithm in its O(n^2) form,
run on the cycle graph for every leg --
houses are nodes, house `x` has an edge to
`(x + 1) % n` costing `forward[x]` and an
edge to `(x - 1 + n) % n` costing
`backward[x]`, and the leg costs the
shortest-path distance. No prefix sums
(the star and Solution arms), no walking
both arcs (the brute arm) -- the answer
comes from graph search alone. 1000 random
cases from the LCG (seed `3540`, the same
generation as the harness).

| | property |
|---|---|
| P1 | the three arms equal the Dijkstra oracle |
| P2 | the answer lies between `qlen` times the cheapest edge and `qlen` times the cheaper full lap |
| P3 | scaling every edge time by 3 scales the answer by 3 |
| P4 | appending one more query adds exactly that leg's oracle distance |
| P5 | dropping the last query subtracts exactly the last leg |
| P6 | serving the queries, returning to house 0, then serving them again costs twice the answer plus the return leg |
| P7 | on a two-house circle the route 1, 0, 1 pays the cheaper edge out, back, and out again |
| P8 | a single query costs the oracle distance from house 0 |
| P9 | the two examples, on every arm |
| P10 | choosing per leg never loses to walking every leg in one fixed direction |
| P11 | the answer is at least the sum over legs of the cheaper edge out of each starting house |
| P12 | reflecting the circle (house `i` becomes `(-i) % n`, directions swapped) changes nothing |
| P13 | the full tour 1, 2, ..., n - 1, 0 agrees with the oracle |
| P14 | the arms agree |
| P15 | making `forward[0]` dearer by 10 cannot help, and cannot hurt by more than 10 per leg |

All 25,000 checks pass: `1000 cases:
checksum 775164652, 25000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 6,000 cases
generated in the loop from the LCG (seed
`3540`). Each case has n = 1000 houses and
1000 queries: the 1000 forward edges, then
the 1000 backward edges, are each `1 + 3 *
draw` (draw = `seed / 65536` after
advancing `seed = (seed * 1103515245 +
12345) % 2147483648`, so edges lie in
`1..=98302`), and each query is `draw %
1000`, bumped by one modulo 1000 when it
would repeat the previous house (house 0
before the first query). Generation is
inside the timed region for every
implementation; it is 3000 LCG steps per
case against the arm's 2000 prefix steps
and 1000 legs, the same order of work.
Every implementation prints `6000 cases:
checksum 686594069`; that sink was verified
on the Kara bench source (via `karac
__mir-run`), the Rust mirror, the C mirror
and the Python mirror, and `bench.sh`
checks the compiled Kara sink against the
Rust, C and Go mirrors before timing. The
workload is sized so the compiled mirrors
run in the low hundreds of milliseconds.

BENCHTAB

Measured by hand under the build lock (load about 3.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 132 ms, Rust 109 ms (195 ms overflow-checks), C 93 ms, Python 8.34 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
