# 3441. Minimum Cost Good Caption

You are given a string `caption` consisting of
lowercase English letters. A caption is good if every
character in it appears in groups of at least 3
consecutive characters -- that is, every maximal run
of one letter has length at least 3. In one operation
you may change a character to the previous or next
letter in the alphabet. Return the good caption
reachable with the minimum number of operations; if
several are reachable with that many, return the
lexicographically smallest. If no good caption is
reachable, return the empty string.

```
caption = "cdcd" -> "cccc"
caption = "aca"  -> "aaa"
caption = "bc"   -> ""
```

In the first example `"cccc"` and `"dddd"` both cost
2 operations (each `d` or each `c` moves one step),
and `"cccc"` is lexicographically smaller. In the
second, `"aaa"` costs 2 (the `c` moves two steps)
and beats `"bbb"` at 3. In the third, two characters
can never form a group of 3, so the answer is `""`.

**Constraints:** `1 <= caption.length <= 5 * 10^4`;
`caption` consists of lowercase English letters. Each
arm is
`fn minimum_cost_good_caption(caption: String) ->
String` (the solution arm as
`Solution.minimum_cost_good_caption`; the brute arm as
`minimum_cost_good_caption_brute`). The empty string
(outside the constraints) answers `""` on all three
arms, as does every caption shorter than 3: no group
of 3 fits, so no good caption exists.

Changing a letter costs the alphabet distance, so the
problem is choosing an output letter at each position
with every run at least 3 long, minimizing the total
distance and then the string itself. Two facts shape
the arms. First, the only thing the future needs to
know about the past is the previous letter and how
long its run is, capped at 3 -- a run of 1 or 2 must
continue, a run of 3 may switch. Second, a good
caption is a partition into blocks of length at least
3, each block one letter, and a block's cost for a
letter is a sum of alphabet distances that prefix
counts answer in O(1). The lexicographic tie-break is
handled the same way in both DP arms: reconstruct
left to right, always taking the smallest letter that
can still achieve the optimal remaining cost. The
brute arm uses neither fact beyond the run rule
itself: it enumerates candidate captions character by
character over the whole alphabet.

## Approaches

| file | mechanism |
|---|---|
| `minimum_cost_good_caption.kara` ★ | suffix DP over (position, last letter, run capped at 3): three rows of 26 per position (run 1 / 2 / at least 3), filled backwards. Run 1 and 2 must continue with the same letter; run 3 may continue or switch, and the switch needs only the smallest and second smallest "start a block with `c` here" values over the 26 letters, so each position is O(26), not O(26^2). Greedy reconstruction takes the smallest letter meeting the remaining budget at each position. `O(n * 26)` time, `O(n * 26)` space |
| `minimum_cost_good_caption_solution.kara` | the Solution template's arm: segment DP partitioning into blocks of length at least 3. `best[pos]` is the minimum over block ends `e >= pos + 3` and block letters `c` of `block_cost(pos, e, c) + best[e]`, with block costs O(1) from cumulative prefix counts and sums over the alphabet (letters below `c` and above `c` counted separately). Reconstruction is greedy per character against the same table: forced while a block still owes copies, otherwise the smallest letter whose cheapest completion meets the budget. `O(n^2 * 26)` time, `O(n * 26)` space |
| `minimum_cost_good_caption_brute.kara` | literal enumeration: recursion over positions trying every letter `a`..`z` that keeps the run rule satisfiable, keeping the cheapest caption and the lexicographically smallest among those. Branches are pruned when their cost exceeds the incumbent's, or equals it with a lexicographically greater prefix; the incumbent is seeded with literal candidates (every whole-caption single letter, and the caption itself when already good). Exponential in `n` in general |
| `differential.kara` | the three arms against a literal block-enumeration oracle (below), ten more properties, and fixed example / edge cases |

Idiomatic probing notes. One diagnostic surfaced, in
all three arms: the natural
`caption.bytes().iter().map(|b| b - 97).collect()`
into a `Vec[i64]` is rejected with
`error[E0200]: trait bound 'C: FromIterator[u8]' is
not satisfied; 'Vec[i64]' implements
'FromIterator[i64]', not 'FromIterator[u8]'; 'collect'
does not convert its items: widen each in the 'map',
'(b - 97) as i64'` -- the byte iterator yields `u8`
and `collect` does not widen, so the arms use the
spelling the diagnostic itself offers,
`map(|b| (b - 97) as i64)`. Everything else worked as
written: the backwards DP walk `for pos in
(0..n).rev()`, `(c - av).abs()`, `.min()` / `.max()`
on `i64`, the brute arm's recursion carrying
`cur: mut ref Vec[i64]` / `best: mut ref Vec[i64]` /
`best_cost: mut ref i64` with `cur.push(c)` /
`cur.pop()` and passing those parameters on as
`mut cur`, and the differential's fixed-case
destructuring of a `Vec[(String, String)]`, string
slicing `s[0..n.min(2)].to_string()`, and `s + s`.
`karac fmt` is applied to all five `.kara` files.

