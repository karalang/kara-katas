# 3062. Winner of the Linked List Game

You are given the `head` of a linked list of **even** length containing
integers.

Each **odd-indexed** node contains an odd integer and each
**even-indexed** node contains an even integer.

We call each even-indexed node and its next node a **pair**, e.g., the
nodes with indices `0` and `1` are a pair, the nodes with indices `2`
and `3` are a pair, and so on.

For every **pair**, we compare the values of the nodes in the pair:

- If the odd-indexed node is higher, the `"Odd"` team gets a point.
- If the even-indexed node is higher, the `"Even"` team gets a point.

Return *the name of the team with the **higher** points, if the points
are equal, return* `"Tie"`.

```
head = [2, 1]                ->  "Even"
head = [2, 5, 4, 7, 20, 5]   ->  "Odd"
head = [4, 5, 2, 1]          ->  "Tie"
```

**Constraints:** the number of nodes is in `[2, 100]` and even; `1 <=
Node.val <= 100`; each odd-indexed node's value is odd and each
even-indexed node's value is even.

Each arm brings its own `ListNode` and builds the harness's list from
its values: four arms share a `shared struct ListNode` with `i64`
values, and the solution arm keeps LeetCode's own definition.

## Approaches

| file | mechanism |
|---|---|
| `game.kara` ★ | one walk two nodes at a time, each even-indexed node against the odd-indexed one after it, a point to the higher; the side with more points wins. O(n) |
| `game_values.kara` | the list read into a `Vec`, then `chunks(2)` of it, each pair's verdict counted with `filter` and `count`, the winner by a `match` on `cmp`. O(n) |
| `game_recursive.kara` | recursion: a list's score is its first pair's point, +1 to Even or -1 to Odd, plus the score of the rest; the sign names the winner. O(n) time and stack |
| `game_zip.kara` | the values' even-indexed ones by `step_by(2)` and odd-indexed by `skip(1).step_by(2)`, zipped into pairs, the points summed by `fold`, the name picked from an array. O(n) |
| `game_solution.kara` | a Rust solution as LeetCode's Rust users write it: LeetCode's `Option<Box<ListNode>>` with `i32` values, walked by reference with `let mut cur = &head;`, `a.next.as_ref().unwrap()` and `cur = &b.next;`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; 100
nodes, LeetCode's most, the Odd side higher in the first 26 pairs, and
the Even side higher in every pair; then the tally and a checksum over
20000 random lists of 2 to 100 nodes, even and odd values from 1 up to
10 or 100. `game.py` mirrors the ★ arm and its output is
byte-identical.

```
Even Odd Tie
Odd Even
20000 random lists: Even 12658, Odd 5786, Tie 1556, checksum 694523069
```

## Differential

`differential.kara` holds copies of the five arms, one shared
`ListNode` for the four that use it and the solution arm's own renamed
`BoxNode`, and the statement read literally: the nodes taken as pairs,
each pair's winning team named `"Even"` or `"Odd"` in a list of points,
the names counted, and the team named more often the winner. It draws
2000 random lists of 1 to 8 pairs, even and odd values from 1 up to 4
or 20, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the pairs in reverse order: the same answer |
| P3 | 10 added to every value: the same answer |
| P4 | each pair (a, b) traded for (b + 1, a + 1): the winner swapped, a tie kept |
| P5 | the pairs (2, 1) and (2, 3) added at the end: the same answer |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 lists, Even 1307, Odd 427, Tie 266:
checksum 17770023, 60000 checks over 5 arms: 0 failures` under every
lane in Verification, and a Python reading over the same lists gives
the same tally and checksum. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the point given to the lower node | P1 1734, P6 1734 |
| M2 | ★: a tie called for Even | P1 266, P4 266, P6 266 |
| M3 | values: the pairs counted the other way round | P1 1734, P6 1734 |
| M4 | values: the names of the two wins traded | P1 1734, P6 1734 |
| M5 | recursive: the empty list scored a point to Even | P1 515, P4 903, P6 515 |
| M6 | recursive: each Odd point counted twice | P1 620, P4 808, P5 505, P6 620 |
| M7 | zip: each even node against itself | P1 1573, P4 2000, P6 1573 |
| M8 | zip: the names of the two wins traded | P1 1734, P6 1734 |
| M9 | solution: a win needing a lead of more than 2 | P1 1006, P4 1295, P5 645, P6 1006 |
| M10 | solution: a tie called for Odd | P1 266, P4 266, P6 266 |

## Benchmarks

The bench builds 10000 lists of 100 nodes, LeetCode's most, with values
up to 100, all first, then answers each 150 times by the ★ arm in all
five languages, every answer folded into the checksum. The Kāra twin
hands `game_result` a clone of each head, a reference count's bump, and
the Rust twin walks its `Option<Box<ListNode>>` by reference, so no
list is rebuilt. Every implementation prints `10000 lists of 100 nodes,
150 rounds: checksum 227407999`.

BENCHTAB

## Verification

All five arms print the same output as `game.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: `while let
Some(first) = cur` with `first.next.unwrap()` on a shared node,
`chunks(2)` with the `.into_iter()` its `Vec` of chunks needs, a `match`
on `Ordering` arms, and a `fold` whose closure destructures both its
accumulator and its item, `|(e, o), (a, b)|`.

LeetCode's Rust template took 34 `karac fix` edits in one run, the
glue included: `Option<Box<ListNode>>` became `Option[ListNode]` and
`Box::new(ListNode::new(..))` became `ListNode.new(..)`; `struct
Solution {}` came for the `impl`; `let mut cur = &head` and `cur =
&b.next` became `ref head` and `ref b.next`; `let (mut even, mut odd)`
became `let mut (even, odd)`; `for &v in` lost its `&`, and the
`&Vec<i64>` parameter became `ref Vec[i64]`. The `#[derive(..)]`,
`#[inline]` and `a.next.as_ref().unwrap()` passed as written.
