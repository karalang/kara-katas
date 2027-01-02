# 3731. Find Missing Elements

Given an integer array `nums` of
unique integers that originally held
every integer in a certain range,
some integers may have gone missing,
but the smallest and largest of the
range are still present. Return the
sorted list of all the missing
integers in the range, or an empty
list if none are missing.

```
nums = [1, 4, 2, 5] -> [3]
nums = [7, 8, 6, 9] -> []
nums = [5, 1] -> [2, 3, 4]
```

This is a public problem; the
statement, examples and constraints
follow the LeetCode problem
(verified against secondary sources
2027-01-01). Constraints: `2 <=
nums.length <= 100`, `1 <= nums[i]
<= 100`, and the values are unique.
Each arm takes `nums: ref Vec[i64]`
and returns `Vec[i64]` (the Solution
arm as
`Solution.find_missing_elements`, the
brute arm as
`find_missing_elements_brute`). The
arms also answer outside those
bounds: the empty array and a
singleton answer `[]`, and
duplicates or negative values follow
the same rule.

The traps are enumerating the whole
constraint range instead of the
actual `[min, max]` (`[7, 8, 6, 9]`
answers `[]`, not the values below 6
or above 9), including an endpoint
in a gap, and forgetting the input
arrives unsorted. Uniqueness is
what makes the answer length exactly
`(max - min + 1) - nums.length`.

## Approaches

The star arm sorts a copy ascending
and enumerates each gap: between
adjacent values `a[i]` and `a[i + 1]`
every integer strictly between them
is missing, and no other integer in
`[min, max]` is, so the gaps in
order build the answer already
sorted. The Solution arm never
sorts: it puts every value in a
`Set` while tracking the minimum
and maximum, then walks the integers
strictly between them in increasing
order and collects each one the set
does not contain. The brute arm is
the literal definition with no sort
and no set: find the extremes by
scanning, then test every integer
strictly between them against the
array itself with a linear `contains`
scan. The differential oracle is a
presence bitmap over the offset
range `[min, max]`, marking each
value at index `value - min` and
collecting the unmarked offsets --
direct addressing, sharing no
mechanism with any arm.

| file | mechanism |
|---|---|
| `find_missing_elements.kara` ★ | sort a copy, enumerate the gaps between adjacent values; `O(n log n + output)` |
| `find_missing_elements_solution.kara` | `Set` membership plus an increasing walk from `min + 1` to `max - 1`; `O(n + range)` average |
| `find_missing_elements_brute.kara` | literal definition: extremes by scan, linear `contains` test per candidate; `O(range * n)` |
| `differential.kara` | three arms against a presence-bitmap oracle; structured cases, every subset of size >= 2 of {1..10} and of {-4, -1, 0, 3, 4, 9}, 200 big cases, 1000 random cases, scale cases |

Idiomatic probing notes.
`nums.clone()`, `a.sort()`,
`Set[i64]` with `Set.new()`, `insert`
and `contains`, `nums.contains(x)`,
`Vec.filled(hi - lo + 1, false)`,
`Vec` equality, `f"{vec}"` printing
(`[2, 3, 4]`) and `nums.swap(i, j)`
were probed with `karac check` and
runs and work as written. The kata
needed no workaround
(classification: none).

