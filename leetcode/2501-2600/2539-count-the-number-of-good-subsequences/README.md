# 2539. Count the Number of Good Subsequences

A subsequence of a string `s` is good if it is not empty
and every character in it occurs the same number of
times. Return the number of good subsequences of `s`,
modulo `10^9 + 7`. A subsequence is formed by deleting
some or no characters without changing the order of the
rest, so two subsequences that pick different positions
count separately even if they spell the same string.
Constraints: `1 <= s.length <= 10^4`, `s` consists of
only lowercase English letters.

```
s = "aabb"  ->  11
s = "leet"  ->  12
s = "abcd"  ->  15
```

In the first, of the `2^4` subsequences only the empty
one and the four that use both letters with unequal
frequencies (`aab`, `aab`, `abb`, `abb` by position) are
not good, leaving 11. In the second, `e` occurs twice
and `l`, `t` once each; the not-good ones are the empty
subsequence and the three that include both `e`s with a
single `l` or `t` or both, leaving 12. In the third
every letter occurs once, so every non-empty subsequence
has all frequencies equal to 1: `2^4 - 1 = 15`. Only the
letter frequencies of `s` matter, never their order: a
good subsequence with common frequency `k >= 1` picks,
for each letter occurring at least `k` times, either
nothing or exactly `k` of its copies, independently of
the other letters. No count is ever formed unreduced:
there are up to `2^10000` subsequences, so every arm
multiplies modulo `10^9 + 7` at each step, with both
factors below the modulus (`1 + C(cnt, k)` is at most the
modulus itself), so each product stays under about
`10^18`, inside `i64`. The empty string, outside the
stated constraints, answers `0` in all arms so the
harnesses can exercise it.

Each arm is `fn count_good_subsequences(s: Str) -> i64`
(the solution arm as `Solution.count_good_subsequences`;
the brute arm as `count_good_subsequences_brute`).

## Approaches

| file | mechanism |
|---|---|
| `good_subsequences.kara` ★ | count by letter frequency with factorials: for each common frequency `k = 1..max frequency`, prod over letters of `1 + C(cnt, k)` (skip the letter, or take exactly `k` copies), minus the empty choice, summed over `k`; binomials from factorials and inverse factorials modulo `10^9 + 7` precomputed to the largest letter frequency, the top inverse by one Fermat power. O(n + 26 * max frequency) |
| `good_subsequences_solution.kara` | the Solution template's arm: the same fix-`k` sum with no factorial tables -- each letter's binomial is carried from `k - 1` to `k` by `C(cnt, k) = C(cnt, k - 1) * (cnt - k + 1) / k`, the divisions done with modular inverses of `1..max frequency` from the linear recurrence `inv[i] = MOD - (MOD / i) * inv[MOD % i] mod MOD`, current binomials held in a 26-entry array beside the counts. O(n + 26 * max frequency) |
| `good_subsequences_brute.kara` | the definition literally: every non-empty subsequence by its bitmask over the positions (bits read off by repeated halving), its letter frequencies counted from scratch, good exactly when every occurring letter occurs the same number of times. No combinatorics, no tables. O(2^n * (n + 26)), harness keeps n <= 9 |
| `differential.kara` | the three arms against a take-count oracle (recurse over distinct letters choosing a take `0..count` for each, keep choices whose positive takes are all equal, weight by exact small binomials), seven more properties |

Probing notes: the one missing piece is modular
exponentiation sugar -- Kara has plain `pow` on `i64`
but no `pow_mod`, and the Fermat power for the inverse
factorial (`fact[max]^(MOD-2)`) cannot be formed
unreduced, so the star arm writes binary exponentiation
out by hand. Repro: `println((2).pow_mod(10,
1000000007));` fails `karac check` with `error[E0236]: no
method 'pow_mod' on type 'i64'`. Ledger row
B-2026-12-24-11 cites this gap. Everything else
idiomatic works as written: `s.bytes()` with
`counts[b - b'a'] += 1` into a `[0; 26]` array,
`counts.iter().max().unwrap_or(0)`, a `[1; 26]` array of
current binomials updated in place, `let mut fact:
Vec[i64] = [1];` grown by `push` and indexed by `i64`,
index assignment `inv_fact[max_freq] = ...` into a
zero-filled `Vec`, `"a".repeat(n)`, building strings by
`s.push((b'a' + (r % letters) as u8) as char)`, a
recursive oracle taking `counts: Vec[i64]` by value and
reusing it across recursive calls in a loop, and the
harness's `map`/`collect`/`join` shown line. No borrow
friction came up in any arm.

The three arms print the same 3 lines: the examples above,
a singleton, the empty string, `aa` and `aaa` (every
non-empty subsequence of one repeated letter is good),
`ab`, `aab`, `abc`, two letters twice each and three
times each, a lone `z`, ten distinct letters and ten
copies of one letter (both `2^10 - 1 = 1023`), `abca`,
`mississippi` and `banana` (`11 12 15 1 0 3 7 3 6 7 33 33
1 1023 1023 12 273 31`); every string of length 1..7 over
`{a, b, c}` (`big sweep: 3279 combos, 139503 good in all,
checksum 179160209`); and 2000 random cases from the LCG
(1..9 letters from the first 1..4 letters, so repeats and
a spread of frequencies are common) (`2000 random cases:
121258 good in all, checksum 613966857`). Every checksum
folds in the answer via `(check * 131 + got) %
1000000007`. `good_subsequences.py` mirrors the ★ arm,
and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
take-count oracle. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the take-count oracle |
| P2 | the answer always lands in `0..10^9 + 7` |
| P3 | reversing the string changes nothing (only frequencies matter) |
| P4 | one repeated letter: every non-empty subsequence is good, `2^n - 1` |
| P5 | all-distinct letters: likewise `2^n - 1` |
| P6 | appending a letter that does not occur adds exactly prod over old letters of `1 + count` (the new letter alone, plus it with any choice of one copy of each of a subset of the old letters) |
| P7 | appending any letter never lowers the count |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum 339530258,
16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 random cases from the LCG
(1..10000 letters each -- the constraint maximum -- 7..9922
as drawn, 861224 letters in all, drawn from the first
1..4 letters, so the largest letter frequency runs
3..9645 and the factorial tables and the `k` sweep are
exercised). Every implementation prints `200 random
cases: checksum 680279975`; that sink was verified
identical across the Kara, Rust, C and Python mirrors.
Generation is inside the timed region for every
implementation, so the numbers are as much about building
the workload from the LCG as about the counting itself.
BENCHTAB

Measured by hand under the build lock (load average about 3.3; mins in parentheses), medians of 5 runs after warmup, Python 3: Kara 42.7 ms (34.4), Rust 32.2 ms (24.7), C 25.6 ms (25.4), Python 1082 ms -- the factorial arm is within about 1.3x of Rust and 1.7x of C on this generation-heavy workload. The Go mirror is written but untested -- no Go toolchain on this machine.
