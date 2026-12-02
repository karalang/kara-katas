# 1948. Delete Duplicate Folders in System

Due to a bug, there are many duplicate folders in a file system. You are
given a 2D array `paths`, where `paths[i]` is an array representing an
absolute path to the `i`th folder in the file system. For example,
`["one", "two", "three"]` represents the path `"/one/two/three"`. Two
folders (not necessarily on the same level) are identical if they
contain the same non-empty set of identical subfolders and underlying
subfolder structure. The folders do not need to be at the root level to
be identical. If two or more folders are identical, then mark the
folders as well as all their subfolders. For example, folders `"/a"` and
`"/b"` with subfolders `x`, `x/y` and `z` under each are identical, and
they, with all their subfolders, should be marked. However, if the file
structure also included the path `"/b/w"`, then the folders `"/a"` and
`"/b"` would not be identical. Note that `"/a/x"` and `"/b/x"` would
still be considered identical even with the added folder. Once all the
identical folders and their subfolders have been marked, the file system
will delete all of them. The file system only runs the deletion once, so
any folders that become identical after the initial deletion are not
deleted. Return the 2D array `ans` containing the paths of the remaining
folders after deleting all the marked folders. The paths may be returned
in any order.

```
paths = [["a"],["c"],["d"],["a","b"],["c","b"],["d","a"]]                                  ->  [["d"],["d","a"]]
paths = [["a"],["c"],["a","b"],["c","b"],["a","b","x"],["a","b","x","y"],["w"],["w","y"]]  ->  [["c"],["c","b"],["a"],["a","b"]]
paths = [["a","b"],["c","d"],["c"],["a"]]                                                  ->  [["c"],["c","d"],["a"],["a","b"]]
```

**Constraints:** `1 <= paths.length <= 2 * 10^4`, `1 <= paths[i].length
<= 500`, `1 <= paths[i][j].length <= 10`, `1 <= sum(paths[i][j].length)
<= 2 * 10^5`; `paths[i][j]` consists of lowercase English letters; no
two paths lead to the same folder; for any folder not at the root level,
its parent folder will also be in the input.

The arms are `fn delete_duplicate_folder(paths: Vec[Vec[String]]) ->
Vec[Vec[String]]`. As the answer may come in any order, the harness
sorts it before printing or folding it.

## Approaches

