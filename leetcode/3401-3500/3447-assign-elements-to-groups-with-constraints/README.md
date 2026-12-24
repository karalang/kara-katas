# 3447. Assign Elements to Groups with Constraints

Given `groups`, where `groups[i]` is the size of
the `i`-th group, and `elements`, assign one
element to each group: element `j` may go to
group `i` only if `groups[i]` is divisible by
`elements[j]`; if several elements qualify, the
one with the smallest index `j` is assigned; if
none qualifies, the group gets `-1`. An element
may be assigned to more than one group. Return
`assigned`, where `assigned[i]` is the chosen
index or `-1`.

```
groups = [8,4,3,2,4],   elements = [4,2]   -> [0,0,-1,1,0]
groups = [2,3,5,7],     elements = [5,3,3] -> [-1,1,0,-1]
groups = [10,21,30,41], elements = [2,1]   -> [0,1,0,1]
```

In the first example `elements[0] = 4` goes to
groups 0, 1 and 4, `elements[1] = 2` to group 3,
and group 2 gets nothing. In the third, the `2`
at index 0 takes the even groups and the `1` at
index 1 the odd ones.

**Constraints:** `1 <= groups.length <= 10^5`;
`1 <= elements.length <= 10^5`;
`1 <= groups[i] <= 10^5`;
`1 <= elements[i] <= 10^5`.
Each arm is
`fn assign_elements_to_groups_with_constraints(
groups: Vec[i64], elements: Vec[i64]) -> Vec[i64]`
(the solution arm as
`Solution.assign_elements_to_groups_with_constraints`;
the brute arm as
`assign_elements_to_groups_with_constraints_brute`).
Outside the constraints, empty `groups` answers
`[]` and empty `elements` answers all `-1` on all
three arms; nonpositive elements are ignored, a
group of 0 is divisible by every positive element
(so it takes the first one's index), and a
negative group is answered by its absolute value.

The priority is by index, not by element size:
for `groups = [12]`, `elements = [3, 2]` the
answer is `[0]`, even though 2 is the smaller
divisor. That ordering is what the star arm's
sieve exploits -- scanning elements in index
order, the first element to claim a group size
is exactly the smallest-index divisor of it, so
no later element may overwrite a claim. Two
skips keep the sieve honest and cheap: a repeated
element value can never win (its first occurrence
divides the same groups with a smaller index),
and a value above the largest group size divides
no nonzero group present. An element of 1 claims
every size, so the scan stops there.

## Approaches

| file | mechanism |
|---|---|
| `assign_elements_to_groups_with_constraints.kara` ★ | sieve over group sizes: `best[y]` is the smallest index of an element dividing `y`, filled by scanning elements in index order and claiming every still-unclaimed multiple of each distinct element value `x <= max(groups)`; each group then answers by one lookup. `sum(M / x)` over distinct values `x <= M` (at most `M log M`, about `1.2 * 10^6` steps at `M = 10^5`) plus `O(groups + elements)` time, `O(M)` extra space |
| `assign_elements_to_groups_with_constraints_solution.kara` | the Solution template's arm: a `Map` from element value to its first index, then per group enumerate the divisor pairs `(d, \|g\| / d)` for `d * d <= \|g\|` -- the only values that can divide the group -- and take the smallest mapped index among them. `O(elements + groups * sqrt(max group))` expected time, `O(distinct elements)` extra space |
| `assign_elements_to_groups_with_constraints_brute.kara` | literal definition: for each group, scan the elements from index 0 up and take the first that divides the group size, else `-1`. `O(groups * elements)` time, `O(1)` extra space beyond the answer |
| `differential.kara` | the three arms against a literal oracle (below), eight more properties, and fixed example / priority / duplicate / empty cases |

Idiomatic probing notes. The idioms this kata
wants all work as written, probed before use:
`groups.iter().map(|g| ...).max().unwrap_or(0)`
for the largest size, `elements.iter().enumerate()`
for index-plus-value scans, `Set[i64]` with
`contains` / `insert` for the sieve's distinct
values, `(*x..biggest + 1).step_by(*x)` for the
multiples walk, `Vec.filled(biggest + 1, -1)` for
the claim table, and in the solution arm
`Map[i64, i64]` with
`first.entry(*x).or_insert(j)` keeping each
value's earliest index and `first.get(cand)`
returning an `Option` to match on. No gaps found
here. `karac fmt` is applied to all five `.kara`
files.

All three arms print the same 3 lines: the three
examples above plus index priority over element
size (`[12]`, `[3,2]`), a duplicate element
(`[6]`, `[4,3,3]`), an element above the group
(`[5,100000]`, `[100000,5]`), group 1 (`[1,2]`,
`[2,1]`), unmatched primes (`[7,11,13]`,
`[2,3,5]`), one element reused (`[6,10,15]`,
`[5,3,2]`), the empty elements (`[3,4]`, `[]`),
the empty groups (`[]`, `[2]`), constraint-maximum
values (`[100000,99991,1]`, `[99991,100000,1]`),
`[36,48,49]` / `[8,9,7]`, and duplicate groups
(`[12,12,18]`, `[4,6]`); a big case of 2000
groups, `groups[i] = 1 + (i * 7919) % 100000`,
and 2000 elements,
`elements[j] = 2 + (j * 104729) % 99999` (never 1,
so no single element takes every group); and
2000 random cases from the LCG (0..12 groups of
1..30, 0..12 elements of 1..15, so duplicates,
1s, empty sides and unmatched groups all occur).
The checksum folds each assigned index in as
`check = (check * 131 + got + 1) % 1000000007`,
the `+1` keeping `-1` (no element) distinct from
`0` (the first element) and every term
nonnegative.

```
[0,0,-1,1,0] [-1,1,0,-1] [0,1,0,1] [0] [1] [1,0] [1,0] [-1,-1,-1] [1,0,0] [-1,-1] [] [1,0,2] [1,0,2] [0,0,1]
big case: 2000 groups, 1094 assigned, checksum 842741752
2000 random cases: checksum 259059791
```

`assign_elements_to_groups_with_constraints.py`
mirrors the ★ arm (sieve over sizes, distinct
values only, index-order claims) and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle that shares no mechanism
with them: it scans the elements backwards for
each group, overwriting the pick at every
divisor, so the last write is the smallest index
-- the definition read in reverse, with no sieve,
no divisor enumeration and no early break. 1500
random cases from the LCG (0..10 groups of 1..24,
0..10 elements of 1..12), plus fixed example,
priority, duplicate, empty, constraint-maximum
and zero/negative-group cases on all three arms
and the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | validity and minimality from the definition: each pick is `-1` or an in-range divisor, no earlier element divides, and `-1` means no element divides |
| P3 | reversing `groups` reverses the answer |
| P4 | appending a duplicate of an existing element changes nothing |
| P5 | appending `1` fills exactly the `-1` entries with the new last index |
| P6 | prepending `1` assigns every group index 0 |
| P7 | scaling every group by 6 keeps or lowers each pick, never unassigns |
| P8 | doubling `groups` doubles the answer |
| P9 | the arms agree |
| P10 | rotating `groups` left by one rotates the answer left by one |

All 19,560 checks pass: `1500 cases: checksum
448106294, 19560 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer, as in
the harness.

## Benchmarks

The bench runs the ★ arm on 16 cases from the
LCG, each with 40000 groups of 1..100000 and
40000 elements of 2..100000 (never 1, so the
sieve never exits early), folding each assigned
index + 1 into the checksum. Every implementation
prints `16 queries: checksum 487500404`; that
sink was verified identical across the Kara, Rust,
C and Python mirrors. Generation is inside the
timed region for every implementation.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load
average about 1.7--1.9 with sibling katas running,
so the medians are soft), one warmup run then
medians of 5 runs (Python median of 3): Kara
174 ms, Rust 213 ms, C 82 ms, Python 2.12 s.
The Go mirror is written but untested -- no Go
toolchain on this machine.
