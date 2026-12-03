# 3260. Find the Largest Palindrome Divisible by K

You are given two positive integers `n` and `k`. An integer `x` is
called **k-palindromic** if `x` is a palindrome and `x` is divisible by
`k`. Return the **largest** integer having `n` digits (as a string) that
is k-palindromic. Note that the integer must not have leading zeros.

```
n = 3, k = 5  ->  "595"
n = 1, k = 4  ->  "8"
n = 5, k = 6  ->  "89898"
```

**Constraints:** `1 <= n <= 10^5`, `1 <= k <= 9`.

## Approaches

A palindrome is fixed by its `(n + 1) / 2` digit pairs: the digit at
`i` and its mirror at `n - 1 - i`, worth `(10^i + 10^(n-1-i)) mod k`
for each unit of the digit, or `10^i` alone for the middle digit of an
odd length. The largest palindrome is the one whose pair digits,
outermost first, are largest.

| file | mechanism |
|---|---|
| `palindrome.kara` ★ | a greedy, outermost pair first, over a table `reach[i][r]`: the pairs from `i` inward can sum to `r` mod `k`. Each pair takes the largest digit that leaves the rest a reachable remainder. O(n k) |
| `palindrome_cases.kara` | `k`'s divisibility rule: all 9s for 1, 3 and 9; 8s at the last one, two or three places at both ends for 2, 4 and 8; 5 at the ends for 5; and for 6 and 7 the middle digit (or the middle two) the largest that makes the whole divisible, tried from 9 down. O(n) |
| `palindrome_mask.kara` | the ★ greedy with each table row packed into the low `k` bits of one integer, a row the union of ten rotations of the row inside it, and the second half built by mirroring the first. O(n k) |
| `palindrome_ranks.kara` | a forward dynamic program, outermost pair first: for each remainder only the largest choice of digits reaching it, ranked against the others, so a longer choice compares by its parent's rank and then its new digit; parent links lead back from remainder 0. O(n k log k) |
| `palindrome_solution.kara` | a Rust solution as LeetCode's Rust users write it: `can[i][j]`, the remainder `j` after the first `i` pairs can still finish at 0, and the answer built as a `vec![b'0'; n]` turned into a string with `String::from_utf8`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 12 lines: LeetCode's three examples on one
line; every `k` from 1 to 9 for each length from 1 to 8, one line a
length; every `k` at 100000 and 99999 digits, the constraints' most,
each answer folded to a hash; then 3000 random lengths from 1 to 60
with `k` from 1 to 9, folded into a count of 9s and a checksum.
`palindrome.py` mirrors the ★ arm, and its output is byte-identical.

```
595 8 89898
9 8 9 8 5 6 7 8 9
99 88 99 88 55 66 77 88 99
999 898 999 888 595 888 959 888 999
9999 8998 9999 8888 5995 8778 9779 8888 9999
99999 89998 99999 88988 59995 89898 99799 88888 99999
999999 899998 999999 889988 599995 897798 999999 888888 999999
9999999 8999998 9999999 8899988 5999995 8998998 9994999 8889888 9999999
99999999 89999998 99999999 88999988 59999995 89977998 99944999 88899888 99999999
100000: [565395439, 112340926, 565395439, 376057938, 753177401, 577565281, 30619787, 423855412, 565395439]
99999: [34850347, 298567489, 34850347, 346381993, 89718908, 493511522, 814626479, 690241282, 34850347]
3000 random lengths: 86064 nines, checksum 160421563
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every palindrome of `n` digits, largest first, built
from its first half counting down, until one divides by `k`. It runs
every `n` from 1 to 12 with every `k` from 1 to 9, 108 cases.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | `n` digits, no leading 0, and the same read backwards |
| P3 | it divides by `k` |
| P4 | no smaller than the answer for any multiple of `k` up to 9 |
| P5 | the next palindrome above it, if it still has `n` digits, does not divide by `k` |
| P6 | each arm agrees with at least three of the other four |

It prints `108 lengths and divisors: checksum 937138683, 3240 checks
over 5 arms: 0 failures` under every lane in Verification. A Python
reading of the same cases, counting the first half down, gives the
same checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the middle digit of an odd length weighed twice | P1 13, P3 13, P5 5, P6 13 |
| M2 | ★: the front digit of each pair always 9 | P1 59, P2 59, P3 13, P6 59 |
| M3 | cases: only the last digit made 8 for k = 4 | P1 10, P3 10, P6 10 |
| M4 | cases: the middle never tried as 9 | P1 2, P6 2 |
| M5 | mask: the middle digit always dropped from the mirror | P1 54, P2 54, P3 9, P5 8, P6 54 |
| M6 | mask: each digit written as its complement to 9 | P1 108, P2 46, P3 70, P4 44, P5 16, P6 108 |
| M7 | ranks: the choices ranked smallest best | P1 58, P6 58 |
| M8 | ranks: the empty choice started at remainder 1 | P1 96, P3 96, P5 17, P6 96 |
| M9 | solution: the mirror digit always 9 | P1 70, P2 59, P3 70, P6 70 |
| M10 | solution: each pair's digit tried smallest first | P1 108, P2 108, P5 12, P6 108 |

## Benchmarks

The bench runs the ★ arm for every `k` from 1 to 9 at 100000 digits,
the constraints' most, and at the three lengths below it, in all five
languages. Each language builds the answer from one small string per
digit, joined, as the Kāra arm does. Every implementation prints `9
divisors at 4 lengths: 3599870 nines, checksum 300255424`.

BENCHTAB

## Verification

All five arms print the same output as `palindrome.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm's last line, as I first wrote it, mixed in a Rust turbofish:
`digits.iter().map(|d|
d.to_string()).collect::[Vec[String]]().join("")`. `karac check` refused
it with E0001, explaining that Kāra has no call-site type arguments and
that a `collect` whose result is the receiver of a further call names
its collection first, and `karac fix` rewrote it to
`Vec[String].from_iter(digits.iter().map(|d| d.to_string())).join("")`.
The ranks arm's last line, `digits.iter().map(|d| char.from_digit(d,
10).unwrap()).collect()`, was refused with E0200: `char.from_digit`
takes a `u32` digit, and the message said to cast with `as u32`. A
narrowing cast has no machine-applicable fix, since every narrowing
coercion in Kāra needs an explicit `as`, so I applied the advice by
hand: `char.from_digit(d as u32, 10)`. The cases and mask arms checked
clean as written, among them the mask arm's `weight` closure over a
captured `Vec`, the shifts and masks of `rotate`, and `half + mirror` on
two `String`s.

The differential first parsed its answers with `g.parse_i64()`, which
E0236 refused, naming the Kāra form `i64.parse(s)`; `karac fix` had no
edit for it, so I rewrote the three call sites by hand. That missing fix
is held as a finding for the compiler.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 11 fixes; a second run found nothing left. `struct Solution {}`
was added; `n as usize` and `k as usize` became `as i64`; `vec![1usize;
n]` became `Vec.filled(n, 1)`; the closure's `|i: usize|` became `|i:
i64|`; `vec![vec![false; k]; m + 1]` and `vec![b'0'; n]` became nested
`Vec.filled` calls; `String::from_utf8` became `String.from_utf8`; and
in the glue `Solution::` became `Solution.`. The byte arithmetic `b'0' +
d as u8`, `ans[n - 1 - i] = ans[i]`, and
`String.from_utf8(ans).unwrap()` passed as written.
