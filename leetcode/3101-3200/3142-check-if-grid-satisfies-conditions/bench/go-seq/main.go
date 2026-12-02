// LeetCode #3142 -- the ★ arm in Go: every cell checked against the one
// below it, which must be equal, and the one to its right, which must
// differ.
package main

import "fmt"

func satisfiesConditions(grid [][]int64) bool {
	m := len(grid)
	n := len(grid[0])
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			if i+1 < m && grid[i][j] != grid[i+1][j] {
				return false
			}
			if j+1 < n && grid[i][j] == grid[i][j+1] {
				return false
			}
		}
	}
	return true
}

var seed int64 = 3142

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	grids := [][][]int64{}
	for g := 0; g < 2000; g++ {
		first := []int64{}
		for j := 0; j < 10; j++ {
			digit := nextRandom() % 10
			if j > 0 && digit == first[j-1] {
				digit = (digit + 1) % 10
			}
			first = append(first, digit)
		}
		grid := make([][]int64, 10)
		for i := range grid {
			grid[i] = append([]int64{}, first...)
		}
		if nextRandom()%4 == 0 {
			grid[9][9] = (grid[9][9] + 1) % 10
		}
		grids = append(grids, grid)
	}
	held := int64(0)
	check := int64(0)
	for r := 0; r < 200; r++ {
		for c, grid := range grids {
			if satisfiesConditions(grid) {
				held++
				check = (check*31 + int64(c)) % 1000000007
			}
		}
	}
	fmt.Printf("2000 grids of 10 by 10, 200 rounds: %d satisfy, checksum %d\n", held, check)
}
