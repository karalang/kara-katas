# 3400. Maximum Number of Matching Indices After Right Shifts

Given two integer arrays `nums1` and `nums2` of the same
length, an index `i` is matching when `nums1[i] == nums2[i]`.
A right shift moves the element at index `i` to index
`(i + 1) % n`. Return the maximum number of matching
indices achievable after any number of right shifts on
`nums1`.

```
nums1 = [3,1,2,3,1,2], nums2 = [1,2,3,1,2,3]  ->  6
nums1 = [1,4,2,5,3,1], nums2 = [2,3,1,2,4,6]  ->  3
```

**Constraints:** `nums1.length == nums2.length`;
`1 <= nums1.length, nums2.length <= 3000`;
`1 <= nums1[i], nums2[i] <= 10^9`. The arms also honour
the empty pair (no indices, so `0`), which the harness
exercises. Each arm is
`fn maximum_matching_indices(nums1: Vec[i64], nums2: Vec[i64]) -> i64`
(the solution arm as
`Solution.maximum_matching_indices`; the brute arm as
`maximum_matching_indices_brute`).

## Approaches

| file | mechanism |
|---|---|
| `maximum_number_of_matching_indices_after_right_shifts.kara` ★ | count offset votes: an element at index `i` of `nums1` lands on index `j` of `nums2` after `k = (j - i) mod n` right shifts, so every equal-valued pair `(i, j)` votes for that one shift; a `Map` from each value to its indices in `nums2` means only equal pairs are visited, a second `Map` tallies votes per shift, and the answer is the largest tally |
| `maximum_number_of_matching_indices_after_right_shifts_solution.kara` | the Solution template's arm: try every shift `k` in `0..n`, spelling the shifted array as the last `k` elements chained before the first `n - k` (`nums1[n-k..].iter().chain(nums1[..n-k].iter())`), `zip` against `nums2`, `filter` the equal pairs and `count` them; the answer is the `max` score |
| `maximum_number_of_matching_indices_after_right_shifts_brute.kara` | the operation simulated literally: score a working copy of `nums1` against `nums2` index by index, then perform one right shift on the copy (`pop` the last element, `insert` it at the front), for all `n` rotations |
| `differential.kara` | the three arms against a literal-rotation oracle (every rotation scored by the index formula `(i - k) mod n`), nine more properties |

Idiomatic probing notes. Everything the arms want is
there: `Map.entry(v).or_insert([]).push(j)` builds the
value-to-indices map in one line, `counts.get(k).unwrap_or(0)`
tallies votes without a match, `counts.values().max().unwrap_or(0)`
reads the answer off (and gives `0` for the empty pair,
where no votes exist), the solution arm's chained-slice
`zip`/`filter`/`count` pipeline with a closure capturing
both arrays inside `(0..n).map(...).max()`, and the brute
arm's `pop`/`insert(0, last)` rotation all work as
written. No feature gap is filed.

All three arms print the same 3 lines: the examples above
plus `[]/[]`, `[5]/[5]`, `[5]/[6]`, `[1,2,3]` against
itself and both its rotations, `[1,1,1]/[1,1,1]`,
`[1,1,2]/[1,2,1]`, `[1,4,2,3]/[1,3,2,4]`,
`[1,1,2,3]/[1,3,3,2]`, `[1,2]/[2,1]`,
`[1,2,3,4]/[5,6,7,8]`, and `[2,2,1]/[2,1,2]`
(`6 3 0 1 0 3 3 3 3 3 2 2 2 0 3`); a big case, length
3000 with `nums1[i] = i % 100 + 1` and
`nums2[i] = (i + 37) % 100 + 1`, aligned everywhere by 63
right shifts (`big case: 3000`); and 2000 random cases
from the LCG (length 1..60, values from `1..=m` for `m`
in 1..10, both arrays from the same stream)
(`2000 random cases: checksum 440866433`). The checksum
folds each answer in as
`check = (check * 131 + got) % 1000000007`.
`maximum_number_of_matching_indices_after_right_shifts.py`
mirrors the ★ arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal-rotation oracle: score every rotation `k` by the
index formula (position `i` holds the element originally
at `(i - k) mod n`) and take the best -- no arm scores
rotations this way. 1500 random cases from the LCG
(length 1..40, values from `1..=m` for `m` in 1..8).

| | property |
|---|---|
| P1 | the three arms equal the literal-rotation oracle |
| P2 | pre-rotating `nums1` preserves the answer |
| P3 | pre-rotating `nums2` preserves the answer |
| P4 | shifting every value in both arrays up by 1000 preserves the answer |
| P5 | scaling both arrays by 7 and adding 1 preserves the answer |
| P6 | swapping the arrays preserves the answer |
| P7 | reversing both arrays preserves the answer |
| P8 | bounds and attainment literally: the answer is in `0..=n`, some rotation scores exactly it, none scores more |
| P9 | a `nums2` that is a rotation of `nums1` matches everywhere; constant arrays match everywhere or nowhere |
| P10 | the arms agree |

All 25,500 checks pass: `1500 cases: checksum 956362497,
25500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 500 random array pairs from
the LCG (length 2000..2500, values in 0..32767, so equal
pairs are sparse -- about `n^2/32768` per case -- and the
work is building the value-to-indices map), folding each
case's answer into the checksum. Every implementation
prints `500 random cases: checksum 677284173`; that sink
was verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed region for
every implementation.

BENCHTAB

Measured by hand under the build lock (load average about
2.3 at the start and 2.7 at the end, with sibling katas
benching on the same VM, so the medians are soft), one
warmup run then medians of 5 runs: Kara 224 ms, Rust
261 ms (279 ms with overflow checks on), C 25 ms, and
Python 1.8 s (median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.
