// LeetCode #3122 bench -- the ★ arm: best[v] is the cheapest for the
// columns so far with the last one made all v; the next column adds its
// cells that are not v to the cheapest best[u], u != v.
package main

import (
	"fmt"
	"math"
)

func minimumOperations(grid [][]int64) int64 {
	rows := len(grid)
	cols := len(grid[0])
	var best [10]int64
	for j := 0; j < cols; j++ {
		var have [10]int64
		for i := 0; i < rows; i++ {
			have[grid[i][j]]++
		}
		var next [10]int64
		for v := 0; v < 10; v++ {
			cheapest := int64(math.MaxInt64)
			for u := 0; u < 10; u++ {
				if u != v && best[u] < cheapest {
					cheapest = best[u]
				}
			}
			next[v] = cheapest + int64(rows) - have[v]
		}
		best = next
	}
	answer := best[0]
	for v := 1; v < 10; v++ {
		if best[v] < answer {
			answer = best[v]
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, rows, cols := int64(8), int64(600), int64(600)
	seed := int64(3122)
	grids := make([][][]int64, count)
	for g := int64(0); g < count; g++ {
		lean := g % 8
		favourite := make([]int64, cols)
		for j := range favourite {
			favourite[j] = nextRandom(&seed) % 10
		}
		grid := make([][]int64, rows)
		for i := range grid {
			row := make([]int64, cols)
			for j := range row {
				if nextRandom(&seed)%10 < lean {
					row[j] = favourite[j]
				} else {
					row[j] = nextRandom(&seed) % 10
				}
			}
			grid[i] = row
		}
		grids[g] = grid
	}
	check := int64(0)
	for r := 0; r < 15; r++ {
		for _, grid := range grids {
			check = (check*31 + minimumOperations(grid)) % 1000000007
		}
	}
	fmt.Printf("%d grids of %d x %d, 15 rounds: checksum %d\n", count, rows, cols, check)
}
