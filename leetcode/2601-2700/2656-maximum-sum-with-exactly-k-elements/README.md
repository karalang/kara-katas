# 2656. Maximum Sum With Exactly K Elements

You are given a 0-indexed integer array `nums` and an integer `k`. Perform
the following operation exactly `k` times to maximize your score: select
an element `m` from `nums`, remove it, add a new element `m + 1` to the
array, and increase your score by `m`. Return the maximum score you can
achieve.

```
nums = [1,2,3,4,5], k = 3  ->  18
nums = [5,5,5], k = 2      ->  11
```

**Constraints:** `1 <= nums.length <= 100`; `1 <= nums[i] <= 100`;
`1 <= k <= 100`.

## Approaches

| file | mechanism |
|---|---|
| `score.kara` ★ | the largest number m is always the one to take, and taking it leaves m + 1, the largest again, so the score is m + (m + 1) + ... + (m + k - 1), in closed form k m + k (k - 1) / 2. O(n) |
| `score_heap.kara` | a max-first `PriorityQueue`: k times the largest is popped, added to the score, and pushed back one larger. O(n + k log n) |
| `score_naive.kara` | the operation done as the statement says, k times: the array scanned for a largest number, which is added to the score and removed, and one more than it appended. O(n k) |
| `score_rec.kara` | recursion: the largest number is a recursion over the places, and the score a recursion over the steps left, each taking the largest and passing on one more than it. Depth: n, and k |
| `score_iter.kara` | iterators: `max` takes the largest number, and the range from it, `k` numbers long, is `sum`med |
| `score_solution.kara` | LeetCode's Rust template: `Vec<i32>` and `i32` in, `i32` out, `*nums.iter().max().unwrap()` and `(m..m + k).sum()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four more
(one number taken once, the largest number first, every number the same,
and the two ends of the range), then 2000 random arrays of 1 to 10
numbers from 1 to 100 with k from 1 to 100 and 3 of 100 numbers, as a
total of the answers and a checksum. `score.py` mirrors the ★ arm and its
output is byte-identical. The mirror was checked against a brute force
that tries every sequence of k choices, on 3000 random arrays of 1 to 4
numbers from 1 to 20 with k from 1 to 5, and the two agreed on all of
them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds nothing
on them.

The template wrote `Vec<i32>` twice, `struct Solution;`, a `|&a|`
closure and a `Solution::` call. `check` reports 5 errors and `karac fix`
carries the arm in one call, reporting 8 edits: the generic brackets take
Kāra's spelling, the struct gets its braces, the `&` leaves the closure,
the `::` path becomes `.`, and the adapter's `as i64` goes, as the `i32`
result widens. `*nums.iter().max().unwrap()` and `(m..m + k).sum()` over
`i32` stand as Rust wrote them. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every sequence of k choices tried, each choice taking one
number into the score and putting back one more than it, and the best
score kept. It checks 400 random arrays of 1 to 4 numbers from 1 to 20
with k from 1 to 4, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array reversed: the same answer |
| P3 | every number raised by 10: the answer raised by 10 k |
| P4 | a second copy of the array after it: the same answer |
| P5 | k one larger: the answer raised by the largest number plus k |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, total 14585: checksum 677622933,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
brute force in Python. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the smallest number kept | P1 301, P5 301, P6 301 |
| M2 | ★: the growth left out | P1 287, P5 400, P6 287 |
| M5 | ★: the last number never looked at | P1 111, P2 207, P4 111, P5 111, P6 111 |
| M7 | heap: no more steps than numbers | P1 133, P3 133, P4 133, P5 237, P6 133 |
| M8 | heap: the number put back one smaller | P1 287, P4 282, P5 400, P6 287 |
| M11 | heap: each number counted one larger | P1 400, P5 400, P6 400 |
| M12 | naive: the smallest taken | P1 301, P4 280, P5 301, P6 301 |
| M13 | naive: the last number never a candidate | P1 252, P2 110, P4 303, P5 301, P6 252 |
| M15 | naive: the first number taken | P1 271, P2 206, P4 133, P5 301, P6 271 |
| M17 | rec: the last number never compared | P1 210, P2 207, P3 99, P4 210, P5 210, P6 210 |
| M20 | rec: one step fewer | P1 400, P3 400, P5 400, P6 400 |
| M21 | rec: the first number taken | P1 197, P2 294, P5 197, P6 197 |
| M22 | iter: only the first two numbers looked at | P1 83, P2 172, P5 83, P6 83 |
| M23 | iter: only the even numbers of the range summed | P1 344, P3 344, P5 197, P6 344 |
| M24 | iter: the largest itself left out | P1 400, P3 400, P6 400 |
| M29 | solution: the range started one lower | P1 393, P3 400, P6 393 |
| M30 | solution: k taken as 1 | P1 287, P3 287, P5 400, P6 287 |

P1 and P6 kill all seventeen, P5 fifteen, P3 and P4 seven each, and P2
six.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
each failing with the same counts as a kept edit, because the same slip
fails alike in every arm: the smallest kept, in the rec and template arms
(M31, as M1); the growth not halved, the number put back or passed on
unchanged, or each step taken as the last (M4, M14, M19, M26, as M2);
the growth counted from 1 (M3, as M11); one step fewer or one more (M6,
M10, M16, M28, as M20); the heap taking the smallest first (M9, as M12);
the search stopped one place early in the rec arm (M18, as M5); and the
first number taken in the iter and template arms (M25, M27, as M21).

Five edits were replaced before the merged run. The heap's smallest-first
edit was first written `PriorityQueue.min_first()`, which `check` refuses
(E0236: Kāra's smallest-first queue is `PriorityQueue.new()`), so it was
rewritten. Four more failed like an edit already kept elsewhere and left
their arm short of three distinct failures: the heap's number put back
unchanged, the rec arm's smaller kept, and the iter arm's smallest taken
and range closed. Their places went to M7, M18, M22 and M23.

## Verification

Every arm prints the same output as `score.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.23 to 0.47 s under every lane (compile included where there is one),
except the heap arm under `karac __mir-run`, 1.2 s; the differential
takes 0.44 to 0.57 s.

## Benchmarks

The bench builds 200000 numbers up to 10^9 once from its own generator,
then makes 2000 passes, each giving 100 places the generator picks a new
number, drawing a k up to 1000 and asking for the answer, and folds every
answer plus the pass into the checksum. It uses the ★ arm's scan and
closed form in all five languages. Every implementation prints `2000
passes over 200000 numbers: checksum 778417492`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
