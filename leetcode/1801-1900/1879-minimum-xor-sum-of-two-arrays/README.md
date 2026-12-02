# 1879. Minimum XOR Sum of Two Arrays

You are given two integer arrays `nums1` and `nums2` of length `n`. The
XOR sum of the two integer arrays is `(nums1[0] XOR nums2[0]) +
(nums1[1] XOR nums2[1]) + ... + (nums1[n - 1] XOR nums2[n - 1])`
(0-indexed). Rearrange the elements of `nums2` such that the resulting
XOR sum is minimized. Return the XOR sum after the rearrangement.

```
nums1 = [1,2],   nums2 = [2,3]      ->  2
nums1 = [1,0,3], nums2 = [5,3,4]    ->  8
```

**Constraints:** `n == nums1.length`, `n == nums2.length`, `1 <= n <=
14`, `0 <= nums1[i], nums2[i] <= 10^7`.

The arms are `fn minimum_xor_sum(nums1: Vec[i64], nums2: Vec[i64]) ->
i64`.

## Approaches

| file | mechanism |
|---|---|
| `minimum_xor_sum.kara` ★ | a table over the subsets of `nums2`, each subset paired with as many numbers of `nums1` from the front, filled by pairing the last of those numbers with each member in turn. O(n 2^n) |
| `minimum_xor_sum_push.kara` | the same table filled forwards, each subset handing the next number of `nums1` to every number of `nums2` it leaves free. O(n 2^n) |
| `minimum_xor_sum_memo.kara` | the table as a recursion over the numbers of `nums2` used so far, the answers kept in a `Map` by mask. O(n 2^n) |
| `minimum_xor_sum_hungarian.kara` | the assignment problem on the costs `nums1[i] ^ nums2[j]`, solved by the Hungarian method with potentials, one augmenting path for each number of `nums1`. O(n^3) |
| `minimum_xor_sum_solution.kara` | a Rust solution as LeetCode's Rust users write it (the push table over `usize` masks, skipping unreached ones), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`2 8`); four
edges, one number each, the same numbers shuffled, zeros against the
largest number, and an order whose pairing as given is the worst (`0 0
20000000 7`); the constraints' most, 14 random numbers each up to 32767,
the 14 powers of two against themselves reversed, and against their
doubles (`the most: 71681 0 16385`); and 3000 random cases of 1 to 7
numbers each, from 0 to 63 (`3000 random cases: 8 at zero, checksum
682897674`). `minimum_xor_sum.py` mirrors the ★ arm, and its output is
byte-identical; Python's `itertools.permutations` over every
rearrangement agrees with it on the examples, the edges and 1500 more
random cases. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 16 fixes by `karac fix`'s count, and its diff
is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]` twice;
`vec![i32::MAX; 1 << n]` to `Vec.filled(1 << n, i32.MAX)`; `1usize << n`
to `1 << n`; `i32::MAX` to `i32.MAX`; `mask.count_ones() as usize` to
`mask.count_ones()`; and in the harness, `Vec<i32>` to `Vec[i32]` twice,
`Solution::` to `Solution.` and an `as i64` dropped. The solution takes
`i32`s and gives an `i32`, so its harness narrows the lists. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every rearrangement of `nums2`, built one place at a time
from the numbers not yet placed, and the least XOR sum. It runs 2000
random cases of 1 to 6 numbers each, from 0 to 63, with a mask and an
extra number drawn the same way. Each arm meets six properties on each
case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the two arrays swapped give the same sum |
| P3 | every number of both arrays XORed with one mask leaves every pair's XOR, and the sum |
| P4 | no more than the arrays paired as given, and zero exactly when they hold the same numbers |
| P5 | one number more in both arrays leaves the sum, as XOR keeps the triangle inequality, so no detour through the new pair helps |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 581644466, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each pair scored by AND, not XOR | P1 1985, P3 1812, P4 326, P5 1968, P6 7940 |
| M2 | ★: the empty pairing scored 1, not 0 | P1 2000, P4 637, P6 8000 |
| M3 | push: each subset's entry overwritten by the last way into it, not the least | P1 1346, P4 737, P6 1346 |
| M4 | push: the subset missing only the first number never extended | P1 674, P2 298, P4 329, P5 1468, P6 674 |
| M5 | memo: answers kept under the mask with its first bit dropped, so two subsets share one | P1 1283, P2 1413, P5 1885, P6 1283 |
| M6 | memo: the last number of `nums1` left unpaired, its XOR never added | P1 1966, P2 1425, P4 330, P5 1946, P6 1966 |
| M7 | hungarian: the matching read back as each number with the one at its own place | P1 1363, P5 1901, P6 1363 |
| M8 | hungarian: the columns' potentials never lowered | P1 369, P2 514, P4 31, P5 387, P6 369 |
| M9 | solution: each number of `nums1` scored against the number at its own place, whatever the subset | P1 1363, P5 1901, P6 1363 |
| M10 | solution: the subset holding only the first number never extended | P1 333, P4 208, P5 333, P6 333 |

## Benchmarks

The bench builds 50 pairs of 14 numbers up to 32767 once, and makes 400
calls of the ★ arm, each call's pair drawn from the checksum so far,
each call filling a table of 2^14 entries. Each call is handed the lists
themselves, not copies. It checks clean as first written. Every
implementation prints `400 calls: checksum 48562586`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.47 s against Rust's 0.41 s (0.46 s with overflow checks
on), C's 0.34 s and Go's 0.58 s; Python takes 13.3 s.
