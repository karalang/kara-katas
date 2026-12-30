# 3690. Split and Merge Array Transformation

You are given two integer arrays `nums1` and
`nums2`, both of length `n`. In one operation
you cut out a subarray of the current array
and reinsert it anywhere in the remaining
array, keeping its internal order. Return the
minimum number of operations that transforms
`nums1` into `nums2`.

```
nums1 = [3, 1, 2], nums2 = [1, 2, 3] -> 1
nums1 = [1, 1, 2, 3, 4, 5],
  nums2 = [5, 4, 3, 2, 1, 1] -> 3
```

In the first example, cut `[3]` and reinsert
it at the end (or cut `[1, 2]` and reinsert it
at the front) to get `[1, 2, 3]` in one
operation, and the arrays differ, so one is
the minimum. In the second, three operations
suffice and two do not; the differential's
independent oracle confirms the count.

This is a public (Medium) problem; the
statement, examples and constraints here
follow the LeetCode problem. The constraints
are `2 <= n <= 6`, `-10^5 <= nums1[i],
nums2[i] <= 10^5`, and `nums2` is a
permutation of `nums1`. Each arm is `fn
split_merge(nums1: ref Vec[i64], nums2: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.split_merge`; the brute arm as
`split_merge_brute`). The arms also answer
inputs outside the constraints: equal arrays
of any length answer 0, and arrays that are
not permutations of each other answer -1.

The small `n` is the whole problem: there are
at most `6! = 720` distinct arrays to visit,
so the minimum is a shortest path in a graph
with at most 720 states, and no cleverer
formula is needed. From any array at `n = 6`
with distinct values there are exactly 35
neighbors -- the 70 cut/insert triples each
produce every neighbor twice, since moving a
block rightward over the segment after it is
the same array as moving that segment
leftward over the block -- and the farthest
array is 4 operations away: of the 720
permutations of six distinct values, 1 needs
0 operations from a fixed start, 35 need 1,
259 need 2, 380 need 3 and 45 need 4.
Duplicates only shrink the state space. The
operation is reversible, which is what makes
the Solution arm's two-ended search sound.

## Approaches

The star arm is plain BFS over whole arrays:
a `VecDeque` queue of `(state, distance)`
pairs and a `Set[Vec[i64]]` of visited
states, generating only leftward moves --
cut `cur[l..r + 1]` and reinsert it at
`p < l` -- which by the observation above
reaches every neighbor exactly once for
distinct values, each neighbor built as
`cur[0..p] + cur[l..r + 1] + cur[p..l] +
cur[r + 1..n]` with slice extends. The
Solution arm searches from both ends at
once: two frontiers expand one whole level
at a time in alternation, forward first,
each side remembering its distances in a
`Map[Vec[i64], i64]`, and the first state
generated that the other side has already
reached gives the answer as the sum of the
two distances; its neighbors are the literal
operation, every cut and every insertion
position but the no-op, built with `drain`
and `splice`. The brute arm enumerates
operation sequences level by level with no
queue and no distance map: the frontier is
every array first reached in exactly `d`
operations, built by applying the statement's
operation literally -- block and remainder
copied out element by element, every
insertion position tried -- so it assumes
neither the leftward-move shortcut nor
reversibility. The differential checks all
three against an independent oracle, IDA*
depth-first search with an admissible
adjacency heuristic, described below.

