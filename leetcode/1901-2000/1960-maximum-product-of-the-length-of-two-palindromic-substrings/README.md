# 1960. Maximum Product of the Length of Two Palindromic Substrings

You are given a 0-indexed string `s` and are tasked with finding two
non-intersecting palindromic substrings of odd length such that the
product of their lengths is maximized. More formally, you want to choose
four integers `i`, `j`, `k`, `l` such that `0 <= i <= j < k <= l <
s.length` and both the substrings `s[i...j]` and `s[k...l]` are
palindromes and have odd lengths. `s[i...j]` denotes a substring from
index `i` to index `j` inclusive. Return the maximum possible product of
the lengths of the two non-intersecting palindromic substrings. A
palindrome is a string that is the same forward and backward. A
substring is a contiguous sequence of characters in a string.

```
s = "ababbb"     ->  9
s = "zaaaxbbby"  ->  9
```

**Constraints:** `2 <= s.length <= 10^5`; `s` consists of lowercase
English letters.

The arms are `fn max_product(s: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `max_product.kara` ★ | Manacher's scan for each centre's odd palindromes; the longest ending at each place spread left from where each centre's longest ends, shrinking by 2 a step, the longest starting at each place spread right the same way, each made a running best from its side, and the two sides of each cut multiplied. O(n) |
| `max_product_pointer.kara` | Manacher's scan over a `Vec[char]`, then the longest odd palindrome ending at each place read off the leftmost centre whose palindrome still reaches it, a pointer that only moves right, and the longest starting there off the rightmost, a pointer that only moves left. O(n) |
| `max_product_sharp.kara` | the classic Manacher over `#a#b#...#`, which finds palindromes of both lengths; those centred on a letter are the odd ones, their radius there their length in `s`. O(n) |
| `max_product_hash.kara` | each centre's odd radius found by binary search, a window compared with its mirror in the reversed string by polynomial hashes under two moduli, a struct holding both prefix tables. O(n log n) |
| `max_product_solution.kara` | a Rust solution as LeetCode's Rust users write it (Manacher's `d` in `usize` with `l` and `r` in `i64`, then `pre` and `suf` spread and maximized), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`9 9`); six
edges, two letters, three the same, four the same, two words side by
side, seven the same best cut into three and three, and one long
palindrome with a letter on each side (`1 1 3 35 9 7`); the constraints'
most, 10^5 letters, all one letter, `ab` repeated, and random letters
from three and from 26, whose largest answer, `49999 · 50001`, overflows
an `i32` (`the most: 2499999999 2499999999 399 49`); and 3000 random
cases of 2 to 14 letters from the first 1 to 3 (`3000 random cases:
checksum 434541057`). `max_product.py` mirrors the ★ arm, and its output
is byte-identical; Python's literal reading, every pair of odd
palindromic substrings one after the other, agrees with it on all 29520
strings of 2 to 9 letters from `abc` and on 300 random strings of 10 to
24 letters from `ab`. Every arm gives the same output under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written. The Rust solution takes 26 fixes by `karac fix`'s count, all in
one round, and its diff is: `struct Solution {}` added; `s.as_bytes()`
to `s.bytes()`; `vec![0usize; n]`, `vec![1i64; n]` to `Vec.filled(n, 0)`
and `Vec.filled(n, 1)`; `let (mut l, mut r) = (0i64, -1i64);` to `let
mut (l, r) = (0, -1);`; `std::cmp::min` to `min`; every `as i64` and `as
usize` between the indices and `l` and `r` dropped, as Kāra counts and
indexes in `i64` alone, leaving `if (i + k - 1) > r`; each `&&` to
`and`; and in the adapter, `Solution::` to `Solution.`. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every odd palindromic substring listed, and every pair of
them with the first ending before the second starts tried for the
largest product. It runs 2000 random cases of 2 to 12 letters from the
first 1 to 3. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the string reversed gives the same answer |
| P3 | the letters renamed, `a` to `z` and `b` to `y` and on, give the same answer |
| P4 | a product of two odd lengths that fit side by side: odd, and at most the square of half the length |
| P5 | one more letter at the end never lowers it |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 499505360,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Four
first edits fell short, and the table holds a later edit in their place.
Two survived as equivalent: the pointer arm's `if i < n - 1` as `n - 2`,
since the longest starting at the last letter is 1, which the place
before it already holds; and the solution's running best of `pre`
dropped to a second shrink, since a cut taken where the first palindrome
ends needs no running best on that side when the other side has one. Two
failed by a crash, an index out of bounds under both backends: the sharp
arm's mirror bound `.min(right - i)` dropped, and the solution's `r - i
+ 1` as `r - i + 2`, each letting a radius run past the string.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the longest ending at each place spread left shrinking by 4 a step | P1 49, P2 70, P6 196 |
| M2 | ★: no palindrome grown out to the first letter | P1 596, P2 517, P6 2384 |
| M3 | pointer: a centre whose palindrome stops one short of `i` taken as reaching it | P1 1209, P2 444, P4 532, P6 1209 |
| M4 | pointer: a centre whose palindrome starts one past `i` taken as reaching it | P1 1216, P2 444, P4 524, P6 1216 |
| M5 | sharp: each palindrome centred on a letter counted 2 short | P1 1468, P6 1468 |
| M6 | sharp: the longest starting at each place spread right without shrinking | P1 1324, P2 416, P4 1095, P6 1324 |
| M7 | hash: the radius search capped one short at the right | P1 612, P2 517, P6 612 |
| M8 | hash: each palindrome counted 2 short where it starts | P1 1111, P2 478, P6 1111 |
| M9 | solution: the two palindromes let share the letter at the cut | P1 587, P4 385, P6 587 |
| M10 | solution: each centre's palindrome counted 2 long | P1 2000, P4 1759, P6 2000 |

## Benchmarks

The bench draws ten strings of 10^5 letters once, five from two letters
and five from three, and makes 100 calls of the ★ arm, each on the
string the checksum so far picks. Every implementation runs the same
scan and the same four sweeps. Every implementation prints `100 calls:
checksum 802015065`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.22 s against Rust's 0.27 s (0.27 s with
overflow checks on), C's 0.27 s and Go's 0.39 s; Python takes 11.5 s.
