# 1864. Minimum Number of Swaps to Make the Binary String Alternating

Given a binary string `s`, return the minimum number of character swaps to make it alternating, or `-1` if it is impossible. The string is called alternating if no two adjacent characters are equal. For example, the strings `"010"` and `"1010"` are alternating, while the string `"0100"` is not. Any two characters may be swapped, even if they are not adjacent.

```
s = "111000"    ->  1
s = "010"       ->  0
s = "1110"      ->  -1
```

**Constraints:** `1 <= s.length <= 1000`, `s[i]` is either `'0'` or `'1'`.

The arms are `fn min_swaps(s: String) -> i64`.

## Approaches

| file | mechanism |
|---|---|
| `min_swaps.kara` ★ | the ones standing where an alternating target wants a zero, counted for each target the counts of ones and zeros allow; each such one trades places with a zero standing where the target wants a one. O(n) |
| `min_swaps_parity.kara` | the ones on even and on odd places counted once; a target that starts with `1` takes the ones onto the even places, so each one on an odd place is a swap, and the other way round for a start with `0`. O(n) |
| `min_swaps_trade.kara` | the swaps done one at a time on a copy of the bytes: each misplaced `1` traded with the next misplaced `0`, and counted. O(n) |
| `min_swaps_differ.kara` | each alternating string built whole; one with as many ones as `s` is reached in half the places where the two differ. O(n) |
| `min_swaps_solution.kara` | a Rust solution as LeetCode's Rust users write it (a closure `count` with a declared `-> i32` that counts the mismatches against each target, halved), carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, five more properties |

Every arm prints the same 4 lines: LeetCode's three examples (`1 0 -1`); seven edges, one character of each kind, two equal characters, strings already alternating from either start, and two one swap short of alternating, at odd and even lengths (`0 0 -1 0 0 1 1`); the constraints' most, 500 ones then 500 zeros, 1000 characters alternating, a shuffle of 500 of each, and 501 ones with 499 zeros (`the most: 250 0 243 -1`); and 3000 random strings of 1 to 12 characters (`3000 random cases: checksum 957431422`). `min_swaps.py` mirrors the ★ arm, and its output is byte-identical. Every arm gives the same output under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`.

The Mend loop: the parity and trade arms and the harness check clean as first written. The ★ and differ arms each count the ones with `s.chars().filter(|c| *c == '1')`, and `karac fix` drops the `*`, its 1 fix in each, as a `char` is copied. The Rust solution declares its closure's return type, `let count = |start: u8| -> i32 { let mut mismatch = 0; ..; mismatch / 2 };`. `karac fix` deleted the `-> i32`, as a Kāra closure declares none, and when the kata was first written nothing else typed the closure's result: `mismatch` is bound from a bare `0`, so it fell to `i64`, and the three uses of `count(..)` in the method's `i32` tail were refused, each as a narrowing (E0200), with no fix. The fix that deletes the type moved it onto the binding for a tail that is such a local alone; a change made meanwhile for kata 2943 (B-2026-12-02-234) now does so for arithmetic over one too, and writes `let count: Fn(u8) -> i32 = |start: u8| {`. The cause underneath is still there and is B-2026-12-04-3 in the compiler's bug ledger: a closure's open literal is fixed as `i64` where the closure is typed, not at the end of the function body as Kāra's literals are, so `let f = || 3; let r: i32 = f();` is refused the same way. The solution takes 8 fixes by `karac fix`'s count, and its diff is: `struct Solution {}` added; `s.as_bytes()` to `s.bytes()`; `|&&c|` to `|c|` and `(i, &c)` to `(i, c)`; the closure's return type moved onto its binding; and in the harness, `Solution::` to `Solution.` and an `as i64` dropped. Every arm's output matches on the first run.

## Differential

`differential.kara` holds copies of the five arms and the statement read literally: a breadth-first search over the strings one swap of any two places apart, from `s` until an alternating one is reached, or `-1` when none is. It runs 2000 random strings of 1 to 10 characters. Each arm meets six properties on each case:

| property | what it checks |
|---|---|
| P1 | the statement read literally |
| P2 | the string reversed needs the same swaps |
| P3 | every character flipped needs the same swaps |
| P4 | `-1` exactly when the counts of ones and zeros differ by more than one, and otherwise at most `n / 2` swaps |
| P5 | the first and last characters swapped change the answer by at most one |
| P6 | the ★ arm's answer |

As first written it checks with one warning, a `.clone()` of the string handed to the solution's method, which only borrows it; `karac fix` drops it, its 1 fix. All 60,000 checks pass on every arm: `2000 cases: checksum 880671913, 60000 checks over 5 arms: 0 failures`, under `karac __mir-run`, `karac run`, `karac build` and `karac __mir-llvm-run`. Python, over the same cases, gives the same checksum.

## Mutation testing

Ten edits to the differential, each run under both `karac __mir-llvm-run` and `karac __mir-run`, two to each arm. Each is killed, fails the same way under both backends and not by a crash.

| | edit | failures by property |
|---|---|---|
| M1 | ★: the ones already where the target wants them counted, not the misplaced ones | P1 426, P3 693, P4 119, P6 1704 |
| M2 | ★: counts that differ by two let through | P1 480, P2 269, P3 480, P4 480, P5 480, P6 1920 |
| M3 | parity: a start with `1` charged the ones on even places, not odd | P1 391, P2 279, P3 806, P4 119, P6 391 |
| M4 | parity: the even places counted as `n / 2`, one short at odd lengths | P1 458, P3 693, P4 348, P6 458 |
| M5 | trade: with as many ones as zeros, only the start with `0` tried | P1 137, P2 279, P3 279, P6 137 |
| M6 | trade: a misplaced one at the first place left where it stands | P1 146, P2 210, P3 310, P6 146 |
| M7 | differ: every differing place counted as a swap, not half of them | P1 647, P4 246, P5 94, P6 647 |
| M8 | differ: a target with more ones than `s` let through | P1 596, P3 1207, P4 486, P5 486, P6 596 |
| M9 | solution: the two targets swapped, each started on the other digit | P1 367, P6 367 |
| M10 | solution: the larger of the two counts taken | P1 279, P6 279 |

## Benchmarks

The bench builds 100 strings once, each a shuffle of 500 ones with 500 zeros, or with 499 zeros for every other one, and makes 10^5 calls of the ★ arm, each call's string drawn from the checksum so far. Each call is handed the string itself, not a copy. It checks clean as first written. Every implementation prints `100000 calls: checksum 159354147`.

BENCHTAB

Measured by hand with `karac build --release`, best of three on a machine shared with a test run, Kāra takes 0.39 s against Rust's 0.13 s (0.49 s with overflow checks on), C's 0.11 s and Go's 0.62 s; Python takes 12.8 s.
