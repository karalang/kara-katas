# 3729. Count Distinct Subarrays Divisible by K in Sorted Array

Given an integer array `nums` sorted in non-
descending order and a positive integer `k`,
a subarray (a contiguous, non-empty
sequence) is good if the sum of its elements
is divisible by `k`. Return the number of
distinct good subarrays of `nums`; subarrays
are distinct if their sequences of values
are not identical. For example there are 3
distinct subarrays in `[1, 1, 1]`, namely
`[1]`, `[1, 1]` and `[1, 1, 1]`.

```
nums = [1,2,3], k = 3 -> 3
  ([1,2], [3], [1,2,3])
nums = [2,2,2,2,2,2], k = 6 -> 2
  ([2,2,2], [2,2,2,2,2,2])
```

This is a public problem; the statement,
examples and constraints follow the LeetCode
problem. Constraints: `1 <= nums.length <=
10^5`, `1 <= nums[i] <= 10^9`, `nums` is
sorted in non-descending order, `1 <= k <=
10^9`. Each arm takes `nums: ref Vec[i64]`
and `k: i64` and returns `i64` (Solution as
`Solution.num_good_subarrays`, brute as
`num_good_subarrays_brute`); the answer is
at most about `5 * 10^9`, so `i64` is load-
bearing.

The trap is counting by position: `[2, 2, 2,
2, 2, 2]` with `k = 6` has 5 positional good
subarrays but only 2 distinct ones.
Sortedness is what makes distinctness
tractable -- two identical value sequences
at different positions force every element
between them to that same value, so
duplicates live only inside maximal runs of
equal values. The other traps are forgetting
the empty prefix (subarrays starting at
index 0), subtracting run lengths whose sum
is not divisible, and overflow: a raw prefix
sum reaches `10^14` and `h * v` reaches
`10^14`, so remainders are reduced at every
step.

## Approaches

The star arm counts positionally, then
corrects: a `Map` from prefix-sum remainder
modulo `k` to its frequency (seeded with the
empty prefix at remainder 0) counts every
good subarray by position, and then each
maximal run of length `m` of value `v`
subtracts the surplus `m - h` for every
length `h` with `h * v` divisible by `k`,
since that sequence was counted `m - h + 1`
times but is one distinct subarray. The
Solution arm never overcounts: ends inside a
maximal run are queried against a remainder
`Map` holding only prefixes from before the
run, and the run's own prefixes are inserted
only afterwards, so a good subarray wholly
inside a run is counted once, from the run's
first element, while subarrays starting
inside the run and ending later are counted
when their end run is queried. The brute arm
transcribes the definition: enumerate every
start and end, accumulate the sum and the
comma-joined value sequence, and insert the
sequence into a `Set[String]` whenever the
sum is divisible by `k`; the answer is the
set size, and sortedness is never used. The
differential oracle materializes every
prefix remainder, sorts the list and counts
equal-remainder pairs combinatorially, then
removes run duplicates in closed form --
only run lengths that are multiples of `k /
gcd(v, k)` are divisible, and their surplus
is an arithmetic series.

| file | mechanism |
|---|---|
| `count_distinct_subarrays_divisible_by_k_in_sorted_array.kara` ★ | prefix-remainder `Map` positional count, then per-run surplus subtraction; `O(n)` average |
| `count_distinct_subarrays_divisible_by_k_in_sorted_array_solution.kara` | run-batched prefix remainders: query a run's ends against the pre-run `Map`, insert its prefixes after; `O(n)` average |
| `count_distinct_subarrays_divisible_by_k_in_sorted_array_brute.kara` | enumerate all subarrays, insert each divisible value sequence as a string key into a `Set`; `O(n^2)` substrings |
| `differential.kara` | three arms against a sorted-remainder-pairs plus closed-form run-surplus oracle; structured cases, every non-descending length <= 7 array over {1, 2, 3} at `k` in 1..7, 200 big cases, 1000 random cases, constraint-scale cases |

Idiomatic probing notes. `Map[i64, i64]`
with `counts.get(rem).unwrap_or(0)` and
indexed assignment, `struct Solution {}`
with `impl Solution`, `Set[String]` with
`insert(key.clone())` and `len()`, string
concatenation `key + f"{v},"`, nested
`Vec[Vec[i64]]` case literals,
`Vec.filled(100000, v)` and `join(" ")` were probed with `karac check` and runs
and work as written;
`counts.contains_key(rem)`, `counts[rem]`
and `counts[rem] += 1` variants also check.
The first brute draft wrote
`seen.insert(key)` and was refused with
`error[E0500]: value 'key' is moved inside a
loop and not assigned again before the next
iteration`, whose help names `key.clone()`
exactly. The kata needed no workaround
(classification: none).

