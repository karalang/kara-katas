// Bench for LeetCode #3643: the star arm on
// 1000 queries, each a 50x50 grid at the
// constraint ceiling (m = n = 50, the largest
// the constraints allow), generated in the
// loop from the LCG seeded 3643 -- state =
// (state * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing across
// queries. Each query draws 2500 values
// uniform in 1..100, inside the constraint
// range, then flips the whole grid as the
// square at x = y = 0 with k = 50, the largest
// square that fits, so the two row pointers
// swap 25 row pairs of 50 cells on every
// query. Generation is inside the timed region
// for every implementation. The sink folds
// every output cell in row-major order as
// check = (check * 131 + ans) % 1000000007
// and prints "1000 cases: checksum N".
//

package main

import "fmt"

func reverseSubmatrix(grid [][]int64,
	x, y, k int64) [][]int64 {
	out := make([][]int64, len(grid))
	for i := range grid {
		out[i] = make([]int64, len(grid[i]))
		copy(out[i], grid[i])
	}
	top := x
	bottom := x + k - 1
	for top < bottom {
		for j := y; j < y+k; j++ {
			tmp := out[top][j]
			out[top][j] = out[bottom][j]
			out[bottom][j] = tmp
		}
		top++
		bottom--
	}
	return out
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3643
	var check int64
	for q := 0; q < 1000; q++ {
		grid := make([][]int64, 0, 50)
		for i := 0; i < 50; i++ {
			row := make([]int64, 0, 50)
			for j := 0; j < 50; j++ {
				row = append(row,
					1+nextRandom(&state)%100)
			}
			grid = append(grid, row)
		}
		out := reverseSubmatrix(grid, 0, 0, 50)
		for i := 0; i < 50; i++ {
			for j := 0; j < 50; j++ {
				check = (check*131 +
					out[i][j]) % 1000000007
			}
		}
	}
	fmt.Printf("1000 cases: checksum %d\n", check)
}
