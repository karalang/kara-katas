# 2564. Substring XOR Queries

You are given a binary string `s` and a 2D integer array `queries` where
`queries[i] = [first_i, second_i]`. For the `i`th query, find the
**shortest substring** of `s` whose decimal value `val` yields
`second_i` when bitwise XORed with `first_i`: `val ^ first_i ==
second_i`. The answer to the `i`th query is the endpoints (0-indexed) of
the substring, `[left_i, right_i]`, or `[-1, -1]` if no substring
exists. If there are multiple answers, choose the one with the minimum
`left_i`.

```
s = "101101", queries = [[0,5],[1,2]]  ->  [[0,2],[2,3]]
s = "0101",   queries = [[12,8]]       ->  [[-1,-1]]
s = "1",      queries = [[4,5]]        ->  [[0,0]]
```

**Constraints:** `1 <= s.length <= 10^4`; `s[i]` is `'0'` or `'1'`;
`1 <= queries.length <= 10^5`; `0 <= first_i, second_i <= 10^9`.

## Approaches

| file | mechanism |
|---|---|
| `subs.kara` ★ | each query asks for one value, `first ^ second`; its shortest substring is a lone `0` for zero and otherwise starts at a `1` and is as long as its bits, at most 30; so the substrings of up to 30 bits from each start, read once into a `Map`, give every value its first shortest place. O(30 n + q) |
| `subs_text.kara` | as text: each value written in binary and found in `s` with `find`. O(q n) |
| `subs_naive.kara` | the statement as written: for each query every substring of up to 31 bits from every start read, the shortest fair one kept, the leftmost among equals. O(31 q n) |
| `subs_rec.kara` | recursion: a value's width, a window's value, and the first start whose window of that width holds the value, each recursive |
| `subs_iter.kara` | iterators: each value's bits from `successors` halving it, then the first of `s`'s `windows` equal to them, by `position` |
| `subs_solution.kara` | LeetCode's Rust template: a `HashMap` filled with `entry(..).or_insert(..)` over `s.as_bytes()`, then each query looked up with `get`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 9 lines: LeetCode's three examples and four
more (among them a lone `0`, leading zeros, and thirty `1`s asked for
`2^30 - 1`); then 2000 random strings of 1 to 20 bits with 1 to 6
queries of numbers below 64, and 20 of 1 to 1000 bits with 50 queries of
numbers below 2^10, every other string with one bit in four set, as the
substrings found, their total length and a checksum. `subs.py` mirrors
the ★ arm and its output is byte-identical. The mirror was checked
against every substring tried shortest first on 20000 random strings of
1 to 14 bits, and the two agreed on all of them.

## Check and fix

