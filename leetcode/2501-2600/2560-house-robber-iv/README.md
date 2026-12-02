# 2560. House Robber IV

There are several consecutive houses along a street, each of which has
some money inside. There is also a robber, who wants to steal money
from the homes, but he refuses to steal from adjacent homes.

The **capability** of the robber is the maximum amount of money he
steals from one house of all the houses he robbed.

You are given an integer array `nums` representing how much money is
stashed in each house. More formally, the `i`th house from the left has
`nums[i]` dollars.

You are also given an integer `k`, representing the **minimum** number
of houses the robber will steal from. It is always possible to steal at
least `k` houses.

Return the **minimum** capability of the robber out of all the possible
ways to steal at least `k` houses.

```
nums = [2,3,5,9],   k = 2  ->  5    houses 0 and 2
nums = [2,7,9,3,1], k = 2  ->  2    houses 0 and 4
```

**Constraints:** `1 <= nums.length <= 10^5`; `1 <= nums[i] <= 10^9`;
`1 <= k <= (nums.length + 1) / 2`.

## Approaches

| file | mechanism |
|---|---|
| `robber.kara` ★ | a binary search on the capability between the least and the most money: with a cap `c`, robbing each allowed house as early as possible (then skipping the next) robs the most houses, so `c` works when that count reaches `k`. O(n log(max)) |
| `robber_sorted.kara` | the same search over the amounts themselves, sorted and deduplicated, since the answer is one of them; each test a dynamic program over the houses. O(n log n) |
| `robber_naive.kara` | the statement as written: every amount tried as the capability, smallest first, each tested by walking the houses. O(n^2) |
| `robber_rec.kara` | recursion with a memo: the least capability to rob `k` more from house `i` on is the lesser of skipping it and robbing it (its amount against the least for `k - 1` from `i + 2`). O(n k) |
| `robber_iter.kara` | iterators: `partition_point` over the sorted distinct amounts, each test a `fold` that carries whether the last house was robbed |
| `robber_solution.kara` | LeetCode's Rust template: the binary search on `i32`s from `*nums.iter().min().unwrap()`, `let (mut lo, mut hi)`, and a `usize` index; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random cases of 1 to 10 houses to 20, and 20 of 1 to
300 houses to 10^9, each with a `k` from 1 to `(n + 1) / 2`, as a total
and a checksum. `robber.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against every set of
non-adjacent houses, on every street of 1 to 7 houses with amounts 1
to 3 and every `k` (11892 cases) and 3000 random streets of up to 12
houses to 50, and the two agreed on all of them.

## Check and fix

`check` reported nothing on four of the Kāra arms as first written.
The sorted arm wrote Rust's `let (mut lo, mut hi) = ..`, which `check`
refuses (in Kāra `mut` goes before the whole pattern) and `karac fix`
rewrites to `let mut (lo, hi) = ..`.

The template wrote `struct Solution;`, `Vec<i32>`, the same `let (mut
lo, mut hi)`, `let mut i: usize` and a `Solution::` call. `check`
reports 5 errors and `karac fix` carries the arm in one call, reporting
9 edits, the `usize` becoming `i64` and the `as i64` widening dropped
among them; `*nums.iter().min().unwrap()` stands as written. A second
call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of houses as a bitmask, kept when no two are
adjacent and it holds at least `k`, and the least, over those sets, of
the most money in one of its houses. It checks 400 random cases of 1 to
10 houses to 30 and a `k` from 1 to `(n + 1) / 2`; all are drawn before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the houses reversed: the same answer |
| P3 | every amount doubled: twice the answer |
| P4 | `k` one less (when `k > 1`): no more |
| P5 | every amount above the answer raised to 10^9: the same answer |
| P6 | each arm agrees with at least three of the other five |

P5 holds because a set that meets the answer uses no house above it.

The differential prints `400 cases, total 5108: checksum 897558287,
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
| M1 | ★: the next house not skipped | P1 130, P6 130 |
| M3 | ★: the search moves hi below mid | P1 76, P3 121, P5 129, P6 76 |
| M7 | sorted: the smallest amount never the answer | P1 148, P6 148 |
| M8 | sorted: the amounts unsorted | P1 267, P2 341, P4 43, P5 23, P6 267 |
| M9 | sorted: the search one short | P1 33, P6 33 |
| M11 | naive: the amounts largest first | P1 331, P6 331 |
| M13 | naive: k - 1 enough | P1 212, P6 212 |
| M14 | naive: the first house never robbed | P1 130, P2 190, P6 130 |
| M17 | rec: the sum of the amounts, not the most | P1 225, P6 225 |
| M18 | rec: skipping never | P1 232, P2 290, P6 232 |
| M20 | rec: nothing more to rob costs 5 | P1 78, P3 78, P6 78 |
| M21 | iter: a skip past twice the cap marks a robbery | P1 135, P2 110, P5 183, P6 135 |
| M23 | iter: the first that fails | P1 216, P6 216 |
| M25 | iter: an odd cap takes one more | P1 14, P3 14, P5 14, P6 14 |
| M26 | solution: an odd most amount rounded down | P1 20, P3 20, P5 20, P6 20 |
| M30 | solution: the lower bound one too high | P1 184, P3 184, P6 184 |
| M31 | ★: the count stops at the last house but one | P1 134, P2 190, P6 134 |

P1 and P6 kill all seventeen, P2, P3 and P5 five each, and P4 one: only
the sorted arm's unsorted amounts make a smaller `k` cost more. Most
edits move the answer by a whole amount, which no monotone check sees.

Five of the thirty-one first edits were replaced. The sorted arm's
repeats kept was equivalent (a binary search over sorted amounts lands
on the same one with or without repeats). Four did not finish: the rec
arm's last house never reached answered its `i64::MAX` sentinel, which
P3's doubling overflowed,
the iter arm's flag never cleared and its amounts left unsorted ran off
the end of the amounts when no amount was enough, and the template's
mid rounded up never ended its search. Two of the iter arm's next tries
(each amount tested one below, and one house never enough) ran off the
end the same way, so the iter arm's M21 and M25 are third tries. They
became M7, M20, M21, M25 and M26.

Fourteen are not kept, and none survives. Eight fail exactly as
another edit: adjacent houses allowed, in the sorted arm's count (twice),
the naive, rec and iter arms and the template (M6, M10, M12, M16, M22,
M27, as M1); the naive arm's cap one below (M15, as M11); and the iter
arm's `k` counted short (M24, as M13). The other six (M2, M4, M5, M19,
M28, M29) fail in ways of their own and are left out only because each
arm keeps three and the template two.

## Verification

Every arm prints the same output as `robber.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.5 s and the differential 0.8 s; under
`karac __mir-llvm-asan` the arms take 0.4 to 0.5 s and the differential
0.6 s.

## Benchmarks

The bench builds 20 streets of 20000 houses to 10^9 once from its own
generator, then makes 3 passes. Each pass asks every street, starting
at an offset the checksum so far picks, with a `k` the pass sets (2000,
then 3000 more each pass), and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages. Every
implementation prints `3 passes over 20 streets of 20000 houses:
checksum 825225530`.

BENCHTAB
