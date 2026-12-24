# 2689. Extract Kth Character From the Rope Tree

Given the root of a binary tree and an integer `k`, where
every node also has a string `node.val` of lowercase
English letters (possibly empty) and a non-negative
integer `node.len`, return the `k`-th character (1-indexed)
of the string the tree represents. There are two kinds of
node: a leaf has no children, `node.len = 0`, and a
non-empty `node.val`; an internal node has at least one
child, `node.len > 0`, and an empty `node.val`. The
represented string `S[node]` is `node.val` at a leaf and
`concat(S[node.left], S[node.right])` at an internal node,
with `S[node].length = node.len` -- a missing child
contributes the empty string.

Constraints (premium problem; statement, examples and
constraints verified against public mirrors): at most
1000 nodes, leaf strings of at most 50 characters, and
`k` always inside `S[root]`.

```
root = [10,4,"abcpoe","g","rta"], k = 6  ->  "b"
root = [12,6,6,"abc","efg","hij","klm"], k = 3  ->  "c"
root = ["ropetree"], k = 8  ->  "e"
```

The first tree represents `"grtaabcpoe"` -- the left
subtree is `"g" + "rta"` -- so character 6 is the second
character of the right leaf. The second represents
`"abcefghijklm"`. The third is a lone leaf, answered
directly from its `val`. The trap in the statement is the
leaf encoding: a leaf's represented length is
`node.val`'s length, not its `len` field, which is 0, so
any descent that reads `left.len` alone goes right at
every leaf boundary.

Each arm is `get_kth_character(root, k) -> char` over a
`shared struct RopeTreeNode { len: i64, val: String, left:
Option[RopeTreeNode], right: Option[RopeTreeNode] }`
exactly as the statement spells the node (the Solution arm
as `Solution.get_kth_character`, the brute arm as
`get_kth_character_brute`). The harness builds trees with
`leaf` / `internal` constructors, the latter computing the
stored `len` from its children, and builds balanced ropes
from leaf lists for the sweeps.

## Approaches

| file | mechanism |
|---|---|
| `extract_kth_character.kara` ★ | iterative descent on the stored lengths: at an internal node compare `k` with the left subtree's represented length (the child's `len` if internal, its `val` length if a leaf, 0 if absent) and descend into exactly one child, subtracting the left length going right; a leaf answers `val.char_at(k - 1)`. One root-to-leaf path, nothing materialised. O(height) |
| `extract_kth_character_solution.kara` | the Solution arm: flatten the leaves with an explicit stack (right child pushed before left, so leaves come off in order; missing children are never pushed), then scan the leaf lengths until the running total reaches `k`. The stored `len` fields are never read. O(nodes) |
| `extract_kth_character_brute.kara` | materialise `S[root]` exactly as defined -- leaf `val`, internal concatenation of the children's strings, empty for a missing child -- then `char_at(k - 1)` of the whole string. Every query rebuilds everything, which is what the rope exists to avoid. O(total length) per query |
| `differential.kara` | the three arms against a leaf-join oracle, eight more properties |

Idiomatic probing notes. The statement's node works as
written: a field literally named `len` on a `shared
struct`, `Option[RopeTreeNode]` children matched and
`unwrap()`ed on the descent, and the same root handle
reused inside wrappers and beside itself in the
differential (which is why the node is `shared`; a plain
recursive `struct` also checks, probed, but its values
move). Two spellings are rejected with guidance rather
than silently accepted: `node.val[k - 1]` is
`error[E0268]` -- String has no `[]` indexing because it
would hide an O(n) UTF-8 scan, and the diagnostic offers
`char_at(i)` (used everywhere here) or `bytes()[i]` -- and
building a leaf from a bare `String` parameter needs
`own String`, since a bare parameter borrows
(`error[E0200]`, whose message names both fixes). The
harness's letter generation goes through
`alphabet.char_at(..).unwrap()` and `String.push(char)`;
casting an integer to `char` directly is
`error[E_INT_AS_CHAR]` with `char.try_from(n)` as the
offered route (probed). `Vec[String]` `join("")` in the
oracle, `leaves[lo].clone()` out of the leaf list, and
`char` equality in the differential tally all work as
written. No feature gap found; nothing here needs a
ledger row.

The harness folds each case's leaf count, total length,
`k` and answer character code into a checksum by
`(check * 131 + got) % 1000000007`. One LCG stream
(`seed = (seed * 1103515245 + 12345) % 2147483648`,
`next = seed / 65536`) from seed 2689 feeds the random
sweep.

The three arms print the same 3 lines: the three examples
above plus a single character (`x`, k=1), both sides of a
leaf boundary (`"abc" + "def"` at k=3 and k=4), and
one-child internal nodes on each side (`y` from a
right-only root, `p` from a left-only root), together
`b c e x c d y p`; a big case, one balanced rope of 128
leaves of 20 characters each (leaf `i` is the alphabet
rotated by `i`) with every one of the 2560 positions
queried (`big case: 128 leaves, 2560 characters, checksum
624887394`); and 2000 random ropes of 1..12 leaves of
1..5 letters with `k` uniform over the represented string
(`2000 random cases: checksum 436736112`).
`extract_kth_character.py` mirrors the ★ arm, node class
and all, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and a
literal oracle sharing no mechanism with any of them: it
joins the leaf strings the tree was built from and indexes
the result -- no tree walk, no stored lengths, no
materialisation of the node structure. Cases are 1500
random ropes of 1..10 leaves of 1..4 letters from the
harness LCG at seed 2689, `k` uniform over the string.

| | property |
|---|---|
| P1 | every arm's answer equals the oracle's |
| P2 | the ends of `S[root]` are the first and last characters |
| P3 | leaf boundaries: last character of the first leaf, first of the last leaf, at their cumulative positions |
| P4 | appending a leaf on the right leaves old answers in place and puts the new leaf after them |
| P5 | prepending a leaf on the left shifts every old answer by its length |
| P6 | mirroring the tree reverses the leaf order (each leaf's characters stay put), matching the oracle over the reversed leaf list |
| P7 | a one-child wrapper on either side changes nothing |
| P8 | the rope beside itself answers the same at `k` and `k + total` |
| P9 | the arms agree with each other |

All 28,500 checks pass: `1500 cases: checksum 931251674,
28500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on one balanced rope of 8192
leaves of 8 lowercase letters each from the LCG at seed
2689 (65536 characters), built once, then 500000 random
`k` queries from the same LCG stream, each folding `k`
and the answer's character code into the checksum. The
mirrors keep the same descent and differ only in the node
representation each language reaches for: `shared struct`
in Kara, `Box` nodes in Rust, malloc'd structs with a
fixed leaf buffer in C, pointer structs in Go, and a
`__slots__` class in Python. Every implementation prints
`8192 leaves, 500000 queries: checksum 822030665`; that
sink was verified identical across the Kara, Rust (both
overflow settings), C and Python mirrors. Generation and
tree building are inside the timed region for every
implementation. BENCHTAB

Measured by hand under the build lock (load average about
3.5, sibling katas benching on the same VM, so the
medians are soft; mins in parentheses), whole-process
medians of 9 runs after one warmup, Python 5 runs: Kara
210.2 ms (156.4), Rust 126.7 ms (118.7), Rust with
overflow checks 157.1 ms (121.5), C 90.5 ms (43.5), and
Python 3306.0 ms (2881.4). Half a million descents of
depth 13 over 16383 shared nodes is where Kara pays
against Rust's `Box` walk and C's raw pointers, while the
one-time build of the same tree is inside every timing.
The Go mirror is written but untested -- no Go toolchain
on this machine.
