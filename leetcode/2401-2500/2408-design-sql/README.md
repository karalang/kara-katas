# 2408. Design SQL

You are given two arrays, `names` and `columns`, both of size
`n`. The `i`th table is represented by the name `names[i]` and
contains `columns[i]` number of columns.

Implement a class that supports the following operations:

- **Insert** a row in a specific table with an id assigned using
  an *auto-increment* method, where the id of the first inserted
  row is 1, and the id of each *new* row inserted into the same
  table is **one greater** than the id of the **last inserted**
  row, even if the last row was *removed*.
- **Remove** a row from a specific table. Removing a row **does
  not** affect the id of the next inserted row.
- **Select** a specific cell from any table and return its value.
- **Export** all rows from any table in csv format.

Implement the `SQL` class:

- `SQL(String[] names, int[] columns)` creates the `n` tables.
- `bool ins(String name, String[] row)` inserts `row` into the
  table `name` and returns `true`. If `row.length` does not match
  the expected number of columns, or `name` is not a valid table,
  returns `false` without any insertion.
- `void rmv(String name, int rowId)` removes the row `rowId` from
  the table `name`. If `name` is not a valid table or there is no
  row with id `rowId`, no removal is performed.
- `String sel(String name, int rowId, int columnId)` returns the
  value of the cell at the specified `rowId` and `columnId` in
  the table `name`. If `name` is not a valid table, or the cell
  `(rowId, columnId)` is invalid, returns `"<null>"`.
