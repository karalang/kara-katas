# 3272. Find the Count of Good Integers

You are given two positive integers `n` and `k`. An integer `x` is
called k-palindromic if `x` is a palindrome and `x` is divisible by
`k`. An integer is called good if its digits can be rearranged to form
a k-palindromic integer. For example, for `k = 2`, 2020 can be
rearranged to form the k-palindromic integer 2002, whereas 1010 cannot
be rearranged to form a k-palindromic integer. Return the count of good
integers containing `n` digits. Note that any integer must not have
leading zeros, neither before nor after rearrangement. For example,
1010 cannot be rearranged to form 101.

```
n = 3, k = 5  ->  27
n = 1, k = 4  ->  2
n = 5, k = 6  ->  2468
```

**Constraints:** `1 <= n <= 10`, `1 <= k <= 9`.

## Approaches

Whether an integer is good depends only on its multiset of digits. So
the arms find the good multisets, then count each one's arrangements
that do not start with 0: `n!` over the product of its counts'
factorials, less the arrangements with a 0 in front.

| file | mechanism |
|---|---|
| `good.kara` ★ | every palindrome of `n` digits from its first half as text, its tail the half reversed with the middle digit skipped when `n` is odd; those `k` divides gathered by their sorted digits in a `Set[String]`, each key counting its arrangements by factorials. O(10^(n/2) n log n) |
| `good_counts.kara` | the same run over palindromes with no text: each built from its first half by arithmetic, and its digits' counts packed into one number, base 11, as the key of a `Set[i64]`. O(10^(n/2) n) |
| `good_multisets.kara` | from the multisets instead: every half multiset of `n / 2` digits, by recursion, with every middle digit when `n` is odd; each distinct order of the half, by a hand-written next permutation, tried as the front of the palindrome, and the multiset good when an order with no leading zero gives one `k` divides. O(C(n/2 + 9, 9) 10 (n/2)! n) |
| `good_sorted.kara` | the palindromes' sorted digit lists in a `Vec`, then `sort` and `dedup` in place of a set; each list's arrangements counted as a sum over the nonzero leading digit of products of binomials. O(10^(n/2) n log) |
| `good_solution.kara` | a Rust solution as LeetCode's Rust users write it: `10i64.pow`, `format!("{}{}", s, rev)`, `p.parse::<i64>()`, the bytes sorted and turned back with `String::from_utf8` into a `HashSet<String>`, and `(n - cnt[0]) * fac[n - 1]` over the counts' factorials; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms on every `n` and `k`, six properties, the literal reading for `n` up to 5 |

Every arm prints the same 11 lines: LeetCode's three examples, on one
line; then every `n` from 1 to 10 and `k` from 1 to 9, the
constraints' whole range, one line per `n`. `good.py` mirrors the ★
arm, and its output is byte-identical.

```
[27, 2, 2468]
n = 1: [9, 4, 3, 2, 1, 1, 1, 1, 1]
n = 2: [9, 4, 3, 2, 1, 1, 1, 1, 1]
n = 3: [243, 108, 69, 54, 27, 30, 33, 27, 23]
n = 4: [252, 172, 84, 98, 52, 58, 76, 52, 28]
n = 5: [10935, 7400, 3573, 4208, 2231, 2468, 2665, 2231, 1191]
n = 6: [10944, 9064, 3744, 6992, 3256, 3109, 3044, 5221, 1248]
n = 7: [617463, 509248, 206217, 393948, 182335, 170176, 377610, 292692, 68739]
n = 8: [617472, 563392, 207840, 494818, 237112, 188945, 506388, 460048, 69280]
n = 9: [41457015, 37728000, 13726509, 33175696, 15814071, 12476696, 36789447, 30771543, 4623119]
n = 10: [41457024, 39718144, 13831104, 37326452, 19284856, 13249798, 40242031, 35755906, 4610368]
```

## Differential

The inputs are only 90 pairs, so `differential.kara` runs the five arms
on all of them. Against the statement read literally it checks `n` up to
5: every `n`-digit integer tested as a palindrome by comparing its text
with the text reversed, those `k` divides gathered by their sorted
digits, and then every `n`-digit integer counted whose sorted digits are
among them.

