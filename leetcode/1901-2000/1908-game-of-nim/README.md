# 1908. Game of Nim

There are piles of stones. Two players alternate removing any
positive number of stones from exactly one pile; the player who
makes the last move wins. Return `true` if the first player wins,
assuming both play optimally.

```
piles = [1]       ->  true
piles = [1,1]     ->  false
piles = [1,2,3]   ->  false
```

**Constraints:** `piles.length >= 1`, `piles[i] >= 1`. The harness
big line uses 100000 piles of 1 to 100000 stones; the brute arm's
game tree keeps its random cases to 1 to 4 piles of 1 to 5 stones.

Each arm is `fn game_of_nim(piles: Vec[i64]) -> bool` (the solution
arm as `Solution.game_of_nim`, taking `own Vec[i64]`; the brute arm
as `game_of_nim_brute`). The xor of all pile sizes decides the
game: from a nonzero xor some move reaches xor zero, and from xor
zero every move leaves a nonzero xor, so nonzero is exactly the
first-player win.

## Approaches

| file | mechanism |
|---|---|
| `game_of_nim.kara` ★ | xor of the piles by iterator `fold` with `^`, nonzero wins. O(n) |
| `game_of_nim_solution.kara` | the Solution template's arm: xor by iterator `reduce` (no seed), nonzero wins. O(n) |
| `game_of_nim_brute.kara` | play the game out by recursion -- a position wins when some move leaves a losing one -- memoised in a `Map` keyed on the sorted pile sizes. Exponential without the memo |
| `differential.kara` | the three arms against the xor oracle, the brute arm playing small piles out literally, five more properties |

The star and solution arms print the same 3 lines: LeetCode's
three examples, a single pile of 2, an equal pair, `[1,2]`, and
three equal piles (`true false false true false true true`);
100000 piles of 1 to 100000 stones (`100000 piles: true`); and
2000 random cases of 1 to 12 piles of 1 to 100 stones (`2000
random cases: 1990 first-player wins, checksum 718387801`).
`game_of_nim.py` mirrors the ★ arm, and its output is
byte-identical. The brute arm prints the same first line, then
2000 small random cases of 1 to 4 piles of 1 to 5 stones (`2000
small random cases: 1768 first-player wins, checksum 37800789`),
since its game tree cannot take the big line or the wider random
cases.

## Differential

`differential.kara` holds copies of the three arms and the xor
oracle summed by hand. 1500 random cases of 1 to 12 piles of 1 to
100 stones, each with a small case of 1 to 4 piles of 1 to 5
stones for the brute arm and an extra pile size drawn for P4 and
P6. Every case is drawn before any arm answers.

| | property |
|---|---|
| P1 | the star and solution arms equal the xor oracle |
| P2 | the brute arm, playing the small case out literally, equals the oracle |
| P3 | reversing the pile order changes nothing |
| P4 | appending an equal pair of piles changes nothing |
| P5 | a move to xor zero exists iff the xor is nonzero, and from xor zero every move leaves it nonzero |
| P6 | one pile always wins and an equal pair always loses |
| P7 | the arms agree, brute included on the small case |

All 15,000 checks pass: `1500 cases: checksum 67989472, 15000
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 rounds of 100000 piles of 1 to
100000 stones from the LCG, xor-folding each round. Every
implementation prints `200 rounds of 100000 piles: checksum
379725857`. The Python version folds with `reduce` and
`operator.xor`.

BENCHTAB

Measured by hand under the build lock (1-minute load average about 5.3
at the start and 3.7 at the end, with sibling katas benching on the same
VM, so the medians are soft), one warmup run then medians of 5 whole-
process runs: Kara 186 ms, Rust 108 ms (110 ms with overflow checks on),
C 69 ms, and Python 12.98 s (median of 3). The sink above was verified
identical across the Kara, Rust, C and Python mirrors. The Go mirror is
written but untested -- no Go toolchain on this machine.
