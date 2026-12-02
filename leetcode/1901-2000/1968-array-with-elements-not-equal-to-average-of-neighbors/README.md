# 1968. Array With Elements Not Equal to Average of Neighbors

You are given a 0-indexed array `nums` of distinct integers. You want to
rearrange the elements in the array such that every element in the
rearranged array is not equal to the average of its neighbors. More
formally, the rearranged array should have the property such that for
every `i` in the range `1 <= i < nums.length - 1`, `(nums[i-1] +
nums[i+1]) / 2` is not equal to `nums[i]`. Return any rearrangement of
`nums` that meets the requirements.

```
nums = [1,2,3,4,5]  ->  [1,2,4,5,3], or any valid order
nums = [6,2,0,9,7]  ->  [9,7,6,2,0], or any valid order
```

**Constraints:** `3 <= nums.length <= 10^5`; `0 <= nums[i] <= 10^5`.

The arms are `fn rearrange_array(nums: Vec[i64]) -> Vec[i64]`. Any valid
order is an answer, and the arms give different ones, so the harness
prints `ok` for each answer that holds the same values and has no
element the average of its neighbours, `bad` otherwise.

## Approaches

| file | mechanism |
|---|---|
| `rearrange_array.kara` ★ | sorted, then each pair after the first swapped, which zigzags the values; every middle element is above both neighbours or below both, so with distinct values none is their average. O(n log n) |
| `rearrange_array_halves.kara` | sorted, the smaller half put at the even places and the larger half at the odd ones. O(n log n) |
| `rearrange_array_wiggle.kara` | one pass and no sort: each value swapped with the one before it when the pair runs the wrong way for its place, rising into odd places and falling into even ones. O(n) |
| `rearrange_array_deque.kara` | sorted into a `VecDeque`, then taken from the front and the back in turn, smallest, largest, next smallest, and on, by a `while let` over an `if` that picks the end. O(n log n) |
| `rearrange_array_solution.kara` | a Rust solution as LeetCode's Rust users write it (`sort_unstable`, then `swap` over `(1..n.saturating_sub(1)).step_by(2)`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`ok ok`);
five edges, three rising, three falling, already zigzag, an arithmetic
run of four, and the extremes of the values (`ok ok ok ok ok`); the
constraints' most, 10^5 values, every value from 0 rising, the same
falling, and 10^5 distinct values from 0 to 10^5 at random (`the most:
ok ok ok`); and 3000 random cases of 3 to 10 distinct values from 0 to
20 (`3000 random cases: 3000 valid`). `rearrange_array.py` mirrors the ★
arm, and its output is byte-identical; Python's literal reading, every
order of the values tried with the average taken as a fraction, finds
the ★ arm's answer among the valid orders on 3000 random cases of 3 to 7
values. Every arm gives the same output under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the four Kāra arms and the harness check clean as first
written, `while let Some(x) = if front { d.pop_front() } else {
d.pop_back() }` among them. The Rust solution takes 13 fixes by `karac
fix`'s count, and its diff is: `struct Solution {}` added; `Vec<i32>` to
`Vec[i32]`; the parameter `mut nums` to `nums: own Vec[i32]` with `let
mut nums = nums;` in the body; `sort_unstable()` to `sort()`; the
patterns `|&x|` to `|x|`; and in the adapter, `Solution::` to
`Solution.`. Its `saturating_sub` and `step_by` stand as written. Every
arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: every order of the values, built place by place, and those
where no middle element is the average of its neighbours, `2 * p[i] ==
p[i - 1] + p[i + 1]` never holding, gathered by key in a `Set[String]`.
It runs 2000 random cases of 3 to 6 distinct values from 0 to 15. Each
arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally: the answer is one of the valid orders |
| P2 | each value `v` made `100 - v` still gets a valid order |
| P3 | the values in reverse order still get a valid order |
| P4 | an answer handed back in gets a valid order |
| P5 | each value `v` made `2v + 1` still gets a valid order |
| P6 | the same values as the ★ arm's answer |

As first written, check gave it two warnings, a `.clone()` handed to a
borrowing parameter (W0300), and `karac fix` drops both, 2 fixes; one of
the two is a `mut ref Vec[i64]` handed on where a borrow is asked. All
60,000 checks pass on every arm: `2000 cases: checksum 103733889, 60000
checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`,
`karac build` and `karac __mir-llvm-run`. Python, over the same cases,
gives the same checksum of the ★ arm's answers.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash. Three
edits drafted first were set aside before any run as equivalent, since
every order that alternates smaller and larger values is valid: the ★
arm's swaps begun at the first pair, the halves arm's larger half laid
down falling, and the wiggle arm's test turned around, which zigzags the
other way. M10 is near one of them: each of the solution's swaps a place
earlier alternates too, and fails only on an even length, whose last two
values are left in order.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the last pair of an odd-length list left unswapped | P1 74, P2 93, P3 74, P4 74, P5 74 |
| M2 | ★: every third pair swapped, not every other | P1 91, P2 98, P3 91, P4 91, P5 91 |
| M3 | halves: the smaller half one too short on an odd length | P1 991, P2 991, P3 991, P4 499, P5 991, P6 991 |
| M4 | halves: the values split into halves unsorted | P1 173, P2 173, P3 169, P4 146, P5 173 |
| M5 | wiggle: the first pair left as it came | P1 50, P2 55, P3 56, P4 50, P5 50 |
| M6 | wiggle: the last pair left as it came | P1 74, P2 70, P3 70, P4 74, P5 74 |
| M7 | deque: every value taken from the front | P1 721, P2 721, P3 721, P4 721, P5 721 |
| M8 | deque: the values put in the deque unsorted | P1 155, P2 155, P3 186, P4 131, P5 155 |
| M9 | solution: every pair after the first swapped in turn, not every other | P1 395, P2 385, P3 395, P4 395, P5 395 |
| M10 | solution: each pair swapped one place earlier | P1 73, P2 76, P3 73, P4 73, P5 73 |

## Benchmarks

The bench draws ten lists of 10^5 distinct values from 0 to 10^5, in
random orders, once, and makes 100 calls of the ★ arm, each on the list
the checksum so far picks, every value of the answer folded into the
checksum. Each language sorts its own way: Kāra's `sort` and Rust's
`sort`, both stable, C's `qsort` with a comparison function, Go's
`slices.Sort` and Python's `sorted`. Every implementation prints `100
calls: checksum 751773259`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.24 s against Rust's 0.48 s (0.39 s with
overflow checks on), C's 1.5 s and Go's 1.1 s; Python takes 4.9 s.
