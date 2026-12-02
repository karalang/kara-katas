# 2680. Maximum OR

You are given a 0-indexed integer array `nums` of length `n` and an
integer `k`. In an operation, you can choose an element and multiply it
by 2. Return the maximum possible value of `nums[0] | nums[1] | ... |
nums[n - 1]` that can be obtained after applying the operation on nums
at most `k` times.

```
nums = [12,9], k = 1   ->  30
nums = [8,1,2], k = 2  ->  35
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`;
`1 <= k <= 15`.

## Approaches

| file | mechanism |
|---|---|
| `maximum_or.kara` ★ | all k doublings are best spent on one number, as they move its highest bit higher than any other can reach; with the OR of the numbers before each place and the OR of those after it, every place is tried as that number. O(n) |
| `maximum_or_bits.kara` | how many numbers have each of the 30 bits set is counted once; the OR of every number but one is then the bits counted more than once or not in that number, and the number doubled k times is ORed with it. O(30 n) |
| `maximum_or_naive.kara` | every place tried as the one taking all k doublings, and the OR of the whole array taken afresh for each. O(n^2) |
| `maximum_or_rec.kara` | recursion: a recursion over the places carries the OR of the numbers before i down and brings the OR of those from i on back up, trying place i on the way back. Depth: n |
| `maximum_or_iter.kara` | iterators: the ORs before each place and after it both a `scan`, the second over the array `rev`ersed; the three `zip`ped, each place `map`ped to its candidate, and the `max` kept |
| `maximum_or_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `i32` in, `i64` out, the suffix ORs in `vec![0i64; n + 1]`, the numbers widened with `as i64` and doubled with `<< k`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one number, every number alike, the doublings best spent on the
largest, and the largest numbers doubled the most times), then 2000
random arrays of 1 to 8 numbers from 1 to 64 with k from 1 to 4, and 3
of 2000 numbers up to 10^9 with k = 15, as a total of the answers and a
checksum. The big cases are 2000 numbers, not 10^5, because the naive arm
takes the whole OR again for every place. `maximum_or.py` mirrors the ★
arm and its output is byte-identical. The mirror was checked against
every way of spending at most k doublings, on 3000 random arrays of 1 to
4 numbers with k from 1 to 3, and the two agreed on all of them.

## Check and fix

The iter arm's two `scan`s were written in Kāra's own form, the closure
taking the state by value and returning the new state with the item,
`Some((acc | x, acc))`. `check` flagged none of the five Kāra arms, and
`karac fix` finds nothing on them.

The template wrote `Vec<i32>` twice, `vec![0i64; n + 1]`, `0i64` twice,
three `nums[i] as i64`, `struct Solution;`, and an adapter with a
`|&x|` closure and a `Solution::` call. `check` reports 5 errors and
`karac fix` carries the arm in one call, reporting 13 edits.
`vec![0i64; n + 1]` becomes `Vec.filled(n + 1, 0)` and the `0i64`s a
bare `0`; the `as i64` goes where the number is ORed into a running OR,
as `|` widens it, and stays in `(nums[i] as i64) << k`, where the shift
would otherwise be done in `i32`. The generic brackets, the struct, the
closure's `&` and the `::` path take Kāra's spelling. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every way of spending at most k doublings over the numbers
tried, each number doubled as many times as it is given, and the largest
OR of the results kept. It checks 400 random arrays of 1 to 4 numbers
from 1 to 40 with k from 1 to 3, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the same answer |
| P3 | every number doubled: the answer doubled |
| P4 | the OR of all the numbers added as one more: that OR with itself doubled k times |
| P5 | k raised by 1: a larger answer |
| P6 | each arm agrees with at least three of the other five |

P4 holds as the added number holds every bit any other has: doubled, it
is the best one to double, and left alone it already covers what any
other number would have kept.

The differential prints `400 arrays, total 57015: checksum 829841697,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
every spending of the doublings in Python. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the doublings spent as one | P1 270, P4 270, P5 400, P6 270 |
| M4 | ★: the first place never tried | P1 331, P2 269, P4 169, P5 97, P6 331 |
| M6 | ★: XOR for OR before | P1 42, P2 93, P4 97, P6 42 |
| M7 | bits: only five bits counted | P1 36, P3 114, P4 50, P6 36 |
| M8 | bits: a bit set once never kept | P1 184, P6 184 |
| M11 | bits: each kept bit one place up | P1 296, P4 400, P6 296 |
| M12 | naive: multiplied by k | P1 400, P4 400, P5 9, P6 400 |
| M13 | naive: the last place never tried | P1 192, P2 198, P4 137, P5 109, P6 192 |
| M15 | naive: every number from the place on doubled | P1 235, P2 168, P6 235 |
| M19 | rec: the end bringing back a 1 | P1 173, P3 400, P4 83, P6 173 |
| M20 | rec: only the first place tried | P1 172, P2 272, P4 221, P5 27, P6 172 |
| M21 | rec: doubled k + 1 times | P1 400, P4 400, P6 400 |
| M22 | iter: the ORs after never turned back round | P1 184, P2 211, P6 184 |
| M24 | iter: the smallest candidate kept | P1 298, P4 294, P5 62, P6 298 |
| M26 | iter: XOR for OR after | P1 51, P2 93, P6 51 |
| M27 | solution: the ORs after of halves | P1 127, P2 219, P3 118, P4 52, P6 127 |
| M29 | solution: only the last number kept before | P1 42, P2 96, P4 111, P6 42 |

P1 and P6 kill all seventeen, P4 thirteen, P2 nine, P5 six and P3 three.

All thirty-one edits in the table's run were killed, and none crashed or
failed differently under the two backends. Fourteen are not kept.
Thirteen fail alike in threes and pairs, because the same slip fails
alike in every arm: the doubled number's own bits kept as if another
had them (M2, M9, M23, M28); the numbers before never ORed in (M3, M18,
M25); the numbers after never ORed in (M5, M17); the wrong
number of doublings (M10, M30, as M21); and the doubled number left
out, or the smallest candidate kept, which is the 0 it starts from
(M14, M31).
The fourteenth, the naive arm's numbers summed rather than ORed (M16),
fails in a way of its own but was left over once its arm had its share.

## Verification

Every arm prints the same output as `maximum_or.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.29 to 0.54 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run` and `karac
__mir-llvm-asan`, 3.7 and 0.87 s; the differential takes 0.47 to 0.64
s.

## Benchmarks

The bench builds 200000 numbers from 1 to 2^20 once from its own
generator, then makes 500 passes, each setting 1000 places the
generator picks to new numbers and asking for the answer with k from 1
to 15 in turn, and folds every answer plus the pass into the checksum.
It uses the ★ arm's ORs after each place and running OR before it in all
five languages. Every implementation prints `500 passes over 200000
numbers: checksum 154028220`, under both a `KARAC_AUTO_PAR=0` build and
a default one.

BENCHTAB
