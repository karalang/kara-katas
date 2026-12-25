# 3566. Partition Array into Two Equal Product Subsets

You are given an array `nums` of
distinct positive integers and an
integer `target`. Determine whether
`nums` can be partitioned into two
nonempty disjoint subsets that together
cover every element, such that the
product of each subset is exactly
`target`. Return `true` if such a
partition exists and `false` otherwise.

```
nums = [3, 1, 6, 8, 4], target = 24 -> true
nums = [2, 5, 3, 7], target = 15 -> false
```

In the first example `{3, 8}` and
`{1, 6, 4}` both have product 24. In
the second, the total product is 210,
which is not 15 squared, so no partition
can work -- indeed every subset product
either misses 15 or leaves a complement
whose product is not 15.

**Constraints:** `3 <= nums.length <=
12`, `1 <= target <= 10^15`, and `1 <=
nums[i] <= 100` with all elements
distinct. Each arm is `fn
check_equal_partitions(nums: ref
Vec[i64], target: i64) -> bool` (the
solution arm as
`Solution.check_equal_partitions`; the
brute arm as
`check_equal_partitions_brute`), keeping
LeetCode's own method name
(`checkEqualPartitions`) for the
question. The arms also answer `false`
for fewer than two elements or a target
below 1, as generalities outside the
constraints.

## Approaches

A partition is an assignment of each
element to one of two sides, so with `n
<= 12` every arm is exponential in `n`
and they differ in how they walk the
`2^n` assignments. The star arm recurses
element by element and prunes a side
whose product would pass `target`, since
positive elements can only grow a
product. The Solution arm enumerates
subset masks and computes both products
in full. The brute arm recurses over all
assignments with no pruning and checks
only complete assignments, so the
differential can check all three against
an oracle that reasons about subset
products as a set and about the total
product, neither of which any arm does.

| file | mechanism |
|---|---|
| `check_equal_partitions.kara` ★ | recursive DFS assigning each element in array order to side A first, then side B, carrying both running products and both counts; an assignment is pruned when the side's product would exceed `target`, tested as `prod <= target / x` before multiplying so nothing overflows; a leaf wins when both products equal `target` and both counts are positive |
| `check_equal_partitions_solution.kara` | the Solution template's arm: subset-mask enumeration over masks `1 .. 2^n - 2` (nonempty proper subsets), computing the subset product and the complement product in `i128` for each mask and comparing both with `target`; no recursion, no pruning |
| `check_equal_partitions_brute.kara` | the statement literally: recursion over all `2^n` assignments to side A or B with no pruning of any kind, products in `i128`, checking both products and both nonempty counts only at a complete assignment |
| `differential.kara` | the three arms against an independent oracle (subset-product-set DP keeping only products that divide `target`, plus the total product equalling `target` squared in `i128`), fourteen more properties, and an exhaustive sweep of every subset of `[1, 2, 3, 4, 5, 6, 8, 10]` of size at least 3 at nine targets plus the structured harness cases |

Idiomatic probing notes. Probed and
working as written: `Set[i64]` with
`Set.new()`, `insert`, `contains`, and
`reachable.iter().collect()` into a
`Vec[i64]` snapshot for the oracle's
subset-product set; `nums.contains(v)`
on `Vec[i64]` for the generation
rejection loops; `mask & (1 << i)` for
mask enumeration; `i128` products with
implicit widening from `i64` (`prod_a *=
nums[i]`, `let want: i128 = target`),
which is what lets the Solution and
brute arms form literal products up to
`10^24` without capping; `(got as i64)`
to fold a boolean into the checksum;
`nums.clone()` followed by `sort()` in
the differential; and a `Vec[(Vec[i64],
i64)]` of harness cases read as
`cases[i].0` and `cases[i].1`. Two exact
diagnostics from probing: destructuring
a case, `let (nums, target) = cases[0]`,
fails with
`error[E_INDEX_MOVE_NON_COPY]` because
the tuple is not `Copy`, so the fields
are read in place; and spelling the
widening as a cast, `prod_a *= nums[i]
as i128`, draws `warning[lossless_cast]`
(unnecessary cast: `i64` widens to
`i128` implicitly), so the implicit form
is used. No silent workarounds were
needed: every construct in the arms is
the natural spelling probed above.

