# 2982. Find Longest Special Substring That Occurs Thrice II

You are given a string `s` that consists of lowercase English letters.

A string is called **special** if it is made up of only a single
character. For example, the string `"abc"` is not special, whereas the
strings `"ddd"`, `"zz"`, and `"f"` are special.

Return *the length of the **longest special substring** of* `s` *which
occurs **at least thrice***, *or* `-1` *if no special substring occurs
at least thrice*.

A **substring** is a contiguous **non-empty** sequence of characters
within a string.

```
s = "aaaa"    ->  2
s = "abcdef"  ->  -1
s = "abcaba"  ->  1
```

**Constraints:** `3 <= s.length <= 5 * 10^5`; `s` consists of only
lowercase English letters.

This is [2981](../2981-find-longest-special-substring-that-occurs-thrice-i/)
with 10^4 times as many letters, so the arms that count every special
substring are gone. 2981's ★ comes back as ★ here; the others work from
the runs.

## Approaches

| file | mechanism |
|---|---|
| `special.kara` ★ | each letter's three longest runs a >= b >= c, kept by insertion as the runs go by: a alone holds `a - 2` three times, a and b together `min(a - 1, b)`, and all three hold `c`. O(n) |
| `special_heap.kara` | each letter's runs pushed into its own largest-first `PriorityQueue`, a `Vec` of 26 of them, and three popped from each with `unwrap_or(0)`. O(n log n) |
| `special_sorted.kara` | every run kept as (letter, length), sorted by letter and then longest first with `sort_by(.. cmp(..).then(..))`, and the first three of each letter's stretch read off. O(n log n) |
| `special_sums.kara` | one letter at a time, its runs tallied by length; from the longest length down, running sums of the tallies and of the letters give the windows of each length, `Σ (r - len + 1)`, and the first length with three is that letter's best. O(26 n) |
| `special_solution.kara` | a Rust solution as LeetCode's Rust users write it: each letter's run lengths gathered in `vec![vec![]; 26]`, sorted longest first by `sort_unstable_by(\|a, b\| b.cmp(a))`, padded with `extend([0, 0, 0])`, and the three cases read off, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 5 * 10^5
letters, LeetCode's most, all one letter, from two letters that each
repeat the one before with a chance of 99 in 100, and from 26 that never
do; then the count with none, the lengths' sum and a checksum over
20000 random strings of 3 to 500 letters from the first 1, 2, 3 or 26,
each repeating the one before with a chance of 0 to 99 in 100.
`special.py` mirrors the ★ arm and its output is byte-identical.

```
2 -1 1
499998 1607 4
20000 random strings: 73 with none, lengths 1537084, checksum 458883059
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: from the longest length down, every substring made of
one letter compared with the substring at every start, and the first
length with one seen three times or more. It draws 2000 random strings
of 3 to 20 letters from the first 1, 2 or 3, each letter repeating the
one before with a chance of 0 to 9 in 10, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the string reversed: the same length |
| P3 | every letter moved one on, a to b, b to c, c to d: the same length |
| P4 | the string three times, joined by a `z` it lacks: its longest run |
| P5 | -1 or from 1 to n - 2 |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, lengths 11507: checksum
858332871, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same strings gives the same
total and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the two longest runs credited with the second's full length | P1 107, P6 107 |
| M2 | ★: the longest run alone never taken | P1 1454, P6 1454 |
| M3 | heap: smallest-first queues | P1 609, P4 699, P6 609 |
| M4 | heap: length 1 never counted | P1 276, P4 13, P6 276 |
| M5 | sorted: each letter's runs shortest first | P1 609, P4 699, P6 609 |
| M6 | sorted: the third longest run never read | P1 12, P4 2000, P6 12 |
| M7 | sums: one window too few in every run | P1 1937, P4 2000, P6 1937 |
| M8 | sums: a later letter needing to beat the best by 2 | P1 135, P4 174, P6 135 |
| M9 | solution: each letter's runs sorted shortest first | P1 609, P4 699, P6 609 |
| M10 | solution: a best of 0 kept, 0 in place of -1 | P1 63, P5 63, P6 63 |

## Benchmarks

The bench draws 20 strings of 5 * 10^5 letters, LeetCode's most, from
three letters, each repeating the one before with a chance of 9 in 10,
all first, then answers each 5 times by the ★ arm in all five
languages, every length folded into the checksum. Every implementation
prints `20 strings of 500000 letters, 5 rounds: checksum 356533186`.

BENCHTAB

## Verification

All five arms print the same output as `special.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own and the differential checked clean as written:
a `Vec[PriorityQueue[i64]]` built by `(0..26).map(|_|
PriorityQueue.max_first()).collect()` and walked with `iter_mut()` to
pop from each, `sort_by` with `x.0.cmp(y.0).then(y.1.cmp(x.1))`, and
`for len in [a - 2, b.min(a - 1), c]` over an array literal.

LeetCode's Rust template took 14 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`;
`s.as_bytes()` became `s.bytes()`; `Vec<Vec<i32>>` became
`Vec[Vec[i32]]` and `vec![vec![]; 26]` became `Vec.filled(26,
Vec.new())`; `&&` became `and`; `let mut ans = -1` took `: i32`, since
a bare literal is an `i64` and the function returns `i32`;
`sort_unstable_by` became `sort_by`; the `&String` parameter became
`ref String` and the `.clone()` on the call went; `Solution::` took
`.`, and the final `as i64` went. `runs[(b[i] - b'a') as
usize].push((j - i) as i32)`, `for r in runs.iter_mut()` and
`r.extend([0, 0, 0])` passed as written.
