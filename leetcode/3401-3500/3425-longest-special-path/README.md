# 3425. Longest Special Path

Given a tree of `n` nodes rooted at 0, with edges
`[u, v, len]` and a value `nums[i]` per node, a
special path runs downward from an ancestor to a
descendant (a single node counts) and visits no
value twice. Return `[length, nodes]`: the maximum
total edge length of a special path, and among
paths of that length the minimum number of nodes.

```
edges = [[0,1,2],[1,2,3],[1,3,5],[1,4,4],[2,5,6]]
nums  = [2,1,2,1,3,1]   ->  [6, 2]
edges = [[1,0,8]], nums = [2,2]  ->  [0, 1]
```

In the first example the best path is `1 -> 3`,
length 5, beaten by `2 -> 5` at length 6 with 2
nodes; extending upward from 2 to 1 or 0 repeats
the value 1 or 2. In the second, the only two-node
path repeats the value 2, so a single node wins.

**Constraints:** `2 <= n <= 5 * 10^4`; edge lengths
are positive; `nums` values repeat freely. Each arm
is `fn longest_special_path(edges: Vec[Vec[i64]],
nums: Vec[i64]) -> Vec[i64]` (the solution arm as
`Solution.longest_special_path`; the brute arm as
`longest_special_path_brute`), returning the
two-element `[length, nodes]`. The arms also handle
the empty tree (`[0, 0]`) and a single node
(`[0, 1]`) outside the constraints, and lengths far
beyond them in i64 -- the harness checks a chain of
two `1000000` edges answering `[2000000, 3]`.
Positive lengths are load-bearing for the two
window arms: for a fixed descendant endpoint, the
highest legal ancestor gives both the longest path
ending there and, among equal lengths, the same
start, so scoring one window per node finds the
optimum and its node count.

The whole problem is the window on the root path:
as the walk descends, the special paths ending at
the current node are exactly the suffixes of the
root path with no repeated value, and they differ
only in how the top of that suffix is found --
jumping past the last occurrence, shrinking a Set
window node by node, or not maintaining a window
at all and scoring every ancestor-descendant pair.

## Approaches

| file | mechanism |
|---|---|
| `longest_special_path.kara` ★ | sliding-window DFS: `prefix[d]` is the root distance at depth `d`, a `Map` holds each value's deepest depth on the current root path, and entering a node whose value last occurred at depth `p` jumps the window top `left` to `p + 1`. The candidate ending here is `dist - prefix[left]` with `depth - left + 1` nodes. Iterative enter/exit frames restore the previous last depth and the old `left` on backtrack, so a 50000-node chain needs no call stack. O(n) expected time, O(n) space |
| `longest_special_path_solution.kara` | the Solution template's arm: an iterative stack DFS holding the window explicitly -- `path[d]`/`prefix[d]` for the root path and a `Set` of the values in `path[left..=depth]`. Entering a duplicate value shrinks `left` one node at a time, evicting values from the Set, until the earlier copy is gone; exit frames carry the evicted values and the old `left` so backtracking restores the parent window exactly. No last-occurrence map. O(n) expected time, O(n) space |
| `longest_special_path_brute.kara` | every ancestor-descendant pair literally: root the tree, then for each ordered pair `(a, b)` climb from `b` toward the root collecting values in a plain `Vec` (linear `contains`, no Set or Map), counting the pair only if the climb reaches `a` before a repeat or the root, and score it directly. O(n^3) worst-case time, O(n) space |
| `differential.kara` | the three arms against a literal all-pairs oracle (climb collects the path, values checked pairwise, lengths summed), eleven more properties, and fixed example / empty / single-node / large-length cases |

