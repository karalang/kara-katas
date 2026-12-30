# 3667. Sort Array by Absolute Value

Given an integer array `nums`, rearrange its
elements in non-decreasing order of their
absolute value and return the rearranged
array. The absolute value of `x` is `x` if
`x >= 0` and `-x` if `x < 0`. If two
elements share an absolute value, either
relative order is accepted.

```
nums = [3, -1, -4, 1, 5] -> [-1, 1, 3, -4, 5]
nums = [-100, 100] -> [-100, 100]
```

In the first example the absolute values are
3, 1, 4, 1, 5, which rearrange to 1, 1, 3,
4, 5. In the second both absolute values are
100, so either order is valid.

This is a premium (Easy) problem and the
official statement was not directly
readable; the statement, examples and
constraints above are as reported by
secondary sources that mirror it, and are
flagged as such rather than verified against
LeetCode itself. The reported constraints
are `1 <= nums.length <= 100` and `-100 <=
nums[i] <= 100`. Each arm is `fn
sort_by_absolute_value(nums: ref Vec[i64])
-> Vec[i64]` (the solution arm as
`Solution.sort_by_absolute_value`; the brute
arm as `sort_by_absolute_value_brute`). The
arms also answer the empty array, outside
the constraints, with the empty array, and
order values far past +-100 correctly in
i64.

Because the statement accepts any tie order,
the arms would not agree element for element
unless the tie is pinned down, so this kata
canonicalizes it: elements are ordered by
the pair `(abs(x), x)` ascending -- absolute
value first, and among equal absolute values
the smaller value (the negative one) first.
That is one of the valid rearrangements, it
matches both examples as reported, and it
makes the three arms, the mirrors and the
differential oracle agree exactly. Under it
`[5, -5]` answers `[-5, 5]` and `[-4, -1, 3,
2]` answers `[-1, 2, 3, -4]`.

The whole problem is one ordering key. What
makes it worth three arms is that the key
can be applied by sorting elements, by
counting distinct values, or by repeated
literal selection, and the reported bounds
(at most 100 elements, values in -100..100,
so at most 201 distinct values) make the
counting arm genuinely competitive while the
selection arm stays checkable.

## Approaches

The star arm sorts by the key directly:
`sorted_by_key` with the tuple key
`(x.abs(), x)` compares absolute values
first and breaks ties by value,
lexicographically, computing each key once.
The Solution arm counts instead: a `Map`
from value to multiplicity collapses
duplicates, the distinct values are sorted
once by the same key, and each is emitted as
many times as it was counted -- the
counting/bucket idea with the bucket kept in
a `Map` rather than an array sized by the
largest absolute value, so it stays correct
for values far outside the reported bounds.
The brute arm is the statement literally:
repeated selection, each round scanning the
not-yet-used elements for the best one under
the literal rule -- smaller absolute value
wins, equal absolute value goes to the
smaller value -- with no sorting or counting
machinery. The differential checks all three
against an independent oracle that neither
sorts, counts nor selects: it counts each
element's rank (how many elements must
precede it) and writes it directly into that
slot of a pre-sized output.

| file | mechanism |
|---|---|
| `sort_by_absolute_value.kara` ★ | `nums.sorted_by_key(\|x\| (x.abs(), x))`, one lexicographic tuple-key sort; `O(n log n)` time, `O(n)` space |
| `sort_by_absolute_value_solution.kara` | the Solution template's arm: count multiplicities in a `Map[i64, i64]` via `entry(x).or_insert(0)`, sort the distinct keys from `counts.keys()` by `(x.abs(), x)`, emit each key its counted number of times; `O(n + d log d)` time for `d` distinct values, `O(n)` space |
| `sort_by_absolute_value_brute.kara` | literal definition: repeated selection over not-yet-used elements, explicit absolute-value comparison with the smaller-value tie rule; `O(n^2)` time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (rank counting into a pre-sized output -- no sort, no counting map, no selection), twenty-three properties in all, plus the structured harness cases, degenerate and out-of-constraint inputs, the 200 big cases, and the 1000 random cases |

Idiomatic probing notes. `sorted_by_key` on
a `ref Vec[i64]` with the tuple key
`(x.abs(), x)` in the star arm; counting
with `*counts.entry(x).or_insert(0) += 1`,
collecting distinct values with
`counts.keys()`, `sort_by_key` on them, and
reading multiplicities back with
`counts.get(k) ?? 0` in the Solution arm;
and `Vec.filled(n, false)` used flags with
nested index loops in the brute arm were all
probed with `karac check` and runs and work
as written. The closure parameter of
`sort_by_key` / `sorted_by_key` over
`Vec[i64]` arrives as a copied `i64`, and
writing `*x` for it is rejected with a
diagnostic saying exactly that -- a guided
rejection, not a gap (classification: none).
`x.abs()`, `Vec` equality, `nums.sorted()`
and `sort_by` with
`a.abs().cmp(b.abs()).then(a.cmp(b))` were
likewise probed and work.

