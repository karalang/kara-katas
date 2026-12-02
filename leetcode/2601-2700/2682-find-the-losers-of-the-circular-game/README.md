# 2682. Find the Losers of the Circular Game

There are `n` friends sitting in a circle, numbered from 1 to `n` in
clockwise order. The 1st friend receives the ball and passes it to the
friend `k` steps away clockwise; on the i-th turn, the friend holding
the ball passes it to the friend `i * k` steps away. The game ends when
some friend receives the ball for the second time. The losers are the
friends who did not receive the ball at all. Return the losers in
ascending order.

```
n = 5, k = 2  ->  [4,5]
n = 4, k = 4  ->  [2,3,4]
```

**Constraints:** `1 <= k <= n <= 50`.

## Approaches

| file | mechanism |
|---|---|
| `losers.kara` ★ | the ball followed round the circle, `i k` places on at the i-th pass, each friend who gets it marked in a `Vec[bool]`, until it reaches one already marked; the friends never marked are the losers. O(n) |
| `losers_set.kara` | the holders go into a `Set` as the ball travels, and the game ends when `insert` finds one already there; the losers are the friends the set does not hold. O(n) |
| `losers_naive.kara` | the holders kept in the order they get the ball, every new holder looked for in that list from the start, and every friend looked for in it again at the end. O(n^2) |
| `losers_rec.kara` | recursion: one call per pass marks the holder and passes the ball on, and stops at a friend already marked. Depth: the passes, at most n |
| `losers_iter.kara` | iterators: the holders a `scan` over the passes, `take_while` the holder is new to a set, its `insert` the test; the losers `filter`ed to the friends the set does not hold |
| `losers_solution.kara` | LeetCode's Rust template: `i32`s in, `Vec<i32>` out, `vec![false; n as usize]`, the place a `usize` with `(turn * k) as usize`, `!seen[i]`, and the losers `filter`ed from `1..=n`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 7 lines: LeetCode's two examples and four more
(one friend, two friends, a step that halves the circle, and the longest
circle with the shortest step), then every game the constraints allow,
`1 <= k <= n <= 50`, as the count of the losers and a checksum of them
and of each game. `losers.py` mirrors the ★ arm and its output is
byte-identical. The mirror was checked against the holders kept in a
list and searched, on every game of up to 59 friends, and the two agreed
on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them. The iter arm's closure for `take_while` changes the set
it captures, and `check` takes it as written.

The template wrote `Vec<i32>`, `vec![false; n as usize]`, `!` twice, a
`|&f|` closure, `struct Solution;`, and an adapter with a `|&x|`
closure and a `Solution::` call. `check` reports 7 errors and `karac
fix` carries the arm in one call, reporting 10 edits. `vec![false; n as
usize]` becomes `Vec.filled(n, false)`; `!` becomes `not`; the generic
brackets, the struct, the closures' `&` and the `::` path take Kāra's
spelling. The `usize` place and its casts stand as Rust wrote them. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the friends numbered 1 to n, the ball walked from friend to
friend one step at a time, i k steps at the i-th pass, from n round to 1,
until a friend gets it a second time; the friends who never got it, in
increasing order. It checks 400 random games of 1 to 20 friends with k
from 1 to n, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | k raised by n: the same losers |
| P3 | the losers strictly increasing, each from 2 to n |
| P4 | the same n with k = n: every friend but the first |
| P5 | n and k both doubled: every even friend, and 2f - 1 for each loser f |
| P6 | each arm agrees with at least three of the other five |

P5 holds as the ball's place on the doubled circle is twice its place on
the first, counted from 0: the same friends get it, at the even places,
and every friend between them loses. It was checked in Python on every
game of up to 25 friends.

The differential prints `400 games, 2411 losers: checksum 644450714,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against the
mirror in Python. On a failure it prints the first ten and then the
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
| M1 | ★: each pass k places | P1 253, P6 253 |
| M4 | ★: the winners listed | P1 400, P3 400, P4 400, P5 400, P6 400 |
| M6 | ★: the last friend never a loser | P1 245, P4 381, P5 400, P6 245 |
| M7 | set: each pass twice the last | P1 269, P6 269 |
| M8 | set: the losers numbered backwards | P1 323, P3 323, P4 381, P5 400, P6 323 |
| M11 | set: each friend read as the next | P1 400, P3 262, P4 400, P5 329, P6 400 |
| M13 | naive: the first holder forgotten in the count | P1 400, P3 400, P4 400, P6 400 |
| M14 | naive: only the even friends found | P1 247, P5 247, P6 247 |
| M15 | naive: the passes growing by k | P1 236, P5 225, P6 236 |
| M17 | rec: stopped after three passes | P1 229, P6 229 |
| M19 | rec: each pass one place further | P1 381, P4 381, P5 400, P6 381 |
| M21 | rec: the ball starting at friend 2 | P1 327, P3 245, P4 381, P5 400, P6 327 |
| M22 | iter: only two passes | P1 282, P6 282 |
| M24 | iter: the pass turn squared times k | P1 307, P6 307 |
| M26 | iter: k doubled | P1 329, P6 329 |
| M28 | solution: the friends read mirrored | P1 318, P3 245, P4 381, P5 400, P6 318 |
| M30 | solution: the passes counted from 3 | P1 294, P6 294 |

P1 and P6 kill all seventeen, P5 nine, P4 eight, P3 six, and P2 none.
Every arm takes the place modulo n after each pass, and every edit here
keeps that, so a k raised by n walks the same circle whatever else is
wrong; P2 would catch an edit that read k before reducing it.

All thirty-one edits in the table's run were killed, and none crashed or
failed differently under the two backends. Fourteen are not kept, and
all fail with the same counts as another edit. Some are the same slip in
another arm, and some differ but fail on the same number of games: the
ball passed the other way, or k places at every pass (M10, M18, as M1);
the passes counted from 0 or from 2 (M2, M16, as M26, k doubled); the
losers numbered from 0, or each friend read as the next (M3, M20, M25);
the passes growing by 2 (M5, as M22); each pass turn + k places or one
place further, or k taken one larger (M9, M27, M29, as M19); the first
holder never listed, or skipped (M12, M23); and the losers one too high
(M31, as M21).

## Verification

Every arm prints the same output as `losers.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output for
every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.20 to 0.46 s under every lane (compile included where there is one),
and the differential 0.52 to 0.60 s.

## Benchmarks

The bench plays 30 games for every circle of 1 to 3000 friends, k drawn
from 1 to n by its own generator, well past the constraints' 50 so that
each game has work to do, and folds the count and sum of each game's
losers into the checksum. It uses the ★ arm's marks and list of losers,
both made afresh for every game, in all five languages. Every
implementation prints `90000 games of up to 3000 friends: checksum
20315653`, under both a `KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
