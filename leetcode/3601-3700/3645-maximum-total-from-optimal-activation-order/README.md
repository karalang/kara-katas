# 3645. Maximum Total from Optimal Activation Order

Given arrays `value` and `limit`, both of
length `n`, elements start inactive. An
inactive element `i` may be activated only
while the active count is below `limit[i]`;
activating it adds `value[i]` to the total,
and once the active count becomes `x`,
every element with `limit <= x` is
permanently inactive, even one that was
active. Return the maximum total over all
activation orders.

```
value = [3, 5, 8], limit = [2, 1, 3] -> 16
value = [4, 2, 6], limit = [1, 1, 1] -> 6
value = [4, 1, 5, 2], limit = [3, 3, 2, 3] -> 12
```

In the first example everything can fire:
take the limit-1 element (5) first, which
kills only itself and drops the active
count back to 0, then the limit-2 element
(3), then the limit-3 element (8). In the
second, the first firing makes the active
count 1 and kills every limit-1 element,
so only the largest value, 6, is taken. In
the third, the limit-2 element (5) fires
first, then the three limit-3 elements
(4, 1, 2) fire as the active count climbs
1, 2, 3, for 12 in all.

**Constraints:** `1 <= n <= 100000`,
`1 <= value[i] <= 100000` and
`1 <= limit[i] <= n`. Each arm is
`fn max_total(value: ref Vec[i64], limit: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.max_total`; the brute arm as
`max_total_brute`). The empty arrays are
outside the constraints but answer 0 in
every arm, as the harness checks, and an
element with `limit < 1` never fires.

## Approaches

Group by limit: from the group with limit
`L`, exactly the top `L` values can be
taken, and the answer is the sum over
groups. At most `L` of a group can ever
fire -- an element of the group stays
active until the active count reaches `L`,
and that moment kills the whole group for
good, so every group element fired before
the last is still active just before it,
and the `(L + 1)`-th firing would need an
active count of at least `L` beforehand,
which its own limit forbids. And the top
`L` of every group can all fire: take the
groups in increasing `L`, firing each
group's top `L` in any order; the active
count climbs 1, 2, ..., `L` (each firing is
allowed, since the count before it is below
`L`) and reaching `L` kills only groups
already finished, dropping the active count
back to 0 for the next group. The star arm
buckets the values by limit, sorts each
bucket descending, and sums its first `L`
entries. The Solution arm keeps one
min-heap per limit instead and never sorts:
it pushes every value into its limit's
heap and evicts the minimum whenever a heap
holds more than its limit, so each heap
ends holding exactly its group's top `L`.
The brute arm assumes no grouping fact at
all: a depth-first search over activation
orders, simulating the active and dead sets
exactly. The differential checks all three
against an independent oracle that
enumerates every activation permutation and
simulates each order literally, sharing no
mechanism with any arm.

| file | mechanism |
|---|---|
| `max_total.kara` ★ | buckets by limit in a `Vec[Vec[i64]]` sized by the largest limit present, each bucket sorted descending (`sort()` then `reverse()`), summing its first `L` entries; `O(n log n)` worst-case time, `O(n + max limit)` space |
| `max_total_solution.kara` | the Solution template's arm: one `PriorityQueue[i64]` min-heap per limit, pushing every value and evicting the minimum whenever a heap exceeds its limit, so each heap keeps its group's top `L` with no full sort; `O(n log n)` worst-case time, `O(n + max limit)` space |
| `max_total_brute.kara` | literal definition: depth-first search over activation orders with parallel `Vec[bool]` active/dead tables, firing an element only while the active count is below its limit and then killing every element whose limit is at most the new active count; exponential time, so it does not run at constraint scale |
| `differential.kara` | the three arms against an independent oracle (every activation permutation enumerated and simulated literally, `n <= 8` wherever it runs -- no grouping, no top-`L` selection, no heap, no branch pruning), twenty-eight properties in all, plus the structured harness cases, three structured `n = 8` cases, the 125 constructed cases, exhaustive small value/limit grids (729 length-3 cases over values and limits in 1..3, 1296 length-4 cases over values in 1..2 and limits in 1..3, and 1024 length-5 cases over values in {1, 4} and limits in {1, 3}), and constraint-scale cases against closed-form answers at `n = 100000` (star and Solution arms; the brute arm is exponential at that scale) |

Idiomatic probing notes. A `Vec[Vec[i64]]`
of buckets pushed into by index, `sort()`
then `reverse()` for descending order, a
`Vec[PriorityQueue[i64]]` of heaps, and a
`random_case` returning the values while
pushing the limits through a `mut ref
Vec[i64]` out-parameter were all probed with
`karac check` and runs and work as written.
`PriorityQueue[i64]` with
`PriorityQueue.new()` is the min-heap
spelling -- `pop` returns the smallest
first and `peek` reads it without removing
-- so the Solution arm needs no negation or
wrapper; `len`, `peek` and `pop` on an
indexed heap must stay in separate
statements, since combining them in one
expression is a borrow error, and the pop
that discards an evicted minimum is bound
to a `let`. A `Map[i64, Vec[i64]]` grouping
was also probed: `groups.get(l).unwrap_or([])`
does not type-check (the default borrows a
temporary and the result is a shared `ref`
that cannot be pushed into), so that
spelling needs a bound empty vector plus
`.clone()` and a write-back per element --
the buckets, sized by the largest limit
present, avoid the copy entirely. No gaps
(classification: none).

