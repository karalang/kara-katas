// LeetCode #3446 bench -- Go: the star arm
// (group cells by diagonal d = i - j, sort each
// diagonal -- non-increasing for d >= 0,
// non-decreasing for d < 0 -- write it back) on
// 25 random 160x160 matrices from the LCG,
// values -10000..10000. The checksum folds in
// every output cell + 100000, row-major.
// Generation is inside the timed region.
package main

import (
	"fmt"
	"sort"
)

func sortMatrix(grid [][]int64) [][]int64 {
	n := int64(len(grid))
	out := make([][]int64, n)
	for i := range grid {
		out[i] = append([]int64(nil), grid[i]...)
	}
	for d := 1 - n; d < n; d++ {
		var i0 int64
		if d > 0 {
			i0 = d
		}
		j0 := i0 - d
		length := n - i0
		if j0 > i0 {
			length = n - j0
		}
		diag := make([]int64, 0, length)
		for k := int64(0); k < length; k++ {
			diag = append(diag, out[i0+k][j0+k])
		}
		if d >= 0 {
			sort.Slice(diag, func(a, b int) bool { return diag[a] > diag[b] })
		} else {
			sort.Slice(diag, func(a, b int) bool { return diag[a] < diag[b] })
		}
		for k := int64(0); k < length; k++ {
			out[i0+k][j0+k] = diag[k]
		}
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3446
	var check int64
	for c := 0; c < 25; c++ {
		grid := make([][]int64, 0, 160)
		for i := 0; i < 160; i++ {
			row := make([]int64, 0, 160)
			for j := 0; j < 160; j++ {
				row = append(row, nextRandom(&seed)%20001-10000)
			}
			grid = append(grid, row)
		}
		out := sortMatrix(grid)
		for _, row := range out {
			for _, cell := range row {
				check = (check*131 + cell + 100000) % 1000000007
			}
		}
	}
	fmt.Printf("25 queries: checksum %d\n", check)
}
