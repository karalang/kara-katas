# 3327. Check if DFS Strings Are Palindromes

A tree of `n` nodes is rooted at 0 and given by `parent`, with
`parent[0] = -1`, and node `i` carries the letter `s[i]`. `dfs(x)` visits
each child of `x` in increasing order, then appends `s[x]` to a shared
string. For each node `i`, empty the string, call `dfs(i)`, and report
whether the string is a palindrome.

```
parent = [-1,0,0,1,1,2], s = "aababa"  ->  [true,true,false,true,true,true]
parent = [-1,0,0,0,0],   s = "aabcb"   ->  [true,true,true,true,true]
```

**Constraints:** `1 <= n <= 10^5`, `parent` is a valid tree rooted at
0, `s` is lowercase English letters.

## Approaches

| file | mechanism |
|---|---|
| `palindromes.kara` ★ | one recursive walk from the root writes the whole post-order string, each node's string being the stretch its subtree wrote; Manacher's algorithm over the string with `#` between letters, and a stretch is a palindrome when the radius at its centre covers it. A `struct` of the walk's state passed down as `mut ref`. O(n) |
| `palindromes_split.kara` | the walk with an explicit stack of `(node, done)` pairs, no recursion; Manacher's algorithm in its two-array form, odd and even centres apart with no `#`. O(n) |
| `palindromes_hash.kara` | prefix hashes of the post-order string read forwards and of it reversed, under two moduli; a stretch is a palindrome when the two agree on it. O(n) |
| `palindromes_mirror.kara` | a node's string read backwards is the walk that writes the node first and then its children's strings backwards, last child first; both walks made, and each node's two stretches compared with one hash modulo the Mersenne prime 2^61 - 1, multiplied in `i128`. O(n) |
| `palindromes_solution.kara` | a Rust solution as LeetCode's Rust users write it: a nested `fn dfs` over `usize`, then Manacher's algorithm over `^#a#b#...#$` with sentinels; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and two more
(one node, and a path whose string is the letters read from the leaf
up), one per line; then trees of 100000 nodes, the constraints' most (a
path of `a`s, so every node is a palindrome, a star of two letters, and
a random tree of two letters), each folded to a count and a checksum;
then 2000 random trees of 1 to 60 nodes, each node's parent drawn from
the nodes before it, from the first 1 to 3 letters. `palindromes.py`
mirrors the ★ arm, and its output is byte-identical.

```
[true, true, false, true, true, true]
[true, true, true, true, true]
[true]
[true, false, false, false, true]
100000 of 100000, checksum 916902198
99999 of 100000, checksum 277934796
76523 of 100000, checksum 234970178
2000 random trees: 44506 palindromes, checksum 424927418
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: for each node, a fresh empty string, `dfs` run from
that node with each child in increasing order and then the node's own
letter, and the string compared with itself reversed. It draws 2000
random trees of 1 to 30 nodes, from the first 1 to 3 letters, all
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | one answer per node, and every leaf a palindrome |
| P3 | every letter made an `a`: every node a palindrome |
| P4 | the letters renamed, a to c, b to a, c to b: the same answers |
| P5 | a new root put above node 0, every other number one higher: the same answers after the new root's |
| P6 | each arm agrees with at least three of the other four |

It prints `2000 trees, 23013 palindromes: checksum 143015133, 60000
checks over 5 arms: 0 failures` under every lane in Verification. A
Python reading of the same trees, each node's string built and compared
with `[::-1]`, gives the same count and checksum. On a failure it
prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. M1 first let a stretch through when the radius
at its centre covered one letter fewer than the stretch, which changes
nothing: with a `#` between letters, the radius at a centre always has
the parity of the stretch's length there, so a radius that reaches one
fewer reaches all of it. It was replaced by one two short.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a stretch taken as a palindrome when the radius falls two short | P1 1156, P6 1156 |
| M2 | ★: the children walked last first | P1 619, P6 619 |
| M3 | split: an odd stretch let off one letter each side | P1 770, P6 770 |
| M4 | split: the children pushed so the last comes off first | P1 619, P6 619 |
| M5 | hash: each stretch's hash taken with one power too few | P1 1926, P2 1926, P3 1926, P5 814, P6 1926 |
| M6 | hash: the mirrored stretch read from the forward hashes | P1 1200, P2 1183, P5 1965, P6 1200 |
| M7 | mirror: the mirrored walk takes the children first to last | P1 429, P6 429 |
| M8 | mirror: each subtree's size counting only its own children | P1 919, P6 919 |
| M9 | solution: each stretch read at the centre one place early | P1 2000, P2 2000, P3 2000, P6 2000 |
| M10 | solution: no radius grown past 2 | P1 1330, P3 1866, P6 1330 |

## Benchmarks

The bench runs the ★ arm on 18 trees of 100000 nodes, the constraints'
most, all drawn before any is answered, in all five languages: by turns
each node's parent drawn from all the nodes before it, or from the three
just before it, so the tree is deep, with letters from the first 1 to 3.
Every implementation prints `18 trees of 100000 nodes: 1056085
palindromes, checksum 804019647`. Each walks recursively, as the ★ arm
does; Python raises its recursion limit and runs in a thread with a
512 MiB stack.

BENCHTAB

## Verification

All five arms print the same output as `palindromes.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`b2e74d3a9a`.

## Writing it

The ★ arm checked clean as written: a recursive function writing
through a `mut ref` to a `struct` of three `Vec`s, an `if` as a `let`
value inside the Manacher loop, `min` on `i64`s, and a `map` over
`0..n` collected into `Vec[bool]`. The other three each took machine
fixes. In the split arm, Rust's `let (mut l, mut r) = (0, -1);`, twice,
drew E0001, and `karac fix` made each `let mut (l, r) = (0, -1);`. In
the hash arm, `c as i64` on a `u8` drew a `lossless_cast` warning, and
`karac fix` dropped the cast. In the mirror arm, a closure written `|..|
-> i64 { .. }` drew E0001, and `karac fix` removed the return type; it
also dropped the `lossless_cast`s `PRIME as i128` and `c as i64`.
`while let Some((x, done)) = stack.pop()`, `children[x].iter().rev()`,
`const BASE: i64`, `a as i128 * b as i128` and a closure capturing a
`Vec` of powers passed as written.

LeetCode's Rust solution, with the glue, took one `karac fix` run, which
reported 61 fixes; a second run found nothing left. The nested `fn dfs`
was lifted to the top level, its `usize` parameters `i64`, `&Vec` and
`&[u8]` parameters `ref Vec` and `Slice[u8]`, and `&mut Vec` ones `mut
ref`; `struct Solution {}` was added; `vec![vec![]; n]`, `vec![0; n]` and
`vec![0usize; m]` became `Vec.filled(..)`; `vec![b'^']` became the
literal `[b'^']`, which `push` then grows; `Vec::with_capacity(n)`
became `Vec.with_capacity(n)`; `for &v in &g[u]` and `for &c in &t`
became `for v in ref g[u]` and `for c in ref t`; `let (mut c, mut rr)
= (0usize, 0usize)` became `let mut (c, rr) = (0, 0)`; `as usize` on
`parent[i]` was dropped; `as_bytes()` became `bytes()`; and in the glue
`&Vec<i64>` and `&String` became `ref`, `|&p|` lost its `&`,
`Solution::` became `Solution.` and `s.clone()` was dropped.
`d[2 * c - i].min(rr - i)` and the sentinel-bounded `while` passed as
written.
