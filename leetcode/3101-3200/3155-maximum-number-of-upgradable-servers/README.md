# 3155. Maximum Number of Upgradable Servers

You have `n` data centres and need to upgrade their servers. You are
given four arrays `count`, `upgrade`, `sell`, and `money` of length `n`,
which show, for each data centre: the number of servers, the cost of
upgrading a single server, the money you get by selling a server, and
the money you initially have. Return an array `answer`, where for each
data centre `answer[i]` is the maximum number of servers that can be
upgraded. The money from one data centre cannot be used for another
data centre.

```
count = [4, 3], upgrade = [3, 5], sell = [4, 2], money = [8, 9]  ->  [3, 2]
count = [1],    upgrade = [2],    sell = [1],    money = [1]     ->  [0]
```

**Constraints:** `1 <= n <= 10^5`, and every `count[i]`, `upgrade[i]`,
`sell[i]` and `money[i]` is between 1 and 10^5.

## Approaches

Every server not upgraded may as well be sold. Upgrading `x` then
spends `x upgrade` against `money + (count - x) sell`, so `x` fits
exactly when `x (upgrade + sell) <= money + count sell`, a condition
that only gets harder as `x` grows.

| file | mechanism |
|---|---|
| `servers.kara` ★ | the most that fits read off as the quotient `(money + count sell) / (upgrade + sell)`, held to `count`. O(n) |
| `servers_search.kara` | the fitting `x` found by bisection over `0..=count` with the test as a closure. O(n log count) |
| `servers_deficit.kara` | upgrading everything falls short by `count upgrade - money`; each server sold instead closes `upgrade + sell` of it, so the fewest to sell is that gap divided up. O(n) |
| `servers_bits.kara` | the answer built a bit at a time from `2^17` down, written through `iter_mut`, each bit kept while the upgrades stay within the servers and are paid for. O(n log count) |
| `servers_solution.kara` | a Rust solution as LeetCode's Rust users write it: an index loop over `i64` copies of the four values and `std::cmp::min` of the count and the quotient; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; three sets
of 100000 data centres, the constraints' most, with every value up to
10^5, up to 1000 and up to 10, each answer summed and folded into a
checksum; then 3000 random sets of 1 to 8 centres with values of 1 to
12, folded likewise. `servers.py` mirrors the ★ arm, and its output is
byte-identical.

```
[3, 2] [0]
2500884126 (675428561) 24999689 (539761866) 289241 (349964967)
3000 random sets: 45323 upgrades, checksum 587825760
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: at each data centre every split of its servers into
some upgraded, some sold and the rest left alone is tried, the split
kept when the money held plus the sales pays for the upgrades, and the
most upgraded over the kept splits wins. It draws 2000 random sets of 1
to 6 centres with values of 1 to 12, all before any arm answers.

| | property |
|---|---|
| P1 | the answers are the literal reading's |
| P2 | the centres reversed: the answers reversed |
| P3 | the upgrade price, the sale price and the money all tripled: the same answers |
| P4 | the money raised by one upgrade and one sale: one more upgrade at each centre, unless every server there already was |
| P5 | never more than the servers there are, and every answer paid for when the rest are sold |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 sets, 24114 upgrades in all: checksum
557821277, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same sets, the same splits tried,
gives the same sum and checksum. On a failure it prints the first ten
and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the quotient not held to the servers there are | P1 95, P4 645, P5 95, P6 95 |
| M2 | ★: the sale of the upgraded servers counted too | P1 1926, P4 680, P5 1926, P6 1926 |
| M3 | search: every server upgraded never tried | P1 645, P4 1333, P6 645 |
| M4 | search: an upgrade paid to the last coin refused | P1 530, P6 530 |
| M5 | deficit: the servers to sell rounded down | P1 1949, P5 1949, P6 1949 |
| M6 | deficit: a sale closing only the upgrade it saves | P1 1912, P4 1812, P6 1912 |
| M7 | bits: every server upgraded never allowed | P1 645, P4 1333, P6 645 |
| M8 | bits: every other bit skipped | P1 1876, P4 1996, P6 1876 |
| M9 | solution: one more paid per upgrade | P1 1357, P3 974, P4 427, P6 1357 |
| M10 | solution: the cap one server short | P1 645, P4 1333, P6 645 |

## Benchmarks

The bench runs the ★ arm on four sets of 100000 data centres, the
constraints' most, with every value up to 10^5, 10^4, 1000 and 100, all
drawn before any is answered, each answered 30 rounds over, in all five
languages. Every implementation prints `4 sets of 100000 centres, 30
rounds: 83344578960 upgrades, checksum 817018970`.

BENCHTAB

## Verification

All five arms print the same output as `servers.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm checked clean as written. The differential was written with
two closures in Rust's form, `|v: ref Vec[i64]| -> Vec[i64] { ... }`;
`karac check` refused each with E0001 (a closure does not declare its
return type), and `karac fix` made each `let backwards: Fn(ref Vec[i64])
-> Vec[i64] = |v: ref Vec[i64]| { ... }`, reporting 4 fixes; a second
run found nothing left.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 20 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<i32>` became `Vec[i32]`; `vec![0; n]`
became `Vec.filled(n, 0)`; `std::cmp::min` became `min`; and in the
glue the closure `|v: ref Vec[i64]| -> Vec<i32> { ... }` became `let
to32: Fn(ref Vec[i64]) -> Vec[i32] = |v: ref Vec[i64]| { ... }` as in the
differential, each `|&x|` became `|x|`, and `Solution::` became
`Solution.`. The `as i64` copies of the four values and the `as i32`
casts were kept as written.
