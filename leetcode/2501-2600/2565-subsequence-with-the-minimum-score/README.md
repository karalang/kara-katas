# 2565. Subsequence With the Minimum Score

You are given two strings `s` and `t`. You are allowed to remove any
number of characters from `t`. The score of the string is `0` if no
characters are removed; otherwise, with `left` the minimum index and
`right` the maximum index among the removed characters, it is `right -
left + 1`. Return the minimum possible score to make `t` a subsequence
of `s`.

```
s = "abacaba", t = "bzaa"  ->  1     remove the "z"
s = "cde",     t = "xyz"   ->  3     remove all of it
```

**Constraints:** `1 <= s.length, t.length <= 10^5`; `s` and `t` are
lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `subseq.kara` ★ | only the first and last removed letters count, so remove the whole run `t[i..j]` between them; `left[i]`, how much of `s` the greedy match of `t[..i]` takes from the front, and `right[j]`, where the greedy match of `t[j..]` from the back starts, both only grow, so one pointer `j` follows `i` up. O(n + m) |
| `subseq_bin.kara` | binary search on the score: a run of some length can go when a window has `left[i] <= right[i + len]`, and if one length can go so can the next; the back match is the front match of both strings reversed. O((n + m) log m) |
| `subseq_naive.kara` | the statement as written: every run removed in turn, shortest first, and what is left held against `s`. O(m^2 (n + m)) |
| `subseq_rec.kara` | recursion: the front and back matches each a recursion taking one letter of `t` at a time, and the two-pointer sweep a recursion on `(i, j)` |
| `subseq_iter.kara` | iterators: the front match a `scan` over `t`, the back match a `scan` over `t` reversed, and for each `i` the first `j` a `partition_point`, the answer the `min` |
| `subseq_solution.kara` | LeetCode's Rust template: `suf[i]`, indexed by `s`, the first `j` with `t[j..]` inside `s[i..]`, then a forward pass with `usize` `saturating_sub`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's two examples and five
more; then 2000 random pairs of 1 to 10 letters from two or three, and
20 of 1 to 100 letters from three or four, as a total and a checksum.
`subseq.py` mirrors the ★ arm and its output is byte-identical. The
mirror was checked against every set of removed letters, scored by its
span, on 20000 random pairs of 1 to 8 letters, and the two agreed on all
of them.

## Check and fix

