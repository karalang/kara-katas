# 3661. Maximum Walls Destroyed by Robots

Robots stand on an endless line.
`robots[i]` is the position of the ith
robot, `distance[i]` is how far its one
bullet can travel, and `walls[j]` is the
position of the jth wall. Every robot
fires its bullet either left or right, at
most `distance[i]` metres; the bullet
destroys every wall in its path within
range, but robots are fixed obstacles -- a
bullet that reaches another robot stops
there and goes no further. A wall may
share a robot's position, and that robot
can destroy it; robots themselves are
never destroyed. Return the maximum number
of unique walls that can be destroyed.

```
robots = [4], distance = [3],
    walls = [1, 10] -> 1
robots = [10, 2], distance = [5, 1],
    walls = [5, 2, 7] -> 3
robots = [1, 2], distance = [100, 1],
    walls = [10] -> 0
```

In the first example the robot at 4 fires
left, covering `[1, 4]` and destroying the
wall at 1; the wall at 10 is out of range.
In the second the robot at 10 fires left
over `[5, 10]`, destroying the walls at 5
and 7, and the robot at 2 fires left over
`[1, 2]`, destroying the wall on its own
position, so all three walls fall. In the
third the only robot that could reach the
wall at 10 is the one at 1, but its shot
to the right is blocked by the robot at 2,
and that robot's own range is 1, so no
wall falls.

**Constraints:** `1 <= robots.length ==
distance.length <= 10^5`, `1 <=
walls.length <= 10^5`, `1 <= robots[i],
walls[j] <= 10^9`, `1 <= distance[i] <=
10^5`, all robot positions unique, all
wall positions unique. Each arm is `fn
max_walls(robots: ref Vec[i64], distance:
ref Vec[i64], walls: ref Vec[i64]) -> i64`
(the solution arm as `Solution.max_walls`;
the brute arm as `max_walls_brute`). The
arms also answer degenerate cases outside
the constraints: empty robots or walls,
and a distance array whose length differs
from the robots', answer 0, and a negative
distance behaves as 0, destroying only the
robot's own wall.

Sort the robots by position. A wall
strictly between two neighbouring robots
can only be destroyed by one of those two:
any other robot's bullet stops at the
nearer neighbour first. A wall on a
robot's own position is destroyed by that
robot whichever way it fires, and by no
other, since a neighbour's bullet stops at
that robot. The two end stretches belong
to the end robots alone. So choices
interact only across each gap between
neighbours, where the left robot firing
right and the right robot firing left may
both reach some of the same walls -- and
those shared walls must be counted once.
That is a chain of binary choices with
only adjacent interaction, so a dynamic
program over the sorted robots with one
bit of state -- a neighbouring robot's
direction -- is enough, provided the
counting clips each shot so no wall is
counted by two robots.

## Approaches

The star arm runs the program forward, its
state the previous robot's direction. A
right shot is clipped at the next robot,
counting walls in `[pos, min(pos + dist,
next - 1)]`; a left shot counts the gap
behind it, clipped at the previous robot
and, when that robot fired right, clipped
further past its reach, so gap walls it
already took are not counted again.
Interval counts are binary searches over
the sorted walls. The Solution arm instead
builds, for each robot, the best total
through it under each direction the *next*
robot might fire: its left shot then needs
no clipping against the previous robot,
whose right shot was already clipped
against this robot firing left, while its
right shot is clipped at the next robot
and further to end before that robot's
left reach when it fires left, splitting
the gap ahead with no double count. The
table is filled left to right keeping two
states, so no recursion depth grows with
the robot count. The brute arm is the
statement literally: every assignment of
directions is tried, and at each
assignment every wall is tested against
every robot -- in the direction fired,
within range, and with no other robot
between shooter and wall, a robot on the
wall's own position included. It sorts
nothing and assumes no gap structure,
which is what lets it validate the other
arms' modelling. The differential checks
all three against an independent oracle
that decomposes the line into own-position
walls, end stretches and gaps, counting
each gap's walls by scanning the whole
wall array.

