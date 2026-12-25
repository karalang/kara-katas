// Bench for LeetCode #3619: the
// star arm on 50 queries, each a
// 250x400 grid (100000 cells,
// the constraint ceiling)
// generated in the loop from the
// LCG seeded 3619 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state /
// 65536 -- continuing across
// queries. Each cell draws once:
// water when draw % 5 < 2,
// otherwise 1 + (draw / 5) %
// 1000000, so about three fifths
// of the grid is land in large
// islands with values across the
// whole constraint range. Then k
// is one more draw, 1 + draw %
// 97. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check = (check
// * 131 + ans + 1) % 1000000007
// and prints "50 cases: checksum
// N".

package main

import "fmt"

func countIslands(grid [][]int64, k int64) int64 {
	m := int64(len(grid))
	n := int64(len(grid[0]))
	dirs := [][2]int64{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}
	seen := make([]bool, m*n)
	var ans int64
	for i := int64(0); i < m; i++ {
		for j := int64(0); j < n; j++ {
			if grid[i][j] <= 0 || seen[i*n+j] {
				continue
			}
			var sumMod int64
			stack := []int64{i*n + j}
			seen[i*n+j] = true
			for len(stack) > 0 {
				cur := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				x := cur / n
				y := cur % n
				sumMod = (sumMod + grid[x][y]%k) % k
				for _, d := range dirs {
					a := x + d[0]
					b := y + d[1]
					if a >= 0 && a < m && b >= 0 &&
						b < n && grid[a][b] > 0 &&
						!seen[a*n+b] {
						seen[a*n+b] = true
						stack = append(stack, a*n+b)
					}
				}
			}
			if sumMod == 0 {
				ans++
			}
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
	var state int64 = 3619
	var check int64
	for q := 0; q < 50; q++ {
		grid := make([][]int64, 0, 250)
		for i := 0; i < 250; i++ {
			row := make([]int64, 0, 400)
			for j := 0; j < 400; j++ {
				r := nextRandom(&state)
				if r%5 < 2 {
					row = append(row, 0)
				} else {
					row = append(row,
						1+(r/5)%1000000)
				}
			}
			grid = append(grid, row)
		}
		k := 1 + nextRandom(&state)%97
		check = (check*131 +
			countIslands(grid, k) + 1) %
			1000000007
	}
	fmt.Printf("50 cases: checksum %d\n", check)
}
