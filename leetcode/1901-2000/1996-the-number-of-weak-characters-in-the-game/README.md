# 1996. The Number of Weak Characters in the Game

You are playing a game that contains multiple characters, and each of
the characters has two main properties: attack and defense. You are
given a 2D integer array `properties` where `properties[i] = [attack_i,
defense_i]` represents the properties of the `i`th character in the
game. A character is said to be weak if any other character has both
attack and defense levels strictly greater than this character's attack
and defense levels. More formally, a character `i` is said to be weak if
there exists another character `j` where `attack_j > attack_i` and
`defense_j > defense_i`. Return the number of weak characters.

```
properties = [[5,5],[6,3],[3,6]]   ->  0
properties = [[2,2],[3,3]]         ->  1
properties = [[1,5],[10,4],[4,3]]  ->  1
```

**Constraints:** `2 <= properties.length <= 10^5`; `properties[i].length
== 2`; `1 <= attack_i, defense_i <= 10^5`.

The arms are `fn number_of_weak_characters(properties: Vec[Vec[i64]]) ->
i64`.

## Approaches

| file | mechanism |
|---|---|
| `number_of_weak_characters.kara` ★ | a copy of the characters sorted by `sort_by` on attack from the most down and the defenses of one attack from the least up, so that a character of the same attack never counts against another; a character is weak when the most defense seen before it is more than its own. O(n log n) |
| `number_of_weak_characters_buckets.kara` | the most defense of each attack in a `Vec` indexed by attack, then the most defense of every attack above each, by a walk down from the top; a character is weak when the attacks above its own hold more defense. O(n + V), `V` the most attack |
| `number_of_weak_characters_sorted.kara` | the defenses of each attack gathered in a `SortedMap` through `entry` and `or_insert`, the attacks walked from the top by `iter().rev()`, each attack's characters asked against the most defense of the attacks above it. O(n log n) |
| `number_of_weak_characters_stack.kara` | the characters sorted by attack from the least up and the defenses of one attack from the most down; a stack of the defenses not yet beaten, from which each character pops, as weak, every one below its own defense. O(n log n) |
| `number_of_weak_characters_solution.kara` | a Rust solution as LeetCode's Rust users write it (`sort_unstable_by` with `cmp` and `then`, the most defense raised only by a character not weak), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`0 1 1`);
five edges, two characters of the same attack, which never make each
other weak, two of the same defense, one character twice, a chain where
each is weaker than the next, and a strong character over three others
beside one of its own attack (`0 0 0 3 3`); the constraints' most, 10^5
characters, a chain, every one the same, and random ones from 1 to
32768, the most the generator draws (`the most: 99999 0 99986`); and
3000 random cases of 2 to 10 characters from 1 to 6, so that ties come
(`3000 random cases: 8373 weak, checksum 924778316`).
`number_of_weak_characters.py` mirrors the ★ arm, and its output is
byte-identical; Python's literal reading, each character asked against
every other, agrees with it on 1500 random cases. Every arm gives the
same output under `karac __mir-run`, `karac run`, `karac build` and
`karac __mir-llvm-run`.

The Mend loop: the four arms and the harness check clean as first
written. The Rust solution takes 18 fixes by `karac fix`'s count, and
its diff is: `struct Solution;` to `struct Solution {}`; `mut
properties: Vec<Vec<i32>>`, which the body sorts, to `properties: own
Vec[Vec[i32]]` with `let mut properties = properties;` first;
`sort_unstable_by` to `sort_by`, and `cmp(&a[0])` and `cmp(&b[1])` to
`cmp(a[0])` and `cmp(b[1])`; and in the adapter, `Vec<Vec<i64>>` and
`Vec<Vec<i32>>` to `Vec[Vec[i64]]` and `Vec[Vec[i32]]`, `|&x|` to `|x|`,
`Solution::` to `Solution.`, and the `as i64` on the `i32` it returns
dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read
literally: a character is weak when some other has more attack and more
defense. It runs 2000 random cases of 2 to 10 characters, attack and
defense from 2 to 7, so that a character of 1 and 1 is below all and one
of 8 and 8 above all. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the characters in another order give the same count |
| P3 | each character's attack and defense swapped give the same count |
| P4 | a character above all the others makes every other weak |
| P5 | a character below all the others is one more weak |
| P6 | the ★ arm's count |

As first written, it checks clean, with nothing for `karac fix` to do.
All 60,000 checks pass on every arm: `2000 cases: checksum 418648730,
60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac
run`, `karac build` and `karac __mir-llvm-run`. Python, over the same
cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac
__mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed,
and fails the same way under both backends and not by a crash; none of
the ten first written survived, so none was set aside.

| | edit | failures by property |
|---|---|---|
| M1 | ★: a character counted weak when another has only as much defense | P1 1194, P3 1079, P6 4776 |
| M2 | ★: the defenses of one attack sorted from the most down, so a character of the same attack counts against another | P1 977, P3 1100, P6 3908 |
| M3 | buckets: each attack's own most defense lost in the walk down | P1 1709, P4 2000, P5 2000, P6 1709 |
| M4 | buckets: a character asked against its own attack too | P1 977, P3 1100, P6 977 |
| M5 | sorted: each attack asked only against the attack just above it | P1 700, P3 752, P4 1770, P6 700 |
| M6 | sorted: the attacks walked from the bottom up | P1 1573, P3 1155, P4 2000, P5 2000, P6 1573 |
| M7 | stack: a defense popped by one as great as its own | P1 1194, P3 1079, P6 1194 |
| M8 | stack: the defenses of one attack sorted from the least up | P1 977, P3 1100, P6 977 |
| M9 | solution: the most defense set to the attack | P1 1330, P3 1589, P6 1330 |
| M10 | solution: the defenses of one attack sorted from the most down | P1 977, P3 1100, P6 977 |

## Benchmarks

The bench draws ten lists of 100000 characters, attack and defense from
1 to 32768, the most the generator draws, once, and makes 40 calls of
the ★ arm, each on the list the checksum so far picks, each count folded
into the checksum. Every call copies and sorts the characters: Kāra's
`sort_by` over a `Vec[Vec[i64]]`, Rust's `sort_by` over a
`Vec<Vec<i64>>`, C's `qsort` over an array of two-field structs, Go's
`slices.SortFunc` over slices and Python's `sorted` with a key. Every
implementation prints `40 calls: checksum 184655510`.

BENCHTAB

Measured by hand, best of three on a machine shared with a test run,
Kāra is ahead of Rust here at 0.61 s against Rust's 0.67 s (0.64 s with
overflow checks on), C's 0.89 s and Go's 1.1 s; Python takes 5.6 s.
