# 1925. Count Square Sum Triples

A square triple `(a, b, c)` is a triple where `a`, `b`, and `c` are
integers and `a^2 + b^2 = c^2`. Given an integer `n`, return the number
of square triples such that `1 <= a, b, c <= n`.

```
n = 5   ->  2     (3,4,5) and (4,3,5)
n = 10  ->  4     (3,4,5), (4,3,5), (6,8,10), and (8,6,10)
```

**Constraints:** `1 <= n <= 250`.

The arms are `fn count_triples(n: i64) -> i64`. `(a, b, c)` and `(b, a,
c)` are different triples, and `a == b` is never one, as `2a^2` is not a
square.

## Approaches

| file | mechanism |
|---|---|
| `count_triples.kara` ★ | each ordered pair `(a, b)` tried, and counted when `a^2 + b^2` is the square of a `c` no larger than `n`, by `isqrt`. O(n^2) |
| `count_triples_table.kara` | the squares up to `n^2` marked in a table, and each pair's sum looked up in it. O(n^2) |
| `count_triples_pointers.kara` | for each `c`, two pointers closing in on the pairs `a <= b` whose squares sum to `c^2`, each pair two ordered pairs. O(n^2) |
| `count_triples_euclid.kara` | every primitive triple by Euclid's formula, `(p^2 - q^2, 2pq, p^2 + q^2)` for `p > q` coprime and of opposite parity, counted twice for each of its multiples within `n`. O(n log n) |
| `count_triples_solution.kara` | a Rust solution as LeetCode's Rust users write it (the ★ pairs over `1..=n`, `c` by a float square root), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`2 4`); five
edges, none to 1 and to 4, 13, the second primitive triple's `c`, 25,
the first `c` of two triples, and 65, the `c` of four (`0 0 6 16 62`);
the constraints' most, 250, and 249 (`the most: 330 324`); and every `n`
from 1 to 250 (`every n to 250: 4 with no triple, checksum 241294816`).
`count_triples.py` mirrors the ★ arm, and its output is byte-identical;
Python's check of every `(a, b, c)` agrees with it for every `n` to 60.
Every arm gives the same output under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`.

The Mend loop: every arm and the harness check clean as first written.
The Rust solution takes 4 fixes by `karac fix`'s count, and its diff is:
`struct Solution {}` added; `&&` to `and`; and in the harness,
`Solution::` to `Solution.` and the answer's `as i64` dropped. Its
`1..=n` ranges and its `(c2 as f64).sqrt() as i32` stay as written. The
solution takes and answers `i32`s, so its harness narrows `n`. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every `(a, b, c)` up to `n` tried. It runs 2000 random cases,
each an `n` from 1 to 30, read literally, and an `n` from 2 to 100. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | never fewer for a larger `n` |
| P3 | even, as `(a, b, c)` and `(b, a, c)` are both triples, at both sizes |
| P4 | one more `c` adds triples exactly when it has a prime factor of the form `4k + 1`, the test Fermat's theorem on sums of two squares gives for a number being the longest side of some triple |
| P5 | at least the two orders of each multiple of (3, 4, 5), and fewer than every pair |
| P6 | the ★ arm's answer, at both sizes |

It checks clean as first written. The larger `n` was first drawn up to
250 and cut to 100, where `karac __mir-run` takes 47 s. All 60,000
checks pass on every arm: `2000 cases: checksum 935003121, 60000 checks
over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`. Python, over the same cases, gives
the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried but M10's. The solution's first edit, `b == n` never
tried, is equivalent, since with `c <= n` the leg `b` is always below
`n`; its second, `a` only up to `n / 2`, is the one in the table.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a `c` beyond `n` counted | P1 1456, P4 983, P6 7824 |
| M2 | ★: only the pairs with `a <= b` | P1 1724, P3 1475, P5 1754, P6 7956 |
| M3 | table: each square marked one too low | P1 1866, P3 1115, P4 855, P5 1971, P6 1997 |
| M4 | table: `n^2` itself not marked a square | P1 620, P4 1164, P5 171, P6 1155 |
| M5 | pointers: each pair counted once, not twice | P1 1724, P3 1475, P5 1754, P6 1989 |
| M6 | pointers: `b` starting at `c - 2` | P1 1724, P4 90, P5 961, P6 1989 |
| M7 | euclid: the parity test dropped, so non-primitive triples counted again | P1 1375, P6 1941 |
| M8 | euclid: the search over `p` stopping one short when `n` is `p^2 + 1` | P1 127, P4 145, P5 84, P6 200 |
| M9 | solution: `c == n` not counted | P1 620, P4 1164, P5 171, P6 1155 |
| M10 | solution: only `a` up to `n / 2` tried | P1 1575, P3 1244, P4 669, P5 949, P6 1974 |

## Benchmarks

The bench makes 3000 calls of the ★ arm, each `n` from 200 to 250 drawn
from the checksum so far. Rust and Python take their own `isqrt`; C and
Go, which have none, take the floating-point root corrected by a step
each way, as Kāra's compiled `isqrt` does. It checks clean as first
written. Every implementation prints `3000 calls: checksum 531478309`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 1.5 s against Rust's 1.2 s (0.94 s with overflow checks on),
C's 0.56 s and Go's 0.40 s; Python takes 17.4 s.

Written with the floating-point root and its two corrections by hand in
place of `isqrt`, the same Kāra bench takes 0.61 s against `isqrt`'s
1.42 s in one run on the same machine: the compiled `isqrt` corrects its
root with three `i128` multiplications (B-2026-12-02-217).
