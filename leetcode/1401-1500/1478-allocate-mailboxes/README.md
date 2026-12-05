# 1478. Allocate Mailboxes

Given the array `houses` where `houses[i]` is the location of the `i`th
house along a street and an integer `k`, allocate `k` mailboxes in the
street.

Return the minimum total distance between each house and its nearest
mailbox.

The test cases are generated so that the answer fits in a 32-bit
integer.

```
houses = [1,4,8,10,20],   k = 3   ->  5
houses = [2,3,5,12,18],   k = 2   ->  9
```

**Constraints:** `1 <= k <= houses.length <= 100`, `1 <= houses[i] <=
10^4` and all the integers of `houses` are unique.

The arms are `fn min_distance(houses: Vec[i32], k: i32) -> i32`.

## Approaches

| file | mechanism |
|---|---|
| `min_distance.kara` ★ | the houses sorted; one mailbox serves a run of neighbouring houses best at their median, its cost for houses `i` to `j` built from `i + 1` to `j - 1` by adding the outer pair's distance; then a table over the first `j` houses, rolled forward one mailbox at a time, each entry the least over where the last mailbox's run begins. O(k * n^2) |
| `min_distance_memo.kara` | top-down: the least for the houses from `i` on with `m` mailboxes left is, over each `j`, one mailbox at the median of houses `i` to `j`, its cost summed afresh, plus the least for the houses after `j` with one mailbox fewer; each state remembered in a `Map[(i64, i64), i64]` on a struct the recursion borrows `mut ref`. O(k * n^3) |
| `min_distance_prefix.kara` | one mailbox's cost for any run read off prefix sums of the sorted positions by a closure, the houses below the median taken from it and those above less it; the whole table of houses by mailboxes kept. O(k * n^2) |
| `min_distance_divide.kara` | the table filled one mailbox at a time by divide and conquer: where the last mailbox's run best begins never moves left as `j` grows, so the middle `j` is solved over the whole range of starts and each half searches only the starts on its side. O(k * n log n) |
| `min_distance_solution.kara` | a Rust solution as LeetCode's Rust users write it (`mut houses: Vec<i32>`, `vec![vec![0; n]; n]`, `vec![vec![i32::MAX / 2; k + 1]; n + 1]`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples; six edges,
one house, a mailbox for every house, one mailbox for two houses and for
three, LeetCode's first example out of order, and two far groups; the
constraints' most, 100 houses from 1 to 10^4 for 1, 10, 50 and 100
mailboxes (`100 houses: 263024 18883 1747 0`); and 2000 random streets
of 1 to 30 houses from 1 to top, top from the count to 1000, and 1
mailbox to one for every house, each answer folded into a checksum
(`2000 random streets: checksum 855895024`). `min_distance.py` mirrors
the ★ arm, and its output is byte-identical. Every arm gives the same
output under `karac __mir-run`, `karac run`, `karac build` and `karac
__mir-llvm-run`.

The Mend loop: the memo and divide arms check clean as first written.
The ★ arm was first written with its cost table `Vec.filled(n,
Vec.filled(n, 0))`, and check refused `next[j].min(best[i] + cost[i][j -
1])`: "the elements of `cost` are 'i64' because the literal it is filled
with took the default; write that literal `0i32`", which `karac fix`
wrote. The prefix arm's closure was first written with Rust's return
type, `|i: i64, j: i64| -> i64 { .. }`, and `karac fix` dropped the `->
i64`, since a closure's return type is inferred. The Rust solution takes
one round of 13 fixes by `karac fix`'s count, and its diff is: `struct
Solution;` to `struct Solution {}`, Rust's `mut houses: Vec<i32>` to
`houses: own Vec[i32]` and `let mut houses = houses;` at the body's
start, the wrapper's parameter to `own` as well, `k as usize` to `k as
i64`, `vec![vec![0; n]; n]` to `Vec.filled(n, Vec.filled(n, 0i32))`, the
same narrowing as the ★ arm's, and `vec![vec![i32::MAX / 2; k + 1]; n +
1]` to `Vec.filled(n + 1, Vec.filled(k + 1, i32.MAX / 2))`.

The Rust solution's wrapper takes `houses` as `own`, so the harness's `[1, 10, 50, 100].iter().map(|k| f"{min_distance(houses, k)}")` moves `houses` into the call each time the closure runs. Check let that pass; the interpreter then stopped ("main.c4 takes its environment by value and is called through a reference") and the compiled program died of a segmentation fault, because check's closure-kind walk did not look inside an f-string's `{..}`. That was B-2026-12-04-8, fixed at kara 34d5008c8c: check now refuses the closure as once-callable, naming `houses`, and the solution's harness clones the list for each call, `min_distance(houses.clone(), k)`. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: the mailboxes put at every choice of `k` positions on the
street from the first house to the last, each house paying the distance
to its nearest. LeetCode's examples, the edges, and 1992 random streets,
half of 1 to 6 houses from 1 to 10 and half of 1 to 8 houses from 1 to
16, each with 1 mailbox to one for every house. Each arm meets six
properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the street moved 100 along has the same answer |
| P3 | the street walked from its other end has the same answer |
| P4 | one mailbox more never costs more, and one for every house costs nothing |
| P5 | every position doubled doubles the answer |
| P6 | the ★ arm's answer |

All 60,000 checks pass on every arm: `2000 cases: checksum 24828562,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, choosing the
positions by `itertools.combinations`, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a run's cost adds the wrong outer pair | P1 1267, P3 332, P6 5068 |
| M2 | ★: every mailbox costs 1 more | P1 2000, P4 2000, P5 2000, P6 8000 |
| M3 | memo: each mailbox at the run's first house, not its median | P1 616, P3 389, P6 616 |
| M4 | memo: a mailbox placed is never used up | P1 1621, P3 668, P4 1727, P6 1621 |
| M5 | prefix: each prefix holds one position, not the sum | P1 1640, P2 1727, P3 1507, P4 1524, P6 1640 |
| M6 | prefix: no houses with no mailboxes costs 1 | P1 2000, P4 2000, P5 2000, P6 2000 |
| M7 | divide: the right half never starts where the middle's run did | P1 975, P3 394, P4 458, P5 678, P6 975 |
| M8 | divide: the middle's best start taken as the last one tried | P1 411, P3 292, P4 1114, P6 411 |
| M9 | solution: each run's last house left out of its cost | P1 1267, P3 332, P6 1267 |
| M10 | solution: the last mailbox never placed | P1 2000, P4 2000, P5 2000, P6 2000 |

## Benchmarks

The bench makes one street of 100 houses from 1 to 10^4 once; then makes
500 passes, each moving one house to a free position and asking the ★
arm for 1 to 100 mailboxes, all chosen from the checksum so far. The C
mirror `malloc`s the sorted copy, each row of the cost table and the two
rows of the house table each call, Kāra and Rust make them by `clone`,
`Vec.filled` and `vec!`, and Go by `slices.Clone` and `make`. Every
implementation prints `500 passes over 100 houses: checksum 210271344`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.24 s against Rust's 0.23 s (0.23 s with overflow checks on), C's 0.10 s and Go's 0.31 s; Python takes 9.7 s.
