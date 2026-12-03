# 2902. Count of Sub-Multisets With Bounded Sum

You are given a **0-indexed** array `nums` of non-negative integers,
and two integers `l` and `r`.

Return *the **count of sub-multisets** within* `nums` *where the sum of
elements in each subset falls within the inclusive range of* `[l, r]`.

Since the answer may be large, return it modulo `10^9 + 7`.

A **sub-multiset** is an **unordered** collection of elements of the
array in which a given value `x` can occur `0, 1, ..., occ[x]` times,
where `occ[x]` is the number of occurrences of `x` in the array.

**Note** that:

- Two **sub-multisets** are the same if sorting both sub-multisets
  results in identical multisets.
- The sum of an **empty** multiset is `0`.

```
nums = [1, 2, 2, 3],       l = 6, r = 6  ->  1
nums = [2, 1, 4, 2, 7],    l = 1, r = 5  ->  7
nums = [1, 2, 1, 3, 5, 2], l = 3, r = 5  ->  9
```

**Constraints:** `1 <= nums.length <= 2 * 10^4`; `0 <= nums[i] <= 2 *
10^4`; the sum of `nums` does not exceed `2 * 10^4`; `0 <= l <= r <= 2 *
10^4`.

## Approaches

| file | mechanism |
|---|---|
| `bounded.kara` ★ | the count of sub-multisets by sum, one distinct value at a time from a `SortedMap` of counts: a value v met c times turns `ways` into `next[s] = ways[s] + ways[s - v] + .. + ways[s - c v]`, kept as a running sum along each step of v. Zeros only multiply the count by one more than their number. At most about 200 distinct values fit in a sum of 2 * 10^4, so O(S √S) for a sum S |
| `bounded_prefix.kara` | the same window sums read off a prefix array along each step of v, `prefix[s] - prefix[s - (c + 1) v]`, the values counted by `Map.entry` and the range summed by a `fold` over a slice. O(S √S) |
| `bounded_subtract.kara` | the counts as a polynomial, changed in place: taking 0 to c copies multiplies it by `(1 - x^((c + 1) v)) / (1 - x^v)`, a pass upwards adding `ways[s - v]` (any number of copies), then a pass downwards taking `ways[s - (c + 1) v]` away (more than c). The values grouped in a sorted copy. O(S √S) |
| `bounded_copies.kara` | one copy at a time, as a 0/1 knapsack, equal copies told apart by order: the k-th copy of a value may be taken only when the one before was, so each sub-multiset is counted once. O(n S), slower when a value repeats |
| `bounded_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `HashMap` of counts, the zeros removed from it, and a window over `dp` per value with `i64` sums wrapped by `MOD`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

The ★ arm was checked first in Python against every subset of 5000
random cases of up to 10 numbers, each subset sorted so that equal
sub-multisets count once, before any arm was written.

Every arm prints the same 4 lines: LeetCode's three examples and three
zeros beside 1 and 2; then 1 to 199, a sum of 19900 near LeetCode's
most, over every sum, at its half and at its top hundred, and 2000 ones
between 700 and 1300; then 3000 random cases of 1 to 8 numbers from 0
to 6, and 50 of up to 200 numbers from 0 to 40, each with a random range
of sums, as a total and a checksum of the counts. `bounded.py` mirrors
the ★ arm and its output is byte-identical.

```
1 7 9 8
249722536 342052310 5272175 601
3000 small cases: counts total 30405, checksum 489599087
50 cases of up to 200: counts total 121633759, checksum 234996957
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every sub-multiset listed as how many copies of each
distinct value it takes, 0 up to the number present, and those whose
sum is in range counted. It draws 2000 random cases of 1 to 8 numbers
from 0 to 6, then 50 of up to 200 numbers from 0 to 40, each with a
random range of sums, all before any arm answers; the literal reading
is asked only of the first 2000.

| | property |
|---|---|
| P1 | up to 8 numbers, the count is the literal reading's |
| P2 | every sum from 0 to the total: the product of one more than each distinct value's number of copies |
| P3 | the range cut in two at its middle: the two counts add up to it |
| P4 | the range mirrored, every sum s read as total - s: the same count, each sub-multiset paired with what it leaves |
| P5 | one more zero: the count times (z + 2) / (z + 1), for z zeros |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2050 cases, counts total 920284982: checksum
107252438, 61500 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python search over the same cases gives the same
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed. Nine fail the
same way under both backends. M3 does not: its counts depend on the
order the prefix arm walks its `Map` of values, which is random per
process, so each run gives slightly different failure counts. Pinned
with `KARAC_HASH_SEED=5`, two LLVM runs and an interpreter run all gave
P1 1570, P2 1939, P4 1534, P5 420, P6 1620, so this is the walk order
and not a backend divergence; the correct arm does not depend on the
order.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the window one copy too long | P1 1247, P2 1672, P4 1249, P6 1296 |
| M2 | ★: the zeros never counted | P1 795, P2 976, P5 1709, P6 835 |
| M3 | prefix: the prefix taken along steps of 1 | P1 1571, P2 1937, P4 1543, P5 394, P6 1621 (LLVM run; see above) |
| M4 | prefix: the range's top sum left out | P1 1446, P2 2050, P3 962, P4 827, P6 1493 |
| M5 | subtract: the cut at c copies | P1 1559, P2 2007, P4 1188, P6 1609 |
| M6 | subtract: the cutting pass run upwards | P1 1051, P2 1402, P4 1161, P6 1100 |
| M7 | copies: every copy offered to every count | P1 982, P2 1324, P5 835, P6 1031 |
| M8 | copies: a copy never makes the sum v | P1 1630, P2 2050, P4 725, P5 183, P6 1680 |
| M9 | solution: the window's far end taken from the new counts | P1 1173, P2 1543, P4 1225, P6 1222 |
| M10 | solution: the range's top sum left out | P1 1446, P2 2050, P3 962, P4 827, P6 1493 |

## Benchmarks

The bench draws 10 cases of 200 numbers below 200, a sum near
LeetCode's most of 2 * 10^4, each with a random range of sums, all
first, then answers each 4 times by the ★ arm in all five languages: a
`SortedMap` in Kāra, a `BTreeMap` in Rust, a table indexed by value in
C, and a map whose keys are sorted in Go and Python. Every
implementation prints `10 cases of 200, 4 rounds: counts total
607385648, checksum 947404347`.

BENCHTAB

## Verification

All five arms print the same output as `bounded.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The ★ arm first counted each value with `times[x] = times.get(x) ?? 0 +
1;`, Python's `d.get(x, 0) + 1` in Kāra's words. `??` binds loosest, so
that is `times.get(x) ?? (0 + 1)` and every count stays 1; the check
passed it with nothing said. It was caught before the first run and
written `(times.get(x) ?? 0) + 1`. A warning for arithmetic on the
right of a `??` over a number is kara `B-2026-12-02-205`. The other arms
checked clean as written.

LeetCode's Rust template took 32 `karac fix` edits in one run, the
wrapper included: `use std::collections::HashMap` went, `Map` being in
the prelude, and `struct Solution {}` came for the `impl`; `Vec<..>` and
`HashMap<..>` took brackets, the `HashMap` became a `Map[i64, i64]`, and
the `usize` sums and keys became `i64`, with `x as usize` read as
`x as i64`; `vec![0i64; total + 1]` became `Vec.filled`; `for &x in
&nums` became `for x in ref nums`; `cnt.remove(&0)` lost its `&`, and
`|&x|`, `(&v, &c)` and `Solution::` lost their Rust marks.
