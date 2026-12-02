// LeetCode #3071 -- the bench twin of letter.kara in Go.
package main

import (
	"fmt"
	"math"
)

func minimumOperationsToWriteY(grid [][]int64) int64 {
	n := len(grid)
	half := n / 2
	var onY, offY [3]int64
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			var inY bool
			if i <= half {
				inY = j == i || j == n-1-i
			} else {
				inY = j == half
			}
			if inY {
				onY[grid[i][j]]++
			} else {
				offY[grid[i][j]]++
			}
		}
	}
	yCells := onY[0] + onY[1] + onY[2]
	rest := int64(n*n) - yCells
	best := int64(math.MaxInt64)
	for a := 0; a < 3; a++ {
		for b := 0; b < 3; b++ {
			if a != b {
				if c := yCells - onY[a] + rest - offY[b]; c < best {
					best = c
				}
			}
		}
	}
	return best
}

var seed int64 = 3071

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 2000, 49, 10
	grids := make([][][]int64, count)
	for g := range grids {
		grids[g] = make([][]int64, size)
		for i := range grids[g] {
			grids[g][i] = make([]int64, size)
			for j := range grids[g][i] {
				grids[g][i][j] = nextRandom() % 3
			}
		}
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, grid := range grids {
			check = (check*31 + minimumOperationsToWriteY(grid) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d grids of %d x %d, %d rounds: checksum %d\n", count, size, size, rounds, check)
}
