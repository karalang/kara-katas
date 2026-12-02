# lib/litesql

A binding to the system's SQLite 3 library over C FFI, written as a library
package other code imports, and a program that uses it the way an
application would.

- **The library** (`litesql/`, five modules and their tests). A
  `Connection` owns a database handle and closes it when dropped; a
  `Statement` owns a prepared statement and finalizes it when dropped.
  Values cross as `Value`, one of SQLite's five storage classes, and every
  failure SQLite reports comes back as an `Error` with its extended result
  code and message. `transaction` runs a function inside `BEGIN` and
  commits on `Ok` or rolls back on `Err`.
  - `ffi.kara`: the C API, as much of it as the library uses, with
    `sqlite3` and `sqlite3_stmt` as opaque types. `error.kara`: `Error`,
    `Result[T]` and the error SQLite holds for a handle. `value.kara`:
    `Value`, its `From` conversions and its SQL-literal `Display`.
    `stmt.kara`: binding, stepping, columns and rows. `conn.kara`: open,
    `execute_batch`, `prepare`, `execute`, `query`, `query_one` and
    `transaction`.
  - `kara.toml`'s `[link]` table names `sqlite3`, and a program that
    depends on litesql links it through that table.
- **The tests** (`litesql/src/*_test.kara`, 10 `test` blocks): `karac test`
  in `litesql/` runs them. They were Rust's `#[cfg(test)] mod tests` in
  each module of the draft, and `karac fix` moved them.
- **The program** (`litesql_demo/`, a package depending on `../litesql` by
  path). It makes a schema with constraints, inserts through a prepared
  statement run again and again (three inserts break a constraint), runs
  three transfers as transactions (one committed, two rolled back), reads
  NULLs, reals and blobs back with their storage classes, provokes the
  errors SQLite reports for bad SQL, a missing table and a bad bind index,
  then reopens the file and finds everything committed.

The mirror `litesql_demo.py` is the same binding through Python's `ctypes`
and the same program; it wrote `expected.out`. It needs libsqlite3, as the
app does.

Written 2026-12-02 by the real-world apps thread.

## How it is checked

A package is more than one corpus entry holds, so the corpus extract skips
this app (`package` in `app.toml`) and the kara repo pins it instead:
`tests/mir_litesql_package.rs` runs a copy of both packages
(`tests/fixtures/litesql/`) and checks

- the program's output against `expected.out` under `karac run --interp`
  (the MIR interpreter), `karac run` (the JIT) and a `karac build` binary,
  each at `KARAC_THREADS=1` and `4`;
- a build linked with the AddressSanitizer runtime (`KARAC_LINK_ARGS=
  -fsanitize=address`), which reports no leak and no bad free across every
  C call the program makes;
- the library's 10 tests on both `karac test` executors;
- that both packages check with no error.

Every one of those skips, saying so, where libsqlite3 cannot be linked.
`tests/litesql_mend_rows_2026_12_02.rs` also mends a copy of `orig/` with
`karac fix` and compares the result with the fixtures file by file.

## From orig/ to litesql/ and litesql_demo/

`orig/` is the draft, written as a Rust crate over `std::os::raw` and
`extern "C"` (`orig/litesql/src/*.kara` are the `.rs` files as they
compiled and passed `cargo test` under rustc against the system SQLite, and
`orig/litesql_demo` is the program, whose output matched the mirror).
`karac fix` alone turned it into `litesql/` and `litesql_demo/`, run until
it found nothing more, with no hand edit. That took these compiler fixes,
each with its row:

- `B-2026-12-02-241`: a module-level constant's path is an equality pattern
  (`match rc { ffi.SQLITE_ROW => .. }`).
- `B-2026-12-02-242`: `pub type Result[T] = Result[T, Error];` may reuse the
  outer name it narrows.
- `B-2026-12-02-243`: `Vec.copy_from_raw` (for `slice::from_raw_parts(..).to_vec()`)
  and `CStr.to_string_lossy`.
- `B-2026-12-02-244`: fixes for C type names (`c_int` is `i32`), `#[link(name)]`
  (moved into `kara.toml`'s `[link]`), `extern "C"` without `unsafe`, empty
  structs as opaque types, and `from_raw_parts`.
- `B-2026-12-02-245`: Rust's closure bound `where F: FnOnce(&Connection) -> ..`
  and a `Display` whose match arms `write!`.
- `B-2026-12-02-246`: `CString::new(s)`, `&mut db` for a `*mut *mut` out-pointer,
  and a `*mut u8` handed to `CStr.from_ptr`.
- `B-2026-12-02-247`: `Some(s)` from a `String` payload into an `Option[Str]`.
- `B-2026-12-02-248`: a module fixed while another file did not parse yet kept a
  wrong `with` clause and lost match arms.
- `B-2026-12-02-249`: a test companion's import counted as a module cycle.
- `B-2026-12-02-250`: a test companion did not see its sibling's `Result`
  alias.
- `B-2026-12-02-251`: `Value.from("lit")` picked `From[i64]`.
- `B-2026-12-02-252`: an empty blob's pointer was null in a built program, so it
  was stored as NULL.
- `B-2026-12-02-253`: `to_cstring` on a `Str` did not compile.
- `B-2026-12-02-254`: a dependency's `[link]` table was ignored.
- `B-2026-12-02-255`: the interpreter could not pass pointer out-parameters, C
  addresses or empty buffers.

Two things in the Rust draft were written differently from first intent,
each because Kāra has no form for it:

- `last_error` lives in `error.rs`, not `conn.rs`. Rust allows a cycle
  between the modules of a crate, and the first draft had one (`conn`
  prepares `Statement`s, `stmt` reported errors through `conn`'s
  `last_error`); Kāra refuses a module cycle (E0223), so the draft is
  written without it.
- `kara.toml` sets `public_effects = "inferred"`. The C functions are
  declared with no effects, which means every effect, and an effect on `*`
  has no `with` clause that can name it, so under the default (declared)
  policy no public function that calls C could be declared at all. Inferred
  effects are a prototyping policy; the idiomatic version declares the
  extern functions' effects and the public API's clauses.

Two small gaps are left on record here with no row:

- Under the declared policy, a public method calling an extern function
  gets two E0400s from the one call: the one that matters, that an extern
  with no `with` clause has every effect, and a second asking for `with
  blocks`, which is followable but beside the point while the first stands.
- Where `karac fix` deletes an import line it can leave two blank lines
  (`error.kara`, `stmt.kara`).
