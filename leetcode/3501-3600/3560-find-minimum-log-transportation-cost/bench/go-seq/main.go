// LeetCode #3560 bench -- Go: the star
// arm (the closed form k * (x - k) on
// the longer log x when x > k, else 0)
// on 5000000 valid triples generated
// in the loop from the LCG (seed
// 3560): k uniform in 2..100000, then
// one mode in three -- both logs at
// most k, the first log in k + 1..2k
// with the second at most k, or the
// mirror image -- so every triple is
// transportable. Generation is inside
// the timed region; the star arm
// itself is O(1), so the loop is
// mostly LCG and checksum work. The
// checksum folds in every answer as
// check = (check * 131 + got %
// 1000000007 + 1) % 1000000007.

package main

import "fmt"

func minCuttingCost(n, m, k int64) int64 {
	x := n
	if m > x {
		x = m
	}
	if x <= k {
		return 0
	}
	return k * (x - k)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3560
	var check int64
	for c := 0; c < 5000000; c++ {
		k := 2 + nextRandom(&seed)%99999
		mode := nextRandom(&seed) % 3
		var n, m int64
		if mode == 0 {
			n = 1 + nextRandom(&seed)%k
			m = 1 + nextRandom(&seed)%k
		} else if mode == 1 {
			n = k + 1 + nextRandom(&seed)%k
			m = 1 + nextRandom(&seed)%k
		} else {
			n = 1 + nextRandom(&seed)%k
			m = k + 1 + nextRandom(&seed)%k
		}
		got := minCuttingCost(n, m, k)
		check = (check*131 + got%1000000007 + 1) %
			1000000007
	}
	fmt.Printf("5000000 cases: checksum %d\n", check)
}
