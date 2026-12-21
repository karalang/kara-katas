# 1474. Delete N Nodes After M Nodes of a Linked List

Given the head of a linked list and integers `m` and `n`, repeatedly
keep the next `m` nodes and delete the next `n` nodes, until the end
of the list.

```
[1,2,3,4,5,6,7,8,9,10,11,12,13], m = 2, n = 3  ->  [1,2,6,7,11,12]
[1,2,3,4,5,6,7,8,9,10,11],      m = 1, n = 3  ->  [1,5,9]
[1,2,3,4,5,6,7,8,9,10,11],      m = 3, n = 1  ->  [1,2,3,5,6,7,9,10,11]
```

**Constraints:** `1 <= m, n <= 1000`, `1 <= list length <= 10^4`.

The harness passes the list as its value list. Each arm is
`fn delete_nodes(head: Vec[i64], m: i64, n: i64) -> Vec[i64]` (the
solution arm as `Solution.delete_nodes`).

Probing note: a `shared struct Node { val: i64, mut next: Option[Node] }`
linked list works in Kāra as written; `Option[Box[Node]]` is rejected
with a clear diagnostic (Kāra has no `Box`; a `shared struct` is the
handle). No gap filed — the diagnostic names the design.

## Approaches

| file | mechanism |
|---|---|
| `delete_nodes.kara` ★ | index walk: take `m`, skip `n`. O(len) |
| `delete_nodes_solution.kara` | the Solution template's arm: `enumerate().filter(|p| p.0 % (m + n) < m).map(|p| p.1)`. O(len) |
| `delete_nodes_brute.kara` | literal keep/delete counters, one node at a time. O(len) |
| `differential.kara` | the three arms against the statement read literally (position in block), five more properties |

All arms print the same 3 lines: the examples above plus a list
shorter than `m` (`1,2,6,7,11,12 | 1,5,9 | 1,2,3,5,6,7,9,10,11 |
1,2`); 100000 nodes at `m = 3, n = 7` (`100000 nodes: 30000 kept, sum
1499880000`); and 2000 random cases (`2000 random cases: 21703 kept
in all, checksum 745774753`). `delete_nodes.py` mirrors the ★ arm,
byte-identical.

## Differential

1500 random cases, length 1..40, `m` and `n` in 1..5.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | the list never grows |
| P3 | the first node is always kept |
| P4 | `m` covering the whole list keeps everything |
| P5 | a wider delete keeps no more |
| P6 | the ★ arm's answer |

All 12,000 checks pass: `1500 cases: checksum 659362589, 12000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 100000 nodes at
`m = 3, n = 7`, values from the LCG. Every implementation prints
`200 rounds of 100000 nodes: checksum 792293521`.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet. The Go mirror is written but untested
(no Go toolchain in the authoring sandbox).