Mend probing notes. There is no `karac mend`
subcommand in this karac (kara-wt-bugs-a,
checked `--help` 2027-01-01); the mend loop
here is `karac check --output=json` plus
`karac fix` on copies of the star arm in
`/tmp` with likely user mistakes introduced.
Three probes were run, and every fixed copy
checks and runs byte-identical to the star
arm. (1) Python `counts.get(rem, 0)` at both
sites: `error[E0202]: a map's 'get' takes
the key alone and returns an 'Option';
Python's 'd.get(k, default)' is Kara's
'd.get(k) ?? default'` -- `karac fix`
applies both sites, rewriting to
`counts.get(rem).unwrap_or(0)`; note the
message spells `??` while the machine edit
spells `unwrap_or`, and following the
message literally at the increment site,
`counts.get(rem) ?? 0 + 1`, parses as `?? (0
+ 1)` and draws
`warning[nil_coalesce_arithmetic]` W0326 --
emitted twice, identically, for the one
site, in both plain and JSON output, and
`karac fix` reports 2 fixes for the single
parenthesization it applies. (2) Python
`len(nums)`: `error[E0100]: undefined name
'len': 'len' is a method: 'v.len()'` --
`karac fix` rewrites it to `nums.len()`
exactly (counted as 2 fix parts). (3) Python
membership `rem in counts`: `error[E0236]:
'in' is Python's membership test: Kara asks
the collection, 'v.contains(x)'
('m.contains_key(k)' on a 'Map')` -- `karac
fix` rewrites it to
`counts.contains_key(rem)` exactly. Unfiled
actionable gap candidate (no duplicate found
in the ledger rows or the prepared kata-gap
rows, checked 2027-01-01): the duplicated
W0326 `nil_coalesce_arithmetic` diagnostic
for a single `??` site should be emitted
once. Gaps filed: none; duplicate: none
found; unfiled: the duplicated-W0326
candidate in (1).

All three arms print the same 3 lines: the
structured cases `3 2 3 1 1 3 1 0 1 3 4 6 2
1 15 5 2 2 2 0`, a big case of 200 generated
length-40 non-descending arrays (first value
1..5, each later value up by 0..2; `k` in
1..16 drawn after each array; LCG seed 3729;
answers range 40..810) (`big case: checksum
415107499`), and 1000 random cases (length
1..16, same generation, seed fresh; 279
answers are below the positional count, so
duplicates were actually removed, and 188
answer 0) (`1000 random cases: checksum
190798122`). The checksum fold is `((check *
131 + ans) % 1000000007 + 1000000007) %
1000000007`, so every language agrees. `coun
t_distinct_subarrays_divisible_by_k_in_sorte
d_array.py` mirrors the ★ arm, byte-
identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | `0 <= answer <=` the number of distinct subarrays, and at `k = 1` the answer equals that distinct total |
| P6 | the LeetCode examples and structured cases: 3, 2, 3, 1, 1, 3, 1, 0, 1, 3, 4, 6, 2, 1, 15, 5, 2, 2, 2, 0 |
| P7 | every non-descending array of length <= 7 over {1, 2, 3} at every `k` in 1..7 (833 cases) |
| P8 | the 200 big cases fold to 415107499, answers ranging 40..810 |
| P9 | the 1000 random cases fold to 190798122 |
| P10 | 279 random answers are below the positional count and 188 answer 0 |
| P11 | the star arm is deterministic |
| P12-P15 | constraint scale: 100000 copies of `10^9` at `k = 10^9` answer 100000 (star), 100000 copies of 1 at `k = 1` answer 100000 (Solution), 200 copies of 2 at `k = 2` answer 200 (brute), `[10^9, 10^9]` at `k = 10^9` answers 2 (oracle) |

All 13,346 checks pass: `1000 cases:
checksum 190798122, 13346 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 20000 cases
generated in the loop, each a non-descending
array of length 64 (first value 1..5, each
later value up by 0..2, so equal-value runs
are common) with `k` in 1..16 drawn after
the array, LCG seeded 3729 continuing across
cases; generation is inside the timed
region. Every implementation prints `20000
cases: checksum 901938893`, verified on Kara
(`karac check` and `karac run`), Rust (with
and without overflow checks), C and Python.
`bench.sh` is generated by `scripts/new-
bench.sh`; Go untested, no Go toolchain
here.

BENCHTAB

Measured whole-process medians 2027-01-01
(warmup + median of 5, Python median of 3;
KARAC_AUTO_PAR=0; VM load ~1.7-2.7, relative
only; sink identical kara/rust/rust-
overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 196 ms |
| Rust (`rustc -O`) | 98 ms |
| Rust (`rustc -O`, overflow-checks) | 138 ms |
| C (`clang -O3`) | 56 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 1.79 s |
