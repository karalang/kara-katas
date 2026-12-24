// LeetCode #1905 bench -- Go: the star arm (depth-first flood of
// each island of grid2 with an explicit stack) on 100 rounds of
// 200x200 grid pairs, each cell land with probability 1/2 from the LCG.
package main

import "fmt"

func subIslands(grid1 [][]int64, grid2 [][]int64) int64 {
	rows := int64(len(grid2))
	cols := int64(len(grid2[0]))
	seen := make([][]bool, rows)
	for i := range seen {
		seen[i] = make([]bool, cols)
	}
	steps := [][2]int64{{0, 1}, {1, 0}, {0, -1}, {-1, 0}}
	var count int64
	for r := int64(0); r < rows; r++ {
		for c := int64(0); c < cols; c++ {
			if grid2[r][c] == 0 || seen[r][c] {
				continue
			}
			sub := true
			seen[r][c] = true
			stack := [][2]int64{{r, c}}
			for len(stack) > 0 {
				cur := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				x, y := cur[0], cur[1]
				if grid1[x][y] == 0 {
					sub = false
				}
				for _, step := range steps {
					nr := x + step[0]
					nc := y + step[1]
					if nr < 0 || nc < 0 || nr >= rows || nc >= cols {
						continue
					}
					if grid2[nr][nc] == 1 && !seen[nr][nc] {
						seen[nr][nc] = true
						stack = append(stack, [2]int64{nr, nc})
					}
				}
			}
			if sub {
				count++
			}
		}
	}
	return count
}

func main() {
	var seed int64 = 1905
	var check int64
	for round := 0; round < 100; round++ {
		grids := make([][][]int64, 2)
		for g := range grids {
			grid := make([][]int64, 200)
			for r := range grid {
				row := make([]int64, 200)
				for c := range row {
					seed = (seed*1103515245 + 12345) % 2147483648
					row[c] = (seed / 65536) % 2
				}
				grid[r] = row
			}
			grids[g] = grid
		}
		got := subIslands(grids[0], grids[1])
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 rounds of 200x200 grids: checksum %d\n", check)
}
