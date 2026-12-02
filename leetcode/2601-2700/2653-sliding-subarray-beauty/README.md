# 2653. Sliding Subarray Beauty

Given an integer array `nums` of `n` integers, find the beauty of each
subarray of size `k`. The beauty of a subarray is the `x`th smallest
integer in it if that is negative, or 0 if there are fewer than `x`
negative integers. Return an array of `n - k + 1` integers, the
beauties of the subarrays in order from the first index.

```
nums = [1,-1,-3,-2,3],      k = 3, x = 2  ->  [-1,-2,-2]
nums = [-1,-2,-3,-4,-5],    k = 2, x = 2  ->  [-1,-2,-3,-4]
nums = [-3,1,2,-3,0,-3],    k = 2, x = 1  ->  [-3,0,-3,-3,-3]
```

**Constraints:** `1 <= n <= 10^5`; `1 <= k <= n`; `1 <= x <= k`;
`-50 <= nums[i] <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `beauty.kara` ★ | a count of each value from -50 to -1 is kept for the window as it slides, and the beauty is found by walking the counts up from -50 until x negatives have been passed, or 0 when there are fewer. O(50 n) |
| `beauty_sort.kara` | each window copied and sorted, and its x-th smallest is the beauty when negative, and 0 otherwise. O(n k log k) |
| `beauty_naive.kara` | the statement read literally: in each window, a negative number is the x-th smallest when fewer than x numbers are below it and at least x are at or below it; if none is, the beauty is 0. O(n k^2) |
| `beauty_rec.kara` | recursion: the windows are a recursion that carries the counts forward, one number in and one out per call, and the beauty a recursion up the counts with the negatives still to pass. Depth: n, and 50 |
| `beauty_iter.kara` | iterators: `windows` gives each window, `filter` keeps its negatives, which are sorted, and `get` takes the x-th, or 0 by `unwrap_or` |
| `beauty_solution.kara` | LeetCode's Rust template: `Vec<i32>` and two `i32`s in, `Vec<i32>` out, a `[0i32; 101]` count indexed by `(v + 50) as usize`, `vec![0; n - k + 1]` and `k as usize`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more (windows of one, no negatives at all, x as large as the window, and
the two ends of the range), then 2000 random arrays of 1 to 10 numbers
from -50 to 50, with k from 1 to n and x from 1 to k, and 3 of 1000
numbers with k up to 100, as a total of the beauties and a checksum.
`beauty.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that sorts every window, on
5000 random arrays of 1 to 12 numbers, and the two agreed on all of
them.

## Check and fix

`check` flagged none of the ★, sort, naive and rec arms, and `karac fix`
finds nothing on them. The iter arm first wrote `nums.windows(k).map(..)`;
`check` reports it (E0236: `windows` returns a `Vec`, and the adaptors
need an iterator) and `karac fix` adds `.into_iter()` in one call.

The template wrote `Vec<i32>` three times, `k as usize`, `vec![0; n - k + 1]`, `(nums[i] + 50) as usize` twice,
`|&a|` and `|&b|` closures, `struct Solution;` and a `Solution::` call.
`check` reports 7 errors and `karac fix` carries the arm in one call,
reporting 14 edits: the generic brackets take Kāra's spelling, the `&`s
leave the closures, the struct gets its braces and the `::` path
becomes `.`; on its second round `k as usize` becomes `k as i64`, the
`vec!` becomes `Vec.filled`, and the two `as usize` index casts go. The
`[0i32; 101]` count stands, as a fixed array. A second call finds
nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each window's negatives listed, the smallest taken away x - 1
times, and the smallest left is the beauty, or 0 when fewer than x were
listed. It checks 400 random arrays of 1 to 8 numbers from -50 to 50
with k from 1 to n and x from 1 to k, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the numbers in reverse order: the answer reversed |
| P3 | every positive number made 0: the same answer |
| P4 | every number halved away from zero if negative and toward it if not, which keeps order and sign: the answer halved the same way |
| P5 | one more number added at the end: the same answer, with one more |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total -12826: checksum 953998870,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against
Python. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the x-th passed by one | P1 245, P6 245 |
| M2 | ★: the leaving number kept a step too long | P1 85, P2 147, P6 85 |
| M6 | ★: the leaving number never taken off | P1 126, P2 173, P6 126 |
| M7 | sort: a positive beauty kept | P1 258, P3 258, P6 258 |
| M8 | sort: the x-th largest | P1 224, P6 224 |
| M9 | sort: the window never sorted | P1 195, P2 224, P6 195 |
| M12 | naive: x past the ties | P1 245, P4 1, P6 245 |
| M14 | naive: the last number never compared | P1 203, P2 107, P6 203 |
| M15 | naive: the window's first number answered | P1 129, P2 155, P3 76, P6 129 |
| M18 | rec: no beauty answered -50 | P1 263, P4 263, P6 263 |
| M19 | rec: the smallest negative always | P1 351, P4 214, P6 351 |
| M20 | rec: the first window never answered | P1 400, P2 153, P6 400 |
| M23 | iter: the negatives never sorted | P1 105, P2 130, P6 105 |
| M24 | iter: -1 not counted | P1 4, P4 7, P6 4 |
| M26 | iter: the negatives sorted largest first | P1 130, P6 130 |
| M29 | solution: the leaving number taken off twice | P1 71, P2 105, P4 4, P6 71 |
| M30 | solution: -50 skipped | P1 13, P4 13, P6 13 |

P1 and P6 kill all seventeen, P2 eight, P4 six and P3 two. P5 kills
none: no edit here makes an arm's answer for a window depend on what
follows it.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Five fail in ways of their own but would give their arm one too many: the sort arm's window x long (M10) and larger of it and 0 (M11),
the naive arm's first number never a candidate (M16), the rec arm's
passed counts never taken off (M21), and the template's first window
never answered (M31). Nine fail with the same counts as another edit,
because the same slip fails alike in every arm: the x-th passed by one,
or ties counted below in the naive arm, so that no number qualifies
(M13, M17, M22, M27, as M1); -1 never found or not counted (M4, as M24);
and the beauty one too high (M3, M28) and no beauty answered -1 (M5,
M25), each pair failing alike and both left out.

## Verification

Every arm prints the same output as `beauty.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.27 to 1.06 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run`, 9.8 s; the differential
takes 0.49 to 0.88 s.

## Benchmarks

The bench builds 100000 numbers from -50 to 50 once from its own
generator, then makes 200 passes, each changing 100 numbers the
generator picks, drawing an x up to 500, and asking every window of 1000
its beauty; the total, never positive, is taken off the checksum and the
pass added. It uses the ★ arm's counts in all five languages. Every
implementation prints `200 passes over 100000 numbers: checksum
502774293`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
