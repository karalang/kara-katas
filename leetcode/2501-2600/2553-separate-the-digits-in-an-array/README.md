# 2553. Separate the Digits in an Array

Given an array of positive integers `nums`, return an array of the
digits of each integer in `nums`, separated, in the same order as the
integers appear in `nums`. To separate the digits of an integer is to
take all its digits in the order they are written: separating `10921`
gives `[1, 0, 9, 2, 1]`.

```
nums = [13, 25, 83, 77]  ->  [1, 3, 2, 5, 8, 3, 7, 7]
nums = [7, 1, 3, 9]      ->  [7, 1, 3, 9]
```

**Constraints:** `1 <= nums.length <= 1000`; `1 <= nums[i] <= 10^5`.

## Approaches

| file | mechanism |
|---|---|
| `digits.kara` ★ | each number's digits come off the right with `% 10` and `/ 10` into a reused buffer, then are appended back to front. O(total digits) |
| `digits_text.kara` | by the decimal text: each number's `to_string()`, its characters read left to right and turned back into digits with `to_digit(10)`. O(total digits) |
| `digits_naive.kara` | the statement as written: the largest power of ten not above the number first, then each digit read by dividing by the powers from there down. O(total digits) |
| `digits_rec.kara` | recursion: the call for `n / 10` writes a number's leading digits before its last digit is pushed. As deep as the number has digits |
| `digits_iter.kara` | iterators: a `flat_map` over the numbers of each one's text's bytes less `b'0'`, `collect`ed into one vector |
| `digits_solution.kara` | LeetCode's Rust template: `i32`s in and out, each number's `to_string().chars()` mapped through `to_digit(10)` and `collect`ed inside a `flat_map`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, four properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (a single 10^5, powers of ten, numbers full of 0s and 9s, a single
digit), then 2000 random arrays of 1 to 8 numbers to 100 and 20 of 1 to
1000 numbers to 10^5, as the count of digits, their sum and a checksum.
`digits.py` mirrors the ★ arm and its output is byte-identical; it also
checks every random answer against the numbers' decimal text, and all
of them agreed.

## Check and fix

The iter and template arms name the vector each number's digits are
collected into with a turbofish on the closure's tail, as Rust does:
`.flat_map(|n| n.to_string()...collect::<Vec<i32>>())`. `karac fix`
deleted the turbofish, which left a `collect` that nothing types: a
`flat_map` closure's result is open, so the next `check` said E0200
(`C: FromIterator[ItemV]`) and E0238, "add a type annotation to the
binding", where there is no binding, and offered no fix. That was
B-2026-12-04-13, fixed in kara: when a `collect::<T>()` ends an
argument of a method call, directly or as the tail of a closure's body,
the fix names the collection in place, `Vec[i32].from_iter(it)`, and
the existing E0200 fix then adds `.into_iter()`, since `flat_map` takes
an iterator. The same route as a call's argument
(`i64.parse(text.chars().collect::[String]())`) is fixed with it; a
hand-written `collect()` in that place still stops at the MIR builder
with E0516 rather than a `check` diagnostic, B-2026-12-04-14.

