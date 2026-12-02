# 3165. Maximum Sum of Subsequence With Non-adjacent Elements

You are given an array `nums` of integers and a 2D array `queries`,
where `queries[i] = [pos_i, x_i]`. For query `i`, first set
`nums[pos_i]` equal to `x_i`, then calculate the answer to query `i`,
which is the maximum sum of a subsequence of `nums` where no two
adjacent elements are selected. Return the sum of the answers to all
queries, modulo 10^9 + 7. A subsequence may be empty.

```
nums = [3, 5, 9], queries = [[1, -2], [0, -3]]  ->  21
nums = [0, -1],   queries = [[0, -5]]           ->  0
```

**Constraints:** `1 <= nums.length <= 5 * 10^4`, `-10^5 <= nums[i] <=
10^5`, `1 <= queries.length <= 5 * 10^4`, `0 <= pos_i <=
nums.length - 1`, `-10^5 <= x_i <= 10^5`.

## Approaches

The best over a range depends on its neighbours only through its two
ends, so a range is summed up by four bests, one for each way its first
and its last value may or may not be taken; two ranges join with the
left's last and the right's first never both taken. A query changes one
value, and only the summaries above it need to be joined again.

| file | mechanism |
|---|---|
| `subsequence.kara` ★ | a recursive segment tree of `Node` structs holding the four bests in an `Array[i64, 4]`, built once and updated down one path per query. O((n + q) log n) |
| `subsequence_bottomup.kara` | the four bests kept in four flat `Vec`s of a `Tree` struct over an iterative tree of size a power of two, padded with zeros, a `mut ref self` method joining a node's children, and each query climbing from its leaf by halving. O((n + q) log n) |
| `subsequence_matrix.kara` | the scan's state (best, best with the last value left out) carried by max-plus 2 x 2 matrices, one per value, and an iterative tree of their products, right times left, padded with the identity; the root applied to (0, 0) is the answer. O((n + q) log n) |
| `subsequence_blocks.kara` | the values cut into blocks of about `sqrt(n)`, each block's four bests found by a plain scan, and each query rescanning its block and joining all the blocks from left to right. O(q sqrt(n)) |
| `subsequence_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `SegmentTree` struct with four `Vec<i64>` (`s00` to `s11`), 1-indexed `update` through `k << 1 \| 1` and a `pushup`, and the tree filled by one update per value; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; then three
cases of 5 * 10^4 values and 5 * 10^4 queries, the constraints' most,
with values of either sign, all at least 0, and all at most 0; then 3000
random cases of 1 to 8 values and 1 to 8 queries of -20 to 20, folded
into a checksum. `subsequence.py` mirrors the ★ arm, and its output is
byte-identical.

```
[21, 0]
[739194538, 729704020, 0]
3000 random cases: sum 249214, checksum 498588506
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: after each query the value is set, and every subset of
the indices, as the bits of a mask, with no two adjacent is summed, the
empty one giving 0; the best of each query is added up. It draws 2000
random cases of 1 to 12 values and 1 to 5 queries of -20 to 20, all
before any arm answers.

| | property |
|---|---|
| P1 | the sum is the literal reading's |
| P2 | the values and every query's position reversed: the same sum |
| P3 | every value doubled: twice the sum |
| P4 | a 0 appended to the values: the same sum |
| P5 | the last query asked again: the sum grows by that query's best |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 cases, sum 154198: checksum 778105087,
60000 checks over 5 arms: 0 failures` under every lane in Verification.
A Python reading of the same cases, the same masks, gives the same sum
and checksum. On a failure it prints the first ten and then the count
by property.

The cases first held at most 8 values. A tree over 8 leaves never reads
the best with neither end free at its third level, so an edit there
(M3) survived; with up to 12 values the trees reach 16 leaves and it is
killed.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the left's last and the right's first both taken | P1 1387, P6 1387 |
| M2 | ★: a negative leaf taken, not left out | P1 292, P4 292, P6 292 |
| M3 | bottomup: a node with neither end free never takes the left's last | P1 26, P2 62, P6 26 |
| M4 | bottomup: the root never pulled after a query | P1 1472, P4 150, P6 1472 |
| M5 | matrix: the step's left-out row adds the value | P1 1691, P2 1173, P4 735, P6 1691 |
| M6 | matrix: a query's products taken left times right | P1 890, P2 745, P4 258, P6 890 |
| M7 | blocks: a block's first value always allowed | P1 518, P2 553, P4 161, P6 518 |
| M8 | blocks: a taken last value followed by a free first | P1 159, P2 309, P4 88, P6 159 |
| M9 | solution: a negative leaf counted as its size | P1 1816, P6 1816 |
| M10 | solution: the right's first taken after a free last | P1 412, P2 644, P4 366, P6 412 |

## Benchmarks

The bench runs the ★ arm on 3 cases of 50000 values and 50000 queries,
the constraints' most, values and query values of -10^5 to 10^5, all
drawn before any is answered, in all five languages. Every
implementation prints `3 cases of 50000 values and 50000 queries: sum
842619780, checksum 571557020`.

BENCHTAB

## Verification

All five arms print the same output as `subsequence.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The ★ arm's `Node` first declared its field `best: [i64; 4]`, Rust's
array type; `karac check` stopped it (E0001: a fixed-size array is
`Array[T, N]`), and one `karac fix` run, which reported the one change
twice, made it `Array[i64, 4]`. The bottom-up arm first joined nodes in
a closure that wrote the four `Vec`s, and `karac check` refused every
later use of them while the closure held them (E0516), as Rust's
borrow checker would; it was rewritten with the `Vec`s in a struct and
the join as a method. That method's receiver was first written `mut
self`, and `karac fix` made it `mut ref self`. The matrix arm's padding
was first `let identity = [0, NEG, NEG, 0];`, a `Vec` by default, passed
where an `Array[i64, 4]` is needed (E0200), and `karac fix` declared it
`identity: Array[i64, 4]`. The blocks arm and the differential checked
clean as written.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 43 fixes; a second run found nothing left. `struct
Solution {}` was added; every `usize` became `i64`; each `Vec<i64>`,
`Vec<i32>` and `Vec<Vec<i32>>` became `Vec[..]`; `vec![0; n << 2]`
became `Vec.filled(n << 2, 0)`; `&mut self` became `mut ref self` and
`&self` became `self`; `SegmentTree::new` became `SegmentTree.new`;
`(i, &x)` lost its `&` and `x as i64` its cast; `q[0] as usize + 1`
became `q[0] as i64 + 1` and `q[1] as i64` lost its cast; and in the
glue `|&x|` and `|&(p, x)|` lost their `&`, `vec![p as i32, x as i32]`
became a list literal, `Solution::` became `Solution.`, and the `as
i64` on the result was dropped. The local `const MOD`,
`1_000_000_007`, the `ans as i32` and the `as i32` casts in the glue
were kept as written.
