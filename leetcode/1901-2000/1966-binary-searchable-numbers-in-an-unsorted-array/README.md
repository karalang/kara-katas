# 1966. Binary Searchable Numbers in an Unsorted Array

Given an array `nums` of unique integers, a random-pivot binary
search for a target picks a random pivot in the current interval:
if the pivot is smaller than the target it discards the pivot and
everything to its left, and if the pivot is larger it discards the
pivot and everything to its right. Return how many values in
`nums` are guaranteed to be found, whatever pivots are picked.

```
nums = [7]       ->  1
nums = [-1, 5, 2] ->  1
nums = [1, 3, 2]  ->  1
```

**Constraints:** the values in `nums` are unique. The harness big
line uses a block-shuffled permutation of 100000 elements; the
brute arm's pivot recursion keeps its random cases to 1 to 8
elements.

Each arm is `fn binary_searchable_numbers(nums: Vec[i64]) -> i64`
(the solution arm as `Solution.binary_searchable_numbers`, taking
`own Vec[i64]`; the brute arm as
`binary_searchable_numbers_brute`). A value is guaranteed found
iff it is greater than everything to its left and smaller than
everything to its right: a larger element on the left (or a
smaller one on the right), chosen as the first pivot, discards the
target's own side, while with neither present every pivot keeps
the target in the interval until the target itself is chosen. So
a sorted array answers its length and a reversed one answers 0
(unless it has a single element).

## Approaches

| file | mechanism |
|---|---|
| `binary_searchable_numbers.kara` ★ | prefix-max and suffix-min arrays by index scan; count where the value equals both. O(n) |
| `binary_searchable_numbers_solution.kara` | the Solution template's arm: `iter().scan(...)` carries the running maximum, `iter().rev().scan(...)` the running minimum, then `zip` lines value/prefix/suffix up for `filter`/`count`. O(n) |
| `binary_searchable_numbers_brute.kara` | the search literally, for every target and every pivot choice: recursion on the interval, discarding the pivot's side as the search would, failing if a choice discards the target. Exponential in the array length |
| `differential.kara` | the three arms against a pairwise left/right oracle, five more properties |

One language gap shaped the solution arm: `scan`, `rev`, `zip`,
`filter` and `count` all work as written, but reversing the suffix
scan by chaining `.collect().iter()` in one expression is `E0236`
-- the intermediate `collect()` has an open type with nothing to
settle it. The reversed suffix therefore needs its own typed
binding (`suffix_rev`) before `.iter().rev()` can be called on
it, and the `scan` closure returns `Option[(state, out)]` per
element as `scan` requires.

The star and solution arms print the same 3 lines: the examples
above plus `[1, 2, 3, 4, 5]`, `[5, 4, 3, 2, 1]`, `[2, 1]`,
`[1, 2]`, `[3, 1, 2]`, `[2, 3, 1]`, `[-5, -1, 0, 10]`,
`[10, -5, 0]` and `[1, 4, 2, 3]` (`1 1 5 0 1 0 2 0 0 4 0 1`); a
block-shuffled permutation of 100000 elements (blocks of 16
consecutive values, each block Fisher-Yates shuffled within
itself from the LCG, so the value ranges increase block by block
-- a purely shuffled permutation this size almost always has no
searchable number, the expected count being about 2 / n)
(`big array: 100000 elements, 875 searchable`); and 2000 random
shuffled permutations of 1 to 12 distinct values (`2000 random
cases: 983 searchable, checksum 580157241`).
`binary_searchable_numbers.py` mirrors the ★ arm, and its output
is byte-identical. The brute arm prints the same first line, then
2000 small random cases of 1 to 8 elements from the same
generation recipe (`2000 small random cases: 1299 searchable,
checksum 506951364`), since its pivot recursion cannot take the
big line.

## Differential

`differential.kara` holds copies of the three arms and a pairwise
oracle (a value counts iff every element to its left is smaller
and every element to its right is larger, checked pair by pair).
1500 random shuffled permutations of 1 to 8 distinct values.

| | property |
|---|---|
| P1 | the three arms equal the pairwise oracle |
| P2 | the sorted ascending copy answers n |
| P3 | the sorted descending copy answers 0 (1 when n is 1) |
| P4 | an answer of n implies the array is strictly increasing |
| P5 | appending a new maximum adds exactly one searchable number |
| P6 | the arms agree |

All 13,500 checks pass: `1500 cases: checksum 230930883, 13500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 100 rounds of 50000-element
block-shuffled permutations from the LCG: blocks of 16 consecutive
values, each block Fisher-Yates shuffled within itself, so the
value ranges increase block by block and the per-round count is
substantial and varying (a purely shuffled permutation this size
almost always answers 0). Every implementation prints `100 rounds
of 50000 block-shuffled: checksum 567206783`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.6
at the start and 1.5 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 56 ms, Rust 132 ms (134 ms with overflow checks on),
C 131 ms, and Python 4.85 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
