# 2609. Find the Longest Balanced Substring of a Binary String

You are given a binary string `s` of zeros and ones. A substring of
`s` is balanced if all zeros come before the ones and the number of
zeros equals the number of ones inside it. The empty substring is
balanced. Return the length of the longest balanced substring of `s`.

```
s = "01000111"  ->  6
s = "00111"     ->  4
s = "111"       ->  0
```

**Constraints:** `1 <= s.length <= 50`; `'0' <= s[i] <= '1'`.

## Approaches

| file | mechanism |
|---|---|
| `balanced.kara` ★ | a balanced substring is some zeros then as many ones, so it sits where a run of zeros meets the run of ones after it, and the longest one there is twice the shorter run. One pass keeps the length of the last run of zeros and of the ones after it. O(n) |
| `balanced_runs.kara` | runs: the string is cut into its runs, each a digit and a length, and every run of zeros followed by a run of ones gives twice the shorter. O(n) |
| `balanced_naive.kara` | every substring checked: its length even, its first half all zeros and its second half all ones. O(n^3) |
| `balanced_rec.kara` | recursion: from a place, the zeros there and the ones after them are counted by a recursion over the digits, and the search goes on from the first zero after those ones. Depth: the length of the longest run, and the number of runs of zeros |
| `balanced_iter.kara` | iterators: every place where a 0 is followed by a 1 is the middle of the best piece around it; `take_while` counts the zeros back and the ones on, and `filter`, `map` and `max` keep twice the shorter |
| `balanced_solution.kara` | LeetCode's Rust template: `String` in, `i32` out, `as_bytes()`, byte literals `b'0'` and `b'1'`, `&&` and a `while` over the runs; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's three examples and five
more (one digit, ones before zeros, two balanced pieces of different
sizes, a piece inside longer runs, and 25 zeros and 25 ones, the
longest string the statement allows), then 2000 random strings of 1 to
16 digits and 3 of 50 digits in runs of 1 to 8, as a total of the
answers and a checksum. `balanced.py` mirrors the ★ arm and its output
is byte-identical. The mirror was checked against a brute force that
tries every substring and keeps it when it is some zeros and then as
many ones, on 20000 random strings of 1 to 14 digits, and the two
agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `s.as_bytes()`, `&&` twice, `struct Solution;`,
and a `Solution::` call on `s.clone()` cast with `as i64`. `check`
first reports 4 errors (the two `&&`, the struct and the `::` path)
and `karac fix` carries the arm in one call, reporting 10 edits:
`and` for `&&`, the struct's braces, `.` for `::`, and, once those
parse, `bytes()` for `as_bytes()`, `: i32` on `ans`, `zeros` and
`ones` so the `i32` result is kept, and the `clone()` and the cast
dropped from the adapter, as a borrowed `String` passes as it is and an
`i32` widens to `i64`. The byte literals `b'0'` and `b'1'` stand. A
second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every substring, the empty one included, kept when no 1 comes
before a 0 in it and it holds as many zeros as ones, and the longest
kept. It checks 400 random strings of 1 to 10 digits, all drawn before
any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the string reversed with every digit flipped: the same answer |
| P3 | a 1 put before the string and a 0 after it: the same answer |
| P4 | every digit written twice: twice the answer |
| P5 | a 1, then a + 1 zeros and a + 1 ones, added at the end for an answer a: 2a + 2 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 strings, total 698: checksum 973825933,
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
| M1 | ★: a run of ones never ending the count | P1 149, P2 81, P3 76, P5 357, P6 149 |
| M2 | ★: the ones kept when the zeros start again | P1 67, P2 112, P3 58, P5 22, P6 67 |
| M3 | ★: twice the longer run | P1 294, P2 147, P3 185, P5 25, P6 294 |
| M7 | runs: a run of ones then zeros counted | P1 74, P3 174, P6 74 |
| M8 | runs: the first pair of runs skipped | P1 94, P2 91, P3 94, P6 94 |
| M9 | runs: every run of length 1 | P1 64, P4 272, P5 272, P6 64 |
| M12 | naive: odd lengths let through | P1 182, P2 253, P3 40, P4 182, P6 182 |
| M13 | naive: the middle digit wanted as 0 | P1 222, P2 250, P3 73, P4 357, P5 400, P6 222 |
| M14 | naive: no piece ending at the last digit | P1 68, P2 97, P3 68, P4 68, P5 287, P6 68 |
| M17 | rec: the rest never searched | P1 123, P2 143, P3 160, P5 360, P6 123 |
| M18 | rec: each digit of a run counted twice | P1 259, P2 128, P3 104, P5 400, P6 259 |
| M19 | rec: both runs counted whole | P1 327, P3 162, P6 327 |
| M23 | iter: the zeros counted from the start | P1 128, P2 141, P3 160, P5 350, P6 128 |
| M24 | iter: the first place never a middle | P1 42, P2 67, P3 42, P4 42, P6 42 |
| M25 | iter: the shortest piece kept | P1 29, P5 272, P6 29 |
| M27 | solution: the ones counted from 1 | P1 193, P2 253, P3 43, P4 193, P6 193 |
| M31 | solution: each 1 counted twice | P1 108, P2 170, P5 42, P6 108 |

P1 and P6 kill all seventeen, P3 fourteen, P2 thirteen, P5 eleven and
P4 six.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept.
Four pairs fail with the same counts, and at most one of each is kept:
a zero counted twice in the ★ and template arms (M4, M29); the shorter
run not doubled and every digit in one run (M5, M11), which answer half
or 0 on the same strings; odd lengths let through and one zero too many
allowed (M12, M28), which both accept a piece with one zero more than
its ones; and no piece answered 2 and the answer starting at 2 (M26,
M30). Seven more fail in ways of their own but would give their arm a
fourth: the count reset after a 0 (M6), the last pair of runs kept, not
the best (M10), every substring counted balanced and the last digit
never checked (M15, M16), each run counted of the other digit and the
first digit skipped (M20, M21), and the ones counted from one past the
middle (M22).

Three edits were replaced before the final run because they survived
it by changing nothing: the rec arm's last digit never searched from,
and the template's last digit never starting a run (a lone last digit
cannot hold a piece), and the iter arm's every 1 taken as a middle (a 1
that follows a 1 has no zeros before it, so it adds a piece of 0).
Their places went to M20, M22 and M29.

## Verification

Every arm prints the same output as `balanced.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and
`karac __mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no
error. `karac run` and a `karac build` binary print the same output
for every arm and the differential. `karac check --output=json` reports
nothing on any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.31 to 0.56 s under every lane (compile included where there is one),
and the differential 0.53 to 0.67 s.

## Benchmarks

The bench builds 200000 digits in runs of 1 to 20 once from its own
generator, then makes 100 passes, each flipping 10 digits the generator
picks, making the string and asking for the longest balanced piece, and
folds every answer plus the pass into the checksum. It uses the ★ arm's
one pass in all five languages, over `chars()` in Kāra and Rust, a
NUL-terminated copy in C, the string's bytes in Go and its characters in
Python. Every implementation prints `100 passes over 200000 digits:
checksum 612515821`, under both a `KARAC_AUTO_PAR=0` build and a
default one.

BENCHTAB
