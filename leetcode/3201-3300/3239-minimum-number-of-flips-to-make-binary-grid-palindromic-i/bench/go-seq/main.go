// LeetCode #3239 -- rows and columns are made palindromic apart: each
// pair of cells mirrored in a row costs one flip when they differ, and
// likewise down a column. Two pointers walk in from both ends of every
// row and every column, and the cheaper total is the answer. O(m n)
package main

import "fmt"

func minFlips(grid [][]int64) int64 {
	m, n := len(grid), len(grid[0])
	rows := int64(0)
	for r := 0; r < m; r++ {
		for i, j := 0, n-1; i < j; i, j = i+1, j-1 {
			if grid[r][i] != grid[r][j] {
				rows++
			}
		}
	}
	columns := int64(0)
	for c := 0; c < n; c++ {
		for i, j := 0, m-1; i < j; i, j = i+1, j-1 {
			if grid[i][c] != grid[j][c] {
				columns++
			}
		}
	}
	return min(rows, columns)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomGrid(m, n, oneIn int64, seed *int64) [][]int64 {
	// an m by n grid, each cell a 1 one time in oneIn
	grid := make([][]int64, m)
	for r := range grid {
		grid[r] = make([]int64, n)
		for c := range grid[r] {
			if nextRandom(seed)%oneIn == 0 {
				grid[r][c] = 1
			}
		}
	}
	return grid
}

func main() {
	// 30 grids of up to 200000 cells, the constraints' most, 100 to 999
	// rows, a 1 one time in 2 to 5; all drawn before any is answered,
	// each answered 4 rounds over
	seed := int64(3239)
	grids := [][][]int64{}
	for t := 0; t < 30; t++ {
		m := 100 + nextRandom(&seed)%900
		oneIn := 2 + nextRandom(&seed)%4
		grids = append(grids, randomGrid(m, 200000/m, oneIn, &seed))
	}
	total, check := int64(0), int64(0)
	for round := 0; round < 4; round++ {
		for _, grid := range grids {
			flips := minFlips(grid)
			total += flips
			check = (check*31 + flips) % 1000000007
		}
	}
	fmt.Printf("30 grids of up to 200000 cells, 4 rounds: flip sum %d, checksum %d\n", total, check)
}
