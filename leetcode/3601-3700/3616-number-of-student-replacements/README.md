# 3616. Number of Student Replacements

You are given an integer array
`ranks` where `ranks[i]` is the rank
of the `i`-th student arriving in
order, a lower number indicating a
better rank. Initially the first
student is selected by default. A
replacement occurs when a student
with a strictly better rank arrives
and replaces the current selection.
Return the total number of
replacements made.

```
[4, 1, 2] = 1
[2, 2, 3] = 0
```

In the first example the rank-4
student is selected, the rank-1
student is strictly better and
replaces them, and the rank-2
student is worse than the selection,
so there is 1 replacement. In the
second, neither the tied rank 2 nor
the worse rank 3 is strictly better
than the selected rank 2, so there
are 0 replacements.

**Constraints:** `1 <= ranks.length
<= 10^5` and `1 <= ranks[i] <=
10^5`. Each arm is `fn
total_replacements(ranks: Vec[i64])
-> i64` (the solution arm as
`Solution.total_replacements`; the
brute arm as
`total_replacements_brute`). The
empty array is outside the
constraints; every arm answers 0 for
it.

## Approaches

The current selection is always the
best (smallest) rank seen so far, so
a replacement is exactly a new
prefix minimum after the first
student, and a tie with the selected
rank never counts. The star arm
folds the ranks after the first into
a `(current best, replacements)`
pair, updating both exactly on a
strictly better rank. The Solution
arm instead materializes the prefix
minima with `scan` -- the selected
rank after each arrival, seeded with
the largest `i64` so the first
minimum is `ranks[0]` -- and counts
the drops between consecutive
minima. The brute arm maintains
nothing: for each student after the
first it rescans every earlier rank
to recompute the current selection
and compares against that, quadratic
but assumption-free. The
differential checks all three
against an independent oracle that
materializes the list of selected
ranks literally, appending a rank
exactly when it is the first arrival
or strictly better than the last
selected rank and answering one less
than the list length, including an
exhaustive sweep of every array over
`{1, 2, 3}` of length at most 6 and
maximum-size arrays the brute arm
cannot run.

