# 1880. Check if Word Equals Summation of Two Words

The letter value of a letter is its position in the alphabet starting
from 0 (`'a' -> 0`, `'b' -> 1`, and so on). The numerical value of some
string of lowercase English letters `s` is the concatenation of the
letter values of each letter in `s`, which is then converted into an
integer. For example, if `s = "acb"`, we concatenate each letter's
letter value, resulting in `"021"`, and the numerical value is `21`. You
are given three strings `firstWord`, `secondWord` and `targetWord`, each
consisting of lowercase English letters `'a'` through `'j'` inclusive.
Return `true` if the summation of the numerical values of `firstWord`
and `secondWord` equals the numerical value of `targetWord`, or `false`
otherwise.

```
firstWord = "acb", secondWord = "cba", targetWord = "cdb"     ->  true
firstWord = "aaa", secondWord = "a",   targetWord = "aab"     ->  false
firstWord = "aaa", secondWord = "a",   targetWord = "aaaa"    ->  true
```

**Constraints:** `1 <= firstWord.length, secondWord.length,
targetWord.length <= 8`, each consists of lowercase English letters from
`'a'` to `'j'` inclusive.

The arms are `fn is_sum_equal(first_word: String, second_word: String,
target_word: String) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `is_sum_equal.kara` ★ | each word's number built a digit at a time from its bytes, and the sum compared. O(n) |
| `is_sum_equal_parse.kara` | each letter mapped to its digit's character, and the digits parsed as an `i64`. O(n) |
| `is_sum_equal_columns.kara` | column addition from the right with a carry, the target's digit checked in each column, never building a number. O(n) |
| `is_sum_equal_fold.kara` | each word's number by a `fold` over its characters, in a closure. O(n) |
| `is_sum_equal_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `fold` over the bytes in a `fn` nested in the method), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`true
false true`); four edges, one letter each, a carry out of every column,
the same sum with the carry left off the target, and leading `a`s on
every word (`true true false true`); the constraints' most, eight
letters each, with the largest sum and with a carry the target cannot
hold (`the most: false true false`); and 3000 random cases of 1 to 8
letters each, the target the true sum spelled back half of the time
(`3000 random cases: 1487 equal, checksum 808696085`). `is_sum_equal.py`
mirrors the ★ arm, and its output is byte-identical; Python's
`str.translate` to digits and `int` agree with it on 3000 more random
cases. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the columns and fold arms check clean as first written.
Check refused the harness's `c as u8` on a `char`
(`E_CHAR_AS_NARROW_INT`), as a `char` does not fit in 8 bits, and `karac
fix` wrote `c as u32 as u8`; the parse arm made the same cast, fixed the
same way, and parsed with Rust's turbofish, `digits.parse::[i64]()`,
which `karac fix` rewrote as `i64.parse(digits)`. The ★ arm and the
harness took `(b - b'a') as i64` on a `u8`, and check warned that the
cast is unneeded, as a `u8` widens to an `i64` by itself; `karac fix`
dropped it. With each arm checked beside the harness, `karac fix`
applied 3 fixes to the ★ arm's file, 5 to the parse arm's, and 2 to each
of the other two, those 2 being the harness's. The Rust solution takes
10 fixes by `karac fix`'s count, and its diff is: the nested `fn val(s:
&str) -> i32` moved out of the method to the top, as `fn val(s: Str) ->
i32`; `s.bytes().fold(..)` to `s.bytes().iter().fold(..)`, as `bytes`
gives a `Vec`; its `as i32` dropped; `val(&first_word)` to
`val(first_word)`, three times; `struct Solution {}` added; and in the
harness, `Solution::` to `Solution.`. Every arm's output matches on the
first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each letter's place in `"abcdefghij"` found by `find`, the
places written out one after another as digits, and the digits read as a
number. It runs 2000 random cases of 1 to 7 letters each, the target the
true sum spelled back half of the time; seven letters, so that a letter
added to a word keeps it within the constraints, though a target spelled
back from a sum and then lengthened can reach nine. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the two words added in either order |
| P3 | a leading `a` on the first word and on the target is a leading zero, and changes nothing |
| P4 | the true sum spelled back is equal, and one more is not |
| P5 | a `b` after both words and a `c` after the target shift every number a place, adding 1 + 1 = 2, and keep the answer |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 408206650, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: each word read in base 9, not 10 | P1 745, P4 1577, P6 2980 |
| M2 | ★: a sum no more than the target taken as equal | P1 309, P4 2000, P6 1236 |
| M3 | parse: each word's digits read backwards | P1 934, P3 40, P4 1903, P5 28, P6 934 |
| M4 | parse: the comparison turned around | P1 2000, P4 2000, P6 2000 |
| M5 | columns: every carry dropped | P1 745, P4 1504, P6 745 |
| M6 | columns: the ones column never checked | P1 1, P4 1802, P5 1, P6 1 |
| M7 | fold: each letter read one lower, `a` as -1 | P1 985, P4 2000, P6 985 |
| M8 | fold: the two words multiplied, not added | P1 986, P4 2000, P5 1, P6 986 |
| M9 | solution: each letter read as half its digit | P1 816, P4 1776, P5 171, P6 816 |
| M10 | solution: the second word taken as the sum of the first and the target | P1 964, P2 36, P4 1966, P5 21, P6 964 |

## Benchmarks

The bench builds 1000 triples of words of 1 to 8 letters once, the
target the true sum spelled back half of the time, and makes 10^7 calls
of the ★ arm, each call's triple drawn from the checksum so far. Each
call is handed the words themselves, not copies. As first written it was
refused once: `let w = triples[..]` moves a `Vec[String]` out of an
index, and `karac fix` borrowed it as `ref triples[..]`, its 1 fix.
Every implementation prints `10000000 calls: checksum 88112999`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.66 s against Rust's 0.61 s (0.60 s with overflow checks
on), C's 0.49 s and Go's 0.58 s; Python takes 13.2 s.
