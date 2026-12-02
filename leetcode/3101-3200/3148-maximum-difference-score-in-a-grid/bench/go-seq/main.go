// LeetCode #3148 -- the ★ arm in Go: a path's score is its last cell
// less its first, so each cell's best is itself less the least cell of
// the rectangle up and to its left, not counting itself.
package main

import (
	"fmt"
	"math"
)

func maxScore(grid [][]int64) int64 {
	m := len(grid)
	n := len(grid[0])
	none := int64(math.MaxInt64)
	least := make([][]int64, m)
	for i := range least {
		least[i] = make([]int64, n)
	}
	best := int64(math.MinInt64)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			above, beside := none, none
			if i > 0 {
				above = least[i-1][j]
			}
			if j > 0 {
				beside = least[i][j-1]
			}
			before := min(above, beside)
			if before != none {
				best = max(best, grid[i][j]-before)
			}
			least[i][j] = min(before, grid[i][j])
		}
	}
	return best
}

var seed int64 = 3148

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	shapes := [][2]int{{316, 316}, {2, 50000}, {50000, 2}, {100, 1000}, {1000, 100}, {250, 400}}
	grids := [][][]int64{}
	for _, s := range shapes {
		grid := make([][]int64, s[0])
		for i := range grid {
			grid[i] = make([]int64, s[1])
			for j := range grid[i] {
				a := nextRandom()
				b := nextRandom()
				grid[i][j] = 1 + (a*32768+b)%100000
			}
		}
		grids = append(grids, grid)
	}
	check := int64(0)
	for r := 0; r < 20; r++ {
		for _, grid := range grids {
			check = (check*31 + maxScore(grid) + 100000) % 1000000007
		}
	}
	fmt.Printf("6 grids of 10^5 cells, 20 rounds: checksum %d\n", check)
}
