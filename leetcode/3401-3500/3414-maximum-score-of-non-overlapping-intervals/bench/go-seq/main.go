// LeetCode #3414 bench -- Go: the star arm (sort by
// start, suffix DP over exactly-k states with a
// binary-searched jump past each interval's end) on
// 6 queries from the LCG, each 50000 intervals (the
// constraint maximum) whose starts advance 1..1000 at
// a time, with length 1..100000 -- so each interval
// overlaps roughly its next two hundred neighbours --
// and weight 1..1000000, then reversed so the sort
// has work to do. The checksum folds in each answer
// list (its length, then each index, offset by one).
// Generation is inside the timed region.
package main

import (
	"fmt"
	"sort"
)

type seg struct {
	l, r, idx, w int64
}

func insertSorted(list []int64, x int64) []int64 {
	out := make([]int64, len(list))
	copy(out, list)
	pos := sort.Search(len(out), func(i int) bool { return out[i] >= x })
	out = append(out, 0)
	copy(out[pos+1:], out[pos:])
	out[pos] = x
	return out
}

// lexicographic: elementwise, a proper prefix is smaller
func pickLess(a, b []int64) bool {
	m := len(a)
	if len(b) < m {
		m = len(b)
	}
	for i := 0; i < m; i++ {
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return len(a) < len(b)
}

func maximumWeight(intervals []seg) []int64 {
	n := len(intervals)
	segs := make([]seg, n)
	for i, s := range intervals {
		segs[i] = seg{s.l, s.r, int64(i), s.w}
	}
	sort.Slice(segs, func(i, j int) bool {
		if segs[i].l != segs[j].l {
			return segs[i].l < segs[j].l
		}
		if segs[i].r != segs[j].r {
			return segs[i].r < segs[j].r
		}
		if segs[i].idx != segs[j].idx {
			return segs[i].idx < segs[j].idx
		}
		return segs[i].w < segs[j].w
	})
	starts := make([]int64, n)
	for i, s := range segs {
		starts[i] = s.l
	}
	// flat states: index i*5 + k
	score := make([]int64, (n+1)*5)
	pick := make([][]int64, (n+1)*5)
	for i := range score {
		score[i] = -1
		pick[i] = []int64{}
	}
	for i := 0; i <= n; i++ {
		score[i*5] = 0
	}
	for i := n - 1; i >= 0; i-- {
		nxt := sort.Search(n, func(j int) bool { return starts[j] > segs[i].r })
		for k := 1; k <= 4; k++ {
			best := score[(i+1)*5+k]
			bestPick := pick[(i+1)*5+k]
			sub := score[nxt*5+k-1]
			if sub >= 0 {
				cand := sub + segs[i].w
				candPick := insertSorted(pick[nxt*5+k-1], segs[i].idx)
				if cand > best || (cand == best && pickLess(candPick, bestPick)) {
					best = cand
					bestPick = candPick
				}
			}
			score[i*5+k] = best
			pick[i*5+k] = bestPick
		}
	}
	ans := []int64{}
	var ansScore int64 = -1
	for k := 0; k <= 4; k++ {
		if score[k] > ansScore || (score[k] == ansScore && pickLess(pick[k], ans)) {
			ansScore = score[k]
			ans = pick[k]
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3414
	var check int64
	for q := 0; q < 6; q++ {
		intervals := make([]seg, 0, 50000)
		x := int64(1)
		for i := 0; i < 50000; i++ {
			length := 1 + nextRandom(&seed)%100000
			w := 1 + nextRandom(&seed)%1000000
			gap := 1 + nextRandom(&seed)%1000
			intervals = append(intervals, seg{x, x + length - 1, int64(i), w})
			x += gap
		}
		for i, j := 0, len(intervals)-1; i < j; i, j = i+1, j-1 {
			intervals[i], intervals[j] = intervals[j], intervals[i]
		}
		ans := maximumWeight(intervals)
		check = (check*131 + int64(len(ans)) + 1) % 1000000007
		for _, idx := range ans {
			check = (check*131 + idx + 1) % 1000000007
		}
	}
	fmt.Printf("6 queries: checksum %d\n", check)
}
