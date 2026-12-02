# 3006. Find Beautiful Indices in the Given Array I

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

**Constraints:** `1 <= k <= s.length <= 10^5`; `1 <= a.length,
b.length <= 10`; `s`, `a`, and `b` contain only lowercase English
letters.

## Approaches

| file | mechanism |
|---|---|
| `beautiful.kara` ★ | every place where a starts and every place where b starts, found by comparing the slice there, both rising; then one pointer into b's places walks forward with the a places, skipping those more than k before, and an a place is beautiful when the first b place left is at most k after. O(n (\|a\| + \|b\|)) |
| `beautiful_search.kara` | b's places found with `windows`, and for each place where a starts, a binary search by `partition_point` for the first b place at least i - k; i is beautiful when that place exists and is at most i + k. O(n (\|a\| + \|b\|) + n log n) |
| `beautiful_counts.kara` | a running count of the places where b starts, `before[p]` the number of them below p, each checked letter by letter; an a place i is beautiful when the count over i - k to i + k, clipped to the string, is not zero. O(n (\|a\| + \|b\|)) |
| `beautiful_kmp.kara` | the places found by Knuth-Morris-Pratt: the pattern's failure table, then one scan of the string that never steps back; then for each a place the nearest b place on either side, carried along as the a places rise, within k. O(n + \|a\| + \|b\|) |
| `beautiful_solution.kara` | a Rust solution as LeetCode's Rust users write it: the strings as byte slices by `as_bytes()`, every start of a and of b found by comparing `&s[i..i + len]`, and `partition_point` over b's starts, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; `"ab"`
5 * 10^4 times, LeetCode's longest, against `"ab"` and `"ba"` with k 1,
giving every even index, and against `"abab"` and `"bb"`, which never
stands, with k 10^5; then the indices' count and a checksum over 2000
random strings of 1 to 200 letters from 2 or 3, with a and b of 1 to 3
letters and k from 1 to the length. `beautiful.py` mirrors the ★ arm
and its output is byte-identical.

```
[16, 33] [0]
50000 99998 0
2000 random strings: 43083 indices, checksum 202063257
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every index i of s asked whether a stands at i and some
index j of s has b standing at it with |j - i| <= k, each standing
checked letter by letter. It draws 2000 random strings of 1 to 12
letters from 2 or 3, a and b of 1 or 2 letters, k from 1 to the length,
all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the letters a and b swapped in all three strings: the same indices |
| P3 | k the whole length: a's starts when b occurs at all, else none |
| P4 | s with a z in front: every index one more |
| P5 | the indices rise strictly, a standing at each |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 strings, 2833 indices: checksum 86140610,
60000 checks over 5 arms: 0 failures` under every lane in Verification,
and a Python reading over the same strings gives the same count and
checksum. On a failure it prints the first ten and then the count by
property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: a b place exactly k before passed over | P1 102, P6 102 |
| M2 | ★: a b place exactly k after not enough | P1 100, P6 100 |
| M3 | search: only b places at or after i searched | P1 390, P3 398, P6 390 |
| M4 | search: any later b place enough | P1 77, P6 77 |
| M5 | counts: the window one short on the right | P1 100, P6 100 |
| M6 | counts: the window one short on the left | P1 102, P6 102 |
| M7 | kmp: a match restarting the scan, overlaps lost | P1 82, P3 85, P6 82 |
| M8 | kmp: a b place exactly k before not enough | P1 102, P6 102 |
| M9 | solution: b at the very end never found | P1 117, P3 95, P6 117 |
| M10 | solution: a b place exactly k before passed over | P1 102, P6 102 |

## Benchmarks

The bench draws 20 strings of 10^5 letters, LeetCode's longest, from 2
or 3 letters, with a and b of 1 to 10 letters taken from the string so
that both stand somewhere and k 1 to 1000, all first, then answers each
50 times by the ★ arm in all five languages, each answer's length and
last index folded into the checksum. The C twin compares with `memcmp`
and points a and b into the string. Every implementation prints `20
strings of 100000 letters, 50 rounds: checksum 25786639`.

BENCHTAB

## Verification

All five arms print the same output as `beautiful.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The four arms of my own checked clean as written: a slice compared to
a slice by `s[i..i + p.len()] == p[..]`, `text.windows(pb.len())`
taking `.into_iter()` before `enumerate().filter(..)`, a window
compared with `w == pb[..]`, `partition_point(|j| j < i - k)`, an
`if .. { 1 } else { 0 }` added in place, and the failure table's
`while q > 0 and p[i] != p[q]`. The harness passes string literals
straight to `ref String` parameters, and `"ab".repeat(50000)`.

LeetCode's Rust template took 26 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl`; `Vec<..>`
became `Vec[..]` and `vec![]` became `Vec.new()`; `as_bytes()` became
`bytes()`; `&&` became `and`; the `&` on `&s[i..i + a.len()]` went,
since a range index is already a view; `for &i in &va` became `for i in
ref va`; the `|&x|` lost its `&`; the `&String` parameters became `ref
String`, and the `s.clone()` arguments went with them, since a bare
`String` parameter borrows; `Solution::` took `.`. The tuple `let (a,
b) = (a.bytes(), b.bytes())` shadowing the parameters, `i as i32` and
the closing `.into_iter().map(|x| x as i64).collect()` passed as
written.