- `String[] exp(String name)` returns the rows present in the
  table `name`. If `name` is not a valid table, returns an empty
  array. Each row is represented as a string, with each cell
  value (including the row's id) separated by a `","`.

```
["SQL","ins","sel","ins","exp","rmv","sel","exp"]
[[["one","two","three"],[2,3,1]],["two",["first","second","third"]],
 ["two",1,3],["two",["fourth","fifth","sixth"]],["two"],["two",1],
 ["two",2,2],["two"]]
->  [null,true,"third",true,
     ["1,first,second,third","2,fourth,fifth,sixth"],null,"fifth",
     ["2,fourth,fifth,sixth"]]

["SQL","ins","sel","rmv","sel","ins","ins"]
[[["one","two","three"],[2,3,1]],["two",["first","second","third"]],
 ["two",1,3],["two",1],["two",1,2],["two",["fourth","fifth"]],
 ["two",["fourth","fifth","sixth"]]]
->  [null,true,"third",null,"<null>",false,true]
```

**Constraints:** `n == names.length == columns.length`;
`1 <= n <= 10^4`; `1 <= names[i].length, row[i].length,
name.length <= 10`, lowercase English letters; `1 <= columns[i]
<= 10`; `1 <= row.length <= 10`; all `names[i]` distinct; at
most `2000` calls to `ins` and `rmv`, `10^4` calls to `sel`,
and `500` calls to `exp`.

**Follow-up:** which approach would you choose if the table might
become sparse due to many deletions, and why? Consider the
impact on memory usage and performance.

The whole design turns on ids outliving rows. A failed insert
must consume no id, a removal must neither renumber the rows
after it nor free its id for the next insert, and each table
counts independently. The three arms keep that promise three
ways: the ★ arm makes the id the row's position and leaves an
empty tombstone where a row was removed, so the next id is the
list's length plus one and no counter exists to get wrong; the
solution arm stores the next id explicitly in a table struct
and drops removed rows from an id-keyed map, so a sparse table
holds only live rows (the follow-up's answer) at the price of
`exp` probing every id ever handed out; the brute arm stores
no counter and no index, recomputing the next id by scanning
every row ever inserted. Note the method names are the
statement's current `ins`/`rmv`/`sel`/`exp`, verified against
the public statement, not the longer `insertRow`/`deleteRow`/
`selectCell` names older copies of this problem use.

Each arm is a `Sql` struct with `new(names, columns)`,
`ins(name, row) -> bool`, `rmv(name, row_id)`,
`sel(name, row_id, column_id) -> String` and
`exp(name) -> Vec[String]`, driven by a `run` harness over an
operation sequence. An operation is `(kind, name, row, row_id,
column_id)` with kind 0/1/2/3 for ins/rmv/sel/exp, and answers
are encoded as the statement's outputs: `true`/`false`, `null`,
the cell or `<null>`, and `[row;row]` in csv form.

## Approaches

| file | mechanism |
|---|---|
| `sql.kara` ★ | `Map[String, Vec[Vec[String]]]` tables plus a `Map[String, i64]` of column counts; a row's id is its index + 1, removal leaves an empty tombstone row, failed inserts push nothing. ins/rmv/sel O(1) average, exp O(rows ever inserted) |
| `sql_solution.kara` | struct tables: a `Vec` of `Table` structs (name, columns, explicit `next_id`, live rows in `Map[i64, Vec[String]]`) scanned by name; removal drops the id from the map, so sparse tables stay small, and exp probes ids `1..next_id` |
| `sql_brute.kara` | literal vec scan: parallel schema lists and one flat log of every row ever inserted (name, id, cells, alive); every operation scans linearly and the next id is recomputed as the largest id in the log for that table + 1. O(log size) per operation |
| `differential.kara` | the three arms against a replay oracle that rebuilds the log from the operation history before every answer, seven more properties |

Probing notes: the one real idiomatic gap is the class name.
The statement's `SQL` cannot be written as a Kāra struct name:
`check` rejects it with "``SQL`` is Const-class but struct
names must be Type-class (PascalCase); consider renaming to
``Sql``", so every arm is `Sql` and the statement's name is
kept only in prose -- there is no silent workaround, the rename
is the workaround and it is named here. The method names
`ins`/`rmv`/`sel`/`exp` are all accepted as written. Two
ownership forms had to be spelled out rather than assumed:
`ins` takes its row as `row: own Vec[String]`, since a bare
parameter borrows and the row is stored, and `sel` binds the
stored row with `let row = ref self.tables[name][row_id - 1];`
-- both `let row = self.tables[name][row_id - 1];` and
`let ref row = ...` are rejected, the first as a move out of an
index, the second as the same move with the borrow in the wrong
place. Naming the brute arm's log entry `Entry` drew a
`prelude_shadow` warning, so it is `LoggedRow`. Everything else
is idiomatic as written: `Map.new()` with index assignment,
`contains_key` before indexing, `rows.remove(row_id)` on a map,
`for (i, row) in rows.iter().enumerate()`, nested string
literals like `["first", "second", "third"]` passed where a
`Vec[String]` is expected, tuple operations destructured in
`for (kind, name, row, row_id, column_id) in ops.iter()`, and
`row.join(",")` inside an f-string once the join is bound to a
name first.

The three arms print the same 6 lines: LeetCode's two examples
(`true third true [1,first,second,third;2,fourth,fifth,sixth]
null fifth [2,fourth,fifth,sixth]` and `true third null <null>
false true`); invalid tables, widths, ids and columns with id
reuse refused (`false false true null true <null> <null>
<null> <null> [2,c,d] [] [] null null [2,c,d]`); independent
ids per table with a double removal (`true true true [1,x;2,y]
[1,p,q] null null y true [1,p,q;2,r,s]`); every operation
sequence of length 0..5 over a six-operation alphabet on tables
`t` (2 columns) and `u` (1) -- a good insert, a wrong-width
insert, an insert into `u`, a removal of `t`'s row 1, a select
of it, and an export of `t` (`big sweep: 9331 combos, 44790
answers in all, checksum 14511438`); and 2000 random scripts
from the LCG (1..4 tables, 1..3 columns, 1..40 operations,
each operation drawing kind, table -- one past the last is the
unknown `zz` -- row width and one-letter cells, row id 0..6 and
column id 0..4 in that order, so invalid everything occurs)
(`2000 random cases: 41453 answers in all, checksum
610288902`). Every checksum folds each answer's characters in
via `(check * 131 + got) % 1000000007`, with a `+1` separator
fold after each answer. `sql.py` mirrors the ★ arm, and its
output is byte-identical.

## Differential

`differential.kara` holds copies of the three arms and the
replay oracle: no database is kept, only the operations so
far, and before each answer the whole history is replayed from
scratch into a flat log, recomputing ids as one more than the
largest seen and marking removals dead. 1500 random scripts
from the harness recipe.

| | property |
|---|---|
| P1 | the three arms equal the replay oracle |
| P2 | one answer per operation |
| P3 | prefixing every table name with `q` (unknown `zz` included) changes no answer |
| P4 | asking every sel/exp twice in a row answers it twice |
| P5 | the first half of a script answers as the prefix of the whole |
| P6 | appending exp/sel/ins on an unknown table answers `[]`, `<null>`, `false` and leaves the prefix alone |
| P7 | the arms agree |
| P8 | a no-op removal on an unknown table before every operation inserts a `null` and changes nothing else |

All 16,500 checks pass: `1500 cases: checksum 419102155, 16500
checks over 3 arms: 0 failures`.

## Benchmarks

The bench runs the ★ arm on 200 cases of 400 operations from
the LCG (eight tables `a`..`h` with 1..3 columns, each
operation drawing kind, table -- one past the last is the
unknown `zz` -- row width and one-letter cells, row id 0..15
and column id 0..4). Every implementation prints
`200 cases of 400 operations: checksum 629962437`.

BENCHTAB

Measured by hand under the build lock (load average about
1.1-1.6), medians of 15 runs: Kāra 25.2 ms (min 24.9 ms), Rust
21.3 ms (min 20.6 ms; 20.9 ms with overflow checks on), C
8.1 ms (min 7.9 ms; its tables are a fixed array scanned by
name and its rows are one-letter cells in fixed arrays with an
alive flag, where the others allocate a vector of strings per
row), and Python 358 ms (min 350 ms, median of 5). The Go
mirror is written but untested -- no Go toolchain on this
machine.