| file | mechanism |
|---|---|
| `total_replacements.kara` ★ | fold the ranks after the first into a `(current best, replacements)` pair with `iter().skip(1).fold(...)`: a strictly better rank replaces the best and increments the count, a worse or tied rank leaves the pair alone; `O(n)` time, `O(1)` space |
| `total_replacements_solution.kara` | the Solution template's arm: `iter().scan(...)` materializes the prefix minima (the selected rank after each arrival, seeded with the largest `i64`), then count the drops between consecutive minima; `O(n)` time and space |
| `total_replacements_brute.kara` | the statement literally with no maintained selection: for each student after the first, rescan every earlier rank for the smallest and count the student exactly when strictly below it; `O(n^2)` time, small cases only |
| `differential.kara` | the three arms against an independent oracle (materialize the selected-rank list: append the first rank and every rank strictly better than the last selected, answer list length minus one -- no fold, no prefix minima, and not the brute arm's rescans), twenty-one properties in all, plus the structured harness cases, the 200 constructed big cases, an exhaustive sweep of all arrays over `{1, 2, 3}` of length at most 6, and maximum-size 100000-rank decreasing, increasing and all-equal arrays |

Idiomatic probing notes. `ranks.iter
().skip(1).fold((ranks[0], 0), ...)`
with a tuple state,
`ranks.is_empty()`,
`iter().scan(state, |cur, x|
Some((m, m))).collect()` into a
`Vec[i64]`, `iter().map(|x| *x *
2).collect()`, `Vec[Vec[i64]]`
harness cases cloned out by index,
`extend` with a clone, and f-string
answers joined into one line were
all probed with `karac check` and
runs and work as written. One
diagnostic was met and is
deliberate, not a gap: the `scan`
closure receives `x` as `ref i64`,
so the naive spelling without
dereferencing is rejected
(`error[E0200]: expected
'Option[(i64, _)]', found
'Option[(ref i64, ref i64)]'`), with
`*x` the idiomatic spelling. No
other gaps (classification: none).

All three arms print the same 3
lines. The first line is the answers
of the two examples above (`1`, `0`)
plus extras, in order: the empty
array, a single student, strictly
decreasing ranks, strictly
increasing ranks, all-equal ranks, a
tie with the selected rank after a
replacement, two scattered
replacements, one replacement
followed by worse ranks, the upper
rank bound `100000` dropping to
`99999` and then to `1`, rank `1`
arriving first, paired ties stepping
down, an alternating array whose
every dip is a new record, and ties
exactly at each record rank: `1 0 0
0 4 0 0 1 2 1 2 0 2 3 3`; a big case
folding the answers of 200 cases
built by construction from the LCG
(seed `3616`, each 200 ranks drawn
as `draw % 1000 + 1`) (`big case:
checksum 963183607`); and 1000
random cases from the LCG (seed
`3616`: arrays of 0..12 ranks drawn
as `draw % 10 + 1`, so ties and
records both recur) (`1000 random
cases: checksum 355446547`). Every
checksum folds an answer as `check =
(check * 131 + ans + 1) %
1000000007`. `total_replacements.py`
mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no
mechanism with the fold or the
prefix minima: it materializes the
list of selected ranks literally --
append the first rank, then append a
rank exactly when it is strictly
better than the last selected rank
-- and answers one less than the
list length; it is also written
differently from the brute arm's
per-student rescans. Cases are 1000
random cases from the LCG (seed
`3616`, the same generation as the
harness), the 200 constructed big
cases, the structured harness cases,
an exhaustive sweep of every array
over `{1, 2, 3}` of length at most
6, and maximum-size arrays of 100000
ranks -- strictly decreasing (answer
99999), strictly increasing and all-
equal (answer 0) -- where only the
star, Solution and oracle arms run,
since the brute arm is quadratic.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `1` and `0`, on the star arm |
| P6 | the answer is in bounds: 0 for the empty array, else below the number of students |
| P7 | appending rank 1 adds a replacement exactly when the current best is worse than 1 |
| P8 | appending the worst allowed rank 100000 changes nothing |
| P9 | repeating the whole array adds nothing, its best rank already being selected |
| P10 | rank 1 arriving first is never replaced |
| P11 | a rank-100000 student in front adds one replacement whenever the original best beats 100000 |
| P12 | doubling every rank preserves the answer |
| P13 | shifting every rank by 7 preserves the answer |
| P14 | each generated case is in the valid domain: length at most 12, ranks in 1..10 |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P16 | the structured harness cases, all arms against the oracle |
| P17 | the 200 constructed big cases, all arms against the oracle, folding to the harness big checksum |
| P18 | exhaustive: every array over `{1, 2, 3}` of length at most 6, all three arms against the oracle |
| P19 | the star arm is deterministic |
| P20 | maximum size: 100000 strictly decreasing ranks answer 99999 and 100000 increasing or all-equal ranks answer 0, on the star, Solution and oracle arms |
| P21 | zero, positive and at-least-two answers all actually occur among the random cases |

All 17,935 checks pass: `1000 cases:
checksum 355446547, 17935 checks
over 3 arms: 0 failures`. The
checksum folds in each oracle answer
as in the harness.

## Benchmarks

The bench runs the ★ arm on 50
queries, each an array of 100000
ranks generated in the loop from the
LCG seeded `3616` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across queries, each rank drawn as
`draw % 100000 + 1`. Generation is
inside the timed region for every
implementation. The sink folds every
answer as `check = (check * 131 +
ans + 1) % 1000000007`. Every
implementation prints `50 cases:
checksum 454847174`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-
run`), the Rust mirror (`rustc -O`,
and the overflow-checks twin), the C
mirror (`clang -O3`) and the Python
mirror. The Kara bench binary is
built and measured by the
coordinator; the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 0.9-1.0, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 18 ms, Rust 22 ms (20 ms overflow-checks), C 15 ms, Python 1859 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