`check` reported nothing on the ★, naive and recursive arms as first
written. The binary-search arm wrote Rust's `let (mut lo, mut hi) =
..`; `check` reports 2 errors and `karac fix` makes 3 edits, to `let mut
(lo, hi) = ..`.

The iter arm wrote Rust's `scan`, whose closure writes the state through
`*p`. Kāra's `scan` closure takes the state by value and returns
`Some((next_state, item))`, and `check` says so (E0200) for both scans;
`karac fix` rewrites each closure, rebinding the state with `let mut p =
p;`, dropping the `*`s and returning `Some((p, p))`. The fix writes each
closure on one line, and `karac fmt` laid them out again.

The template wrote `struct Solution;`, `s.as_bytes()`, `vec![m; n + 1]`,
`&&`, `0usize`, `saturating_sub` on a `usize` and a `Solution::` call.
`check` reports 3 errors and `karac fix` carries the arm in one call,
reporting 9 edits: `as_bytes` becomes `bytes`, the `vec!` becomes
`Vec.filled(n + 1, m)`, `&&` becomes `and`, the `usize` suffix goes, the
`as i64` widening in the wrapper is dropped, and `saturating_sub(j)`
gains a `.max(0)`, since on `i64` it no longer stops at zero. A second
call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every set of letters removed from `t`, as a bit mask, scored
by the span from its first to its last letter (0 for none), and the
lowest score whose remainder is a subsequence of `s`. It checks 400
random pairs of 1 to 10 letters from two or three; all are drawn before
any arm answers. As first written its harness passed `s.clone()` and
`t.clone()` to the arms; `check` warns (W0300) that a bare parameter
only borrows, and `karac fix` made 9 edits dropping the copies.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | both strings reversed: the same answer |
| P3 | a `z` put before both strings and another after both: the same answer |
| P4 | a letter put in the middle of `s`: an answer no larger |
| P5 | the first letter of `t` dropped: an answer no larger |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 pairs, total 1168: checksum 166385989,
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
| M1 | ★: the empty prefix taking a letter | P1 45, P2 85, P3 45, P6 45 |
| M4 | ★: the pointer left behind i | P1 71, P5 20, P6 71 |
| M6 | ★: the back match skipping s's last letter | P1 54, P2 94, P3 301, P6 54 |
| M7 | bin: the search capped one short | P1 32, P3 32, P6 32 |
| M8 | bin: the fit strict | P1 136, P6 136 |
| M9 | bin: the last window never tried | P1 57, P2 129, P3 57, P6 57 |
| M12 | naive: no removal never tried | P1 99, P6 99 |
| M14 | naive: one letter short counted as fitting | P1 209, P2 176, P3 209, P6 209 |
| M16 | naive: a letter matched by a different one | P1 244, P3 174, P6 244 |
| M17 | rec: the first i's run taken | P1 110, P2 190, P3 301, P6 110 |
| M18 | rec: a matched letter of s used again | P1 119, P2 71, P6 119 |
| M20 | rec: the empty prefix never fitting | P1 400, P3 400, P6 400 |
| M22 | iter: a prefix using all of s dropped | P1 40, P2 85, P3 40, P6 40 |
| M24 | iter: the back matches not reversed | P1 133, P2 188, P3 270, P6 133 |
| M25 | iter: the longest run kept | P1 165, P2 116, P3 238, P4 1, P6 165 |
| M28 | solution: the score capped at 3 | P1 149, P6 149 |
| M30 | solution: s doubled | P1 223, P6 223 |

P1 and P6 kill all seventeen, P3 eleven, P2 nine, and P4 and P5 one
each: as bounds rather than equalities they catch only an answer that
moves the wrong way.

Three of the thirty-one first edits were replaced. The recursive arm's
back match stopping before `t`'s first letter survived: `right[0]`
decides only whether all of `t` fits, which the front match decides too.
The template's empty run scored 1 survived: inside the forward pass a
run is empty only when all of `t` fits, and then the arm has already
returned 0. The template's back match never taking `t`'s first letter
crashed: its forward pass then walks past the end of `t`. They became
M21, M28 and M27.

Fourteen are not kept, and none survives. Five fail exactly as a kept
edit: the ★ arm's matched letter used again (M2, as M18), the run
counted from the front only in the naive arm (M15, as M17), and a
prefix using all of `s` lost in the ★ arm, the iter arm's empty suffix
starting one early and the template's last letter of `s` never matched
forward (M5, M23, M29, as M22). Seven fail in two groups, alike within
each: four wrong on every one of the 301 pairs where `t` does not fit
whole (M10, M11, M13, M26), and the back start one late, the front use
one short and the run measured from the letter itself (M19, M21, M27).
The other two (M3, M31) fail in
ways of their own and are left out only because each arm keeps three
and the template two.

## Verification

Every arm prints the same output as `subseq.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.3 to 0.5 s, except the naive arm at 1.8 s,
and the differential 3.9 s; under `karac __mir-llvm-asan` the arms take
0.4 to 0.7 s and the differential 1.3 s.

## Benchmarks

The bench builds 600 pairs of 3000 and 2000 random letters from three
once from its own generator, then makes 10 passes. Each pass turns one
letter of every string (picked by the generator) to the next, then asks
every pair, starting at an offset the checksum so far picks, and folds
each answer plus the pass into the checksum. The bench uses the ★ arm in
all five languages. Every implementation prints `10 passes over 600
pairs of 3000 and 2000 letters: checksum 162239757`.

BENCHTAB
