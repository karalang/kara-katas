// LeetCode #3546 bench -- Go: the star arm
// (total plus running row/column
// prefixes) on 160 grids of 200x500
// generated in the loop from the LCG
// (seed 3546), entries 1..=9. Every
// fourth grid is planted: only its top
// 100 rows are drawn and the bottom 100
// are those rows mirrored back, so the
// horizontal cut after row 100 partitions
// it. The other grids are drawn whole
// and, if their total is odd, the corner
// entry is bumped by 1 -- without that,
// half of them would answer false on
// parity alone after a single pass; with
// it, every grid runs the full row and
// column prefix walks unless a cut hits
// half. Generation is inside the timed
// region. The checksum folds each answer
// as a bit: check = (check * 131 + bit)
// % 1000000007.
package main

import "fmt"

func canPartition(grid [][]int64) bool {
	m := len(grid)
	n := len(grid[0])
	var total int64
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			total += grid[i][j]
		}
	}
	if total%2 == 1 {
		return false
	}
	half := total / 2
	var prefix int64
	for i := 0; i < m-1; i++ {
		for j := 0; j < n; j++ {
			prefix += grid[i][j]
		}
		if prefix == half {
			return true
		}
		if prefix > half {
			break
		}
	}
	prefix = 0
	for j := 0; j < n-1; j++ {
		for i := 0; i < m; i++ {
			prefix += grid[i][j]
		}
		if prefix == half {
			return true
		}
		if prefix > half {
			break
		}
	}
	return false
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3546
	var check int64
	for idx := 0; idx < 160; idx++ {
		planted := idx%4 == 3
		drawn := 200
		if planted {
			drawn = 100
		}
		var grid [][]int64
		var total int64
		for i := 0; i < drawn; i++ {
			var row []int64
			for j := 0; j < 500; j++ {
				v := 1 + nextRandom(&seed)%9
				total += v
				row = append(row, v)
			}
			grid = append(grid, row)
		}
		if planted {
			for i := 0; i < 100; i++ {
				row := make([]int64, 500)
				copy(row, grid[99-i])
				grid = append(grid, row)
			}
		} else if total%2 == 1 {
			grid[0][0]++
		}
		var bit int64
		if canPartition(grid) {
			bit = 1
		}
		check = (check*131 + bit) % 1000000007
	}
	fmt.Printf("160 cases: checksum %d\n", check)
}