| file | mechanism |
|---|---|
| `split_merge.kara` ★ | BFS over whole arrays: `VecDeque[(Vec[i64], i64)]` queue, `Set[Vec[i64]]` visited, leftward moves only (`p < l`), neighbors by slice extends; at most 720 states, 35 neighbors each at `n = 6` |
| `split_merge_solution.kara` | the Solution template's arm: bidirectional BFS, alternating whole-level frontier expansion from both ends, distances in `Map[Vec[i64], i64]`, literal neighbors by `drain` + `splice`; touches balls of about half the answer's radius |
| `split_merge_brute.kara` | literal level enumeration: frontier `Vec[Vec[i64]]` of states first reached in exactly `d` operations, every cut and insertion position applied element by element, `Set[Vec[i64]]` seen set; no queue, no distances, no shortcut |
| `differential.kara` | the three arms against an independent oracle (IDA* with an adjacency heuristic -- no BFS queue, no bidirectional frontiers, no level enumeration), twenty-four properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, every permutation of length 2..5, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `Set[Vec[i64]]` and
`Map[Vec[i64], i64]` with `insert` /
`contains` / `contains_key` /
`get(..).unwrap_or(..)`, a
`VecDeque[(Vec[i64], i64)]` drained with
`while let Some((cur, d)) =
queue.pop_front()`, `Vec` equality, slices
`cur[0..p]` fed to `extend`,
`rest.drain(l..r + 1).collect()` for the cut
block, `next.splice(p, block)` to reinsert
it, a helper taking `mut ref Map[Vec[i64],
i64]`, `out.swap(i, j)` in the harness
shuffle, `sort()` and `sort_by(|a, b|
a.0.cmp(b.0))` in the differential, and
`pairs.contains((cur[i], cur[i + 1]))` over a
`Vec[(i64, i64)]` were all probed with
`karac check` and runs and work as written.
Three surfaces are absent, all with guided
diagnostics rather than silent gaps: there is
no `Vec` concatenation operator --
`a[0..2] + a[3..4]` is error E0208,
`Slice[i64]` does not implement `Add`, and
`Vec + Vec` is rejected with a note that
there is deliberately no `Add` for `Vec`,
pointing at `extend`, so neighbors are built
by extends into a fresh `Vec`
(classification: deliberate design, guided);
`Vec.append` likewise does not exist and the
diagnostic names `extend`; and `splice` is
insert-many only -- `splice(1, 2)` expects a
`Vec` as its second argument and
`splice(1, 2, [9])` is error E0202, expects 2
arguments, so there is no JavaScript-style
delete-count form and cutting is `drain`'s
job (classification: stdlib surface, worked
around with `drain` + `splice`). No other
gaps were found.

