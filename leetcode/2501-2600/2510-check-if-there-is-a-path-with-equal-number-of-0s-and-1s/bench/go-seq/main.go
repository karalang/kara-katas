// LeetCode #2510 bench -- Go: the star arm (two-word
// bitset DP over ones counts) on 200 random 100x99 binary
// grids from the LCG -- the constraint extreme, path length
// 198 and target 99, so the hi word carries the answer bit.
package main

import "fmt"

func equalPath(grid [][]int64) bool {
	m := int64(len(grid))
	if m == 0 {
		return false
	}
	n := int64(len(grid[0]))
	cells := m + n - 1
	if cells%2 != 0 {
		return false
	}
	target := cells / 2
	var keepLo int64 = -1
	if target < 63 {
		keepLo = (1 << (target + 1)) - 1
	}
	var keepHi int64
	if target >= 64 {
		keepHi = (1 << (target - 63)) - 1
	}
	dpLo := make([]int64, n)
	dpHi := make([]int64, n)
	for r := int64(0); r < m; r++ {
		var leftLo, leftHi int64
		for c := int64(0); c < n; c++ {
			srcLo := dpLo[c] | leftLo
			srcHi := dpHi[c] | leftHi
			if r == 0 && c == 0 {
				srcLo, srcHi = 1, 0
			}
			maskLo, maskHi := srcLo, srcHi
			if grid[r][c] == 1 {
				maskLo = srcLo << 1
				maskHi = (srcHi << 1) | ((srcLo >> 63) & 1)
			}
			maskLo &= keepLo
			maskHi &= keepHi
		dpLo[c] = maskLo
		dpHi[c] = maskHi
			leftLo, leftHi = maskLo, maskHi
		}
	}
	if target < 64 {
		return (dpLo[n-1]>>target)&1 == 1
	}
	return (dpHi[n-1]>>(target-64))&1 == 1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2510
	var check int64
	for cs := 0; cs < 200; cs++ {
		var grid [][]int64
		for r := 0; r < 100; r++ {
			var row []int64
			for c := 0; c < 99; c++ {
				row = append(row, nextRandom(&seed)%2)
			}
			grid = append(grid, row)
		}
		var got int64
		if equalPath(grid) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
