#!/usr/bin/env bash
# The long guest (`mix`, 120,000,115 instructions) on the Kāra build and on
# the Rust draft it was mended from, in the sequential lane: Kāra built with
# KARAC_AUTO_PAR=0 and --release, Rust in release with overflow checks on, as Kāra checks
# integer overflow by default (BENCHMARKS.md). Needs karac, cargo, hyperfine.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
app="$(dirname "$here")"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

# Kāra: the mended packages, built in a copy.
cp -R "$app/rv32" "$app/rv32_demo" "$work/"
(cd "$work/rv32_demo" && KARAC_AUTO_PAR=0 karac build --release >/dev/null)
kara="$work/rv32_demo/dist/native/rv32_demo"

# Rust: the draft's files are the .rs files of a cargo workspace.
mkdir -p "$work/rs/rv32/src" "$work/rs/rv32_demo/src"
for f in "$app"/orig/rv32/src/*.kara; do cp "$f" "$work/rs/rv32/src/$(basename "$f" .kara).rs"; done
for f in "$app"/orig/rv32_demo/src/*.kara; do cp "$f" "$work/rs/rv32_demo/src/$(basename "$f" .kara).rs"; done
cat > "$work/rs/Cargo.toml" <<'TOML'
[workspace]
members = ["rv32", "rv32_demo"]
resolver = "2"

[profile.release]
overflow-checks = true
TOML
printf '[package]\nname = "rv32"\nversion = "0.1.0"\nedition = "2021"\n' > "$work/rs/rv32/Cargo.toml"
printf '[package]\nname = "rv32_demo"\nversion = "0.1.0"\nedition = "2021"\n\n[dependencies]\nrv32 = { path = "../rv32" }\n' > "$work/rs/rv32_demo/Cargo.toml"
(cd "$work/rs" && cargo build --release -q)
rust="$work/rs/target/release/rv32_demo"

# Both must print the same thing before either is timed.
diff <("$kara" bench) <("$rust" bench)
hyperfine --warmup 1 --runs 7 -N \
  -n kara "KARAC_THREADS=1 $kara bench" \
  -n "rust (overflow checks)" "$rust bench"
