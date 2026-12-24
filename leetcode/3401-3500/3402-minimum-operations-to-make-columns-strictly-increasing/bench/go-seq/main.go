// LeetCode #3402 bench -- Go: the star arm (scan each
// column carrying the previous fixed value) on 4000
// random 50 x 50 grids from the LCG, values in 0..2500.
// The checksum folds in each answer. Generation is inside
// the timed region for every implementation.
package main

import "fmt"

func minimumOperations(grid [][]int64) int64 {
	if len(grid) == 0 {
		return 0
	}
	var ops int64
	for j := 0; j < len(grid[0]); j++ {
		prev := int64(-1)
		for i := 0; i < len(grid); i++ {
			v := grid[i][j]
			cur := v
			if cur <= prev {
				cur = prev + 1
			}
			ops += cur - v
			prev = cur
		}
	}
	return ops
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3402
	var check int64
	for c := 0; c < 4000; c++ {
		grid := make([][]int64, 0, 50)
		for i := 0; i < 50; i++ {
			row := make([]int64, 0, 50)
			for j := 0; j < 50; j++ {
				row = append(row, nextRandom(&seed)%2500)
			}
			grid = append(grid, row)
		}
		check = (check*131 + minimumOperations(grid)) % 1000000007
	}
	fmt.Printf("4000 random cases: checksum %d\n", check)
}
