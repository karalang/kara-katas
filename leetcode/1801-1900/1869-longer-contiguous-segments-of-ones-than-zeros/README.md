# 1869. Longer Contiguous Segments of Ones than Zeros

Given a binary string `s`, return `true` if the longest contiguous
segment of `1`s is strictly longer than the longest contiguous segment
of `0`s in `s`, and `false` otherwise. For example, in `s = "110100010"`
the longest segment of `1`s has length 2 and the longest segment of `0`s
has length 3. If there are no `0`s, the longest segment of `0`s has
length 0, and the same for `1`s.

```
s = "1101"         ->  true
s = "111000"       ->  false
s = "110100010"    ->  false
```

**Constraints:** `1 <= s.length <= 100`, `s[i]` is either `'0'` or
`'1'`.

The arms are `fn check_zero_ones(s: String) -> bool`.

## Approaches

| file | mechanism |
|---|---|
| `check_zero_ones.kara` ★ | one pass, the run that ends at each place grown or restarted, and the longest run of each digit kept. O(n) |
| `check_zero_ones_split.kara` | the string cut at its zeros leaves the runs of ones, and cut at its ones the runs of zeros; the longest piece of each compared. O(n) |
| `check_zero_ones_bounds.kara` | the places where a run starts, found by comparing neighbours over `windows(2)`; each run lasts to the next start. O(n) |
| `check_zero_ones_contains.kara` | the longest run of a digit is the longest repeat of it the string still contains, grown one at a time. O(n^2) |
| `check_zero_ones_solution.kara` | a Rust solution as LeetCode's Rust users write it (four counters in one `let` tuple), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`true
false false`); five edges, one digit of each, alternating digits, a tie
at one, a run of ones longer than both runs of zeros, and a tie at three
with the zeros first (`true false false true false`); the constraints'
most, 100 ones, 100 zeros, and 50 ones, 49 zeros and a one (`the most:
true false true`); and 3000 random strings of 1 to 20 digits, each digit
a one with a chance drawn per string (`3000 random strings: 1388 with
longer ones, checksum 863582964`). `check_zero_ones.py` mirrors the ★
arm, and its output is byte-identical; Python's `re.findall` over the
runs agrees with it on 3000 more random strings. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the ★, split and contains arms and the harness check
clean as first written. The bounds arm walks the neighbours as
`b.windows(2).enumerate()`, and `windows` gives a `Vec` of views, not an
iterator: check refused the `enumerate` and offered `.into_iter()`,
which `karac fix` wrote, its 1 fix. A plain `for w in starts.windows(2)`
needs none. The Rust solution takes 7 fixes by `karac fix`'s count, and
its diff is: `struct Solution {}` added; `let (mut max1, mut max0, mut
cur1, mut cur0) = (0, 0, 0, 0);` to `let mut (max1, max0, cur1, cur0) =
(0, 0, 0, 0);`; and in the harness, `Solution::` to `Solution.`. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every segment of the string tried, and the longest made of
one digit only kept for each digit. It runs 2000 random strings of 1 to
20 digits, drawn as the harness draws them. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the string reversed gives the same answer |
| P3 | the string and its digits flipped are never both true |
| P4 | a run of ones longer than the string, put after it, gives true, and such a run of zeros before it gives false |
| P5 | every digit written twice doubles every run and keeps the answer |
| P6 | the ★ arm's answer |

As first written it checks with one warning, a `.clone()` of the string
handed to the solution's method, which only borrows it; `karac fix`
drops it, its 1 fix. All 60,000 checks pass on every arm: `2000 cases:
checksum 286498904, 60000 checks over 5 arms: 0 failures`, under `karac
__mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.
Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a run restarted at 0, not 1, so every run counts one short | P1 53, P5 53, P6 212 |
| M2 | ★: a tie taken as true | P1 166, P3 166, P6 664 |
| M3 | split: the cuts swapped, so the longest run of zeros stands for the ones | P1 1834, P4 2000, P6 1834 |
| M4 | split: the shortest piece taken, not the longest | P1 519, P4 1463, P5 240, P6 519 |
| M5 | bounds: each run taken to start one place early | P1 1192, P2 722, P4 1797, P5 76, P6 1192 |
| M6 | bounds: the last run ended one place short | P1 120, P2 126, P4 191, P5 91, P6 120 |
| M7 | contains: every run measured one short | P1 53, P5 53, P6 53 |
| M8 | contains: any difference taken as true | P1 894, P3 1834, P4 2000, P6 894 |
| M9 | solution: a run of zeros restarted at 1 after each one | P1 156, P2 45, P5 156, P6 156 |
| M10 | solution: the last run of ones kept, not the longest | P1 271, P2 334, P6 271 |

## Benchmarks

The bench builds 1000 strings of 100 digits once, each digit a one with
a chance drawn per string, and makes 10^6 calls of the ★ arm, each
call's string drawn from the checksum so far. Each call is handed the
string itself, not a copy. It checks clean as first written. Every
implementation prints `1000000 calls: checksum 421576888`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.52 s against Rust's 0.18 s (0.53 s with overflow checks
on), C's 0.23 s and Go's 0.24 s; Python takes 9.3 s.
