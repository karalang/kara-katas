# 3495. Minimum Operations to Make Array Elements Zero

You are given a 2D array `queries`, where
`queries[i]` is of the form `[l, r]`. Each query
defines an array of the integers from `l` to `r`
inclusive. In one operation you select two
integers `a` and `b` from the array and replace
them with `floor(a / 4)` and `floor(b / 4)`.
Return the sum over all queries of the minimum
number of operations needed to reduce every
element of that query's array to zero.

```
queries = [[1,2],[2,4]]  ->  3
queries = [[2,6]]        ->  4
```

**Constraints:** `1 <= queries.length <= 10^5`;
`queries[i].length == 2`; `1 <= l < r <= 10^9`.
Each arm is `fn min_operations(queries:
Vec[Vec[i64]]) -> i64` (the solution arm as
`Solution.min_operations`; the brute arm as
`min_operations_brute`), keeping LeetCode's own
method name (`minOperations`) for the question.

## Approaches

An element `x` needs `ops(x) = floor(log4(x)) + 1`
single reductions to reach zero, and `ops(x) = k`
exactly on the band `[4^(k-1), 4^k - 1]` (so
`k <= 15` under the constraints). One operation
performs two single reductions, so a query whose
elements need `s` reductions in total costs at
least `ceil(s / 2)`; that bound is always
achievable because the array has at least two
elements and the second-largest needs at least
`ops(r) - 1` reductions, so no element's chain
exceeds `ceil(s / 2)` and the reductions can be
paired up (the differential's literal simulation
checks exactly this). The three arms differ in
how they total `s` over `[l, r]`.

| file | mechanism |
|---|---|
| `make_elements_zero.kara` ★ | closed-form prefix sums: `s = F(r) - F(l - 1)` where `F(n) = ops(1) + ... + ops(n)`; `k = ops(n)` comes from the bit length of `n` (`(bits + 1) / 2`, two bits per division by 4, via `leading_zeros`), a const `Array[i64, 15]` table `BAND_PREFIX[k - 1] = F(4^(k-1) - 1)` totals the lower bands, and the partial band adds `k` per element from `4^(k-1)` to `n`; the queries fold through `iter().map(...).sum()`; O(1) per query |
| `make_elements_zero_solution.kara` | the Solution template's arm: scan the bands against each query directly -- walk `lo = 1, 4, 16, ...` with `k = 1, 2, 3, ...`, intersect each band `[lo, 4 * lo - 1]` with `[l, r]` via `max`/`min`, and add `k` times the overlap size to `s`; no prefix function, no tables, no bit tricks; O(15) band steps per query |
| `make_elements_zero_brute.kara` | no bands, no prefix sums, no logarithms: walk every `x` in `[l, r]`, divide it by 4 until it reaches zero counting the divisions, sum to `s`, answer `ceil(s / 2)`; O(width · log4(r)) per query, only feasible for narrow queries |
| `differential.kara` | the three arms against a literal oracle (build `l..=r`, repeatedly pick the two largest elements and replace each by `floor(x / 4)` until all zero), twelve more properties |

Idiomatic probing notes. Almost everything probed
worked as written: `queries.iter().map(|q| ...)`
indexing the borrowed row (`q[0]`, `q[1]`) and
`.sum()` over the mapped answers, the `min`/`max`
builtins, `n.leading_zeros()` for the bit length,
nested `queries.clone()` / `queries[0].clone()`
copies and row replacement (`widened[0] = [...]`)
in the differential, `(l..r + 1).collect()` for
the oracle's array, and `loop` with `break`. One
probe did not: a module-level table first written
as `const POW4: Vec[i64] = [1, 4, 16, 64];` is
rejected with `error[E_MODULE_BINDING_HEAP_TYPE]:
constant 'POW4' is declared with type 'Vec[i64]'
and a non-empty literal, whose elements are
heap-allocated; a constant lives in the binary as
data (design.md § Constants) -- declare a fixed
table as 'Array[i64, 4]', or build the `Vec` in
`main` and pass it down`. The star follows the
diagnostic's own suggestion and declares both
tables as `Array[i64, 15]` consts, which check and
index as written; that is the language's intended
spelling for a fixed table, not a silent
workaround, and no other feature gap was found.