The template reports 9 errors, and one `karac fix` carries it, applying
15 edits in two passes: `struct Solution;` becomes `struct Solution
{}`, `Vec<i32>` becomes `Vec[i32]` in both places, the turbofish
`collect` becomes `Vec[i32].from_iter(..)`, the glue's `&[i64]` becomes
`Slice[i64]`, `Solution::` takes Kāra's `.`, the closures' `|&x|` and
`|&d|` lose their `&`, and the second pass adds the `.into_iter()`.
`karac fmt` then laid the arm out. The ★, text, naive and rec arms
checked clean as written.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: each number's decimal text, read one character at a time. It
checks 400 random arrays of 1 to 6 numbers to 10^5, one number in four
a power of ten or one less, where the digit count turns over, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the array cut in two at a random place: the two answers, one after the other, are the answer |
| P3 | with every number times 10: the same digits, a 0 after each number's |
| P4 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, 5627 digits: checksum 92304146,
9600 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against the
same reading in Python. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-four edits to the differential, five to each arm but six to the
naive arm and eight to the iter arm, each run under both `karac
__mir-llvm-run` and `karac __mir-run`. Seventeen are kept, three to each
Kāra arm and two to the Rust-template arm. Each kept one is killed,
fails the same way under both backends and not by a crash, and no two
kept ones fail with the same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: digits kept in reverse | P1 370, P3 400, P4 370 |
| M2 | ★: the part never cleared | P1 332, P2 183, P3 332, P4 332 |
| M5 | ★: digits taken base 9 | P1 393, P3 400, P4 393 |
| M6 | text: a 0 read as 9 | P1 311, P3 400, P4 311 |
| M8 | text: the first character skipped | P1 400, P3 400, P4 400 |
| M29 | text: a 5 read as 6 | P1 210, P4 210 |
| M10 | naive: a power of ten one digit short | P1 217, P3 263, P4 217 |
| M14 | naive: the remainder taken first | P1 400, P3 363, P4 400 |
| M30 | naive: an 8 dropped | P1 199, P3 199, P4 199 |
| M16 | rec: a leading 10 loses its 1 | P1 221, P3 265, P4 221 |
| M18 | rec: the recursion skips a digit | P1 389, P3 400, P4 389 |
| M31 | rec: a 3 pushed as 4 | P1 214, P4 214 |
| M32 | iter: a 9 read as 0 | P1 309, P4 309 |
| M33 | iter: each number cut to three digits | P1 370, P3 379, P4 370 |
| M34 | iter: a 4 read as 0 | P1 201, P4 201 |
| M24 | solution: digits read base 8 | P1 343, P4 343 |
| M26 | solution: each number once more | P1 400, P2 182, P3 400, P4 400 |

P1 and P4 kill all seventeen, P3 twelve and P2 two. Every digit wrong
or out of place shows under P1. P3 sees a digit dropped or misread in a
number only when ten times the number does not lose or misread it the
same way, so it misses the five edits that misread one digit for
another (M24, M29, M31, M32, M34) and catches the 0 read as 9 (M6),
since the 0 it appends is misread too. P2 sees only an edit that
carries state from one number to the next (the ★ arm's part never
cleared) or that does not walk each number once (the template's numbers
read twice). The powers of ten in the draw are what kill the naive
arm's power of ten one digit short (M10): a random number to 10^5 is
almost never a power of ten, and in the first run, before they were
drawn, it passed. That run also crashed the harness itself whenever an
answer was shorter than the literal one, as P3 indexed past its end;
P3 now marks the missing digits instead.

All thirty-four edits were killed, and none crashed or failed
differently under the two backends. Seventeen are not kept. Sixteen fail
with the same counts as a kept edit: a digit dropped or each digit one
more, every count 400 as for M8 (M3, M4, M9, M11, M12, M19, M22, M23,
M27); the digits reversed, as M1 (M7, M15, M20, M25); a digit or the
whole number pushed unreduced, as M18 (M13, M17); and the iter arm's
first number only, as M2 (M21). The template's each number as its last
digit (M28) is distinct, but that arm had its two.

Four edits were replaced. The text arm's digits read base 16 is
equivalent on decimal text; the iter arm's `b'1'` in place of `b'0'`
overflowed a `u8`, a crash rather than a failure; the template's each
number as one digit was refused by the type checker; and the iter arm's
1 read as 2 failed with the template's counts for base 8. Their places
went to a 0 read as 9, each digit one more, each number as its last
digit, and a 4 read as 0.

## Verification

Every arm prints the same output as `digits.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them.

Measured while a compiler test run held the other cores: the arms take
0.25 to 0.59 s under every lane (compile included where there is one),
the differential 0.47 to 0.66 s.

## Benchmarks

The bench builds 100000 random numbers to 10^5 once, then makes 300
passes, each changing 1000 numbers at places the generator picks,
separating the digits, and folding 100 of them, at places the generator
picks, the answer's length and the pass into the checksum. It uses the
★ arm in all five languages; C writes into a buffer it grows by
doubling, as the others' vectors do. Every implementation prints `300
passes over 100000 numbers: checksum 132306715`, under both a
`KARAC_AUTO_PAR=0` build and a default one.

BENCHTAB