`check` reported nothing on the text arm as first written. The ★, naive
and recursive arms each widened a byte difference with `as i64`, and
`check` warns (W0310) that a `u8` widens to `i64` on its own; `karac
fix` drops each cast. The iter arm wrote Rust's `std.iter.successors`
(E0100: Kāra's library needs no module path) and `karac fix` makes 2
edits, the bare `successors` and an `.into_iter()` between `windows`
and `position`.

The template wrote `use std::collections::HashMap;`, `struct Solution;`,
`Vec<Vec<i32>>`, `HashMap<i32, (i32, i32)>` and `HashMap::new()`,
`s.as_bytes()`, `get(&(..))` with `Some(&(l, r))`, `vec![..]` and a
`Solution::` call. `check` reports 9 errors and `karac fix` carries the
arm in one call, reporting 22 edits: the `use` line goes, `HashMap`
becomes `Map`, `as_bytes` becomes `bytes`, the `&`s go, each `vec![..]`
becomes an array literal, and the `as i32` on a byte difference is
dropped. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: for each query the substrings tried shortest first and
leftmost first, each read with `i64.from_str_radix(.., 2)`, until one
XOR `first` is `second`. It checks 400 random strings of 1 to 12 bits
with 1 to 4 queries of numbers below 16; all are drawn before any arm
answers. As first written its harness bound one arm's answers with
`let r = got[arm];`; `check` refused the move out of an index and
`karac fix` made it `ref got[arm]`.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | each query made `first ^ second` and 0: the same answer |
| P3 | each query's two numbers XORed with 5: the same answer |
| P4 | a 0 put before the string: a value of zero then found at the front, any other found one place later, or still missing |
| P5 | a query's value written in binary and put before the string: found at the front, as wide as its bits |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 strings, 330 queries answered: checksum
217851398, 14400 checks over 6 arms: 0 failures` under every lane in
Verification; the count and checksum of the literal answers were checked
against a Python reading of the statement. On a failure it prints the
first ten and then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail the same
checks.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a zero never recorded | P1 65, P4 67, P5 67, P6 65 |
| M5 | ★: the numbers ORed | P1 197, P2 197, P3 134, P4 62, P5 352, P6 197 |
| M6 | ★: a start at a 0 read on | P1 94, P4 134, P6 94 |
| M7 | text: zero written as nothing | P1 67, P4 67, P5 67, P6 67 |
| M9 | text: the end one past | P1 211, P4 67, P5 400, P6 211 |
| M10 | text: the numbers' difference for their XOR | P1 138, P2 138, P3 197, P5 275, P6 138 |
| M12 | naive: the rightmost of equals kept | P1 111, P4 65, P5 236, P6 111 |
| M14 | naive: the value carried across starts | P1 140, P4 99, P5 180, P6 140 |
| M16 | naive: nothing found read as the whole string | P1 340, P4 340, P6 340 |
| M17 | rec: one bit wide only for zero | P1 177, P4 62, P5 396, P6 177 |
| M18 | rec: every bit read from the window's start | P1 184, P5 358, P6 184 |
| M20 | rec: the search skipping a start | P1 97, P4 177, P6 97 |
| M22 | iter: the bits not reversed | P1 152, P4 74, P5 332, P6 152 |
| M23 | iter: the halving stopped at 2 | P1 201, P4 161, P5 285, P6 201 |
| M25 | iter: only the first bit compared | P1 220, P6 220 |
| M29 | solution: the numbers capped at 7 | P1 297, P2 293, P3 247, P4 217, P5 366, P6 297 |
| M31 | solution: a zero recorded as a one | P1 85, P4 105, P5 67, P6 85 |

P1 and P6 kill all seventeen, P4 fourteen, P5 thirteen, P2 and P3
three each.

P2 was first "each query's two numbers swapped: the same answer". XOR
does not care about the order, and neither did any of the thirty-one
edits, so it killed none; it was replaced and every edit run again. One
of the first edits was replaced, surviving: the template's substrings
capped at 4 bits, which no query below 16 can tell from 30. It became
M28.

Fourteen are not kept, and none survives. Three fail exactly as a kept
edit: the text arm's digits not reversed (M8, as M22), and the end one
short in the recursive arm and the place one later in the iter arm
(M21, M24, as M9). Four fail in pairs: a later place written over an
earlier in the ★ and template arms (M2, M27), and the second number
read for the first in the naive arm and taken twice in the template
(M15, M30). The other seven (M3, M4, M11, M13, M19, M26, M28) fail in
ways of their own and are left out only because each arm keeps three
and the template two.

## Verification

Every arm prints the same output as `subs.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.4 to 3.0 s, except the naive arm at 9 s, and
the differential 1.5 s; under `karac __mir-llvm-asan` the arms take 0.5
to 1.5 s and the differential 0.9 s.

## Benchmarks

The bench builds 20 strings of 5000 random bits once from its own
generator, then makes 10 passes. Each pass flips one bit of every string
(picked by the generator), then asks every string, starting at an offset
the checksum so far picks, 100 queries of numbers below 2^20, and folds
each answer plus the pass into the checksum. The bench uses the ★ arm
in all five languages: Rust's `HashMap`, Go's `map`, Python's `dict`,
and in C an open-addressing table cleared between strings by a
generation stamp. Every implementation prints `10 passes over 20
strings of 5000 bits: checksum 829197909`.

BENCHTAB
