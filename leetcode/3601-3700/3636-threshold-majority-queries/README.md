# 3636. Threshold Majority Queries


You are given an integer array `nums` of
length `n` and an array `queries`, where
`queries[i] = [li, ri, thresholdi]`. For
each query, return the element in the
subarray `nums[li...ri]` that appears at
least `thresholdi` times, selecting the
element with the highest frequency and the
smallest such element in case of a tie, or
-1 if no such element exists.

```
nums = [1, 1, 2, 2, 1, 1],
queries = [[0, 5, 4], [0, 3, 3],
    [2, 3, 2]] -> [1, -1, 2]
nums = [3, 2, 3, 2, 3, 2, 3],
queries = [[0, 6, 4], [1, 5, 2],
    [2, 4, 1], [3, 3, 1]]
    -> [3, 2, 3, 2]
```

In the first example 1 appears four times
in the whole array, no element appears
three times in `[1, 1, 2, 2]`, and 2
appears twice in `[2, 2]`. In the second,
3 appears four times against 2's three,
then 2 appears three times in `[2, 3, 2,
3, 2]`, 3 twice in `[3, 2, 3]`, and the
single element answers itself.

**Constraints:** `1 <= nums.length == n <=
10^4`, `1 <= nums[i] <= 10^9`, `1 <=
queries.length <= 5 * 10^4`, `queries[i] =
[li, ri, thresholdi]`, `0 <= li <= ri <
n`, and `1 <= thresholdi <= ri - li + 1`.
Each arm is `fn subarray_majority(nums:
ref Vec[i64], queries: ref Vec[Vec[i64]])
-> Vec[i64]` (the solution arm as
`Solution.subarray_majority`; the brute
arm as `subarray_majority_brute`). An
empty `nums` is outside the constraints
but answers -1 per query in every arm, as
the harness checks.

## Approaches


The star arm is sqrt decomposition. Values
are compressed to ids in sorted order, so
a smaller id is a smaller value and tie-
breaking becomes an id comparison; each id
keeps its sorted position list; and the
array is cut into blocks of about
`sqrt(n)`, with the mode of every pair of
whole blocks precomputed by extending the
right block one at a time. A query prices
exactly, by binary search in the position
lists, every distinct id in the two
partial edge blocks plus the precomputed
mode of the whole blocks in between. That
one middle candidate is enough: an id
occurring only in the middle has frequency
at most the middle mode's, and a larger
value if it ties, while an id occurring in
an edge is already priced with its middle
occurrences included. The Solution arm
keeps the compression and position lists
but no blocks: it scans the whole range,
collects every distinct id with a stamp
array, and counts each by binary search.
The brute arm is the literal definition,
counting each first occurrence in the
range by scanning the range. The
differential checks all three against an
independent oracle that sorts a copy of
each subarray and reads frequencies off
the runs of equal values. Answers are
values up to `10^9` or -1, well inside
`i64`.

| file | mechanism |
|---|---|
| `subarray_majority.kara` ★ | sqrt decomposition: ids compressed in sorted order, a position list per id, blocks of about `sqrt(n)` with the mode of every pair of whole blocks precomputed; a query prices the distinct ids in the partial edge blocks plus the middle whole-block mode, each exactly by binary search in its position list; `O(n sqrt n)` preprocessing, `O(sqrt n log n)` per query, `O(n + blocks^2)` space |
| `subarray_majority_solution.kara` | the Solution template's arm: compression and position lists, no blocks; each query scans its whole range collecting distinct ids with a stamp array and counts each by binary search in its position list; `O(n log n)` preprocessing, `O((r - l + 1) log n)` per query, `O(n)` space |
| `subarray_majority_brute.kara` | literal definition: for each query, every value at its first occurrence in the range is counted by scanning the range, best frequency wins with ties to the smaller value; `O((r - l + 1)^2)` per query, `O(1)` extra space besides the answers |
| `differential.kara` | the three arms against an independent oracle (sort a copy of the subarray, read frequencies off the runs of equal values -- no compression, position lists, blocks, or counting scans), twenty-five properties in all, plus the structured harness cases, the 125 constructed cases, exhaustive sweeps (81 length-4 arrays over values 1..3 and 32 length-5 arrays over values 1..2, each with every query), and constraint-scale cases at `n = 10000` against closed-form values (star and Solution arms; brute and oracle not run there) |

Idiomatic probing notes. `Vec[Vec[i64]]`
queries iterated by reference with
`q[0]`..`q[2]`, `clone` + `sort` for
compression, `Vec.filled(m, [])` position
lists pushed by index, `ref positions[id]`
to borrow a position list, `mut ref` best-
id / best-frequency parameters, a stamp
`Vec[i64]` for distinct collection,
`queries[j].clone()` when reversing the
query list, and `Vec.filled(10000, 7)`
constraint-scale inputs passed straight to
the `ref` parameters were all probed with
`karac check` and runs and work as
written. No gaps (classification: none).

