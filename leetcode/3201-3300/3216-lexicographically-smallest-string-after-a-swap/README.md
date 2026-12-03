# 3216. Lexicographically Smallest String After a Swap

Given a string `s` containing only digits, return the lexicographically
smallest string that can be obtained after swapping **adjacent** digits
in `s` with the same **parity** at most **once**. Digits have the same
parity if both are odd or both are even. For example, 5 and 9, as well
as 2 and 4, have the same parity, while 6 and 9 do not.

```
s = "45320"  ->  "43520"
s = "001"    ->  "001"
```

**Constraints:** `2 <= s.length <= 100`, `s` consists only of digits.

## Approaches

A swap of neighbours `a > b` makes the string smaller at their position
and leaves everything before it alone, so the earliest such pair of the
same parity is the one to swap, and none when no pair falls. The arms
differ in how they find it, or whether they look for it at all.

| file | mechanism |
|---|---|
| `swap.kara` ★ | the digits collected into a `Vec[char]`, read with `to_digit(10)`, the first falling pair of the same parity swapped with `swap` and the loop left with `break`. O(n) |
| `swap_every.kara` | no reasoning about which pair: the string itself and every string one allowed swap away, each built in full, the smallest kept by `String` comparison. O(n^2) |
| `swap_bytes.kara` | the ASCII bytes, whose parity is the digit's, compared directly with `(a ^ b) & 1 == 0`, swapped by hand in a `Vec[u8]` and turned back with `String.from_utf8`. O(n) |
| `swap_windows.kara` | the digits as `Vec[u32]`, the first falling same-parity window found with `windows(2)` and `position`, swapped, and spelled back with `char.from_digit`. O(n) |
| `swap_solution.kara` | a Rust solution as LeetCode's Rust users write it: `cs[i] as u8` compared with `a % 2 == b % 2`, `cs.swap(i, i + 1)` and `cs.into_iter().collect()`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 4 lines: LeetCode's two examples and four
more (an even pair that falls, an odd pair that falls, digits already
rising, and a fall only between digits of different parity); 100
digits, the constraints' most, drawn from all ten, and 98 zeros then
`86`, whose only fall is at the very end; then 3000 random strings of 2
to 100 digits from 2 to 10 neighbouring digits, each answer digested
and folded into a checksum. `swap.py` mirrors the ★ arm, and its output
is byte-identical.

```
[43520, 001, 02, 79, 13579, 21]
3729246834048255647891939501820545261606212499915439427104721798643737288736553505408361519508019465
0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000068
3000 random strings: digest sum 1502507, checksum 920363728
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the string with no swap and every string one swap of
neighbouring digits of the same parity away, the smallest found by
comparing digit by digit. It draws 2000 random strings of 2 to 10
digits from 2 to 10 neighbouring digits, all before any arm answers.

| | property |
|---|---|
| P1 | the string is the literal reading's |
| P2 | `s` itself, or `s` with one pair of same-parity neighbours swapped |
| P3 | no larger than `s` |
| P4 | the same digits, in some order |
| P5 | a 9 appended to `s`: the answer with a 9 appended |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, digest sum 998488: checksum
653883746, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: every falling pair swapped, not the first | P1 497, P2 497, P6 497 |
| M2 | ★: the first rising pair swapped | P1 1345, P3 1036, P5 423, P6 1345 |
| M3 | every: only pairs of different parity tried | P1 1743, P2 1438, P6 1743 |
| M4 | every: the largest candidate kept | P1 1345, P3 1036, P5 423, P6 1345 |
| M5 | bytes: parity read off the second bit | P1 1273, P2 852, P6 1273 |
| M6 | bytes: swapping on past the first fall | P1 497, P2 497, P6 497 |
| M7 | windows: the first fall of different parity | P1 1743, P2 1438, P6 1743 |
| M8 | windows: an equal pair taken as a fall | P1 297, P6 297 |
| M9 | solution: parity taken mod 3 | P1 1133, P2 479, P6 1133 |
| M10 | solution: the first pair never looked at | P1 296, P6 296 |

## Benchmarks

The bench runs the ★ arm on 1000 strings of 100 digits, the
constraints' most, each from 2 to 10 neighbouring digits; all drawn
before any is answered, each answered 1200 rounds over, one digit of
each answer folded into the checksum, in all five languages. Every
implementation prints `1000 strings of 100 digits, 1200 rounds: digit
sum 63071436, checksum 826996827`.

BENCHTAB

## Verification

All five arms print the same output as `swap.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★, every and bytes arms checked clean as written: `to_digit(10)`
on a `char`, `Vec.swap`, `String` comparison with `<`, a `Vec[u8]`
from `s.bytes().to_vec()` and back through `String.from_utf8`. The
windows arm drew two errors. `digits.windows(2).position(..)` is E0236,
since `windows` returns a `Vec`; `karac fix` added `.into_iter()`.
`char.from_digit(d, 10)`, with `d` a `ref u32` from `digits.iter()`, is
E0200 "expects a digit of type `u32`, got `ref u32` (cast with `as
u32`)" with no machine fix, though a function of the program's own
taking a `u32` accepts the same `d`; following the advice,
`char.from_digit(d as u32, 10)` checks but warns that the cast is
redundant, and `karac fix` then removes it, bringing the error back.
The arm writes `*d`. The harness's own `char.from_digit` call took an
`i64` digit and drew the same E0200, answered with `as u32`.

LeetCode's Rust solution, with the glue, took one `karac fix` run,
which reported 9 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<char>` became `Vec[char]`; `cs[i] as u8`
became `cs[i] as u32 as u8`, a `char` reaching `u8` through its code
point; `&&` became `and`; and in the glue `&String` became `ref
String`, the `s.clone()` passed to the solution became `s`, and
`Solution::` became `Solution.`. `cs.into_iter().collect()` into a
`String` passed as written.