Mend probing notes. There is no
`karac mend` subcommand in this karac
(kara-wt-kata, checked `--help`
2027-01-01); the mend loop here is
`karac check --output=json` plus
`karac fix` on copies of the star arm
in `/tmp` with likely user mistakes
introduced. Three probes were run.
(1) Python `ans.append(x)`:
`error[E0236]: there is no
'Vec.append': one element is added
with 'v.push(x)' (Python's
'list.append'), and another list's
elements with 'v.extend(b)'`, with a
machine-applicable fix to
`ans.push(x)`; `karac fix` applies it
and the fixed copy checks and runs
byte-identical. (2) Python
`for x in range(a[i] + 1, a[i + 1])`:
`error[E0100]: 'range(n)' is Python:
Kāra writes the range '0..n' ('a..b'
for 'range(a, b)'), and
'(a..b).step_by(s)' for a step`, with
a machine-applicable fix to
`a[i] + 1..a[i + 1]`; `karac fix`
applies it and the fixed copy checks
and runs byte-identical. (3) Python
`nums.copy()` for the sorted copy's
source: only the generic
`error[E0236]: no method 'copy' on
type 'Vec'`, with no hint naming
`clone()` and no machine-applicable
fix -- `karac fix` reports `(no
fixable diagnostics ...)` and leaves
the copy unchanged and still failing
`karac check`. Unfiled actionable
gap candidate (no duplicate found in
the 3701-3800 kata READMEs, checked
2027-01-01): Python's `list.copy()`
on a `Vec` should draw the same
style of diagnostic as `append` in
(1), naming `v.clone()` with a
machine-applicable fix. Gaps filed:
none; duplicate: none found;
unfiled: the `copy()` candidate in
(3).

All three arms print the same 3
lines: the structured cases `[3] []
[2, 3, 4] [] [] [2] [2, 3, 4, 5, 6,
7, 8, 9] [] [] [3, 5, 7] [3, 5, 7]
[3, 5, 6, 8, 9, 10] [2, 4, 5, 6, 7,
8] [] [] [2, 3] [-2, 0, 1] [1, 2, 3,
4] [8, 9] [4, 5]`, a big case of 200
generated arrays (n = 60 unique
values, first value 1..5, each later
value up by 1..3 so 0..2 integers
are missing between neighbours,
Fisher-Yates shuffled; LCG seed
3731; answer lengths range 41..77)
(`big case: checksum 886985127`), and
1000 random cases (n in 2..12, same
generation, seed fresh; 56 answers
are empty and 354 have at least 8
missing values) (`1000 random cases:
checksum 223998951`). The checksum
fold is `((check * 131 + v) %
1000000007 + 1000000007) %
1000000007`, applied to each
answer's length and then its values,
so every language agrees.
`find_missing_elements.py` mirrors the
★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the presence-bitmap oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is strictly increasing, every value lies strictly between `min` and `max` and is absent from `nums`, and the answer is invariant under reversing the input |
| P6 | the LeetCode examples and structured cases: [3], [], [2, 3, 4], [], [], [2], [2..9], [], [], [3, 5, 7], [3, 5, 7], [3, 5, 6, 8, 9, 10], [2, 4, 5, 6, 7, 8], [], [], [2, 3], [-2, 0, 1], [1, 2, 3, 4], [8, 9], [4, 5] |
| P7 | every subset of size >= 2 of {1..10} (1013 cases) and of {-4, -1, 0, 3, 4, 9} (57 cases) |
| P8 | the 200 big cases fold to 886985127, answer lengths ranging 41..77 (oracle-checked) |
| P9 | the 1000 random cases fold to 223998951 |
| P10 | 56 random answers are empty and 354 have at least 8 missing values |
| P11 | the star arm is deterministic |
| P12-P15 | scale: the 100000 evens 200000 down to 2 miss the 99999 odds 3..199999 (star and Solution), the evens 4000 down to 2 miss 1999 odds (brute), and the oracle on `[1, 100000]` answers 99998 values 2..99999 |

All 17,058 checks pass: `1000 cases:
checksum 223998951, 17058 checks
over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 5000
cases generated in the loop, each 128
unique values (first value 1..5, each
later value up by 1..3, so 0..2
integers are missing between
neighbours) Fisher-Yates shuffled,
LCG seeded 3731 continuing across
cases; generation is inside the timed
region. Every implementation prints
`5000 cases: checksum 502863117`,
verified on Kara (`karac check` and
`karac __mir-run`), Rust (with and
without overflow checks), C and
Python. `bench.sh` is generated by
`scripts/new-bench.sh`; Go untested,
no Go toolchain here.

BENCHTAB

Measured whole-process medians 2027-01-01 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~1.7-2.0, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 32 ms |
| Rust (`rustc -O`) | 35 ms |
| Rust (`rustc -O`, overflow-checks) | 38 ms |
| C (`clang -O3`) | 73 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.85 s |
