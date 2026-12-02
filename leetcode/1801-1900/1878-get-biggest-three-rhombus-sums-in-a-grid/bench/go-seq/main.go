// LeetCode #1878: Get Biggest Three Rhombus Sums in a Grid -- the bench in
// Go: the same ★ algorithm and workload as get_biggest_three.kara.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 1878

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func keep(top []int64, sum int64) []int64 {
	if slices.Contains(top, sum) {
		return top
	}
	top = append(top, sum)
	slices.SortFunc(top, func(a, b int64) int {
		if a > b {
			return -1
		} else if a < b {
			return 1
		}
		return 0
	})
	if len(top) > 3 {
		top = top[:3]
	}
	return top
}

func getBiggestThree(grid [][]int64) []int64 {
	m, n := len(grid), len(grid[0])
	top := make([]int64, 0, 4)
	for r := 0; r < m; r++ {
		for c := 0; c < n; c++ {
			top = keep(top, grid[r][c])
			for k := 1; r+2*k < m && c >= k && c+k < n; k++ {
				var sum int64
				for i := 0; i < k; i++ {
					sum += grid[r+i][c+i]
					sum += grid[r+k+i][c+k-i]
					sum += grid[r+2*k-i][c-i]
					sum += grid[r+k-i][c-k+i]
				}
				top = keep(top, sum)
			}
		}
	}
	return top
}

func main() {
	grids := make([][][]int64, 100)
	for g := range grids {
		grids[g] = make([][]int64, 50)
		for r := range grids[g] {
			grids[g][r] = make([]int64, 50)
			for c := range grids[g][r] {
				grids[g][r][c] = 1 + nextRandom()%100000
			}
		}
	}
	var check int64
	for call := int64(0); call < 500; call++ {
		for _, x := range getBiggestThree(grids[(check*7+call)%100]) {
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("500 calls: checksum %d\n", check)
}