All three arms print the same 3 lines: the examples
above plus `""`, `"a"`, `"ab"` (all too short),
`"aaa"`, `"abc"` (`"bbb"` at cost 2), `"zyx"`,
`"aaabbb"` (already good), `"abca"` (`"aaaa"` and
`"bbbb"` both cost 3), `"aabbaa"`, `"abcd"` and
`"dcba"` (`"bbbb"` and `"cccc"` both cost 4), `"aaab"`,
`"abbb"`, `"aabbcc"` (`"aaaccc"` at cost 3 beats
`"bbbbbb"` at 4) and `"zzz"`, with the empty answer
shown as `[]` and cases joined by ` | `; a big case
of `"aaabbbcccddd"` repeated 25 times (length 300,
already good, so its own answer at cost 0 -- chosen
so all three arms run the same harness: the brute
arm's seeded cost-0 incumbent prunes every deviation,
and the segment arm's O(n^2) table stays small), with
the answer folded into a checksum rather than printed
at length 300; and 2000 random cases from the LCG
(1..12 letters over the first 2..5 letters of the
alphabet, small enough that equal-cost captions and
the lexicographic tie-break occur often). The checksum
folds each answer in character by character (letter
value 1..26, a single 0 for the empty answer):
`check = (check * 131 + value) % 1000000007`.

```
cccc | aaa | [] | [] | [] | [] | aaa | bbb | yyy | aaabbb | aaaa | aaaaaa | bbbb | bbbb | aaaa | bbbb | aaaccc | zzz
big case: length 300, answer checksum 462086626
2000 random cases: checksum 760204971
```

`minimum_cost_good_caption.py` mirrors the ★ arm
(suffix DP plus greedy reconstruction) and its output
is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: it enumerates every way of
cutting the caption into blocks of length at least 3
and every letter for each block, with no pruning and
no incumbent seeding, keeping the cheapest caption
and the lexicographically smallest among those. Block
letters are enumerated only between the caption's
smallest and largest letters -- a block letter below
every letter in its block can be shifted up one,
strictly reducing the cost, and likewise above, so no
minimum-cost caption uses a letter outside that
range. No arm enumerates blocks this way: the star is
a suffix DP over run states, the solution is a
segment DP over block boundaries (it computes the
same optimum by dynamic programming, never enumerating
partitions), and the brute enumerates characters over
the full alphabet with incumbent pruning. 1500 random
cases from the LCG (1..12 letters over the first 2..5
letters, the same generation as the harness), plus
the fixed example and edge cases on all three arms
and the oracle before the loop.

| | property |
|---|---|
| P1 | the three arms equal the block-enumeration oracle |
| P2 | shape: empty exactly when `n < 3`, otherwise the same length and good |
| P3 | the star answer costs the oracle's cost |
| P4 | reversing the caption preserves the minimum cost, and the reversed answer is good |
| P5 | shifting every letter up by 3 shifts the answer up by 3 |
| P6 | a constant caption answers itself, or `""` when too short |
| P7 | the answer is a fixed point (it is good, so it answers itself) |
| P8 | no answer costs more than the cheapest whole-caption single letter |
| P9 | the arms agree |
| P10 | fewer than three letters answer `""` |
| P11 | doubling the caption at most doubles the cost (the answer repeated is good) |

All 22,572 checks pass: `1500 cases: checksum
542804080, 22572 checks over 3 arms: 0 failures`. The
checksum folds in each oracle answer, as in the
harness.

## Benchmarks

The bench runs the ★ arm on 60 captions from the LCG,
each 3000..5000 letters over the full alphabet,
folding each answer into the checksum character by
character. Every implementation prints
`60 queries: checksum 923706065`; that sink was
verified identical across the Kara, Rust, C and
Python mirrors. Generation is inside the timed region
for every implementation; at about 240,000 LCG steps
against roughly 19 million DP state updates it is a
small share of the compiled times.

BENCHTAB

The Go mirror is written but untested -- no Go
toolchain on this machine.

Measured by hand under the build lock (load average
about 1.6 at the start, with sibling katas running,
so the medians are soft), one warmup run then medians
of 5 runs (Python median of 3): Kara 78 ms, Rust
60 ms, C 55 ms, Python 7.17 s. The Go mirror is
written but untested -- no Go toolchain on this
machine.
