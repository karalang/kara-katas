# 3489. Zero Array Transformation IV

You are given an integer array `nums` of length `n`
and a 2D array `queries`, where
`queries[i] = [li, ri, vali]`. Each query lets you
select a subset of the indices in `[li, ri]` and
decrement the value at each selected index by
exactly `vali`. Return the minimum non-negative
`k` such that after processing the first `k`
queries in sequence, `nums` can be a Zero Array
(all elements `0`); return `-1` if no such `k`
exists.

```
nums = [2,0,2], queries = [[0,2,1],[0,2,1],[1,1,3]]        ->  2
nums = [4,3,2,1], queries = [[1,3,2],[0,2,1]]              ->  -1
nums = [1,2,3,2,1],
  queries = [[0,1,1],[1,2,1],[2,3,2],[3,4,1],[4,4,1]]      ->  4
nums = [1,2,3,2,6],
  queries = [[0,1,1],[0,2,1],[1,4,2],[4,4,4],[3,4,1],
             [4,4,5]]                                       ->  4
```

**Constraints:** `1 <= n <= 10`;
`0 <= nums[i] <= 1000`; `1 <= queries.length <=
1000`; `0 <= li <= ri < n`; `1 <= vali <= 10`.
Each arm is `fn min_zero_array(nums: Vec[i64],
queries: Vec[Vec[i64]]) -> i64` (the solution arm
as `Solution.min_zero_array`; the brute arm as
`min_zero_array_brute`), keeping LeetCode's own
method name (`minZeroArray`) for the question.

## Approaches

Choices for different indices never interact: a
query may decrement any subset of its range, so
index `i` is zeroed within the first `k` queries
exactly when `nums[i]` is a subset sum of the
values of the queries among those `k` that cover
`i` (each such query used at most once for this
index, overshooting sums never selected). The
whole problem is therefore `n` independent
subset-sum questions sharing one prefix length
`k`, and an already-zero array answers `0` before
any query is processed.

| file | mechanism |
|---|---|
| `zero_array_transformation_iv.kara` ★ | one subset-sum bitset per index (`Vec[Vec[u64]]`, bit `s` = sum `s` reachable), updated in query order: a covering query ORs in the bitset shifted left by `val`, high word first so an updated word never feeds its neighbour within the same query, top word masked above `nums[i]`; the first prefix (checked before any query and after each one) whose target bits are all set is the answer, else `-1`; O(q · n · max(nums)/64) word operations |
| `zero_array_transformation_iv_solution.kara` | the Solution template's arm: binary-search the prefix length `k` (feasibility is monotone, since a longer prefix only adds subsets), deciding each candidate from scratch with a plain boolean subset-sum DP per index over the covering queries among the first `k`, sums scanned downward so each query counts once; `-1` when even the full list is infeasible; O(log q · q · n · max(nums)) time |
| `zero_array_transformation_iv_brute.kara` | no DP table, no bitset, no binary search: for each index, depth-first enumerate the subsets of its covering queries, pruning overshooting partial sums and branches that cannot finish before the best completion time found for that index; the answer is the largest per-index minimum completion time, `-1` when some index has no exact subset; exponential in the covering-query count in the worst case |
| `differential.kara` | the three arms against a literal oracle that simulates the statement as a set of reachable arrays (every subset of every query range, illegal negative-driving subsets dropped, successors deduplicated), twelve more properties |

Idiomatic probing notes. Everything probed worked
as written: `Vec[Vec[u64]]` bitsets with
`Vec.filled(w, 0)` rows, shifts by an `i64` amount
(`bits[i][w] << val`, `bits[i][w - 1] >> (64 -
val)`), the top-word mask `(1 as u64 << (64 -
excess)) - 1` (a signed `i64` bitset would
overflow into the sign bit here, so the unsigned
word type is load-bearing, not decoration),
`Vec[bool]` subset-sum rows in the solution arm,
recursion carrying `best: mut ref i64` in the
brute arm, the harness generator returning a
`(Vec[i64], Vec[Vec[i64]])` tuple, `continue` for
already-zero indices, and the oracle's
`next[t] == cand` vector equality plus nested
`queries.clone()` / `states[s].clone()` copies in
the differential. No feature gap found; nothing
here needs a ledger row.

