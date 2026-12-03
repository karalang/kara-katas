# 3223. Minimum Length of String After Operations

You are given a string `s`. You can perform the following process on
`s` **any** number of times: choose an index `i` in the string such
that there is **at least** one character to the left of index `i` that
is equal to `s[i]`, and **at least** one character to the right that is
also equal to `s[i]`; then delete the **closest** character to the
**left** of index `i` that is equal to `s[i]`, and the **closest**
character to the **right** of index `i` that is equal to `s[i]`. Return
the **minimum** length of the final string `s` that you can achieve.

```
s = "abaacbcbb"  ->  5
s = "aa"         ->  2
```

**Constraints:** `1 <= s.length <= 2 * 10^5`, `s` consists only of
lowercase English letters.

## Approaches

An operation takes two copies of one letter and leaves the copy
between them, so it lowers that letter's count by 2 and needs at least
3. A letter seen `c` times ends at 1 when `c` is odd and at 2 when `c`
is even and not zero.

| file | mechanism |
|---|---|
| `length.kara` ★ | the counts kept in an array of 26, then each brought down to 1 or 2 by its parity. O(n) |
| `length_bits.kara` | two bit masks: the letters seen, and the letters seen an odd number of times, flipped on each copy; twice the first popcount less the second. O(n) |
| `length_map.kara` | a `Map[char, i64]` of counts, each brought down to `2 - c % 2`; the map is walked only to sum, so its order does not matter. O(n) |
| `length_sorted.kara` | the letters sorted so each letter's copies lie in one run; an odd run leaves 1 and an even run 2. O(n log n) |
| `length_solution.kara` | a Rust solution as LeetCode's Rust users write it: `cnt[(c - b'a') as usize] += 1` over `s.bytes()`, then a `map` and `sum` over the counts; carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples and four
more (one letter, three letters once each, a letter three times, and
every letter twice); 200000 letters, the constraints' most (one letter
repeated, two letters alternating, and 26 letters drawn at random);
then 3000 random strings of 1 to 60 letters from an alphabet of 1 to
26, folded into a checksum. `length.py` mirrors the ★ arm, and its
output is byte-identical.

```
[5, 2, 1, 3, 1, 52]
[2, 4, 40]
3000 random strings: length sum 41707, checksum 660452130
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: from each string, every index with a copy of its letter
on both sides gives one operation, deleting the closest copy on the
left and the closest on the right; every string reachable that way is
visited once, and the answer is the shortest of them. It draws 2000
random strings of 1 to 10 letters from an alphabet of 1 to 4, all
before any arm answers.

| | property |
|---|---|
| P1 | the length is the literal reading's |
| P2 | the string reversed: the same length |
| P3 | every letter renamed to the next one, `z` to `a`: the same length |
| P4 | two more copies of the first letter appended: the same length |
| P5 | at least the count of distinct letters, at most twice it, and at most the length of the string |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, length sum 5623: checksum
185273183, 60000 checks over 5 arms: 0 failures` under every lane in
Verification. A Python reading of the same strings, searching the
reachable strings the same way, gives the same sum and checksum. On a
failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: an even count brought down to 1 | P1 1220, P6 1220 |
| M2 | ★: each copy counted twice | P1 1486, P5 591, P6 1486 |
| M3 | bits: the odd mask set, never flipped | P1 1220, P6 1220 |
| M4 | bits: an odd letter leaving nothing | P1 1486, P5 987, P6 1486 |
| M5 | map: a new letter's count begun at 1 | P1 1653, P5 412, P6 1653 |
| M6 | map: odd and even counts swapped | P1 1653, P5 412, P6 1653 |
| M7 | sorted: the letters left unsorted | P1 630, P4 847, P5 456, P6 630 |
| M8 | sorted: odd and even runs swapped | P1 1653, P5 412, P6 1653 |
| M9 | solution: a count set to 1, not raised | P1 1220, P6 1220 |
| M10 | solution: an absent letter leaving one | P1 2000, P5 2000, P6 2000 |

## Benchmarks

The bench runs the ★ arm on 20 strings of 200000 letters, the
constraints' most, each from an alphabet of 1 to 26, all drawn before
any is answered, each answered 10 rounds over, in all five languages.
Every implementation prints `20 strings of 200000 letters, 10 rounds:
length sum 5200, checksum 989358321`.

BENCHTAB

## Verification

All five arms print the same output as `length.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`3ea6d677fa`.

## Writing it

The four arms of my own check clean: `c as usize - 'a' as usize` as an
index, `1 << (c as i64 - 'a' as i64)` with `count_ones`,
`*counts.entry(c).or_insert(0) += 1`, and a sorted `Vec[char]` walked by
runs.

The harness's first draft built its random strings with
`char.from_u32(letter as u32).unwrap()`, as Rust does. `karac check`
refused it (E0236) and said what to write instead: `char.try_from(n)`,
which returns a `Result`, with `.ok()` to make the `Option` Rust's
`from_u32` returns. `karac fix` applied it as `char.try_from(letter as
u32).ok().unwrap()`; the harness keeps `char.try_from(letter as
u32).unwrap()`.

LeetCode's Rust template, with the glue, took one `karac fix` run, which
reported 6 fixes; a second run found nothing left. `struct Solution {}`
was added; `|&x|` lost its `&`; and in the glue `&String` became `ref
String`, `Solution::` became `Solution.`, the `s.clone()` passed to the
`String` parameter became `s`, and the `as i64` on the result was
dropped. `s.bytes()`, `c - b'a'`, the `as usize` index and `[0; 26]`
passed as written.
