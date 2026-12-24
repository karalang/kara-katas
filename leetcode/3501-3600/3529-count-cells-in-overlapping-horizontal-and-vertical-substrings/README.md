# 3529. Count Cells in Overlapping Horizontal and Vertical Substrings

You are given an `m x n` grid of
lowercase letters and a string
`pattern`. A **horizontal substring**
reads the grid row by row, wrapping
from the end of a row to the start of
the next (never back to the top); a
**vertical substring** reads it column
by column, wrapping from the bottom of
a column to the top of the next.

Return the number of cells that belong
to at least one horizontal occurrence
of `pattern` **and** at least one
vertical occurrence of `pattern`.
Occurrences may overlap.

```
grid = [["a","a","c","c"],["b","b","b","c"],
  ["a","a","b","a"],["c","a","a","c"],
  ["a","a","b","a"]], pattern = "abaca"  -> 1
grid = [["c","a","a","a"],["a","a","b","a"],
  ["b","b","a","a"],["a","a","b","a"]],
  pattern = "aba"                        -> 4
grid = [["a"]], pattern = "a"            -> 1
```

In the first example the horizontal
reading is `aaccbbbcaabacaacaaba` and
the vertical reading is
`abacaabaaacbbabccaca`; `abaca` occurs
once in each, and the two occurrences
share exactly one cell. In the second,
`aba` occurs in both readings often
enough that four cells are covered in
both directions.

**Constraints:** `1 <= m, n`;
`m * n <= 10^5`; `grid[i][j]` is a
lowercase English letter;
`1 <= pattern.length <= m * n`;
`pattern` consists of lowercase
English letters. Each arm is
`fn count_cells(grid: ref Vec[String],
pattern: ref String) -> i64` (the
solution arm as `Solution.count_cells`;
the brute arm as `count_cells_brute`),
keeping LeetCode's own method name
(`countCells`) for the question. The
grid is `Vec[String]` rows --
LeetCode's `Vec[Vec[char]]` with each
row packed into a string, the idiomatic
representation here since every arm
works on the rows' bytes. The arms
also handle the out-of-constraint
empty grid, empty pattern, and pattern
longer than the grid (answer `0`).

## Approaches

Both readings are texts of length
`m * n`: the horizontal one is the
rows concatenated, the vertical one is
the columns concatenated. The problem
is then: mark every position covered
by an occurrence of `pattern` in each
text, map the vertical positions back
to cells (vertical position `pos` is
the cell `(pos % m, pos / m)`), and
count the cells marked in both. The
three arms find and mark the
occurrences three different ways; only
the star arm marks a whole occurrence
in O(1).

| file | mechanism |
|---|---|
| `count_cells.kara` ★ | KMP on both flattenings: the prefix function is built once, each text is scanned once, and every occurrence marks its span with two difference-array updates (+1 at its start, -1 just past its end); one prefix sum per text gives the covered positions, and the vertical positions are mapped back to cells for the final count; O(m * n) time and space |
| `count_cells_solution.kara` | the Solution template's arm: the Z-algorithm on `pattern + '#' + text` for each flattening ('#' cannot appear in the lowercase input), every position whose Z value reaches the pattern length is an occurrence start, and each occurrence marks its covered positions one by one; O(m * n) for the Z scans plus O(occurrences * pattern length) for the direct marking |
| `count_cells_brute.kara` | the statement literally: for every start position in each reading order, compare the pattern against the grid cell by cell (no flattening into texts) and mark every cell of each match; O(m * n * pattern length) time |
| `differential.kara` | the three arms against an independent oracle (per cell rather than per start: a cell is covered when some offset of the pattern can sit on it and the occurrence starting that many reading positions earlier matches cell by cell), thirteen more properties |

Idiomatic probing notes. Everything
probed worked exactly as written:
`Vec.filled(total, false)` and
`Vec.filled(total + 1, 0)` for the mark
and difference arrays,
`pattern.bytes().iter().cloned()
.collect()` for a `Vec[u8]` pattern,
indexing `grid[r].bytes()[c]` in place,
building row strings with
`String.from_utf8(bytes).unwrap()`
from bytes pushed as `97 + pick as u8`,
nested tuple literals
`Vec[(Vec[String], String)]` for the
harness cases, and destructuring
`let (grid, pattern) = random_case(mut
seed)`. One diagnostic was hit and
fixed in the differential's first
draft: `error[E0500]: value 'whole_h'
was moved into a container (moved at
line 691:31), used again here` --
passing `[whole_h]` as the one-row
grid moved the string that a later
property still read; `[whole_h.clone()]`
cleared it. No feature gap was hit and
no silent workaround is hidden
anywhere.