All three arms print the same 3 lines: the four
examples above plus already-zero `[0,0]` and
`[0]`, `[1]` with `val 1` (answer `1`) and with
`val 2` (overshoot, `-1`), `[3]` from `1+2` and
from `2+1`, `[5]` from `2+2+1`, `[2,3]` split
across single-index queries and shared queries,
`[10]` from `3+3+4` and impossible from `3+3+3`,
`[4]` finished by the first query and by a later
exact query after a useless `1`, `[6,6]` needing
all three queries, `[0,5]`, `[7]` skipping a
`val 10` overshoot for an exact `7`, `[9,0,9]` in
one wide query and `[9,9]` needing the second
query for the second index (flattened:
`2 -1 4 4 0 0 1 -1 2 2 3 2 2 3 -1 1 2 3 1 2 1 2`);
a big case, `n = 10`, values in `0..51`, `q = 80`
queries with `val` in `1..=10` from the LCG (seed
1234567), sized so the brute arm's per-index
subset enumeration still finishes while the star
and solution arms handle the constraint maximum,
which answers `big case: checksum 68` (the answer
is `67`); and 1000 random cases from the LCG
(seed 3489: `n` in `1..6` and `q` in `1..12`
drawn first, then values in `0..13` and queries
with `val` in `1..=5`, so exact subset sums,
already-zero arrays and impossible cases are all
common) (`1000 random cases: checksum
848740626`). The checksums fold in each answer
as `check = (check * 131 + got + 1) % 1000000007`
(the `+1` keeps the fold non-negative when the
answer is `-1`).
`zero_array_transformation_iv.py` mirrors the ★
arm and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: simulate the statement as a
set of reachable arrays, starting from `nums`;
for each query in order, every reachable array
may decrement any subset of the range by exactly
`val`, subsets that would drive an element
negative are dropped, and the deduplicated
successors are the reachable set after that query.
The answer is the first prefix length (0 before
any query) whose reachable set contains the zero
array, else `-1` -- no subset sums, no per-index
independence, no DP. 1000 random cases from the
LCG (seed 3489: `n` in `1..4` and `q` in `1..7`
drawn first, then values in `0..7` and queries
with `val` in `1..=3`, so already-zero arrays,
exact subset sums and impossible cases are all
common and the oracle's state set stays small).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | the answer is `-1` or a prefix length `0..=q` |
| P3 | an already-zero array answers `0` |
| P4 | appending a query keeps a found answer; an impossible case can only become possible at the new last prefix |
| P5 | dropping the last query keeps the answer unless it was exactly `q` (or `-1`), when the shorter list is impossible |
| P6 | reversing the index order and mirroring every range keeps the answer |
| P7 | appending an already-zero element changes nothing |
| P8 | doubling every value and every `val` keeps the answer |
| P9 | a useless first query (`val 10` overshooting `nums[0]`) shifts a positive answer by one and leaves `0` and `-1` |
| P10 | odd values with even `val`s are impossible (parity) |
| P11 | one element with one query of exactly its value answers `1` |
| P12 | minimality: the first `want` queries suffice and one fewer do not |
| P13 | the arms agree |

All 16,000 checks pass: `1000 cases: checksum
695272583, 16000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 200 random instances
of `n = 10` values in `900..=1000` with `q = 1000`
queries (`l` in `0..2`, `r` in `7..9`, `val` in
`1..=10` -- wide ranges so the edge indices are
covered often enough to reach values near 1000;
uniform ranges starve the edges and every case
answers `-1`) from the LCG (seed 3489), folding
each answer (plus one) into the checksum. Every
implementation prints `200 random cases: checksum
68163017`; that sink was verified identical across
the Kara, Rust (including overflow-checks), C and
Python mirrors, and `bench.sh` checks the compiled
Kara sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per case it draws 10 values and
1000 queries and then runs the bitset updates
until every target bit is set, typically a few
hundred queries in, so generation and the bitset
pass are the same order of magnitude. The Go
mirror is written but untested -- no Go toolchain
on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 59 ms, Rust 24 ms (41 ms overflow-checks), C 23 ms, Python 4.24 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