All three arms print the same 3 lines.
The first line is the two examples above
plus eighteen extras: `[1, 2, 3, 6]`
target 6, `[2, 3, 7, 42]` target 42 and
with 41 in place of 42, `[8, 9, 6, 12]`
target 72 and with 13 in place of 12,
`[2, 4, 8, 16]` target 32, `[3, 9, 27,
81]` target 243, `[100, 99, 98, 97]`
target 9900, `[1, 100, 2, 50]` target
100, `[1, 2, 4, 8, 16, 32]` target 256,
`[7, 11, 13, 17]` target 77, `[6, 35,
10, 21]` target 210 and with 22 in place
of 21, `[1, 3, 5, 15]` target 15, `[2,
6, 3, 4]` target 12, `[1, 2, 3]` target
1, and `[2, 3, 6]` / `[2, 3, 7]` at
target 6, in order: `true false true
true false true false true true false
true false false true false true true
false true false`; a big case folding
1399 structured cases (every triple `[a,
b, a * b]` with `2 <= a < b <= 30` and
`a * b <= 100` at targets `a * b` and `a
* b + 1` and with a 1 appended, every
distinct quadruple `[a, b * c, b, a *
c]` with `a, b` in 2..12 and `c` in 2..6
at targets `a * b * c` and `a * b * c +
1`, and `n = 12` constraint-edge cases
including a constructed true case at
target 91530432000 and `[89, ..., 100]`
at target `10^15`) (`big case: checksum
975178154`); and 1000 random cases from
the LCG (seed `3566`: `n` uniform in
3..12 and a mode uniform in 0..2 --
constructive, where triple groups `[x *
y, x, y]` and quadruple groups `[a, b *
c, b, a * c]` with distinct elements are
shuffled and the product of the group
factors is a target the array partitions
at; near-miss, the same construction at
target + 1, always false since the total
product is the constructed target
squared; or unstructured distinct values
in 1..100 with a target in 1..100000 --
a purely random target almost never
partitions, so the constructive modes
exercise the true branch, 328 of the
1000 cases) (`1000 random cases:
checksum 181299569`). Every checksum
folds the boolean as `check = (check *
131 + (got as i64) + 1) % 1000000007`.
`check_equal_partitions.py` mirrors the
★ arm with the identical deterministic
search order and generation, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle is subset-product-set dynamic
programming plus total-product
reasoning: a partition exists exactly
when the total product equals `target`
squared (computed in `i128`) and some
subset has product `target`, since the
complement of such a subset then also
has product `target`, and with at least
two distinct positives that subset is
automatically nonempty and proper except
for the `[1]` / `[1]` case, which the
same two conditions already capture. The
subset products are a `Set[i64]` grown
element by element over a snapshot
`Vec`, keeping only products that divide
`target`. No assignment recursion (the
star and brute arms) and no mask
enumeration (the Solution arm). Cases
are 1000 random cases from the LCG (seed
`3566`, the same generation as the
harness), plus an exhaustive sweep of
every subset of `[1, 2, 3, 4, 5, 6, 8,
10]` of size at least 3 (219 subsets) at
targets 1, 2, 3, 4, 6, 8, 12, 24 and 60,
and the twenty structured harness cases.

| | property |
|---|---|
| P1 | every arm agrees with the subset-product-set oracle |
| P2 | the arms agree with each other |
| P3 | the two examples, true and false, on the star arm |
| P4 | reversing the array preserves the answer, by oracle and by star arm |
| P5 | rotating the array preserves the answer |
| P6 | appending a 1 (when absent) preserves the answer |
| P7 | multiplying `target` by 101, a prime above every element, is always false |
| P8 | if some element does not divide `target`, the answer is false |
| P9 | if the total product is not `target` squared, the answer is false |
| P10 | `target` 1 is always false for distinct positives with `n >= 3` |
| P11 | each generated case is in the valid domain: `n` in 3..12, distinct values in 1..100, `target` in 1..10^15 |
| P12 | a true answer at `target` is false at twice `target` |
| P13 | sorting the array preserves the answer |
| P14 | removing a 1 (when present) preserves the answer |
| P15 | every subset of `[1, 2, 3, 4, 5, 6, 8, 10]` of size at least 3 at nine targets, plus the structured cases, all arms against the oracle |

All 28,955 checks pass: `1000 cases:
checksum 181299569, 28955 checks over 3
arms: 0 failures`. The checksum folds in
each oracle boolean as in the harness,
so it matches the harness random line.

## Benchmarks

The bench runs the ★ arm on 20,000 cases
of `n = 12` generated in the loop from
the LCG (seed `3566`): a mode uniform in
0..2 -- constructive equal-product
groups (triples `[x * y, x, y]` and
quadruples `[a, b * c, b, a * c]` with
distinct elements, shuffled), the same
construction at target + 1, or distinct
values uniform in 1..100 with a target
uniform in 1..100000. Generation is
inside the timed region for every
implementation. The sink folds each
boolean result as `check = (check * 131
+ (got as i64) + 1) % 1000000007`. Every
implementation prints `20000 cases:
checksum 366763836`; that sink was
verified on the Kara bench source (via
`karac __mir-run`), the Rust mirror
(`rustc -O`), the C mirror (`clang -O3`)
and the Python mirror, and `bench.sh`
checks the compiled Kara sink against
the Rust, C and Go mirrors before
timing. The Go mirror is untested, no Go
toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 131 ms, Rust 116 ms (113 ms overflow-checks), C 108 ms, Python 3670 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.