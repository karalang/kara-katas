// Bench for LeetCode #3603: the star arm
// on 40 cases generated in the loop. Each
// case is a 316x316 grid (99856 cells,
// inside the m * n <= 10^5 constraint)
// whose wait costs are drawn row-major
// from the LCG seeded 3603 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536, wait =
// draw % 100000 -- continuing across
// cases. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + ans + 2) % 1000000007
// and prints "40 cases: checksum N".

package main

import "fmt"

func minCost(m int64, n int64,
	wait [][]int64) int64 {
	if m < 1 || n < 1 ||
		int64(len(wait)) != m {
		return -1
	}
	for i := int64(0); i < m; i++ {
		if int64(len(wait[i])) != n {
			return -1
		}
	}
	const inf int64 = 1000000000000
	dp := make([]int64, n)
	for j := range dp {
		dp[j] = inf
	}
	for i := int64(0); i < m; i++ {
		for j := int64(0); j < n; j++ {
			if i == 0 && j == 0 {
				dp[j] = 1
				continue
			}
			best := inf
			if i > 0 {
				var w int64
				if i != 1 || j != 0 {
					w = wait[i-1][j]
				}
				if dp[j]+w < best {
					best = dp[j] + w
				}
			}
			if j > 0 {
				var w int64
				if i != 0 || j != 1 {
					w = wait[i][j-1]
				}
				if dp[j-1]+w < best {
					best = dp[j-1] + w
				}
			}
			dp[j] = best + (i+1)*(j+1)
		}
	}
	return dp[n-1]
}

func main() {
	var state int64 = 3603
	var check int64
	for c := 0; c < 40; c++ {
		wait := make([][]int64, 316)
		for i := range wait {
			row := make([]int64, 316)
			for j := range row {
				state = (state*1103515245 +
					12345) % 2147483648
				row[j] = (state / 65536) %
					100000
			}
			wait[i] = row
		}
		ans := minCost(316, 316, wait)
		check = (check*131 + ans + 2) %
			1000000007
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
