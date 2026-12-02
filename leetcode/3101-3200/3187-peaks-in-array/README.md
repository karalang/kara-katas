# 3187. Peaks in Array

A peak in an array `arr` is an element that is greater than its
previous and next element in `arr`. You are given an integer array
`nums` and a 2D integer array `queries`. You have to process queries of
two types:

- `queries[i] = [1, l, r]`: determine the count of peak elements in the
  subarray `nums[l..r]`.
- `queries[i] = [2, index, val]`: change `nums[index]` to `val`.

Return an array `answer` containing the results of the queries of the
first type. The first and the last element of an array or a subarray
cannot be a peak.

```
nums = [3, 1, 4, 2, 5], queries = [[2, 3, 4], [1, 0, 4]]  ->  [0]
nums = [4, 1, 4, 2, 1, 5], queries = [[2, 2, 4], [1, 0, 2], [1, 0, 4]]  ->  [0, 1]
```

**Constraints:** `3 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^5`,
`1 <= queries.length <= 10^5`, `queries[i][0] == 1` or `2`; for type 1,
`0 <= l <= r <= nums.length - 1`; for type 2, `0 <= index <=
nums.length - 1` and `1 <= val <= 10^5`.

## Approaches

Being a peak is a 0/1 flag per index that depends only on the index and
its two neighbours, so an update can change at most three flags, and a
count over `[l, r]` is the sum of the flags strictly inside it. Every
arm keeps the flags in a structure that sums a range and changes one
flag quickly.

| file | mechanism |
|---|---|
| `peaks.kara` ★ | a `Fenwick` struct over the flags; a count is two prefix sums, an update takes the three old flags out and puts the three new ones in. O((n + q) log n) |
| `peaks_segment.kara` | a bottom-up segment tree in one `Vec` of twice a power of two, a count walking the half-open leaf range up, an update rewriting each of the three leaves and its ancestors. O((n + q) log n) |
| `peaks_blocks.kara` | the flags cut into blocks of about sqrt(n), each block's count kept; a count adds whole blocks and the loose flags at either end; the peak test is a closure. O(n + q sqrt(n)) |
| `peaks_tree.kara` | a recursive segment tree, a `Tree` struct whose `set` descends to a leaf and whose `sum` splits the asked range across the children. O((n + q) log n) |
| `peaks_solution.kara` | a Rust solution as LeetCode's Rust users write it: a binary indexed tree in an `i32` `Vec` with nested `update`, `query` and `peak` functions; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 5 lines: LeetCode's two examples and a zigzag
`[1, 3, 1, 3, 1, 3, 1]` whose peaks come and go as its values change;
100000 values with 100000 queries, the constraints' largest, a third of
them updates, over values of 1 to 100000, its answers folded; then 3000
random arrays of 3 to 15 values of 1 to 5 with 1 to 12 queries each,
folded into a checksum. `peaks.py` mirrors the ★ arm, and its output is
byte-identical.

```
[0]
[0, 1]
[3, 2, 0, 2]
66518 counts, sum 242622217, checksum 229135550
3000 random arrays: count sum 6485, checksum 161820220
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: the queries are replayed on a copy of the array, and
each count looks at every index strictly inside `[l, r]` for one greater
than both its neighbours. It draws 2000 random arrays of 3 to 12 values
of 1 to 6, with 1 to 10 queries each, all before any arm answers.

| | property |
|---|---|
| P1 | the counts are the literal reading's |
| P2 | the array and every query mirrored end to end: the same counts |
| P3 | every value, and every update's value, doubled: the same counts |
| P4 | every update made twice in a row: the same counts |
| P5 | each count is at least 0 and at most (r - l) / 2, as no two peaks are neighbours |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 arrays, count sum 3003: checksum
40324025, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same arrays and queries gives the
same sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the left end counted as a possible peak | P1 469, P2 742, P5 46, P6 469 |
| M2 | ★: the old flags read at the updated index only | P1 523, P4 522, P5 285, P6 523 |
| M3 | segment: a value equal to its left neighbour counted as a peak | P1 457, P2 557, P6 457 |
| M4 | segment: the right neighbour's flag never refreshed | P1 117, P2 224, P5 1, P6 117 |
| M5 | blocks: a whole block taken one past the range | P1 72, P2 136, P5 9, P6 72 |
| M6 | blocks: a block's count only ever raised | P1 148, P2 119, P4 138, P5 28, P6 148 |
| M7 | tree: the right end counted as a possible peak | P1 730, P2 1014, P5 352, P6 730 |
| M8 | tree: the right child left out of a split range | P1 1130, P6 1130 |
| M9 | solution: the right neighbour's flag never refreshed | P1 129, P2 248, P5 3, P6 129 |
| M10 | solution: a value equal to its left neighbour counted as a peak | P1 457, P2 557, P6 457 |

## Benchmarks

The bench runs the ★ arm on 4 arrays of 100000 values of 1 to 100000
with 100000 queries each, the constraints' largest, a third of them
updates, all drawn before any is answered, each answered 3 rounds over,
in all five languages. Every implementation prints `4 arrays of 100000
values and 100000 queries, 3 rounds: count sum 2918573316, checksum
227030133`.

BENCHTAB

## Verification

All five arms print the same output as `peaks.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

Every arm checked clean as written. The differential needed one change:
`queries.iter().filter(..).collect()` into a `Vec[Vec[i64]]` was refused
(`borrow_projection_copy`, the items being borrowed from `queries`), and
`.cloned()` before `collect`, as the diagnostic says, was added.

LeetCode's Rust template, with the glue, took one `karac fix` run,
which reported 61 fixes; a second run found nothing left. The three
functions nested in `count_of_peaks` were moved to the top level, their
`usize` parameters becoming `i64`, their `&Vec<i32>` and `&mut
Vec<i32>` parameters `ref Vec[i32]` and `mut ref Vec[i32]`, and `let mut
s = 0` in `query` gaining `: i32`; `struct Solution {}` was added; the
`mut nums: Vec<i32>` parameter became `nums: own Vec[i32]` with a `let
mut nums = nums;` rebinding; each `Vec<..>` became `Vec[..]`, `vec![0i32;
n + 1]` became `Vec.filled(n + 1, 0i32)` and `Vec::new()` `Vec.new()`;
the `q[..] as usize` casts became `as i64`; `&bit`, `&nums` and `&mut
bit` arguments became `bit`, `nums` and `mut bit`; `&&` became `and`;
and in the glue `|&x|` lost its `&` and `Solution::` became `Solution.`.
The `k.wrapping_neg()` calls, the `x as i32` and `x as i64` casts and
the `lo..=hi` ranges were kept as written.
