// LeetCode #3070 -- the bench twin of corner.kara in Go.
package main

import "fmt"

func countSubmatrices(grid [][]int64, k int64) int64 {
	rows, cols := len(grid), len(grid[0])
	prefix := make([][]int64, rows+1)
	for i := range prefix {
		prefix[i] = make([]int64, cols+1)
	}
	count := int64(0)
	for i := 0; i < rows; i++ {
		for j := 0; j < cols; j++ {
			prefix[i+1][j+1] = prefix[i][j+1] + prefix[i+1][j] - prefix[i][j] + grid[i][j]
			if prefix[i+1][j+1] <= k {
				count++
			}
		}
	}
	return count
}

var seed int64 = 3070

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 3, 1000, 10
	grids := make([][][]int64, count)
	for g := range grids {
		grids[g] = make([][]int64, size)
		for i := range grids[g] {
			grids[g][i] = make([]int64, size)
			for j := range grids[g][i] {
				grids[g][i][j] = nextRandom() % 1001
			}
		}
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, grid := range grids {
			found := countSubmatrices(grid, 50000000*int64(round+1))
			check = (check*31 + found) % 1000000007
		}
	}
	fmt.Printf("%d grids of %d x %d, %d rounds: checksum %d\n", count, size, size, rounds, check)
}
