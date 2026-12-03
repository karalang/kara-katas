# 3211. Generate Binary Strings Without Adjacent Zeros

You are given a positive integer `n`. A binary string `x` is **valid**
if all substrings of `x` of length 2 contain **at least** one `"1"`.
Return all **valid** strings with length `n`, in any order.

```
n = 3  ->  ["010", "011", "101", "110", "111"]
n = 1  ->  ["0", "1"]
```

**Constraints:** `1 <= n <= 18`.

## Approaches

A string is valid when it holds no `00`. The arms differ in how they
reach every such string: by building, by filtering, or by splitting.
Since the answer may come in any order, the harness sorts it before it
prints or folds anything.

| file | mechanism |
|---|---|
| `strings.kara` ★ | backtracking on one `String` passed as `mut ref`: a 1 can always come next and a 0 only after something other than a 0, each pushed and popped around the recursive call. O(n * answers) |
| `strings_bits.kara` | every `n`-bit mask a candidate, kept when its zeros, shifted by one, meet no zero, and spelled out a bit at a time. O(2^n * n) |
| `strings_levels.kara` | the strings of each length grown from those one shorter, breadth first: each gains a 1, and those ending in 1 also gain a 0. O(n * answers) |
| `strings_split.kara` | the Fibonacci split: a valid string starts `1` and goes on with any valid string of `n - 1`, or starts `01` and goes on with any of `n - 2`, recursing down to the empty string. O(n * answers) |
| `strings_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `dfs` taking `&mut String` and `&mut Vec<String>`, `s.ends_with('0')`, `Self::dfs`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 6 lines: the sorted strings for `n` of 1 to
4, LeetCode's two examples among them; how many strings there are for
every `n` up to 18, the constraints' most; and every string's digest
folded in sorted order into a checksum. `strings.py` mirrors the ★ arm,
and its output is byte-identical.

```
1: [0, 1]
2: [01, 10, 11]
3: [010, 011, 101, 110, 111]
4: [0101, 0110, 0111, 1010, 1011, 1101, 1110, 1111]
[2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765]
n of 1 to 18: 17708 strings, checksum 124103781
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every binary string of length `n` written out, and
kept when each of its substrings of length 2 holds at least one 1. It
checks every `n` from 1 to 14, each answer sorted first.

| | property |
|---|---|
| P1 | the sorted strings are the literal reading's |
| P2 | as many strings as for `n - 1` and `n - 2` together, from `n = 3` |
| P3 | no string twice |
| P4 | each string `n` characters of 0 and 1 with no `00` in it |
| P5 | each string with its last character dropped is in the answer for `n - 1`, from `n = 2` |
| P6 | each arm agrees with at least three of the other four |

The differential prints `n of 1 to 14, 2581 strings: checksum
456547950, 420 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same lengths gives the same count
and checksum. On a failure it prints the first ten and then the count
by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a 0 barred after a 1, not after a 0 | P1 13, P2 12, P4 13, P6 13 |
| M2 | ★: every string begun with a 1 | P1 14, P6 14 |
| M3 | bits: zeros two apart refused, not neighbours | P1 13, P2 6, P4 13, P6 13 |
| M4 | bits: the lowest bit never read as a zero | P1 13, P4 13, P5 12, P6 13 |
| M5 | levels: a 0 added after a 0, not after a 1 | P1 13, P2 12, P4 13, P6 13 |
| M6 | levels: one level too few grown | P1 13, P2 1, P4 13, P5 12, P6 13 |
| M7 | split: the second family started 10, not 01 | P1 13, P3 13, P4 12, P6 13 |
| M8 | split: 0 missing from the strings of length 1 | P1 14, P5 13, P6 14 |
| M9 | solution: a string kept one character short | P1 14, P4 14, P5 13, P6 14 |
| M10 | solution: the always-allowed character a 0 | P1 14, P2 12, P3 14, P4 13, P6 14 |

## Benchmarks

The bench runs the ★ arm on `n = 18`, the constraints' most, its 6765
strings generated 1200 rounds over; each round reads one position of
every string, so every string is built and kept, in all five
languages. Every implementation prints `n = 18, 1200 rounds: string
sum 8118000, checksum 379431843`.

BENCHTAB

## Verification

All five arms print the same output as `strings.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own checked clean as written: a `String` and a
`Vec[String]` passed down the recursion as `mut ref` and handed on as
`mut prefix`, `ends_with("0")`, `pop` on a `String`, a `String`
collected from a `map` over `(0..n).rev()` yielding `char`, f-strings
building `f"{s}0"` and `f"01{s}"`, and an early `return` of an array
literal of `String`s. The bits arm spells out its mask a bit at a time:
`f"{mask:0{n}b}"`, a width computed at run time, is refused with E0001
reading the `{` as the format's type (``unsupported type `{` ``), the
message ledger row B-2026-12-02-201 is about.

LeetCode's Rust solution, with the glue, took one `karac fix` run,
which reported 26 fixes; a second run found nothing left. `struct
Solution {}` was added; `Vec<String>` became `Vec[String]`; `vec![]`
became `Vec.new()` and `String::new()` became `String.new()`; the
`dfs` parameters `&mut String` and `&mut Vec<String>` became `mut ref
String` and `mut ref Vec[String]`, and `n: usize` became `n: i64`;
`n as usize` at the first call was dropped; every `Self::dfs` became
`Solution.dfs`, the first with `&mut s` and `&mut ans` written `mut s`
and `mut ans`, and the recursive calls, which passed the references on
bare, gained `mut` on both; `!` became `not`; and the `char` argument
in `ends_with('0')` became the string `"0"`.
