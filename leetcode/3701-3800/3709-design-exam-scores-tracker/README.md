# 3709. Design Exam Scores Tracker

Alice frequently takes exams and wants to
track her scores and calculate the total
scores over specific time periods. Implement
the `ExamTracker` class: `record(time,
score)` records an exam at `time` scoring
`score`, and `totalScore(startTime, endTime)`
returns the total score of all exams taken
between `startTime` and `endTime`
inclusive, or 0 if there are none in the
interval. Calls are in chronological order:
`record` times are strictly increasing, and
a query never asks about the future, so with
latest recorded time `t` every query has
`startTime <= endTime <= t`.

```
record(1, 98), totalScore(1, 1) -> 98
record(5, 99)
totalScore(1, 3) -> 98
totalScore(1, 5) -> 197
totalScore(3, 4) -> 0
totalScore(2, 5) -> 99
```

This is a public problem; the statement,
example and constraints here follow the
LeetCode problem. The constraints are `1 <=
time <= 10^9`, `1 <= score <= 10^9`, `1 <=
startTime <= endTime <= t` for the latest
recorded `t`, at most `10^5` calls to
`record` and `totalScore` in total, record
times strictly increasing, and the first call
after construction is always `record`. The
answer can reach `10^5 * 10^9 = 10^14`, so
it is an `i64`, matching the problem's `long
long`. Each arm is a struct with `new()`,
`record(mut ref self, time: i64, score:
i64)` and `total_score(ref self, start: i64,
end: i64) -> i64` (`total_score` is the
problem's `totalScore`): the star arm as
`ExamTracker`, the Solution arm as
`ExamTrackerSolution`, the brute arm as
`ExamTrackerBrute`. The arms also answer
outside the constraints: an empty tracker, a
future range and `start > end` all answer 0.

The trap is the inclusive end, twice over.
Strictly increasing record times mean the
times are already sorted, so a query is a
contiguous index range -- but its right edge
is the first time *greater than* `end`, not
greater-or-equal, or an exam taken exactly at
`end` falls out; symmetrically the left edge
is the first time greater-or-equal to
`start`, or an exam taken exactly at `start`
falls out. The example's `[3, 4]` answering
0 between exams at 1 and 5 is the other
face: a range can be non-empty as an
interval and still contain no exam. A second
trap is width: scores and times each fit
`i32`, but the total does not, and a tracker
that sums in `i32` overflows at three
maximum-score exams.

## Approaches

The star arm keeps the times beside a prefix
array with a leading 0 sentinel, `prefix[k]`
the sum of the first `k` scores. `record`
appends the time and extends the prefix,
`O(1)` amortised; `total_score` binary
searches the first index with `time >=
start` and the first with `time > end` (one
bound helper, an `upper` flag for the strict
side) and subtracts the two prefix entries,
`O(log n)`. The Solution arm deliberately
uses a different mechanism, sqrt
decomposition: individual scores plus block
sums over blocks of 128 consecutive records,
so a query binary-searches the same index
range and then walks it taking whole blocks
in one step and single scores at the ragged
edges, `O(log n + blocks + 128)`, never
touching a prefix difference. The brute arm
transcribes the definition literally: store
every pair, scan all of them per query, add
the scores whose time lies in the inclusive
range, `O(n)` per query and no use of the
sortedness at all. The differential checks
all three against an independent oracle that
answers by recursive interval pruning over
the index range -- a segment wholly before
`start` or wholly after `end` contributes 0,
a single in-range record its score, anything
else splits in half -- no prefix sums, no
blocks, no binary search, no flat scan.

| file | mechanism |
|---|---|
| `exam_scores_tracker.kara` ★ | times + prefix sums with a 0 sentinel; binary search both inclusive bounds (first `>= start`, first `> end`), answer is a prefix difference; `O(1)` amortised record, `O(log n)` query, `O(n)` space |
| `exam_scores_tracker_solution.kara` | sqrt decomposition: individual scores + sums of 128-record blocks; binary search the index range, whole blocks in one step, edge scores singly; `O(1)` amortised record, `O(log n + blocks + 128)` query |
| `exam_scores_tracker_brute.kara` | store every pair, literal scan of all records per query; `O(1)` record, `O(n)` query |
| `differential.kara` | the three arms against an independent recursive interval-pruning oracle, nineteen properties in all, the structured harness trackers, an exhaustive sweep of every subset of records at times 1..6 against every query in 0..7, the 20 big cases, the 1000 random cases, and constraint-scale cases at 100000 records (star and Solution only) |

Idiomatic probing notes. A struct with
`Vec[i64]` fields constructed by struct
literal (including `[0]` for the sentinel
prefix), an `impl` block with `new()`,
`record(mut ref self, ...)` pushing into
`self` fields and mutating
`self.blocks[last]` in place,
`total_score(ref self, ...)` reading them, a
free bound helper taking a `ref Vec[i64]`
and a `bool`, a `Quad` struct in the
differential holding one tracker of each kind
and calling methods on its fields, recursion
over `ref Vec[i64]` for the oracle, and
`shown.join(" ")` were all probed with
`karac check` and runs and work as written.
One naming note: `gen` is a reserved keyword
and cannot name a variable, so the
differential's generated tracker is called
`generated`. No gaps (classification: none);
no silent workaround was needed anywhere.

All three arms print the same 3 lines. The
first line is the example's five answers
(98, 98, 197, 0, 99) plus extras, in order:
an empty tracker answering 0 over `[1, 10]`,
then `record(10, 7)` and queries `[1, 9]`,
`[10, 10]`, `[11, 20]`, `[1, 100]` answering
0, 7, 0, 7; records `(2, 10)`, `(4, 20)`,
`(9, 30)`, `(10, 40)` with queries `[2,
10]`, `[3, 9]`, `[4, 4]`, `[5, 8]`, `[1,
2]`, `[10, 10]` answering 100, 50, 20, 0,
10, 40; and records `(1, 1000000000)`,
`(1000000000, 1000000000)` with queries
`[1, 1000000000]`, `[2, 999999999]`,
`[1000000000, 1000000000]` and the
out-of-constraint `[5, 1]` answering
2000000000, 0, 1000000000, 0: `98 98 197 0
99 0 0 7 0 7 100 50 20 0 10 40 2000000000
0 1000000000 0`; a big case folding 20
generated cases from the LCG (seed `3709`,
each 400 records with gaps of 1..1000 and
scores of 1..1000000000, querying a random
subrange after every fifth record and
finally the full range, the last point and a
future range) (`big case: checksum
84651610`); and 1000 random cases from the
LCG (seed `3709` fresh, each 40 records with
gaps of 1..20) (`1000 random cases: checksum
505842941`). A generated score is `1 + (draw
% 1000) * 1000000 + draw % 1000000` from two
draws, in 1..1000000000 even though one draw
is at most 32767. Every checksum folds an
answer as `check = (check * 131 + got) %
1000000007`, per case first and then over
the case checksums; answers are at most `400
* 1000000000` in the big case, so the fold
is exact in `i64`. `exam_scores_tracker.py`
mirrors the ★ arm (prefix sums, `bisect` for
both bounds) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it answers
by recursive interval pruning over the record
index range, with no prefix sums, no block
aggregates, no binary search and no flat
scan. Cases are the structured harness
trackers, an exhaustive sweep of every
subset of records at times 1..6 (scores the
powers of two 1, 2, 4, 8, 16, 32, so each
answer names its subset) against every query
`[start, end]` with `0 <= start <= end <=
7`, the 20 big harness cases, the 1000
random harness cases, and constraint-scale
cases where only the star and Solution arms
run: 100000 records at times 10000, 20000,
..., 1000000000, each scoring 1000000000,
answering 100000000000000 over the full
range, 50000000000000 over `[1, 500000000]`,
1000000000 on the last point and 0 over
`[1, 9999]`, on both arms.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is between 0 and the total recorded so far, and 0 when `start > end` |
| P6 | the LeetCode example: 98, 98, 197, 0, 99 |
| P7 | empty tracker, then a single record: queries before, on, after and around it answer 0, 0, 7, 0, 7 |
| P8 | endpoints, a gap and single points on `(2, 10)`, `(4, 20)`, `(9, 30)`, `(10, 40)`: 100, 50, 20, 0, 10, 40 |
| P9 | constraint-edge times and scores answer 2000000000, 0, 1000000000, and `start > end` answers 0 |
| P10 | exhaustive subsets of records at times 1..6, every query in 0..7, all arms against the oracle |
| P11 | the 20 big cases, all arms against the oracle, folding to the harness big checksum 84651610 |
| P12 | the 1000 random cases fold to the harness random checksum 505842941 |
| P13 | zero answers (1129), `start == 1` (61), `end` at the latest recorded time (284), point queries (271), answers above `2^31 - 1` (3355) and answers equal to the whole recorded total (8) all actually occur among the generated queries, in those counts |
| P14 | additivity: splitting a random range at its midpoint sums to the whole (star arm) |
| P15 | widening either end of a random range never shrinks the answer (star arm) |
| P16 | the star arm is deterministic |
| P17 | each generated case closes with the full range answering the recorded total, the last point answering the last score, and a future range answering 0 |
| P18 | constraint scale on the star arm: 100000 records answer 100000000000000, 50000000000000, 1000000000 and 0 as above |
| P19 | constraint scale on the Solution arm: the same four answers |

All 102,016 checks pass: `1000 cases:
checksum 505842941, 102016 checks over 3
arms: 0 failures`. The checksum folds each
oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 200 trackers
generated in the loop, each taking 5000
records with a query after every record --
1000000 records and 1000000 queries in all.
The LCG seeded `3709` (`state = (state *
1103515245 + 12345) % 2147483648`, `draw =
state / 65536`) continues across trackers.
Each record advances time by `1 + draw %
1000` (strictly increasing, as guaranteed)
and scores `1 + (draw % 1000) * 1000000 +
draw % 1000000` from two draws; each query
is a random subrange of `[1, latest time]`,
answered by binary search over the growing
times and a prefix difference. Generation is
inside the timed region for every
implementation. The sink folds each answer
with `fold(check, ans)`, where `fold(check,
v) = (check * 131 + v) % 1000000007`;
answers are at most `5000 * 1000000000`, so
the fold is exact in `i64`. Every
implementation prints `200 cases: checksum
10050859`; that sink was verified on the
Kara bench source (`karac check` and `karac
__mir-run`), the Rust mirror (`rustc -O`,
with and without overflow checks), the C
mirror (`clang -O3`) and the Python mirror.
The Kara bench binary is built and measured
by the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is untested,
no Go toolchain in this environment.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~0.5-0.9, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 147 ms |
| Rust (`rustc -O`) | 64 ms |
| Rust (`rustc -O`, overflow-checks) | 63 ms |
| C (`clang -O3`) | 152 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.50 s |
