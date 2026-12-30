# 3710. Maximum Partition Factor

You are given a 2D integer array
`points`, where `points[i] = [xi, yi]`
is the i-th point. The Manhattan
distance between two points is
`|xi - xj| + |yi - yj|`. Split the `n`
points into exactly two non-empty
groups; the partition factor of a split
is the minimum Manhattan distance among
all unordered pairs of points in the
same group. Return the maximum possible
partition factor. A group of size 1
contributes no pairs; when `n = 2` there
are no same-group pairs and the factor
is defined as 0.

```
points = [[0,0],[0,2],[2,0],[2,2]] -> 4
points = [[0,0],[0,1],[10,0]] -> 11
```

This is a public problem; the statement,
examples and constraints here follow the
LeetCode problem. Constraints:
`2 <= points.length <= 500` and
`-10^8 <= xi, yi <= 10^8`, so a distance
is at most `4 * 10^8` and fits `i64`.
Each arm takes `points: ref
Vec[Vec[i64]]` and returns `i64` (the
Solution arm as
`Solution.max_partition_factor`, the
brute arm as
`max_partition_factor_brute`). The arms
also answer outside the constraints:
fewer than 3 points answer 0.

The trap is the strict inequality. For a
candidate `d`, pairs closer than `d`
cannot share a group, but pairs at
exactly `d` may; testing `dist <= d`
edges answers one distance too low on
the square example. The second trap is
`n = 2`: the only split has no
same-group pair, so the answer is the
defined 0, not the pair's distance.

## Approaches

The star arm collects every pair
distance, sorts them, and
binary-searches the largest feasible
candidate, where feasibility of `d` is
bipartiteness of the graph of pairs with
`dist < d`, tested by stack-based
two-colouring. Feasibility is monotone
and the optimum is a pair distance or 0.
A colouring using one side only still
certifies `d`: an edge forces both
sides, and with no edges a singleton
plus the rest works. The Solution arm
keeps the binary search but tests
feasibility with a parity union-find:
every close pair must lie on opposite
sides, union records the xor between
roots, and an even-parity conflict
rejects `d`. The brute arm transcribes
the definition: assign points one at a
time to two groups (point 0 fixed in
group 0), track the running minimum
same-group distance, prune branches that
cannot beat the best, and record
complete non-empty splits. The
differential oracle walks candidate
distances from largest to smallest and
backtracks point by point trying both
sides -- no binary search, no graph
colouring, no union-find, no running
minimum.

| file | mechanism |
|---|---|
| `maximum_partition_factor.kara` ★ | sorted pair distances + binary search; bipartite check by stack two-colouring of `dist < d` pairs; `O(n^2 log n)` |
| `maximum_partition_factor_solution.kara` | same search; feasibility by parity union-find over close pairs; `O(n^2 log n)` |
| `maximum_partition_factor_brute.kara` | recursive two-group assignment with running minimum and pruning; `O(2^n * n)` worst case |
| `differential.kara` | three arms against a descending-candidate backtracking oracle; structured cases, every subset of a 3-by-2 grid, 20 big cases, 1000 random cases, n = 500 scale cases (star and Solution) |

Idiomatic probing notes. `Vec[Vec[i64]]`
points indexed `points[i][0]`,
`(a - b).abs()`, `Vec.filled` colour
tables, stack `pop().unwrap()`,
`distances.sort()`, recursion with
`mut ref Vec[i64]` / `mut ref i64`, xor
on parities, `.clone()` to copy a point
out of a collection (E0515 names it),
and `shown.join(" ")` were all probed
with `karac check` and runs and work as
written. No gaps in the kata itself
(classification: none); no silent
workaround was needed.

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a, checked `--help`
2026-12-30); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
with likely user mistakes introduced.
Three mistakes were introduced into
copies of the star arm. (1) Rust path
`Vec::new()` for the distances vector:
`error[E0001]: `Vec::new` is Rust's `::`
path -- Kāra writes a path with `.`:
`Vec.new`` -- `karac fix` applied the
`::` → `.` edit and the copy rechecked
clean. (2) Rust `&&` for `and` in the
bipartite edge test: `error[E0001]: the
`&&` operator is not used in Kāra; use
`and` instead` -- fix applied `&&` →
`and`, recheck clean (the JSON
diagnostic carried no `fix_diff`, but
`karac fix` still applied it). (3)
Python `len(points)` for
`points.len()`: `error[E0100]: undefined
name 'len': `len` is a method:
`v.len()`` -- fix rewrote it to
`points.len()`, recheck clean. All
three fixed cleanly; no misleads, no
failures, no gap filed for this kata
(classification: none).

All three arms print the same 3 lines.
The first line is the two examples plus
extras: `4 11 0 0 2 3 20 7 4 20 0 0 10
8` (the `n = 2` definition, three
identical points, a 3-point line, a
4-point line answering 3, the square of
side 10 answering 20, a triangle
answering 7, diagonal points, a spaced
line, singleton and empty out of
constraint, a duplicate pair plus a far
point answering 10, and five diagonal
points answering 8). Then a big case:
20 cases of 16 points with coordinates
in -10..10 from the LCG (seed 3710)
(`big case: checksum 303765449`); and
1000 random cases from the LCG (seed
3710 fresh, `n` in 2..10, coordinates in
-5..5) (`1000 random cases: checksum
736492471`). Every checksum folds an
answer as `check = (check * 131 + got) %
1000000007`.
`maximum_partition_factor.py` mirrors
the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and the independent oracle
described above. Cases are the
structured harness cases, every subset
of the 3-by-2 grid, the 20 big harness
cases, the 1000 random harness cases
(with reversal invariance and
determinism checked per case), and
constraint-scale cases at `n = 500` on
the star and Solution arms: points on a
line 10 apart answer 20, 500 copies of
one point answer 0, and two far-apart
duplicate clusters answer 0.

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is non-negative |
| P6 | the LeetCode examples and structured cases: 4, 11, 0, 0, 2, 3, 20, 7, 4, 20, 0, 0, 10, 8 |
| P7 | exhaustive subsets of the 3-by-2 grid, all arms against the oracle |
| P8 | the 20 big cases fold to the harness big checksum 303765449 |
| P9 | the 1000 random cases fold to 736492471 |
| P10 | zero answers (118), answers >= 10 (69), n = 2 (112, all answering 0) and n = 10 (116) occur in those counts |
| P11 | reversing the point order does not change the star answer |
| P12 | the star arm is deterministic |
| P13-P15 | constraint scale at n = 500: line answers 20, identical points 0, duplicate clusters 0 (star and Solution) |

All 7,628 checks pass: `1000 cases:
checksum 736492471, 7628 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 60 cases
generated in the loop, each 90 points
with coordinates in -1000..999 from the
LCG seeded 3710, continuing across
cases. Generation is inside the timed
region for every implementation. The
sink folds each answer with
`fold(check, ans) = (check * 131 + ans)
% 1000000007`; every implementation
prints `60 cases: checksum 414924152`;
that sink was verified on the Kara bench
source (`karac check`, and the built
binary in the bench run), the Rust
mirror (`rustc -O`, with and without
overflow checks), the C mirror
(`clang -O3`) and the Python mirror.
`bench.sh` is generated by
`scripts/new-bench.sh` and builds with
`karac build --release`; the Go mirror
is untested, no Go toolchain in this
environment.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load elevated at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 16 ms |
| Rust (`rustc -O`) | 14 ms |
| Rust (`rustc -O`, overflow-checks) | 22 ms |
| C (`clang -O3`) | 39 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.76 s |
