# 2696. Minimum String Length After Removing Substrings

You are given a string `s` consisting only of uppercase English
letters. In one operation you can remove any occurrence of one of the
substrings `"AB"` or `"CD"` from `s`. Return the minimum possible length
of the resulting string. The string concatenates after a removal, which
can bring a new `"AB"` or `"CD"` together.

```
s = "ABFCACDB"  ->  2
s = "ACBBD"     ->  5
```

**Constraints:** `1 <= s.length <= 100`; `s` consists only of uppercase
English letters.

## Approaches

| file | mechanism |
|---|---|
| `lengths.kara` ★ | a stack of the letters kept so far: a letter that closes `"AB"` or `"CD"` with the top pops it instead of being pushed, so every removal, and every removal it brings together, happens as the string is read; the top is `match`ed from `last()`. O(n) |
| `lengths_inplace.kara` | the letters read into an array with a write index behind the read one: the letters before it are those kept, and a closing letter steps the index back instead of being written. O(n), no second buffer |
| `lengths_naive.kara` | the operation done literally: the first `"AB"` or `"CD"` found with `find` is cut out of the string with slices and `+`, and the search starts again from the front until neither is left. O(n^2) |
| `lengths_rec.kara` | recursion: the letters kept from the first i carried down as a stack, the next letter cancelling the top or pushed, and the recursion going on with the rest. Depth: n |
| `lengths_iter.kara` | iterators: the letters `fold`ed into the stack of those kept, the top tested with `last().is_some_and(..)`, and the stack's length answering |
| `lengths_solution.kara` | LeetCode's Rust template: `String` in, `i32` out, `for &b in s.as_bytes()`, a `Vec<u8>` stack matched with `if let Some(&t) = st.last()` against byte literals `b'A'` and `b'C'`, and `st.len() as i32`; carried by `karac fix` |
| `differential.kara` | the six arms against the statement read literally, six properties |

Every arm prints the same 8 lines: LeetCode's two examples and four
more (pairs nested inside each other, a pair the wrong way round, every
letter paired off in a row, and a removal that joins a pair across the
gap it leaves), then 2000 random strings of 1 to 12 letters and 3 of
2000, each letter A, B, C or D four times in five and E otherwise, as
the total of the answers and a checksum. The big cases are 2000
letters, more than the constraint's 100, to give the stack depth; the
naive arm cuts one pair at a time. `lengths.py` mirrors the ★ arm and
its output is byte-identical. The mirror was checked against a search
over every order of single removals, on 4000 random strings of 1 to 10
letters, and the two agreed on all of them.

## Check and fix

`check` flagged none of the five Kāra arms, and `karac fix` finds
nothing on them.

The template wrote `Vec<u8>`, `Vec::new()`, `for &b in s.as_bytes()`,
`if let Some(&t) = st.last()`, `&&` twice, `||`, `struct Solution;` and
a `Solution::` call. `check` reports 9 errors and `karac fix` carries
the arm in one call, reporting 13 edits. `for &b in s.as_bytes()`
becomes `for b in s.bytes()`; the `&t` pattern, which copies the byte
out of the borrowed `Some`, becomes `Some(t) = st.last().cloned()`; `&&`
and `||` become `and` and `or`; the generic brackets, the struct and the
`::` paths take Kāra's spelling; and the adapter's `as i64` goes, as the
`i32` result widens. The byte literals `b'A'` stay as they are. A second
call finds nothing.

The bench's letter-drawing closure was first written with a Rust return
type, `|seed: mut ref i64| -> char { .. }`; `check` reports it and `karac
fix` removes the `-> char`, the type being inferred from the body.

## Differential

`differential.kara` holds copies of the six arms and the statement read
literally: every string reachable by removing one `"AB"` or `"CD"` at a
time, in every order, is found, and the shortest answers. It checks 400
random strings of 1 to 8 letters drawn as in the harness, all drawn
before any arm answers.

| | property |
|---|---|
| P1 | the answer is the statement read literally |
| P2 | the string reversed, A swapped with B and C with D: the same answer |
| P3 | A swapped with C and B with D: the same answer |
| P4 | `"AB"` put in the middle: the same answer |
| P5 | the string twice with an E between: twice the answer plus 1 |
| P6 | each arm agrees with at least three of the other five |

The differential prints `400 strings, total 1557: checksum 773877449,
14400 checks over 6 arms: 0 failures` under every lane in Verification;
the total and checksum of the literal answers were checked against the
same search in Python. On a failure it prints the first ten and then
the count by property.

## Mutation testing

