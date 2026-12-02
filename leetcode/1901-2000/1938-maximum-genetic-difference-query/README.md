# 1938. Maximum Genetic Difference Query

There is a rooted tree consisting of `n` nodes numbered `0` to `n - 1`.
Each node's number denotes its unique genetic value (i.e. the genetic
value of node `x` is `x`). The genetic difference between two genetic
values is defined as the bitwise-XOR of their values. You are given the
integer array `parents`, where `parents[i]` is the parent for node `i`.
If node `x` is the root of the tree, then `parents[x] == -1`. You are
also given the array `queries` where `queries[i] = [node_i, val_i]`. For
each query `i`, find the maximum genetic difference between `val_i` and
`p_i`, where `p_i` is the genetic value of any node that is on the path
between `node_i` and the root (including `node_i` and the root). More
formally, you want to maximize `val_i XOR p_i`. Return an array `ans`
where `ans[i]` is the answer to the `i`th query.

```
parents = [-1,0,1,1], queries = [[0,2],[3,2],[2,5]]                ->  [2,3,7]
parents = [3,7,-1,2,0,7,0,2], queries = [[4,6],[1,15],[0,5]]      ->  [6,14,7]
```

**Constraints:** `2 <= parents.length <= 10^5`; `0 <= parents[i] <=
parents.length - 1` for every node `i` that is not the root, and
`parents[root] == -1`; `1 <= queries.length <= 3 * 10^4`; `0 <= node_i
<= parents.length - 1`; `0 <= val_i <= 2 * 10^5`.

The arms are `fn max_genetic_difference(parents: Vec[i64], queries:
Vec[Vec[i64]]) -> Vec[i64]`.

## Approaches

| file | mechanism |
|---|---|
| `max_genetic_difference.kara` ★ | the queries gathered at their nodes and the tree walked once from the root with an explicit stack: a binary trie of the values on the path down, each trie node counting the path values under it, a value put in on the way down and taken out on the way back up, and a query answered by asking for the opposite bit at each level. O((n + q) log V) |
| `max_genetic_difference_recursive.kara` | the same walk by recursion, a method of a `Walk` struct, the trie a `Vec` of `Node` structs with an `Array[i64, 2]` of children. O((n + q) log V) |
| `max_genetic_difference_persistent.kara` | a persistent trie: each node's version is its parent's with the node's own value put in, the path copied and every other subtree shared, so each query is answered online from its node's version. O((n + q) log V) |
| `max_genetic_difference_walk.kara` | each query walking from its node up to the root. O(q · depth) |
| `max_genetic_difference_solution.kara` | a Rust solution as LeetCode's Rust users write it (a recursive `dfs` with nested `update` and `query` functions over a `Vec<[usize; 2]>` trie), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's two examples (`[2, 3, 7]
[6, 14, 7]`); four edges, two nodes asked at each with the value 0, the
root alone asked with the largest value, a path whose root is its last
node asked at its other end, and a star asked at a leaf and at its
centre (`[0, 1] [200000] [3] [7, 4]`); the constraints' most, 10^5 nodes
and values up to 2 · 10^5, with 3 · 10^4 queries on a random tree and
300 on a path 10^5 nodes deep, each folded to a checksum (`the most:
tree 704738186, path 972304857`); and 3000 random cases of 2 to 10 nodes
and 1 to 4 queries with values below 32 (`3000 random cases: checksum
30839137`). The random trees hang each node, in a shuffled order of the
labels, under one of those before it. `max_genetic_difference.py`
mirrors the ★ arm, and its output is byte-identical; Python's literal
reading, each query's path gathered by following parents and the most of
`val XOR p` over it, agrees with it on every case. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`, the recursive arm and the solution recursing
10^5 deep on the path.

The Mend loop: the ★ and walk arms and the harness check clean as first
written. The persistent arm declared its receivers Rust's way, `self:
mut ref Trie` and `self: ref Trie`; check refuses each with E0001, and
`karac fix` writes `mut ref self` and `self`, 2 fixes. The recursive arm
took the same for its three receivers, `[i64; 2]` to `Array[i64, 2]`,
and the `.to_vec()` dropped from its `nodes` field's one-element
literal, 6 fixes by `karac fix`'s count. Check then refused
`self.visit(c)` inside `for c in self.children[node].iter()` with E0516,
as the call writes `self` while the loop borrows it, and named the
remedy, iterating a copy; that is not a fix the compiler can apply
without knowing the loop leaves the copy's source alone, and `.clone()`
was put in by hand. The Rust solution takes 85 fixes by `karac fix`'s
count, and its diff is: `struct Solution {}` added; the nested `update`,
`query` and `dfs` moved out to top-level functions; `Vec<..>` to
`Vec[..]`, `[usize; 2]` to `Array[i64, 2]` and `usize` to `i64`; `&mut
Vec<..>` parameters to `mut ref Vec[..]`, `&Vec<..>` to `ref Vec[..]`,
and the calls' `&mut trie` to `mut trie`; `for &(v, i) in &by_node[u]`
to `for (v, i) in ref by_node[u]`, and `(i, &p)` to `(i, p)`;
`vec![vec![]; n]` to `Vec.filled(n, Vec.new())`, `vec![[0usize; 2]]` to
`[[0; 2]]` and `vec![0i32]` to `[0i32]`; the `as usize` casts dropped;
and `&&` to `and`. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: each query's path from its node to the root gathered by
following parents, and the most of `val XOR p` over the path's nodes. It
runs 2000 random cases drawn as the harness's random ones are. Each arm
meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the queries in reverse order give the answers reversed |
| P3 | a new leaf, hung under a random node, is on no query's path and changes nothing |
| P4 | each answer is `val` XOR some node on the query's path, and at least `val` XOR the node and XOR the root |
| P5 | each query asked one node up, a shorter path, gives no more |
| P6 | the ★ arm's answer |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 808879032,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a trie node taken for the opposite bit even with no path value left under it | P1 776, P3 565, P4 776, P6 3104 |
| M2 | ★: the same bit sought at each level, not the opposite | P1 2000, P4 2000, P6 8000 |
| M3 | recursive: a node's value put in again on the way back up, never taken out | P1 704, P3 204, P4 704, P6 704 |
| M4 | recursive: with no opposite bit, the missing child followed | P1 1804, P4 1756, P6 1804 |
| M5 | persistent: each node's version built from the empty trie, holding only its own value | P1 1471, P4 1331, P5 1345, P6 1471 |
| M6 | persistent: the opposite bit taken even where its subtree is empty | P1 2000, P4 2000, P6 2000 |
| M7 | walk: the root never reached | P1 1537, P4 1537, P6 1537 |
| M8 | walk: `val | p` in place of `val ^ p` | P1 1060, P4 1060, P6 1060 |
| M9 | solution: a value counted in again on the way back up | P1 704, P3 204, P4 704, P6 704 |
| M10 | solution: the bit flipped, so the same bit is sought | P1 2000, P4 2000, P6 2000 |

## Benchmarks

The bench builds one random tree of 10^5 nodes and ten sets of 3 · 10^4
queries with values up to 2 · 10^5 once, and makes 20 calls of the ★
arm, each with the query set the checksum so far picks. Rust and Go walk
the same flat trie with the same explicit stack; C keeps the children
and the queries at each node in counted arrays (CSR) rather than a list
per node, and grows its trie by doubling. Every implementation prints
`20 calls: checksum 13164353`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.99 s against Rust's 1.1 s (1.0 s with
overflow checks on), C's 0.55 s and Go's 1.7 s; Python takes 21.1 s.