Idiomatic probing notes. Two spellings needed
adjustment. Binding a map lookup,
`let prev = last.get(v).unwrap_or(-1);`, keeps a
borrow of the map alive, so the next
`last.insert(...)` is `error[E0516]`
("cannot mutably borrow `last` while `prev`
still holds a borrow of it"); the compiler suggests
`.cloned()`, and `last.get(v).cloned().unwrap_or(-1)`
checks and runs, which is what the star arm uses.
Pushing a nested element,
`reversed.push(edges[edges.len() - 1 - i])`, is
`error[E0515]` ("cannot move a non-`Copy` value out
of a collection element"); `.clone()` on the element
fixes it, as the adjacency build already does with
`let e = edges[i].clone();`. Everything else worked
as written: `Map`/`Set` `insert`/`contains`/`remove`,
a frame `struct` carrying a `Vec[i64]` field (the
solution arm's evicted-values list) pushed and popped
on a `Vec` stack, tuple adjacency
`Vec[Vec[(i64, i64)]]` built with
`Vec.filled(n, Vec.new())`, nested literals
`[[0, 1, 2], ...]` for `Vec[Vec[i64]]`, and
returning `[best_len, best_nodes]`. `karac fmt
--check` flags the kata files, as it does the
neighbouring katas; they stay in the pattern's
one-case-per-line shape.

All three arms print the same 3 lines: the examples
above plus `[]/[5]`, a distinct chain, an all-equal
chain, a duplicate-ended chain, a tie broken by
node count (`[5,2]` over the three-node path of the
same length), a huge edge blocked by a duplicate
value, a deep duplicate forcing the window to
shrink, a star with tied longest edges, the
`1000000`-edge chain, shuffled edge order, a
duplicate in the middle of a chain, another
node-count tie, a sliding chain of period 3, and
the empty tree
(`6,2 0,1 0,1 7,3 0,1 10,2 5,2 80,3 200,3 9,2 2000000,3 21,4 10,2 12,2 6,3 0,0`);
a big case, a 300-node chain with edge lengths
`(i % 7) + 1` and `nums[i] = i % 50`, so a special
path holds at most 50 nodes and the window slides
the whole way down (`big case: 196 50`); and 2000
random trees from the LCG (`n` in 1..12, each node
attached to a uniform earlier parent, lengths
1..10, values in 0..3 so duplicates are common)
(`2000 random cases: checksum 33636180`). The
checksum folds both answer components in as
`check = (check * 131 + got) % 1000000007`, length
first, then nodes. `longest_special_path.py`
mirrors the ★ arm (iterative DFS, last-occurrence
dict, exit frames) and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal all-pairs oracle: root the tree, then
for every ordered pair `(a, b)` climb from `b` to
the root collecting the nodes; the pair counts only
when the climb reaches `a`, its values are checked
pairwise (every pair of positions must differ), and
its edge lengths are summed. No arm searches this
way: the star jumps `left` past the last occurrence,
the solution shrinks a Set window node by node, and
the brute climbs with a linear `contains` scan that
stops at the first repeat. 1500 random trees from
the LCG (`n` in 0..12, uniform earlier parents,
lengths 1..10, values in 0..3, so the empty tree
occurs too), plus fixed example, empty,
single-node and `[2000000, 3]` large-length cases
on all three arms and the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the all-pairs oracle |
| P2 | bounds: length within `[0, total edge length]`; nodes 0 only when empty, else within `[1, n]` and the distinct-value count; zero length means one node |
| P3 | scaling every edge length by 3 scales the answer length by 3, same nodes |
| P4 | translating every value by 1000 changes nothing |
| P5 | negating every value changes nothing |
| P6 | reversing the edge list changes nothing |
| P7 | swapping every edge's endpoints changes nothing |
| P8 | a new leaf carrying its parent's value, however long its edge, changes nothing |
| P9 | a fresh-valued leaf under the root with an edge longer than the answer wins as `[length + 1000, 2]` |
| P10 | relabelling values all-distinct can only lengthen the best path, and the star still matches the oracle there |
| P11 | two-node trees exactly: equal values `[0, 1]`, distinct values take the whole edge |
| P12 | the arms agree |

All 52,540 checks pass: `1500 cases: checksum
584171939, 52540 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 trees from the LCG,
each 20000 nodes -- `nums[i]` in 0..63, node `i > 0`
attached to a uniform earlier parent with length
1..10 -- folding both answer components into the
checksum. Every implementation prints
`50 queries: checksum 811321671`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed
region for every implementation. The C mirror
specialises where the bench lets it: values in
0..63 make the last-occurrence table a
direct-indexed array instead of a hash map, and
adjacency is flat head/next arrays instead of a
vector of vectors, which is most of its lead.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average about 2.6-3.0, so the medians are soft), one warmup run then medians of 5 runs (Python median of 3): Kara 349 ms, Rust 251 ms, C 68 ms, Python 4.12 s. The Go mirror is written but untested -- no Go toolchain on this machine.
