# 3437. Permutations III

Given an integer `n`, an **alternating permutation**
is a permutation of the first `n` positive integers
such that no two adjacent elements are both odd or
both even. Return all such alternating permutations
sorted in lexicographical order.

```
n = 4 -> [[1,2,3,4],[1,4,3,2],[2,1,4,3],[2,3,4,1],
          [3,2,1,4],[3,4,1,2],[4,1,2,3],[4,3,2,1]]
n = 2 -> [[1,2],[2,1]]
n = 3 -> [[1,2,3],[3,2,1]]
```

For `n = 3` there are two odds and one even, so an
alternating permutation must start and end odd,
which leaves only `[1,2,3]` and `[3,2,1]`. For even
`n` either starting parity works.

**Constraints:** `1 <= n <= 10`. Each arm is
`fn permute(n: i64) -> Vec[Vec[i64]]` (the solution
arm as `Solution.permute`; the brute arm as
`permute_brute`). `n = 0`, outside the constraints,
answers the single empty permutation `[[]]` on all
three arms.

With `o` odds and `e` evens in `1..n`, the first
element's parity fixes every position's parity, so
an alternating permutation is an ordering of the
odds interleaved with an ordering of the evens:
`o! * e!` of them for odd `n` (odd start forced)
and `2 * o! * e!` for even `n` (either start). The
three arms are three ways of enumerating them:
backtrack over only the parity class each position
requires, walk all `n!` permutations in
lexicographic order and filter, or generate all
`n!` with Heap's algorithm, filter and sort.

## Approaches

| file | mechanism |
|---|---|
| `permutations_iii.kara` ★ | parity-class backtracking: at each position only unused values of the required parity are tried, in increasing order (the first position tries every value, fixing the pattern), so no dead branch is explored, complete permutations come out in lexicographic order with no sort, and the work is proportional to the output times `n` |
| `permutations_iii_solution.kara` | the Solution template's arm: next-permutation iteration. Starting from `[1..n]`, repeatedly apply the classic pivot/swap/reverse-suffix step to walk all `n!` permutations in lexicographic order, keeping those whose adjacent parities all differ. Nothing is pruned, so `O(n * n!)` |
| `permutations_iii_brute.kara` | literal generate-and-filter: Heap's algorithm generates every permutation of `1..n` (in Heap's order, not lexicographic), each complete arrangement is tested adjacency by adjacency, and the survivors are sorted. `O(n * n!)` plus the sort |
| `differential.kara` | the three arms against a literal factoradic oracle (below), twelve more properties, and fixed example / `n = 1` / `n = 5` / `n = 0` cases |

Idiomatic probing notes. `(1..n + 1).map(|v| v).collect()`
builds `[1..n]` as written, and
`(0..n - 1).all(|i| cur[i] % 2 != cur[i + 1] % 2)`
checks as written with the closure capturing `cur`,
so the solution arm's alternating test is one
iterator expression. `(1..11).filter(|v| v % 2 == 1).collect()`
also checks as written (probed), though the star
arm does not need materialised parity classes: a
`used` bitmask plus the required-parity test in the
candidate loop is enough. `path.pop()` returns an
`Option`, so the backtracking undo is spelled
`let _ = path.pop();`. `Vec[Vec[i64]]` equality,
`contains` on a vector of vectors and lexicographic
`sort()` all check as written, which the brute arm
and the differential rely on. `karac fmt` reformats
the one-line `if` expressions and the harness case
list; all five `.kara` files are fmt-clean after
applying it.

All three arms print the same 3 lines: the examples
above plus `n = 1` and `n = 5`, each permutation
printed comma-joined, permutations joined by `;`,
cases by ` | `; a big case at the constraint
maximum `n = 10` (`2 * 5! * 5! = 28800`
permutations), printing only the count and the
first and last permutations; and 2000 random cases
from the LCG (`n` in `1..7`, small enough for the
brute arm's generate-everything enumeration). The
checksum folds in the permutation count and then
every entry of every permutation in lexicographic
order, as `check = (check * 131 + x) % 1000000007`.

```
1,2,3,4;1,4,3,2;2,1,4,3;2,3,4,1;3,2,1,4;3,4,1,2;4,1,2,3;4,3,2,1 | 1,2;2,1 | 1,2,3;3,2,1 | 1 | 1,2,3,4,5;1,2,5,4,3;1,4,3,2,5;1,4,5,2,3;3,2,1,4,5;3,2,5,4,1;3,4,1,2,5;3,4,5,2,1;5,2,1,4,3;5,2,3,4,1;5,4,1,2,3;5,4,3,2,1
big case: 28800 permutations, first 1,2,3,4,5,6,7,8,9,10, last 10,9,8,7,6,5,4,3,2,1
2000 random cases: checksum 502517799
```

`permutations_iii.py` mirrors the ★ arm
(parity-class backtracking) and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: every `k` in `0..n!` is
decoded in the factorial number system -- the digit
for each position selects among the still-unused
values -- and the alternating permutations among
the decoded ones are kept and sorted. No arm
decodes factoradics: the star backtracks over the
required parity class, the solution walks
next-permutation, and the brute generates with
Heap's algorithm. 1500 random cases from the LCG
(`n` in `1..7`, the same generation as the
harness), plus fixed example, `n = 1`, `n = 5` and
`n = 0` cases on all three arms and the oracle
before the loop.

| | property |
|---|---|
| P1 | the three arms equal the factoradic oracle |
| P2 | shape: each entry a permutation of `1..n`, adjacent parities differ, list strictly increasing lexicographically |
| P3 | count is `o! * e!` for odd `n`, `2 * o! * e!` for even `n` |
| P4 | first permutation is `[1..n]`, last is `[n..1]` |
| P5 | reversal closure: reversing any answer gives an answer |
| P6 | complement closure under `x -> n + 1 - x` |
| P7 | starting parity: odd `n` forces odd start and end; even `n` splits evenly |
| P8 | position `j` has the first element's parity flipped `j` times |
| P9 | every permutation sums to `n * (n + 1) / 2` |
| P10 | the arms agree |
| P11 | first-element distribution: each odd value starts `(o-1)! * e!` times, each even value `o! * (e-1)!` times (never for odd `n`) |
| P12 | every ordered pair of opposite parity occurs adjacently somewhere; no same-parity pair ever does |

All 22,524 checks pass: `1500 cases: checksum
141497437, 22524 checks over 3 arms: 0 failures`.
The checksum folds in the permutation count and
every entry of every oracle permutation, as in the
harness.

## Benchmarks

The bench runs the ★ arm on 300 queries from the
LCG, each with `n` in `8..10`, folding the
permutation count and every entry of every
permutation into the checksum. Every implementation
prints `300 queries: checksum 163317695`; that sink
was verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation.

BENCHTAB

| implementation | median |
|---|---|
| Kara | 623 ms |
| Rust (`rustc -O`) | 656 ms |
| C (`cc -O2`) | 482 ms |
| Python | 16.19 s |

Measured by hand under the build lock (load
average about 1.1--1.2 with sibling katas running,
so the medians are soft), whole-process timings,
one warmup run then medians of 5 runs (Python
median of 3). The Go mirror is written but
untested -- no Go toolchain on this machine.

## Gaps

None found. Every idiom tried -- range `map` /
`filter` / `all` with capturing closures,
`Vec[Vec[i64]]` equality, `contains` and
lexicographic `sort()`, bitmask `used` threading
through `mut ref` recursion -- checked as written,
so no workaround was needed anywhere.
