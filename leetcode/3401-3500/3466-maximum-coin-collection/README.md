# 3466. Maximum Coin Collection

A highway has `n` miles and two lanes; `lane1[i]` and
`lane2[i]` are the coins on mile `i` of each lane
(values may be negative). Enter the highway in lane 1
at any mile, travel at least one mile, and exit at any
later point, switching lanes at most twice; a switch
may happen immediately after entering or just before
exiting. Return the maximum number of coins collectable.

```
lane1 = [1,-2,-10,3],  lane2 = [-5,10,0,1]   ->  14   (1 + 10 + 0 + 3)
lane1 = [1,-1,-1,-1],  lane2 = [0,3,4,-5]    ->  8    (1 + 3 + 4)
lane1 = [-5,-4,-3],    lane2 = [-1,2,3]      ->  5    (switch on entry, 2 + 3)
lane1 = [-3,-3,-3],    lane2 = [9,-2,4]      ->  11   (9 - 2 + 4, one switch)
lane1 = [-10],         lane2 = [-2]           ->  -2   (switch on entry)
```

**Constraints:** `lane1.length == lane2.length == n`;
`1 <= n <= 10^5`; `-10^9 <= lane1[i], lane2[i] <= 10^9`,
so sums need `i64`. Each arm is
`fn max_coins(lane1: Vec[i64], lane2: Vec[i64]) -> i64`
(the solution arm as `Solution.max_coins`; the brute arm
as `max_coins_brute`), keeping LeetCode's own method
name (`maxCoins`) for the question.

## Approaches

| file | mechanism |
|---|---|
| `maximum_coin_collection.kara` ★ | three-state Kadane DP in one scan, `O(1)` space: `s0`/`s1`/`s2` are the best sums of a trip ending at the previous mile in lane1 with 0 switches used, in lane2 with 1, and back in lane1 with 2; each mile may start fresh in lane1, start fresh in lane2 by switching on entry (the `max` with 0), extend, or switch into the next state, and the answer is the running maximum over the states since exiting after any mile is allowed |
| `maximum_coin_collection_solution.kara` | the Solution template's arm: prefix/suffix max-subarray segment combination -- `end1`/`end2` (best subarray of each lane ending exactly at `i`) and `start1`/`start2` (best starting exactly at `i`) from Kadane at each end, then every trip shape is joined at split points: one segment in either lane, two segments (`lane1`-then-`lane2`, or `lane2`-then-`lane1` spending the entry switch plus one more), and three segments `lane1`-`lane2`-`lane1` through the prefix combination `comb[j]`, the best lane1-then-lane2 trip whose lane2 segment ends exactly at `j`; `O(n)` time and space, no rolling trip state |
| `maximum_coin_collection_brute.kara` | literal enumeration of entry mile `s`, exit mile `e` and the two switch boundaries `i`, `j`: the lane2 miles of any trip form one contiguous segment `[i, j)` inside `[s, e]` (empty, whole, prefix, suffix or middle), so prefix sums score every `(s, e, i, j)` tuple exactly as the statement allows; two branch-and-bound breaks (the suffix sum of the better lane's positive part bounds what starting later, or extending further, can still add) keep the enumeration finite on long inputs without changing what it tries -- worst case `O(n^4)` tuples when positives run to the end |
| `differential.kara` | the three arms against a literal statement oracle (entry/exit enumeration with a per-mile stay-or-switch recursion), nine more properties |

Idiomatic probing notes. The star arm's chained
`s0.max(s1).max(0)` on `i64` and the
`-4000000000000000000` sentinel literal (far below any
reachable sum, far from overflow when a mile is added),
the solution arm's `(0..n).rev()` suffix scan and the
`1..n - 1` three-segment join range (empty at `n <= 2`,
as the single-mile shown cases exercise), the brute
arm's nested boundary ranges `s..e + 1` / `i + 1..e + 2`,
the harness's tuple-returning `random_case`, and the
differential's `lane1.iter().rev().collect()` into a
`Vec[i64]`, `map` closure capturing a `ref Vec[i64]` in
`slice_of`, and recursive `walk` passing `ref` lanes
onward all work as written. No diagnostics met on the
way and no feature gap found; nothing here needs a
ledger row.

All three arms print the same 3 lines: the examples
above plus `[7]`/`[-3]`, three zero miles, all-negative
`[-5,-1,-4]`/`[-2,-6,-3]` (best single mile `-1`), a
`-100` dip not worth crossing (`5`), a `-1` dip worth
crossing in lane1 (`9`), no switch needed
(`[1,100,1]`, `102`), `[-100,100,-100]`/`[100,-100,100]`
(`200` -- collecting all three hundreds would take
three switches), two switches paying off
(`[3,-2,3]`/`[-2,10,-2]`, `16`), two `10^9` sums in
each direction, and alternating `[2,-3,2,-3,2]` /
`[-3,2,-3,2,-3]` (`6`)
(`14 8 5 11 -2 7 0 -1 5 9 102 200 16 2000000000 2000000000 6`);
a big case at `n = 100000` (the constraint maximum)
with `lane1[i] = ((i * 2654435761) % 2001) - 1000 - 10 * i`
and `lane2[i] = (((i + 7777) * 2246822519) % 2001) - 1000 - 10 * i`,
both lanes decaying through zero after about a hundred
miles so the brute arm's bound cuts its enumeration
early while the other arms still scan all `100000`
miles (`big case: 2064`); and 2000 random cases from
the LCG (`n` in `1..8`, values in `-10..10` in each
lane, lane1 drawn first)
(`2000 random cases: checksum 177456042`). The checksum
folds each answer in negative-safely as
`check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007`,
since answers can be negative.
`maximum_coin_collection.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal statement oracle: for every entry mile `s` and
exit mile `e`, a plain recursion over the miles between
them -- the trip starts in lane1 before mile `s`, and at
each mile it either collects that lane's coins or, while
fewer than two switches are used, switches first and
collects the other lane's. No DP state, no prefix sums,
no segment algebra. 1500 random cases from the LCG (`n`
in `1..7`, values in `-6..6` in each lane), small enough
for the oracle to walk every trip.

| | property |
|---|---|
| P1 | the three arms equal the literal statement oracle |
| P2 | reversing both lanes preserves the answer (every allowed lane pattern reversed is allowed) |
| P3 | the answer is at least the best single mile and at least each lane's best subarray |
| P4 | scaling every value by 3 scales the answer by 3 |
| P5 | a `-100` mile appended or prepended to both lanes changes nothing |
| P6 | the answer is at most the sum of the better lane's positive part at every mile |
| P7 | raising `lane1[0]` by 5 never lowers the answer and raises it by at most 5 |
| P8 | the first mile alone answers its better lane |
| P9 | the whole road answers at least each half |
| P10 | the arms agree |

All 27,000 checks pass: `1500 cases: checksum 368333416,
27000 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random cases of
`n = 100000` from the LCG (values in `-1000..1000`,
lane1 drawn before lane2 in each case), folding each
case's answer into the checksum negative-safely. Every
implementation prints
`200 random cases: checksum 297344587`; that sink was
verified identical across the Kara, Rust and C mirrors,
and the Python mirror is the same generation, DP and
fold. Generation is inside the timed region for every
implementation; per case it draws 200,000 LCG values
against the DP's 100,000 steps, so generation and the
algorithm are the same order of magnitude.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 3.2
at the start and 2.0 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 265 ms, Rust 665 ms (612 ms with overflow checks on),
C 211 ms, and Python 36.42 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
