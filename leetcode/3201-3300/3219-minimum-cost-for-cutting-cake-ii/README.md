# 3219. Minimum Cost for Cutting Cake II

There is an `m x n` cake that needs to be cut into `1 x 1` pieces. You
are given integers `m`, `n`, and two arrays: `horizontalCut` of size
`m - 1`, where `horizontalCut[i]` is the cost to cut along horizontal
line `i`, and `verticalCut` of size `n - 1`, where `verticalCut[j]` is
the cost to cut along vertical line `j`. In one operation, you can
choose any piece of cake that is not yet a `1 x 1` square and cut it
along one horizontal or vertical line at that line's cost. Return the
minimum total cost to cut the entire cake into `1 x 1` pieces.

```
m = 3, n = 2, horizontalCut = [1, 3], verticalCut = [5]  ->  13
m = 2, n = 2, horizontalCut = [7],    verticalCut = [4]  ->  15
```

**Constraints:** `1 <= m, n <= 10^5`, `horizontalCut.length == m - 1`,
`verticalCut.length == n - 1`, `1 <= horizontalCut[i], verticalCut[i]
<= 10^3`.

## Approaches

The statement is 3218's with `m` and `n` up to 10^5, so the answer
needs more than 32 bits and only the greedy arms are fast enough: each
line ends up cut once through every strip that crosses it, so the lines
go dearest first. The ★, heap and buckets arms are 3218's; the merged
arm is new here.

| file | mechanism |
|---|---|
| `cake.kara` ★ | both lists copied and sorted dearest first with `sort_by(\|a, b\| b.cmp(a))` and merged, each line paying its cost times the strips across it. O((m + n) log(m + n)) |
| `cake_heap.kara` | every line in one `PriorityQueue.max_first` of `(cost, is a row line)`, popped dearest first, with strip counts per direction. O((m + n) log(m + n)) |
| `cake_buckets.kara` | the lines counted per cost and direction, costs walked from 1000 down; lines of equal cost may go in either order, so each bucket is taken as a group. O(m + n + 1000) |
| `cake_merged.kara` | every line in one `Vec` of `(cost, is a row line)` sorted by `sort_by_key` on the negated cost, the strip counts kept in a two-slot array indexed by direction. O((m + n) log(m + n)) |
| `cake_solution.kara` | a Rust solution as LeetCode's Rust users write it: both lists sorted ascending with `sort_unstable` and taken from the back, `h.last() > v.last()` comparing two `Option<&i32>` to choose, the costs widened with `as i64`; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (a single square, a single column, and equal costs across the two
directions); 10^5 x 10^5, the constraints' most, with every cost 1000,
which needs more than 32 bits, and with costs drawn from 1 to 1000;
then 3000 random cakes of 1 to 60 by 1 to 60 squares with costs from 1
up to 3, 20 or 1000, folded into a checksum. `cake.py` mirrors the ★
arm, and its output is byte-identical.

```
[13, 15, 0, 15, 32]
[9999999999000, 3315699247149]
3000 random cakes: cost sum 331393658, checksum 862462576
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: a piece of more than one square is cut along any line
inside it, at that line's cost, and its two parts are cut on in turn,
every choice tried with no memo. It draws 2000 random cakes of 1 to 4
by 1 to 4 squares with costs from 1 up to 3 or 50, all before any arm
answers.

| | property |
|---|---|
| P1 | the cost is the literal reading's |
| P2 | the cake turned a quarter, rows and columns swapped: the same cost |
| P3 | each list of costs reversed: the same cost |
| P4 | every cost doubled: the cost doubled |
| P5 | at least every line's cost once, at most each line cut through every strip across it |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cakes, cost sum 125603: checksum
283876204, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cakes gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the cheaper line cut first | P1 1067, P2 160, P6 1067 |
| M2 | ★: a column line paid by the column lines before it | P1 1205, P2 1533, P5 227, P6 1205 |
| M3 | heap: each column line counted as two strips | P1 773, P2 1070, P6 773 |
| M4 | heap: a column line paid by the column pieces | P1 1205, P2 1533, P5 227, P6 1205 |
| M5 | buckets: a row line paid by the row pieces | P1 1007, P2 1439, P5 205, P6 1007 |
| M6 | buckets: the column strips grown by the row lines | P1 1007, P2 1439, P5 205, P6 1007 |
| M7 | merged: the lines sorted cheapest first | P1 1105, P6 1105 |
| M8 | merged: a line paid by the strips of its own direction | P1 1578, P5 466, P6 1578 |
| M9 | solution: the cheaper line cut first | P1 1067, P2 160, P6 1067 |
| M10 | solution: a column line paid by the column pieces | P1 1104, P2 1533, P5 227, P6 1104 |

## Benchmarks

The bench runs the ★ arm on 4 cakes of 100000 x 100000, the
constraints' most, with costs from 1 to 1000; all drawn before any is
answered, each answered 10 rounds over, in all five languages. Every
implementation prints `4 cakes of 100000 x 100000, 10 rounds: cost sum
132755847982040, checksum 703111149`.

BENCHTAB

## Verification

All five arms print the same output as `cake.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The merged arm checked clean as written: `extend` with a mapped
iterator, `sort_by_key(|line| -line.0)` on tuples, a `let` of a tuple
chosen by an `if`, and `strips[crossing]` on an array literal.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 32 fixes; a second run found nothing left. `struct Solution {}`
was added; the two `Vec<i32>` parameters, which the body moves into `let
mut h` and `let mut v`, became `own Vec[i32]`; `sort_unstable` became
`sort`; `let (mut hp, mut vp) = (1i64, 1i64)` became `let mut (hp, vp) =
(1, 1)` and `let mut ans = 0i64` became `let mut ans = 0`, the suffixes
dropped; the `as i64` on each `*h.last().unwrap()` was dropped as a
widening Kāra makes implicitly; `!`, `||` and `&&` became `not`, `or`
and `and`; and in the glue `&Vec<i64>` became `ref Vec[i64]`, `|&c|`
lost its `&` and `Solution::` became `Solution.`. `h.last() > v.last()`,
an ordering of two `Option`s, passed as written.
