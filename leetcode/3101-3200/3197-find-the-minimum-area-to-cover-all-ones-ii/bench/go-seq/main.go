// Mirror of sum.kara (the ★ arm) and its bench.
package main

import (
	"fmt"
	"math"
)

func boxArea(grid [][]int64, top, bottom, left, right int64) int64 {
	r1, r2, c1, c2 := bottom+1, top-1, right+1, left-1
	for r := top; r <= bottom; r++ {
		for c := left; c <= right; c++ {
			if grid[r][c] == 1 {
				r1 = min(r1, r)
				r2 = max(r2, r)
				c1 = min(c1, c)
				c2 = max(c2, c)
			}
		}
	}
	if r2 < r1 {
		return 0
	}
	return (r2 - r1 + 1) * (c2 - c1 + 1)
}

func minimumSum(grid [][]int64) int64 {
	lastRow := int64(len(grid)) - 1
	lastCol := int64(len(grid[0])) - 1
	best := int64(math.MaxInt64)
	for i := int64(0); i < lastRow; i++ {
		top := boxArea(grid, 0, i, 0, lastCol)
		bottom := boxArea(grid, i+1, lastRow, 0, lastCol)
		for j := i + 1; j < lastRow; j++ {
			best = min(best, top+boxArea(grid, i+1, j, 0, lastCol)+boxArea(grid, j+1, lastRow, 0, lastCol))
		}
		for j := int64(0); j < lastCol; j++ {
			best = min(best, top+boxArea(grid, i+1, lastRow, 0, j)+boxArea(grid, i+1, lastRow, j+1, lastCol))
			best = min(best, boxArea(grid, 0, i, 0, j)+boxArea(grid, 0, i, j+1, lastCol)+bottom)
		}
	}
	for i := int64(0); i < lastCol; i++ {
		left := boxArea(grid, 0, lastRow, 0, i)
		right := boxArea(grid, 0, lastRow, i+1, lastCol)
		for j := i + 1; j < lastCol; j++ {
			best = min(best, left+boxArea(grid, 0, lastRow, i+1, j)+boxArea(grid, 0, lastRow, j+1, lastCol))
		}
		for j := int64(0); j < lastRow; j++ {
			best = min(best, left+boxArea(grid, 0, j, i+1, lastCol)+boxArea(grid, j+1, lastRow, i+1, lastCol))
			best = min(best, boxArea(grid, 0, j, 0, i)+boxArea(grid, j+1, lastRow, 0, i)+right)
		}
	}
	return best
}

var seed int64 = 3197

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var grids [][][]int64
	for _, odds := range []int64{2, 5, 20, 100} {
		grid := make([][]int64, 30)
		var ones int64
		for r := range grid {
			grid[r] = make([]int64, 30)
			for c := range grid[r] {
				if nextRandom()%odds == 0 {
					grid[r][c] = 1
				}
				ones += grid[r][c]
			}
		}
		for ones < 3 {
			r := nextRandom() % 30
			c := nextRandom() % 30
			ones += 1 - grid[r][c]
			grid[r][c] = 1
		}
		grids = append(grids, grid)
	}
	var total, check int64
	for round := 0; round < 10; round++ {
		for _, grid := range grids {
			area := minimumSum(grid)
			total += area
			check = (check*31 + area) % 1000000007
		}
	}
	fmt.Printf("4 grids of 30 by 30, 10 rounds: area sum %d, checksum %d\n", total, check)
}
