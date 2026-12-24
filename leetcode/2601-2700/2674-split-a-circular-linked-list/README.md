# 2674. Split a Circular Linked List

Given a circular linked list `list` of positive integers,
split it into 2 circular linked lists so that the first one
contains the first half of the nodes in `list` (exactly
`ceil(list.length / 2)` nodes) in the same order they
appeared in `list`, and the second one contains the rest of
the nodes in `list` in the same order they appeared in
`list`. Return an array of length 2 whose first element is
the head of the first circular linked list and whose second
element is the head of the second.

```
nums = [1,5,7]     ->  [[1,5],[7]]
nums = [2,6,1,5]   ->  [[2,6],[1,5]]
```

**Constraints:** the number of nodes is in `[2, 10^5]`;
`0 <= Node.val <= 10^9`; `LastNode.next = FirstNode`, where
`LastNode` is the last node of the list and `FirstNode` is
the first one.

The kata adapts the signature to values in and out: each arm
is `fn split_circular_linked_list(values: Vec[i64]) ->
Vec[Vec[i64]]` (the solution arm as
`Solution.split_circular_linked_list`; the brute arm as
`split_circular_linked_list_brute`), where the input Vec is
the cycle's values in order starting at the head and the
output is the two halves' values, first half first. Values
are `i64` for uniformity with the rest of the corpus. The
adaptation costs the kata nothing: every arm rebuilds the
statement's actual circular list internally as `shared
struct Node` values whose last node points back at the head,
and collects each resulting cycle back into a Vec by walking
until identity closes it, so the cycle traversal, the
midpoint search, and the rewiring are all still probed --
only the harness speaks Vec.

## Approaches

| file | mechanism |
|---|---|
| `split_circular_linked_list.kara` ★ | slow/fast pointers on the shared cycle: fast laps two steps at a time and stops when its next step (or the one after) would land back on the head, leaving slow on the first half's tail for both parities; rewire exactly two `next` fields (first tail back to the head, old last node to the second head) and collect both cycles |
| `split_circular_linked_list_solution.kara` | the Solution template's arm: count, then walk -- one lap counts the nodes, the first half is `(n + 1) / 2`, a second walk of `half - 1` steps stands on its tail; same rewiring and collection |
| `split_circular_linked_list_brute.kara` | split the values, rebuild the cycles: the halves are the slices `values[0..half]` and `values[half..n]` copied out with `to_vec`, each rebuilt as its own fresh cycle and collected back; no midpoint is searched for and every node is allocated fresh |
| `differential.kara` | the three arms against a take/skip oracle, eight more properties |

Idiomatic probing notes. Node identity is the whole problem
here, and it works as written: a `shared struct Node` handle
has no `==` -- writing `a == b` is `error[E0208]`, and the
diagnostic offers exactly the two readings, `a.ref_eq(b)`
for identity and `#[derive(PartialEq)]` for field
comparison. Identity is the only safe one on a cycle, since
field comparison would chase `next` around the loop forever,
and `ref_eq` is what terminates every walk in the star and
solution arms: the slow/fast stop condition, the count lap,
and both collections. Building the cycle is the linked-list
katas' append pattern closed by one assignment,
`tail.next = Some(head)`, and the split itself is two more
assignments of the same shape. Each step through the
`Option[Node]` field goes through a small total helper,
`nxt`, which matches on the option and returns the node
itself on `None`; `node.next.unwrap()` also works (probed),
but on a cycle the `None` case is unreachable by
construction, so the helper keeps the arms free of a panic
path the type cannot rule out. The brute's slices are
`Slice[i64]`, not `Vec[i64]` -- assigning one to a Vec is
`error[E0200]`, whose diagnostic names `.to_vec()` as the
copy, which is what the brute calls. The oracle's
`iter().take(half).collect()` / `iter().skip(half).collect()`
pair and `Vec[Vec[i64]]` equality in the differential's
tally all work as written. No feature gap found; nothing
here needs a ledger row.

All three arms print the same 3 lines: the examples above
plus `[1, 2]`, `[0, 0, 0]`, `[10, 20, 30, 40, 50]` and
`[1000000000, 0]` (`[[1, 5], [7]] [[2, 6], [1, 5]] [[1],
[2]] [[0, 0], [0]] [[10, 20, 30], [40, 50]] [[1000000000],
[0]]`); a big case, one cycle of 10000 values `(i % 1000) +
1` for `i` in 1..10000 (`big case: 5000 + 5000 nodes, sum
5005000, checksum 183839299`); and 2000 random cycles from
the LCG (2..21 nodes, values in 0..999999) (`2000 random
cases: checksum 452916143`). Every checksum folds in each
half's length and then each value as `check = (check * 131
+ got) % 1000000007`, first half then second, so the split
boundary is part of the checksum.
`split_circular_linked_list.py` mirrors the ★ arm, Node
class and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal oracle (take/skip over the values: the first half
is exactly the first `ceil(n / 2)` values, which no arm
computes with iterators). 1500 random cases from the same
LCG generation as the harness.

| | property |
|---|---|
| P1 | the three arms equal the take/skip oracle |
| P2 | the first half has `ceil(n / 2)` nodes, the second `n / 2` |
| P3 | concatenating the halves restores the cycle |
| P4 | the total is preserved |
| P5 | appending two values moves the boundary one node later |
| P6 | scaling the values scales both halves |
| P7 | splitting the doubled cycle returns the cycle twice |
| P8 | neither half is empty; the first is never shorter |
| P9 | the arms agree |

All 19,500 checks pass: `1500 cases: checksum 439699068,
19500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 2000 random cycles from the LCG
(800..1200 nodes, values in 0..999), folding each half's
length and values into the checksum. Every implementation
prints `2000 random cases: checksum 132833630`; that sink
was verified identical across the Kara, Rust, C and Python
mirrors. The Rust mirror spells the shared nodes as
`Rc<RefCell<Node>>` with `Rc::ptr_eq` for identity (the two
resulting cycles are reference-count cycles and leak rather
than drop), the C mirror mallocs both cycles and frees each
node by node after breaking it, and the Python mirror uses
a `__slots__` Node class, so all four pay for the same node
allocations the star arm makes. Generation is inside the
timed region for every implementation.

BENCHTAB

Measured by hand under the build lock (load average about
2.1-2.5, sibling katas benching on the same VM, so the
medians are soft -- the overflow-checks Rust twin came out
faster than plain Rust, which is noise, not signal), one
warmup run then medians of 5 runs: Kara 294 ms, Rust 308 ms
(246 ms with overflow checks on), C 104 ms, and Python
2.13 s (median of 3). Roughly two million node allocations
per run dominate, which is why Kara and Rust cluster
together while C's malloc/free cycle pulls ahead. The Go
mirror is written but untested -- no Go toolchain on this
machine.
