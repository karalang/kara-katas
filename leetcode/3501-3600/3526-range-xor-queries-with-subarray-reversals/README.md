# 3526. Range XOR Queries with Subarray Reversals

You are given an integer array `nums`
of length `n` and a 2D integer array
`queries` of length `q`, where each
query is one of the following three
types:

1. **Update**: `queries[i] =
   [1, index, value]` -- set
   `nums[index] = value`.
2. **Range XOR Query**: `queries[i] =
   [2, left, right]` -- compute the
   bitwise XOR of all elements in the
   subarray `nums[left...right]`, and
   record this result.
3. **Reverse Subarray**: `queries[i] =
   [3, left, right]` -- reverse the
   subarray `nums[left...right]` in
   place.

Return an array of the results of all
range XOR queries in the order they
were encountered.

```
nums = [1,2,3,4,5],
queries = [[2,1,3],[1,2,10],[3,0,4],
           [2,0,4]]   -> [5,8]
nums = [7,8,9],
queries = [[1,0,3],[2,0,2],[3,1,2]]
                      -> [2]
```

**Constraints:** `1 <= nums.length <=
10^5`; `0 <= nums[i] <= 10^9`;
`1 <= queries.length <= 10^5`;
`queries[i].length == 3`;
`queries[i][0]` in `{1, 2, 3}`; for
type 1, `0 <= index < nums.length`
and `0 <= value <= 10^9`; for types
2 and 3, `0 <= left <= right <
nums.length`. Each arm is
`fn get_results(nums: ref Vec[i64],
queries: ref Vec[Vec[i64]]) ->
Vec[i64]` (the solution arm as
`Solution.get_results`; the brute arm
as `get_results_brute`), keeping
LeetCode's own method name
(`getResults`) for the question. The
arms also handle the out-of-constraint
empty query list and empty array
(answer `[]`).

## Approaches

Reversals make positions unstable, so
a plain prefix XOR cannot survive
them: the structure holding the
sequence must support cutting out a
contiguous range, reversing it
without touching every element, and
reading the XOR of a range, all while
point updates land wherever the
elements currently sit. XOR is
associative and commutative, so any
balanced decomposition can cache a
subtree or chunk XOR and combine
children in any order; the reversal
is the part that needs lazy flags.
The three arms decompose the sequence
three different ways.

| file | mechanism |
|---|---|
| `range_xor_queries.kara` ★ | implicit treap: a randomized balanced tree keyed by position, each node caching subtree size and subtree XOR with a lazy reversal flag; every query splits out its range as its own treap (type 2 reads the stored XOR, type 3 toggles the root flag, type 1 splits out one element and rewrites it), then merges back; priorities are a deterministic multiplicative hash of the index; expected O((n + q) log n) time, O(n) space |
| `range_xor_queries_solution.kara` | the Solution template's arm: a chunked rope of sqrt-sized chunks, each caching its XOR and a lazy reversal flag; `split_at` forces a chunk boundary at each range end (cutting at most one chunk), so a range is a run of whole chunks whose XORs fold together and whose order swaps with flags toggled to reverse; the rope is rebuilt into fresh sqrt-sized chunks whenever splits push the chunk count past a multiple of sqrt(n); O(sqrt(n)) amortized per query, O(n) space |
| `range_xor_queries_brute.kara` | the statement literally: a plain copy of the array, type 1 writes one element, type 2 scans `left..right` XORing, type 3 swaps symmetric pairs in place; no tree, no chunks, no lazy flags; O(n) per query |
| `differential.kara` | the three arms against an independent oracle (an explicit permutation of slots rebuilt by concatenation on reversal, values never moving), thirteen more properties |

Idiomatic probing notes. The natural
shared-struct treap worked as written:
`shared struct Node` with `mut` fields
(`mut val`, `mut sz`, `mut xorsum`,
`mut rev`, `mut left`, `mut right`;
`prio` stays immutable), children as
`Option[Node]`, split returning
`(Option[Node], Option[Node])` and
destructured at the call site, and
mutation through the shared handle in
`push`/`upd`. The rope arm's shared
`Chunk` handles swap directly inside
`Vec[Chunk]`, `chunks.insert(i + 1,
right)` opens a split chunk, and
`data.iter().take(cut)` /
`.skip(cut)` with `map`/`collect`
cut a chunk in two. One ownership
ordering surfaced and is worth
recording, though it is not a gap:
writing `Chunk { data: data, xorsum:
chunk_xor(data), ... }` is rejected
with `error[E0500]: value 'data'
moved here, used again here`, because
the struct literal moves `data`
before the later field reads it, even
though `chunk_xor` takes it by `ref`;
computing the XOR into a `let` first
is the natural spelling and is what
the arm does. No feature gap was hit
and no silent workaround is hidden
anywhere.

