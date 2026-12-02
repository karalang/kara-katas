# 2591. Distribute Money to Maximum Children

You are given an integer `money` denoting the amount of money (in
dollars) that you have and another integer `children` denoting the
number of children that you must distribute the money to. You have to
distribute the money so that all of it is distributed, everyone
receives at least 1 dollar, and nobody receives exactly 4 dollars.
Return the maximum number of children who may receive exactly 8
dollars, or -1 if there is no way to distribute the money.

```
money = 20, children = 3  ->  1    (8, 9 and 3)
money = 16, children = 2  ->  2    (8 and 8)
```

**Constraints:** `1 <= money <= 200`; `2 <= children <= 30`.

## Approaches

| file | mechanism |
|---|---|
| `money.kara` ★ | the closed form: every child takes 1 dollar, each child raised to 8 then costs 7 more, so `(rest / 7).min(children)` children get 8; two leftovers each cost one of them: every child at 8 with money still over, and every child but one at 8 with exactly 3 over (the last child would hold 4). O(1) |
| `money_greedy.kara` | the handing out done in a `Vec[i64]` of amounts: every child given 1, the children raised to 8 one by one while 7 more remain, and the two bad endings repaired by taking one child back off 8. O(children) |
| `money_naive.kara` | no reasoning about leftovers: a table `can[c][m]`, whether m dollars can go to c children each at least 1 and none exactly 4, built by trying every amount for the last child; then the largest k with `can[children - k][money - 8k]`. O(children money^2) |
| `money_rec.kara` | recursion: the next child either takes 8 and the rest go on with 8 less, or no more children take 8 and the rest must share what is left, checked by a small rule (none left takes nothing, one left takes anything but 4, two or more need a dollar each). children deep |
| `money_iter.kara` | iterators: every count k of children at 8 from 0 to all of them, `filter`ed by a `match` on the children left to the counts whose rest can share the rest of the money, and the largest taken with `max`, `-1` through `unwrap_or` |
| `money_solution.kara` | LeetCode's Rust template: `i32` in and out, the closed form written with early `return`s, `std::cmp::min` and `&&`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and six more
(too little money, a pair that would leave 4, a pair with one dollar
over 16, the largest case, every child but one at 8 with 3 over, money
only for the 1s), then every case the constraints allow, money 1 to 200
with children 2 to 30, as a total of the answers and a checksum.
`money.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against a brute force that tries every amount for
every child, on every case with money 1 to 120 and children 2 to 15,
and the two agreed on all 1680.

## Check and fix

`check` found nothing on any of the five Kāra arms as first written,
and `karac fix --dry-run` had nothing to apply.

The template wrote `std::cmp::min(m / 7, children)`, `&&` twice,
`struct Solution;` and a `Solution::` call with an `as i64` on its
result. `check` reports 5 errors and `karac fix` carries the arm in one
call, reporting 6 edits: E0001 says `std::cmp::min` needs no module
path in Kāra, and the fix writes `min(m / 7, children)`; `&&` becomes
`and`; the struct gets its braces; the `::` path becomes `.`; and the
adapter's `as i64` goes. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a table, child by child, of the most children at exactly 8
over every way of giving each child at least 1 and none exactly 4, all
the money handed out. It checks 400 random cases of 1 to 60 dollars and
2 to 8 children, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | when the answer is not -1, one more child and 8 more dollars: one more |
| P3 | never more than the children, nor than the money / 8, nor below -1 |
| P4 | one dollar more: the answer moves by at most one |
| P5 | exactly 8 dollars for each of the children: every child |
| P6 | each arm agrees with at least three of the other five |

P2 and P4 were checked in Python on the ★ arm's mirror for every money
below 400 and every count of children below 40 before they went in.
The differential prints `400 cases, total 905: checksum 883944346,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers (each answer plus one, so
-1 counts) were checked against a Python reading of the statement. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: 8 more, not 7, to raise a child | P1 80, P2 33, P5 400, P6 80 |
| M3 | ★: one more child at 8 than there are | P1 100, P3 100, P4 5, P6 100 |
| M4 | ★: a single dollar over all at 8 allowed | P1 11, P6 11 |
| M7 | greedy: exactly 7 left not used | P1 29, P2 10, P5 400, P6 29 |
| M8 | greedy: two children taken off 8 | P1 138, P4 5, P6 138 |
| M10 | greedy: a dollar too many to hand out | P1 55, P3 9, P5 400, P6 55 |
| M13 | naive: every child given at least 2 | P1 113, P6 113 |
| M14 | naive: no child at 8 never tried | P1 55, P4 7, P6 55 |
| M16 | naive: 5 forbidden in place of 4 | P1 10, P6 10 |
| M17 | rec: a last child at 4 allowed | P1 6, P6 6 |
| M18 | rec: the rest needing a dollar over | P1 27, P6 27 |
| M20 | rec: each 8 counted twice | P1 316, P2 371, P3 262, P4 55, P5 400, P6 316 |
| M22 | iter: no children left with money over accepted | P1 138, P6 138 |
| M25 | iter: every child at 8 never tried | P1 5, P5 400, P6 5 |
| M26 | iter: too little money answered 0 | P1 29, P2 29, P6 29 |
| M28 | solution: up to 7 over all at 8 allowed | P1 44, P6 44 |
| M30 | solution: a dollar too few to hand out | P1 50, P2 10, P5 400, P6 50 |

P1 and P6 kill all seventeen, P5 six, P2 five, P4 four and P3 three.
Seven of the seventeen are seen only by P1 and P6: an edit to one of
the leftover rules moves the answer on a narrow band of cases, and the
properties, which relate an arm to itself on nearby cases, move with
it.

All thirty-one edits ran, and none crashed, survived, or failed
differently under the two backends. Fourteen are not kept, and none
survives. Eleven fail with the same counts as a kept edit, since the
same slip in a leftover rule fails alike in every arm: money just
enough for the 1s called too little and a leftover of 4 taken for the
bad one in the ★ arm (M1, M5, as M16); money over all at 8 left alone
in the ★ arm and no children left with money over accepted in the rec
arm (M6, M21, as M22); a last child at 4 allowed in the naive and iter
arms (M12, M23, as M17); the rest needing a dollar over in the iter arm
(M24, as M18); every child at 8 never tried, or exactly 8 left not
taken as an 8, in the naive, rec and template arms (M15, M19, M27, as
M25); too little money answered 0 in the greedy arm (M11, as M26).
Two fail alike but as no kept edit: the last child at 3 taken for 4 in
the greedy arm and a leftover of 2 taken for the bad one in the
template (M9, M29), left out since their arms' quotas were filled by
edits that fail in ways of their own. One fails alone and is left out
only for the two-per-template limit: the template's dollar short still
accepted (M31).

## Verification

Every arm prints the same output as `money.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.3 s, except the naive arm, which
builds a table of up to 30 by 200 cells with a loop over amounts for
each of the 5800 cases and takes 13 s; the differential takes 1.7 s.
Under `karac __mir-llvm-asan` (compile included) the arms take 0.3 to
0.5 s, the naive arm 3.2 s, and the differential 0.8 s.

## Benchmarks

The ★ arm is O(1), so the bench sweeps every case the constraints
allow, money 1 to 200 with children 2 to 30, 10000 times, folding every
answer plus the sweep into a checksum, which costs about as much as the
answers themselves. The bench uses the ★ arm's closed form in all five
languages. Every implementation prints `10000 sweeps over 5800 cases:
checksum 126459089`, under both a `KARAC_AUTO_PAR=0` build and a
default one.

BENCHTAB
