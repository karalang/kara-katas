# lib/kvlog

An embedded key-value store, written as a library package other code
imports, and a program that uses it the way an application would and then
crashes it on purpose.

- **The library** (`kvlog/`, five modules and their tests). Keys are
  strings and values bytes. Every write appends a checksummed record to a
  write-ahead log and syncs it before returning: a put, a delete, or a batch
  of them that lands whole or not at all. `compact` writes the whole map to
  `snapshot.tmp`, syncs it, renames it over `snapshot` and empties the log.
  Opening a store recovers it: it removes an unfinished `snapshot.tmp`,
  loads the snapshot, replays every whole record of the log whose sequence
  number is past the snapshot's, and cuts the log at the first torn or
  damaged record. `Recovery` says what it found. The pub API declares its
  effects (`Db.open ... with blocks reads(FileSystem) writes(FileSystem)`),
  and `karac fix` wrote each declaration.
  - `crc.kara`: CRC-32 (IEEE), table-driven. `record.kara`: the record
    format (`crc u32 | len u32 | seq u64 | kind u8 | ..`) and its decoder,
    which names what is wrong (truncated, checksum, unknown kind, a key
    that is not UTF-8). `wal.kara`: append with sync, replay, truncate.
    `snapshot.kara`: the snapshot file and its atomic replace.
    `db.kara`: the store, its stats and its recovery report.
- **The tests** (`kvlog/src/*_test.kara`, 12 `test` blocks): `karac test` in
  `kvlog/` runs them. They were Rust's `#[cfg(test)] mod tests` in each
  module of the draft, and `karac fix` moved them.
- **The program** (`kvlog_demo/`, a package depending on `../kvlog` by
  path). It writes, deletes and batches, reopens, then cuts the last write
  short, flips a bit in the third record, leaves half a snapshot behind a
  compaction that died before its rename, and puts the log back behind one
  that died before emptying it. Each reopen prints what recovery found.

The mirror `kvlog_demo.py` is the same store (log and snapshot formats,
recovery rules) and the same crash script in plain Python; it wrote
`expected.out`.

Written 2026-11-27 by the real-world apps thread.

## How it is checked

A package is more than one corpus entry holds, so the corpus extract skips
this app (`package` in `app.toml`) and the kara repo pins it instead:
`tests/mir_kvlog_package.rs` runs a copy of both packages
(`tests/fixtures/kvlog/`) and checks

- the program's output against `expected.out` under `karac run --interp`
  (the MIR interpreter), `karac run` (the JIT) and a `karac build` binary,
  each at `KARAC_THREADS=1` and `4`;
- a build linked with the AddressSanitizer runtime (`KARAC_LINK_ARGS=
  -fsanitize=address`, so its allocator and LeakSanitizer; the code is not
  instrumented), which reports nothing over the whole crash script;
- the library's 12 tests on both `karac test` executors.

The single-file corpus lanes (`__mir-llvm-asan` among them) cannot read a
package with a dependency.

## From orig/ to kvlog/ and kvlog_demo/

`orig/` is the draft, written as a Rust crate (`orig/kvlog/src/*.kara` are
the `.rs` files as they compiled and passed `cargo test` under rustc, and
`orig/kvlog_demo` is the program, whose output matched the mirror). `karac
fix` alone turned it into `kvlog/` and `kvlog_demo/`: one run on each
package, no hand edit. That took these compiler fixes, each with its row:

- `B-2026-11-27-90`: a `Display` built from several `write!(f, ..)?` calls
  becomes a `String` builder.
- `B-2026-11-27-91`: `mod x;` lines, `crate::` paths and `{self, ..}`
  imports.
- `B-2026-11-27-92`: Rust's inline test module moves to the file's
  `_test.kara` as `test` blocks.
- `B-2026-11-27-93`: package fixes found in test files, kept across renames,
  and settled in one run.
- `B-2026-11-27-94`: `std::io` / `std::fs` spellings (`io::Result`,
  `io::ErrorKind`, `fs::read`, `fs::write` of bytes, `OpenOptions::new`,
  `Path::new(p).exists()`, `e.kind()`), and `IoError` equality.
- `B-2026-11-27-95`: `SortedMap.range_from` for Rust's `range(key..)` prefix
  scan over `String` keys.
- `B-2026-11-27-96`: a closure with a tuple parameter was made `OnceFn`.
- `B-2026-11-27-97`: a same-type cast and `Metadata.len()`.
- `B-2026-11-27-98`: a byte-string constant at `Slice[u8]` passed check and
  failed to lower.

The log's size is read with the open file's `file.metadata()`, which
`File` gained by `B-2026-11-27-99`; until then the draft read
`fs::metadata(path)`.

Two things in the Rust draft were written differently from first intent:

- The tests make their stores in relative directories
  (`kvlog-test-db-<name>`), not under `std::env::temp_dir()` with the
  process id: the library had neither when the app was written
  (`B-2026-11-27-100`, fixed since).
- The demo prints `"{}"` where it first had `{:?}` for a string: `{:?}` is
  Rust's Debug form, which Kāra reserves, so `karac fix` gives it no edit by
  ruling (B-2026-11-20-18).
