// LeetCode #3413 bench -- Go: the star arm (candidate
// starts l and r-k+1 scored by prefix sums and binary
// search over the sorted segments) on 10 queries from
// the LCG, each 100000 non-overlapping segments built
// left to right (length 1..1000, c 1..1000, gap
// 0..999) and then reversed so the sort has work to
// do, with k = 1000000. The checksum folds in each
// answer. Generation is inside the timed region.
package main

import (
	"fmt"
	"sort"
)

type seg struct {
	l, r, c int64
}

func windowSum(segs []seg, pref, starts, ends []int64, s, k int64) int64 {
	e := s + k - 1
	i := sort.Search(len(ends), func(i int) bool { return ends[i] >= s })
	jPlus := sort.Search(len(starts), func(i int) bool { return starts[i] > e })
	if i >= jPlus {
		return 0
	}
	tot := pref[jPlus] - pref[i]
	if segs[i].l < s {
		tot -= (s - segs[i].l) * segs[i].c
	}
	j := jPlus - 1
	if segs[j].r > e {
		tot -= (segs[j].r - e) * segs[j].c
	}
	return tot
}

func maximumCoins(coins []seg, k int64) int64 {
	if len(coins) == 0 || k <= 0 {
		return 0
	}
	segs := make([]seg, len(coins))
	copy(segs, coins)
	sort.Slice(segs, func(i, j int) bool {
		if segs[i].l != segs[j].l {
			return segs[i].l < segs[j].l
		}
		if segs[i].r != segs[j].r {
			return segs[i].r < segs[j].r
		}
		return segs[i].c < segs[j].c
	})
	n := len(segs)
	pref := make([]int64, n+1)
	starts := make([]int64, n)
	ends := make([]int64, n)
	for i, s := range segs {
		pref[i+1] = pref[i] + (s.r-s.l+1)*s.c
		starts[i] = s.l
		ends[i] = s.r
	}
	var ans int64
	for i := 0; i < n; i++ {
		if a := windowSum(segs, pref, starts, ends, segs[i].l, k); a > ans {
			ans = a
		}
		if b := windowSum(segs, pref, starts, ends, segs[i].r-k+1, k); b > ans {
			ans = b
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3413
	var check int64
	for q := 0; q < 10; q++ {
		segs := make([]seg, 0, 100000)
		x := int64(1)
		for i := 0; i < 100000; i++ {
			length := 1 + nextRandom(&seed)%1000
			c := 1 + nextRandom(&seed)%1000
			gap := nextRandom(&seed) % 1000
			segs = append(segs, seg{x, x + length - 1, c})
			x += length + gap
		}
		for i, j := 0, len(segs)-1; i < j; i, j = i+1, j-1 {
			segs[i], segs[j] = segs[j], segs[i]
		}
		check = (check*131 + maximumCoins(segs, 1000000)) % 1000000007
	}
	fmt.Printf("10 queries: checksum %d\n", check)
}
