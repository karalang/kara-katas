# 1898. Maximum Number of Removable Characters

You are given two strings `s` and `p` where `p` is a subsequence of `s`.
You are also given a distinct 0-indexed integer array `removable`
containing a subset of indices of `s` (`s` is also 0-indexed).

You want to choose an integer `k` (`0 <= k <= removable.length`) such
that, after removing `k` characters from `s` using the first `k` indices
in `removable`, `p` is still a subsequence of `s`. More formally, you
will mark the character at `s[removable[i]]` for each `0 <= i < k`, then
remove all marked characters and check if `p` is still a subsequence.

Return the maximum `k` you can choose such that `p` is still a
subsequence of `s` after the removals.

A subsequence of a string is a new string generated from the original
string with some characters (can be none) deleted without changing the
relative order of the remaining characters.

```
s = "abcacb",    p = "ab",   removable = [3,1,0]          ->  2
s = "abcbddddd", p = "abcd", removable = [3,2,1,4,5,6]    ->  1
s = "abcab",     p = "abc",  removable = [0,1,2,3,4]      ->  0
```

**Constraints:** `1 <= p.length <= s.length <= 10^5`, `0 <=
removable.length < s.length`, `0 <= removable[i] < s.length`, `p` is a
subsequence of `s`, `s` and `p` both consist of lowercase English
letters, the elements in `removable` are distinct.

The arms are `fn maximum_removals(s: String, p: String, removable:
Vec[i64]) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `maximum_removals.kara` ★ | each place's turn in the removals, past the last turn when it is never removed; with the first `k` removals made, `p` survives when a greedy walk of the places whose turn is at least `k` meets every letter of `p` in turn, and halving finds the largest such `k`, as making more removals can only lose `p`. O(n log m) |
| `maximum_removals_mask.kara` | the same halving, each test marking its first `k` removals afresh in a list of flags. O(n log m) |
| `maximum_removals_gallop.kara` | galloping: `k` doubled while `p` survives, then halving between the last count that kept it and the first that did not. O(n log k) |
| `maximum_removals_partition.kara` | the counts from none to all in a list, and `partition_point` with the test as its closure. O(n log m) |
| `maximum_removals_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ halving, the turns in a `vec![usize::MAX; n]`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`2 1 0`);
seven edges, no removals, `p` all of `s`, every other letter removed
first, one letter of four kept, the one letter kept after a removal, the
only `a` removed first, and two removals that leave `ab` (`0 0 2 3 1 0
2`); the constraints' most, 10^5 a's keeping 50000 with the places
removed in order, `abc` 33333 times keeping `abc`, and 10^5 random
letters keeping every thousandth, the last two with all but one place
removed in a random order (`the most: 50000 99996 99803`); and 3000
random cases of 1 to 12 letters a and b, `p` each letter kept at random,
and a random number of places removed in a random order (`3000 random
cases: 1595 with every removal made, checksum 457240210`).
`maximum_removals.py` mirrors the ★ arm, and its output is
byte-identical; Python's check of every `k` against every set of places
left agrees with it on 3000 more random cases. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the harness checks clean as first written. Each of the
four Kāra arms takes two fixes, one for each `.as_bytes()`, which is
`.bytes()` in Kāra (`E0236`). The Rust solution takes 22 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added; `Vec<i32>` to
`Vec[i32]`; `.as_bytes()` to `.bytes()` twice; `vec![usize::MAX; n]` to
`Vec.filled(n, i64.MAX)`; `|&r|` and `(i, &r)` to `r`, and `r as usize`
to `r`; the closure's `|k: usize| -> bool` to `|k: i64|`; `&&` to `and`
twice; `let (mut lo, mut hi) = ..` to `let mut (lo, hi) = ..`; and in
the harness, `Vec<i64>` to `Vec[i64]`, `Solution::` to `Solution.`, and
the `as i64` on the answer dropped. Its `lo as i32` stays as written.
Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every `k` from none to every removal tried, the first `k`
places marked and the rest of `s` kept, `p` checked against every set of
places of what is left, and the largest `k` that keeps it taken, without
assuming that a removal never brings `p` back. It runs 2000 random cases
of 1 to 8 letters drawn as the harness draws them. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the answer lies between none and every removal, and the removals cut to it are all made |
| P3 | `s` and `p` written backwards, each place mirrored, give the same answer |
| P4 | a `c`, in no `p`, put at the end of `s` and removed first adds one |
| P5 | every place not yet removed added at the end of the removals: the same answer when it was below their count, and no less, and below every place, when it was not |
| P6 | the ★ arm's answer |

It checks clean as first written. All 60,000 checks pass on every arm:
`2000 cases: checksum 164013798, 60000 checks over 5 arms: 0 failures`,
under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a place never removed taken as removed at the first turn | P1 918, P2 263, P4 1428, P5 918, P6 3672 |
| M2 | ★: the removal whose turn is `k` taken as made too | P1 1005, P2 485, P4 995, P5 289, P6 4020 |
| M3 | mask: one removal fewer marked than tested | P1 752, P5 590, P6 752 |
| M4 | mask: a failing count taken to rule out the one below it too | P1 135, P4 259, P5 311, P6 135 |
| M5 | gallop: the halving never trying every removal made | P1 191, P2 159, P4 544, P5 191, P6 191 |
| M6 | gallop: any letter taken to match the next of `p` | P1 537, P6 537 |
| M7 | partition: the first count that loses `p` returned | P1 2000, P2 1248, P5 590, P6 2000 |
| M8 | partition: every removal made never tried | P1 1248, P2 2000, P5 1248, P6 1248 |
| M9 | solution: each removal's turn counted one late | P1 752, P5 590, P6 752 |
| M10 | solution: `p` taken as kept with its last letter unmatched | P1 519, P3 424, P5 757, P6 519 |

## Benchmarks

The bench builds 20 cases once: 10^5 letters of the alphabet at random,
`p` every 50th of them, and every place but one removable in a random
order. It makes 100 calls of the ★ arm, each call's case drawn from the
checksum so far. Each call is handed the strings and the list
themselves, not copies. It checks clean as first written. Every
implementation prints `100 calls: checksum 79850038`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.69 s against Rust's 0.54 s (0.61 s with overflow checks
on), C's 0.58 s and Go's 0.67 s; Python takes 19.7 s.
