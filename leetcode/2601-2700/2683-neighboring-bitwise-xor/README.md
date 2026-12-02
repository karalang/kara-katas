# 2683. Neighboring Bitwise XOR

A 0-indexed array `derived` of length `n` is derived by computing the
bitwise XOR of adjacent values in a binary array `original` of length
`n`: `derived[i] = original[i] ^ original[i + 1]` for `i < n - 1`,
and `derived[n - 1] = original[n - 1] ^ original[0]`. Given `derived`,
determine whether there exists a valid binary array `original` that
could have formed it. Return true if such an array exists, false
otherwise.

```
derived = [1,1,0]  ->  true
derived = [1,1]    ->  true
derived = [1,0]    ->  false
```

**Constraints:** `1 <= n <= 10^5`; the values in `derived` are 0 or 1.

## Approaches

| file | mechanism |
|---|---|
| `xor.kara` ★ | every original value is in exactly two derived values, so their XOR is 0 whenever an original exists; and when it is 0, the original built from a 0 at the front closes the circle. O(n) |
| `xor_build.kara` | the original built: its first value taken as 0, each next one the last XOR the derived value between them, and the circle checked to close at the end. O(n) |
| `xor_naive.kara` | every binary original of length n formed from the bits of a mask, its derived array computed and compared. O(2^n n) |
| `xor_rec.kara` | recursion: the XOR of the values from i on is derived[i] XOR the XOR of those after it. Depth: n |
| `xor_iter.kara` | iterators: the 1s `filter`ed and `count`ed, an original existing when there is an even number of them |
| `xor_solution.kara` | LeetCode's Rust template: `Vec<i32>` in, `bool` out, and the values XORed with `fold(0, \|acc, &x\| acc ^ x)`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's three examples and three
more (one 0, one 1, and an even number of 1s spread out), then 2000
random arrays of 1 to 12 values and 3 of 16, as the count of those with
an original and a checksum of every answer. The big cases are 16 values,
not 10^5, because the naive arm tries every original. `xor.py` mirrors
the ★ arm and its output is byte-identical. The mirror was checked
against every original tried, on 4000 random arrays of 1 to 10 values,
and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<i32>` twice, two `|&x|` closures, `struct
Solution;` and a `Solution::` call. `check` reports 6 errors and `karac
fix` carries the arm in one call, reporting 8 edits: the generic
brackets, the struct, the closures' `&` and the `::` path take Kāra's
spelling. A second call finds nothing.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every binary array of length n built a value at a time by a
recursion that pushes a 0 or a 1, and one whose neighbours, the last with
the first, XOR to the derived array answers true. It checks 400 random
arrays of 1 to 8 values, all drawn before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the values in reverse order: the same answer |
| P3 | the values turned one place, the first moved to the end: the same answer |
| P4 | a 0 added at the end: the same answer |
| P5 | a 1 added at the end: the other answer |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 arrays, 198 valid: checksum 827506486,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the count and checksum of the literal answers were checked against the
parity of the 1s in Python. On a failure it prints the first ten and
then the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: the first value skipped | P1 192, P2 179, P3 165, P6 192 |
| M5 | ★: every other value skipped | P1 180, P2 112, P3 186, P5 190, P6 180 |
| M6 | ★: a 1 at the front always valid | P1 112, P2 101, P3 96, P5 192, P6 112 |
| M7 | build: the circle closed against the first derived value | P1 179, P3 154, P4 193, P5 207, P6 179 |
| M9 | build: each value the derived one, not XORed | P1 150, P2 146, P3 148, P4 189, P5 189, P6 150 |
| M10 | build: the circle closed with the second value | P1 169, P2 179, P3 165, P4 23, P5 23, P6 169 |
| M12 | naive: only the first two values of an original varied | P1 99, P2 31, P3 20, P4 20, P5 221, P6 99 |
| M13 | naive: the last neighbour not wrapped round | P1 202, P5 400, P6 202 |
| M14 | naive: only the first value compared | P1 179, P4 23, P5 377, P6 179 |
| M18 | rec: the values subtracted | P1 47, P3 38, P5 132, P6 47 |
| M20 | rec: the odd places flipped | P1 189, P4 190, P5 190, P6 189 |
| M21 | rec: long arrays wanting an odd XOR | P1 187, P4 58, P5 58, P6 187 |
| M22 | iter: the 1s counted modulo 3 | P1 199, P5 159, P6 199 |
| M23 | iter: the 0s counted | P1 190, P4 400, P5 400, P6 190 |
| M25 | iter: at most one 1 | P1 254, P5 291, P6 254 |
| M27 | solution: the values added | P1 145, P5 347, P6 145 |
| M31 | solution: only the first three values | P1 113, P2 119, P3 118, P5 295, P6 113 |

P1 and P6 kill all seventeen, P5 sixteen, P3 nine, P4 eight and P2
seven. Adding a 1 must flip the answer, so P5 catches nearly any edit
that does not count every 1 exactly once; only the first value skipped
keeps to that rule on the added value and slips past it.

All thirty-one edits in the table's run were killed, and none crashed or
failed differently under the two backends. Fourteen are not kept. Ten
fail with the same counts as another edit, because the same slip fails
alike in every arm: the values ORed or added (M2, as M27); an odd XOR
taken as valid, or the XOR started at 1 (M3, M28); the last value
skipped (M4, M17); the first value skipped (M19, M24, as M1); and the
answer flipped for odd lengths, by the length's parity, the values
flipped or each XORed with 1 too (M26, M29, M30, as M23). Four fail in
ways of their own but were left over once their arm had its share: the
build one value short and each value ORed on (M8, M11), and the naive
arm's neighbours ANDed and a single value always valid (M15, M16).

## Verification

Every arm prints the same output as `xor.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.22 to 0.45 s under every lane (compile included where there is one),
except the naive arm under `karac __mir-run` and `karac __mir-llvm-asan`,
6.4 and 1.3 s; the differential takes 0.40 to 0.93 s.

## Benchmarks

The bench builds 1000000 derived values once from its own generator,
then makes 500 passes, each flipping 1 to 1000 values the generator
picks and asking whether an original exists, and folds every answer
plus the pass into the checksum. It uses the ★ arm's XOR of every value
in all five languages. Every implementation prints `500 passes over
1000000 values: checksum 426200974`, under both a `KARAC_AUTO_PAR=0`
build and a default one.

BENCHTAB
