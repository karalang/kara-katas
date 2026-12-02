# 2566. Maximum Difference by Remapping a Digit

You are given an integer `num`. Danny Mittal will sneakily remap one of
the 10 possible digits (0 to 9) to another digit. Return the difference
between the maximum and minimum values Danny can make by remapping
exactly one digit in `num`. Remapping a digit `d1` to `d2` replaces
every occurrence of `d1` in `num` with `d2`; `d1` may equal `d2`, and
the two remaps (for the maximum and the minimum) may differ. The result
may have leading zeros.

```
num = 11891  ->  99009    99899 - 890
num = 90     ->  99       99 - 0
```

**Constraints:** `1 <= num <= 10^8`.

## Approaches

| file | mechanism |
|---|---|
| `remap.kara` ★ | the largest remap turns the first digit that is not 9 into 9 wherever it appears; the smallest turns the first digit into 0 wherever it appears; both read off the decimal text. O(digits) |
| `remap_math.kara` | arithmetic: the digits read by division, the first found by a running power of ten, each remap rebuilt digit by digit with no text |
| `remap_naive.kara` | the statement as written: every digit remapped to every digit, a hundred remaps, the largest and smallest kept |
| `remap_rec.kara` | recursion: a remapped number is its remapped leading part times ten plus its last digit remapped; the first digit, and the first that is not 9, recursive too |
| `remap_iter.kara` | iterators: the digit to raise by `find`, each remap a `map` over the characters `collect`ed into text and parsed back |
| `remap_solution.kara` | LeetCode's Rust template: `num.to_string()`, `chars().find(|&c| c != '9')`, each remap a `String::replace` parsed with `parse::<i32>()`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 10 lines: LeetCode's two examples and six
more; then 2000 random numbers of 1 to 8 digits drawn from 0, 1 and 9,
and 2000 from 1 to 10^8, as a total and a checksum. `remap.py` mirrors
the ★ arm and its output is byte-identical. The mirror was checked
against all hundred remaps done with `str.replace` on 20000 random
numbers, and the two agreed on all of them.

## Check and fix

`check` reported nothing on the arithmetic, naive and recursive arms as
first written. The ★ arm widened a digit with `as i64`, and `check`
warns (W0310) that a `u32` widens to `i64` on its own; `karac fix` drops
the cast. The iter arm gave its closure Rust's return type, `|from:
char, to: char| -> i64`; `check` reports that a Kāra closure does not
declare one, and `karac fix` removes it.

The template wrote `struct Solution;`, `|&c|`, `parse::<i32>()` twice
and a `Solution::` call. `check` reports 5 errors and `karac fix`
carries the arm in one call, reporting 10 edits: each turbofish becomes
`i32.parse(..)` around the `replace`, the `char` argument of `replace`
becomes `c.to_string()`, and the wrapper's `as i64` widening is dropped.
A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every digit remapped to every digit with `String.replace`,
each result parsed, the largest less the smallest. It checks 400 random
numbers of 1 to 4 digits, half of them drawn from 0, 1 and 9; all are
drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | a 9 put after the number: ten times the answer, plus 9 when the number starts with a 9 |
| P3 | every digit made the first one: all nines, as many as the digits |
| P4 | a 0 put after the number: ten times the answer, plus 9 when the first digit that is not 9, the new 0 included, is a 0 |
| P5 | the number written twice: the answer times 10^digits + 1 |
| P6 | each arm agrees with at least three of the other five |

The harness first wrote the all-nines number of P3 as
`i64.parse(text.chars().map(|_| first).collect::[String]())`. `check`
refuses the turbofish and says to annotate a binding instead; `karac
fix` deletes it, and the `collect` left as `parse`'s argument then fails
`check` with E0516, "an expression whose type does not lower". That is
the gap kata 2553 is held on (the fix should write
`String.from_iter(..)` rather than delete), and the harness names the
binding's type, as the diagnostic advises.

The differential prints `400 numbers, total 923912: checksum 51771667,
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
| M1 | ★: the digit raised to 8 | P1 377, P3 347, P4 31, P6 377 |
| M4 | ★: an all-nines number raised to 0 | P1 23, P2 23, P3 53, P4 23, P6 23 |
| M6 | ★: a 9 read as 0 | P1 377, P2 30, P3 347, P4 31, P6 377 |
| M7 | math: the first digit found one place low | P1 3, P2 3, P4 11, P5 3, P6 3 |
| M8 | math: a 0 never raised | P1 8, P4 31, P6 8 |
| M9 | math: every other digit read | P1 298, P2 359, P3 268, P4 382, P5 221, P6 298 |
| M13 | naive: nothing remapped to 9 | P1 377, P3 347, P4 49, P6 377 |
| M14 | naive: the smallest started at a tenth | P1 99, P2 145, P4 83, P5 83, P6 99 |
| M16 | naive: the smallest at least 1 | P1 146, P2 146, P3 400, P4 146, P5 146, P6 146 |
| M17 | rec: the last digit as the first | P1 270, P2 372, P4 336, P6 270 |
| M18 | rec: a 0 found earlier passed over | P1 3, P2 5, P4 3, P6 3 |
| M20 | rec: the search ending in a 0 | P1 369, P3 347, P4 369, P6 369 |
| M24 | iter: the first digit lowered to 1 | P1 400, P2 53, P3 400, P6 400 |
| M25 | iter: the other digits made the remapped one | P1 30, P2 30, P4 53, P6 30 |
| M26 | iter: the first digit never raised | P1 327, P3 79, P4 172, P5 108, P6 327 |
| M28 | solution: the middle digit lowered | P1 279, P2 224, P4 177, P5 279, P6 279 |
| M29 | solution: only the last three digits | P1 89, P2 186, P3 89, P4 184, P5 300, P6 89 |

P1 and P6 kill all seventeen, P4 sixteen, P2 eleven, P3 ten and P5
seven.

None of the thirty-one first edits survived, crashed or failed
differently under the two backends, so none was replaced.

Fourteen are not kept, and none survives. Ten fail exactly as a kept
edit: the iter arm's first 9 raised and the template's digit raised to
8 (M22, M27, as M1); an all-nines number raised to 0 in the recursive
and iter arms (M21, M23, as M4); the arithmetic arm's 0 to raise ignored
and the naive arm's 0 never remapped (M11, M12, as M8); every other
digit dropped in the recursive arm (M19, as M9); the ★ arm's last digit
lowered (M5, as M17); the ★ arm's first digit lowered to 1 (M2, as
M24); and the arithmetic search past the first digit (M10, as M26). Two
fail alike, the ★ arm raising the first digit that is not 0 and the
naive arm zeroing the other digits (M3, M15). The other two (M30, M31)
fail in ways of their own and are left out only because the template
keeps two.

## Verification

Every arm prints the same output as `remap.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: under `karac
__mir-run` the arms take 0.2 to 0.4 s, except the naive arm at 3.4 s,
and the differential 2.0 s; under `karac __mir-llvm-asan` the arms take
0.3 to 0.7 s and the differential 0.8 s.

## Benchmarks

The bench builds 300000 numbers from 1 to 10^8 once from its own
generator, then makes 10 passes. Each pass redraws 3000 of them (picked
by the generator), then asks every number, starting at an offset the
checksum so far picks, and folds each answer plus the pass into the
checksum. The bench uses the ★ arm in all five languages. Every
implementation prints `10 passes over 300000 numbers: checksum
227017686`.

BENCHTAB
