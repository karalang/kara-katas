package main

import "fmt"

func maxPoints(points [][]int64) int64 {
	n := len(points[0])
	dp := make([]int64, n)
	copy(dp, points[0])
	next := make([]int64, n)
	for r := 1; r < len(points); r++ {
		run := dp[0]
		for c := 0; c < n; c++ {
			run = max(run-1, dp[c])
			next[c] = run
		}
		run = dp[n-1]
		for c := n - 1; c >= 0; c-- {
			run = max(run-1, dp[c])
			next[c] = max(next[c], run)
		}
		for c := 0; c < n; c++ {
			dp[c] = next[c] + points[r][c]
		}
	}
	best := dp[0]
	for _, d := range dp {
		best = max(best, d)
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1937)
	grids := make([][][]int64, 0, 10)
	for g := 0; g < 10; g++ {
		grid := make([][]int64, 0, 400)
		for r := 0; r < 400; r++ {
			row := make([]int64, 0, 250)
			for c := 0; c < 250; c++ {
				a := nextRandom(&seed)
				b := nextRandom(&seed)
				row = append(row, (a*32768+b)%100001)
			}
			grid = append(grid, row)
		}
		grids = append(grids, grid)
	}
	check := int64(0)
	for i := 0; i < 500; i++ {
		check = (check*31 + maxPoints(grids[check%10]) + 1) % 1000000007
	}
	fmt.Printf("500 calls: checksum %d\n", check)
}
