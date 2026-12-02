# 1888. Minimum Number of Flips to Make the Binary String Alternating

You are given a binary string `s`. You are allowed to perform two types
of operations on the string in any sequence:

- **Type-1:** remove the character at the start of the string `s` and
append it to the end of the string. - **Type-2:** pick any character in
`s` and flip its value, i.e., if its value is `'0'` it becomes `'1'` and
vice-versa.

Return the minimum number of type-2 operations you need to perform such
that `s` becomes alternating. The string is called alternating if no two
adjacent characters are equal. For example, the strings `"010"` and
`"1010"` are alternating, while the string `"0100"` is not.

```
s = "111000"  ->  2
s = "010"     ->  0
s = "1110"    ->  1
```

**Constraints:** `1 <= s.length <= 10^5`, `s[i]` is either `'0'` or
`'1'`.

The arms are `fn min_flips(s: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_flips.kara` ★ | every rotation is a window of length `n` over the string written twice; the window slides along counting the places that differ from `0101...`, and the other pattern differs at every other place. O(n) |
| `min_flips_prefix.kara` | rotating by `k` puts `s[k..]` first and `s[..k]` after it; prefix counts of the places that differ from `0101...` give each part's mismatches, read against the other pattern when the part lands at an odd place. O(n) |
| `min_flips_shift.kara` | the rotations one after another: moving the first character to the end shifts every other one place left, so each meets the other pattern's digit, and the moved one meets the last place's. O(n) |
| `min_flips_seam.kara` | a rotation of an alternating string, read from its start, alternates but for at most one seam of two equal neighbours, and has one only at odd length; a DP over the digits by the last digit made and whether the seam is spent. O(n) |
| `min_flips_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ window over `s.as_bytes()`, each place's expected byte spelled out), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 0 1`);
eight edges, one digit of each, two equal and two apart, three that one
turn makes alternate, two pairs, five ones, and an even length a turn
cannot help (`0 0 1 0 0 2 2 2`); the constraints' most, 10^5 digits at
random, 10^5 zeros, 10^5 - 1 digits at random, and 10^5 - 1 alternating
but for one seam (`the most: 49930 50000 49755 0`); and 3000 random
cases of 1 to 12 digits (`3000 random cases: 729 needing no flip,
checksum 84880025`). `min_flips.py` mirrors the ★ arm, and its output is
byte-identical; Python's check of every rotation against both patterns
agrees with it on 3000 more random cases. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: every Kāra arm and the harness check clean as first
written. The Rust solution takes 6 fixes by `karac fix`'s count, and its
diff is: `struct Solution {}` added; `s.as_bytes()` to `s.bytes()`; `let
mut diff = 0` to `let mut diff: i32 = 0`, as it meets `n as i32`; and in
the harness, `Solution::` to `Solution.` and the `s.clone()` and the `as
i64` on the answer dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: moving the first character to the end reaches every rotation,
and flips commute with it, so each rotation is compared with both
alternating strings place by place. It runs 2000 random cases drawn as
the harness draws them, each with a random turn and a random place. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | every digit flipped needs as many flips |
| P3 | the string turned by the case's turn needs as many flips |
| P4 | the string read backwards needs as many flips |
| P5 | never more than half the digits, and the case's place flipped moves the answer by at most one |
| P6 | the ★ arm's answer |

As first written, it wrote its rotation as `f"{&s[k..]}{&s[..k]}"`,
refused twice with E0001, as a range of a string is already a view and
takes no `&`; `karac fix` dropped both, and the solution's call's
`s.clone()` (3 fixes). All 60,000 checks pass on every arm: `2000 cases:
checksum 389360018, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash. The first M2
tried, the ★ window's minimum first taken once the window had moved a
place, `i >= n` for `i >= n - 1`, survived, and is equivalent: the
window that ends at the string's last place written twice is the same
rotation as the first. It was replaced by the edit below.

| | edit | failures by property |
|---|---|---|
| M1 | ★: only the pattern starting with 0 counted | P1 583, P2 1229, P3 719, P4 1229, P5 312, P6 2332 |
| M2 | ★: the character leaving the window read one place late | P1 1302, P3 643, P4 672, P5 868, P6 5208 |
| M3 | prefix: the rotation's second part lined up by k, not by n - k | P1 655, P3 441, P6 655 |
| M4 | prefix: only the string as given tried, no rotation | P1 655, P3 441, P6 655 |
| M5 | shift: the shifted places' mismatches kept, not turned to the other pattern's | P1 1425, P3 902, P4 386, P5 173, P6 1425 |
| M6 | shift: only the first half of the rotations tried | P1 242, P3 324, P4 479, P6 242 |
| M7 | seam: a seam allowed at even length too | P1 690, P3 373, P6 690 |
| M8 | seam: the seam never taken | P1 655, P3 441, P6 655 |
| M9 | solution: the leaving character's mismatch read backwards | P1 1622, P3 815, P4 342, P5 750, P6 1622 |
| M10 | solution: only the first window, no rotation | P1 655, P3 441, P6 655 |

## Benchmarks

The bench builds 20 strings of 10^5 and 10^5 - 1 random digits once, so
a turn can help in half of them, and makes 200 calls of the ★ arm, each
call's string drawn from the checksum so far. Each call is handed the
string itself, not a copy. It checks clean as first written. Every
implementation prints `200 calls: checksum 71330173`. The loop's work is
two remainders and four comparisons a place, and Kāra's checked
arithmetic puts it beside Rust with overflow checks on rather than Rust
as it ships.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.51 s against Rust's 0.20 s (0.45 s with overflow checks
on), C's 0.16 s and Go's 0.27 s; Python takes 9.0 s.
