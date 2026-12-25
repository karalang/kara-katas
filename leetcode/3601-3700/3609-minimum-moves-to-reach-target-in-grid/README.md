# 3609. Minimum Moves to Reach Target in Grid

You are given a start point
`(sx, sy)` and a target point
`(tx, ty)`. In one move, from
`(x, y)` let `m = max(x, y)` and
go to `(x + m, y)` or
`(x, y + m)`. Return the minimum
number of moves to reach the
target, or `-1` when it cannot
be reached.

```
(1, 2) -> (5, 4) = 2
(0, 1) -> (2, 3) = 3
(1, 1) -> (2, 2) = -1
```

In the first example
`(1, 2) -> (1, 4) -> (5, 4)`. In
the second `(0, 1) -> (1, 1) ->
(2, 1) -> (2, 3)`, passing
through the diagonal. In the
third the target `(2, 2)` can
only be entered from `(2, 0)` or
`(0, 2)`, and neither leads back
to `(1, 1)`, so it is
unreachable.

**Constraints:** `0 <= sx <= tx
<= 10^9`, `0 <= sy <= ty <=
10^9`. Each arm is `fn
min_moves(sx: i64, sy: i64, tx:
i64, ty: i64) -> i64` (the
solution arm as
`Solution.min_moves`; the brute
arm as `min_moves_brute`).

## Approaches

Run the process backwards. A
state `(x, y)` with `x > y` has
at most one predecessor: it came
from `(a, y)` with `a + max(a,
y) = x`, so either `a < y` and
`a = x - y`, which needs
`x < 2y`, or `a >= y` and
`x = 2a`, which needs `x >= 2y`
and `x` even; it cannot have
come from raising the second
coordinate, since that leaves
the first at least as large as
the result. Symmetrically for
`y > x`. So the reverse chain
from the target is forced --
subtract the smaller coordinate
when the larger is less than
twice it, halve the larger when
it is at least twice it, dying
when that larger coordinate is
odd -- and the only choice in
the whole problem is on the
diagonal: `(t, t)` with `t > 0`
is reached exactly from `(t, 0)`
and `(0, t)`, the one step that
creates equal coordinates, so
both branches are tried and the
cheaper taken. Two consequences
are worth naming. A diagonal
target with both start
coordinates positive is
unreachable unless it is the
start, since each branch has a
zero coordinate below the
start's. And on an axis the
chain only halves, so `(x, 0)`
reaches `(sx, 0)` exactly when
`x` is `sx` times a power of
two, which one division
settles; the start `(0, 0)`
never moves at all. Because the
chain is forced, its length is
the minimum, and the diagonal
branch is the only place a
minimum is taken.

The star arm walks that chain
iteratively and batches
consecutive halvings: the batch
count is the smallest of the
exponent of `2` in the larger
coordinate (`trailing_zeros`),
the number of halvings before it
drops below twice the smaller
coordinate, and -- when the
smaller coordinate already
equals the start's -- the number
before it would jump over the
start coordinate, so landing
exactly on the start is never
skipped (from `(24, 1)` toward
`(6, 1)` the batch is `2`, not
the `3` that `trailing_zeros`
alone would give). A batch of
zero is the odd-coordinate
death. The Solution arm is the
same chain one step at a time,
as a recursion with no batching
and no axis shortcut. The brute
arm assumes none of this: it is
a forward breadth-first search
from the start, level by level,
pruning states that overshoot
the target. The differential
checks all three against an
independent forward BFS oracle
(queue plus parallel distance
list), including an exhaustive
sweep of every start and target
with coordinates in `0..12`.

