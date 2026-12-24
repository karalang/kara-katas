// LeetCode #3530 bench -- Go: the star
// arm (forward bitmask DP over subsets)
// on 20 cases of n = 20 nodes, scores in
// 1..=100000 and an edge i -> j for i < j
// whenever the LCG draw (seed 3530) is
// 0 mod 16, so about a dozen edges per
// case and tens of thousands of reachable
// order ideals in each 2^20 table.
// Generation is inside the timed region.
// The checksum folds in each case's
// answer.
package main

import (
	"fmt"
	"math/bits"
)

func maxProfit(n int64, edges [][]int64,
	score []int64) int64 {
	if n == 0 {
		return 0
	}
	pre := make([]int64, n)
	for _, e := range edges {
		pre[e[1]] |= 1 << e[0]
	}
	size := int64(1) << n
	dp := make([]int64, size)
	for mask := range dp {
		dp[mask] = -1
	}
	dp[0] = 0
	for mask := int64(0); mask < size; mask++ {
		cur := dp[mask]
		if cur < 0 {
			continue
		}
		pos := int64(bits.OnesCount64(
			uint64(mask))) + 1
		for v := int64(0); v < n; v++ {
			bit := int64(1) << v
			if mask&bit == 0 &&
				pre[v]&mask == pre[v] {
				next := mask | bit
				cand := cur + score[v]*pos
				if cand > dp[next] {
					dp[next] = cand
				}
			}
		}
	}
	return dp[size-1]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func foldCheck(check, got int64) int64 {
	return (check*131 + got%1000000007) % 1000000007
}

func main() {
	var n int64 = 20
	var seed int64 = 3530
	var check int64
	for c := 0; c < 20; c++ {
		score := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			score = append(score,
				1+nextRandom(&seed)%100000)
		}
		edges := [][]int64{}
		for i := int64(0); i < n; i++ {
			for j := i + 1; j < n; j++ {
				if nextRandom(&seed)%16 == 0 {
					edges = append(edges,
						[]int64{i, j})
				}
			}
		}
		check = foldCheck(check,
			maxProfit(n, edges, score))
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
