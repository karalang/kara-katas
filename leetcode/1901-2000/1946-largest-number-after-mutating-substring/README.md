# 1946. Largest Number After Mutating Substring

You are given a string `num`, which represents a large integer. You are
also given a 0-indexed integer array `change` of length `10` that maps
each digit `d` to digit `change[d]`. More formally, digit `d` maps to
digit `change[d]`. You may choose to mutate a single substring of `num`.
To mutate a substring, replace each digit `num[i]` with the digit it
maps to in `change` (i.e. replace `num[i]` with `change[num[i]]`).
Return a string representing the largest possible integer after mutating
(or choosing not to) a single substring of `num`. A substring is a
contiguous sequence of characters within the string.

```
num = "132", change = [9,8,5,0,3,6,4,2,6,8]  ->  "832"
num = "021", change = [9,4,3,5,7,2,1,9,0,6]  ->  "934"
num = "5", change = [1,4,7,5,3,2,5,6,9,4]    ->  "5"
```

**Constraints:** `1 <= num.length <= 10^5`; `num` consists of only
digits `0-9`; `change.length == 10`, `0 <= change[d] <= 9`.

The arms are `fn maximum_number(num: String, change: Vec[i64]) ->
String`.

## Approaches

| file | mechanism |
|---|---|
| `maximum_number.kara` ★ | one pass over the characters: the substring opens at the first digit `change` raises, runs on through the digits it raises or keeps, and closes for good at the first one it would lower; the digits inside are mapped, the rest copied. O(n) |
| `maximum_number_bytes.kara` | the digits as a `Vec` of bytes: one scan past the digits `change` does not raise, a second changing them in place while `change` does not lower them, and the bytes read back with `String.from_utf8`. O(n) |
| `maximum_number_slices.kara` | the substring's two ends found by `find` over the indexes, and the answer built from three slices of `num`, the middle one mapped through `change`. O(n) |
| `maximum_number_fold.kara` | a `fold` over the characters carrying the answer so far and an `enum` stage, `Before`, `Inside` or `After`, that only moves forward; the digits read `Inside` are mapped. O(n) |
| `maximum_number_solution.kara` | a Rust solution as LeetCode's Rust users write it (`num.into_bytes()`, two `while` scans over the bytes, and `String::from_utf8`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`832 934
5`); five edges, `change` the identity, every digit raised, a raise
closed by the next digit lowered, digits `change` keeps inside the
substring, and only the last digit raised (`12345 999 4941 2525 335`);
the constraints' most, 10^5 random digits under a random `change` and
10^5 nines under a `change` that lowers only 9, each answer folded to a
checksum (`the most: 966540435 619179412`); and 3000 random cases of 1
to 10 digits from 0 to 4 under a random `change` (`3000 random cases:
checksum 909452345`). `maximum_number.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every substring
mutated and the largest result kept, agrees with it on every case. Every
arm gives the same output under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`.

The Mend loop: the ★ and bytes arms check clean as first written. The
harness took five machine fixes, three `vec![..]` to the list literal
and one to `Vec.filled`, and an `as i64` on a `u8` that widens itself
dropped (W0310); the `.to_vec()` the first draft had on `vec![9; 10]`
was then taken off `Vec.filled(10, 9)` by hand. The slices arm took one,
its `.collect()` of the mapped digits' `String`s into one `String`,
which `String` cannot collect, made
`Vec[String].from_iter(...).join("")` as the error suggests (E0200). The
fold arm's `let (mut out, stage) = acc;`, Rust's spelling, is refused
(E0001) and made `let mut (out, stage) = acc;`, which `karac fix` counts
as 2 fixes. The Rust solution takes 10 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `Vec<i32>` to `Vec[i32]`;
`num.into_bytes()` to `num.bytes().to_vec()`; `String::from_utf8` and
`Solution::maximum_number` to `String.from_utf8` and
`Solution.maximum_number`; and `&&` to `and`. Every arm's output matches
on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every substring mutated, and none, and the largest of these
numbers, all of one length, taken as the largest string. It runs 2000
random cases drawn as the harness's random ones are. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the answer has `num`'s length, differs from it on one run of places at most, a place `change` maps to itself allowed inside the run unchanged, and each changed digit is the one `change` maps it to |
| P3 | a digit `change` keeps or lowers, put in front, stays as it is and changes nothing behind it |
| P4 | the same digit put at the end stays as it is and changes nothing before it |
| P5 | the answer is no smaller than `num`, nor than `num` with any one digit mapped alone |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 18836521,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the substring opened at a digit `change` keeps | P1 32, P3 67, P5 32, P6 128 |
| M2 | ★: the substring closed at a digit `change` keeps | P1 232, P6 928 |
| M3 | bytes: the first scan stopped at a digit `change` keeps | P1 32, P3 67, P5 32, P6 32 |
| M4 | bytes: the second scan stopped at a digit `change` keeps | P1 232, P6 232 |
| M5 | slices: the end found at a digit `change` keeps | P1 232, P6 232 |
| M6 | slices: the first digit never the start | P1 1359, P3 1359, P5 1359, P6 1359 |
| M7 | fold: `Before` left at a digit `change` keeps | P1 32, P3 67, P5 32, P6 32 |
| M8 | fold: a second run opened after `After` | P1 617, P2 617, P6 617 |
| M9 | solution: the last digit never changed | P1 939, P4 939, P5 200, P6 939 |
| M10 | solution: the first digit never changed | P1 1359, P3 1359, P5 1359, P6 1359 |

## Benchmarks

The bench draws ten strings of 10^5 random digits and ten random
`change` lists once, and makes 300 calls of the ★ arm, each on the
string and list the checksum so far picks, every digit of the answer
folded into the checksum. Every implementation makes one pass and builds
a fresh answer: Rust a `String` with its capacity reserved, C a
`malloc`'d buffer freed after each call, Go a `strings.Builder` grown to
the length. Every implementation prints `300 calls: checksum 763882563`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.23 s against Rust's 0.43 s (0.43 s with
overflow checks on), C's 0.26 s and Go's 0.53 s; Python takes 6.9 s.