| file | mechanism |
|---|---|
| `max_walls.kara` ★ | forward program over sorted robots, state the previous robot's direction; right shots clipped at the next robot, left shots clipped past the previous robot's right reach when it fired right; interval counts by `partition_point` over sorted walls; `O((n + m) log (n + m))` time, `O(n + m)` space |
| `max_walls_solution.kara` | the Solution template's arm: next-direction state table filled left to right, left shots unclipped against the previous robot, right shots clipped before the next robot's left reach when it fires left; interval counts by `partition_point`; `O((n + m) log (n + m))` time, `O(n + m)` space |
| `max_walls_brute.kara` | literal definition: recursion over every direction assignment, each wall tested against each robot for direction, range and blocking; exponential, small robot counts only |
| `differential.kara` | the three arms against an independent oracle (own-position, end and gap decomposition, gap walls counted by full scans -- no binary search, no interval clipping), twenty-three properties in all, plus the structured harness cases, degenerate inputs, arrays at the `n = m = 10^5` ceiling, the 200 big-case arrays, and the 1000 random cases |

Idiomatic probing notes. Pairing positions
with distances in a `Vec[(i64, i64)]` and
ordering them with `pairs.sort_by_key(|p|
p.0)`; sorting the borrowed walls with
`walls.clone().sorted()`; counting an
interval with two `partition_point` calls;
clamping a distance with
`distance[i].max(0)`; drawing distinct
random positions by rejection with
`robots.contains(p)` inside a `while`
loop; and carrying the brute arm's
direction array by `mut ref` through its
recursion were all probed with `karac
check` and runs and work as written. No
gaps (classification: none).

