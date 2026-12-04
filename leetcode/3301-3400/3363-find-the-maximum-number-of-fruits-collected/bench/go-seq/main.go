// LeetCode #3363 -- the bench in Go, the ★ arm: the diagonal for the child
// from the top left, a walk down the rows keeping the best for each column
// for the child from the top right, and the same walk over the grid
// transposed for the child from the bottom left.
package main

import "fmt"

func maxCollectedFruits(fruits [][]int64) int64 {
	n := len(fruits)
	var diagonal int64
	for i := 0; i < n; i++ {
		diagonal += fruits[i][i]
	}
	transposed := make([][]int64, n)
	for j := 0; j < n; j++ {
		transposed[j] = make([]int64, n)
		for i := 0; i < n; i++ {
			transposed[j][i] = fruits[i][j]
		}
	}
	return diagonal + fromTopRight(fruits) + fromTopRight(transposed)
}

func fromTopRight(fruits [][]int64) int64 {
	n := len(fruits)
	best := make([]int64, n)
	for k := range best {
		best[k] = -1
	}
	best[n-1] = fruits[0][n-1]
	for i := 1; i < n; i++ {
		next := make([]int64, n)
		for k := range next {
			next[k] = -1
		}
		for j := max(i, n-1-i); j < n; j++ {
			came := int64(-1)
			for k := max(j-1, 0); k < min(j+2, n); k++ {
				came = max(came, best[k])
			}
			if came >= 0 {
				if j == i {
					next[j] = came
				} else {
					next[j] = came + fruits[i][j]
				}
			}
		}
		best = next
	}
	return best[n-1]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// a 1000 by 1000 grid, the constraints' most, values up to 1000 drawn
	// once; then 12 rounds, the r-th setting one room to (37 r) % 1001
	// and answering again
	seed := int64(3363)
	const n = 1000
	grid := make([][]int64, n)
	for i := range grid {
		grid[i] = make([]int64, n)
		for j := range grid[i] {
			grid[i][j] = nextRandom(&seed) % 1001
		}
	}
	var total, check int64
	for r := 0; r < 12; r++ {
		grid[r*7919%n][r*104729%n] = int64(r * 37 % 1001)
		got := maxCollectedFruits(grid)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("12 rounds over 1000 by 1000 rooms: sum %d, checksum %d\n", total, check)
}
