# 2976. Minimum Cost to Convert String I

You are given two **0-indexed** strings `source` and `target`, both of
length `n` and consisting of **lowercase** English letters. You are
also given two **0-indexed** character arrays `original` and
`changed`, and an integer array `cost`, where `cost[i]` represents the
cost of changing the character `original[i]` to the character
`changed[i]`.

You start with the string `source`. In one operation, you can pick a
character `x` from the string and change it to the character `y` at a
cost of `z` **if** there exists **any** index `j` such that
`cost[j] == z`, `original[j] == x`, and `changed[j] == y`.

Return *the **minimum** cost to convert the string* `source` *to the
string* `target` *using **any** number of operations. If it is
impossible to convert* `source` *to* `target`, *return* `-1`.

**Note** that there may exist indices `i`, `j` such that
`original[j] == original[i]` and `changed[j] == changed[i]`.

```
source = "abcd", target = "acbe", original = ["a","b","c","c","e","d"],
changed = ["b","c","b","e","b","e"], cost = [2,5,5,1,2,20]       ->  28
source = "aaaa", target = "bbbb", original = ["a","c"],
changed = ["c","b"], cost = [1,2]                                 ->  12
source = "abcd", target = "abce", original = ["a"],
changed = ["e"], cost = [10000]                                   ->  -1
```

**Constraints:** `1 <= source.length == target.length <= 10^5`;
`source`, `target` consist of lowercase English letters;
`1 <= cost.length == original.length == changed.length <= 2000`;
`original[i]`, `changed[i]` are lowercase English letters;
`1 <= cost[i] <= 10^6`; `original[i] != changed[i]`.

The rules are edges of a graph on the 26 letters, so each place costs
the cheapest path from its source letter to its target letter.

## Approaches

| file | mechanism |
|---|---|
| `convert.kara` ★ | Floyd-Warshall on a 26 by 26 `Vec` of costs, then the cheapest change summed over the places, -1 at the first that has none. O(26^3 + rules + n) |
| `convert_dijkstra.kara` | Dijkstra from each letter the source uses, on a smallest-first `PriorityQueue` of (cost so far, letter) over an adjacency list, each letter's answers kept in a `Vec[Option[Vec[i64]]]` and reused. O(26 rules log rules + n) |
| `convert_bellman.kara` | Bellman-Ford from each of the 26 letters, every rule relaxed in turn until a pass changes nothing, at most 25 passes. O(26 * 25 * rules + n) |
| `convert_array.kara` | Floyd-Warshall on a fixed `[[i64; 26]; 26]` `Array`, the places first counted by the pair of letters they need, so each pair's cost is multiplied in once. O(26^3 + rules + n) |
| `convert_solution.kara` | a Rust solution as LeetCode's Rust users write it: Floyd-Warshall on `vec![vec![i64::MAX; 26]; 26]`, guarding each relaxation against `i64::MAX`, the letters read with `(c as u8 - b'a') as usize`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; words of
10^5 letters with 2000 rules, LeetCode's most, costing up to 10^6; then
the count that cannot be converted, the total cost and a checksum over
20000 random cases of 1 to 30 letters from the first 2, 5 or 26 with 0
to 20 rules costing up to 3, 100 or 10^6. A case with no rules, which
LeetCode leaves out, can only answer 0 or -1. `convert.py` mirrors the
★ arm and its output is byte-identical.

```
28 12 -1
4554890754
20000 random cases: 11597 impossible, cost 9139269614, checksum 913867608
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: each place's letter changed by every chain of rules
that never revisits a letter, tried by a depth-first search, the
cheapest chain kept, and -1 when some place has none. It draws 500
random cases of 1 to 8 letters from the first 2, 3 or 5 with 0 to 8
rules costing up to 3, 20 or 10^6, all before any arm answers. Three
arms run a 26 by 26 by 26 Floyd-Warshall on every call, whatever the
alphabet, and the differential makes 30 calls a case, so 2000 cases
took about 6 minutes under `karac __mir-run`; 500 take about 90
seconds.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every letter renamed, x to x + 7 around the alphabet: the same cost |
| P3 | every rule's cost doubled: the cost doubled, -1 still -1 |
| P4 | the rules listed in reverse, each repeated at 1 more: the same cost |
| P5 | -1 or at least the count of places that differ, and 0 when the source is its own target |
| P6 | each arm agrees with at least three of the other four |

The differential prints `500 cases, 296 impossible: checksum
953402947, 15000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same cases gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. The first M3 let a letter already settled at
distance 0, the source, be settled again. It survived, and it is
equivalent: the source's edges are relaxed a second time with the same
distances, which changes nothing. It was replaced by the M3 below.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the middle letter looped innermost | P1 2, P6 2 |
| M2 | ★: a repeated rule's last cost kept | P1 81, P4 162, P6 81 |
| M3 | dijkstra: every letter's changes taken from a's | P1 235, P2 239, P5 470, P6 235 |
| M4 | dijkstra: only the last rule's cost carried | P1 32, P6 32 |
| M5 | bellman: one pass over the rules | P1 23, P4 24, P6 23 |
| M6 | bellman: only the last rule's cost carried | P1 32, P4 9, P6 32 |
| M7 | array: no chain of rules ever taken | P1 32, P6 32 |
| M8 | array: each pair of letters paid once | P1 68, P5 12, P6 68 |
| M9 | solution: a letter not free to keep | P1 169, P5 500, P6 169 |
| M10 | solution: the dearest place alone paid | P1 102, P5 24, P6 102 |

## Benchmarks

The bench draws 100 cases of 10^5 letters with 2000 rules costing up
to 10^6, LeetCode's most, all first, then answers each 3 times by the ★
arm in all five languages, every cost folded into the checksum. Every
implementation prints `100 cases of 100000 letters and 2000 rules, 3
rounds: checksum 344944878`.

BENCHTAB

## Verification

All five arms print the same output as `convert.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

The interpreter is slow on these 20000 Floyd-Warshall runs of 26^3
steps each: the ★ arm takes 139 seconds under `karac __mir-run`, and
`convert_array.kara` 524 seconds, past the 300 the other katas' lanes
allow, with the same output. On a bare 26^3 loop the interpreter runs
a nested fixed `Array`, read as `dist[x][k]`, about 1.7 times slower
than the same loop on a `Vec[Vec[i64]]`; compiled, the two arms are
within half a second of each other.

## Writing it

Three of the four arms of my own and the differential checked clean as
written. The ★ arm read each place as `dist[(s[p] - b'a') as
i64][(t[p] - b'a') as i64]`; the check warned that a `u8` widens to
`i64` by itself (`lossless_cast`), and `karac fix` left `dist[s[p] -
b'a'][t[p] - b'a']`. A `char` takes `c as i64 - 'a' as i64` as written.

LeetCode's Rust template took 38 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]` and `vec![vec![i64::MAX; 26]; 26]` became
`Vec.filled(26, Vec.filled(26, i64.MAX))`; every `i64::MAX` took `.`;
`original[i] as u8` became `original[i] as u32 as u8`, a `char` going
to a byte through its code point; `&&` became `and`; `0i64` lost its
suffix; `source.bytes().zip(target.bytes())` became
`source.bytes().iter().zip(target.bytes().iter())`, as Kāra's `bytes()`
is a list; the `&String` and `&Vec<..>` parameters became `ref`, and
the `.clone()`s on the call went, since a bare parameter borrows;
`Solution::` took `.`, and `|&x|` lost its `&`.
