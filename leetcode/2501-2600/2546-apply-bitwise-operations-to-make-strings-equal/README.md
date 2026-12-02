# 2546. Apply Bitwise Operations to Make Strings Equal

You are given two **0-indexed binary** strings `s` and `target` of the
same length `n`. You can do the following operation on `s` **any**
number of times:

- Choose two **different** indices `i` and `j` where `0 <= i, j < n`.
- Simultaneously, replace `s[i]` with (`s[i]` **OR** `s[j]`) and `s[j]`
  with (`s[i]` **XOR** `s[j]`).

Return `true` if you can make the string `s` equal to `target`, or
`false` otherwise.

```
s = "1010", target = "0110"  ->  true
s = "11",   target = "00"    ->  false
```

**Constraints:** `2 <= n <= 10^5`; `s` and `target` consist of only the
digits `0` and `1`.

## Approaches

| file | mechanism |
|---|---|
| `equal.kara` ★ | an operation on (0, 0) changes nothing, and one on a pair holding a 1 keeps a 1 and can copy or move it: so a 1 can set every other character, the last 1 is never lost and none appears from 0s. Possible exactly when both strings hold a 1 or neither does: `contains("1")` asked of both. O(n) |
| `equal_count.kara` | by counts: the 1s in each string counted with `chars().filter(..).count()`, and possible when both counts are 0 or both are not. O(n) |
| `equal_naive.kara` | the operations carried out on a `Vec[u8]`: with a 1 at `p`, `(i = q, j = p)` turns a 0 at `q` into a 1 and `(i = p, j = q)` a 1 at `q` into a 0, each keeping `p`; every other character is set that way, then `p` itself from another 1 of the target. Possible when the result is the target. O(n) |
| `equal_rec.kara` | recursion: whether a string holds a 1, as a tail recursion along its bytes, asked of both |
| `equal_iter.kara` | iterators: the two strings' characters `zip`ped, and a `fold` carrying whether each has shown a 1 so far |
| `equal_solution.kara` | LeetCode's Rust template: two `String`s, each asked with `bytes().any(..)` whether it holds a `b'1'`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and six
more (single characters, all 0s, a 1 moved, a lone 1 lost); then 2000
random pairs of 1 to 8 characters and 20 of 1 to 10^5, each string's
characters a 1 at a chance of none, 1 in 8 or 2 in 8, as a count of the
possible ones and a checksum. `equal.py` mirrors the ★ arm and its
output is byte-identical. The short pairs were also checked by a Python
breadth-first search over every string the operation reaches, on every
pair of strings of 1 to 6 characters (5460 pairs), and the search and
the mirror agreed on all of them.

## Check and fix

`check` reported nothing on four of the five Kāra arms as first written.
The ★ arm wrote Rust's `contains('1')`; `check` reports that `contains`
takes a `Str` pattern, not a `char`, and `karac fix` rewrites both calls
to `contains("1")`.

The template wrote `struct Solution;` and a `Solution::make_strings_equal`
call. `check` reports those 2 errors and `karac fix` carries the arm in
one call, reporting 4 edits: past the two, each `.bytes()` takes an
`.iter()` before its `any` (Kāra's `bytes` gives the bytes, not an
iterator over them). The `b'1'` byte literals stand as written. A second
call finds nothing.

The bench's ★ program first wrote `let (s, target) = pairs[k];`, a move
out of an index; `check` reports it and `karac fix` borrows the element
with `ref pairs[k]`.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: a breadth-first search from `s` over every string one
operation apart, possible when it reaches `target`. It checks 300 random
pairs of 1 to 5 characters, 50 whose first string is all 0s and 50
whose target is; all are drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the two strings swapped: the same answer |
| P3 | both reversed: the same answer |
| P4 | a 1 written after both: possible |
| P5 | a 0 written after both: the same answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 cases, 204 possible: checksum 625426146,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against a
Python breadth-first search over the same pairs. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, five to each Kāra arm and six to
the template, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M2 | ★: looks for a 0 in the target | P1 256, P2 151, P4 74, P5 74, P6 256 |
| M3 | ★: the answer negated | P1 400, P4 400, P6 400 |
| M4 | ★: only the start compared | P1 106, P3 126, P4 184, P6 106 |
| M6 | count: the count of the target needs two | P1 89, P2 128, P4 182, P6 89 |
| M7 | count: the counts compared exactly | P1 67, P4 263, P6 67 |
| M9 | count: the counts compared by parity | P1 112, P4 168, P6 112 |
| M11 | naive: the operation leaves j alone | P1 61, P2 46, P4 145, P6 61 |
| M13 | naive: the fix-up of p skipped | P1 37, P2 29, P3 32, P4 121, P6 37 |
| M14 | naive: the first 1 looked for as a 0 | P1 90, P4 384, P5 16, P6 90 |
| M17 | rec: the walk starts at 1 | P1 36, P2 80, P3 33, P6 36 |
| M18 | rec: the walk skips by two | P1 47, P3 53, P4 116, P6 47 |
| M20 | rec: the walk stops one early | P1 68, P3 72, P4 196, P5 68, P6 68 |
| M21 | iter: the target flag never set | P1 218, P2 196, P4 400, P6 218 |
| M22 | iter: the flags take the last character | P1 118, P3 126, P5 176, P6 118 |
| M24 | iter: the first pair skipped | P1 80, P3 72, P6 80 |
| M27 | solution: the target needs all 1s | P1 144, P2 151, P4 326, P5 74, P6 144 |
| M31 | solution: the last byte of the target dropped | P1 43, P2 68, P3 49, P4 182, P5 43, P6 43 |

P1 and P6 kill all seventeen, P4 fifteen, P2 and P3 eight each and P5
six. P4 misses only M17 and M24, which skip the first character: a 1
written after both strings is past it, and every arm finds that 1.

Every one of the thirty-one edits was killed. Fourteen are not kept,
because each arm keeps three (the template two), and none survives:
the ★ arm's target unread, the rec arm's end that says a 1 was found
and the template's wrapper asking about the target twice (M1, M16, M29)
fail the same 196 cases; the count arm's target counting 0s (M8) fails
exactly as the ★ arm's 0 in the target (M2); the rest (M5, M10, M12,
M15, M19, M23, M25, M26, M28, M30) each fail in a way of their own.

## Verification

Every arm prints the same output as `equal.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.7 to 2.1 s and the differential 0.8 s; under
`karac __mir-llvm-asan` the arms take 0.5 to 0.8 s and the differential
0.6 s.

## Benchmarks

The bench builds 1000 pairs of 1000-character strings once from its own
generator, each string all 0s one time in four and otherwise a single 1
at a random place, then makes 1000 passes. Each pass asks every pair,
starting at an offset the checksum so far picks, and folds each answer
plus the pass into the checksum. The bench uses the ★ arm in all five
languages: `contains("1")`, `strchr`, `str::contains`, `strings.Contains`
and `in`. Every implementation prints `1000 passes over 1000 pairs:
checksum 354310952`.

BENCHTAB
