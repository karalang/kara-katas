# 2941. Maximum GCD-Sum of a Subarray

You are given an array of integers `nums` and an integer `k`.

The **gcd-sum** of an array `a` is calculated as follows:

- Let `s` be the sum of all the elements of `a`.
- Let `g` be the **greatest common divisor** of all the elements of
  `a`.
- The gcd-sum of `a` is equal to `s * g`.

Return *the **maximum gcd-sum** of a subarray of* `nums` *with at least*
`k` *elements.*

```
nums = [2, 1, 4, 4, 4, 2], k = 2  ->  48  ([4, 4, 4]: 12 * 4)
nums = [7, 3, 9, 4], k = 1        ->  81  ([9]: 9 * 9)
```

**Constraints:** `n == nums.length`; `1 <= n <= 10^5`; `1 <= nums[i] <=
10^6`; `1 <= k <= n`.

The numbers are positive, so among the subarrays ending at `r` that
share a gcd, the longest has the largest sum, and the subarrays ending
at `r` have at most about 20 different gcds, since each new one at
least halves. At LeetCode's most the answer reaches 10^17, which fits
an `i64`.

## Approaches

| file | mechanism |
|---|---|
| `gcd.kara` ★ | for each end `r`, the runs of starts sharing a gcd as `(gcd, earliest start)` pairs, built from the runs for `r - 1` by taking each gcd with `nums[r]` and merging equal neighbours; each run's longest subarray counts when it holds `k` numbers. O(n log max) |
| `gcd_sparse.kara` | from each start, a sparse table of gcds read in two overlapping lookups by a closure; binary lifting finds the last end of each run of equal gcds, where the sum is largest, and the next run starts one past. O(n log n log max) |
| `gcd_left.kara` | the ★ walk mirrored: starts taken from the right, each keeping the runs of ends that share a gcd with the latest end of each, a merged run's entry overwritten in place. O(n log max) |
| `gcd_dedup.kara` | the ★ runs as an iterator chain: the old runs mapped through the gcd with `(nums[r], r)` chained on, merged by `dedup_by_key` on the gcd, and the best taken by `filter`, `map` and `fold`. **It does not check**: B-2026-12-02-212, below |
| `gcd_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `gcd`, `i64` prefix sums over the `i32`s, and the `(start, gcd)` runs rebuilt for each end with `last().unwrap()` comparisons, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

**`gcd_dedup.kara` does not check.** Its merge is Rust's
`next.dedup_by_key(|run| run.0)`, and Kāra's `Vec` has `dedup` but
neither `dedup_by_key` nor `dedup_by`: the check refuses the call
(E0236, "no method 'dedup_by_key' on type 'Vec'") and adds a second
error inside the closure that names an internal type variable. That is
kara `B-2026-12-02-212`. The arm keeps the call. Its logic was checked by
a copy made only for that, the call replaced by a loop that keeps the
first of each run of equal gcds, which prints the same output as the
other arms; the differential fails to check for the same reason, and
its results here are from the same kind of copy.

Every arm prints the same 3 lines: LeetCode's two examples; 10^5
numbers, LeetCode's most, all 10^6 with `k = 1` and then random ones
with `k = 5 · 10^4`; then a checksum over 3000 random cases of 1 to 80
numbers, each a base from 1, 2, 3, 6 or 12 times 1 to 3, 20 or 10^5,
with `k` from 1 to `n`. `gcd.py` mirrors the ★ arm and its output is
byte-identical; it agrees with every subarray tried over 2000 small
cases.

```
48 81
100000000000000000 6548967692
3000 random cases: checksum 463071659
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every subarray of at least `k` numbers, its sum times
the gcd of its numbers, and the largest kept. It draws 1500 random cases
of 1 to 14 numbers, each a base from 1, 2, 3, 6 or 12 times 1 to 3, 20 or
1000, with `k` from 1 to `n`, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the numbers reversed: the same answer |
| P3 | every number tripled: the answer times 9 |
| P4 | `k = n`: the whole array's sum times its gcd |
| P5 | the answer is at least the whole array's and at most the sum times the largest number |
| P6 | each arm agrees with at least three of the other four |

With the dedup arm's merge written as a loop, the differential prints
`1500 cases: checksum 572524196, 45000 checks over 5 arms: 0 failures`
under every lane in Verification, and a Python search over the same
cases gives the same checksum. On a failure it prints the first ten and
then the count by property. As committed, it stops at the check above.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. They ran on the differential's copy with the
dedup arm's merge written as a loop, since the committed differential
does not check (B-2026-12-02-212).

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a subarray of exactly k numbers refused | P1 628, P4 1500, P5 340, P6 628 |
| M2 | ★: the end's own run added only when there are none | P1 251, P2 264, P6 251 |
| M3 | sparse: the lift ignores the gcd | P1 1312, P2 1279, P4 1204, P6 1312 |
| M4 | sparse: the next run starts two past | P1 111, P2 42, P4 117, P5 61, P6 111 |
| M5 | left: a merged run keeps the shorter end | P1 1103, P2 299, P4 1267, P5 1066, P6 1103 |
| M6 | left: the sum stops one short of the end | P1 1500, P2 1171, P4 1500, P5 1340, P6 1500 |
| M7 | dedup: the end's own run starts one later | P1 1500, P2 991, P4 1500, P5 1409, P6 1500 |
| M8 | dedup: a subarray of exactly k numbers refused | P1 628, P4 1500, P5 340, P6 628 |
| M9 | solution: a new gcd added only to an empty list | P1 131, P2 98, P6 131 |
| M10 | solution: the prefix sums not carried | P1 1344, P2 1040, P4 1399, P5 1203, P6 1344 |

## Benchmarks

The bench draws 20 arrays of 10^5 numbers, LeetCode's most, each a base
of 1, 2, 6 or 12 by array times 1 to 30000, with `k` from 1 to 1000,
all first, then answers each 4 times by the ★ arm in all five
languages. Every implementation prints `20 arrays of 100000, 4 rounds:
checksum 460377780`.

BENCHTAB

## Verification

The four arms that check print the same output as `gcd.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them
and the bench, and the dedup arm's and the differential's copies with
the merge as a loop print their lines identically under all five.
`karac check` reports nothing on the four or the bench, and `karac fix`
has nothing left to change on any file. Checked at kara `097fbffdf`.

## Writing it

The ★, sparse and left arms checked clean as written. The dedup arm
first chained `[(x, r)]` with `x` straight from `nums.iter()`, a `ref
i64`; the check refused the chain (E_WHERE_CLAUSE_ASSOC_TYPE_EQ_NOT_SATISFIED),
since that literal's tuples hold a `ref i64` where the mapped runs
hold an `i64`, as rustc would. Written `(*x, r)`, only the row above
remains.

LeetCode's Rust template took 33 `karac fix` edits in one run, the
wrapper included: the nested `fn gcd` was hoisted to the top level;
`struct Solution {}` came for the `impl`; `Vec<..>` became `Vec[..]`,
`vec![0i64; n + 1]` became `Vec.filled(n + 1, 0)` and `Vec::new()`
`Vec.new()`; the `usize`s became `i64`, the `as i64` widenings of the
`i32`s and the `as usize` on `k` were dropped; `||` became `or`; `for
&(j, x) in &f` became `for (j, x) in ref f`; `Solution::` took `.` and
`|&x|` lost its `&`. The 10^17 line shows the prefix sums stayed
`i64` without the suffix.
