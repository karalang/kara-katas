# 2607. Make K-Subarray Sums Equal

You are given a 0-indexed integer array `arr` and an integer `k`. The
array `arr` is circular: the first element follows the last, and the
last precedes the first. You may perform the following operation any
number of times: pick any element of `arr` and increase or decrease it
by 1. Return the minimum number of operations such that the sum of each
subarray of length `k` is equal.

```
arr = [1,4,1,3], k = 2  ->  1
arr = [2,5,5,7], k = 3  ->  5
```

**Constraints:** `1 <= k <= arr.length <= 10^5`; `1 <= arr[i] <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `ksum.kara` ★ | two neighbouring windows of length k share all but their ends, so their sums are equal exactly when `arr[i] == arr[i + k]` round the circle. Stepping by k round a circle of n visits the places that agree mod gcd(n, k), so each of those groups must become one number, and the cheapest is the group's median. O(n log n) |
| `ksum_cycles.kara` | the cycles walked: from each place not yet seen, step by k round the circle until back where it began, and the places met must become one number, the median of theirs. No gcd needed. O(n log n) |
| `ksum_naive.kara` | the groups as in the ★ arm, with the gcd found by trying every divisor, but with no median: every number of a group is tried as the one the group becomes, and the cheapest kept. O(n^2 / gcd) |
| `ksum_rec.kara` | recursion: Euclid's gcd by recursion, and the groups' costs summed by a recursion over the group starts, each group gathered with `step_by`, sorted and moved to its median. gcd deep |
| `ksum_iter.kara` | iterators: the gcd by `find` over the divisors from k down, each group gathered with `step_by`, sorted, and its distances to the median summed, all of them summed |
| `ksum_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `i32` in, `i64` out, a nested `fn gcd` over `usize`, groups as `Vec<Vec<i64>>` by `i % g`, `sort_unstable` and `as i64` casts; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one number, two groups of three, every number in one group, and k
the whole length), then 2000 random arrays of 1 to 10 numbers up to 20
and 3 of 2000 numbers up to 10^9, each with a random k from 1 to its
length, as a total of the answers and a checksum. `ksum.py` mirrors the
★ arm and its output is byte-identical. The mirror was checked against
a brute force that joins every place with the one k further round in a
union-find (no gcd), tries every value from the least to the most
number for each group, and checks that every window of the result has
the same sum, on 4000 random arrays of 1 to 9 numbers up to 15 and five
of the fixed cases, and the two agreed on all of them.

## Check and fix

The ★ arm's gcd was first written with Rust's `let (mut a, mut b) =
(a, b);`. `check` reports it twice (E0001: `mut a` inside a pattern is
Rust syntax) and `karac fix` writes `let mut (a, b) = (a, b);`, `mut`
before the whole pattern, in one call. `check` flagged none of the
other four Kāra arms, and `karac fix` finds nothing on them.

The template wrote a nested `fn gcd(a: usize, b: usize) -> usize`,
`Vec<i32>` and `Vec<Vec<i64>>`, `vec![Vec::new(); g]`, `for (i, &x) in`,
`for &x in`, `sort_unstable`, `struct Solution;`, a `|&x|` closure and a
`Solution::` call. `check` reports 9 errors and `karac fix` carries the
arm in one call, reporting 21 edits. The nested `fn` moves to the top
level, as Kāra has no nested items, and its `usize`s become `i64`, so
`gcd(n, k as usize)` becomes `gcd(n, k)`; the generic brackets take
Kāra's spelling; the `vec!` becomes `Vec.filled(g, Vec.new())`; the `&`
leaves the patterns; `sort_unstable` becomes `sort`; the `x as i64`
widening goes; the struct gets its braces and the `::` path becomes
`.`. The `groups.iter_mut()` loop and the adapter's `as i32` stand. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every array the numbers could be moved to, each place between
the least and the most number, kept when every circular window of k has
the same sum, and the fewest steps of 1 to reach one of them. It checks
400 random arrays of 1 to 5 numbers from 1 to 5 with k from 1 to the
length, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array turned round by one place: the same answer |
| P3 | every number x written 6 - x: the same answer |
| P4 | every number doubled: twice the answer |
| P5 | k replaced by n - k (when k < n): the same answer |
| P6 | each arm agrees with at least three of the other five |

