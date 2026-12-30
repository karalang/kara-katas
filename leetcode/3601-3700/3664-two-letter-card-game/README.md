# 3664. Two-Letter Card Game

Given a deck of cards, each a string of two
lowercase letters, and a letter `x`, play
turns: on each turn pick two compatible cards
that both contain `x`, remove both, and score
one point. Two cards are compatible if they
differ in exactly one position. Return the
maximum score achievable.

```
cards = ["aa", "ab", "ba", "ac"], x = 'a' -> 2
cards = ["aa", "ab", "ba"], x = 'a' -> 1
cards = ["aa", "ab", "ba", "ac"], x = 'b' -> 0
```

In the first example, `"ab"` pairs with `"ac"`
and `"aa"` pairs with `"ba"`, for 2 points. In
the second, `"aa"` can pair with either other
card but the remaining card is then stranded,
so the score is 1. In the third, only `"ab"`
and `"ba"` contain `'b'`, and they differ in
both positions, so no turn is possible.

**Constraints:** `2 <= cards.length <= 10^5`;
each card has length 2 over lowercase letters
`'a'`..`'j'`; `x` is a lowercase letter
`'a'`..`'j'`. Each arm is `fn score(cards: ref
Vec[String], x: char) -> i64` (the solution
arm as `Solution.score`; the brute arm as
`score_brute`). The arms also answer decks
below the constraint floor: an empty or one-
card deck, a deck with no card containing `x`,
and a deck of only `xx` cards all score 0.

A card containing `x` is of one of three
kinds: left (`x` first only), right (`x`
second only), or both (the card `xx`). Two
left cards differ in the second position, so
they are compatible exactly when their second
letters differ; likewise two right cards. A
left and a right card differ in both positions
and are never compatible. The `xx` cards are
wildcards, compatible with every left and
right card but not with each other. So the
deck splits into two independent groups plus
the wildcards to allocate between them. Within
a group, pairing is the classic problem of
pairing cards of different types: with `k`
wildcards allocated as one more type, the best
is `min(total / 2, total - max_count)`, since
no pairing beats either bound and spending the
dominant type against everything else first
achieves the smaller one. The only real choice
is the wildcard split.

## Approaches

The star arm counts the three kinds in one
pass into two ten-slot tables and a wildcard
count, evaluates each group with the
`min(total / 2, total - max_count)` formula,
and tries every split of the `xx` cards
between the groups. The Solution arm tallies
whole card strings in a `Map`, reads the left,
right and wildcard counts back out type by
type, and for every wildcard allocation plays
each group's pairing out greedily with a
priority queue -- repeatedly pairing the two
largest remaining type counts -- never using
the closed form. The brute arm is the
statement literally: a maximum-matching search
that takes the first unused card and branches
on leaving it unused or pairing it with each
compatible relevant partner, testing
compatibility position by position from the
strings. It assumes nothing about the
left/right/wildcard split, which is what lets
it validate the other arms' modelling. The
differential checks all three against an
independent oracle that filters to relevant
cards and fills a dynamic-programming table
over their subsets.

| file | mechanism |
|---|---|
| `score.kara` ★ | one counting pass into left/right `Vec.filled(10, 0)` tables plus an `xx` count; group score `min(total / 2, total - max_count)` with the allocated wildcards as an extra type; every wildcard split tried; `O(n + both)` time, `O(1)` space |
| `score_solution.kara` | the Solution template's arm: tally card strings in a `Map[String, i64]`, read counts back by constructed type strings, then for every wildcard allocation simulate each group's greedy pairing with a min-first `PriorityQueue[i64]` of negated counts, pairing the two largest types each step; `O(both * n log n)` worst-case time, `O(n)` space |
| `score_brute.kara` | literal definition: recursive maximum-matching search over a `used` table, first unused card left unused or paired with each compatible card containing `x`, compatibility tested from the strings; exponential time, `O(n)` space |
| `differential.kara` | the three arms against an independent oracle (filter to cards containing `x`, then a DP table over subsets of them -- no grouping, no formula, no queue, no used-table recursion), twenty-three properties in all, plus the structured harness cases, degenerate decks, and the 200 big-case decks (arms against each other there) |

Idiomatic probing notes. Reading a card with
`card.char_at(0).unwrap()` / `char_at(1)`,
indexing count tables with the i64 letter
offset `b as i64 - 97`, `Vec.filled(10, 0)`
tables, a `Vec[(Vec[String], char)]` case
list, building cards with `String.new()` and
`push((b'a' + a as u8) as char)`, and
returning a `(Vec[String], char)` tuple from
the deck generator in the star arm; tallying
with `*counts.entry(card.clone()).or_insert(0)
+= 1`, reading back with `counts.get(s) ?? 0`,
and `PriorityQueue[i64]` with
`PriorityQueue.new()` (min-first) holding
negated counts, `heap.pop().unwrap()` and
`heap.len()` in the Solution arm; and
recursion over a `mut ref Vec[bool]` used
table, marking and unmarking around each call,
in the brute arm were all probed with `karac
check` and runs and work as written. One
natural Rust-style form was also probed and is
rejected with a guiding diagnostic: `card[0]`
(the diagnostic names `char_at(i)` and
`bytes()[i]`). A guided rejection, not a gap
(classification: none).

