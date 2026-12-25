# 3569. Maximize Count of Distinct Primes After Split

You are given an array `nums` of length
`n` and a list of queries, each query
`[idx, val]`. The queries are applied
one at a time and persist: query `[idx,
val]` sets `nums[idx] = val`, and the
change stays in effect for every later
query. After each query, choose a split
point `k` with `1 <= k < n`, dividing
the array into the prefix `nums[0..k]`
and the suffix `nums[k..n]`, so as to
maximize the number of distinct prime
values in the prefix plus the number of
distinct prime values in the suffix.
Return the list of those maxima, one per
query, in order.

```
nums = [2,1,3,1,2], queries = [[1,2],[3,3]]
  -> [3,4]
nums = [2,1,4], queries = [[0,1]]
  -> [0]
```

In the first example, after `[1,2]` the
array is `[2,2,3,1,2]`: the distinct
primes are `{2,3}`, and `2` occurs on
both sides of every split, so the best
total is `2 + 1 = 3`. After `[3,3]` it
is `[2,2,3,3,2]`: splitting at `k = 3`
gives prefix primes `{2,3}` and suffix
primes `{3,2}`, total `4`, and no split
does better. In the second example the
update leaves `[1,1,4]`, which contains
no prime at all, so the answer is `0`.

**Constraints:** `n` and the number of
queries are each at most `5 * 10^4`, and
every value in `nums` and in the queries
is at most `10^5` (and at least `1`).
Each arm is `fn maximum_count(nums: ref
Vec[i64], queries: ref Vec[Vec[i64]]) ->
Vec[i64]` (the solution arm as
`Solution.maximum_count`; the brute arm
as `maximum_count_brute`), keeping
LeetCode's own method name
(`maximumCount`) for the question. No
arm mutates the caller's `nums`: each
clones it before applying the queries.
As a generality, an array of length at
most `1`, which has no split, answers
`0` per query.

## Approaches

One observation drives two of the three
arms. A prime value present in the array
contributes `1` to the two sides'
distinct count wherever the split falls,
plus one extra exactly when it occurs on
both sides. Writing the split position
as `p = k - 1` (the split falls after
index `p`, so `0 <= p < n - 1`), a prime
whose first occurrence is `f` and whose
last is `l` occurs on both sides exactly
for `p` in the half-open interval `[f,
l)`. So after each query the answer is
`(distinct prime values present) +
(maximum, over split positions `p`, of
the number of prime intervals `[f, l)`
covering `p`)`. The arms differ in how
they maintain or recompute that maximum:
the star arm keeps it incrementally
under point updates, the Solution arm
recomputes it from scratch after every
query, and the brute arm ignores the
observation entirely and tries every
split literally, so the differential can
check all three against an independent
prefix/suffix oracle.

| file | mechanism |
|---|---|
| `maximum_count.kara` ★ | sieve up to the largest value in `nums` or any query; one occurrence `SortedSet` per value (a `Vec` of sets sized `maxV + 1`, only prime slots ever filled); a lazy segment tree over the `n - 1` split positions storing interval-cover counts with range-add and root maximum, each present prime contributing its interval `[first, last)` and the distinct count kept separately; a point update removes the old value's interval, updates its set and the distinct count, re-adds its interval, and likewise for the new value, so each query costs `O(log n)` segment work |
| `maximum_count_solution.kara` | the Solution template's arm: apply the query to a clone, then recompute from scratch -- one scan records every prime value's first and last occurrence (tables sized `maxV + 1`, only touched values reset afterwards), a difference array accumulates `+1` at `first` and `-1` at `last` for each prime with `first < last`, and a sweep over split positions takes the maximum running sum; `O(n + distinct)` per query |
| `maximum_count_brute.kara` | the statement literally: after each query, every split `k` in `1..n` is tried, the distinct prime values of the prefix and of the suffix are collected into two fresh `Set`s (primality by trial division, no sieve), and the largest sum of the two set sizes is the answer; `O(q * n^2)` |
| `differential.kara` | the three arms against an independent oracle (distinct-prime counts of every prefix and every suffix built by incremental `Set` insertion from each end, primality by its own trial division, answer the maximum of `prefix[k] + suffix[k]`), fourteen more properties, and an exhaustive sweep of every length-3 array over `[1,2,3,4]` plus the structured harness cases |

Idiomatic probing notes. Probed and
working as written: a
`Vec[SortedSet[i64]]` built by pushing
`SortedSet.new()` once per value, then
`occ[value].insert(i)`,
`occ[value].remove(idx)` (returning
whether anything was removed),
`occ[value].len()`,
`occ[value].is_empty()`, and
`occ[value].min().unwrap()` /
`occ[value].max().unwrap()` for the
interval ends -- the natural first guess
`occ[value].first()` fails with
`error[E0236]: no method 'first' on type
'SortedSet': Kara's is 'min()'`, so
`min()`/`max()` are the spellings used;
recursion carrying `mx: mut ref
Vec[i64]` and `lz: mut ref Vec[i64]` for
the lazy segment tree, called with `mut
mx, mut lz`; `nums.clone()` so the
caller's array is never mutated;
`Vec.filled(maxv + 1, true)` for the
sieve and `Vec.filled(queries.len(), 0)`
for the length-at-most-1 generality;
`Set[i64]` with `insert` returning
whether the value was newly added (bound
to `_added` in the brute arm and
oracle); a `Vec[(Vec[i64],
Vec[Vec[i64]])]` of harness cases read
as `cases[i].0` and `cases[i].1`; tuple
returns `(Vec[i64], Vec[Vec[i64]])` for
generated cases; `queries[i].clone()`
where a query row must be copied into a
longer query list in the differential;
and the `Solution.maximum_count(nums,
queries)` call on the empty `struct
Solution {}`. No silent workarounds were
needed: every construct in the arms is
the natural spelling probed above.

