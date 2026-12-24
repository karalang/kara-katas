# 3484. Design Spreadsheet

A spreadsheet has 26 columns named `A` to `Z` and a
given number of rows. Each cell holds an integer,
initially `0`. Implement `Spreadsheet`:

- `Spreadsheet(rows)` initializes a sheet with the
  given number of rows; every cell is `0`.
- `setCell(cell, value)` sets the named cell, like
  `"A1"`, to `value`.
- `resetCell(cell)` resets the named cell to `0`.
- `getValue(formula)` evaluates a formula of the
  form `"=X+Y"`, where `X` and `Y` are each either a
  cell reference or a nonnegative integer, and
  returns the sum. An unset cell counts as `0`.

Constraints: `1 <= rows <= 1000`; cell values and
formula constants are in `0..10^5`; cell references
name a column `A`..`Z` and a row within the sheet;
at most `10^4` calls in total.

```
Spreadsheet(3)
getValue("=5+7")     ->  12
setCell("A1", 10)
getValue("=A1+6")    ->  16
setCell("B2", 15)
getValue("=A1+B2")   ->  25
resetCell("A1")
getValue("=A1+B2")   ->  15
```

The design question is only where the truth lives:
a sparse map that never materialises an unset cell,
a dense grid that materialises all of them, or a
log that never forgets a write. The arms are total
outside the stated guarantees in the ways the
harnesses exercise: resetting an unset cell is a
no-op, overwriting replaces, and setting `0` reads
exactly like unset.

Each arm is a struct with `new(rows)`,
`set_cell(mut ref self, cell: String, value: i64)`,
`reset_cell(mut ref self, cell: String)` and
`get_value(self, formula: String) -> i64` -- the
star arm as `Spreadsheet`, the solution arm as
`SolutionSpreadsheet` and the brute as
`SpreadsheetBrute`, so the differential can hold
all three at once.

## Approaches

| file | mechanism |
|---|---|
| `design_spreadsheet.kara` ★ | sparse `Map[String, i64]` keyed by cell name, holding only set cells: unset is absent and reads `0` through `get(...).unwrap_or(0)`, `reset_cell` removes the entry (idempotent, and a no-op on unset cells, for free), and `get_value` splits the formula body on `+`, looking cell operands up by name and parsing constant operands. `rows` is kept for API parity, never consulted. set/reset/get O(1) expected, space O(set cells) |
| `design_spreadsheet_solution.kara` | dense grid `Vec[Vec[i64]]`, one `Vec.filled(rows, 0)` column vector per letter, so every cell exists from the start: names parse to `(column, row)` indices (letter byte minus 65, the rest parsed as the 1-based row) and set/reset/lookup are direct `grid[col][row - 1]` indexing. set/reset/get O(1), space O(26 * rows) paid in `new` |
| `design_spreadsheet_brute.kara` | append-only event log `Vec[(String, i64)]`: `set_cell` pushes `(cell, value)`, `reset_cell` pushes `(cell, 0)`, nothing is removed or rewritten, and a cell's value is the most recent event naming it, found by reverse scan, or `0` when none does -- unset, reset and set-to-zero are the same answer by construction. set/reset O(1) amortized, get O(log length) per cell operand |
| `differential.kara` | the three arms against a literal oracle (append-only event list read by forward scan keeping the last match, formula split by scanning its bytes for `+` by hand), fourteen properties |

