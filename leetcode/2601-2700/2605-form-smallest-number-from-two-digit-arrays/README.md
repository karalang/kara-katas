# 2605. Form Smallest Number From Two Digit Arrays

Given two arrays of unique digits `nums1` and `nums2`, return the
smallest number that contains at least one digit from each array.

```
nums1 = [4,1,3], nums2 = [5,7]      ->  15
nums1 = [3,5,2,6], nums2 = [3,1,7]  ->  3
```

**Constraints:** `1 <= nums1.length, nums2.length <= 9`;
`1 <= nums1[i], nums2[i] <= 9`; the digits in each array are unique.

## Approaches

| file | mechanism |
|---|---|
| `digits.kara` ★ | each list becomes a mask of its digits. A digit in both lists is a one-digit answer, and the smallest is the lowest bit of the masks' common part; with none in common, the two lists' smallest digits, the smaller written first. O(n + m) |
| `digits_sets.kara` | each list goes into a `SortedSet`; the first digit of the first set that the second holds is the answer, and otherwise the two sets' first digits, the smaller written first. O((n + m) log 9) |
| `digits_naive.kara` | count up from 1, and the first number whose digits include one from each list is the answer; it is never past 99 |
| `digits_rec.kara` | recursion: the smallest of a list is the smaller of its head and the smallest of its tail, and the smallest shared digit is found the same way over the first list, keeping only digits the second holds (10 when there are none). n deep |
| `digits_iter.kara` | iterators: the digits 1 to 9 searched in order with `find` for one in both lists, and otherwise the two `min`s combined in `unwrap_or_else` |
| `digits_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `i32` out, a `[bool; 10]` table of the first list's digits, a scan of the second for the smallest shared one, and `iter().min()` otherwise; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (one shared digit, two lone digits where the smaller goes first,
two lists with no shared digit whose smallest is in the second, and a
shared digit that is the smallest of neither list), then 3000 random
pairs of lists, each digit in a list with chance one in three, in a
random order, and every one of the 511 sets of digits against itself
and its complement, each as a total of the answers and a checksum.
`digits.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that counts up until a number
holds a digit from each list, on all 261121 pairs of non-empty digit
sets, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms as first written, and `karac
fix` finds nothing on them.

The template wrote `Vec<i32>`, `for &x in &nums1`, `&&`, `struct
Solution;`, `|&x|` closures and a `Solution::` call with an `as i64`.
`check` reports 11 errors and `karac fix` carries the arm in one call,
reporting 14 edits: the generic brackets take Kāra's spelling, the
loops become `for x in ref nums1`, `&&` becomes `and`, the `&` leaves
the closure patterns, the struct gets its braces, the `::` path becomes
`.` and the `as i64` widening goes. The `[false; 10]` table, the `x as
usize` indices and `*nums1.iter().min().unwrap()` stand. A second call
finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every digit in both lists, and every number written with a
digit of each list in either order, and the least of them. It checks
400 random pairs of lists of 1 to 9 distinct digits, each digit in with
chance one half, in a random order, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the two lists swapped: the same answer |
| P3 | each list in reverse order: the same answer |
| P4 | the answer's digits put in both lists: its first digit |
| P5 | the second list replaced by the first: the first list's smallest digit |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 pairs, total 1575: checksum 974786487,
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
| M1 | ★: the common part taken as either list | P1 245, P6 245 |
| M4 | ★: a shared digit only taken when it is 1 | P1 269, P4 89, P5 186, P6 269 |
| M6 | ★: the last digit of each list left out of its mask | P1 158, P3 267, P4 77, P5 98, P6 158 |
| M7 | sets: the last shared digit taken | P1 290, P4 20, P5 394, P6 290 |
| M9 | sets: the first list's first digit taken as its smallest | P1 10, P2 16, P3 15, P6 10 |
| M10 | sets: the second list's last digit never put in | P1 89, P2 145, P3 186, P4 32, P5 98, P6 89 |
| M12 | naive: a digit from one list enough | P1 265, P6 265 |
| M15 | naive: only the first digit of each list looked for | P1 374, P3 395, P4 349, P5 312, P6 374 |
| M16 | naive: the number one past the first fit | P1 400, P4 28, P5 400, P6 400 |
| M17 | rec: the first digit taken as the smallest | P1 16, P3 20, P6 16 |
| M18 | rec: the shared digit taken from the first list alone | P1 192, P2 265, P6 192 |
| M19 | rec: the tail of the shared search dropped | P1 187, P2 173, P3 290, P4 10, P5 312, P6 187 |
| M22 | iter: 9 never searched for | P1 8, P5 1, P6 8 |
| M24 | iter: the larger digit written first | P1 20, P4 20, P6 20 |
| M25 | iter: the first list's largest taken | P1 15, P2 20, P6 15 |
| M27 | solution: the first shared digit met taken | P1 179, P2 173, P3 290, P4 10, P5 312, P6 179 |
| M30 | solution: common started at 9 | P1 20, P6 20 |

P1 and P6 kill all seventeen, P4 and P5 nine each, P3 seven and P2 six.

All thirty-one edits ran, and none crashed, looped, survived, or failed
differently under the two backends. Fourteen are not kept, and none
survives. Seven fail with the same counts as a kept edit, because the
same slip fails alike in every arm: the larger digit written first in
the ★, rec and template arms (M2, M20, M29, as M24), and the naive
arm's two-digit number checked on its first digit alone (M13, as M24
too); the shared
digit sought in the first set only (M11, as M18); a digit in either
list counted shared (M23, as M12); and the two digits added (M26, as
M30). Seven fail alike in
three groups that no kept edit matches: a shared digit never taken in
the ★, naive and template arms (M3, M14, M28); one list's digit always
written first in the ★ and sets arms (M5, M8); and the second list's
smallest taken from the first in the rec arm and the template (M21,
M31).

Two edits were replaced before this run for the risk of a loop: the ★
arm's search for the lowest bit starting past 1, which runs past the
mask when 1 is the only digit, and the naive arm's look at the last
digit only, which never ends for two lists with no shared digit.

## Verification

Every arm prints the same output as `digits.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while other sessions' compiler work held some cores: every arm
takes 0.29 to 0.48 s under every lane (compile included where there is
one), and the differential 0.47 to 0.63 s.

## Benchmarks

The bench builds 4096 digit lists once from its own generator, each
digit 1 to 9 in a list with chance one in three, in a random order,
then makes 10000000 passes, each asking for two lists the generator
picks, and folds every answer plus the pass into the checksum. It uses
the ★ arm's masks in all five languages. Every implementation prints
`10000000 passes over 4096 digit lists: checksum 695546864`, under both
a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
