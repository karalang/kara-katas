# 3164. Find the Number of Good Pairs II

You are given two integer arrays `nums1` and `nums2` of lengths `n` and
`m` respectively, and a positive integer `k`. A pair `(i, j)` is called
good if `nums1[i]` is divisible by `nums2[j] * k`. Return the total
number of good pairs.

```
nums1 = [1, 3, 4],     nums2 = [1, 3, 4], k = 1  ->  5
nums1 = [1, 2, 4, 12], nums2 = [2, 4],    k = 3  ->  2
```

**Constraints:** `1 <= n, m <= 10^5`, `1 <= nums1[i], nums2[j] <=
10^6`, `1 <= k <= 10^3`.

## Approaches

A value `a` of `nums1` pairs only when `k` divides it, and then with
every `b` that divides `a / k`; so only the quotients matter, and they
are at most `10^6 / k`. Trying every pair, as 3162 can, is `10^10` here;
the arms go from each `b` to its multiples or from each quotient to its
divisors instead.

| file | mechanism |
|---|---|
| `pairs.kara` ★ | the quotients tallied in a `Vec` up to the largest, `nums2` tallied likewise, and each `b` present stepping through its multiples, adding their tallies once per copy. O(n + m + top log top) |
| `pairs_sieve.kara` | the quotients gathered by `filter` and `map`, tallied, and one harmonic sieve counting for every `d` how many quotients it divides; each `b` then reads its count, summed by an iterator chain. O(n + m + top log top) |
| `pairs_spf.kara` | the smallest prime factor of every number up to the largest quotient sieved, each quotient factored by it, its divisors built from the prime powers, and each one's tally in `nums2` added. O(top log log top + m + n d), d divisors |
| `pairs_counted.kara` | both sides tallied in `Map`s by one closure, and each distinct `b` stepping through its multiples up to the largest quotient, looking each one up; the sum does not depend on walk order. O(n + m + top log top) |
| `pairs_solution.kara` | a Rust solution as LeetCode's Rust users write it: two `HashMap`s filled through `entry(..).or_insert(0)`, an early return when no quotient exists, and each `x` of `nums2` stepping through its multiples up to the largest key; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and two more
(10^5 values of 10^6 against 10^5 ones with `k = 1`, the largest count,
10^10; 1000 values of 1000 against 1 and 1000 with `k = 1000`); then
three cases of 10^5 values on each side, the constraints' most (`nums1`
of 1 to 10^6 against `nums2` of 1 to 1000 with `k = 1`; both of 1 to
10^6 with `k = 1`; multiples of 7 up to 10^6 against 1 to 100 with `k =
7`); then 3000 random cases of 1 to 20 values of 1 to 60 on each side
with `k` of 1 to 5, folded into a checksum. `pairs.py` mirrors the ★
arm, and its output is byte-identical.

```
[5, 2, 10000000000, 1000]
[77402995, 207346, 522033692]
3000 random cases: 9087 good pairs, checksum 38641540
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a pair `(i, j)` is good when `nums1[i]` is `nums2[j] k`
times some whole number, searched from 1 up to `nums1[i]`, and every
pair is tried. It draws 2000 random cases of 1 to 8 values of 1 to 30
on each side with `k` of 1 to 4, all before any arm answers.

| | property |
|---|---|
| P1 | the count is the literal reading's |
| P2 | both arrays reversed: the same count |
| P3 | `nums1` and `k` tripled: the same count |
| P4 | `nums2` times `k` and `k` made 1: the same count |
| P5 | `nums2` written twice: twice the count |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, 2175 good pairs: checksum
909509562, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cases, the same search for a
whole multiplier, gives the same sum and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a value that k does not divide tallied by its rounded quotient | P1 661, P4 661, P6 661 |
| M2 | ★: each b's own value skipped, its multiples from 2 b | P1 479, P6 479 |
| M3 | sieve: multiples of d stepped by d + 1 | P1 587, P4 350, P6 587 |
| M4 | sieve: a b equal to the largest quotient left out | P1 256, P4 86, P6 256 |
| M5 | spf: one power of each prime taken per pass | P1 238, P4 193, P6 238 |
| M6 | spf: each prime's powers never added on their own | P1 707, P4 153, P6 707 |
| M7 | counted: the largest quotient never reached | P1 658, P4 182, P6 658 |
| M8 | counted: every tally capped at 1 | P1 192, P5 829, P6 192 |
| M9 | solution: multiples of x stepped by 2 x | P1 422, P6 422 |
| M10 | solution: the copies of x not counted | P1 97, P5 829, P6 97 |

## Benchmarks

The bench runs the ★ arm on 10 cases of 100000 values on each side, the
constraints' most: `nums1` of 1 to 10^6 against `nums2` of 1 to 10^6,
10^5, 10^4, 1000 and 100 by turns, with `k` of 1 and 2 by turns, all
drawn before any is answered, in all five languages. Every
implementation prints `10 cases of 100000 and 100000 values: 903644816
good pairs, checksum 801273266`.

BENCHTAB

## Verification

All five arms print the same output as `pairs.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The counted arm first passed `nums2.clone()` to the tallying closure,
whose parameter only borrows; `karac check` warned (`redundant_clone`)
and one `karac fix` run made it `tally(nums2)`. Every other arm and the
differential checked clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 32 fixes; a second run found nothing left. The `use
std::collections::HashMap;` line became `struct Solution {}`; each
`Vec<i32>` became `Vec[i32]` and each `HashMap<i32, i64>` became
`Map[i32, i64]`, with `HashMap::new()` as `Map.new()`; `for &x in
&nums1` and `&nums2` became `for x in ref nums1` and `ref nums2`; the
patterns `(&x, &v)` and `|&x|` lost their `&`; `if let Some(&c) =
cnt1.get(&y)` became `if let Some(c) = cnt1.get(y).cloned()`; and in
the glue `Solution::` became `Solution.`. The
`*cnt1.entry(x / k).or_insert(0) += 1` updates, the `*` on
`cnt1.keys().max().unwrap()`, and the `as i32` casts were kept as
written.
