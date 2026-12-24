# 1940. Longest Common Subsequence Between Sorted Arrays

Given `arrays`, a list of strictly increasing integer arrays,
return the values that appear in every array, in ascending order
(the longest common subsequence of the sorted arrays is exactly
their intersection).

```
arrays = [[2,5,8],[1,2,8,9]]       ->  [2,8]
arrays = [[1,4,7],[1,2,4,7],[1,4,6]] ->  [1,4]
arrays = [[1,3],[2,4]]             ->  []
```

**Constraints:** each array is strictly increasing. The harness
big line uses 24 arrays over the candidates 0..20000, and the
shown cases also cover a single array and an empty array, which
all three arms handle.

Each arm takes `Vec[Vec[i64]]` and returns `Vec[i64]` (the
solution arm as `Solution.longest_common_subsequence`, taking
`own Vec[Vec[i64]]`; the brute arm as
`longest_common_subsequence_brute`).

## Approaches

| file | mechanism |
|---|---|
| `longest_common_subsequence.kara` ★ | k-way pointers, one per array: take the largest head, advance every pointer below it, emit and advance all when the heads agree; the first array to run out ends the scan. O(total elements) |
| `longest_common_subsequence_solution.kara` | the Solution template's arm: fold `Set` intersection over the arrays, then collect and sort the survivors. O(total) expected |
| `longest_common_subsequence_brute.kara` | count occurrences of every value in a `Map`, then keep the first array's values whose count equals the number of arrays (strictly increasing arrays mean at most one occurrence per array). O(total) expected |
| `differential.kara` | the three arms against a binary-search membership oracle, five more properties |

No language gap shaped the solution arm: the natural `Set` idioms
all exist and were probed with `karac check` and run --
`iter().collect()` into a `Set[i64]`, `Set.intersection`,
`is_subset`, `contains`, `retain`, and collecting a `Set` back
into a `Vec` -- so the fold is written directly, with no
workaround. (`is_superset` exists too, but takes a `Set`, not a
`SortedSet`.)

All three arms print the same 3 lines: LeetCode's three examples
plus `[[7]]`, `[[1,2,3]]`, `[[],[1,2]]`, three copies of
`[1,2,3]`, `[[-5,0,5],[-5,5,9],[-1,0,5]]`, `[[1,2],[2,3],[3,4]]`
and `[[10,20,30],[20]]`
(`[2, 8] | [1, 4] | [] | [7] | [1, 2, 3] | [] | [1, 2, 3] | [5] | [] | [20]`);
a big case of 24 arrays over the candidates 0..20000 with every
10th value planted in all of them and each other candidate kept
when its LCG draw is 0 mod 3 (`big case: 24 arrays, 191952
elements, result 2000 values, checksum 532748475` -- exactly the
planted values); and 2000 random cases of 1 to 5 arrays over the
candidates 0..hi (hi from 5 to 39), each candidate kept when its
draw is 0 mod 3 (`2000 random cases: 1037 nonempty, checksum
965191425`). Checksums fold the result length then each element
as `(check * 131 + got) % 1000000007`. The brute arm is O(total),
so it runs the same harness unchanged.
`longest_common_subsequence.py` mirrors the ★ arm, and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and an oracle
that keeps each value of the first array that binary search finds
in every other array. 1500 random cases from the same generation
recipe as the arms.

| | property |
|---|---|
| P1 | the three arms equal the binary-search oracle |
| P2 | reversing the array order changes nothing |
| P3 | the result is strictly increasing and a subset of every array |
| P4 | the result is no longer than the shortest array |
| P5 | duplicating an array preserves the answer |
| P6 | the arms agree |

All 15,000 checks pass: `1500 cases: checksum 43644269, 15000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 30 rounds of 8 sorted arrays over the
candidates 0..20000 from the LCG: every 10th value is planted in
all 8 arrays and each other candidate is kept when its draw is
even, so each array holds about 11000 values and the common
subsequence holds the 2000 planted values plus whatever filler
all 8 arrays happened to keep. Each round's result (length, then
elements) folds into the checksum. Every implementation prints
`30 rounds of 8 sorted arrays over 0..20000: checksum 287684433`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 1.9
at the start and 1.8 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 72 ms, Rust 74 ms (75 ms with overflow checks on), C
52 ms, and Python 3.51 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
