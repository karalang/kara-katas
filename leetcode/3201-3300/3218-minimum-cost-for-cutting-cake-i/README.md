# 3218. Minimum Cost for Cutting Cake I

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

**Constraints:** `1 <= m, n <= 20`, `horizontalCut.length == m - 1`,
`verticalCut.length == n - 1`, `1 <= horizontalCut[i], verticalCut[i]
<= 10^3`.

## Approaches

Each line ends up cut once through every strip that crosses it, so a
dear line should be cut while few lines cross it. The greedy arms take
the lines dearest first; one arm tries every cut instead.

| file | mechanism |
|---|---|
| `cake.kara` ★ | both lists copied and sorted dearest first with `sort_by(\|a, b\| b.cmp(a))` and merged, each line paying its cost times the strips across it. O((m + n) log(m + n)) |
| `cake_dp.kara` | no greedy argument: the cheapest cost of every block of rows and columns, the cheapest over each line inside it of that line plus the two blocks it leaves, memoised in a flat `Vec` over the four bounds. O(m^2 n^2 (m + n)) |
| `cake_heap.kara` | every line in one `PriorityQueue.max_first` of `(cost, is a row line)`, popped dearest first, with strip counts per direction. O((m + n) log(m + n)) |
| `cake_buckets.kara` | the lines counted per cost and direction, costs walked from 1000 down; lines of equal cost may go in either order, so each bucket is taken as a group. O(m + n + 1000) |
| `cake_solution.kara` | a Rust solution as LeetCode's Rust users write it: `mut horizontal_cut: Vec<i32>` sorted in place by `sort_unstable_by`, then a two-pointer merge with `let (mut i, mut j)` and `let (mut h, mut v)` piece counts; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and three
more (a single square, a single row, and equal costs across the two
directions); 20 x 20, the constraints' most, with every cost 1000 and
with costs drawn from 1 to 1000; then 3000 random cakes of 1 to 8 by 1
to 8 squares with costs from 1 up to 3, 20 or 1000, folded into a
checksum. `cake.py` mirrors the ★ arm, and its output is
byte-identical.

```
[13, 15, 0, 11, 32]
[399000, 108215]
3000 random cakes: cost sum 7601555, checksum 236582461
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

The differential prints `2000 cakes, cost sum 125995: checksum
91527351, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same cakes gives the same sum and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the cheaper line cut first | P1 1052, P2 185, P6 1052 |
| M2 | ★: a row line paid by the row lines before it | P1 1107, P2 1553, P5 243, P6 1107 |
| M3 | dp: the memo key blind to the last column | P1 946, P2 1202, P3 619, P5 338, P6 946 |
| M4 | dp: a remembered block read back one dearer | P1 570, P2 716, P3 371, P4 482, P6 570 |
| M5 | heap: a row line paid by the row pieces | P1 1107, P2 1553, P5 243, P6 1107 |
| M6 | heap: the column lines taken as row lines | P1 1141, P6 1141 |
| M7 | buckets: the costs walked cheapest first | P1 1098, P6 1098 |
| M8 | buckets: each row line counted as two strips | P1 913, P2 1078, P6 913 |
| M9 | solution: the cheaper line cut first | P1 1052, P2 185, P6 1052 |
| M10 | solution: a column line paid by the column pieces | P1 1088, P2 1553, P5 248, P6 1088 |

## Benchmarks

The bench runs the ★ arm on 2000 cakes of 20 x 20, the constraints'
most, with costs from 1 to 1000; all drawn before any is answered, each
answered 250 rounds over, in all five languages. Every implementation
prints `2000 cakes of 20 x 20, 250 rounds: cost sum 69620990750,
checksum 705710297`.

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

Three arms of my own checked clean as written, among them the dp arm's
recursion threading `memo: mut ref Vec[i64]` through `mut memo`, and
the harness's `minimum_cost(1, 1, [], [])`, whose empty list literals
take their type from the parameters. The heap arm first asked for
`PriorityQueue.max()`, Rust-flavoured guesswork, and got E0236 "no
associated function 'max' on type 'PriorityQueue'" with no pointer to
the real name; collections.md gives `PriorityQueue.max_first()`.

LeetCode's Rust solution, with the glue, took one `karac fix` run,
which reported 32 fixes; a second run found nothing left. `struct
Solution {}` was added; the parameters `mut horizontal_cut: Vec<i32>`
and `mut vertical_cut` became `own Vec[i32]` with `let mut
horizontal_cut = horizontal_cut;` and its twin opening the body;
`sort_unstable_by` became `sort_by`; `let (mut i, mut j) = (0, 0)`
became `let mut (i, j) = (0, 0)`, and `let (mut h, mut v) = (1, 1)`
became `let mut (h, v) = (1i32, 1i32)`, the piece counts that multiply
`i32` costs; `let mut ans = 0` became `let mut ans: i32 = 0`; `||` and
`&&` became `or` and `and`; and in the glue `&Vec<i64>` became `ref
Vec[i64]`, `|&c|` lost its `&`, `Solution::` became `Solution.` and the
`as i64` on the result was dropped.
