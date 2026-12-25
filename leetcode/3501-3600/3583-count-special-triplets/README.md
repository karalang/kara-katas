# 3583. Count Special Triplets

You are given an array `nums` of integers. A
special triplet is a triple of indices `(i, j,
k)` with `i < j < k` such that `nums[i] == 2 *
nums[j]` and `nums[k] == 2 * nums[j]`. Return
the number of special triplets, modulo `10^9 +
7`.

```
nums = [6,3,6] -> 1
nums = [0,1,0,0] -> 1
nums = [8,4,2,8,4] -> 2
```

In the first example the only triplet is the
whole array: `6 == 2 * 3` on both sides. In the
second, zero is its own double, so the middle
must be a zero with another zero on each side:
only `(0, 2, 3)` qualifies, since the zero at
index `3` has no zero after it and the `1` would
need `2`s around it. In the third, the `4` at
index `1` is a middle with one `8` on each side,
and the `2` at index `2` is a middle with one
`4` on each side (indices `1` and `4`); the last
`4` has no `8` after it. That gives `1 + 1 = 2`.

**Constraints:** `3 <= n <= 10^5` and `0 <=
nums[i] <= 10^5`. Each arm is `fn
special_triplets(nums: ref Vec[i64]) -> i64`
(the solution arm as
`Solution.special_triplets`; the brute arm as
`special_triplets_brute`). Counts are taken
modulo `10^9 + 7` in every arm; the true count
can be as large as `C(n, 3)` (an all-zero
array), about `1.7 * 10^14` at the ceiling.

## Approaches

Fix the middle index `j`. A triplet with that
middle chooses any occurrence of `2 * nums[j]`
strictly before `j` and any occurrence strictly
after `j`, independently, so its count is a
product of two frequencies. The star arm
maintains both frequencies in one pass: `right`
starts as the frequency of every value, each
element is removed from `right` as the pass
reaches it (so `right` counts only indices after
`j`), and `left` gains `nums[j]` only after `j`
is scored (so `left` counts only indices before
`j`). That ordering is what makes zero work,
since `2 * 0 = 0` and the middle element must
count on neither side. The Solution arm instead
collects every value's occurrence positions once
and answers each middle from the static lists by
binary search. The brute arm enumerates index
triples literally, so the differential can check
all three against an independent outer-pair
oracle.

| file | mechanism |
|---|---|
| `special_triplets.kara` ★ | one pass with left/right frequency arrays sized by the largest value present: `right` starts full and each element is removed before it is scored as a middle, `left` gains it afterwards, and the middle contributes `left[2x] * right[2x]` (skipped when `2x` exceeds the maximum present); `O(n + max)` time |
| `special_triplets_solution.kara` | the Solution template's arm: every value's occurrence positions are collected into a list (sorted for free, as indices arrive in order), and for each middle `j` two `partition_point` binary searches on the `2 * nums[j]` list count the occurrences before `j` and up to `j`, the rest being after; the contribution is their product; no running frequencies; `O(n log n + max)` time |
| `special_triplets_brute.kara` | the statement literally: every triple of indices `i < j < k` is enumerated in nested loops and counted exactly when `nums[i]` and `nums[k]` both equal `2 * nums[j]`; no frequencies, no position lists; `O(n^3)`, small inputs only |
| `differential.kara` | the three arms against an independent oracle (fix the outer pair `(i, k)` with equal even values and literally scan the indices between them for a middle worth half the outer value; no frequencies, no position lists, no triple enumeration), eighteen properties in all, and an exhaustive sweep of every length-4 array over `[0,1,2,4]` plus the structured harness cases |

Idiomatic probing notes. `Vec.filled(mx + 1, 0)`
is the spelling for the frequency arrays and
`Vec.filled(mx + 1, [])` for the position lists;
the latter's rows do not alias (a probe pushing
into row `0` printed `[[1], [], []]`). Two
natural spellings do not work for a filled
vector: `let v: Vec[i64] = [0; 3];` fails with
`error[E0200]: a '[v; n]' literal builds an
'Array', not a 'Vec': write 'Vec.filled(3, 0)'`,
and `vec![0; 3]` works only with a deprecation
warning pointing at `Vec.filled`. For the binary
search, `v.partition_point(|p| *p < j)` works as
written, including capturing `j` in the closure,
and returns the count of elements satisfying the
predicate. The other natural spelling,
`v.binary_search(3)` on `[1,3,3,7]`, returns
`Some(2)` -- an `Option` index of some match,
with no insertion point for a miss (`None`) and
no duplicate range -- so it cannot express the
before/after counts, and `v.lower_bound(3)`
fails with `error[E0236]: no method
'lower_bound' on type 'Vec'`. A `Map` single
pass was also probed as the alternative star
shape: `Map.new()`, `m.get(k)` returning
`Option`, `m.get_or(k, 0)`, `m.contains_key(k)`,
`m[k]`, and the literals `{}` and `Map.from([(1,
2)])` all work, but the counting idiom needs a
dereference -- `m.entry(x).or_insert(0) += 1`
fails with `error[E_ASSIGN_TARGET_NOT_PLACE]:
... write '*' in front of it`, while
`*m.entry(x).or_insert(0) += 1` works, as does
`pos.entry(x).or_insert([]).push(i)` for
position lists. The frequency arrays were kept
for the star arm because the value domain is
bounded and dense in the bench. No silent
workarounds were needed.

