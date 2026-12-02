// LeetCode #3128 bench -- the ★ arm: every 1 is the right-angle corner of
// (ones in its row less itself) x (ones in its column less itself)
// triangles.
package main

import "fmt"

func numberOfRightTriangles(grid [][]int64) int64 {
	rows, cols := len(grid), len(grid[0])
	inRow := make([]int64, rows)
	inCol := make([]int64, cols)
	for i := 0; i < rows; i++ {
		for j := 0; j < cols; j++ {
			inRow[i] += grid[i][j]
			inCol[j] += grid[i][j]
		}
	}
	total := int64(0)
	for i := 0; i < rows; i++ {
		for j := 0; j < cols; j++ {
			if grid[i][j] == 1 {
				total += (inRow[i] - 1) * (inCol[j] - 1)
			}
		}
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, rows, cols := int64(8), 1000, 1000
	seed := int64(3128)
	grids := make([][][]int64, count)
	for g := range grids {
		ones := 1 + int64(g)
		grid := make([][]int64, rows)
		for i := range grid {
			row := make([]int64, cols)
			for j := range row {
				if nextRandom(&seed)%10 < ones {
					row[j] = 1
				}
			}
			grid[i] = row
		}
		grids[g] = grid
	}
	check := int64(0)
	for r := 0; r < 3; r++ {
		for _, grid := range grids {
			check = (check*31 + numberOfRightTriangles(grid)%1000000007) % 1000000007
		}
	}
	fmt.Printf("%d grids of %d x %d, 3 rounds: checksum %d\n", count, rows, cols, check)
}