| file | mechanism |
|---|---|
| `min_moves.kara` ★ | forced reverse chain from the target, iterative: subtract the smaller coordinate when the larger is less than twice it, batch consecutive halvings by `min(trailing_zeros, halving-phase length, start-landing cap)`, axis states settled by one division (power-of-two multiple), diagonal states branch to both axis predecessors and take the cheaper; `O(log max(tx, ty))` steps |
| `min_moves_solution.kara` | the Solution template's arm: the same forced reverse chain as a one-step recursion -- subtract, halve (odd larger coordinate at least twice the smaller dies), diagonal branches to `(t, 0)` and `(0, t)` -- with no batching and no axis shortcut; `O(log max(tx, ty))` depth |
| `min_moves_brute.kara` | the statement literally: forward breadth-first search from the start, level by level, visited states in a linearly scanned list, states overshooting the target in either coordinate pruned; exponential in the answer, small cases only |
| `differential.kara` | the three arms against an independent oracle (forward BFS with a queue and parallel distance list -- no predecessor analysis, no forced chain, no diagonal branching, no batched halvings, and not the brute arm's level frontier), nineteen properties in all, plus the structured harness cases, the 200 constructed big cases, and an exhaustive sweep of all starts and targets with coordinates in `0..12` |

Idiomatic probing notes. `max`,
`min` and `trailing_zeros` are
all std: `max(a, b)`,
`a.max(b)`, `i64.max(a, b)`,
`min(a, b)`, `a.trailing_zeros()`
and `i64.trailing_zeros(a)` were
probed with `karac check` and a
run (`24.trailing_zeros()` is
`3`, `536870912.trailing_zeros()`
is `29`) and all work, so the
arms use `max(x, y)` for the
move size and `trailing_zeros`
for the halving batch.
`a.bit_length()` does not exist
(probed, undefined), so the
halving-phase length is counted
by a short division loop instead
of a bit-length subtraction
(classification: unfiled
candidate gap, no std
`bit_length`; not needed for
correctness here, and no ledger
entry for it was found).
Recursion, 4-tuples for the
harness cases, `Vec[(i64, i64)]`
frontiers, `>>` shifts, and
answers printed through
`f"{ans}"` collected into a
`Vec[String]` and joined all
checked and ran as written. No
other gaps (classification: none
beyond the `bit_length`
candidate above).

All three arms print the same 3
lines. The first line is the
answers of the three examples
above (`2`, `3`, `-1`) plus
extras, in order: the stuck
start `(0, 0)` at its target
(`0`), off it to `(1, 1)` and to
`(3, 0)` (both `-1`), a start
already at the target (`0`), one
move onto the diagonal from
`(0, 1)`, `(1, 0)`, `(0, 2)` and
`(2, 0)` (`1` each), axis
doubling `(1, 0) -> (8, 0)` and
`(0, 1) -> (0, 8)` (`3` each), an
axis target that is not a
power-of-two multiple,
`(1, 0) -> (7, 0)` (`-1`),
`(3, 0) -> (12, 0)` (`2`),
diagonal targets reached through
an axis branch -- `(3, 0)` and
`(0, 3)` to `(24, 24)` and
`(5, 0)` and `(0, 5)` to
`(40, 40)` (`4` each) -- diagonal
targets from a both-positive
start, `(2, 2) -> (8, 8)` and
`(1, 1) -> (4, 4)` (both `-1`),
`(0, 1) -> (0, 7)` (`-1`),
halving batches landing exactly
on the start, `(6, 1) -> (24, 1)`
(`2`) and `(3, 1) -> (12, 1)`
(`2`), a batch dying on an odd
coordinate, `(6, 1) -> (36, 1)`
(`-1`: `36 -> 18 -> 9`, odd where
it must halve), a subtraction
into a dead halving,
`(1, 2) -> (3, 4)` (`-1`), a
diagonal target above a
both-positive start,
`(2, 3) -> (5, 5)` (`-1`), one
forward move each way from
`(4, 6)` (`1`, `1`), an overshoot
with no way back,
`(4, 6) -> (16, 6)` (`-1`), one
move from `(10, 15)` to
`(25, 15)` (`1`), and axis
doubling at ceiling scale,
`(1, 0) -> (536870912, 0)` and
`(0, 1) -> (0, 536870912)` (`29`
each; the brute arm's BFS stays
on the axis, since every
off-axis state overshoots the
zero target coordinate): `2 3 -1
0 -1 -1 0 1 1 1 1 3 3 -1 2 4 4 4
4 -1 -1 -1 2 -1 2 -1 -1 1 1 -1 1
29 29`; a big case folding the
answers of 200 cases built by
construction from the LCG (seed
`3609` -- start coordinates
uniform in `0..20`, a `(0, 0)`
start nudged to `(0, 1)`, then
`4..8` forward moves in
LCG-chosen directions, so every
target is reachable in at most
`8` moves and the brute arm's
BFS explores at most a few
hundred states) (`big case:
checksum 968692410`); and 1000
random cases from the LCG (seed
`3609`: half built the same way
from a start in `0..6` with
`0..6` forward moves, half a
random box -- start coordinates
uniform in `0..12`, target
coordinates the start plus a
uniform `0..12` -- so `-1`, `0`,
`1` and larger answers all
recur) (`1000 random cases:
checksum 440111033`). Every
checksum folds an answer as
`check = (check * 131 + ans + 1)
% 1000000007`, the `+1` keeping
the `-1` answers in the fold.
`min_moves.py` mirrors the ★ arm
and its output is
byte-identical.

## Differential

`differential.kara` holds copies
of the three arms and an
independent oracle. The oracle
shares no mechanism with the
reverse arms: it is a forward
breadth-first search from the
start, a queue of states with a
parallel distance list,
expanding both moves and pruning
states that overshoot the target
-- no predecessor analysis, no
forced chain, no diagonal
branching, no batched halvings
-- and it is written differently
from the brute arm's
level-by-level frontier
expansion. Cases are 1000 random
cases from the LCG (seed `3609`,
the same generation as the
harness), the 200 constructed
big cases, the structured
harness cases, and an exhaustive
sweep of every start and target
with coordinates in `0..12`
(8281 cases, all three arms
against the oracle in each).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `2`, `3` and `-1`, on the star arm |
| P6 | the answer is `-1` or a plausible move count (at most `40` on these cases) |
| P7 | swapping the coordinates leaves the answer unchanged |
| P8 | scaling every coordinate by `2` leaves the answer unchanged |
| P9 | the start is its own target in `0` moves |
| P10 | one forward move from the start is exactly `1` move away, either direction |
| P11 | a diagonal target above a both-positive start is unreachable |
| P12 | the stuck start `(0, 0)` reaches only itself |
| P13 | on an axis the answer is the power-of-two rule, computed literally, on both axes |
| P14 | each generated case is in the valid domain: coordinates nonnegative, target at least the start, target coordinates at most `384` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P16 | the structured harness cases, all arms against the oracle (the two axis cases at `536870912` stay one-dimensional under the overshoot prune) |
| P17 | the 200 constructed big cases, star arm against the oracle, each answer between `0` and `8`, folding to the harness big checksum |
| P18 | exhaustive: every start and target with coordinates in `0..12`, all three arms against the oracle |
| P19 | answers `-1`, `0` and at least `2` all actually occur among the random cases |

All 22,789 checks pass: `1000
cases: checksum 440111033, 22789
checks over 3 arms: 0 failures`.
The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on
100000 queries generated in the
loop from the LCG seeded `3609`
(`state = (state * 1103515245 +
12345) % 2147483648`, draw
`state / 65536`), continuing
across queries. Even queries are
reachable by construction: a
start with coordinates uniform
in `0..999` (a `(0, 0)` start
nudged to `(0, 1)`), then 24
forward moves whose directions
are the bits of two draws, a
move skipped when it would pass
`1000000000`. Odd queries are
random boxes: each coordinate is
`(draw * 32768 + draw) %
1000000000`, the start the
smaller and the target the larger
of two such values per axis, so
coordinates reach the `10^9`
ceiling and the reverse chains
run their full length.
Generation is inside the timed
region for every implementation.
The sink folds every answer as
`check = (check * 131 + ans + 1)
% 1000000007`. Every
implementation prints `100000
cases: checksum 388574687`; that
sink was verified on the Kara
bench source (`karac check` and
`karac __mir-run`, and a
`karac build --release` binary),
the Rust mirror (`rustc -O`, and
the overflow-checks twin), the C
mirror (`clang -O3`) and the
Python mirror. The Kara bench
binary is built and measured by
the coordinator; the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 26 ms, Rust 24 ms (24 ms overflow-checks), C 24 ms, Python 1130 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
