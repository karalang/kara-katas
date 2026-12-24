#!/usr/bin/env bash
# Wall-clock comparison across implementations of LeetCode #81.
# See ../README.md § Benchmarks for what these numbers mean.
#
# Seq-only kata: the kata's engine is the duplicate-aware rotated binary search (the
# ★). A single search is O(log n) (O(n) worst case under duplicates), so the bench is
# a build-once + punch — one rotated sorted array with duplicates (each value 0..M
# appears twice, M=1000, rotated) is built once, then searched K=17,000,000 times for
# targets sweeping present and absent values, each boolean folded through a rolling
# polynomial hash. The measured work is the search's comparison/branch loop over
# cached reads. EQUAL DATA STRUCTURE: every mirror uses a 1D heap array (kara Vec[i64],
# rust Vec<i64>, c malloc'd int64_t*, go []int64). The loop-carried hash is NOT a
# reduction karac's auto-par pass can split, on the legacy backend the default `karac build`
# stayed single-threaded; on v2/MIR it auto-parallelizes, so the seq lane builds with KARAC_AUTO_PAR=0, comparable to rustc -O /
# clang -O3 / go build per-core. EQUAL-SAFETY: karac checks integer overflow by
# default while `rustc -O` wraps, so a `rustc -O -C overflow-checks=on` row is included
# as the faithful like-for-like (kata #69's discipline). Python runs a smaller K
# (pure-Python is slow at full scale) — timed separately, NOT cross-checked. Same
# discipline as kata #72/#73.
#
# Requires: hyperfine, rustc, clang, go, karac (with --features llvm).

set -euo pipefail
cd "$(dirname "$0")"

STEM=search_rotated_ii

require() {
    if ! command -v "$1" >/dev/null 2>&1; then
        echo "$1 not found — install with: $2" >&2
        exit 1
    fi
}

require hyperfine "brew install hyperfine"
require rustc     "rustup (https://rustup.rs) or 'brew install rustup-init'"
require clang     "xcode-select --install (macOS) or your distro's clang package"
require go        "brew install go  or your distro's golang package"
require karac     "cargo install --path . --features llvm  (from kara checkout)"

if [ "${BENCH_JSON:-1}" = "1" ]; then
    require jq      "brew install jq"
    require python3 "python3 ships with macOS; or 'brew install python'"
fi
ROOT="$(cd ../../../.. && pwd)"
. "$ROOT/scripts/bench-lib.sh"

print_mem() {
    local label="$1" bytes="$2"
    local mib
    mib=$(awk -v b="$bytes" 'BEGIN{printf "%.1f", b/1048576}')
    printf '  %-30s %12s bytes (%6s MiB)\n' "$label" "$bytes" "$mib"
}

mkdir -p target

build_rust() {
    local src="$1"
    local out="target/$(basename "$src" .rs)"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling $src ..." >&2
        rustc -O "$src" -o "$out"
    fi
}

build_rust_ovf() {
    local src="$1"
    local out="target/$(basename "$src" .rs)_ovf"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling $src (overflow-checks=on) ..." >&2
        rustc -O -C overflow-checks=on "$src" -o "$out"
    fi
}

build_c() {
    local src="$1"
    local out="target/$(basename "$src" .c)_c"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ]; then
        echo "compiling $src ..." >&2
        clang -O3 "$src" -o "$out"
    fi
}

build_kara() {
    local src="$1"
    local stem="$(basename "$src" .kara)"
    local out="target/${stem}_kara"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling $src (KARAC_AUTO_PAR=0, seq lane) ..." >&2
        # The seq lane is the in-order build: since kara 72ce9e026c (2026-10-26)
        # a plain `karac build` may auto-parallelize, and on v2/MIR this kata's
        # does (a call of karac_mir_task_spawn in its KARAC_MIR_LL IR).
        KARAC_AUTO_PAR=0 karac build --release "$src" >/dev/null
        mv "$stem" "$out"
    fi
}

build_go_seq() {
    local out="target/${STEM}_go_seq"
    local src="go-seq/main.go"
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling go-seq ..." >&2
        ( cd go-seq && go build -o "../$out" . )
    fi
}

build_rust     "${STEM}.rs"
build_rust_ovf "${STEM}.rs"
build_c        "${STEM}.c"
build_kara     "${STEM}.kara"
build_go_seq
# Matched-ISA twins (equal safety + equal ISA). No-ops off x86-64.
isa_build_c    "${STEM}.c"
isa_build_rust "${STEM}.rs"

# Sink agreement — every compiled mirror's stdout must be byte-identical before
# timing. Over K=17,000,000 searches the fold is a fixed constant; Python runs a
# smaller K and is intentionally excluded from this check.
expected="700567695"
mismatch=""
for pair in \
    "kara:./target/${STEM}_kara" \
    "rust:./target/${STEM}" \
    "rust_ovf:./target/${STEM}_ovf" \
    "c:./target/${STEM}_c" \
    "go:./target/${STEM}_go_seq" \
    $(isa_sinks "$STEM"); do
    name="${pair%%:*}"
    cmd="${pair#*:}"
    out=$("$cmd")
    if [ "$out" != "$expected" ]; then
        mismatch="$mismatch ${name}=${out}"
    fi
