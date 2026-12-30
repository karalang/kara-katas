# 3715. Sum of Perfect Square Ancestors

You are given an integer `n` and an
undirected tree rooted at node 0 with
`n` nodes numbered from 0 to `n - 1`,
represented by a 2D array `edges` of
length `n - 1`, where
`edges[i] = [ui, vi]` is an undirected
edge between `ui` and `vi`. You are
also given an integer array `nums`,
where `nums[i]` is the positive integer
assigned to node `i`. Define `ti` as
the number of ancestors of node `i`
such that `nums[i] * nums[ancestor]`
is a perfect square. Return the sum of
all `ti` for `i` in `[1, n - 1]`.
Ancestors of `i` are the nodes on the
path from `i` to the root, excluding
`i` itself.

```
n = 3, edges = [[0,1],[1,2]], nums = [2,8,2] -> 3
n = 3, edges = [[0,1],[0,2]], nums = [1,2,4] -> 1
n = 4, edges = [[0,1],[0,2],[1,3]], nums = [1,2,9,4] -> 2
```

This is a public problem; the statement,
examples and constraints follow the
LeetCode problem (verified on
leetcode.com, 2026-12-30). Constraints:
`1 <= n <= 10^5`,
`edges.length == n - 1`,
`0 <= ui, vi <= n - 1`,
`nums.length == n`,
`1 <= nums[i] <= 10^5`, and `edges`
forms a valid tree. Each arm takes
`n: i64`, `edges: ref Vec[Vec[i64]]`
and `nums: ref Vec[i64]` and returns
`i64` (Solution as
`Solution.sum_of_ancestors`, brute as
`sum_of_ancestors_brute`). Outside the
constraints `n <= 1` answers 0.

The trap is ancestorhood: a node counts
only nodes on its own root path, never
itself, its descendants, or nodes in
other branches that happen to have been
visited earlier.

## Approaches

A product is a perfect square exactly
when both factors have the same
squarefree kernel -- the product of the
primes occurring to an odd power -- so
the star arm sieves smallest prime
factors up to the largest `nums` entry,
toggles each prime factor in or out of
the kernel, and runs an iterative DFS
keeping a `Map` from kernel to its
count on the current root path (enter
markers add, exit markers remove, so
siblings never see each other). The
Solution arm finds kernels by plain
trial division instead, records parents
with a BFS queue, and walks each node's
parent chain counting equal kernels --
no path map. The brute arm records
parents with a stack walk and tests the
literal product `nums[i] * nums[j]`
with a binary-search integer square
root. The differential oracle decides
ancestorhood by DFS tin/tout interval
containment over every ordered pair,
and squareness by repeatedly dividing
out square divisors `d * d` until 1 or
a remainder -- no kernels, no
factorization, no parent chain, no
square root.

| file | mechanism |
|---|---|
| `sum_of_perfect_square_ancestors.kara` ★ | spf sieve, squarefree kernel by prime toggling, iterative DFS with path `Map`; `O(n log Amax)` |
| `sum_of_perfect_square_ancestors_solution.kara` | trial-division kernels, BFS parents, parent-chain walk; `O(n^2 + n sqrt(Amax))` |
| `sum_of_perfect_square_ancestors_brute.kara` | stack parents, literal ancestor product with binary-search isqrt; `O(n^2 log Amax)` |
| `differential.kara` | three arms against a tin/tout + square-divisor-stripping oracle; structured cases, every parent shape `n <= 7`, every value assignment over `[1,2,3,4,6,9]` on a 5-chain and 5-star, 100 big cases, 1000 random cases, `n = 100000` scale trees |

Idiomatic probing notes.
`Vec[Vec[Vec[i64]]]` case literals,
`adj[e[0]].push(e[1])`, a
`Vec[(i64, i64, i64)]` enter/exit stack
with `pop().unwrap()` and tuple fields,
`Map[i64, i64]` with
`counts.get(k).unwrap_or(0)`, a
`Vec[i64]` BFS queue read by head index,
bool parity toggled with `not`, and
returning a `(Vec[Vec[i64]], Vec[i64])`
pair from the case generator were probed
with `karac check` and runs and work as
written. No gaps (classification: none
for the kata).

