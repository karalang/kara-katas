// Bench for LeetCode #3651: the star
// arm on 60 cases generated in the
// loop. Each case is an 80x80 grid --
// the constraint ceiling -- with k = 10
// teleports, cell values drawn from the
// LCG seeded 3651 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- as draw %
// 10000, row by row, continuing across
// cases. Every case sorts the 6400
// cells by value once, then runs eleven
// layers (the no-teleport layer and one
// per teleport), each a
// descending-value teleport sweep plus
// a row-major relaxation sweep; there
// is no early exit, so every case does
// the full work whether or not a
// teleport happens to reach the
// destination for free. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans)
// % 1000000007 and prints "60 cases:
// checksum N".

package main

import (
	"fmt"
	"sort"
)

func relax(grid [][]int64, dp []int64) {
	m := len(grid)
	n := len(grid[0])
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			if i == 0 && j == 0 {
				continue
			}
			idx := i*n + j
			best := int64(4000000000)
			if i > 0 && dp[idx-n] < best {
				best = dp[idx-n]
			}
			if j > 0 && dp[idx-1] < best {
				best = dp[idx-1]
			}
			if best < 4000000000 &&
				best+grid[i][j] < dp[idx] {
				dp[idx] = best + grid[i][j]
			}
		}
	}
}

func minCost(grid [][]int64, k int64) int64 {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return -1
	}
	m := len(grid)
	n := len(grid[0])
	teleports := k
	if teleports < 0 {
		teleports = 0
	}
	type cell struct {
		value int64
		idx   int64
	}
	cells := make([]cell, 0, m*n)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			cells = append(cells, cell{
				grid[i][j],
				int64(i*n + j),
			})
		}
	}
	sort.Slice(cells, func(a, b int) bool {
		if cells[a].value != cells[b].value {
			return cells[a].value <
				cells[b].value
		}
		return cells[a].idx < cells[b].idx
	})
	dp := make([]int64, m*n)
	for i := range dp {
		dp[i] = 4000000000
	}
	dp[0] = 0
	relax(grid, dp)
	ans := dp[m*n-1]
	for t := int64(0); t < teleports; t++ {
		ndp := make([]int64, m*n)
		for i := range ndp {
			ndp[i] = 4000000000
		}
		best := int64(4000000000)
		p := len(cells)
		for p > 0 {
			q := p - 1
			for q > 0 &&
				cells[q-1].value ==
					cells[p-1].value {
				q--
			}
			for r := q; r < p; r++ {
				if dp[cells[r].idx] < best {
					best = dp[cells[r].idx]
				}
			}
			for r := q; r < p; r++ {
				ndp[cells[r].idx] = best
			}
			p = q
		}
		relax(grid, ndp)
		dp = ndp
		if dp[m*n-1] < ans {
			ans = dp[m*n-1]
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	state := int64(3651)
	var check int64
	for c := 0; c < 60; c++ {
		grid := make([][]int64, 0, 80)
		for i := 0; i < 80; i++ {
			row := make([]int64, 0, 80)
			for j := 0; j < 80; j++ {
				row = append(row,
					nextRandom(&state)%10000)
			}
			grid = append(grid, row)
		}
		ans := minCost(grid, 10)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("60 cases: checksum %d\n", check)
}
