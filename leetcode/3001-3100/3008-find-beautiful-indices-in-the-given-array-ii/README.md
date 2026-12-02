# 3008. Find Beautiful Indices in the Given Array II

You are given a **0-indexed** string `s`, a string `a`, a string `b`,
and an integer `k`.

An index `i` is **beautiful** if:

- `0 <= i <= s.length - a.length`
- `s[i..(i + a.length - 1)] == a`
- There exists an index `j` such that:
  - `0 <= j <= s.length - b.length`
  - `s[j..(j + b.length - 1)] == b`
  - `|j - i| <= k`

Return *the array that contains beautiful indices in **sorted order
from smallest to largest***.

```
s = "isawsquirrelnearmysquirrelhouseohmy", a = "my", b = "squirrel", k = 15  ->  [16, 33]
s = "abcd", a = "a", b = "a", k = 4                                         ->  [0]
```

**Constraints:** `1 <= k <= s.length <= 5 * 10^5`; `1 <= a.length,
b.length <= 5 * 10^5`; `s`, `a`, and `b` contain only lowercase English
letters.

This is 3006 with the strings up to 5 * 10^5 and a and b as long as s,
so comparing at every place is too slow: each arm here finds the starts
in time linear in the strings, except the library `find` arm.

## Approaches

| file | mechanism |
|---|---|
| `indices.kara` ★ | the places where a and where b start, each found by Knuth-Morris-Pratt: the pattern's failure table, then one scan of s that never steps back; then one pointer into b's places walks forward with the a places, skipping those more than k before, and an a place is beautiful when the first b place left is at most k after. O(\|s\| + \|a\| + \|b\|) |
| `indices_z.kara` | the Z-function of the pattern, a separator no letter equals, and s: z[i] is the longest stretch from i that repeats the start, so the pattern starts where it reaches the pattern's length. Then each place's next b start, filled from the right; an a place i is beautiful when the next b start from i - k is at most i + k. O(\|s\| + \|a\| + \|b\|) |
| `indices_hash.kara` | polynomial hashes under two primes: every window of s gets its two hashes from prefix hashes and powers in O(1), and a window whose pair equals the pattern's is taken as a start. Then a running count of b starts; an a place i is beautiful when the count over i - k to i + k is not zero. O(\|s\| + \|a\| + \|b\|) |
| `indices_find.kara` | the library's `String.find`, asked again from one past each start it gives, so overlapping starts are all found; then `partition_point` over b's starts for the first at least i - k. Each `find` costs about the text it passes, so crowded overlapping starts of a long pattern make it quadratic; none of the cases here crowd |
| `indices_solution.kara` | a Rust solution as LeetCode's Rust users write it: a `kmp` nested inside the method building `next` and collecting the starts as `i32`, then a pointer into b's starts and `(vb[j] - i).abs() <= k`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; then
strings of 5 * 10^5 letters, LeetCode's longest: `"ab"` over and over
against `"ab"` and `"ba"` with k 1; a lone b in a run of a, found by a
and b of 1001 letters, k 1000 and 999; and a random string against its
first 3 * 10^5 letters and its last 3 * 10^5, k 2 * 10^5 and one less;
then the indices' count and a checksum over 2000 random strings of 1 to
200 letters from 2 or 3, with a and b of 1 to 6 letters and k from 1 to
the length. `indices.py` mirrors the ★ arm and its output is
byte-identical.

```
[16, 33] [0]
250000 499998 [249000] [] [0] []
2000 random strings: 20508 indices, checksum 670673306
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every index i of s asked whether a stands at i and some
index j of s has b standing at it with |j - i| <= k, each standing
checked letter by letter. It draws 2000 random strings of 1 to 12
letters from 2 or 3, a and b of 1 to 3 letters, k from 1 to the length,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | every letter moved one on, a to b and so on, in all three: the same indices |
| P3 | k the whole length: a's starts when b occurs at all, else none |
| P4 | s with a z in front: every index one more |
| P5 | the indices rise strictly, a standing at each |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 1747 indices: checksum
929573041, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same strings gives the same
count and checksum. On a failure it prints the first ten and then the
count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a match restarting the scan, overlaps lost | P1 69, P3 66, P6 69 |
| M2 | ★: a b place exactly k after not enough | P1 60, P6 60 |
| M3 | z: a copied length not clipped to the box | P1 124, P3 121, P4 62, P5 78, P6 124 |
| M4 | z: only b places from i on looked at | P1 278, P3 296, P6 278 |
| M5 | hash: a window's negative remainder left negative | P1 544, P3 576, P4 211, P6 544 |
| M6 | hash: the window one short on the right | P1 60, P6 60 |
| M7 | find: each search resumed past the whole match | P1 69, P3 66, P6 69 |
| M8 | find: a b place exactly k before passed over | P1 83, P6 83 |
| M9 | solution: a b place exactly k away not enough | P1 271, P6 271 |
| M10 | solution: a mismatch dropping the whole matched prefix | P1 13, P3 14, P6 13 |

## Benchmarks

The bench draws 10 strings of 5 * 10^5 letters, LeetCode's longest,
from 2 or 3 letters, with a and b of 1 to 20 letters taken from the
string so that both stand somewhere and k 1 to 10^5, all first, then
answers each 12 times by the ★ arm in all five languages, each answer's
length and last index folded into the checksum. Every implementation
prints `10 strings of 500000 letters, 12 rounds: checksum 946233048`.

BENCHTAB

## Verification

All five arms print the same output as `indices.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The ★ and `find` arms checked clean as written: the failure table's
`while q > 0 and p[i] != p[q]`, `match s[from..].find(p)` with `Some(at)`
and `None => break`, and `partition_point(|j| j < i - k)`. Two arms
carried Rust habits, and `karac fix` mended both: the Z arm's `let (mut
lo, mut hi) = (0, 0)` became `let mut (lo, hi) = (0, 0)`, and the hash
arm's `const MODS: [i64; 2]` became `Array[i64, 2]`, with the `as i64`
on a `u8` byte dropped twice, since a byte widens to `i64` by itself.
`for md in MODS` over the constant array, `fold` with a two-argument
closure and `joined.extend(s.iter().cloned())` passed. The harness
builds its lone b with `f"{"a".repeat(250000)}b{..}"`, a call inside
an f-string's braces, and slices its random string with
`random[0..300000].to_string()`. That string is drawn from 3 letters:
from 2, the generator's bit repeats every 131072 draws, and the first
3 * 10^5 letters started again at 131072.

LeetCode's Rust template took 32 `karac fix` edits in one run, the
wrapper included. Kāra has no nested items (E0001), so the `kmp`
declared inside the method was moved above the `impl` as a top-level
function, its `&[u8]` parameters becoming `Slice[u8]`, and `struct
Solution {}` came for the `impl`. Besides that: `Vec<..>` became
`Vec[..]`, `vec![0; m]` became `Vec.filled(m, 0)` and `vec![]`
`Vec.new()`; `as_bytes()` became `bytes()`; `&&` became `and`; `for &i`
lost its `&`; the `&String` parameters became `ref String` and the
`s.clone()` arguments went; `Solution::` took `.`. `(i + 1 - m) as
i32`, `(vb[j] - i).abs()` and the closing `.into_iter().map(|x| x as
i64).collect()` passed as written.
