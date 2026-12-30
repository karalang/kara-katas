# 3659. Partition Array Into K-Distinct Groups


You are given an integer array `nums`
and an integer `k`. Determine whether
it is possible to partition all
elements of `nums` into one or more
groups such that each group contains
exactly `k` elements, all elements in
each group are distinct, and each
element of `nums` is assigned to
exactly one group. Return `true` if
such a partition is possible,
otherwise `false`.

```
nums = [1,2,3,4], k = 2 -> true
nums = [3,5,2,2], k = 2 -> true
nums = [1,5,2,3], k = 3 -> false
```

In the first example, `[1, 2]` and
`[3, 4]` are two groups of `k = 2`
distinct elements using everything
once. In the second, `[2, 3]` and
`[2, 5]` do the same, the two copies
of 2 landing in different groups. In
the third, groups of 3 cannot cover
4 elements exactly, so no partition
exists.

**Constraints:** `1 <= nums.length <=
10^5`, `1 <= nums[i] <= 10^5`, `1 <= k
<= nums.length`. Each arm is `fn
partition_array(nums: ref Vec[i64], k:
i64) -> bool` (the solution arm as
`Solution.partition_array`; the brute
arm as `partition_array_brute`). The
arms also answer the degenerate cases
outside the constraints: an empty
array, `k < 1`, and `k > nums.length`
all answer `false`, the first because
the partition needs one or more
groups; zero and negative values are
counted like any others.

The key observation is that the
partition, if it exists, has exactly
`g = n / k` groups, so `k` must
divide `n`, and the copies of any one
value must land in different groups,
so no value can occur more than `g`
times. Both conditions are also
sufficient: list the elements grouped
by value and deal them cyclically
into the `g` groups. Each group
receives exactly `k` elements, and
the copies of one value occupy
consecutive positions in the list, at
most `g` of them, so they fall into
distinct groups and no group repeats
a value. The problem is therefore two
checks: `k` divides `n`, and the
largest frequency is at most `n / k`.

## Approaches


The star arm counts frequencies in a
`Map` and compares the largest count
against the group count `n / k`. The
Solution arm sorts a copy of the
array instead and scans the runs of
equal values: a run longer than the
group count is a value with too many
copies, and if every run fits the
answer is `true`. Sorting pays
`O(n log n)` and an `O(n)` copy where
the star arm hashes every element,
but needs no hash table and its scan
is a single pass over runs. The brute
arm is the statement literally: the
groups themselves are built, placing
the elements one at a time into a
group that still has room and does
not already hold that value,
backtracking on dead ends, with only
the first empty group ever opened
since the groups are interchangeable.
It assumes nothing about frequencies,
which is what lets it validate the
other arms' modelling. The
differential checks all three against
an independent oracle that finds each
distinct value by scanning for first
occurrences and counts its copies by
scanning the whole array again.

| file | mechanism |
|---|---|
| `partition_array.kara` ★ | frequency count in a `Map[i64, i64]` via `entry(x).or_insert(0)`, largest count from `values().max()` compared against `n / k`; expected `O(n)` time, `O(n)` space |
| `partition_array_solution.kara` | the Solution template's arm: sort a copy with `clone().sorted()`, scan runs of equal values, a run longer than `n / k` fails; `O(n log n)` time, `O(n)` space |
| `partition_array_brute.kara` | literal definition: backtracking assignment of each element into a group with room that does not already hold the value, groups as `Vec[Vec[i64]]`, only the first empty group opened; exponential, small arrays only |
| `differential.kara` | the three arms against an independent oracle (first-occurrence scan plus a full recount per distinct value -- no Map, no sorting, no assignment), twenty-three properties in all, plus the structured harness cases, degenerate inputs, arrays at the `n = 10^5` ceiling, the 200 big-case arrays, and the 1000 random cases |