| file | mechanism |
|---|---|
| `delete_duplicate_folder.kara` ★ | the folders as a trie held in one `Vec`, each folder's subfolders by name in a `SortedMap`; each folder's signature, its subfolders' names and signatures in name order, built bottom up by walking the indexes backwards, as a subfolder always comes after its parent; the signatures counted in a `Map`, and the folders left gathered with a stack, a folder with subfolders whose signature another shares skipped with all under it. O(L d) for L names in all and depth d, as a signature holds every name below its folder |
| `delete_duplicate_folder_ids.kara` | each folder's structure interned bottom up, by recursion, as a small integer id, its key the sorted subfolder names with their ids, so two folders are compared by one id rather than a whole string; then each input path kept when no folder along it has an id used twice. O(L log L) |
| `delete_duplicate_folder_paths.kara` | no trie: with the paths sorted, each folder's descendants are the run of paths after it that start with it, and its signature is their paths relative to it; a deleted folder's run skipped with it. O(L d) |
| `delete_duplicate_folder_shared.kara` | a trie of reference-counted `shared struct` nodes, each signed in place, into its `mut sig` field, by one recursion, and the folders left gathered by another. O(L d) |
| `delete_duplicate_folder_solution.kara` | a Rust solution as LeetCode's Rust users write it (a `Vec` of `#[derive(Default)]` nodes with `BTreeMap` children, and `serialize`, `mark` and `collect` helpers on `Self`), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 6 lines: LeetCode's three examples, one to a
line (`[/d /d/a]`, `[/a /a/b /c /c/b]`, `[/a /a/b /c /c/d]`); five
edges, one folder, two identical folders deleted whole, the statement's
`/b/w`, which keeps `/a` and `/b` but not `/a/x` and `/b/x`, identical
folders at different depths, and folders that become identical only
after the one deletion, which stay (`[/a] [] [/a /b /b/w] [/p] [/a /a/x
/b /b/x]`); the constraints' most, a random tree of 20000 folders named
from three letters, and two chains of 300 folders `x` under `/a` and
`/b`, all deleted (`the most: 20000 folders to 5183, checksum 949521515;
600 in chains to 0`); and 3000 random cases of 1 to 12 folders named
from two letters, the paths shuffled (`3000 random cases: checksum
479511791`). `delete_duplicate_folder.py` mirrors the ★ arm, and its
output is byte-identical; Python's literal reading, every pair of
folders compared by recursion over their subfolders, agrees with it on
every case. Every arm gives the same output under `karac __mir-run`,
`karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the ★, ids and paths arms check clean as first written.
The harness took one machine fix, `Vec[Vec[&str]]`, Rust's borrowed
string, to `Vec[Vec[Str]]` (E0001). The shared arm took one: its
`node.sig = s` is refused, as a `shared struct`'s field is fixed at
construction unless declared `mut` (E0269), and the fix declares `mut
sig`. Its `children` is declared `mut` too, though check did not ask for
it: check accepts `at.children.insert(..)`, a `mut ref self` call, on a
field not declared `mut`, and `n.count += 1` on one, where `n.count =
n.count + 1` is refused. Such a field takes no run-time borrow flag, as
it is never to be written, so a write through a second handle while the
field is iterated goes unchecked. That is B-2026-12-02-228, filed open.
The Rust solution takes 95 fixes by `karac fix`'s count, and its diff
is: the `use` line dropped and `struct Solution {}` added;
`BTreeMap<String, usize>`, `HashMap<String, i32>` and `Vec<..>` to
`SortedMap[String, i64]`, `Map[String, i32]` and `Vec[..]`;
`vec![Node::default()]` and `vec![String::new(); n]` to
`[Node.default()]` and `Vec.filled(n, String.new())`; `for path in
&paths` to `for path in ref paths`, and `Some(&i)` and `(name, &v)` to
`Some(i)` and `(name, v)`; the helpers' `usize`, `&Vec<..>`, `&mut
Vec<..>` and `&mut HashMap<..>` parameters to `i64`, `ref Vec[..]`, `mut
ref Vec[..]` and `mut ref Map[..]`, and `Self::serialize(0, &nodes, &mut
sigs, &mut count)` and its kin to `Solution.serialize(0, nodes, mut
sigs, mut count)`; `&sigs[v]` and `count[&sigs[v]]` to `sigs[v]` and
`count[sigs[v]]`; and `!` and `&&` to `not` and `and`. Every arm's
output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: two folders are identical when they hold the same non-empty
set of subfolder names and each subfolder is identical to its namesake,
compared pairwise by recursion; every folder identical to another is
marked, and every path with a marked folder along it deleted. It runs
2000 random cases drawn as the harness's random ones are, each answer
sorted. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the paths in reverse order |
| P3 | the names `a` and `b` traded everywhere, the answer traded the same way |
| P4 | everything put under one new folder, `top`, which stays, with the answer under it |
| P5 | two copies of everything, under `x` and under `y`, which are then identical, and leave nothing |
| P6 | the ★ arm's answer |

As first written, check gave the literal reading's `same(x.clone(),
y.clone(), kids)` two warnings, each a `.clone()` handed to a borrowing
parameter (W0300), and `karac fix` drops them, 2 fixes. All 60,000
checks pass on every arm: `2000 cases: checksum 50545720, 60000 checks
over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac
build` and `karac __mir-llvm-run`. Python, over the same cases, gives
the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash, each the
first edit tried.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the subfolders' names left out of a signature | P1 407, P6 1628 |
| M2 | ★: a folder deleted only when three share its signature | P1 494, P5 2000, P6 1976 |
| M3 | ids: the subfolders' names left out of an id's key | P1 407, P6 407 |
| M4 | ids: a folder deleted only when three share its id | P1 494, P5 2000, P6 494 |
| M5 | paths: each relative path's first name dropped | P1 407, P6 407 |
| M6 | paths: a deleted folder's descendants not skipped with it | P1 551, P5 2000, P6 551 |
| M7 | shared: the structure below each subfolder left out of a signature | P1 1441, P4 1341, P6 1441 |
| M8 | shared: the path never popped after a subfolder is gathered | P1 1554, P3 1554, P6 1554 |
| M9 | solution: every folder with subfolders deleted | P1 1711, P4 2000, P6 1711 |
| M10 | solution: the marking stopped below the top folders | P1 512, P4 241, P6 512 |

## Benchmarks

The bench draws ten random trees of 5000 folders named from three
letters once, as path lists, and makes 100 calls of the ★ arm, each on
the list the checksum so far picks, the number of folders left and of
their names folded into the checksum. Each language uses its own ordered
children and hash table: Rust a `BTreeMap` and a `HashMap`, Go maps with
the names sorted, C sorted arrays and an open-addressing table, every
buffer freed after each call. Every implementation prints `100 calls:
checksum 548290462`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra takes 0.57 s against Rust's 0.57 s (0.71 s with overflow checks
on), C's 0.30 s and Go's 0.88 s; Python takes 1.6 s.