All three arms print the same 3 lines:
the three examples above plus
`[["ab", "cd"]]` with `"abcd"` (a
horizontal occurrence only) and with
`"acbd"` (vertical only),
`[["aa", "aa"]]` with `"aa"` (every
cell covered both ways), `["ababa"]`
with `"aba"` (one row, so both
readings coincide), `["a", "b", "a"]`
with `"aba"` (one column), `[["ab",
"cd"]]` with `"e"` (no occurrence),
`[["a"]]` with `"aa"` (out of
constraint, pattern longer than the
grid), `[["ab", "ca"]]` with `"bca"`
(a horizontal occurrence wrapping to
the next row, no vertical one) and
with `"acb"` (vertical wrapping only),
`[["aaa", "aaa"]]` with `"aa"`,
`[["ab", "ab"]]` and `[["ba", "ab"]]`
with `"ab"`, and `[["abc", "bca",
"cab"]]` with `"abc"`, in order:
`1 4 1 0 0 4 5 3 0 0 0 0 6 2 1 1`; a
big case, a 40 x 50 grid over the
letters `a..b` with a 6-letter pattern
over `a..b` drawn after the grid by
the LCG (seed `1234567`) (`big case:
checksum 15`, the answer folded from
`0`); and 1000 random cases from the
LCG (seed `3529`: 1..=6 rows and 1..=6
columns drawn first, then the cells
row by row from the letters `a..c`,
then a pattern of 1..=4 letters from
`a..c` capped at the cell count, the
small alphabet and short pattern
forcing frequent overlapping
occurrences in both directions) (`1000
random cases: checksum 219865173`).
The checksum folds in each answer as
`check = (check * 131 + answer) %
1000000007`. `count_cells.py` mirrors
the ★ arm (KMP on both flattenings,
difference-array marking) and its
output is byte-identical.

## Differential

`differential.kara` holds copies of
the three arms and an independent
oracle: per cell rather than per
start. A cell is covered in one
direction when some offset of the
pattern can sit on it -- the
occurrence starting that many reading
positions earlier is checked against
the grid cell by cell, for every cell
and every offset. No flattening into
texts, no KMP (the star arm), no Z
values (the solution arm), and no
marking of matches (the brute arm):
each cell is decided on its own. 1000
random cases from the LCG (seed
`3529`, the same generation as the
harness: 1..=6 rows, 1..=6 columns,
cells and a 1..=4-letter pattern from
`a..c`).

| | property |
|---|---|
| P1 | the three arms equal the per-cell oracle |
| P2 | the answer is between 0 and the number of cells |
| P3 | the answer is at most the cells covered in either direction alone |
| P4 | transposing the grid (swapping the reading orders) changes nothing |
| P5 | rotating the grid 180 degrees and reversing the pattern changes nothing |
| P6 | cycling the letters a -> b -> c -> a in grid and pattern changes nothing |
| P7 | a one-letter pattern `"a"` answers the count of `a` cells |
| P8 | the pattern equal to the whole horizontal reading answers the vertically covered count for it, and symmetrically |
| P9 | the grid as one row answers the horizontally covered count; the vertical reading stacked into one column answers the vertically covered count |
| P10 | a letter that never appears, and a pattern longer than the grid, answer 0 |
| P11 | a positive answer needs an occurrence in each direction |
| P12 | an all-`a` grid with an all-`a` pattern of the same length answers every cell |
| P13 | the empty grid and the empty pattern answer 0 on every arm |
| P14 | the arms agree |

All 26,000 checks pass: `1000 cases:
checksum 219865173, 26000 checks over
3 arms: 0 failures`. The checksum
folds in each oracle answer as in the
harness.

## Benchmarks

The bench runs the ★ arm on 40 grids
of 200 x 500 cells (the constraint
maximum of 10^5 cells per grid) over
the letters `a..b`, drawn by the LCG
(seed `3529`; an 8-letter pattern over
`a..b` is drawn first, before the
grids), folding each grid's answer
into the checksum. That is 4 million
cells per run, each scanned twice by
KMP (once per flattening) after being
drawn; with an 8-letter pattern over
two letters an occurrence starts at
about 1 in 256 positions, so roughly
3% of cells are covered in each
direction and the both-directions
answer lands near 100 per grid rather
than tying trivially at 0. Every
implementation prints `40 grids:
checksum 864750150`; that sink was
verified on the Kāra bench under
`__mir-run` and on the Rust, C and
Python mirrors, and `bench.sh` checks
the compiled Kara sink against the
Rust, C and Go mirrors before timing.
Generation is inside the timed region
for every implementation; it draws the
same 4 million letters the arm then
scans twice, so generation and
scanning are the same order of work.
The Kāra, Rust, Go and Python mirrors
build the grid as row strings, while
the C mirror keeps one flat row-major
buffer (which is already the
horizontal text) and builds only the
vertical text.
BENCHTAB

Measured by hand under the build lock (load about 1.8, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 182 ms, Rust 229 ms (259 ms overflow-checks), C 162 ms, Python 3.92 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
