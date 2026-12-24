#!/usr/bin/env bash
# Wall-clock comparison across implementations of LeetCode #82.
# See ../README.md § Benchmarks for what these numbers mean.
#
# Seq-only kata: the dedup pass mutates/re-links the list, so — like kata #21's merge
# bench — each iteration builds a FRESH sorted linked list (M=300; even values
# duplicated and thus removed by #82, odd values single and kept), runs
# delete_duplicates, and folds the surviving values through a rolling polynomial hash,
# K=61000 iterations seeded by the loop index. Per-iteration node allocation is part
# of the measured work (fair: every mirror allocates its nodes), alongside the RC-node
# pointer-chase traversal and duplicate-run detection. EQUAL DATA STRUCTURE: kara uses
# a `shared struct` (Rc-like) list, Rust mirrors it with `Rc<RefCell<ListNode>>` (same
# per-node RC overhead), Go uses a GC'd `*ListNode`, and C a plain malloc/free
# raw-pointer list (single-owner here, the honest metal floor). The loop-carried hash
# is NOT a reduction karac's auto-par pass can split, so the default `karac build`
# stays single-threaded (verified equal to KARAC_AUTO_PAR=0). EQUAL-SAFETY: karac
# checks integer overflow by default while `rustc -O` wraps, so a
# `rustc -O -C overflow-checks=on` row is included as the faithful like-for-like (kata
# #69's discipline). Python runs a smaller K (pure-Python is slow at full scale) —
# timed separately, NOT cross-checked. Same discipline as kata #72/#73.
#
# Requires: hyperfine, rustc, clang, go, karac (with --features llvm).

set -euo pipefail
cd "$(dirname "$0")"

STEM=remove_duplicates_ii_list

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
    # Seq lane: auto-par is on by default, so build with it off. bench.sh is
    # a dependency so an earlier auto-par binary is never taken as fresh.
    if [ ! -x "$out" ] || [ "$src" -nt "$out" ] || [ bench.sh -nt "$out" ] || [ "$(command -v karac)" -nt "$out" ]; then
        echo "compiling $src (KARAC_AUTO_PAR=0, seq lane) ..." >&2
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
# timing. Over K=61000 build+dedup passes the fold is a fixed constant; Python runs a
# smaller K and is intentionally excluded from this check.
expected="494436670"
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

bench_begin id=82 slug=remove_duplicates_ii_list group=0001-0100 \
    title="Remove Duplicates from Sorted List II" \
    workload="K=61000 build+dedup passes over a fresh sorted M=300 linked list (evens duplicated, removed; odds single, kept), per-survivor rolling-hash fold / polynomial-hash sink" \
    sink="$expected"

echo "=== runtime — seq lane (apples-to-apples, single-threaded) ==="
rt_begin --warmup 5 --runs 30
rt_cmd --lang kara --approach remove_duplicates_ii_list --lane seq --mode codegen \
    --name "kara ${STEM}" --cmd "./target/${STEM}_kara"
rt_cmd --lang rust --approach remove_duplicates_ii_list --lane seq --mode native \
    --name "rust ${STEM}" --cmd "./target/${STEM}"
ovf_rt_cmds "${STEM}" "remove_duplicates_ii_list" seq
rt_cmd --lang c --approach remove_duplicates_ii_list --lane seq --mode native \
    --name "c    ${STEM}" --cmd "./target/${STEM}_c"
rt_cmd --lang go --approach remove_duplicates_ii_list --lane seq --mode native \
    --name "go   ${STEM}" --cmd "./target/${STEM}_go_seq"
isa_rt_cmds "$STEM" seq
rt_end

echo
echo "=== runtime — Python (smaller K, timed separately, not cross-checked) ==="
rt_begin --warmup 2 --runs 10
rt_cmd --lang python --approach remove_duplicates_ii_list --lane seq --mode interp \
    --name "py   ${STEM} (K=3000)" --cmd "python3 ${STEM}.py"
rt_end

echo
echo "=== compile elapsed (cold) ==="
ce_begin --warmup 1 --runs 10
ce_cmd --lang kara --approach remove_duplicates_ii_list --mode codegen \
    --prepare "rm -f target/${STEM}_kara.ce ${STEM}" \
    --name "karac build --release ${STEM}.kara" \
    --cmd "sh -c \"karac build --release ${STEM}.kara >/dev/null && mv ${STEM} target/${STEM}_kara.ce\""
ce_cmd --lang rust --approach remove_duplicates_ii_list --mode native \
    --prepare "rm -f target/${STEM}" \
    --name "rustc -O ${STEM}.rs" --cmd "rustc -O ${STEM}.rs -o target/${STEM}"
ce_cmd --lang c --approach remove_duplicates_ii_list --mode native \
    --prepare "rm -f target/${STEM}_c" \
    --name "clang -O3 ${STEM}.c" --cmd "clang -O3 ${STEM}.c -o target/${STEM}_c"
ce_end

echo
echo "=== binary size ==="
size_put --lang kara --approach remove_duplicates_ii_list --lane seq --mode codegen --path "target/${STEM}_kara"
size_put --lang rust --approach remove_duplicates_ii_list --lane seq --mode native  --path "target/${STEM}"
size_put --lang c    --approach remove_duplicates_ii_list --lane seq --mode native  --path "target/${STEM}_c"
size_put --lang go   --approach remove_duplicates_ii_list --lane seq --mode native  --path "target/${STEM}_go_seq"

echo
echo "=== runtime memory (peak) ==="
mem_put --lang kara --approach remove_duplicates_ii_list --lane seq --mode codegen --bytes "$(mem_peak ./target/${STEM}_kara)"
mem_put --lang rust --approach remove_duplicates_ii_list --lane seq --mode native  --bytes "$(mem_peak ./target/${STEM})"
mem_put --lang c    --approach remove_duplicates_ii_list --lane seq --mode native  --bytes "$(mem_peak ./target/${STEM}_c)"
mem_put --lang go   --approach remove_duplicates_ii_list --lane seq --mode native  --bytes "$(mem_peak ./target/${STEM}_go_seq)"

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
