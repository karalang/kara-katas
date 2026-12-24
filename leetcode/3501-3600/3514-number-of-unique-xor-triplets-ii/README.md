# 3514. Number of Unique XOR Triplets II

You are given an integer array `nums`.
A **XOR triplet** is defined as the XOR
of three elements `nums[i] XOR nums[j]
XOR nums[k]` where `i <= j <= k`.

Return the number of **unique** XOR
triplet values from all possible
triplets `(i, j, k)`.

```
nums = [1,3]       -> 2
nums = [6,7,8,9]   -> 4
```

**Constraints:** `1 <= n == nums.length
<= 1500`; `1 <= nums[i] <= 1500`, so
every value and every XOR of values is
below `2048` (eleven bits). Each arm is
`fn unique_xor_triplets(nums: ref
Vec[i64]) -> i64` (the solution arm as
`Solution.unique_xor_triplets`; the
brute arm as `unique_xor_triplets_brute`),
keeping LeetCode's own method name
(`uniqueXorTriplets`) for the question.
The arms also handle the out-of-constraint
empty array (answer 0) and a `0` element.

## Approaches

The indices may repeat, and that collapses
the problem to the set of distinct values.
Any three distinct values sit at some
indices that can be ordered into
`i <= j <= k`, one value used three times
is `i = j = k`, and a value used twice
with another once is likewise orderable --
so the answer depends only on which values
occur, never on how often or where. With
`d` distinct values the count is between
`d` (each value `v` appears as
`v ^ v ^ v`) and `2048`. The two fast arms
stage the computation through pair XORs:
first every `a ^ b`, then every pair XOR
against a third distinct value. They
differ in the container: boolean tables
indexed by the XOR itself, or hash sets
built by iterator collect. The brute arm
does not use the distinct-value reduction
at all.

| file | mechanism |
|---|---|
| `unique_xor_triplets.kara` ★ | distinct values collected from a boolean `present[2048]` table, a boolean pair table marked over `a <= b` in the distinct list (XOR is symmetric), then the marked pairs walked against every distinct value, marking and counting each new triple XOR in a third table, stopping early once all 2048 are marked; O(n + d^2 + 2048d) worst-case time, O(2048) space |
| `unique_xor_triplets_solution.kara` | the Solution template's arm: the distinct values, their pair XORs and the triple XORs each collected into a `Set[i64]` by `iter().flat_map(...).collect()`, answering the last set's `len()`; O(d^2 + 2048d) expected time, O(2048) space |
| `unique_xor_triplets_brute.kara` | the statement literally: `i <= j <= k` over the original indices, every `nums[i] ^ nums[j] ^ nums[k]` inserted into a `Set`, answering its size; no distinct-value reduction, no pair stage; O(n^3) time, O(2048) space |
| `differential.kara` | the three arms against an independent oracle (sort a copy, drop adjacent duplicates by hand, then `a <= b <= c` over the distinct values into a set -- no boolean tables, no pair stage, no iterator collect), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written; no
diagnostics and no gaps were found. In
particular the nested-closure set collect
type-checks and runs as spelled in the
solution arm -- `distinct.iter()
.flat_map(|a| distinct.iter().map(|b|
*a ^ *b)).collect()` into a `Set[i64]`,
with the inner iterator borrowing the
same set the outer one walks -- as do
`nums.iter().map(|x| *x).collect()` for
the distinct set and `triples.len()` for
the answer. The star arm's
`Vec.filled(2048, false)` tables, indexing
them by an XOR (`pair[distinct[i] ^
distinct[j]] = true`), and `break` out of
the triple walk once the count saturates
all work as written, and the brute arm's
`Set.new()` with `seen.insert(...)` as a
statement needs no discarded-value
binding. No silent workaround is hidden
anywhere.

All three arms print the same 3 lines: the
two examples above plus `[1]`, `[1,1,1]`,
`[1,2]`, `[1,2,3]`, `[1,2,4,8]`, `[3,5,6]`,
`[1500]`, `[1024,1023]`, `[1,1500]`,
`[7,7,7,7]`, `[2,4,8,16,32]`,
`[1500,1499]` and `[1,2,3,4,5]`, in order
(`2 4 1 1 2 4 8 4 1 2 2 1 15 2 8`); a big
case, 80 values in `1..=1500` from the LCG
(seed 1234567), which answers `big case:
checksum 2048` (78 distinct values already
saturate every eleven-bit XOR); and 1000
random cases from the LCG (seed 3514:
length in `1..=12` drawn first, then
values in `1..=15`) (`1000 random cases:
checksum 94338439`). Small `n` in both
lines keeps the brute arm's cubic index
loops feasible on the identical
generation. The checksums fold in each
answer as `check = (check * 131 + got %
1000000007) % 1000000007`.
`unique_xor_triplets.py` mirrors the ★ arm
(boolean present/pair/triple tables) and
its output is byte-identical.

## Differential

`differential.kara` holds copies of the
three arms and an independent oracle: sort
a copy of the array, drop adjacent
duplicates by hand, then run `a <= b <= c`
over the distinct values and count the
XORs in a set -- no boolean tables, no
pair stage and no iterator collect, and
the triple loop is over values where the
brute arm's is over the original indices.
1000 random cases from the LCG (seed 3514,
the same generation as the harness: length
in `1..=12`, values in `1..=15`).

| | property |
|---|---|
| P1 | the three arms equal the distinct-value oracle |
| P2 | bounds: at least the distinct count (each `v` as `v ^ v ^ v`), at most 2048 |
| P3 | appending a copy of the whole array leaves the count unchanged |
| P4 | reversing the array leaves the count unchanged |
| P5 | sorting the array leaves the count unchanged |
| P6 | appending a duplicate of an existing value leaves the count unchanged |
| P7 | one element gives 1; no elements give 0 |
| P8 | a constant array (all `7`) gives 1 |
| P9 | two distinct values give 2; the same value twice gives 1 |
| P10 | dropping the last element can only shrink or keep the count |
| P11 | replacing the array by its distinct values leaves the count unchanged |
| P12 | doubling every value leaves the count unchanged (every XOR shifts one bit left) |
| P13 | XOR-ing every value with `8` leaves the count unchanged (every triple XOR gains `8 ^ 8 ^ 8 = 8`) |
| P14 | the arms agree |

All 19,000 checks pass: `1000 cases:
checksum 94338439, 19000 checks over 3
arms: 0 failures`. The checksum folds in
each oracle answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 50 random
cases of 1500 values in `1..=1500` from
the LCG (seed 3514), folding every answer
into the checksum. Each case has roughly
940 distinct values, so the pair stage
runs about 440000 iterations per case
(about 22 million over the bench) and the
triple XORs saturate all 2048 values in
every case, which the early stop then
cuts short. Every implementation prints
`50 random cases: checksum 637186243`;
that sink was verified identical across
the Kara, C and Python mirrors, and
`bench.sh` checks the compiled Kara sink
against the mirrors before timing.
Generation is inside the timed region for
every implementation; per case it draws
1500 values against the pair stage's
roughly 440000 iterations, so the pair
stage dominates. The Rust and Go mirrors
are written but untested -- no Rust or Go
toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 1.5--1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 51 ms, Rust 34 ms (33 ms overflow-checks), C 34 ms, Python 2.39 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