Mend probing notes. There is no `karac
mend` subcommand in the newest karac
(kara-wt-bugs-a by mtime, checked
`--help` 2026-12-30); the mend loop here
is `karac check --output=json` plus
`karac fix` on copies of the star arm
with likely user mistakes introduced.
Three mistakes were introduced into
copies in `/tmp`. (1) Python `len(nums)`:
`error[E0100]: undefined name 'len':
'len' is a method: 'v.len()'` -- fix
rewrote to `nums.len()`, recheck clean.
(2) Rust `HashMap::new()` for the path
counts: `error[E0001]: 'HashMap::new'
is Rust's '::' path` -- fix applied two
edits and landed on
`let mut counts = Map.new();` (the
`HashMap` name itself was rewritten to
`Map`), recheck clean. (3) Untyped
collect, `let kernels_copy =
nums.iter().collect();` followed by
`.len()`: `error[E0238]: cannot infer
what this 'collect' builds ... name it
on the binding, ': Vec[ref i64]'` --
fix inserted exactly that annotation,
recheck clean. No misleads, no gaps:
all three diagnostics were accurate and
machine-fixable (classification: none;
nothing to file).

All three arms print the same 3 lines:
the structured cases `3 1 2 0 1 0 10 2
11 6 4 2 2 15`, a big case of 100
random recursive trees of 80 nodes with
values from a 20-value pool (LCG seed
3715; answers range 52..148) (`big
case: checksum 40500321`), and 1000
random cases (`n` 1..16, seed fresh)
(`1000 random cases: checksum
522643205`).
`sum_of_perfect_square_ancestors.py`
mirrors the ★ arm, byte-identical.

## Differential

| | property |
|---|---|
| P1 | the star arm agrees with the oracle |
| P2 | the Solution arm agrees with the oracle |
| P3 | the brute arm agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the answer is between 0 and `n * (n - 1) / 2` |
| P6 | the LeetCode examples and structured cases: 3, 1, 2, 0, 1, 0, 10, 2, 11, 6, 4, 2, 2, 15 |
| P7 | every rooted parent shape with `n <= 7` (874 trees) |
| P8 | every value assignment over `[1,2,3,4,6,9]` on a 5-chain and a 5-star (15552 cases) |
| P9 | the 100 big cases fold to 40500321 |
| P10 | the 1000 random cases fold to 522643205 |
| P11 | 161 of those answer 0 and the maximum answer is 31 |
| P12 | the star arm is deterministic |
| P13 | `n = 100000` chain of 1s answers `n * (n - 1) / 2` (star) |
| P14 | `n = 100000` chain alternating 2, 8 answers `n * (n - 1) / 2` (star) |
| P15 | `n = 100000` wide tree, root 1 and children 4, answers `n - 1` (all arms) |

All 88,723 checks pass: `1000 cases:
checksum 522643205, 88723 checks over 3
arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 cases
generated in the loop, each a
3000-node random recursive tree with
values from the same 20-value pool, LCG
seeded 3715 continuing across cases;
generation is inside the timed region.
Every implementation prints `50 cases:
checksum 127702485`, verified on Kara
(`karac check`, `karac run` and the
built binary), Rust (with and
without overflow checks), C and Python.
`bench.sh` is generated by
`scripts/new-bench.sh`; Go untested, no
Go toolchain here.

BENCHTAB

Measured whole-process medians 2026-12-30 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~2.1 at bench start, relative only; sink identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 42 ms |
| Rust (`rustc -O`) | 47 ms |
| Rust (`rustc -O`, overflow-checks) | 46 ms |
| C (`clang -O3`) | 23 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.41 s |
