# 2573. Find the String with LCP

You are given an `n x n` matrix `lcp` where `lcp[i][j]`
is the length of the longest common prefix of the
suffixes of some string `word` starting at `i` and `j`.
Return the lexicographically smallest lowercase string
`word` of length `n` whose LCP matrix is the given one,
or the empty string if no such string exists.
Constraints: `1 <= n <= 1000`,
`0 <= lcp[i][j] <= n`.

```
lcp = [[4,0,2,0],[0,3,0,1],[2,0,2,0],[0,1,0,1]]  ->  "abab"
lcp = [[4,3,2,1],[3,3,2,1],[2,2,2,1],[1,1,1,1]]  ->  "aaaa"
lcp = [[4,3,2,1],[3,3,2,1],[2,2,2,1],[1,1,1,3]]  ->  ""
```

The third differs from the second only in the last
diagonal entry: a suffix of length 1 has LCP 1 with
itself, never 3. The key observation is that a positive
entry says the two suffixes share a first letter, so
`word[i] == word[j]`, and a zero entry says the letters
differ. Equality of letters is therefore read straight
off the matrix, and the lexicographically smallest
string names the equality classes `a`, `b`, `c`, ... in
the order their first member appears -- distinct
classes must take distinct letters, and no smaller
letter is ever available for a new class. More than 26
classes, or any entry the candidate string cannot
reproduce, answers `""`. Every arm verifies its
candidate by recomputing the LCP matrix and comparing
entry by entry, so asymmetry, a wrong diagonal, an
overstated common prefix and non-transitive equality
are all rejected however the assignment went. The empty
matrix and any non-square one answer `""` in all arms,
outside the stated constraints, so the harnesses can
exercise them. The harness folds each answer into its
checksums by length first, then each letter as 1..26,
via `(check * 131 + got) % 1000000007`, and prints `""`
as `-` in the shown line.

Each arm is `fn find_the_string(lcp: Vec[Vec[i64]]) ->
String` (the solution arm as `Solution.find_the_string`;
the brute arm as `find_the_string_brute`).

## Approaches

| file | mechanism |
|---|---|
| `lcp_string.kara` ★ | greedy assignment: scanning left to right, a position not already forced takes the smallest unused letter, propagated at once to every later position joined by a positive entry; a propagation meeting a different letter, or a 27th class, answers `""`; then verify by recomputing the matrix with the suffix DP (equal letters extend the diagonal below-right, different letters give 0). O(n^2) |
| `lcp_string_solution.kara` | the Solution template's arm: union-find over the positions, unioning every pair joined by a positive entry, classes named in first-appearance order afterwards; same DP verification. O(n^2 alpha(n)) |
| `lcp_string_brute.kara` | backtracking over a small alphabet: positions filled left to right trying only letters already used plus the smallest unused one (the lexicographically smallest naming of any equality pattern has that restricted-growth form, so nothing smaller is lost), a letter pruned when it contradicts an earlier position's zero/positive entry, a full assignment accepted only when its recomputed matrix matches. Exponential worst case, harness keeps n <= 8 |
| `differential.kara` | the three arms against an exhaustive canonical-enumeration oracle (below), seven more properties |

Probing notes: the idiomatic forms all work as written --
`Vec.filled(n, -1)` for the codes, `(0..n).collect()`
for the union-find parent, `ref Vec[Vec[i64]]` helper
parameters called with the bare value, swapping the two
DP rows by moving them through a temporary,
`String.new()` with `s.push((b'a' + code as u8) as
char)`, recursion threading `mut ref Vec[i64]` codes and
answer in the brute arm, `String` equality in the
differential's tally, and `i.max(j)` in its bound check.
Two checker warnings shaped the final code, both
helpfully specific: `(b - b'a') as i64` in the checksum
fold drew `warning[lossless_cast]` because a `u8` widens
to `i64` implicitly, so the cast is gone; and the
differential's first draft cloned the matrix and the
answers for every call, which drew `redundant_clone`
warnings naming the reason -- a bare parameter borrows,
so the clones were pure copies and are gone too. No
feature gap found; nothing here needs a ledger row. The
harness cases stay at n <= 8, so the 27th-class path is
not exercised by them; a scratch harness with diagonal
matrices confirmed all three arms answer the full
alphabet at n = 26 and `""` at n = 27.

The three arms print the same 3 lines: the three
examples above, `[[1]]`, the wrong diagonals `[[0]]` and
`[[2]]`, `aa` and `ab`, `aaa`, `abc` and `aba`, an
asymmetric matrix, an overstated `[[2,2],[2,1]]`, a
non-transitive equality chain, the empty matrix, a
1x2 and a ragged matrix, a negative entry, `abcd`,
`abcabc` and `aabaab` (`abab aaaa - a - - aa ab aaa abc
aba - - - - - - - abcd abcabc aabaab`); every matrix of
size 1..3 with entries in 0..n -- 262227 cases, of which
exactly the 8 partition matrices of a 1-, 2- or 3-letter
string are valid (`big sweep: 262227 combos, 8 nonempty,
20 letters in all, checksum 129624328`); and 2000 random
cases from the LCG (n = 1..8; valid matrices from random
strings over 1..4 and over 1..8 letters, one-entry
perturbations of valid matrices, and fully random
matrices) (`2000 random cases: 1110 nonempty, 4726
letters in all, checksum 860174516`). `lcp_string.py`
mirrors the ★ arm, and its output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and
an exhaustive oracle: it enumerates every
restricted-growth string (each position takes a letter
already used or the smallest unused one) in
lexicographic order, with no pruning from the matrix,
and accepts the first whose LCP matrix -- recomputed by
walking each pair of suffixes letter by letter, no DP
-- matches the input. Any answer can be renamed to
restricted-growth form without growing it, so the
enumeration misses nothing, and finding no match proves
no string exists. 1500 random cases from the harness
recipe.

| | property |
|---|---|
| P1 | the three arms equal the exhaustive oracle |
| P2 | a nonempty answer really has this LCP matrix, by the naive suffix walk |
| P3 | the answer is canonically named, first occurrences a, b, c, ... with no gaps |
| P4 | the answer is `""` or a full length-n string |
| P5 | transposing the matrix changes nothing |
| P6 | a nonempty answer only for a matrix meeting the diagonal, symmetry and bound conditions |
| P7 | dropping the first row and column leaves the LCP matrix of the answer's suffix, renamed |
| P8 | the arms agree |

All 16,500 checks pass: `1500 cases: checksum
142236282, 16500 checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 40 random cases from the LCG
(a string of length 128..512 over 4 letters, its LCP
matrix built from the string and then solved, 4926905
matrix entries in all). Every implementation prints
`40 random cases: checksum 455339874`; that sink was
verified identical across the Kara, Rust, C and Python
mirrors. Generation is inside the timed region for every
implementation, and building the matrix is the same
O(n^2) work as solving it, so the numbers are as much
about the matrix construction as about the arm itself.
BENCHTAB

Measured by hand under the build lock (load average
about 1.8; mins in parentheses), whole-process medians
of 5 runs after warmup, Python 3 runs: Kara 20.6 ms
(20.2), Rust 22.0 ms (21.8), C 20.9 ms (20.5), Python
1040.4 ms -- the three compiled implementations are
within noise of each other on this matrix-bound
workload, Kara nominally fastest at the median. The Go
mirror is written but untested -- no Go toolchain on
this machine.
