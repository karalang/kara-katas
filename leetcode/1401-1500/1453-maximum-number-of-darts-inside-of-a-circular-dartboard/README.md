# 1453. Maximum Number of Darts Inside of a Circular Dartboard

Given `points` (dart positions) and a radius `r`, return the maximum
number of darts that can lie inside or on a circle of radius `r`
placed anywhere.

```
points = [[-2,0],[2,0],[0,2],[0,-2]], r = 2                    ->  4
points = [[-3,0],[3,0],[2,6],[5,4],[0,9],[7,8]], r = 5        ->  5
```

**Constraints:** `1 <= points.length <= 100`, coordinates within
`[-1000, 1000]`, `1 <= r <= 5000`.

Each arm is `fn num_points(points: Vec[Vec[i32]], r: i32) -> i32`
(the solution arm as `Solution.num_points`). Geometry is `f64`
(`sqrt`, `atan2`, `acos` all present); only the integer count leaves
each arm, with a `1e-9` tolerance on rim membership, so results are
exact across implementations.

## Approaches

| file | mechanism |
|---|---|
| `num_points.kara` ★ | an optimal circle slides until two darts sit on its rim: try both centers each pair defines, plus each dart as center, and count inside. O(n^3) |
| `num_points_solution.kara` | the Solution template's arm: fix one dart on the rim, sweep the center angle; each other dart contributes an angular interval (`atan2`/`acos`) of centers covering it, events sorted with starts before ends. O(n^2 log n) |
| `num_points_brute.kara` | enumerate every candidate center into a list first, then count against each. O(n^3) |
| `differential.kara` | the three arms against the candidate-center enumeration, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's two
examples, a single dart, two darts too far apart, and a doubled dart
(`4 5 1 1 3`); 300 points in a 101x101 square at `r = 10` (`300
points: 19`); and 2000 random cases of 1 to 12 points in an 11x11
square, `r` from 1 to 5 (`2000 random cases: 7614 in all, checksum
583428349`). The brute arm prints the same first and third lines, but
its big line runs the first 100 of the 300 points (`first 100 of 300
points: 11`). `num_points.py` mirrors the ★ arm, and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the literal
candidate-center enumeration. 1200 random cases of 1 to 10 points.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the count is between 1 and the number of darts |
| P3 | a bigger board never holds fewer |
| P4 | translation changes nothing |
| P5 | reflection changes nothing |
| P6 | the ★ arm's answer |

All 9,600 checks pass: `1200 cases: checksum 927113661, 9600 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 60 points in a 51x51
square, `r = 10`. Every implementation prints
`100 rounds of 60 points: checksum 241025183`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
