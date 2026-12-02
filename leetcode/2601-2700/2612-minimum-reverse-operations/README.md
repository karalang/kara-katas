# 2612. Minimum Reverse Operations

You are given an integer `n` and an integer `p` in `[0, n - 1]`: an
array of length `n` holds all zeros except a 1 at position `p`. You are
also given an array `banned` of positions; the 1 may never be on any of
them (`banned[i] != p`). You can reverse any subarray of size `k` as
long as the 1 does not land on a banned position. Return an array `ans`
where `ans[i]` is the minimum number of reverse operations needed to
bring the 1 to position `i`, or `-1` if it is impossible.

```
n = 4, p = 0, banned = [1,2], k = 4     ->  [0,-1,-1,1]
n = 5, p = 0, banned = [2,4], k = 3     ->  [0,-1,-1,-1,-1]
n = 4, p = 2, banned = [0,1,3], k = 1   ->  [-1,-1,0,-1]
```

**Constraints:** `1 <= n <= 10^5`; `0 <= p <= n - 1`;
`0 <= banned.length <= n - 1`; `banned` holds distinct positions, none
of them `p`; `1 <= k <= n`.

## Approaches

| file | mechanism |
|---|---|
| `reverse.kara` ★ | reversing the window that starts at l moves the 1 from pos to 2l + k - 1 - pos, so from pos the 1 reaches every place of one parity between two ends set by the windows that fit. A breadth-first search keeps the places not yet reached, and not banned, in two `SortedSet`s by parity, and each step takes the range it can reach out of its set, so every place is taken once. O(n log n) |
| `reverse_jump.kara` | the same search, with the places not yet reached found through `next[i]`, the first open place at or after i of i's parity: a place taken points two on, and the pointers are shortened as they are followed, as in a union-find. O(n α(n)) |
| `reverse_naive.kara` | a breadth-first search that tries every window holding the 1 and moves it to the mirror place when the window fits and that place is neither banned nor reached. O(n k) |
| `reverse_rec.kara` | recursion over the levels: each call takes the places first reached in some number of moves, marks every place one window away that is neither banned nor reached, and recurses on those. Depth: the most moves any place needs. O(n k) |
| `reverse_iter.kara` | iterators, level by level: `flat_map` turns each place into the range of places its windows reach, `step_by(2)` from the lowest to the highest, and `filter` keeps those neither banned nor reached. O(n k) |
| `reverse_solution.kara` | LeetCode's Rust template: `i32` and `Vec<i32>` in, `use std::collections::{BTreeSet, VecDeque}`, an array `[BTreeSet<i32>; 2]` by parity, `range(lo..=hi)`, `&mut sets[...]`, `std::cmp::max`/`min`, `&&`, `!` and `as usize` indexing; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and three
more (one place, k of 1 with nothing banned, and k of 2 with nothing
banned), then 2000 random arrays of 1 to 12 places and 3 of 2000, each
with a random start, k from 1 to n, and each other place banned one
time in four, as a total of the answers and a checksum. `reverse.py`
mirrors the ★ arm, with sorted lists and `bisect` for the sets, and its
output is byte-identical. The mirror was checked against a brute force
that searches over whole arrays, reversing every window of every array
reached, on 5000 random arrays of 1 to 10 places, and the two agreed on
all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template reports 20 errors under `check`, and `karac fix` carries
it in one call, reporting 36 edits. The `use` line goes, and
`BTreeSet` becomes `SortedSet` (`VecDeque` is in Kāra's prelude
under its own name); `[BTreeSet<i32>; 2]` becomes `Array[SortedSet[i32],
2]`; `range(lo..=hi)` becomes `range_inclusive(lo, hi)` and
`s.remove(&j)` becomes `s.remove(j)`; `&mut sets[...]` becomes `mut
ref sets[...]` and `&banned` a `ref` borrow; `std::cmp::max` and
`min` lose their path; `&&` and `!` become `and` and `not`;
`vec![-1; n as usize]` becomes `Vec.filled(n, -1)`; the generic
brackets, the struct and the `::` paths take Kāra's spelling, and the
`&` leaves the patterns. The `as usize` casts on the indices stand. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: the array itself, all zeros but a 1 at p, every window of k
reversed in turn, an array kept only when its 1 is not on a banned
place, searched breadth first, and the fewest reversals that put the 1
on each place. It checks 400 random arrays of 1 to 12 places, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array mirrored, the start and the banned places with it: the answer mirrored |
| P3 | nothing banned: every place reached is reached in as few moves or fewer |
| P4 | every place the answer cannot reach banned as well: the same answer |
| P5 | started from the place reached last, the start as many moves away |
| P6 | each arm agrees with at least three of the other five |