All three arms print the same 3 lines. The
first line is the answers of the two
examples above plus extras, flattened in
order: a single element; a tie broken to
the smallest value with the threshold
above and at the tied frequency; all
distinct; all the same; the value ceiling
`1000000000` tying with 1; a threshold
equal to the length with and without a
unanimous subarray; a mode that changes
between subranges; a descending-frequency
array; the global mode excluded by the
range; a twenty-element pattern spanning
several blocks; and an empty `nums`
answering -1 (an empty queries list
contributes nothing): `1 -1 2 3 2 3 2 5 1
-1 1 7 -1 4 4 1000000000 1 1 -1 1 3 1 3 1
5 4 -1 2 3 1 2 2 2 3 2 3 -1`; a big case
folding the answers of the 125 constructed
cases with `x`, `y` and `z` each in 0..4
(eight values built from `x`, `y`, `z`
modulo 3 and 2, four fixed queries with
thresholds from `x` and `y`) (`big case:
checksum 11229637`); and 1000 random cases
from the LCG (seed `3636`: `n` uniform in
1..12, values uniform in 1..4, then 1..6
queries each drawing `l` in 0..n-1, `r` in
l..n-1 and threshold in 1..r-l+1) (`1000
random cases: checksum 966239653`). Every
checksum folds an answer as `check =
(check * 131 + got + 1) % 1000000007`, the
`+1` keeping -1 answers nonnegative.
`subarray_majority.py` mirrors the ★ arm
and its output is byte-identical.

## Differential


`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm:
for each query it copies the subarray,
sorts the copy, and reads the frequencies
off the runs of equal values, keeping the
longest run, which is the first such run
in sorted order and so the smallest value
on a tie -- no compression or position
lists, no whole-block modes, and no first-
occurrence counting scan. Cases are 1000
random cases from the LCG (seed `3636`,
the same generation as the harness), the
structured harness cases, the 125
constructed cases, exhaustive sweeps
(every length-4 array over values 1..3 and
every length-5 array over values 1..2,
each with every query `[l, r, threshold]`,
where the block size is 2 so whole-block
middles occur), and constraint-scale cases
at `n = 10000` against closed-form values
where the star and Solution arms run (all
7s answering 7 even at threshold equal to
the length; alternating 1, 2 tying
5000/5000, answering 1 at threshold 5000,
-1 at 5001 and 2 when the first element is
dropped; a 6000/4000 split of 9s then 3s
answering 9, -1 and 3; all distinct values
answering the smallest in range at
threshold 1 and -1 at threshold 2; and
2000 length-5000 queries over the
alternating array all answering 1 at
threshold 2500 and -1 at 2501, star arm
only), the brute arm's squared ranges and
the oracle's per-query sorts being small-
case tools that are not run there.

| | property |
|---|---|
| P1 | the star arm's answers agree with the oracle |
| P2 | the Solution arm's answers agree with the oracle |
| P3 | the brute arm's answers agree with the oracle |
| P4 | the arms agree with each other |
| P5 | the two examples, `[1, -1, 2]` and `[3, 2, 3, 2]`, on the star arm |
| P6 | every answer is -1 or occurs in its subarray |
| P7 | raising each threshold by 1 keeps the answer or turns it into -1 |
| P8 | threshold 1 always has an answer |
| P9 | threshold equal to the whole length answers `nums[0]` exactly when the array is unanimous |
| P10 | reversing `nums` and mirroring each query changes nothing |
| P11 | shifting every value by 10 shifts every non -1 answer by 10 |
| P12 | scaling every value by 3 scales every non -1 answer by 3 |
| P13 | reversing the query order reverses the answers |
| P14 | appending an element outside every query changes nothing |
| P15 | prepending an element and shifting every query by 1 changes nothing |
| P16 | duplicating every element, with queries `[2l, 2r + 1, 2t]`, changes nothing |
| P17 | single-element queries answer that element |
| P18 | the structured harness cases, all arms against the oracle |
| P19 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P20 | exhaustive: 81 length-4 arrays over values 1..3 and 32 length-5 arrays over values 1..2, each with every query, all three arms against the oracle |
| P21 | constraint scale at `n = 10000`: all-7s, alternating, 6000/4000 split and all-distinct patterns at their closed-form values (star and Solution arms), plus 2000 length-5000 alternating queries answering all 1 / all -1 (star arm) |
| P22 | each generated case is in the valid domain: `n` in 1..12, values in 1..4, 1..6 queries with `0 <= l <= r < n` and threshold in 1..r-l+1 |
| P23 | the star arm is deterministic |
| P24 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P25 | -1 answers and real answers both actually occur among the random cases |

All 18,773 checks pass: `1000 cases:
checksum 966239653, 18773 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks


The bench runs the ★ arm on one array of
`n = 4000` values uniform in 1..32 and
20000 queries, generated from the LCG
seeded `3636` (`state = (state *
1103515245 + 12345) % 2147483648`, draw
`state / 65536`). The 4000 values are
drawn first, then each query draws `l`
uniform in 0..1999, a length offset
uniform in 0..999 giving `r = l + 1000 +
offset` (lengths 1001..2000, `r <= 3998`),
and a threshold uniform in 1..64, in that
order, so every query spans many whole
blocks and thresholds straddle the typical
mode frequency. Generation is inside the
timed region for every implementation. The
sink folds every answer as `check = (check
* 131 + got + 1) % 1000000007`. Every
implementation prints `20000 cases:
checksum 392497567`; that sink was
verified on the Kara bench source (`karac
check` and `karac __mir-run`), the Rust
mirror (`rustc -O`, and the overflow-
checks twin), the C mirror (`cc -O2` and
`clang -O3`) and the Python mirror. The
Kara bench binary is built and measured by
the coordinator (`bench.sh`, generated by
`scripts/new-bench.sh`, builds with `karac
build --release`); the Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured whole-process medians
2026-12-29 (warmup + median of 5,
Python median of 3; KARAC_AUTO_PAR=0;
VM load ~0.4-1.1, relative only):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 74 ms |
| Rust (`rustc -O`) | 85 ms |
| Rust (`rustc -O`, overflow-checks) | 85 ms |
| C (`clang -O3`) | 75 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.89 s |
