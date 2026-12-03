# lib/rv32

An emulator for the RISC-V RV32IM instruction set, written as a library
package other code imports, and a program that uses it the way a test
harness for a small kernel would.

- **The library** (`rv32/`, five modules and their tests). A `Cpu` runs a
  `Program` in a flat, little-endian `Memory` of 64 KiB until the program
  exits through an `ecall`, traps, or has retired a given number of
  instructions. Every instruction of RV32I and the M extension is decoded
  and run, with RISC-V's answers where Rust's integer operators would
  panic or differ: division by zero gives all ones, remainder by zero the
  dividend, `MIN / -1` the dividend, and a shift uses the low five bits of
  its amount. Two system calls are understood, `write` (64) to the
  program's standard output and `exit` (93).
  - `trap.kara`: `Trap`, why the processor stopped short of an instruction
    (an illegal word, a misaligned or out-of-range access, an unknown
    `ecall`, `ebreak`), and its `Display`. `mem.kara`: `Memory`, with
    naturally aligned loads and stores of 1, 2 and 4 bytes. `inst.kara`:
    `Op`, `Inst`, `decode` and a disassembler (`Display` for `Inst`, ABI
    register names). `cpu.kara`: `Cpu`, `Exit` and the ALU. `loader.kara`:
    `Program` and `load`, which places code at `CODE_BASE` (0x1000) and
    data at `DATA_BASE` (0x8000) and sets the stack pointer.
- **The tests** (`rv32/src/*_test.kara`, 9 `test` blocks): `karac test` in
  `rv32/` runs them. They were Rust's `#[cfg(test)] mod tests` in each
  module of the draft, and `karac fix` moved them.
- **The program** (`rv32_demo/`, a package depending on `../rv32` by path).
  It runs seven guest programs: `hello`; a sieve of the primes below 1000;
  CRC-32 of a string; a recursive `fib(20)`; the edge cases of the M
  extension's division and multiplication and of the shifts; a read past the end of
  memory, which traps; and an `exit(3)`. Then it runs the long guest cut
  short at 5,000 instructions, runs `hello` with one word overwritten by an
  illegal one, and disassembles the first 24 words of `fib`.
  `rv32_demo bench` runs only the long guest, `mix`, to its end: ten
  million rounds of an xorshift and a rotate, 120,000,115 instructions.

The guests are written in RV32IM assembly in `guests/guests.py`, and
`guests/asm.py` is the two-pass assembler that turns them into the tables
of `rv32_demo/src/guests.kara` (`python3 -I -B guests/guests.py` prints
the draft's `guests.kara` exactly).

The mirror `rv32_demo.py` is the same emulator and the same program in
plain Python; it wrote `expected.out`. The Rust draft (`orig/`, built as a
cargo workspace) prints the same bytes.

Written 2026-12-03 by the real-world apps thread.

## How it is checked

A package is more than one corpus entry holds, so the corpus extract skips
this app (`package` in `app.toml`) and the kara repo pins it instead:
`tests/mir_rv32_package.rs` runs a copy of both packages
(`tests/fixtures/rv32/`) and checks

- the program's output against `expected.out` under `karac run --interp`
  (the MIR interpreter), `karac run` (the JIT) and a `karac build` binary,
  each at `KARAC_THREADS=1` and `4`;
- a build linked with the AddressSanitizer runtime (`KARAC_LINK_ARGS=
  -fsanitize=address`), which reports no leak and no bad free;
- the library's 9 tests on both `karac test` executors;
- that both packages check with no error.

`tests/rv32_mend_rows_2026_12_03.rs` also mends a copy of `orig/` with
`karac fix` and compares the result with the fixtures file by file.

## The bench

`bench/bench.sh` times `rv32_demo bench` (the 120-million-instruction
guest) built by `karac build --release` with `KARAC_AUTO_PAR=0` (the
benches' release profile since 2026-12-03, BENCHMARKS.md), against the Rust
draft built by cargo in release with `overflow-checks = true`, since Kāra
checks integer overflow by default (BENCHMARKS.md). It first checks that
both print the same thing. Measured on the cloud container (x86-64, 4
cores, rustc 1.97.0), median of 7 runs at `KARAC_THREADS=1`, taken
before the switch, so the Kāra row is the plain build:

| build | wall | user |
|---|---|---|
| Kāra, `karac build` | 1.556 s | 1.551 s |
| Rust, release with overflow checks | 1.186 s | 1.168 s |

Kāra is 1.31 times Rust's time here. Two caveats: `karac build` targets
a portable x86-64-v2 CPU and rustc its default x86-64, and the emulator's
hot loop is one `match` over `Op` per instruction, so the number says more
about how each compiler lowers that dispatch than about either language.
These are container numbers, not the bench machine's.

Most of the gap is the plain build's `?` error trace, not the dispatch
(kara `B-2026-12-03-13`, with callgrind's frames). A later container
measured the plain build at 1.93 s, `karac build --release`, which strips
the trace, at 1.25 s, and Rust at 1.40 s. In the plain build each
successful `?` tests a global counter (five per guest instruction), and the
`alu` helper is not inlined. Both Kāra builds test the first `Op` arms one
by one before their jump table, where Rust uses one table for all 47.

## From orig/ to rv32/ and rv32_demo/

`orig/` is the draft, written as a Rust crate (`orig/rv32/src/*.kara` are
the `.rs` files as they compiled and passed `cargo test`, and
`orig/rv32_demo` is the program, whose output matched the mirror).
`karac fix` alone turned it into `rv32/` and `rv32_demo/`, run until it
found nothing more, with no hand edit. That took these compiler fixes, each
with its row:

- `B-2026-12-03-5`: a `//!` module doc in a package dropped the library's
  types for the whole package (`Range` was undefined).
- `B-2026-12-03-6`: Rust's `mod guests;` was deleted though the file names
  `guests::MIX_CODE`; it is now `import guests;` there.
- `B-2026-12-03-7`: `self.bytes[r].iter_mut()` with a bound `Range` was
  refused as a read-only view.
- `B-2026-12-03-8`: `a & ~1` with `a: u32` was typed as an `i64` (JALR's
  target).
- `B-2026-12-03-9`: `unreachable!` and `todo!` with format arguments had no
  fix.
- `B-2026-12-03-10`: Rust's `{:?}` hole had no fix.
- `B-2026-12-03-11`: `assert_eq` of a `Slice[u8]` and a list literal did not
  compile.
- `B-2026-12-03-12`: a `matches!` written over several lines mended to a
  `match` with its line breaks in odd places.

Rust's `{:?}` had no fix before this app. The review thread ruled
(design.md § Interpolated strings, 2026-12-02) that it becomes
`{x.fmt_debug()}`, which keeps Rust's Debug output; the draft's one use is
`unreachable!("{:?} is not arithmetic", op)`.

One small thing is left on record here with no row: `program: &Program`
mends to `program: ref Program`, the redundant spelling of a borrowed
parameter. The `redundant_ref_param` lint that removes it is off by
default, so `karac fix` leaves it.