The arrays were first of 1 to 7 places. On those, a queue fed at the
front instead of the back (M11, M16, M30) survived in all three arms
that have a queue: it gives wrong answers only from 8 places on (in
Python, 38 of 4000 random arrays of 8 places, 744 of 4000 of 19), so
the arrays go to 12. P3 was first "the banned places listed backwards:
the same answer", which killed none of the thirty-one edits below,
since no arm depends on the order of the list. It was replaced by the
comparison with nothing banned.

The differential prints `400 arrays, total -21: checksum 763841292,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
Python brute force. On a failure it prints the first ten and then the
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
| M1 | ★: the window at 0 never used | P1 185, P2 182, P6 185 |
| M2 | ★: a window past the end allowed | P1 91, P2 123, P6 91 |
| M4 | ★: the set picked by the start's parity | P1 148, P6 148 |
| M7 | jump: a closed place pointing one on | P1 133, P2 157, P3 81, P5 104, P6 133 |
| M8 | jump: the highest place never reached | P1 223, P2 149, P5 80, P6 223 |
| M11 | jump: the queue fed at the front | P1 2, P2 5, P3 5, P5 2, P6 2 |
| M12 | naive: the window starting at pos skipped | P1 135, P2 218, P5 133, P6 135 |
| M13 | naive: the last window never used | P1 186, P2 182, P6 186 |
| M14 | naive: banned places reached | P1 189, P6 189 |
| M19 | rec: the start reached again | P1 363, P3 37, P6 363 |
| M20 | rec: one level only | P1 145, P6 145 |
| M21 | rec: the first level counted as 1 | P1 249, P6 249 |
| M22 | iter: every place in the range, both parities | P1 155, P6 155 |
| M24 | iter: banned places answered -2 | P1 280, P4 277, P6 280 |
| M25 | iter: the lowest place skipped | P1 224, P2 149, P5 72, P6 224 |
| M28 | solution: windows past the end allowed | P1 101, P2 131, P6 101 |
| M31 | solution: the start never marked | P1 400, P6 400 |

P1 and P6 kill all seventeen, P2 nine, P5 five, P3 three and P4 one.

All thirty-one edits were killed, and none crashed or failed
differently under the two backends. Fourteen are not kept. Thirteen
fail with the same counts as another edit, because the same slip fails
alike in every arm: the start left open (M5, M10, M29, which no kept
edit matches); a move counted as two or the steps counted
from 1 (M3, M26, as M21); the places reached never searched from, or
each level two moves on (M6, M17, as M20); the lowest place skipped
(M9, M27, as M25); the queue fed at the front (M16, M30, as M11); and
the highest place never reached, or the last window never used (M18,
M23, as M8). The fourteenth, the naive arm's start never marked (M15),
fails in a way of its own but would give the naive arm a fourth.

Edits that could loop for ever or index out of bounds were left out
when the edits were chosen: a place taken but left open in the ★, jump and template
arms (the search would take it again and again), and a mirror place
one short in the naive arm (it can fall to -1).

## Verification

Every arm prints the same output as `reverse.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output
for every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.29 to 0.78 s under every lane (compile included where there is one),
except the iter arm under `karac __mir-run`, 1.6 s; the differential
takes 0.77 to 0.94 s.

## Benchmarks

The bench builds 100000 places, one in eight banned, once from its own
generator, then makes 40 passes, each banning or freeing 10 places the
generator picks, choosing a new start (freed if banned) and a new k,
and asking for the fewest moves to every place; the total of the
answers, each plus 1, and the pass are folded into the checksum. It
uses the jump-pointer arm (`reverse_jump.kara`) in all five languages,
since C, Go and Python have no sorted set in their standard libraries
and the ★ arm's `SortedSet`s would not be the same algorithm in all
five. Every implementation prints `40 passes over 100000 places:
checksum 399566719`, under both a `KARAC_AUTO_PAR=0` build and a
default one.

BENCHTAB