All three arms print the same 3 lines: the two
examples above plus a single query of three
one-reduction elements (`[[1,3]]`), a pair
straddling the first band boundary (`[[3,4]]`),
the full second and third bands (`[[4,15]]`,
`[[16,63]]`), pairs straddling the `16` and `64`
boundaries (`[[15,16]]`, `[[63,64]]`), prefixes
ending at and just past a band end (`[[1,15]]`,
`[[1,16]]`, `[[1,63]]`), `[[1,4]]`, two
same-band pairs (`[[2,3]]`, `[[6,7]]`, `[[7,8]]`),
a mid-band range (`[[100,200]]`), the top of the
constraint range (`[[999999999,1000000000]]`),
pairs straddling and just past the top band
boundary `4^14` (`[[268435455,268435456]]`,
`[[268435456,268435457]]`), three duplicate
queries, a range near `10^6`
(`[[1000000,1000100]]`), and a pair straddling
`4^13` (`[[67108863,67108864]]`) (flattened:
`3 4 2 2 12 3 72 4 14 15 3 1 2 2 202 15 15 15 3
505 14 86`); a big case, 10000 queries with `l`
in `1..=999999980` and width in `1..=20` from the
LCG (seed 1234567), so `r <= 10^9` and every band
up to `k = 15` is hit while the narrow widths
keep the brute arm's per-element division
feasible, which answers `big case: checksum
425116` (the answer is `425116`); and 1000 random
cases from the LCG (seed 3495: `q` in `1..=6`
drawn first, then queries with `l` in `1..=10000`
and width in `1..=32`, so band boundaries are
crossed regularly and odd/even totals both occur)
(`1000 random cases: checksum 39734173`). The
checksums fold in each answer as
`check = (check * 131 + got) % 1000000007`.
`make_elements_zero.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: build the array `l..=r` and
simulate operations exactly as stated -- each
operation picks the two largest elements (a zero
if only one nonzero remains), replaces each by
`floor(x / 4)`, and counts one -- until every
element is zero. No bands, no prefix sums, no
`ceil(s / 2)` formula; this is what validates the
pairing argument the three arms rely on. 1000
random cases from the LCG (seed 3495, the same
generation as the harness: `q` in `1..=6`, `l` in
`1..=10000`, width in `1..=32`).

| | property |
|---|---|
| P1 | the three arms equal the literal oracle |
| P2 | width-only bounds: between `sum ceil(width / 2)` and `sum ceil(15 * width / 2)` |
| P3 | reversing the query order keeps the answer |
| P4 | duplicating the first query adds exactly its own answer |
| P5 | appending `[1, 3]` adds exactly 2 |
| P6 | widening the first query by one on the right raises the answer by 0..=8 |
| P7 | shrinking the first query by one on the left lowers the answer by 0..=8 |
| P8 | splitting the first query at its midpoint costs the same or one more |
| P9 | parity: `2 * want` overshoots the total single reductions by at most one per query |
| P10 | scaling the first query to `[4l, 4r + 3]` answers exactly `2 * s + 2 * width` |
| P11 | full-band constants: `[[1,15]]` is 14 and `[[16,63]]` is 72 |
| P12 | the widest query `[[1,1000000000]]` is 7321043037 |
| P13 | a pair straddling `4^14`, `[[268435455,268435456]]`, is 15 |
| P14 | the arms agree |

All 17,000 checks pass: `1000 cases: checksum
39734173, 17000 checks over 3 arms: 0 failures`.
The checksum folds in each oracle answer as in
the harness.

## Benchmarks

The bench runs the ★ arm on 10 random instances
of 100000 queries each (the constraint maximum),
`l` in `1..=999999900` and width in `1..=99` so
`r <= 10^9`, from the LCG (seed 3495), folding
each answer into the checksum. The arm is O(1)
per query, so the workload is a million queries
to make generation plus the prefix arithmetic
measurable; `l` uniform up to `10^9` puts most
queries in the top bands (`k = 14/15`) and each
case's answer is ~10^8, so the sink actually
discriminates. Every implementation prints
`10 random cases: checksum 321095444`; that sink
was verified identical across the Kara, Rust
(including overflow-checks), C and Python
mirrors, and `bench.sh` checks the compiled Kara
sink against the mirrors before timing.
Generation is inside the timed region for every
implementation; per case it draws 200000 values
into 100000 two-element rows and then runs the
closed-form prefix arithmetic over them, so row
allocation and generation are a large share of
the work. The C mirror keeps the queries in two
flat static arrays; the Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (waited 459s behind bugs-c; load about 1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 54 ms, Rust 83 ms (92 ms overflow-checks), C 18 ms, Python 1.83 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