P3 was first "every number 7 larger: the same answer", which killed
none of the thirty-one edits below: every arm measures distances to a
group's own numbers, which a shift moves alike. It was replaced by the
mirror above, which turns a median taken from the wrong side into a
different answer.

The differential prints `400 arrays, total 702: checksum 658273327,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python mirror. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M3 | ★: the median one place low | P1 114, P3 107, P6 114 |
| M5 | ★: the cost added only for numbers above the median | P1 177, P3 117, P6 177 |
| M6 | ★: the last group left out | P1 191, P2 12, P6 191 |
| M8 | cycles: the cycle's first number its median | P1 125, P3 116, P6 125 |
| M9 | cycles: the cost of the largest cycle only | P1 11, P6 11 |
| M11 | cycles: each cycle stepped by k + 1 | P1 177, P5 113, P6 177 |
| M12 | naive: the largest divisor of n alone | P1 195, P6 195 |
| M13 | naive: the costliest target kept | P1 146, P6 146 |
| M14 | naive: only the first target tried | P1 80, P2 109, P6 80 |
| M17 | rec: the gcd taken with k - 1 | P1 196, P5 113, P6 196 |
| M19 | rec: each group stepped by g + 1 | P1 164, P2 128, P6 164 |
| M21 | rec: the cost squared | P1 145, P3 17, P4 195, P6 145 |
| M23 | iter: the group starting one past its start | P1 139, P2 119, P6 139 |
| M24 | iter: the mean taken for the median | P1 61, P3 95, P4 48, P6 61 |
| M26 | iter: the costs multiplied, not summed | P1 14, P4 11, P6 14 |
| M28 | solution: the median from the top | P1 117, P3 116, P6 117 |
| M30 | solution: the groups left unsorted | P1 69, P2 110, P6 69 |

P1 and P6 kill all seventeen, P3 six, P2 five, P4 three and P5 two.

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept. Nine fail
with the same counts as a kept edit, because the same slip fails alike
in every arm: the groups left unsorted in the ★ and iter arms (M4, M25,
as M30); the median from the top in the cycles arm (M10, as M28); the
largest divisor of n taken, the gcd of n and n, or every distance
counted twice (M15, M29, M31, as M12, since each gives an answer twice
too large or one group of all); a group's last start left out in the
rec arm (M18, as M6); the median from the low end in the rec arm (M20,
as M8); and the gcd taken with k + 1 in the template (M27, as M11). Five
fail alike in two groups that no kept edit matches: the gcd taken as k
or the largest divisor of k (M1, M16), and every place put in one group
(M2, M7, M22).

Two edits were replaced before this run for the risk of a recursion
that never ends or a template edit that mixes `i32` and `i64`: the rec
arm's gcd with its step's arguments swapped, and the template's groups
taken by `i % k`. Their places went to M17 and M27.

## Verification

Every arm prints the same output as `ksum.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.26 to 0.48 s under every lane (compile included where there is one),
except the naive arm, which tries every target in groups of up to 2000
and takes 7.1 s under `karac __mir-run` and 0.8 s under `karac
__mir-llvm-asan`; the differential takes 0.5 to 0.8 s, and 1.4 s under
`karac __mir-run`.

## Benchmarks

The bench builds 100000 numbers up to 10^9 once from its own generator,
then makes 200 passes, each setting 10 numbers the generator picks to
new ones and asking with a new k from 1 to 100000, and folds every
answer (mod 10^9 + 7) plus the pass into the checksum. It uses the ★
arm's gcd groups and medians in all five languages: `sort` in Kāra and
Rust, `qsort` in C, `sort.Slice` in Go and `sorted` in Python. Every
implementation prints `200 passes over 100000 numbers: checksum
52586777`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
