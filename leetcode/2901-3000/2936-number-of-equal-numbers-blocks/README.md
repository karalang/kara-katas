# 2936. Number of Equal Numbers Blocks

You are given a **0-indexed** array of integers, `nums`. The following
property holds for `nums`:

- All occurrences of a value are adjacent. In other words, if there are
  two indices `i < j` such that `nums[i] == nums[j]`, then for every
  index `k` that `i < k < j`, `nums[k] == nums[i]`.

Since `nums` is a very large array, you are given an instance of the
class `BigArray`, which has the following functions:

- `int at(long long index)`: returns the value of `nums[i]`.
- `void size()`: returns `nums.length`.

Partition the array into **maximal** blocks such that each block
contains **equal** values. Return *the number of these blocks*.

```
nums = [3, 3, 3, 3, 3]                  ->  1
nums = [1, 1, 1, 3, 9, 9, 9, 2, 10, 10] ->  5
nums = [1, 2, 3, 4, 5, 6, 7]            ->  7
```

**Constraints:** `1 <= nums.length <= 10^15`; `1 <= nums[i] <= 10^9`;
the input is generated such that all equal values are adjacent.

The array cannot be walked, so every arm spends its calls to `at` on
the block boundaries. The harness holds the array as its blocks:
`BigArray` keeps where each block ends and its value, and `at` finds a
cell's block by binary search, so 10^15 cells cost 1000 numbers.

## Approaches

| file | mechanism |
|---|---|
| `blocks.kara` ★ | from the first cell of a block, a binary search for its last cell: the cells holding the block's value are one run, so `at(mid) == value` says whether `mid` is still inside it; the next block starts one past. O(k log n) calls for `k` blocks |
| `blocks_gallop.kara` | galloping: from a block's first cell, steps of 1, 2, 4, ... until a cell holds another value or the end is passed, then a binary search inside the last step. O(k log L) calls for blocks of length `L` |
| `blocks_halves.kara` | divide and conquer: a range whose two ends hold the same value is one block; any other range splits in half, and the halves' counts add, less one when the cells either side of the cut share a block. O(k log n) calls |
| `blocks_stack.kara` | the halving with an explicit `Vec[(i64, i64)]` stack of ranges, the halves sharing the cut cell, so that each pair of neighbouring cells with different values is counted once as a boundary; the blocks are the boundaries plus one. O(k log n) calls |
| `blocks_solution.kara` | a Rust solution as LeetCode's Rust users would write it (LeetCode offers no Rust template for this interactive problem): an upper-bound binary search over `i64` indices with a `let (mut l, mut r)` pair, counting into an `i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 1000
blocks filling 10^15 cells, LeetCode's most; then the total blocks and a
checksum over 3000 random arrays of 1 to 80 blocks, each 1 to 1, 1000 or
10^13 cells long, with a value of its own. `blocks.py` mirrors the ★ arm
and its output is byte-identical.

```
1 5 7
1000000000000000 cells: 1000 blocks
3000 random arrays: 118777 blocks, checksum 77032473
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the cells written out one by one, and a block counted
at the first cell and at every cell whose value differs from the one
before it. It draws 1500 random arrays of 1 to 12 blocks, each 1 to 1,
3 or 20 cells long with a value of its own, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the blocks in reverse order: the same answer |
| P3 | every block twice as long: the same answer |
| P4 | the array followed by a copy with new values: the answer doubles |
| P5 | the answer is at least 1 and at most the number of cells |
| P6 | each arm agrees with at least three of the other four |

The differential prints `1500 arrays of 44649 cells: checksum
882051781, 45000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python count over the same arrays gives the same
cells and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the next block's first cell skipped | P1 966, P2 225, P3 966, P4 388, P6 966 |
| M2 | ★: the search reaches only 20 cells past the start | P3 485 |
| M3 | gallop: the search stops with a gap of two | P1 284, P2 262, P3 284, P4 100, P6 284 |
| M4 | gallop: the next block's first cell skipped | P1 966, P2 225, P3 966, P4 388, P6 966 |
| M5 | halves: a block across the cut counted twice | P1 876, P2 716, P3 1146, P6 876 |
| M6 | halves: two neighbouring cells read as one block | P1 1275, P2 512, P3 845, P4 50, P6 1275 |
| M7 | stack: a boundary counted twice | P1 1388, P4 1500, P5 554, P6 1388 |
| M8 | stack: the cell at the cut dropped from the right half | P1 1275, P2 512, P3 845, P4 1450, P6 1275 |
| M9 | solution: the next block's first cell skipped | P1 966, P2 225, P3 966, P4 388, P6 966 |
| M10 | solution: the first block not counted | P1 1500, P4 1500, P5 112, P6 1500 |

M2 caps the ★ search 20 cells past a block's start. The differential's
blocks are at most 20 cells long, so only P3, which doubles them, sees
it.

## Benchmarks

The bench draws 60 arrays of 1000 blocks, each up to 10^12 cells long,
all first, then answers each twice by the ★ arm in all five languages.
Every implementation prints `60 arrays of 1000 blocks, 2 rounds:
checksum 716948484`.

BENCHTAB

## Verification

All five arms print the same output as `blocks.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`097fbffdf`.

## Writing it

The four own arms checked clean as written. The harness first handed
each example to `from_cells(cells.clone())`; the check flagged the clone
as redundant, since a bare parameter borrows, and it went.

The Rust solution took 8 `karac fix` edits in one run, the wrapper
included: `struct Solution;` became `struct Solution {}`; `&BigArray`
became `ref BigArray`; `let (mut l, mut r) = (i, n);` became `let mut
(l, r) = (i, n);`, the `mut` lifted to cover the whole pattern;
`Solution::` took `.`, the `&nums` at the call lost its `&`, and the `as
i64` on the `i32` count was dropped as a lossless widening.
