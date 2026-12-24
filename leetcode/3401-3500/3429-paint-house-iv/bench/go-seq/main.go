// LeetCode #3429 bench -- Go: the star arm (DP
// over equidistant pairs, 6 ordered colour-pair
// states) on 50 cost tables from the LCG, each
// n = 10000 houses by 3 colours with costs in
// 0..100000, inside the constraint box
// (n <= 10^5). The checksum folds in each answer.
// Generation is inside the timed region.
package main

import "fmt"

func minCost(n int64, cost [][]int64) int64 {
	m := n / 2
	left := [6]int64{0, 0, 1, 1, 2, 2}
	right := [6]int64{1, 2, 0, 2, 0, 1}
	var dp [6]int64
	for s := 0; s < 6; s++ {
		dp[s] = cost[0][left[s]] + cost[n-1][right[s]]
	}
	for i := int64(1); i < m; i++ {
		var next [6]int64
		for q := 0; q < 6; q++ {
			var best int64
			haveBest := false
			for p := 0; p < 6; p++ {
				if left[p] != left[q] && right[p] != right[q] {
					if !haveBest || dp[p] < best {
						best = dp[p]
					}
					haveBest = true
				}
			}
			next[q] = best + cost[i][left[q]] + cost[n-1-i][right[q]]
		}
		dp = next
	}
	ans := dp[0]
	for s := 1; s < 6; s++ {
		if dp[s] < ans {
			ans = dp[s]
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3429
	var check int64
	for q := 0; q < 50; q++ {
		cost := make([][]int64, 0, 10000)
		for i := 0; i < 10000; i++ {
			row := make([]int64, 0, 3)
			for j := 0; j < 3; j++ {
				row = append(row, nextRandom(&seed)%100001)
			}
			cost = append(cost, row)
		}
		got := minCost(10000, cost)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("50 queries: checksum %d\n", check)
}