done
if [ -n "$mismatch" ]; then
    echo "sink mismatch (expected=$expected):$mismatch" >&2
    exit 1
fi
echo "sink (kara/rust/rust_ovf/c/go): $expected"
echo

bench_begin id=81 slug=search_rotated_ii group=0001-0100 \
    title="Search in Rotated Sorted Array II" \
    workload="K=17,000,000 duplicate-aware rotated binary searches over a rotated sorted N=2000 array (each value x2), mixed hit/miss targets, per-result rolling-hash fold / polynomial-hash sink" \
    sink="$expected"

echo "=== runtime — seq lane (apples-to-apples, single-threaded) ==="
rt_begin --warmup 5 --runs 30
rt_cmd --lang kara --approach search_rotated_ii --lane seq --mode codegen \
    --name "kara ${STEM}" --cmd "./target/${STEM}_kara"
rt_cmd --lang rust --approach search_rotated_ii --lane seq --mode native \
    --name "rust ${STEM}" --cmd "./target/${STEM}"
ovf_rt_cmds "${STEM}" "search_rotated_ii" seq
rt_cmd --lang c --approach search_rotated_ii --lane seq --mode native \
    --name "c    ${STEM}" --cmd "./target/${STEM}_c"
rt_cmd --lang go --approach search_rotated_ii --lane seq --mode native \
    --name "go   ${STEM}" --cmd "./target/${STEM}_go_seq"
isa_rt_cmds "$STEM" seq
rt_end

echo
echo "=== runtime — Python (smaller K, timed separately, not cross-checked) ==="
rt_begin --warmup 2 --runs 10
rt_cmd --lang python --approach search_rotated_ii --lane seq --mode interp \
    --name "py   ${STEM} (K=300000)" --cmd "python3 ${STEM}.py"
rt_end

echo
echo "=== compile elapsed (cold) ==="
ce_begin --warmup 1 --runs 10
ce_cmd --lang kara --approach search_rotated_ii --mode codegen \
    --prepare "rm -f target/${STEM}_kara.ce ${STEM}" \
    --name "karac build --release ${STEM}.kara" \
    --cmd "sh -c \"karac build --release ${STEM}.kara >/dev/null && mv ${STEM} target/${STEM}_kara.ce\""
ce_cmd --lang rust --approach search_rotated_ii --mode native \
    --prepare "rm -f target/${STEM}" \
    --name "rustc -O ${STEM}.rs" --cmd "rustc -O ${STEM}.rs -o target/${STEM}"
ce_cmd --lang c --approach search_rotated_ii --mode native \
    --prepare "rm -f target/${STEM}_c" \
    --name "clang -O3 ${STEM}.c" --cmd "clang -O3 ${STEM}.c -o target/${STEM}_c"
ce_end

echo
echo "=== binary size ==="
size_put --lang kara --approach search_rotated_ii --lane seq --mode codegen --path "target/${STEM}_kara"
size_put --lang rust --approach search_rotated_ii --lane seq --mode native  --path "target/${STEM}"
size_put --lang c    --approach search_rotated_ii --lane seq --mode native  --path "target/${STEM}_c"
size_put --lang go   --approach search_rotated_ii --lane seq --mode native  --path "target/${STEM}_go_seq"

echo
echo "=== runtime memory (peak) ==="
mem_put --lang kara --approach search_rotated_ii --lane seq --mode codegen --bytes "$(mem_peak ./target/${STEM}_kara)"
mem_put --lang rust --approach search_rotated_ii --lane seq --mode native  --bytes "$(mem_peak ./target/${STEM})"
mem_put --lang c    --approach search_rotated_ii --lane seq --mode native  --bytes "$(mem_peak ./target/${STEM}_c)"
mem_put --lang go   --approach search_rotated_ii --lane seq --mode native  --bytes "$(mem_peak ./target/${STEM}_go_seq)"

echo
echo "=== compile memory (cold) ==="
for src in "${STEM}.kara"; do
    stem="$(basename "$src" .kara)"
    rm -f "target/${stem}_kara.ce" "$stem"
    bytes=$(mem_peak karac build --release "$src")
    mv "$stem" "target/${stem}_kara.ce" 2>/dev/null || true
    cmem_put --lang kara --approach "$stem" --mode codegen --bytes "$bytes"
done
for src in "${STEM}.rs"; do
    stem="$(basename "$src" .rs)"
    out="target/$stem"
    rm -f "$out"
    cmem_put --lang rust --approach "$stem" --mode native --bytes "$(mem_peak rustc -O "$src" -o "$out")"
done
for src in "${STEM}.c"; do
    stem="$(basename "$src" .c)"
    out="target/${stem}_c"
    rm -f "$out"
    cmem_put --lang c --approach "$stem" --mode native --bytes "$(mem_peak clang -O3 "$src" -o "$out")"
done

echo
bench_emit
