# 2558. Take Gifts From the Richest Pile

You are given an integer array `gifts` denoting the number of gifts in
various piles. Every second, you do the following:

- Choose the pile with the maximum number of gifts.
- If there is more than one pile with the maximum number of gifts,
  choose any.
- Reduce the number of gifts in the pile to the floor of the square
  root of the original number of gifts in the pile.

Return the number of gifts remaining after `k` seconds.

```
gifts = [25,64,9,4,100], k = 4  ->  29    100, 64, 25, 10 cut: [5,8,9,4,3]
gifts = [1,1,1,1],       k = 4  ->  4
```

**Constraints:** `1 <= gifts.length <= 10^3`; `1 <= gifts[i] <= 10^9`;
`1 <= k <= 10^3`.

## Approaches

| file | mechanism |
|---|---|
| `gifts.kara` ★ | the piles in a largest-first `PriorityQueue`: each second pops the richest and pushes back its `isqrt`, and the answer is the sum of the queue. O(n + k log n) |
| `gifts_scan.kara` | the statement as written: each second scans every pile for the richest and cuts it. O(k n) |
| `gifts_sorted.kara` | a sorted vector: the richest is the last, popped, and its root inserted where `partition_point` says. A pile of 1 stays 1, so once the last is 1 the walk stops. O(n log n + k n) |
| `gifts_rec.kara` | recursion: the richest of the piles from `i` on found by recursion, and the seconds spent one per call. As deep as `k` |
| `gifts_iter.kara` | iterators: the `k` seconds a `fold`, each finding the richest with `enumerate` and `max_by_key` and rebuilding the piles with `map` |
| `gifts_solution.kara` | LeetCode's Rust template: a `BinaryHeap` of `i32` collected from the piles, the root through `f64`, and the sum in `i64`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random cases of 1 to 10 piles to 100 with a `k` to 12,
and 20 cases of 1 to 1000 piles to 10^9 with a `k` to 1000, as a total
and a checksum. `gifts.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every order of cutting
tied piles, on 4000 random cases of 1 to 5 piles to 30 with a `k` to 6:
every order gave one answer, and it was the mirror's.

## Check and fix

`check` reported nothing on the five Kāra arms as first written.

The template wrote `use std::collections::BinaryHeap;`, `struct
Solution;`, `Vec<i32>`, `BinaryHeap<i32>` and a `Solution::` call.
`check` reports those 5 errors and `karac fix` carries the arm in one
call, reporting 10 edits. The `BinaryHeap<i32>` collected from an
iterator becomes `PriorityQueue.max_first_from(..collect())`: Rust's
heap pops the largest first and Kāra's `PriorityQueue.new()` the
smallest, so the fix keeps the direction. The `gifts` parameter becomes
`own` (its `into_iter()` consumes it). A second call finds nothing.

The differential's harness first wrote `let richest =
after(gifts, k).iter().max().unwrap();`, a reference into a temporary
vector; `check` refuses it, as Rust does, and `karac fix` binds the
temporary first (`richest_src`).

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: `k` seconds, each finding the first pile no other pile
exceeds and cutting it to the largest `r` with `r * r` at most the
pile, counted up from 1. It checks 400 random cases of 1 to 8 piles to
200 and a `k` from 1 to 10; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the piles reversed: the same answer |
| P3 | `k + 1`: the answer less the richest pile after `k` seconds, plus its root |
| P4 | a pile of 1 added: one more |
| P5 | the literal piles after `k / 2` seconds, asked for the other `k - k / 2`: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, total 37962: checksum 286257193,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against a
Python reading of the statement. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: smallest first | P1 351, P3 312, P4 388, P5 312, P6 351 |
| M2 | ★: the pile halved, not rooted | P1 397, P3 378, P4 14, P5 336, P6 397 |
| M4 | ★: the root rounded up | P1 398, P3 139, P5 264, P6 398 |
| M8 | scan: the last pile never scanned | P1 278, P2 315, P3 242, P4 278, P5 175, P6 278 |
| M9 | scan: the root one past | P1 108, P3 79, P5 24, P6 108 |
| M10 | scan: the sum without the first pile | P1 400, P2 260, P3 82, P6 400 |
| M11 | sorted: the root at the front | P1 30, P3 34, P4 204, P5 30, P6 30 |
| M12 | sorted: the piles not sorted | P1 152, P2 178, P3 144, P4 397, P5 188, P6 152 |
| M13 | sorted: a pile of 1 lost at the stop | P1 67, P3 12, P6 67 |
| M18 | rec: the root of the next pile | P1 308, P2 246, P3 294, P4 181, P5 242, P6 308 |
| M19 | rec: the search from the second pile | P1 268, P2 315, P3 243, P4 49, P5 169, P6 268 |
| M20 | rec: the cut doubled | P1 321, P3 320, P5 220, P6 321 |
| M22 | iter: every pile from the richest on cut | P1 298, P2 128, P3 309, P5 160, P6 298 |
| M23 | iter: the key the index | P1 240, P2 252, P3 245, P4 263, P5 78, P6 240 |
| M25 | iter: the cut one too far | P1 253, P3 153, P5 212, P6 253 |
| M28 | solution: k read as k / 2 | P1 373, P3 345, P5 294, P6 373 |
| M29 | solution: the piles capped at 100 | P1 197, P3 116, P5 162, P6 197 |

P1, P3 and P6 kill all seventeen, P5 fifteen, P4 eight and P2 seven.

Two of the thirty-one first edits were replaced. The rec arm's two
seconds a call recursed past zero and overflowed the stack, and the ★
arm's sum written `sum::[i64]()` did not compile: Kāra has no
call-site type arguments, and the parser refuses the turbofish. They
became M18 and M31.

Fourteen are not kept, and none survives. Eight fail exactly as
another edit: the poorest pile cut, in the scan, rec and iter arms and
the template's min-heap (M7, M17, M21, M27, as M1); the rec arm's last
pile never chosen (M16, as M8); the scan arm's first pile never chosen
(M6, as M19); and one second fewer in the ★ and iter arms (M3, M24,
alike). The other six (M5, M14, M15, M26, M30, M31) fail in ways of
their own and are left out only because each arm keeps three and the
template two.

## Verification

Every arm prints the same output as `gifts.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.5 to 1.0 s, but the rec arm 9 s and the iter
arm 26 s: on the 20 large cases they make 2 * 10^7 calls or closure
calls, where the scan arm's loop does the same comparisons in 1.0 s.
The differential takes 1.1 s. Under `karac __mir-llvm-asan` the arms
take 0.4 to 0.8 s, and the iter arm, which allocates a vector a second,
4.6 s.

## Benchmarks

The bench builds 200 cases of 1000 piles to 10^9 once from its own
generator, then makes 5 passes. Each pass asks every case, starting at
an offset the checksum so far picks, with a `k` the pass sets (1000,
then 500 more each pass), and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages: Kāra's
`PriorityQueue`, Rust's `BinaryHeap`, Go's `container/heap`, Python's
`heapq` over negated piles, and in C a hand-written max-heap whose root
is cut and sifted down in place (a pop and a push fused). Every
implementation prints `5 passes over 200 cases of 1000 piles: checksum
669870510`.

BENCHTAB
