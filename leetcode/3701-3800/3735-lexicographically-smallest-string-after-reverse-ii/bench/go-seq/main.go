// Bench for LeetCode #3735: the star
// arm on 200 cases generated in the
// loop, each a string of length 1000
// over 'a'..'z' from the LCG seeded
// 3735 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Generation is inside the timed region
// for every implementation. The sink
// folds each answer string with fold_str
// (fold(check, len), then fold(acc, code)
// per character, fold(c, v) = (c * 131 +
// v) % 1000000007) and prints "200
// cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

type candHash struct {
	spref []uint64
	tpref []uint64
	pow   []uint64
}

func hashPrefix(chars []byte) []uint64 {
	pref := []uint64{0}
	for _, ch := range chars {
		next := pref[len(pref)-1]*131 +
			uint64(ch) - 96
		pref = append(pref, next)
	}
	return pref
}

func segHash(h *candHash, src, start,
	length int) uint64 {
	if src == 0 {
		return h.spref[start+length] -
			h.spref[start]*h.pow[length]
	}
	return h.tpref[start+length] -
		h.tpref[start]*h.pow[length]
}

func candSegments(kind, param, n int) [6]int {
	if kind == 0 {
		return [6]int{1, n - param, param,
			0, param, n - param}
	}
	return [6]int{0, 0, param, 1, 0, n - param}
}

func candHashOf(h *candHash, kind, param,
	n, total int) uint64 {
	seg := candSegments(kind, param, n)
	if total <= seg[2] {
		return segHash(h, seg[0], seg[1],
			total)
	}
	return segHash(h, seg[0], seg[1], seg[2])*
		h.pow[total-seg[2]] +
		segHash(h, seg[3], seg[4],
			total-seg[2])
}

func candChar(sc, tc []byte, kind, param,
	n, pos int) byte {
	seg := candSegments(kind, param, n)
	if pos < seg[2] {
		if seg[0] == 0 {
			return sc[seg[1]+pos]
		}
		return tc[seg[1]+pos]
	}
	if seg[3] == 0 {
		return sc[seg[4]+pos-seg[2]]
	}
	return tc[seg[4]+pos-seg[2]]
}

func candLess(h *candHash, sc, tc []byte,
	kind, param, bestKind, bestParam,
	n int) bool {
	lo, hi := 0, n
	for lo < hi {
		mid := (lo + hi + 1) / 2
		if candHashOf(h, kind, param, n,
			mid) == candHashOf(h, bestKind,
			bestParam, n, mid) {
			lo = mid
		} else {
			hi = mid - 1
		}
	}
	if lo == n {
		return false
	}
	return candChar(sc, tc, kind, param,
		n, lo) < candChar(sc, tc, bestKind,
		bestParam, n, lo)
}

func lexSmallest(s []byte) []byte {
	n := len(s)
	if n == 0 {
		return nil
	}
	tc := make([]byte, 0, n)
	for back := 0; back < n; back++ {
		tc = append(tc, s[n-1-back])
	}
	pow := []uint64{1}
	for i := 0; i < n; i++ {
		pow = append(pow, pow[len(pow)-1]*131)
	}
	h := &candHash{
		spref: hashPrefix(s),
		tpref: hashPrefix(tc),
		pow:   pow,
	}
	bestKind, bestParam := 0, 1
	for k := 1; k <= n; k++ {
		if candLess(h, s, tc, 0, k,
			bestKind, bestParam, n) {
			bestKind = 0
			bestParam = k
		}
	}
	for p := 0; p < n; p++ {
		if candLess(h, s, tc, 1, p,
			bestKind, bestParam, n) {
			bestKind = 1
			bestParam = p
		}
	}
	seg := candSegments(bestKind, bestParam, n)
	out := make([]byte, 0, n)
	for i := 0; i < seg[2]; i++ {
		if seg[0] == 0 {
			out = append(out, s[seg[1]+i])
		} else {
			out = append(out, tc[seg[1]+i])
		}
	}
	for i := 0; i < seg[5]; i++ {
		if seg[3] == 0 {
			out = append(out, s[seg[4]+i])
		} else {
			out = append(out, tc[seg[4]+i])
		}
	}
	return out
}

func main() {
	var seed int64 = 3735
	next := func() int64 {
		seed = (seed*1103515245 + 12345) %
			2147483648
		return seed / 65536
	}
	gen := func(length int) []byte {
		s := make([]byte, 0, length)
		for i := 0; i < length; i++ {
			s = append(s,
				byte('a'+next()%26))
		}
		return s
	}
	var check int64 = 0
	for c := 0; c < 200; c++ {
		ans := lexSmallest(gen(1000))
		check = (check*131 +
			int64(len(ans))) % 1000000007
		for _, ch := range ans {
			check = (check*131 +
				int64(ch)) % 1000000007
		}
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
