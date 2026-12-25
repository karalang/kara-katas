// LeetCode #3572 bench -- Go: the
// star arm (best y per x in a map,
// then the three largest per-x bests
// summed, -1 below three distinct x)
// on 200 cases of length 100000
// generated in the loop from the LCG
// (seed 3572): each index draws x in
// 1..1000 first, then y in
// 1..1000000, so about 1000 distinct
// x values per case and the map does
// the work. Generation is inside the
// timed region. The checksum folds in
// every answer as check = (check *
// 131 + got + 1) % 1000000007 (the +1
// keeps a -1 answer's contribution
// nonnegative).

package main

import (
	"fmt"
	"sort"
)

func maxYSum(x []int64, y []int64) int64 {
	best := make(map[int64]int64)
	for i := range x {
		if y[i] > best[x[i]] {
			best[x[i]] = y[i]
		}
	}
	vals := make([]int64, 0, len(best))
	for _, v := range best {
		vals = append(vals, v)
	}
	if len(vals) < 3 {
		return -1
	}
	sort.Slice(vals, func(a, b int) bool {
		return vals[a] < vals[b]
	})
	m := len(vals)
	return vals[m-1] + vals[m-2] + vals[m-3]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3572
	var check int64
	for c := 0; c < 200; c++ {
		xs := make([]int64, 0, 100000)
		ys := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			xs = append(xs,
				1+nextRandom(&seed)%1000)
			ys = append(ys,
				1+nextRandom(&seed)%1000000)
		}
		got := maxYSum(xs, ys)
		check = (check*131 + got + 1) %
			1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
