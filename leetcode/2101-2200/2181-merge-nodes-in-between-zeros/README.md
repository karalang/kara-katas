# 2181. Merge Nodes in Between Zeros

You are given the head of a linked list, which contains a series
of integers separated by `0`s. The beginning and end of the
linked list will have `Node.val == 0`. For every two consecutive
`0`s, merge all the nodes lying in between them into a single
node whose value is the sum of all the merged nodes. The modified
list should not contain any `0`s. Return the head of the modified
linked list.

```
head = [0,3,1,0,4,5,2,0]     ->  [4,11]
head = [0,1,0,3,0,2,2,0]     ->  [1,3,4]
```

**Constraints:** the number of nodes is in `[3, 2 * 10^5]`;
`0 <= Node.val <= 1000`; the first and last nodes have value `0`;
no two consecutive nodes have value `0`, so every segment between
zeros is non-empty and every segment sum is positive.

The kata adapts the signature to `Vec[i64]` in and out: each arm
is `fn merge_nodes_between_zeros(head: Vec[i64]) -> Vec[i64]`
(the solution arm as `Solution.merge_nodes_between_zeros`; the
brute arm as `merge_nodes_between_zeros_brute`), where the input
Vec is the list's values in order, zeros included, and the output
Vec is the merged list's values. Values are `i64` for uniformity
with the rest of the corpus (a segment sum is at most
`2 * 10^5 * 1000`, well inside `i32`). The star arm rebuilds the
statement's actual linked list internally, so the adaptation
costs the kata nothing: the node traversal is still probed, only
the harness speaks Vec.

## Approaches

| file | mechanism |
|---|---|
| `merge_nodes_between_zeros.kara` ★ | a real linked list: rebuild the input as `shared struct Node` values, walk it once accumulating each segment, append one fresh output node per segment onto a dummy-headed output list, then collect that list back into a Vec |
| `merge_nodes_between_zeros_solution.kara` | the Solution template's arm: an iterator `scan` whose state is the running segment sum -- each zero emits the sum it closes and resets, non-zeros emit a `-1` placeholder -- then `filter` and `collect` |
| `merge_nodes_between_zeros_brute.kara` | segment sums literally: the outer loop stands on each zero, the inner loop walks forward adding values until the next zero; no state carried between segments, no list built |
| `differential.kara` | the three arms against a prefix-sum oracle, eight more properties |

Idiomatic probing notes. `shared struct Node` with a
`mut next: Option[Node]` field works exactly as the linked-list
katas use it: `tail.next = Some(node); tail = node;` appends by
aliasing, and the dummy head makes the first emitted segment
uniform with the rest. There is no split-by-predicate on a Vec
iterator -- `head.iter().split(|x| x == 0)` is `error[E0236]: no
method 'split' on type 'VecIter'` (`split` is a string method) --
so the Python-style `sum(segment) for segment in split(head, 0)`
reading is not available, and the solution arm reaches for `scan`
instead. Ledger row B-2026-11-15-33 cites this
kata. Kara's `scan` closure takes the state by value and
returns `Some((next_state, item))`, unlike Rust's `scan`, which
lends the state to be written in place; writing the Rust form
gets a diagnostic that spells out the translation. A `fold`
carrying a `(Vec, sum)` pair also works (the pattern is
`let mut (out, sum) = acc;`), but it threads the output Vec
through the accumulator by hand where `scan` + `filter` +
`collect` stays a single pipeline. The placeholder trick relies
on the constraints: segment values are positive, so a real
segment sum is never `0` or negative, the leading zero's empty
segment emits `0`, and `filter(|s| s > 0)` drops exactly the
placeholders and that one empty segment. `Vec[i64]` equality,
`iter().sum()`, `iter().all(...)`, and
`enumerate().filter(...).map(...)` (the oracle's zero positions)
all work as written.

All three arms print the same 3 lines: the examples above plus
`[0,1,0]`, `[0,1000,1000,0]`, `[0,5,0,5,0,5,0]` and
`[0,1,2,3,4,0]` (`[4, 11] [1, 3, 4] [1] [2000] [5, 5, 5]
[10]`); a big case, one list of 10000 values `(i % 1000) + 1`
for `i` in 1..10000 with a zero after every 97th value and at
both ends (`big case: 104 segments, sum 5005000, checksum
974525428`); and 2000 random lists from the LCG (1..8 segments
of 1..10 values in 1..1000 between zeros) (`2000 random cases:
checksum 865568795`). Every checksum folds in the output length
and then each segment sum as `check = (check * 131 + got) %
1000000007`, so segment boundaries are part of the checksum.
`merge_nodes_between_zeros.py` mirrors the ★ arm, Node class and
all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a literal
oracle (prefix sums plus the zero positions: the segment between
consecutive zeros at `a` and `b` sums to `prefix[b] - prefix[a +
1]`, which no arm computes). 1500 random cases from the same LCG
generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the prefix-sum oracle |
| P2 | no zeros survive; every segment sum is positive |
| P3 | the total is preserved |
| P4 | one output per segment |
| P5 | rewrapping the output in zeros merges to itself |
| P6 | appending a segment appends its sum |
| P7 | scaling the values scales the sums |
| P8 | concatenating a second list at the shared zero concatenates the outputs |
| P9 | the arms agree |

All 18,000 checks pass: `1500 cases: checksum 894727767, 18000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random lists from the LCG
(40..60 segments of 10..30 values in 1..1000 between zeros, so
roughly a thousand nodes per list), folding each output length
and segment sum into the checksum. Every implementation prints
`2000 random cases: checksum 265613835`. The Rust mirror spells
the shared nodes as `Rc<RefCell<Node>>`, the C mirror mallocs and
frees both lists node by node, and the Python mirror uses a
`__slots__` Node class, so all four pay for the same node
allocations the star arm makes.

BENCHTAB

Measured by hand under the build lock (load average about
4.5-4.8, sibling katas benching on the same VM, so individual
runs are bimodal and the medians are soft), one warmup run then
medians of 5 runs: Kara 164.9 ms, Rust 96.4 ms (96.8 ms with
overflow checks on), C 79.3 ms, and Python 2.16 s (median of 3).
The node allocations dominate: roughly two million input nodes
plus a hundred thousand output nodes per run, which is why the
compiled implementations cluster within a factor of two of each
other rather than spreading by code quality. The Go mirror is written but untested -- no Go
toolchain on this machine.