All three arms print the same 3 lines. The
first line is the three examples (1, 3, 0)
plus extras, in order: a wall on the robot
itself (1); a left shot reaching exactly
to its limit (2); a right shot sweeping
three walls (3); no wall in range either
way (0); the robot's own wall plus one
side (2); both robots firing into the gap
between them (3); a wall on the
neighbouring robot, destroyed by that
robot and not by the long shot into it
(1); a wall just past the neighbour,
reached by the neighbour's own short shot
(1), and one step further, reached by
nobody (0); both robots firing into one
gap, its three walls counted once (3); the
two end shots beating the shared middle
wall (4); a gap worth more than either end
(4); adjacent robots firing outward over
every wall (6); the end-shot case with
robots and walls unsorted (4); walls only
on the robots themselves (2); a chain of
four robots over twelve walls, all but one
destroyed (11); shared walls plus both gap
walls of a three-robot chain (5); the
position and distance ceilings together
(2); three robots whose inward shots each
cover a pair of gap walls (5); a middle
robot with the long reach taking both gaps
(4); four robots trading ends against gaps
(7); a six-robot, fifty-seven-wall case
answering 37; and a zero-distance robot
destroying only its own wall (1): `1 3 0 1
2 3 0 2 3 1 1 0 3 4 4 6 4 2 11 5 2 5 4 7
37 1`; a big case folding 200
deterministic cases of six robots at `2 +
4i + (t + i) % 3` with distances `1 + (t +
2i) % 7` and fourteen walls at `1 + (5j +
t) % 29` for `t` in `0..200` (`big case:
checksum 50441648`); and 1000 random cases
from the LCG (seed `3661`: 1 to 8 robots
at distinct positions in `1..16` drawn by
rejection, distances in `1..6`, 1 to 12
walls at distinct positions in `1..16`,
small enough for the brute arm's
assignment search, with 510 cases
destroying every wall and 490 leaving at
least one standing) (`1000 random cases:
checksum 144933132`). Every checksum folds
an answer as `check = (check * 131 + ans)
% 1000000007`. `max_walls.py` mirrors the
★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no counting mechanism with
any arm: it decomposes the line into the
walls on robots' own positions, the two
end stretches, and the gap between each
pair of neighbouring robots, and counts
each gap's walls by scanning the whole
wall array -- how many the left robot's
right shot reaches, how many the right
robot's left shot reaches, and how many
either reaches -- with no binary search
and no interval clipping. Its program adds
a gap's reward when the robot on its right
is reached, choosing the reward from the
pair of directions around the gap. It does
share the sorted-gap modelling with the
star and Solution arms; the brute arm,
which tries every assignment and tests
every wall against every robot literally,
is what validates that modelling against
the statement, and it agrees with the
oracle on every case. Cases are 1000
random cases from the LCG (seed `3661`,
the same generation as the harness), the
200 deterministic big-case arrays, the
structured harness cases, degenerate
inputs (empty robots, a mismatched
distance array, empty walls, a negative
distance, zero distances, and a robot and
wall at position 0), and arrays at the
length ceiling (robots at `3i + 2` with
distance 1 destroying every wall at `3i +
1`, answering 100000; robots at `10i + 5`
with distance 3 reaching no wall at `10i +
1`, answering 0; and a varied array where
the star and Solution arms must agree;
brute arm and oracle excluded, since their
assignment search and gap scans are for
small cases). The checksum folds in each
oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal assignment check) |
| P4 | the arms agree with each other |
| P5 | the examples, 1, 3, and 0 |
| P6 | the answer does not exceed the number of walls |
| P7 | the answer is at least the number of walls on robots' own positions |
| P8 | with every distance zeroed, exactly the shared walls fall |
| P9 | reversing the robot order, distances carried along, changes nothing |
| P10 | reversing the wall order changes nothing |
| P11 | translating every position by 100 changes nothing |
| P12 | scaling every position and distance by 2 changes nothing |
| P13 | lengthening every distance by 3 does not decrease the answer |
| P14 | adding a wall far beyond every bullet changes nothing |
| P15 | adding a far-away robot with a wall on its own position adds exactly one |
| P16 | with no walls standing, the answer is 0 |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate inputs against the oracle, and arrays at the `n = m = 10^5` ceiling on the star and Solution arms |
| P21 | the 200 big-case arrays, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | cases destroying every wall and cases leaving at least one standing both actually occur among the random cases (510 and 490) |

All 17,709 checks pass: `1000 cases:
checksum 144933132, 17709 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 48 cases
generated in the loop. Each case has 10000
robots and 10000 walls. Positions are a
modular permutation of `1..999983` (999983
is prime): robot `i` stands at `1 + (i *
104729 + robot_offset) % 999983` and wall
`j` at `1 + (j * 99991 + wall_offset) %
999983`, the offsets drawn from the LCG
seeded `3661` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`), continuing across cases,
so both arrays arrive unsorted and the
sorts are real work. Each distance is `1 +
draw % 250`, drawn between the two
offsets; sorted neighbours stand about 100
apart, so a bullet reaches across roughly
two gaps and the direction choices
genuinely trade off. Answers run from 8957
to 9117 of the 10000 walls. The work is
the two sorts, then the forward program's
binary-search interval counts, on top of
the same generation loop every
implementation runs. Generation is inside
the timed region for every implementation.
The sink folds every answer as `check =
(check * 131 + ans) % 1000000007`. Every
implementation prints `48 cases: checksum
142689484`; that sink was verified on the
Kara bench source (`karac check` and
`karac __mir-run`), the Rust mirror
(`rustc -O`, and the overflow-checks
twin), the C mirror (`clang -O3`) and the
Python mirror. The C mirror keeps its
pairs and walls in fixed arrays sized for
this workload and sorts them with `qsort`,
where the other mirrors allocate vectors
per case; the program itself is the same.
The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`,
builds with `karac build --release`); the
Go mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.6-1.5, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 107 ms |
| Rust (`rustc -O`) | 135 ms |
| Rust (`rustc -O`, overflow-checks) | 117 ms |
| C (`clang -O3`) | 274 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.29 s |