All three arms print the same 3 lines. The
first line is the answers of the three
examples above (16, 6, 12) plus extras, in
order: a singleton; three values at limit
1, 2 and 3; a large limit-1 value beside a
limit-2 group; one limit-2 group where only
the top two fire; four equal values at
limit 2; the constraint extreme 100000 at
limit 1 beside a limit-3 singleton;
distinct limits 4, 3, 2, 1, so everything
fires; five values at limit 2; a limit-3
group beside a limit-1 group; a limit-2
group around a limit-1 value; limits 1, 2,
3 in a row; two limit-1 and two limit-2
values; a singleton 1; two copies of 100000
at limit 2; and the empty arrays: `16 6 12 5
5 9 12 12 103 14 100001 14 17 12 17 18 20 1
200000 0`; a big case folding the 125
constructed cases with `x`, `y` and `z` each
in 0..4 (`value = [x + 1, y + 1, z + 1, x + y
+ z + 1]`, `limit = [1 + x % 3, 1 + y % 3, 1
+ z % 3, 1 + (x + 2y + z) % 4]`) (`big case:
checksum 974763831`); and 1000 random cases
from the LCG (seed `3645`: each case first
draws a kind; kind 0 draws a length uniform
in 1..7, then per element a value uniform in
1..5 and a limit uniform in 1..n, while kind
1 draws a length uniform in 1..6, values
uniform in 1..1000 and limits uniform in
1..n, so every case is brute-feasible)
(`1000 random cases: checksum 329154574`).
Every checksum folds an answer as
`check = (check * 131 + ans) % 1000000007`.
`max_total.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it
enumerates every activation permutation of
the elements (`n <= 8` wherever it runs) and
simulates each order literally -- walk the
permutation, fire an element only if it is
neither active nor dead and the active count
is below its limit, then kill every element
whose limit is at most the new active count
-- taking the best total over all
permutations. No grouping by limit, no
top-`L` selection, no heap, and no
depth-first pruning of dead branches: even a
permutation whose early firings kill
everything later is enumerated and simulated
in full. Cases are 1000 random cases from
the LCG (seed `3645`, the same generation as
the harness), the 125 constructed cases, the
structured harness cases, three structured
`n = 8` cases, exhaustive small value/limit
grids (every length-3 case with values and
limits in 1..3, 729 cases; every length-4
case with values in 1..2 and limits in 1..3,
1296 cases; and every length-5 case with
values in {1, 4} and limits in {1, 3}, 1024
cases), and constraint-scale cases against
closed-form answers at `n = 100000`, where
the star and Solution arms run and the
exponential brute arm does not (all ones at
limit 1 answering 1 and at limit 100000
answering 100000; a 1..1000 value cycle at
limit 1 answering its maximum 1000; all twos
at limit 50000 answering 100000; all ones
with limits cycling 1..100 answering
1 + 2 + ... + 100 = 5050; alternating 3 at
limit 1 and 4 at limit 2 answering 11; and
one 100000 at limit 1 beside 99999 ones at
limit 1000 answering 101000).

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, 16, 6 and 12, on the star arm |
| P6 | the answer is a subtotal of the values: between 0 and their sum |
| P7 | the answer is at least the largest value, which can always fire first |
| P8 | reversing both arrays changes nothing |
| P9 | scaling every value by 3 scales the answer by 3 |
| P10 | raising every limit by 1 never lowers the answer |
| P11 | at limit 1 everywhere the answer is the largest value |
| P12 | at limit `n` everywhere the answer is the whole sum |
| P13 | distinct limits 1..`n` take the whole sum |
| P14 | appending an element never lowers the answer |
| P15 | appending a zero at limit 1 changes nothing |
| P16 | appending a large value alone in a new limit group adds exactly it |
| P17 | no prefix beats the whole array |
| P18 | swapping the first and last elements changes nothing |
| P19 | doubling every limit never lowers the answer |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | the 125 constructed cases, all arms against the oracle, folding to the harness big checksum |
| P22 | exhaustive: 729 length-3 cases over values and limits in 1..3, 1296 length-4 cases over values in 1..2 and limits in 1..3, and 1024 length-5 cases over values in {1, 4} and limits in {1, 3}, all three arms against the oracle |
| P23 | constraint scale at `n = 100000`: all ones at limit 1 and at limit 100000, a 1..1000 value cycle at limit 1, all twos at limit 50000, all ones with limits cycling 1..100, alternating 3/4 at limits 1/2, and a 100000 spike at limit 1 beside ones at limit 1000 (star and Solution arms) |
| P24 | each generated case is in the valid domain: length 1..7, values in 1..1000, limits in 1..`n` |
| P25 | the star arm is deterministic |
| P26 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P27 | taking the whole sum and taking less than it both actually occur among the random cases |
| P28 | three structured `n = 8` cases, the largest size the permutation oracle runs at, all arms against the oracle |

All 29,606 checks pass: `1000 cases:
checksum 329154574, 29606 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 queries, each
at the constraint ceiling of `n = 100000`
generated in the loop from the LCG seeded
`3645` (`state = (state * 1103515245 + 12345)
% 2147483648`, draw `state / 65536`),
continuing across queries. Each element
first draws a value uniform in 1..100000 and
then a limit uniform in 1..100, inside the
constraint range, so each of the 100 limit
groups holds about 1000 values and sorting
every bucket descending to take its top `L`
does real work on every query. Generation is
inside the timed region for every
implementation. The sink folds every answer
as `check = (check * 131 + ans) % 1000000007`.
Every implementation prints `20 cases:
checksum 823325788`; that sink was verified
on the Kara bench source (`karac check` and
`karac run`), the Rust mirror (`rustc -O`),
the C mirror (`clang -O2`; C has no growable
vector of vectors, so its buckets are fixed
arrays sized by the workload) and the Python
mirror. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.3-2.6, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 57 ms |
| Rust (`rustc -O`) | 78 ms |
| Rust (`rustc -O`, overflow-checks) | 83 ms |
| C (`clang -O3`) | 241 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.80 s |
