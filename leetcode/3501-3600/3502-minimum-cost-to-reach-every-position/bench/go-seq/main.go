// LeetCode #3502 bench -- Go: the star arm (one
// pass carrying the running minimum into the
// answer slice) on 20000 random cost arrays of
// length 100 (the constraint maximum) with
// values in 1..=100 from the LCG (seed 3502).
// Generation is inside the timed region. The
// checksum folds in every answer element.
package main

import "fmt"

func minCost(cost []int64) []int64 {
	ans := make([]int64, len(cost))
	best := cost[0]
	for i, c := range cost {
		if c < best {
			best = c
		}
		ans[i] = best
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3502
	var check int64
	for c := 0; c < 20000; c++ {
		cost := make([]int64, 100)
		for i := range cost {
			cost[i] = 1 + nextRandom(&seed)%100
		}
		for _, x := range minCost(cost) {
			check = (check*131 + x) % 1000000007
		}
	}
	fmt.Printf("20000 random cases: checksum %d\n", check)
}