Probing notes. The `mut ref self` receiver works as
written in all three arms, and `get_value(self, ...)`
borrows the sheet: repeated calls, and mutation
between them, need no `ref` annotation. One
ownership correction, documented rather than
worked around silently: the signature keeps
LeetCode's shape `set_cell(mut ref self, cell:
String, value: i64)`, but a bare `String` parameter
borrows, so storing the key takes `cell.clone()` --
handing the parameter itself to `Map.insert` (or
pushing it onto the brute's log) is
`error[E0200]: cannot give away parameter 'cell': a
bare parameter borrows (core-semantics §4.1), and an
owned 'String' is wanted here. Take it by value
with 'cell: own String', or hand on a copy with
'.clone()'`. Everything else probed worked as
written: `Map[String, i64]` with `insert`/`remove`
taking the borrowed name and
`get(part.to_string()).unwrap_or(0)`,
`formula[1..formula.len()].split("+").collect()` as
`Vec[Str]`, operand dispatch on
`part.bytes()[0]` against 65..90, `i64.parse(part)`
and `i64.parse(cell[1..cell.len()])` for constants
and row numbers, `Vec.filled(rows, 0)` column
vectors with nested assignment
`grid[col][row - 1] = value`, tuple events
`events[i].0 == cell` in the reverse scan
`(0..events.len()).rev()`, and string concatenation
of a slice with an f-string. Cell names are built
by slicing the alphabet string,
`"ABC...Z"[col..col + 1].to_string() + f"{row}"`:
there is no `char.from_u32`
(`error[E0236]: no associated function 'from_u32' on
type 'char'; write 'char.try_from(n)', which takes
a 'u32' code point and returns a 'Result'`), and
while `char.try_from((65 + col) as u32).unwrap()`
and `(65 + col) as u8 as char` both work, the slice
needs no cast or unwrap. No feature gap found;
nothing here needs a ledger row.

The harness encodes a call sequence as ops
`(kind, x1, x2, x3, y1, y2, y3)`: kind 0 is
`set_cell(cell(x1, x2), x3)`, kind 1 is
`reset_cell(cell(x1, x2))`, and kind 2 is
`get_value("=X+Y")` with operands `(x1, x2, x3)`
and `(y1, y2, y3)`, each a cell when its first
field is 0 and a constant when it is 1. Every
`get_value` result folds into a checksum by
`(check * 131 + got) % 1000000007`, threaded
through the sequences.

The three arms print the same 3 lines: the public
example above plus the edges -- unset cells on both
sides, constants on both sides at the `100000`
bound, a cell added to itself, overwrite, reset,
resetting an unset cell, the last row of a 3-row
sheet, `Z1000` set and read beside an unset cell
and added to `A1` at the bound and reset on a
1000-row sheet, and constant-first versus
cell-first on a 1-row sheet -- space-joined
(`12 16 25 15 0 0 200000 200000 7 0 5 2 100000
99999 199999 0 0 6 6`); a big case, 10000
formula-generated calls on a 1000-row sheet (kind
by `i % 7`: four sets, one reset, two gets; cells
striding through columns `A`..`Z` and rows 1..50 so
the same cells are set, reset and read again and
again, values and constants up to `100000`), which
answers `big: 10000 ops, checksum 762214736`; and
200 random sequences from the LCG (seed 3484, rows
`1 + r % 50`, 50 calls each, kind uniform over
set/reset/get, seven draws per call, operands
independently cell-or-constant; values and
constants drawn modulo 100001 land in 0..32767
because the draw itself is below 32768, the
`100000` bound being covered by the fixed cases)
(`200 random sequences: checksum 706920569`).
`design_spreadsheet.py` mirrors the ★ arm and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms
and a literal oracle: an append-only list of
`(cell, value)` events (reset records `0`) read by
a forward scan that keeps the last match, with the
formula split by scanning its bytes for `+` by hand
-- no lookup direction or parsing route shared with
any arm. 1000 random sequences from the harness
recipe (rows 1..50, 50 calls), every `get_value`
compared across all three arms and the oracle, plus
a fixed property suite on a fresh sheet of one arm
per sequence, rotating through the arms.

| | property |
|---|---|
| P1 | every arm's `get_value` equals the oracle's |
| P2 | the arms agree with each other |
| P3 | the result is within `0..200000` |
| P4 | the swapped formula `=Y+X` answers the same, on the star arm and the oracle |
| P5 | a constant formula `=5+7` answers 12 whatever the sheet holds |
| P6 | unset cells read as 0 (`=A1+B1` on a fresh sheet) |
| P7 | set then get returns the value, on either side of the `+` |
| P8 | overwrite wins: the second set is the value read back |
| P9 | reset is idempotent, and resetting an unset cell is a no-op |
| P10 | reset leaves the neighbouring cell untouched |
| P11 | a cell added to itself doubles |
| P12 | `get_value` does not mutate: a repeated call answers the same and the oracle log has not grown |
| P13 | set-to-zero reads exactly like unset |
| P14 | the bottom-right cell `Z{rows}` at 100000 plus a 100000 constant answers 200000 |

All 162,434 checks pass: `1000 sequences: checksum
756756516, 162434 checks over 3 arms: 0 failures`.
The checksum folds in each oracle `get_value`
result as in the harness.

## Benchmarks

The bench drives one sheet of 1000 rows through
500000 calls generated from the LCG (seed 3484,
three draws per call: set 5/10 storing
`(ra * 3 + rb) % 100001`, reset 2/10, get 3/10
building a formula naming the drawn cell plus,
alternating by the kind draw, a constant
`(ra + rb) % 100001` or the transposed cell; the
cell is a uniform column and a row in 1..1000),
folding every `get_value` result into the checksum.
Every implementation prints `500000 ops: checksum
340356359`; that sink was verified identical across
the Kara, Rust, C and Python mirrors, and
`bench.sh` checks the compiled Kara sink against
the mirrors before timing. Generation is inside the
timed region for every implementation: cell names
and formula strings are built there and parsed back
by the arm, so the numbers are as much about string
building, hashing and parsing as about the map.
The C mirror stores the sheet as a dense static
grid indexed by the parsed `(column, row)` -- the
solution arm's mechanism rather than the star arm's
name-keyed map, since a hand-rolled string hash
would measure the hash table more than the
workload; the strings built, parsed and folded are
the same either way. The Go mirror is written but
untested -- no Go toolchain on this machine.

BENCHTAB

Measured by hand under the build lock (load about 2.1, sibling work on the same VM, so medians are soft), one warmup then medians of 5 whole-process runs (Python 3): Kara 150 ms, Rust 111 ms (106 ms overflow-checks), C 61 ms, Python 1.07 s. Sinks identical across Kara/Rust/C/Python; Go mirror untested, no Go toolchain.