All three arms print the same 3 lines. The
first line is the two examples plus extras,
each case space-separated with cases
separated by ` | ` (the empty case as `[]`):
the examples `[3, -1, -4, 1, 5]` and `[-100,
100]`; `[-4, -1, 3, 2]`; the empty array;
lone 0, 7 and -7; `[5, -5]`, which the
canonical rule flips; three zeros; a mix
with a zero and a +-2 tie; an already
canonical array; reverse absolute order from
the bounds; all-negative and all-positive
triples; duplicated +-2 around a zero; both
bounds with their neighbours; values far
outside the constraints; and two +-1 pairs:
`-1 1 3 -4 5 | -100 100 | -1 2 3 -4 | [] | 0
| 7 | -7 | -5 5 | 0 0 0 | 0 -1 -2 2 10 | 0
-1 2 -3 | 0 -1 50 -99 100 | -1 -3 -5 | 1 3 5
| 0 -2 -2 2 2 | 0 -99 99 -100 100 | 1
-999999999 1000000000 | -1 -1 1 1`; a big
case of 200 deterministic cases, case `t` of
length `1 + t % 100` (reaching the reported
length ceiling) with element `i` equal to
`((37 * t + 53 * i) % 201) - 100`, spanning
the whole reported value range (`big case:
checksum 334775954`); and 1000 random cases
from the LCG (seed `3667`: length uniform in
`1..20`, each element uniform in `-20..20`,
so sign ties and zeros occur often -- 950
cases contain a negative, 226 a zero, 592 a
pair of distinct values with equal absolute
value, and 57 are singletons) (`1000 random
cases: checksum 953513177`). Every checksum
folds each output element `x` in order as
`check = (check * 131 + (x + 100)) %
1000000007`, the +100 offset making every
folded term non-negative over the generated
range. `sort_by_absolute_value.py` mirrors
the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle. The
oracle shares no mechanism with any arm: for
each element it counts its rank -- how many
elements must precede it, those with a
smaller `(abs, value)` pair plus earlier
copies of the same value -- and writes it
directly into that slot of a pre-sized
output, so no comparison ever moves an
element past another -- no key sort as in
the star arm, no counting `Map` as in the
Solution arm, and no repeated selection as
in the brute arm. Cases are 1000 random
cases from the LCG (seed `3667`, the same
generation as the harness), the 200
deterministic big cases, the structured
harness cases, and degenerate and out-of-
constraint inputs (the empty array, repeated
bounds, values at the i32 extremes and at
+-10^9). The checksum folds each oracle
output element as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, under the canonical tie rule |
| P6 | the output length equals the input length |
| P7 | the output is a permutation of the input |
| P8 | absolute values are non-decreasing along the output |
| P9 | equal absolute values appear in non-decreasing value order (the canonical tie rule) |
| P10 | the first element has the smallest absolute value, the last the largest |
| P11 | sorting the output again changes nothing |
| P12 | reversing the input changes nothing |
| P13 | negating every element leaves the absolute-value sequence unchanged |
| P14 | scaling by a positive factor scales the output element for element |
| P15 | appending a zero puts a zero first, the rest untouched |
| P16 | the sum and the sum of absolute values are preserved |
| P17 | the star arm is deterministic |
| P18 | each generated case is in the valid domain |
| P19 | the structured harness cases, all arms against the oracle |
| P20 | degenerate and out-of-constraint inputs, all arms against the oracle |
| P21 | the 200 big cases, all arms against the oracle, folding to the harness big checksum |
| P22 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum |
| P23 | negatives, zeros, sign ties and singletons all actually occur among the random cases (950, 226, 592 and 57) |

All 17,688 checks pass: `1000 cases:
checksum 953513177, 17688 checks over 3
arms: 0 failures`. The checksum folds each
oracle output element as in the harness.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop. The LCG seeded `3667`
(`state = (state * 1103515245 + 12345) %
2147483648`) continues across cases, and
each case is 100 elements -- the reported
length ceiling -- each element `state % 201
- 100` after one LCG step, so values span
the whole reported -100..100 range and sign
ties are frequent. Each case is sorted by
the canonical key `(abs(x), x)`; generation
is inside the timed region for every
implementation. The sink folds every output
element `x` as `check = (check * 131 + (x +
100)) % 1000000007`. Every implementation
prints `20000 cases: checksum 519996799`;
that sink was verified on the Kara bench
source (`karac check` and `karac __mir-
run`), the Rust mirror (`rustc -O`, and the
overflow-checks twin), the C mirror (`clang
-O3`, `qsort` with an absolute-value-then-
value comparator over a stack array) and the
Python mirror. The Kara bench binary is
built and measured by the coordinator
(`bench.sh`, generated by `scripts/new-
bench.sh`, builds with `karac build
--release`); the Go mirror is untested, no
Go toolchain.

BENCHTAB


Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~6.6, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 111 ms |
| Rust (`rustc -O`) | 93 ms |
| Rust (`rustc -O`, overflow-checks) | 180 ms |
| C (`clang -O3`) | 197 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.82 s |
