// Bench for LeetCode #3665: the star
// arm on 100 cases generated in the
// loop. Each case is a 100x100 binary
// grid with cell values drawn from the
// LCG seeded 3665 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- a cell a
// mirror when draw % 3 == 0, row by
// row, continuing across cases, with
// the start and destination corners
// cleared after drawing. Every case
// runs the full push sweep over both
// entry tables; there is no early exit,
// so every case does the full work
// whether or not many paths survive.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + ans) % 1000000007 and prints
// "100 cases: checksum N".

package main

import "fmt"

func uniquePaths(grid [][]int64) int64 {
	m := len(grid)
	n := len(grid[0])
	right := make([]int64, m*n)
	down := make([]int64, m*n)
	right[1] = 1
	down[n] = 1
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			if i == 0 && j == 0 {
				continue
			}
			idx := i*n + j
			if grid[i][j] == 1 {
				if i+1 < m {
					down[idx+n] = (down[idx+n] +
						right[idx]) % 1000000007
				}
				if j+1 < n {
					right[idx+1] = (right[idx+1] +
						down[idx]) % 1000000007
				}
			} else {
				ways := (right[idx] + down[idx]) %
					1000000007
				if j+1 < n {
					right[idx+1] = (right[idx+1] +
						ways) % 1000000007
				}
				if i+1 < m {
					down[idx+n] = (down[idx+n] +
						ways) % 1000000007
				}
			}
		}
	}
	return (right[m*n-1] + down[m*n-1]) %
		1000000007
}

func main() {
	state := int64(3665)
	var check int64
	for c := 0; c < 100; c++ {
		grid := make([][]int64, 0, 100)
		for i := 0; i < 100; i++ {
			row := make([]int64, 0, 100)
			for j := 0; j < 100; j++ {
				state = (state*1103515245 +
					12345) % 2147483648
				draw := state / 65536
				if draw%3 == 0 {
					row = append(row, 1)
				} else {
					row = append(row, 0)
				}
			}
			grid = append(grid, row)
		}
		grid[0][0] = 0
		grid[99][99] = 0
		ans := uniquePaths(grid)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("100 cases: checksum %d\n",
		check)
}
