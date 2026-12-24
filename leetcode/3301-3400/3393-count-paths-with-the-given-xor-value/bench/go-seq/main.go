// LeetCode #3393 bench -- Go: the star arm (iterative DP over
// the XOR dimension, one rolling row of 16 counts per column)
// on 24 random 300 x 300 grids from the LCG, values and k in
// 0..16 -- the constraint-size grid, so each case is 90000
// cells x 16 XOR states. The checksum folds in each answer.
package main

import "fmt"

func countPathsWithXorValue(grid [][]int64, k int64) int64 {
	m := len(grid)
	n := len(grid[0])
	dp := make([][]int64, n)
	for j := range dp {
		dp[j] = make([]int64, 16)
	}
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			nxt := make([]int64, 16)
			for x := int64(0); x < 16; x++ {
				var above, left, base int64
				if i > 0 {
					above = dp[j][x]
				}
				if j > 0 {
					left = dp[j-1][x]
				}
				if i == 0 && j == 0 && x == 0 {
					base = 1
				}
				nxt[x^grid[i][j]] = (above + left + base) % 1000000007
			}
			dp[j] = nxt
		}
	}
	return dp[n-1][k]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3393
	var check int64
	for c := 0; c < 24; c++ {
		k := nextRandom(&seed) % 16
		grid := make([][]int64, 300)
		for i := range grid {
			grid[i] = make([]int64, 300)
			for j := range grid[i] {
				grid[i][j] = nextRandom(&seed) % 16
			}
		}
		check = (check*131 + countPathsWithXorValue(grid, k)) % 1000000007
	}
	fmt.Printf("24 random cases: checksum %d\n", check)
}
