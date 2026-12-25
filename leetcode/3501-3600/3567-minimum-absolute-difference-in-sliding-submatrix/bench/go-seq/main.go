// LeetCode #3567 bench -- Go: the
// star arm (a sorted set per window,
// then an adjacent-gap scan stopping
// at a gap of 1) on 4 grids of 64x64
// at k = 12 generated in the loop
// from the LCG (seed 3567), entries
// -100000..=100000. The grids are
// deliberately beyond the constraint
// size (30x30) so the compiled
// mirrors run for a few hundred
// milliseconds; at 30x30 the whole
// workload would be over in
// single-digit milliseconds. Each of
// the 53x53 windows per grid inserts
// 144 values into its set. Generation
// is inside the timed region. The
// checksum folds every answer cell in
// row-major order: check = (check *
// 131 + got) % 1000000007. Go has no
// sorted set in the standard library,
// so the set is a sorted slice: each
// value is binary-searched in and, if
// absent, inserted by shifting the
// tail -- the same
// distinct-values-in-ascending-order
// structure the star arm walks, with
// slice insertion in place of tree
// insertion.
package main

import (
	"fmt"
	"sort"
)

func minAbsDiff(grid [][]int64, k int) [][]int64 {
	m := len(grid)
	n := len(grid[0])
	var ans [][]int64
	for i := 0; i+k <= m; i++ {
		var row []int64
		for j := 0; j+k <= n; j++ {
			var vals []int64
			for di := 0; di < k; di++ {
				for dj := 0; dj < k; dj++ {
					v := grid[i+di][j+dj]
					pos := sort.Search(
						len(vals),
						func(t int) bool {
							return vals[t] >= v
						})
					if pos < len(vals) &&
						vals[pos] == v {
						continue
					}
					vals = append(vals, 0)
					copy(vals[pos+1:], vals[pos:])
					vals[pos] = v
				}
			}
			var best int64
			for t := 1; t < len(vals); t++ {
				gap := vals[t] - vals[t-1]
				if best == 0 || gap < best {
					best = gap
				}
				if best == 1 {
					break
				}
			}
			row = append(row, best)
		}
		ans = append(ans, row)
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3567
	var check int64
	for idx := 0; idx < 4; idx++ {
		var grid [][]int64
		for i := 0; i < 64; i++ {
			var row []int64
			for j := 0; j < 64; j++ {
				row = append(row,
					nextRandom(&seed)%200001-100000)
			}
			grid = append(grid, row)
		}
		ans := minAbsDiff(grid, 12)
		for i := 0; i < len(ans); i++ {
			for j := 0; j < len(ans[i]); j++ {
				check = (check*131 + ans[i][j]) %
					1000000007
			}
		}
	}
	fmt.Printf("4 cases: checksum %d\n", check)
}