All three arms print the same 3 lines:
the two examples above plus eight
more cases -- `[0]` updated to `10^9`
and queried around a singleton
reversal (`[0,1000000000,1000000000]`),
`[5, 5, 5, 5]` (XOR cancellation:
`[0,5,0]`), `[1, 2, 4, 8, 16]` fully
reversed then updated (`[16,1,15]`),
`[10, 20, 30, 40]` with an inner
reversal (`[40,0,10]`), a case with
no type 2 query (`[]`), `[0, 0, 0]`
(`[0,0]`), `[1000000000, 999999999]`
(`[1023]`) and `[1..6]` under two
overlapping reversals (`[7,6,1]`) --
in order: `[5,8] [2]
[0,1000000000,1000000000] [0,5,0]
[16,1,15] [40,0,10] [] [0,0] [1023]
[7,6,1]`; a big case, 64 values
below 1000 and 128 queries from the
LCG (seed `1234567`) (`big case:
checksum 477702860`); and 1000 random
cases from the LCG (seed `3526`:
length in `1..=12` drawn first, then
values below 16, then a query count
in `1..=20` and that many queries of
four draws each -- type, two
positions, a value -- the small values
forcing plenty of XOR cancellation)
(`1000 random cases: checksum
653395488`). The checksum folds in
each recorded answer as `check =
(check * 131 + got) % 1000000007`.
`range_xor_queries.py` mirrors the ★
arm (the implicit treap, same
priorities) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: an explicit permutation of
slots, where `order` lists which slot
sits at each position and `vals`
holds each slot's current value. A
reversal rebuilds the order list by
concatenation (prefix, reversed
middle, suffix) and never moves a
value; an update writes through the
permutation; a range XOR folds the
values the permutation points at. No
treap (the star arm), no chunks (the
solution arm), no in-place swapping
of values (the brute arm). 1000
random cases from the LCG (seed
`3526`, the same generation as the
harness: length in `1..=12`, values
below 16, `1..=20` queries).

| | property |
|---|---|
| P1 | the three arms equal the permutation oracle |
| P2 | one answer per type 2 query |
| P3 | every answer is below 16 (values and updates are) |
| P4 | reversing the whole array twice restores the full XOR |
| P5 | after a full reversal the end positions hold the old ends |
| P6 | an update is read back by a point query at that index |
| P7 | the full XOR splits at any cut: `xor(0..m) ^ xor(m+1..n-1)` |
| P8 | reversing one element is a no-op for the full XOR |
| P9 | no type 2 query means no answers |
| P10 | reversing inside the queried range does not change its XOR |
| P11 | an update outside the queried range does not change its XOR |
| P12 | XORing every value with 8 XORs the full-range answer with 8 exactly when n is odd |
| P13 | empty query list and empty array answer empty on every arm |
| P14 | the arms agree |

All 19,000 checks pass: `1000 cases:
checksum 653395488, 19000 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness, and matches the harness
random-case checksum.

## Benchmarks

The bench runs the ★ arm on 10 cases
of `n = 20000` elements and
`q = 20000` queries from the LCG
(seed `3526`): values are
`(r * 32749) % 1000000000`, and each
query draws a type, two positions and
a value (type 1 updates `x % n` to
`(v * 32749) % 1000000000`; types 2
and 3 act on the range between
`x % n` and `y % n`). That is 200,000
treap operations of expected
logarithmic depth each, sized to land
in the tens-to-hundreds of
milliseconds compiled. Every
implementation prints `10 cases:
checksum 366668181`; that sink was
computed from the identical
generation and workload, and
`bench.sh` checks the compiled Kara
sink against the mirrors before
timing. Generation is inside the
timed region for every
implementation. The Rust, C, Go and
Python mirrors implement the same
implicit treap with the same
deterministic priorities.

BENCHTAB

Measured by hand under the build lock (load about 2.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 452 ms, Rust 280 ms (278 ms overflow-checks), C 275 ms, Python 13.85 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.


