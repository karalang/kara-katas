// Bench for LeetCode #3721: the star
// arm on 20 cases generated in the
// loop, each 10000 values in 1..100000
// from the LCG seeded 3721 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// sweeps the right end over a lazy
// segment tree on the left ends,
// applying the last-occurrence range
// add (+1 odd, -1 even on prev < l <= r)
// and finding the earliest zero
// balance; generation is inside the
// timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "20 cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func segApply(node, delta int64, mn, mx, lz []int64) {
	mn[node] += delta
	mx[node] += delta
	lz[node] += delta
}

func segPush(node int64, mn, mx, lz []int64) {
	if lz[node] != 0 {
		segApply(node*2, lz[node], mn, mx, lz)
		segApply(node*2+1, lz[node], mn, mx, lz)
		lz[node] = 0
	}
}

func segAdd(node, nl, nr, ql, qr, delta int64, mn, mx, lz []int64) {
	if qr < nl || nr < ql {
		return
	}
	if ql <= nl && nr <= qr {
		segApply(node, delta, mn, mx, lz)
		return
	}
	segPush(node, mn, mx, lz)
	mid := (nl + nr) / 2
	segAdd(node*2, nl, mid, ql, qr, delta, mn, mx, lz)
	segAdd(node*2+1, mid+1, nr, ql, qr, delta, mn, mx, lz)
	mn[node] = mn[node*2]
	if mn[node*2+1] < mn[node] {
		mn[node] = mn[node*2+1]
	}
	mx[node] = mx[node*2]
	if mx[node*2+1] > mx[node] {
		mx[node] = mx[node*2+1]
	}
}

func segFind(node, nl, nr, ql, qr int64, mn, mx, lz []int64) int64 {
	if qr < nl || nr < ql || mn[node] > 0 || mx[node] < 0 {
		return -1
	}
	if nl == nr {
		return nl
	}
	segPush(node, mn, mx, lz)
	mid := (nl + nr) / 2
	left := segFind(node*2, nl, mid, ql, qr, mn, mx, lz)
	if left != -1 {
		return left
	}
	return segFind(node*2+1, mid+1, nr, ql, qr, mn, mx, lz)
}

func longestBalancedSubarray(nums []int64) int64 {
	n := int64(len(nums))
	if n == 0 {
		return 0
	}
	mn := make([]int64, 4*n+4)
	mx := make([]int64, 4*n+4)
	lz := make([]int64, 4*n+4)
	last := make(map[int64]int64)
	var ans int64 = 0
	for r := int64(0); r < n; r++ {
		x := nums[r]
		prev, ok := last[x]
		if !ok {
			prev = -1
		}
		delta := int64(-1)
		if x%2 != 0 {
			delta = 1
		}
		segAdd(1, 0, n-1, prev+1, r, delta, mn, mx, lz)
		last[x] = r
		l := segFind(1, 0, n-1, 0, r, mn, mx, lz)
		if l != -1 && r-l+1 > ans {
			ans = r - l + 1
		}
	}
	return ans
}

func main() {
	var seed int64 = 3721
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 20; c++ {
		nums := make([]int64, 0, 10000)
		for t := 0; t < 10000; t++ {
			nums = append(nums, 1+next()%100000)
		}
		check = (check*131 + longestBalancedSubarray(nums)) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
