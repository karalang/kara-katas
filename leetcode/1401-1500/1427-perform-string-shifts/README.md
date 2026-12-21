# 1427. Perform String Shifts

You are given a string `s` and a list `shift`, where each
`shift[i] = [direction, amount]`: `direction` is 0 for a left shift
and 1 for a right shift, and `amount` is how many positions to shift.
Shifting left by 1 removes the first character and appends it to the
end; shifting right by 1 removes the last character and prepends it.
Apply every shift in order and return the final string.

```
s = "abc", shift = [[0,1],[1,2]]                          ->  "cab"
s = "abcdefg", shift = [[1,1],[1,1],[0,2],[1,3]]          ->  "efgabcd"
```

**Constraints:** `1 <= s.length <= 100`, lowercase English letters;
`1 <= shift.length <= 100`, `0 <= shift[i][1] <= 100`. The harness
and bench draw past these (100000 chars, 100000 shifts) to probe at
scale.

Each arm is `fn string_shift(s: own String, shift: Vec[Vec[i32]]) ->
String` (the solution arm as `Solution.string_shift`).

## Approaches

| file | mechanism |
|---|---|
| `string_shift.kara` ★ | fold every shift into one net left rotation, then rotate by slicing and concatenating (`s[net..].to_string() + s[..net].to_string()`). O(n + m) |
| `string_shift_solution.kara` | the Solution template's arm: net rotation applied over a `Vec[char]` by index arithmetic, collected back to a `String`. O(n + m) |
| `string_shift_brute.kara` | apply each shift one character at a time, slicing the string every step. O(m * amount * n) |
| `differential.kara` | the three arms against the statement read literally, five more properties |

The ★ and solution arms print the same 3 lines: LeetCode's two
examples, no shifts, a full rotation, and a single character
(`cab efgabcd abc abc a`); 100000 chars with 100000 shifts, reported
as a character-wise checksum of the result (`100000 chars, 100000
shifts: checksum 103914689`); and 2000 random cases of 1 to 20 chars
with up to 10 shifts (`2000 random cases: 20738 chars in all,
checksum 151288555`). The brute arm prints the same first and third
lines, but its big line runs the first 2000 chars and shifts only
(`first 2000 chars and shifts of 100000: checksum 92583675`).
`string_shift.py` mirrors the ★ arm, and its output is
byte-identical.

Note on slicing: `s[net..] + s[..net]` does not typecheck — a slice
is a `Str` view and `+` needs owned `String`s; the diagnostic says
exactly that and names `.to_string()`, which the ★ arm uses on both
sides.

## Differential

`differential.kara` holds copies of the three arms and the statement
read literally: rotate a `Vec[char]` one character at a time, no
amount reduction. 1500 random cases of 1 to 12 chars with up to 8
shifts of amount up to 15. Every case is drawn before any arm
answers.

| | property |
|---|---|
| P1 | the statement read literally |
| P2 | length preserved |
| P3 | the reversed, direction-flipped shifts restore the original |
| P4 | appending a full rotation changes nothing |
| P5 | shifts compose: split list applied in stages equals whole |
| P6 | the ★ arm's answer |

All 13,500 checks pass on every arm: `1500 cases: checksum
557909413, 13500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 50 rounds of a 100000-char string with
100000 shifts (amounts under 1000), generation included. Every
implementation prints `50 rounds of 100000 chars and 100000 shifts:
checksum 730926010`. The Rust and Go versions hold shifts as pairs;
C as a flat pair array; Python as lists. Kāra's `Vec[Vec[i32]]`
shift list allocates an inner vector per shift, which dominates its
generation cost.

BENCHTAB

Benchmark numbers are pending a hyperfine run of `bench/bench.sh`; no
measurements are recorded yet.