Idiomatic probing notes. Counting
with `*counts.entry(x).or_insert(0)
+= 1` and reading the largest count
back with `counts.values().max()` in
the star arm; sorting a borrowed
array with `nums.clone().sorted()` in
the Solution arm (`sorted` consumes
its receiver, so the clone leaves the
caller's array untouched); and groups
as a `Vec[Vec[i64]]` carried by `mut
ref`, membership with
`groups[g].contains(x)`, and undoing
a placement with `groups[g].pop()` in
the brute arm were all probed with
`karac check` and runs and work as
written. The star arm's maximum is
order-independent, so the `Map`'s
per-process iteration order cannot
leak into the answer. No gaps
(classification: none).

All three arms print the same 3 lines,
answers as 1 and 0. The first line is
the three examples (1, 1, 0) plus
extras, in order: a single element at
`k = 1` (1); two copies at `k = 1`,
each its own group (1), and at
`k = 2`, forced into one group (0); a
distinct pair at `k = 2` (1); two
pairs at `k = 2` (1); three copies
among four at `k = 2`, more copies
than the two groups (0); a doubled
value beside two singletons at
`k = 2` (1); three distinct at `k = 3`
(1) and with a repeat (0); six
distinct at `k = 3` (1); three
doubled values at `k = 3`, each value
in both groups (1), and three tripled
values at `k = 3`, more copies than
groups (0); four copies at `k = 2`
(0) and at `k = 1` (1); three copies
at `k = 3` (0); four distinct at
`k = 4` (1) and with a repeat (0);
five elements at `k = 2`, which does
not divide 5 (0); three copies each
of two values at `k = 2`, exactly the
three groups (1), and at `k = 3`,
only two groups (0); four doubled
values at `k = 4` (1); three copies
among eight at `k = 4`, more than the
two groups (0); and the value ceiling
doubled at `k = 2` (1): `1 1 0 1 1 0
1 1 0 1 1 0 1 1 0 0 1 0 1 0 0 1 0 1 0
1`; a big case folding 200
deterministic arrays of length 10,
`k = 1 + 7t % 5` and `nums[i] = 1 +
(5i + 3t + i * t) % 6` for `t` in
`0..200`, 87 of them true (`big case:
checksum 653685660`); and 1000 random
cases from the LCG (seed `3659`:
length uniform in `1..11`, `k` uniform
in `1..6`, values uniform in `1..5`,
small enough for the brute arm's
assignment search, with 278 true and
722 false) (`1000 random cases:
checksum 956493942`). Every checksum
folds an answer's bit as `check =
(check * 131 + bit) % 1000000007`.
`partition_array.py` mirrors the ★ arm
and its output is byte-identical.

## Differential


`differential.kara` holds copies of
the three arms and an independent
oracle. The oracle shares no mechanism
with any arm: it finds each distinct
value by scanning for first
occurrences and counts its copies by
scanning the whole array again,
keeping no table -- no frequency `Map`
as in the star arm, no sorting as in
the Solution arm, and no group
assignment as in the brute arm. It
does share the frequency modelling
with the star and Solution arms; the
brute arm, which builds the groups
literally, is what validates that
modelling against the statement, and
it agrees with the oracle on every
case. Cases are 1000 random cases from
the LCG (seed `3659`, the same
generation as the harness), the 200
deterministic big-case arrays, the
structured harness cases, degenerate
inputs (the empty array, `k` below
the domain, `k` above the length, and
zero and negative values), and arrays
at the length ceiling (a thousand
values each occurring 100 times at
`k = 1000`, answering `true` with
exactly 100 groups, and at `k = 2000`,
answering `false` with only 50;
all-distinct values as one group of
100000 and as singletons; and a varied
array where the star and Solution arms
must agree; brute arm excluded, since
its assignment search is for small
arrays). The checksum folds in each
oracle answer's bit as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle (the literal group-building check) |
| P4 | the arms agree with each other |
| P5 | the examples, `true`, `true`, and `false` |
| P6 | if `k` does not divide the length, the answer is `false` |
| P7 | at `k = 1` the answer is `true` |
| P8 | at `k = n` the answer is `true` exactly when every value is distinct |
| P9 | reversing the array changes nothing |
| P10 | rotating the array changes nothing |
| P11 | relabeling every value by adding 100 changes nothing |
| P12 | the injective relabeling `x -> 3x + 1` changes nothing |
| P13 | appending a whole new group of `k` fresh distinct values keeps a `true` answer `true` |
| P14 | doubling the array, when `k` divides the length, changes nothing |
| P15 | a `true` answer needs at least `k` distinct values |
| P16 | a `true` answer needs `k` to divide the length and not exceed it |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate inputs against the oracle, and arrays at the `n = 10^5` ceiling on the star and Solution arms |
| P21 | the 200 big-case arrays, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | true and false answers both actually occur among the random cases (278 and 722) |

All 17,712 checks pass: `1000 cases:
checksum 956493942, 17712 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer's bit as
in the harness.

## Benchmarks


The bench runs the ★ arm on 120 cases
generated in the loop. Each case has
`n = 25000` values drawn from the LCG
seeded `3659` (`state = (state *
1103515245 + 12345) % 2147483648`,
draw `state / 65536`), continuing
across cases. The first draw of a case
sets `k` to 500 or 1000 by its parity,
so the group count is 50 or 25; each
value is then `1 + draw % 1000`, so a
thousand values occur about 25 times
each and the largest frequency lands
near 40: at `k = 500` the answer is
`true`, at `k = 1000` `false`, 57 of
the 120 true, and either way every
element is counted before the largest
frequency is compared, so no case
exits early. The work is the
per-element hash-map count, on top of
the same generation loop every
implementation runs. Generation is
inside the timed region for every
implementation. The sink folds every
answer's bit as `check = (check * 131
+ bit) % 1000000007`. Every
implementation prints `120 cases:
checksum 157409734`; that sink was
verified on the Kara bench source
(`karac check` and `karac __mir-run`),
the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror
(`clang -O3`) and the Python mirror.
The C mirror counts in a fixed
open-addressing hash table of 4096
slots, sized for this workload's at
most 1000 distinct values, where the
other mirrors' maps grow as needed;
the counting itself is the same, but
its table never grows or rehashes.
The Kara bench binary is built and
measured by the coordinator
(`bench.sh`, generated by
`scripts/new-bench.sh`, builds with
`karac build --release`); the Go
mirror is untested, no Go toolchain.

BENCHTAB

Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~3.3, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 209 ms |
| Rust (`rustc -O`) | 105 ms |
| Rust (`rustc -O`, overflow-checks) | 104 ms |
| C (`clang -O3`) | 24 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 2.17 s |
