# 3023. Find Pattern in Infinite Stream I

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

**Constraints:** `1 <= pattern.length <= 100`; `pattern` consists only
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
| `stream_window.kara` | the last m bits kept in a `VecDeque`, the oldest dropped as each new one comes, and the window compared with the pattern whenever it is full. O(n m) |
| `stream_hash.kara` | a rolling hash: the last m bits read as a number in base 2 modulo a large prime, the oldest bit's weight taken off as it leaves; a hash equal to the pattern's is checked bit by bit against the bits kept, so a collision cannot answer. O(n + m) |
| `stream_masks.kara` | bits as words: the pattern and the last m bits held as two 64-bit halves, each new bit shifted in at the low end and carried into the high half, everything above m bits masked off; a match is the two halves equal. O(n) |
| `stream_solution.kara` | a Rust solution as LeetCode's Rust users write it: the stream arrives as `Option<Box<InfiniteStream>>`, the last m bits held in a `u128` shifted one bit at a time and masked to m bits, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's three examples; a 100-bit
pattern, LeetCode's longest, all ones but its last, in a stream that
first shows it at 99792, within the 10^5 bits LeetCode promises; then
the indices' sum and a checksum over 20000 random streams of 1 to 60
bits repeating, each with a pattern of 1 to 12 bits cut from it.
`stream.py` mirrors the ★ arm and its output is byte-identical.

```
3 0 2
99792
20000 random streams: index sum 181348, checksum 652346100
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: enough of the stream read into a `Vec` to hold the
pattern's first appearance, and every starting index tried in turn,
the pattern compared bit by bit, the first that matches kept. It draws
2000 random streams of 1 to 8 bits repeating and a pattern of 1 to 6
bits cut from each, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the stream started at the answer: 0 |
| P3 | every bit flipped, in the stream and the pattern: the same index |
| P4 | the stream's bits given twice over, the same stream: the same index |
| P5 | 0 <= the index < the stream's period |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 streams, index sum 2495: checksum
581939100, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same streams gives the same
sum and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends. The ★'s first two edits, a failure link one too
long and one fall back where a loop belongs, can leave the walk matching
forever on a stream that repeats: the first ran past the 600-second
limit under `karac __mir-llvm-run`, and both were swapped for the edits
in the table, which always end. A third, the match declared a bit early,
read past the end of a one-bit pattern and stopped both lanes on the
index check, a kill by crash, and was swapped for M1.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the index counted from 1 | P1 2000, P2 2000, P5 470, P6 2000 |
| M2 | ★: the stream's first bit read and dropped before the walk | P1 1423, P6 1423 |
| M3 | window: a 0 in the pattern matching either bit | P1 262, P3 506, P6 262 |
| M4 | window: the index one place late | P1 2000, P2 2000, P5 470, P6 2000 |
| M5 | hash: a window full at the first m bits not looked at | P1 973, P2 2000, P5 492, P6 973 |
| M6 | hash: the index one place early | P1 2000, P2 973, P5 973, P6 2000 |
| M7 | masks: a window of m - 1 bits looked at | P1 408, P2 438, P3 839, P5 408, P6 408 |
| M8 | masks: only the last 4 bits held | P1 17, P6 17 |
| M9 | solution: a window of m - 1 bits looked at | P1 408, P2 438, P3 839, P5 408, P6 408 |
| M10 | solution: the index one place late | P1 2000, P2 2000, P5 470, P6 2000 |

## Benchmarks

The bench draws 2000 streams of 500 to 999 bits, mostly ones, and a
pattern of 50 to 100 bits cut from each, all first, then finds each 20
times by the ★ arm in all five languages, the stream rewound before
each search and every index folded into the checksum. Every
implementation prints `2000 streams of 500 to 999 bits, 20 rounds:
checksum 375795295`.

BENCHTAB

## Verification

All five arms print the same output as `stream.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`. The interpreter takes about 14 seconds on
`stream_window.kara`, which compares the whole window at every bit of
the 10^5-bit case.

## Writing it

The ★, window and hash arms checked clean as written: the harness's
`InfiniteStream` with `fn next(mut ref self)`, passed to each arm as
`mut ref InfiniteStream`, and a `VecDeque` window compared with
`iter().zip(..).all(|(a, b)| a == b)`. The masks arm opened with Rust's
`let (mut low, mut high) = (0, 0)`; the check refused each `mut` inside
the pattern (E0001) and `karac fix` rewrote both lets to `let mut (low,
high)`, six edits.

LeetCode's Rust template took 24 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `mut
stream: Option<Box<InfiniteStream>>` became `stream: own
Option[InfiniteStream]` with a `let mut stream = stream`, and
`Some(Box::new(copy))` became `Some(copy)`; `Vec<..>` became `Vec[..]`;
`for &b in &pattern` became `for b in ref pattern`; `u128::MAX` and
`Solution::` took `.`; `&&` became `and`; the `&mut` and `&`
parameters became `mut ref` and `ref`; the `|&b|` lost its `&`, and the
final `as i64` went. `stream.as_mut().unwrap()`, the `u128` window and
`1u128 << m` passed as written. The wrapper hands the solution a copy
of the stream, as LeetCode's signature takes it by value.
