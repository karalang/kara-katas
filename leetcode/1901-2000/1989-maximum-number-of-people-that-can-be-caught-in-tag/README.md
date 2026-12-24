# 1989. Maximum Number of People That Can Be Caught in Tag

You are playing tag. `team` is a 0-indexed array of 0s and 1s:
0 is a person who is not "it", 1 is a person who is "it". A
person who is "it" at index `i` can catch any one person who is
not "it" whose index is in `[i - dist, i + dist]` (inclusive).
Each person who is "it" catches at most one person, and each
person can be caught at most once. Return the maximum number of
people who can be caught.

```
team = [0, 1, 0, 1, 0], dist = 3  ->  2
team = [1], dist = 1              ->  0
team = [0], dist = 1              ->  0
```

**Constraints:** `1 <= team.length <= 10^5`, every element of
`team` is 0 or 1, `1 <= dist <= team.length`. The harness big
line uses a random team of 100000; the brute arm's backtracking
keeps its random cases to 1 to 10 people.

Each arm is `fn max_people_caught_tag(team: Vec[i64], dist: i64)
-> i64` (the solution arm as `Solution.max_people_caught_tag`,
taking `own Vec[i64]`; the brute arm as
`max_people_caught_tag_brute`). Splitting the line into the
catcher indices and the target indices, both already increasing,
the leftmost-reachable greedy is optimal: walk both queues
together, drop a target that has fallen left of the current
catcher's reach (no later catcher reaches it either), let the
catcher take the leftmost target inside the reach (any optimal
matching can be rearranged to use that target), and move past a
catcher whose reach ends before the next target.

## Approaches

| file | mechanism |
|---|---|
| `max_people_caught_tag.kara` ★ | catcher/target index queues built by scan, then a two-pointer greedy walk: drop out-of-reach-left targets, catch the leftmost reachable one. O(n) |
| `max_people_caught_tag_solution.kara` | the Solution template's arm: the same greedy, but the queues are real `VecDeque`s built by `enumerate` + `filter_map` + `collect`, walked with `pop_front` and peeked with `front`. O(n) |
| `max_people_caught_tag_brute.kara` | the matching literally, by backtracking: each catcher catches nobody or any one uncaught target within `dist`, best total over every choice. Exponential in the team size |
| `differential.kara` | the three arms against a bipartite-matching oracle (Kuhn's augmenting paths), five more properties |

One language gap showed up while probing the solution arm:
`enumerate` + `filter_map` + `collect` into a `VecDeque[i64]`,
`front` returning `Option[i64]`, and `pop_front` all work as
written, but collecting `team.iter().enumerate().partition(...)`
into a `(Vec[(i64, i64)], Vec[(i64, i64)])` is `E0200` --
`enumerate` yields `(i64, ref i64)` pairs, so the partitions
come out as `(Vec[(i64, ref i64)], Vec[(i64, ref i64)])` and
need a `map(|p| (p.0, p.1))` first to own the values. The
solution arm's two `filter_map` passes sidestep it because
`p.0` is already an owned index.

The star and solution arms print the same 3 lines: the examples
above plus `[1, 0, 0, 1, 0]`/`dist 1`, `[1, 1, 0, 0]`/`dist 1`,
`[0, 0, 0]`/`dist 3`, `[1, 0]`/`dist 1`, `[0, 1]`/`dist 1`,
`[1, 0, 0]`/`dist 1`, `[0, 0, 1]`/`dist 1`,
`[1, 0, 0, 0, 1]`/`dist 2` and `[0, 1, 1, 0]`/`dist 1`
(`2 0 0 2 1 0 1 1 1 1 2 2`); a random team of 100000 people
(each 0 or 1 from the LCG, `dist` 1 to 4 drawn first)
(`big array: 100000 elements, dist 4, 42710 caught`); and 2000
random cases of 1 to 12 people with `dist` 1 to n (`2000 random
cases: 4477 caught, checksum 230549581`).
`max_people_caught_tag.py` mirrors the ★ arm, and its output is
byte-identical. The brute arm prints the same first line, then
2000 small random cases of 1 to 10 people from the same
generation recipe (`2000 small random cases: 3593 caught,
checksum 638306884`), since its backtracking cannot take the
big line.

## Differential

`differential.kara` holds copies of the three arms and a
bipartite-matching oracle (Kuhn's algorithm: each catcher in
turn searches for an augmenting path through the targets within
`dist`, reassigning along the way -- neither the greedy choice
nor exhaustive search). 1500 random cases of 1 to 10 people,
`dist` 1 to n.

| | property |
|---|---|
| P1 | the three arms equal the matching oracle |
| P2 | the answer is at most the smaller of the catcher and target counts |
| P3 | at `dist = n` the answer is exactly that smaller count |
| P4 | reversing the team changes nothing |
| P5 | a larger `dist` never catches fewer |
| P6 | the arms agree |

All 13,500 checks pass: `1500 cases: checksum 472881227, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 50000-element random
teams from the LCG: each person 0 or 1, `dist` 1 to 4 drawn
first each round, so the per-round count is substantial and
varying. Every implementation prints `100 rounds of 50000 random
teams: checksum 382892283`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.6
at the start and 2.1 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 87 ms, Rust 154 ms (148 ms with overflow checks on),
C 100 ms, and Python 3.17 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