All three arms print the same 3 lines. The first
line is the answers of the three examples above
(`1`, `1`, `2`) plus extras, in order: three
zeros (the one triplet); four zeros (every
choice of three indices); `[1,2,3]` (no doubled
outer value); `[2,1,2]`; `[2,1,2,1,2]` (each `1`
sees doubled `2`s on both sides); `[4,2,1,2,4]`
(a doubling chain, every interior index the
middle of one triplet); `[100000,50000,100000]`
at the constraint ceiling; three `100000`s and
`[50000,100000,50000]` (a middle above `50000`
would need an outer value above the ceiling);
three `3`s (a nonzero constant never doubles
itself); `[6,6,3,6]` (two choices on the left);
three `1`s; `[2,2,1]` and `[1,2,2]` (the doubled
value on only one side); `[10,5,10,5,10,5,10]`
alternating; and `[0,0,1,0]`: `1 1 2 1 4 0 1 4 3
1 0 0 0 2 0 0 0 10 1`; a big case folding the
answer for every length-5 array over the values
`[0,1,2,4,8]` (3125 arrays, a doubling chain
plus zero) (`big case: checksum 177684871`); and
1000 random cases from the LCG (seed `3583`: `n`
uniform in `3..10`, values uniform in `0..8`,
small enough for the brute arm's triple loop and
dense in doublings) (`1000 random cases:
checksum 518670795`). Every checksum folds each
answer as `check = (check * 131 + got %
1000000007) % 1000000007`. `special_triplets.py`
mirrors the ★ arm and its output is byte-
identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: instead of
fixing the middle, it fixes the outer pair `(i,
k)` with equal even values and literally scans
the indices between them for a middle worth half
the outer value -- no frequency arrays, no
position lists, and no enumeration of index
triples. Cases are 1000 random cases from the
LCG (seed `3583`, the same generation as the
harness), plus an exhaustive sweep of every
length-4 array over `[0,1,2,4]`, the structured
harness cases, all-zero and constant arrays,
short arrays, and ceiling cases, each checked on
all three arms where applicable.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the three examples, `1`, `1` and `2`, on the star arm |
| P6 | bounds: the answer is at least `0` and at most `C(n, 3)` (every index triple; small `n`, so the modulo never wraps) |
| P7 | reversing the array preserves the answer (a triplet read backwards still has doubled values around its middle) |
| P8 | scaling every value by `3` preserves the answer, since `2 * (3 * x) = 3 * (2 * x)` |
| P9 | appending an element never hurts (existing triplets remain; the new element can only add triplets as a right end) |
| P10 | prepending an element never hurts, by the same argument at the left end |
| P11 | all-zero arrays answer `C(n, 3)` for `n` in `3..7`, since zero doubles to itself |
| P12 | a nonzero constant array answers `0` for values in `[1,3,100000]`, `n` in `3..6`, since `x` never equals `2 * x` for `x > 0` |
| P13 | no arm mutates the caller's `nums` |
| P14 | each generated case is in the valid domain: `n` in `3..10`, values in `0..8` |
| P15 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P16 | every length-4 array over `[0,1,2,4]`, plus the structured cases, all arms against the oracle |
| P17 | fewer than three elements hold no triplet: `[]`, `[0]`, `[0,0]` and `[6,3]` all answer `0` |
| P18 | at the ceiling, `[100000,50000,100000]` answers `1` while a middle above `50000` never counts (`[100000,50001,100000]` and three `100000`s answer `0`), and `[0,0,0]` answers `1` |

All 11,854 checks pass: `1000 cases: checksum
518670795, 11854 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of `n =
100000` (the constraint ceiling) generated in
the loop from the LCG (seed `3583`, continuing
across cases): each value is `draw % 16`, so
values lie in `0..15` and doubled outer values
occur constantly -- a small value range is what
makes the count large and exercises the product-
and-modulo step at nearly every middle.
Generation is inside the timed region for every
implementation. The sink folds every answer as
`check = (check * 131 + got % 1000000007) %
1000000007`. Every implementation prints `20
cases: checksum 976816964`; that sink was
verified on the Kara bench source (via `karac
__mir-run`), the Rust mirror (`rustc -O`, and
the overflow-checks twin), the C mirror (`clang
-O3`) and the Python mirror. The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load
about 1.4-1.7, sibling work on the same VM,
so medians are soft), one warmup then
medians of 5 whole-process runs (Python 3):
Kara 29 ms, Rust 29 ms (30 ms overflow-
checks), C 29 ms, Python 1341 ms. Sinks
identical across Kara/Rust/C/Python; Go
mirror untested, no Go toolchain.
