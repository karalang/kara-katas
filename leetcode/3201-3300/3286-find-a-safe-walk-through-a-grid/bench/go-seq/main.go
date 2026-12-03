// LeetCode #3286 -- the bench, in Go, the same as walk.kara: 0-1
// breadth-first search for the least health lost reaching each cell,
// safe cells pushed to the front of the deque and unsafe ones to the
// back. The deque is a ring buffer, the cost table allocated per call.
package main

import (
	"fmt"
	"math"
)

func findSafeWalk(grid [][]int64, health int64) bool {
	rows, cols := len(grid), len(grid[0])
	cost := make([][]int64, rows)
	for r := range cost {
		cost[r] = make([]int64, cols)
		for c := range cost[r] {
			cost[r][c] = math.MaxInt64
		}
	}
	capacity := 4*rows*cols + 8
	ring := make([][2]int, capacity)
	head, size := 0, 1
	cost[0][0] = grid[0][0]
	ring[0] = [2]int{0, 0}
	dirs := [4][2]int{{0, 1}, {1, 0}, {0, -1}, {-1, 0}}
	for size > 0 {
		cell := ring[head]
		head = (head + 1) % capacity
		size--
		r, c := cell[0], cell[1]
		for _, d := range dirs {
			nr, nc := r+d[0], c+d[1]
			if nr < 0 || nr >= rows || nc < 0 || nc >= cols {
				continue
			}
			through := cost[r][c] + grid[nr][nc]
			if through < cost[nr][nc] {
				cost[nr][nc] = through
				if grid[nr][nc] == 0 {
					head = (head - 1 + capacity) % capacity
					ring[head] = [2]int{nr, nc}
				} else {
					ring[(head+size)%capacity] = [2]int{nr, nc}
				}
				size++
			}
		}
	}
	return cost[rows-1][cols-1] < health
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 600 grids of 50 by 50, the constraints' most, with 30 to 59 in 100
	// cells unsafe, all drawn before any is answered; each asked with
	// health 10, 15, 20 and 25
	seed := int64(3286)
	grids := make([][][]int64, 600)
	for g := range grids {
		percent := int64(30 + g%30)
		grids[g] = make([][]int64, 50)
		for r := range grids[g] {
			grids[g][r] = make([]int64, 50)
			for c := range grids[g][r] {
				if nextRandom(&seed)%100 < percent {
					grids[g][r][c] = 1
				}
			}
		}
	}
	var safe, check int64
	for _, grid := range grids {
		for _, health := range []int64{10, 15, 20, 25} {
			ok := findSafeWalk(grid, health)
			if ok {
				safe++
				check = (check*3 + 2) % 1000000007
			} else {
				check = (check*3 + 1) % 1000000007
			}
		}
	}
	fmt.Printf("600 grids of 50 by 50, 4 healths: %d safe, checksum %d\n", safe, check)
}
