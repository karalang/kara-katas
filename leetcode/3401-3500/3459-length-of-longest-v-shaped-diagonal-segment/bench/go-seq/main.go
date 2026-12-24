// LeetCode #3459 bench -- Go: the star arm (iterative DP
// over cell, direction, turned and phase, directions
// listed clockwise so the turn from d is (d + 1) % 4) on
// 80 random 120x120 grids from the LCG: each cell is 1
// with probability 1/5 and 2 or 0 with probability 2/5
// each, so alternating 2, 0 runs actually occur. The
// checksum folds in each answer.
package main

import "fmt"

var dr = [4]int64{1, 1, -1, -1}
var dc = [4]int64{1, -1, -1, 1}

func lenOfVDiagonal(grid [][]int64) int64 {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return 0
	}
	n := int64(len(grid))
	m := int64(len(grid[0]))
	cells := n * m
	dp := make([]int64, 16*cells)
	for turned := int64(0); turned < 2; turned++ {
		t := 1 - turned
		for dir := int64(0); dir < 4; dir++ {
			cw := (dir + 1) % 4
			for ri := int64(0); ri < n; ri++ {
				r := ri
				if dr[dir] > 0 {
					r = n - 1 - ri
				}
				for ci := int64(0); ci < m; ci++ {
					c := ci
					if dc[dir] > 0 {
						c = m - 1 - ci
					}
					for phase := int64(0); phase < 2; phase++ {
						expected := int64(0)
						if phase == 0 {
							expected = 2
						}
						if grid[r][c] == expected {
							var best int64
							nr, nc := r+dr[dir], c+dc[dir]
							if nr >= 0 && nr < n && nc >= 0 && nc < m {
								v := dp[((t*4+dir)*2+(1-phase))*cells+nr*m+nc]
								if v > best {
									best = v
								}
							}
							if t == 0 {
								tr, tc := r+dr[cw], c+dc[cw]
								if tr >= 0 && tr < n && tc >= 0 && tc < m {
									v := dp[((1*4+cw)*2+(1-phase))*cells+tr*m+tc]
									if v > best {
										best = v
									}
								}
							}
							dp[((t*4+dir)*2+phase)*cells+r*m+c] = 1 + best
						}
					}
				}
			}
		}
	}
	var ans int64
	for r := int64(0); r < n; r++ {
		for c := int64(0); c < m; c++ {
			if grid[r][c] == 1 {
				if ans < 1 {
					ans = 1
				}
				for dir := int64(0); dir < 4; dir++ {
					nr, nc := r+dr[dir], c+dc[dir]
					if nr >= 0 && nr < n && nc >= 0 && nc < m {
						v := 1 + dp[((0*4+dir)*2)*cells+nr*m+nc]
						if v > ans {
							ans = v
						}
					}
				}
			}
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3459
	var check int64
	for i := 0; i < 80; i++ {
		grid := make([][]int64, 120)
		for r := range grid {
			grid[r] = make([]int64, 120)
			for c := range grid[r] {
				v := nextRandom(&seed) % 5
				if v == 0 {
					grid[r][c] = 1
				} else if v%2 == 1 {
					grid[r][c] = 2
				} else {
					grid[r][c] = 0
				}
			}
		}
		check = (check*131 + lenOfVDiagonal(grid)) % 1000000007
	}
	fmt.Printf("80 random cases: checksum %d\n", check)
}
