// LeetCode #2387 bench -- Go: the star arm (binary search the
// value, per-row upper-bound counts) queried 200 times on one
// 499x499 row-sorted grid built from the LCG: each row starts at
// a value under 1000 and steps up by under 2000 per column.
package main

import "fmt"

func countLE(row []int64, x int64) int64 {
	lo := 0
	hi := len(row)
	for lo < hi {
		mid := lo + (hi-lo)/2
		if row[mid] <= x {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	return int64(lo)
}

func matrixMedian(grid [][]int64) int64 {
	m := len(grid)
	if m == 0 || len(grid[0]) == 0 {
		return 0
	}
	n := len(grid[0])
	k := int64((m*n + 1) / 2)
	lo := grid[0][0]
	hi := grid[0][n-1]
	for i := 1; i < m; i++ {
		if grid[i][0] < lo {
			lo = grid[i][0]
		}
		if grid[i][n-1] > hi {
			hi = grid[i][n-1]
		}
	}
	for lo < hi {
		mid := lo + (hi-lo)/2
		var count int64
		for i := 0; i < m; i++ {
			count += countLE(grid[i], mid)
		}
		if count >= k {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2387
	grid := make([][]int64, 0, 499)
	for i := 0; i < 499; i++ {
		row := make([]int64, 0, 499)
		value := nextRandom(&seed) % 1000
		for j := 0; j < 499; j++ {
			if j > 0 {
				value += nextRandom(&seed) % 2000
			}
			row = append(row, value)
		}
		grid = append(grid, row)
	}
	var check int64
	for q := 0; q < 200; q++ {
		got := matrixMedian(grid)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 queries on a 499x499 grid: checksum %d\n", check)
}