All three arms print the same 3 lines. The
first line is the two examples plus extras,
separated by ` | `: the examples `[3, 1, 2]
-> [1, 2, 3]` and `[1, 1, 2, 3, 4, 5] ->
[5, 4, 3, 2, 1, 1]`; already equal
`[1, 2, 3]`; the `n = 2` swap `[2, 1] ->
[1, 2]` and equal duplicates `[5, 5]`;
reversals of length 3, 4, 5 and 6; the
rotation `[2, 3, 4, 5, 6, 1] ->` sorted;
`[1, 3, 2] ->` sorted; duplicates
`[1, 2, 1] -> [1, 1, 2]`; the extremes
`[-100000, 0, 100000]` reversed; all equal
`[7, 7, 7, 7]`; two swapped pairs
`[2, 1, 4, 3] ->` sorted; the interleavings
`[1, 4, 2, 5, 3, 6]` and `[6, 1, 5, 2, 4, 3]`
`->` sorted; a singleton `[42]` and the
empty pair, both outside the constraints;
`[1, 1, 1, 2] -> [2, 1, 1, 1]`; `[2, 3, 1]
->` sorted; and `[1, 2, 4, 3, 6, 5] ->`
sorted: `1 | 3 | 0 | 1 | 0 | 2 | 3 | 3 | 4 |
1 | 1 | 1 | 2 | 0 | 2 | 2 | 3 | 0 | 0 | 1 |
1 | 2`; a big case of 200 deterministic cases
at the `n = 6` ceiling with the extreme
values `-100000, -60000, -20000, 20000,
60000, 100000`, case `t` shuffling that base
twice with an LCG seeded `3690 + t * 7919`
(Fisher-Yates, `j` uniform in `0..i`), the
answers 0, 1, 2, 3, 4 occurring in 3, 11, 69,
100 and 17 cases (`big case: checksum
894593203`); and 1000 random cases from the
LCG (seed `3690`: `n` uniform in `2..6`, two
cases in three with distinct extreme values
`i * 40000 - 100000` and one in three with
duplicate-prone values uniform in `-3..3`,
each array an independent shuffle of the same
base, so `nums2` is always a permutation of
`nums1` -- 195 cases at `n = 6`, 197 with a
duplicate value, 159 already equal, 667
reaching a `+-100000` extreme, and answers
0, 1, 2, 3, 4 in 159, 413, 298, 123 and 7
cases) (`1000 random cases: checksum
962511583`). Every checksum folds each answer
`x` as `check = (check * 131 + x) %
1000000007`. `split_merge.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no search mechanism with any arm: it
is IDA*, depth-first search with iterative
deepening on `f = g + h`, where `h` counts
good adjacencies -- positions `i` where
`(cur[i], cur[i + 1])` occurs as a consecutive
pair in the target. The target has `n - 1`
good adjacencies and one operation creates at
most three new adjacencies (the join where
the block was cut out and the two joins where
it lands; every other adjacency is preserved),
so `h = ceil((n - 1 - good) / 3)` never
overestimates the remaining operations,
duplicates included, and deepening the `f`
bound until the target is reached gives the
minimum. The search never revisits a state on
the current path and tries neighbors in
increasing `h`. It does share the star arm's
leftward-move neighbor generation; the brute
arm, which enumerates every insertion
position, is what validates that shortcut,
since all three arms must agree with the
oracle. Cases are 1000 random cases from the
LCG (seed `3690`, the same generation as the
harness), the 200 deterministic big cases, the
structured harness cases, degenerate and
out-of-constraint inputs (the empty pair, a
singleton, non-permutations and a length
mismatch answering -1, an `n = 7` rotation, a
hardest `n = 6` permutation), and every
permutation of length 2..5 against its sorted
array (152 cases). The checksum folds each
oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples and the `n = 6` reversal |
| P6 | the answer is between 0 and 4 at `n <= 6` |
| P7 | the answer is at most `n - 1` (one element at a time) |
| P8 | the answer is 0 exactly when the arrays are equal |
| P9 | the answer is 1 exactly when one literal operation reaches the target |
| P10 | the adjacency heuristic is a lower bound on the answer |
| P11 | the distance is symmetric (the operation is reversible) |
| P12 | negating every value in both arrays changes nothing |
| P13 | reversing both arrays changes nothing |
| P14 | each generated case is in the valid domain |
| P15 | `nums2` is a permutation of `nums1` |
| P16 | the Solution arm is deterministic |
| P17 | each array reaches itself in 0 operations |
| P18 | the heuristic bound also holds from the target side |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P21 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | zero, one and four-operation answers, `n = 6`, duplicate and already-equal inputs all actually occur among the random cases (159, 413, 7, 195, 197 and 159) |
| P24 | every permutation of length 2..5 against its sorted array, all arms against the oracle (152 cases) |

All 19,168 checks pass: `1000 cases: checksum
962511583, 19168 checks over 3 arms: 0
failures`. The checksum folds each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 1000 cases
generated in the loop. The LCG seeded `3690`
(`state = (state * 1103515245 + 12345) %
2147483648`, each draw `state / 65536` after
one step) continues across cases, and each
case is two independent Fisher-Yates shuffles
of `[0, 1, 2, 3, 4, 5]` -- the `n = 6`
ceiling, the values just labels -- with `j`
uniform in `0..i` for `i` from 5 down to 1.
Each case runs the star BFS (queue, visited
set, leftward moves only; the C mirror keeps
the visited set as a boolean array indexed by
the state's base-6 code, C having no hash set
of arrays, and the Go mirror keys its map by
`[6]int64`); generation is inside the timed
region for every implementation. The sink
folds every answer `x` as `check = (check *
131 + x) % 1000000007`. Every implementation
prints `1000 cases: checksum 475947978`; that
sink was verified on the Kara bench source
(`karac check` and `karac __mir-run`), the
Rust mirror (`rustc -O`, with and without
overflow checks), the C mirror (`clang -O3`)
and the Python mirror. The Kara bench binary
is built and measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.5, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 882 ms |
| Rust (`rustc -O`) | 500 ms |
| Rust (`rustc -O`, overflow-checks) | 454 ms |
| C (`clang -O3`) | 86 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.96 s |