Thirty-one edits to the differential, six to the ★ arm, five to each
other arm, each run under both `karac __mir-llvm-run` and `karac
__mir-run`. Seventeen are kept, three to each Kāra arm and two to the
Rust-template arm. Each kept one is killed, fails the same way under
both backends and not by a crash, and no two kept ones fail with the
same counts by property.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: "AB" never removed | P1 56, P3 101, P4 400, P6 56 |
| M2 | ★: "BA" removed for "AB" | P1 86, P3 142, P4 272, P6 86 |
| M5 | ★: a letter on an empty stack dropped | P1 397, P5 400, P6 397 |
| M8 | inplace: the first letter never closed | P1 33, P2 49, P4 48, P5 33, P6 33 |
| M9 | inplace: each letter kept at its own place | P1 14, P2 14, P4 88, P5 90, P6 14 |
| M10 | inplace: "CB" removed for "CD" | P1 91, P2 96, P3 166, P6 91 |
| M12 | naive: "CD" removed only beside an "AB" | P1 50, P2 2, P3 103, P4 20, P5 3, P6 50 |
| M13 | naive: only the first letter cut | P1 90, P2 32, P4 358, P6 90 |
| M14 | naive: "DC" looked for | P1 71, P3 142, P6 71 |
| M18 | rec: the bottom of the stack compared | P1 53, P2 49, P3 99, P4 286, P5 13, P6 53 |
| M19 | rec: the whole stack cleared | P1 71, P2 83, P4 287, P5 103, P6 71 |
| M21 | rec: "CC" removed for "CD" | P1 80, P2 93, P3 140, P6 80 |
| M23 | iter: "AA" removed for "AB" | P1 79, P2 84, P3 140, P4 358, P6 79 |
| M24 | iter: the first letter skipped | P1 400, P2 49, P4 48, P5 400, P6 400 |
| M25 | iter: "CD" never removed | P1 51, P3 101, P6 51 |
| M30 | solution: the bottom of the stack compared | P1 97, P2 100, P4 285, P5 26, P6 97 |
| M31 | solution: either letter of "AB" enough | P1 232, P2 41, P3 209, P4 16, P5 160, P6 232 |

P1 and P6 kill all seventeen, P2 and P4 twelve, P3 ten and P5 nine.
Swapping A with C and B with D trades the two pairs, so it catches every
slip that treats them differently; reversing the string with the
letters of each pair swapped turns every pair round in place, and
catches the slips that favour one end; a pair put in the middle catches
those that do not remove it; and the string twice with an E between,
which no removal crosses, catches the slips at the first or last
letter.

All thirty-one edits in the table's run were killed, and none crashed
or failed differently under the two backends. Fourteen are not kept,
every one failing with the same counts as another edit. Five answer the
string's length every time and fail on the 103 strings that hold a
removable pair: the closing letter pushed as well (M4), both pairs needed at once (M6), the original
length answered (M16), nothing removed (M22) and every letter kept as an
E (M26). The opening letter kept (M7, M27), the last letter never read
(M11, M17) and the first letter skipped in the template (M29, as M24)
fail alike in more than one arm; and `"DC"` for `"CD"` in the ★ arm (M3,
as M14), `"BA"` looked for (M15, as M2), `"CD"` never removed in the rec
arm (M20, as M25) and `"CB"` for `"CD"` in the template (M28, as M10)
are the same slip in another arm.

Two edits were replaced. Any A taken as the start of a pair (the first
M15) cut two letters from a trailing A and stopped on a slice past the
end of the string, a crash rather than a wrong answer; `"BA"` looked for
took its place. The template's first letter skipped was first written
`s.bytes().skip(1)`, which does not compile: `bytes()` gives a slice,
and an adapter needs `.iter()` first, as the diagnostic says; it is
`s.bytes().iter().skip(1)` (M29).

## Verification

Every arm prints the same output as `lengths.py` under `karac __mir-run`
(the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for every
arm and the differential. `karac check --output=json` reports nothing on
any of them, and `karac fix --dry-run` has nothing to apply.

Measured while a compiler test run held the other cores: the arms take
0.26 to 0.65 s under every lane (compile included where there is one);
the differential takes 0.65 to 0.93 s.

## Benchmarks

The bench draws 1000000 letters, each A, B, C or D 19 times in 20 and E
otherwise, once from its own generator, then makes 50 passes, each
drawing 1000 letters the generator picks again, making the string from
the letters and asking for its shortest length, and folds every answer
plus the pass into the checksum. It uses the ★ arm's stack in all five
languages; the C version copies the letters into a buffer in place of
making a string. Every implementation prints `50 passes over 1000000
letters: checksum 18192827`, under both a `KARAC_AUTO_PAR=0` build and
a default one.

BENCHTAB