All three arms print the same 3 lines.
The first line is the answers of the two
examples above (`3 4` and `0`) plus
extras, flattened in order: `[2,3]` with
`[[0,5]]`; `[1,1]` with `[[0,2],[1,2]]`
(a prime appearing, then duplicated
across the only split); `[2,2,2]` with
`[[1,3],[1,4]]`; all-composite
`[6,10,15]` with `[[0,2],[2,2]]`; the
length-1 generality `[7]` with `[[0,2]]`
answering `0`; `[2,3,5,7]` with
`[[3,2]]`; `[4,6,8,9]` with
`[[0,11],[3,11]]`; `[2,1,2,1,2]` with
`[[2,3]]`; a no-op update in `[3,1,3]`
with `[[0,3],[2,1]]`; `[97,89,97]` with
`[[1,83]]`; and `[2,4,3]` with
`[[1,3]]`, in order: `3 4 0 2 1 2 3 2 1
2 0 4 1 2 3 2 1 3 3`; a big case folding
every answer for every length-4 array
over the values `[1,2,3,4,6]` (625
arrays) under the fixed queries
`[[0,2],[3,5],[1,1]]` (`big case:
checksum 577714632`); and 1000 random
cases from the LCG (seed `3569`: `n`
uniform in `2..10`, `q` uniform in
`1..8`, values uniform in `1..12` so
primes, composites and `1` all occur,
each query an index uniform in `0..n-1`
and a value uniform in `1..12`, small
enough for the brute arm) (`1000 random
cases: checksum 367596413`). Every
checksum folds each answer as `check =
(check * 131 + got) % 1000000007`.
`maximum_count.py` mirrors the ★ arm
(occurrence sets read through
`min`/`max`, the same lazy segment tree
and update order) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle.
The oracle shares no mechanism with any
arm: after applying each query to its
own clone, it builds the distinct-prime
count of every prefix `nums[0..k]` and
of every suffix `nums[k..n]` by
incremental `Set` insertion from each
end (primality by its own trial
division), then answers the maximum of
`prefix[k] + suffix[k]` over `1 <= k <
n`. No intervals or difference array
(the Solution arm), no occurrence sets
or segment tree (the star arm), and no
per-split fresh sets (the brute arm).
Cases are 1000 random cases from the LCG
(seed `3569`, the same generation as the
harness), plus an exhaustive sweep of
every length-3 array over `[1,2,3,4]`
under the fixed queries
`[[0,2],[2,3],[1,5]]` and the structured
harness cases, each checked on all three
arms.

| | property |
|---|---|
| P1 | the star arm's answers agree with the oracle, answer by answer |
| P2 | the Solution arm's answers agree with the oracle, answer by answer |
| P3 | the brute arm's answers agree with the oracle, answer by answer |
| P4 | the arms agree with each other on every answer |
| P5 | the two examples, `[3, 4]` and `[0]`, on the star arm |
| P6 | every answer lies between the distinct prime count `D` of the whole array after that query and `2 * D` (a length-1 array answers `0`) |
| P7 | reversing the array and mirroring every query index preserves every answer |
| P8 | replacing every non-prime value in `nums` and in the queries with `1` preserves every answer |
| P9 | no arm mutates the caller's `nums`, checked after every arm |
| P10 | each generated case is in the valid domain: `n` in `2..10`, `q` in `1..8`, values in `1..12`, query indices in range |
| P11 | appending a `1` preserves every answer (the new split position lies outside every prime interval) |
| P12 | prepending a `1`, with query indices shifted by one, preserves every answer |
| P13 | repeating the last query is a no-op: its answer repeats |
| P14 | the checksum folded from the oracle's answers is the checksum folded from the star arm's (the harness random checksum) |
| P15 | every length-3 array over `[1,2,3,4]`, plus the structured cases, all arms against the oracle |

All 41,374 checks pass: `1000 cases:
checksum 367596413, 41374 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 20 cases of
`n = 20000` and `q = 20000` generated in
the loop from the LCG (seed `3569`,
continuing across cases): each value
combines two draws as `(hi * 32768 + lo)
% 100000 + 1`, and each query is an
index draw modulo `20000` followed by a
value drawn the same way. Generation is
inside the timed region for every
implementation, and so is the sieve and
occurrence-set build inside
`maximum_count`, which runs once per
case. The sink folds every answer as
`check = (check * 131 + got) %
1000000007`. Every implementation prints
`20 cases: checksum 797507153`; that
sink was verified on the Kara bench
source (via `karac __mir-run`), the Rust
mirror (`rustc -O`), the C mirror
(`clang -O3`) and the Python mirror, and
`bench.sh` checks the compiled Kara sink
against the Rust, C and Go mirrors
before timing. The Go mirror is
untested, no Go toolchain.

BENCHTAB

Measured by hand under the build lock (load about 1.2-1.5, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 87 ms, Rust 76 ms (85 ms overflow-checks), C 62 ms, Python 3281 ms. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.