All three arms print the same 3 lines. The
first line is the three examples (2, 1, 0)
plus extras, in order: `"ab"` against `"ba"`
for `x = 'a'`, incompatible; two `"aa"`,
identical; one compatible left pair and one
compatible right pair; both pairs together;
three of one left type against one of another,
and five cards dominated by one type; one and
two `"aa"` wildcards joining two left cards;
the second example's deck at `x = 'b'`; no
card containing `x`; `"aj"` and `"ja"`
repeated, cross-group only; four distinct left
types and four distinct right types; three
wildcards with one left and one right card;
all nine distinct left types and all nine
distinct right types, four pairs each with one
card over; two of each side plus a wildcard;
the same shape at `x = 'j'`; two left, two
right and two wildcards; three of one left
type against three of one right type, no
compatible pair; and a mixed deck read at `x =
'a'` and at `x = 'b'`: `2 1 0 0 0 1 1 2 1 2 1
2 0 0 0 2 2 2 4 4 1 1 3 0 1 1`; a big case
folding 200 decks of 12 cards from the LCG
(seed `3664`, `x` and every letter uniform
over `'a'`..`'c'`, so relevant cards and
wildcards are common) (`big case: checksum
353796363`); and 1000 random cases from the
LCG (seed `3664`: deck size uniform in
`2..10`, `x` and every letter uniform over
`'a'`..`'c'`, with 350 answers of 0 and 650
nonzero) (`1000 random cases: checksum
353899526`). Every checksum folds an answer as
`check = (check * 131 + answer) % 1000000007`.
`score.py` mirrors the ★ arm and its output is
byte-identical.

## Differential

`differential.kara` holds copies of the three
arms and an independent oracle. The oracle
shares no mechanism with any arm: it filters
the deck to the cards containing `x`, then
fills a table over subsets of those cards,
`dp[mask]` being the best score using exactly
the cards in `mask`, built from smaller masks
by removing the lowest card alone or paired
with a compatible partner -- no
left/right/wildcard grouping or group formula
as in the star arm, no `Map` tally or
priority-queue simulation as in the Solution
arm, and no recursive search over a used table
as in the brute arm. Cases are 1000 random
cases from the LCG (seed `3664`, the same
generation as the harness), the structured
harness cases, degenerate decks below the
constraint floor (empty, one card, no relevant
card, only wildcards, only identical cards),
and the 200 big-case decks, where the arms are
checked against each other and the harness
checksum rather than the oracle (its table
would be `2^12` per deck). The checksum folds
in each oracle answer as in the harness.

| | property |
|---|---|
| P1 | the star arm's answer agrees with the oracle |
| P2 | the Solution arm's answer agrees with the oracle |
| P3 | the brute arm's answer agrees with the oracle |
| P4 | the arms agree with each other |
| P5 | the examples, `2`, `1` and `0` |
| P6 | the answer is between 0 and half the deck |
| P7 | the answer is at most half the relevant cards |
| P8 | reversing the deck changes nothing |
| P9 | swapping the two letters of every card changes nothing |
| P10 | adding a card without `x` changes nothing |
| P11 | adding two `xx` wildcards never lowers the answer and raises it by at most two |
| P12 | adding a fresh compatible left pair raises the answer by one or two |
| P13 | duplicating the deck at least doubles the answer, and never beats one pair per relevant card of the original |
| P14 | removing the `xx` wildcards lowers the answer by at most the number removed |
| P15 | a deck of only `xx` wildcards scores 0 |
| P16 | identical relevant cards never pair |
| P17 | equal numbers of two distinct left types pair up completely |
| P18 | the star arm is deterministic |
| P19 | each generated case is in the valid domain |
| P20 | the structured harness cases, all arms against the oracle |
| P21 | degenerate decks below the constraint floor, all arms against the oracle |
| P22 | the 200 big-case decks, arms against each other, folding to the harness big checksum |
| P23 | the checksum folded from the oracle's answers is the checksum folded from the star arm's, at the harness random checksum, and zero and nonzero answers both actually occur among the random cases (350 and 650) |

All 18,510 checks pass: `1000 cases: checksum
353899526, 18510 checks over 3 arms: 0
failures`. The checksum folds in each oracle
answer as in the harness.

## Benchmarks

The bench runs the ★ arm on 2000 decks of 100
cards generated in the loop. The LCG seeded
`3664` (`state = (state * 1103515245 + 12345)
% 2147483648`) continues across decks; each
deck draws `x` uniform over `'a'`..`'j'`, then
100 cards with both letters uniform over
`'a'`..`'j'`, so about a fifth of the cards
are relevant and the counting pass, the two
ten-slot tables and the wildcard-split loop
all do real work on every deck. Generation is
inside the timed region for every
implementation. The sink folds every answer as
`check = (check * 131 + answer) % 1000000007`.
Every implementation prints `2000 cases:
checksum 870492640`; that sink was verified on
the Kara bench source (`karac check` and
`karac __mir-run`), the Rust mirror (`rustc
-O`), the C mirror (`clang -O3`) and the
Python mirror. The C mirror holds each deck in
a fixed `char` array on the stack instead of
allocating strings, and counts straight from
the two bytes; the counting itself is the
same. The Kara bench binary is built and
measured by the coordinator (`bench.sh`,
generated by `scripts/new-bench.sh`, builds
with `karac build --release`); the Go mirror
is untested, no Go toolchain.

BENCHTAB


Measured whole-process medians 2026-12-29 (warmup + median of 5, Python median of 3; KARAC_AUTO_PAR=0; VM load ~6.6, relative only; sinks identical kara/rust/rust-overflow/c/python):

| implementation | median |
|---|---|
| Kara (`karac build --release`, seq) | 20 ms |
| Rust (`rustc -O`) | 15 ms |
| Rust (`rustc -O`, overflow-checks) | 18 ms |
| C (`clang -O3`) | 4 ms |
| Go (seq) | untested (no Go toolchain) |
| Python 3 | 0.21 s |
