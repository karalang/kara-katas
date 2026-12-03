// Mirror of area.kara (the ★ arm) and its bench.
package main

import "fmt"

func minimumArea(grid [][]int64) int64 {
	top, bottom := int64(len(grid)), int64(-1)
	left, right := int64(len(grid[0])), int64(-1)
	for r, row := range grid {
		for c, cell := range row {
			if cell == 1 {
				top = min(top, int64(r))
				bottom = max(bottom, int64(r))
				left = min(left, int64(c))
				right = max(right, int64(c))
			}
		}
	}
	return (bottom - top + 1) * (right - left + 1)
}

var seed int64 = 3195

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var grids [][][]int64
	for t := 0; t < 4; t++ {
		grid := make([][]int64, 1000)
		for r := range grid {
			grid[r] = make([]int64, 1000)
		}
		for k := 0; k < 50*(t+1); k++ {
			r := nextRandom() % 1000
			c := nextRandom() % 1000
			grid[r][c] = 1
		}
		grids = append(grids, grid)
	}
	var total, check int64
	for round := 0; round < 50; round++ {
		for _, grid := range grids {
			area := minimumArea(grid)
			total += area
			check = (check*31 + area) % 1000000007
		}
	}
	fmt.Printf("4 grids of 1000 by 1000, 50 rounds: area sum %d, checksum %d\n", total, check)
}
