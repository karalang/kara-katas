# 3037. Find Pattern in Infinite Stream II

You are given a binary array `pattern` and an object `stream` of class
`InfiniteStream` representing a **0-indexed** infinite stream of bits.

The class `InfiniteStream` contains the following function:

- `int next()`: Reads a **single** bit (which is either `0` or `1`)
  from the stream and returns it.

Return *the **first starting** index where the pattern matches the bits
read from the stream*. For example, if the pattern is `[1, 0]`, the
first match is the highlighted part in the stream `[0, **1, 0**, 1,
...]`.

```
stream = [1, 1, 1, 0, 1, 1, 1, ...],           pattern = [0, 1]        ->  3
stream = [0, 0, 0, 0, ...],                    pattern = [0]           ->  0
stream = [1, 0, 1, 1, 0, 1, 1, 0, 1, ...],     pattern = [1, 1, 0, 1]  ->  2
```

**Constraints:** `1 <= pattern.length <= 10^4`; `pattern` consists only
of `0` and `1`; `stream` consists only of `0` and `1`; the input is
generated such that the pattern's start index exists in the first `10^5`
bits of the stream.

The harness's `InfiniteStream` repeats the bits it is given without
end, as LeetCode's examples do, and every arm reads it only through
`next`.

## Approaches

| file | mechanism |
|---|---|
| `stream.kara` ★ | KMP on the bits as they come: the pattern's failure table built first, then each bit read moves the match length along the table, and the first time it reaches the pattern's length the start is the bits read less that length. Each bit read once. O(n + m) |
| `stream_automaton.kara` | the KMP automaton: from the failure links, a table of where each match length goes on a 0 and on a 1, a `Vec[Array[i64, 2]]` built once in O(m); each bit read is then one lookup, with no falling back while reading. O(n + m) |
| `stream_hash.kara` | a rolling hash: the last m bits read as a number in base 2 modulo a large prime, the oldest bit's weight taken off as it leaves a `VecDeque`; a hash equal to the pattern's is checked bit by bit against the bits kept, so a collision cannot answer. O(n + m) expected |
| `stream_bitap.kara` | Shift-And over 64-bit words: bit j of the state is set while the last j + 1 bits read equal the pattern's first j + 1; each bit read shifts the state up a place across its `u64` words, carrying between them, sets bit 0, and keeps only the places where the pattern holds that bit. O(n m / 64) |
| `stream_solution.kara` | a Rust solution as LeetCode's Rust users write it: the stream arrives as `Option<Box<InfiniteStream>>`, the pattern's longest-prefix-suffix table built with the textbook `while i < m` loop, then KMP over `s.next()`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a
10000-bit pattern, LeetCode's longest, all ones but its last, in a
stream of runs of 9998 ones that first shows it at 89991, within the
10^5 bits LeetCode promises; then the indices' sum and a checksum over
20000 random streams of 1 to 300 bits repeating, each with a pattern of
1 to 12, 70 or 200 bits cut from it, so the bitap state spans one to
four words. `stream.py` mirrors the ★ arm and its output is
byte-identical.

```
3 0 2
89991
20000 random streams: index sum 1163490, checksum 309400756
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: enough of the stream read into a `Vec` to hold the
pattern's first appearance, and every starting index tried in turn,
the pattern compared bit by bit, the first that matches kept. It draws
2000 random streams of 1 to 8 or 70 bits repeating and a pattern of 1
to 6 or 140 bits cut from each, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the stream started at the answer: 0 |
| P3 | every bit flipped, in the stream and the pattern: the same index |
| P4 | the stream's bits given twice over, the same stream: the same index |
| P5 | 0 <= the index < the stream's period |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 streams, index sum 13438: checksum
742896505, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same streams gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. Every arm reads until it finds the pattern,
so, as in 3023, the edits were chosen to end: each stops the walk no
later than the true match, or changes only the index it answers, and
none can leave an arm reading a repeating stream forever.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the stream's first bit read and dropped before the walk | P1 1668, P6 1668 |
| M2 | ★: a match one bit short accepted | P1 1901, P2 577, P5 577, P6 1901 |
| M3 | automaton: the walk stopped one state short | P1 2000, P2 742, P5 742, P6 2000 |
| M4 | automaton: the index one place late | P1 2000, P2 2000, P5 323, P6 2000 |
| M5 | hash: the index one place early | P1 2000, P2 611, P5 611, P6 2000 |
| M6 | hash: a window full at the first m bits not looked at | P1 611, P2 2000, P5 331, P6 611 |
| M7 | bitap: a match of the first m - 1 bits accepted | P1 1822, P2 574, P5 574, P6 1822 |
| M8 | bitap: the pattern's first bit matching either bit | P1 265, P6 265 |
| M9 | solution: a match one bit short accepted | P1 1901, P2 577, P5 577, P6 1901 |
| M10 | solution: the index one place late | P1 2000, P2 2000, P5 323, P6 2000 |

## Benchmarks

The bench draws 200 streams of 20000 to 39999 bits, mostly ones, and a
pattern of 1000 to 10000 bits cut from each, LeetCode's longest at the
top, all first, then finds each 15 times by the ★ arm in all five
languages, the stream rewound before each search and every index
folded into the checksum. Every implementation prints `200 streams of
20000 to 39999 bits, 15 rounds: checksum 701252069`.

BENCHTAB

## Verification

All five arms print the same output as `stream.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★, hash and bitap arms checked clean as written: the harness's
`InfiniteStream`, as in 3023, `fold` for the pattern's hash, and the
bitap state's `u64` words shifted with `<<` and `>> 63`, where a bit
shifted out of the top is dropped as Rust drops it. The automaton arm
declared its table as Rust's `Vec<[i64; 2]>`, written `Vec[[i64; 2]]`;
the check refused the array type (E0001) and `karac fix` rewrote it to
`Vec[Array[i64, 2]]`. Copying a row with `go[state] = go[back]` and
writing one cell with `go[state][pattern[state]] = state + 1` passed as
written.

LeetCode's Rust template took 22 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `mut
stream: Option<Box<InfiniteStream>>` became `stream: own
Option[InfiniteStream]` with a `let mut stream = stream`, and
`Some(Box::new(copy))` became `Some(copy)`; `Vec<..>` became `Vec[..]`;
`vec![0; m]` became `Vec.filled(m, 0)`; `&&` became `and`; the `&mut`
and `&` parameters became `mut ref` and `ref`; `Solution::` took `.`,
the `|&b|` lost its `&`, and the final `as i64` went.
`stream.as_mut().unwrap()`, the `while i < m` table loop and
`b != pattern[j]` between an `i64` bit and an `i32` passed as written.
The wrapper hands the solution a copy of the stream, as LeetCode's
signature takes it by value.
