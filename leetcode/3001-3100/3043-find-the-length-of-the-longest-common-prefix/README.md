# 3043. Find the Length of the Longest Common Prefix

You are given two arrays with positive integers `arr1` and `arr2`.

A **prefix** of a positive integer is an integer formed by one or more
of its digits, starting from its **leftmost** digit. For example, `123`
is a prefix of the integer `12345`, while `234` is **not**.

A **common prefix** of two integers `a` and `b` is an integer `c`, such
that `c` is a prefix of both `a` and `b`. For example, `5655359` and
`56554` have common prefixes `565` and `5655` while `1223` and `43456`
**do not** have a common prefix.

You need to find the length of the **longest common prefix** between
all pairs of integers `(x, y)` such that `x` belongs to `arr1` and `y`
belongs to `arr2`.

Return *the length of the **longest** common prefix among all pairs*.
*If no common prefix exists among them*, *return* `0`.

```
arr1 = [1, 10, 100], arr2 = [1000]  ->  3
arr1 = [1, 2, 3], arr2 = [4, 4, 4]  ->  0
```

**Constraints:** `1 <= arr1.length, arr2.length <= 5 * 10^4`; `1 <=
arr1[i], arr2[i] <= 10^8`.

## Approaches

| file | mechanism |
|---|---|
| `prefix.kara` ★ | every prefix of every number in `arr1` put in a `Set[i64]`, each made by dropping the last digit with `/= 10`, then every number in `arr2` cut down a digit at a time until it is in the set. O((n + m) d) |
| `prefix_trie.kara` | a trie of digits, a `struct` holding a `Vec[Array[i64, 10]]` of children: `arr1` walked in, then each number of `arr2` walked down as far as it goes. O((n + m) d) |
| `prefix_text.kara` | the numbers as text: every leading slice of `arr1`'s numbers in a `Set[String]`, then each number of `arr2` tried longest slice first, stopping at the best so far. O((n + m) d^2) |
| `prefix_sorted.kara` | both sides written out, tagged with their side and sorted together; a prefix two strings share is shared by everything sorted between them, so the answer is met between neighbours from different sides, found with `windows(2)`, `filter`, `zip` and `take_while`. O((n + m) log(n + m) d) |
| `prefix_solution.kara` | a Rust solution as LeetCode's Rust users write it: `HashSet<i32>` of `arr1`'s prefixes, `y /= 10` while `!set.contains(&y)`, the length `y.to_string().len() as i32`, carried to Kāra by `karac fix` |
| `differential.kara` | the five arms against the statement read literally, six properties |

Every arm prints the same 3 lines: LeetCode's two examples; two cases
of 50000 numbers a side, LeetCode's most, sharing no first digit and
then all 8; then a sum and a checksum over 20000 random pairs of lists
of 1 to 50 numbers of 1 to 2, 5 or 8 digits from the first 1, 2 or 3
of 1 to 9. `prefix.py` mirrors the ★ arm and its output is
byte-identical.

```
3 0
0 8
20000 random pairs: length sum 78965, checksum 807535824
```

## Differential

`differential.kara` holds copies of the five arms and the statement
read literally: every pair of a number from `arr1` and one from `arr2`
written out in digits, the digits compared from the front until they
differ, and the longest such run kept. It draws 2000 random pairs of
lists of 1 to 8 numbers of 1 to 5 digits from the first 1, 2 or 3 of 1
to 9, all before any arm answers.

| | property |
|---|---|
| P1 | the answer is the literal reading's |
| P2 | the two arrays swapped: the same answer |
| P3 | a 9 written in front of every number: the answer plus one |
| P4 | `arr2`'s first number added to `arr1`: the larger of the answer and that number's digit count |
| P5 | 0 <= the answer <= the most digits of a number on either side, and 0 exactly when no first digit is on both sides |
| P6 | each arm agrees with at least three of the other four |