| | property |
|---|---|
| P1 | for `n` up to 5, the count is the literal reading's |
| P2 | the count lies between 0 and `9 * 10^(n - 1)` |
| P3 | the count is at most the count for `k = 1` |
| P4 | the count is at most the count for every divisor of `k` |
| P5 | for `n` up to 2, the count is `9 / k`: the palindromes are `d` and `11 d`, and `k`, at most 9, is prime to 11 |
| P6 | each arm agrees with at least three of the other four |

It prints `90 cases, literal count sum 38434 for n up to 5: checksum
884768328, 2700 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same 45 cases, with `str[::-1]`
and `sorted`, gives the same sum and checksum. On a failure it prints
the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the middle digit always dropped from the mirrored tail | P1 18, P5 9, P6 45 |
| M2 | ★: arrangements with a leading zero kept when there is one zero | P1 18, P6 36 |
| M3 | counts: arrangements with a leading zero kept | P1 27, P6 72 |
| M4 | counts: palindromes kept when k + 1 divides them | P1 37, P3 1, P4 7, P5 10, P6 82 |
| M5 | multisets: an order with a leading zero accepted | P1 23, P6 59 |
| M6 | multisets: the half counted once, not twice | P1 36, P2 3, P5 9, P6 81 |
| M7 | sorted: repeated digit lists kept | P1 13, P6 58 |
| M8 | sorted: a leading zero allowed | P1 27, P6 72 |
| M9 | solution: every arrangement counted, a leading zero or not | P1 27, P6 72 |
| M10 | solution: the palindromes k does not divide kept instead | P1 45, P3 80, P4 80, P5 18, P6 90 |

## Benchmarks

The bench runs the ★ arm on every `n` from 1 to 10 and `k` from 1 to 9,
the constraints' whole range, 3 rounds, in all five languages, each
building the palindromes as text and keeping the sorted keys in a hash
set of strings: C an open-addressing table, Rust `HashSet<String>`, Go a
`map[string]struct{}` and Python a `set`. Every implementation prints
`90 cases, 3 rounds: count sum 1434859674, checksum 91186304`.

BENCHTAB

## Verification

All five arms print the same output as `good.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`589daf022a`.

## Writing it

All four arms of my own checked clean as written:
`text.chars().rev().skip(n % 2).collect()` into a `String`, `(1..n +
1).product()`, `Set[String]` of keys from
`String.from_iter(digits.iter().cloned())`, a fixed array `[0; 10]`
indexed by `(c as i64) - ('0' as i64)`, `digits[i..].reverse()` on a
`mut ref Vec[i64]` in the next permutation, a `loop` returning from
inside, and `Vec[Vec[i64]]` with `sort` and `dedup`. One arm was wrong
as I first wrote it: the counts arm computed the arrangements as `all /
n * (n - zeros)`, which truncates (for "11", `1 / 2 * 2` is 0), where
`all * (n - zeros) / n` is exact; the comparison with the ★ arm caught
it before any lane ran.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 27 fixes; a second run found nothing left. The `use
std::collections::HashSet;` line gave way to `struct Solution {}`; `n as
usize` became `n as i64` and the casts on the indices and products went;
`vec![1i64; n + 1]` became `Vec.filled(n + 1, 1)`; `10i64.pow(..)`
became `10.pow(..)`; `HashSet<String>` became `Set[String]`, with
`.new()`; `format!("{}{}", s, rev)` became `f"{s}{rev}"`;
`p.parse::<i64>()` became `i64.parse(p)`; `p.into_bytes()` became
`p.bytes().to_vec()`; `sort_unstable` became `sort`;
`String::from_utf8(b)` became `String.from_utf8(b)`; `0i64` and
`[0usize; 10]` lost their suffixes; `for &x in &cnt` became `for x in
ref cnt`; and in the glue `Solution::` became `Solution.`. The inclusive
range `1..=n`, `.rev().skip(n % 2)` and `continue` passed as written.
