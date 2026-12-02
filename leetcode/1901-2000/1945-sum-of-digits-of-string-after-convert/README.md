# 1945. Sum of Digits of String After Convert

You are given a string `s` consisting of lowercase English letters, and
an integer `k`. Your task is to convert the string into an integer by a
special process, and then transform it by summing its digits repeatedly
`k` times. More specifically, perform the following steps: convert `s`
into an integer by replacing each letter with its position in the
alphabet (replace `'a'` with `1`, `'b'` with `2`, ..., `'z'` with `26`);
transform the integer by replacing it with the sum of its digits; repeat
the transform operation `k` times in total. For example, if `s = "zbax"`
and `k = 2`, the resulting integer is `8`: `"zbax"` converts to
`262124`, the first transform gives `2 + 6 + 2 + 1 + 2 + 4 = 17`, and
the second `1 + 7 = 8`. Return the resulting integer after performing
the operations.

```
s = "iiii", k = 1      ->  36
s = "leetcode", k = 2  ->  6
s = "zbax", k = 2      ->  8
```

**Constraints:** `1 <= s.length <= 100`, `1 <= k <= 10`; `s` consists of
lowercase English letters.

The arms are `fn get_lucky(s: String, k: i64) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `get_lucky.kara` ★ | the first transform taken straight from the letters, each position `p` giving its digits `p / 10 + p % 10`, so the long number is never written; then `k - 1` more digit sums by `% 10` and `/ 10`. O(n + k) |
| `get_lucky_string.kara` | the statement as written: the positions written out as one string of digits, each transform the sum of its digits written out again, and the last string parsed. O(n + k) |
| `get_lucky_fold.kara` | the first transform a `map` and `sum` over the letters' bytes, the rest a `fold` over `1..k` of a recursive digit sum. O(n + k) |
| `get_lucky_digits.kara` | the digits kept in a `Vec`, high digit first, each transform replacing it by the digits of its sum, and the last `Vec` read back as a number. O(n + k) |
| `get_lucky_solution.kara` | a Rust solution as LeetCode's Rust users write it (the positions `collect`ed into a `String`, each transform a `map` of `to_digit` and `sum`, written back with `to_string`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`36 6 8`);
five edges, `a` once, `z` once and ten times, `j`, whose 10 sums to 1,
and `tt`, whose positions hold zeros (`1 8 8 1 4`); the constraints'
most, 100 letters `z` with `k` 1, 2 and 10, and 100 random letters with
each `k` from 1 to 10 folded to a checksum (`the most: 800 8 8, checksum
13306180512727025`); and 3000 random cases of 1 to 10 letters and `k`
from 1 to 10 (`3000 random cases: checksum 573907829`). `get_lucky.py`
mirrors the ★ arm, and its output is byte-identical; Python's literal
reading, the number built whole and its digits summed `k` times, agrees
with it on every case. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★ and digits arms and the harness check clean as
first written. The string arm took two machine fixes: an `as i64` on
`to_digit`'s `u32`, which widens itself, dropped (W0310), and
`digits.parse().unwrap()`, which says nothing of what to parse to, made
`i64.parse(digits).unwrap()`. The fold arm took one, an `as i64` on a
`u8` handed to an `i64` parameter dropped (W0310). The Rust solution
takes 4 fixes by `karac fix`'s count, and its diff is: `struct Solution
{}` added; `c as u8` on a `char` to `c as u32 as u8`, since a `char`
reaches a narrow integer only through `u32`; the `.collect()` of
`String`s into one `String` to `Vec[String].from_iter(...).join("")`;
and the adapter's `as i64` on the `i32` answer dropped. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the positions written out as one string of digits, and that
string's digits summed and written out again `k` times. It runs 2000
random cases of 1 to 10 letters and `k` from 1 to 10. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the letters in reverse order give the same answer, as the same digits are summed |
| P3 | one more transform gives the digit sum of this answer |
| P4 | the string twice over, with `k` of 1, gives twice the first sum |
| P5 | the answer is positive, no larger than the first sum, and, as a digit sum keeps the remainder by 9, has its remainder |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 178393129,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Two first
edits were replaced, and the table holds the second edit tried in their
place: the string arm's one transform fewer, which with `k` of 1 leaves
the whole string of positions to parse, overflows `i64` and so fails by
a crash; and the fold arm's digit sum taken as `n % 10 + n / 10`, which
equals the digit sum below 100, and no drawn first sum reaches 100.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each position summed whole, not by its digits | P1 245, P6 980 |
| M2 | ★: one transform fewer | P1 199, P3 163, P6 796 |
| M3 | string: each sum cut to its last digit | P1 1709, P4 1019, P5 183, P6 1709 |
| M4 | string: each position written one less, `a` as 0 | P1 1805, P5 6, P6 1805 |
| M5 | fold: 10 taken as its own digit sum | P1 245, P3 219, P6 245 |
| M6 | fold: one transform more | P1 205, P4 1164, P6 205 |
| M7 | digits: 10 kept as one digit | P1 412, P5 12, P6 412 |
| M8 | digits: the sum's digits gathered low digit first | P1 180, P3 28, P4 1164, P6 180 |
| M9 | solution: one transform fewer | P1 394, P3 195, P5 2000, P6 394 |
| M10 | solution: each position written one less | P1 1805, P5 6, P6 1805 |

## Benchmarks

The bench draws ten random strings of 100 letters once, and makes 10^6
calls of the ★ arm, each on the string and `k` from 1 to 10 the checksum
so far picks. Every implementation walks the letters' bytes the same
way. Every implementation prints `1000000 calls: checksum 282730805`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.18 s against Rust's 0.14 s (0.16 s with overflow checks
on), C's 0.15 s and Go's 0.19 s; Python takes 6.9 s.