The differential prints `2000 pairs, length sum 5288: checksum
154706804, 60000 checks over 5 arms: 0 failures` under every lane in
Verification, and a Python reading over the same lists, with
`os.path.commonprefix` on the digits, gives the same sum and checksum.
On a failure it prints the first ten and then the count by property.

## Mutation testing

Ten edits to the differential, two to each arm, each run under `karac
__mir-run` and `karac __mir-llvm-run`. All ten are killed, each the same
way under both backends.

| # | mutation | failures by property |
|---|---|---|
| M1 | ★: only arr1's whole numbers kept, no shorter prefixes | P1 700, P2 920, P3 431, P5 367, P6 700 |
| M2 | ★: a digit too few counted | P1 1936, P3 64, P4 1435, P5 393, P6 1936 |
| M3 | trie: the walk one step deeper than it matched | P1 1138, P2 937, P4 79, P5 64, P6 1138 |
| M4 | trie: digits walked last first | P1 662, P3 1208, P5 93, P6 662 |
| M5 | text: the whole number never tried | P1 862, P2 937, P4 1172, P5 96, P6 862 |
| M6 | text: arr1's last digit never kept | P1 815, P2 937, P4 1040, P5 83, P6 815 |
| M7 | sorted: neighbours from the same side compared too | P1 736, P5 45, P6 736 |
| M8 | sorted: the numbers sorted by value, not as text | P1 550, P5 199, P6 550 |
| M9 | solution: the first match of arr2 taken, not the longest | P1 803, P2 900, P3 187, P4 18, P6 803 |
| M10 | solution: arr2 cut down while it is in the set | P1 1960, P2 1247, P3 582, P4 986, P5 646, P6 1960 |

## Benchmarks

The bench draws 10 cases of 50000 numbers a side, LeetCode's most, of
5 to 8 digits from 1 to 9, all first, then answers each 5 times by the
★ arm in all five languages, every answer folded into the checksum.
The C twin keeps its set in an open addressing table cleared for every
case. Every implementation prints `10 cases of 50000 numbers a side, 5
rounds: checksum 143272335`.

BENCHTAB

## Verification

All five arms print the same output as `prefix.py` under `karac
__mir-run` (the v2 MIR interpreter), `karac __mir-llvm-run`, and `karac
__mir-llvm-asan` (AddressSanitizer and LeakSanitizer) with no error.
`karac run` and a `karac build` binary print the same output for them,
the differential and the bench. `karac check` reports nothing on any of
them, and `karac fix` has nothing left to change. Checked at kara
`a57395b39`.

## Writing it

The text arm checked clean as written. The ★ arm's loop first read
`while p > 0 and !prefixes.contains(p)`; the check refused the `!`
(E0001, `not` for a bool) and `karac fix` wrote `not`. The trie's
`insert` took `mut self`, refused the same way and fixed to `mut ref
self`, and its `vec![[0; 10]]` became the literal `[[0; 10]]`. The
sorted arm chained `filter` straight onto `windows(2)`, which gives a
`Vec`; the check named the missing `.into_iter()` (E0236) and the fix
added it. In the differential, `10.pow(digits)` with an `i64` exponent
was refused (E0200, `pow` takes a `u32`); `karac fix` wrote
`10.pow((digits_in(*x)) as u32)`, a pair of parentheses more than it
needs, and the differential keeps `digits_in(*x) as u32`.

LeetCode's Rust template took 30 `karac fix` edits in one run, the
wrapper included: `struct Solution {}` came for the `impl` and the
`use std::collections::HashSet` went, `HashSet::new()` becoming
`Set.new()`; `Vec<..>` became `Vec[..]`; each `for mut x in arr1`
became `for x in arr1` with `let mut x = x;` inside; `ans` gained `:
i32`; `&&` became `and` and `!` became `not`; `&y` and the `|&x|`s lost
their `&`; the `&Vec<i64>` parameters became `ref Vec[i64]`, and
`Solution::` took `.`, the final `as i64` gone as a widening the
compiler does itself. `y.to_string().len() as i32` passed as written.
