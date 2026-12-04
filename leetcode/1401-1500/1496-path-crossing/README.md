# 1496. Path Crossing

Given a string `path`, where `path[i] = 'N'`, `'S'`, `'E'` or `'W'`,
each representing moving one unit north, south, east, or west,
respectively. You start at the origin `(0, 0)` on a 2D plane and walk on
the path specified by `path`. Return `true` if the path crosses itself
at any point, that is, if at any time you are on a location you have
previously visited. Return `false` otherwise.

```
path = "NES"    ->  false
path = "NESWW"  ->  true
```

**Constraints:** `1 <= path.length <= 10^4`, and `path[i]` is either
`'N'`, `'S'`, `'E'`, or `'W'`.

The arms are `fn is_path_crossing(path: String) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `is_path_crossing.kara` ★ | every point the walk reaches kept in a `Set[(i32, i32)]`; a point whose `insert` finds it already there is a crossing. O(n) |
| `is_path_crossing_sorted.kara` | every point the walk reaches listed, the list sorted, and two equal points side by side in `windows(2)` are a crossing. O(n log n) |
| `is_path_crossing_encode.kara` | each point written as one number, x times a width wider than any walk plus y, walked over `path.bytes()` and kept in a `Set[i64]`. O(n) |
| `is_path_crossing_pairs.kara` | the points reached, in order, each compared with every point before it, the step taken as `let (dx, dy) = match step { .. }`. O(n^2) |
| `is_path_crossing_solution.kara` | a Rust solution as LeetCode's Rust users write it (`HashSet::new()`, `unreachable!()` for any other step), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read on a grid, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`false
true`); six edges, one step, a step there and back, a square closed on
its last step, a long way out with no turn, a spiral that never meets
itself, and a walk that meets its start after a detour (`false true true
false false true`); the constraints' most, 10000 steps east, 5000 east
then 5000 north, and 10000 random steps (`10000 steps: false false
true`); and 3000 random paths of 1 to 12 steps (`3000 random paths: 2088
cross, checksum 605399662`). `is_path_crossing.py` mirrors the ★ arm,
and its output is byte-identical. Every arm gives the same output under
`karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the ★ arm was first written `let (mut x, mut y) = (0,
0);`, and `karac fix` moved the `mut` before the pattern in 3 fixes. The
sorted arm was first written `points.windows(2).any(..)`; `windows`
gives a `Vec` of slices, and `karac fix` added the `.into_iter()` check
asked for. The encode arm checks clean as first written. The pairs arm
was first written `let (dx, dy) = match step { 'N' => (0, 1), .. }`,
then `let x = xs[xs.len() - 1] + dx; xs.push(x)` into a `Vec[i32]`. The
tuples' literals keep the default `i64` (design.md §8 Literals), so
check refused both pushes, but said only to write an explicit `as i32`,
with no fix, where `let (dx, dy) = (0, 1)` is told that `dx`'s literal
took the default and is offered `0i32` (B-2026-12-04-51, fixed at kara c3ae575822;
its `if let` form needed B-2026-12-04-54, c2c35a5c4d). With the fix, check
names `dx` and `dy`, and `karac fix` writes the first arm `'N' => (0i32,
1i32)`, which the other arms are checked against. The Rust solution
takes one round of 10 fixes by `karac fix`'s count, and its diff is: the
`use std::collections::HashSet;` line deleted, `struct Solution;` to
`struct Solution {}`, `HashSet::new()` to `Set.new()`, `let (mut x, mut
y)` to `let mut (x, y)`, `unreachable!()` to `unreachable()`,
`!visited.insert(..)` to `not visited.insert(..)` and `Solution::` to
`Solution.`. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
on a grid: each square the walk stands on marked on a board wide enough
for any walk, from its middle, and a marked square stood on again is a
crossing. LeetCode's examples, the edges, and 1992 random paths of 1 to
14 steps. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read on a grid |
| P2 | a walk with no two opposite steps never comes back |
| P3 | the walk taken back from its end crosses as it does |
| P4 | a crossing walk still crosses with a step more |
| P5 | the walk turned a quarter crosses as it does |
| P6 | the ★ arm's answer |

All 60,000 checks pass on every arm: `2000 cases: checksum 190128158,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, comparing the
count of points with the count of different points, gives the same
checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the start never marked | P1 137, P3 201, P6 548 |
| M2 | ★: a step south taken north | P1 526, P5 945, P6 2104 |
| M3 | sorted: the points never sorted | P1 1513, P6 1513 |
| M4 | sorted: the start left out | P1 137, P3 201, P6 137 |
| M5 | encode: a step east also taken north | P1 227, P3 344, P5 448, P6 227 |
| M6 | encode: the point north of each looked up | P1 365, P2 125, P3 529, P5 512, P6 365 |
| M7 | pairs: the start never compared | P1 137, P3 201, P6 137 |
| M8 | pairs: an equal x or an equal y taken for the same point | P1 487, P2 365, P6 487 |
| M9 | solution: a step west taken east | P1 503, P5 945, P6 503 |
| M10 | solution: a new point taken for a crossing | P1 487, P2 365, P6 487 |

## Benchmarks

The bench keeps one walk of 10000 steps north and east, which never
crosses, and makes 1000 calls of the ★ arm, each with one step chosen
from the checksum so far turned south or west, so that about half the
walks cross where the step is turned and the rest walk to the end. Every
implementation prints `1000 calls over 10000 steps: checksum 202651478`.
Kāra's `Set` and Rust's `HashSet` hash with SipHash; C has no set in its
standard library, and its open-addressing set mixes the packed point
with three operations, so its time measures a cheaper hash, not the same
one.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.26 s against Rust's 0.26 s (0.28 s with overflow checks on), C's 0.05 s and Go's 0.66 s; Python takes 1.6 s.
