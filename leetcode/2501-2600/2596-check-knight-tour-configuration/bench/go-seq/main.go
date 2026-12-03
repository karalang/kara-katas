// LeetCode #2596: Check Knight Tour Configuration -- the ★ arm in Go,
// benched: the same check and the same workload as knight.kara.
package main

import "fmt"

type cell struct{ r, c int64 }

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func checkValidGrid(grid [][]int64) bool {
	if grid[0][0] != 0 {
		return false
	}
	n := int64(len(grid))
	places := make([]cell, n*n)
	for r := int64(0); r < n; r++ {
		for c := int64(0); c < n; c++ {
			places[grid[r][c]] = cell{r, c}
		}
	}
	for step := int64(1); step < n*n; step++ {
		p, q := places[step-1], places[step]
		if abs(q.r-p.r)*abs(q.c-p.c) != 2 {
			return false
		}
	}
	return true
}

var seed int64 = 2596

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cells := []int64{0, 3, 14, 31, 34, 5, 48, 13, 22, 1, 4, 47, 30, 33, 2, 15, 40, 35, 32, 45, 6, 21, 12, 23, 46, 27, 36, 29, 16, 41, 18, 39, 44, 7, 26, 11, 20, 43, 24, 9, 28, 37, 42, 17, 10, 19, 38, 25, 8}
	grid := make([][]int64, 7)
	for r := 0; r < 7; r++ {
		grid[r] = append([]int64(nil), cells[r*7:r*7+7]...)
	}
	var check int64
	for pass := int64(0); pass < 2000000; pass++ {
		a, b := nextRandom()%49, nextRandom()%49
		held := grid[a/7][a%7]
		grid[a/7][a%7] = grid[b/7][b%7]
		grid[b/7][b%7] = held
		punched := checkValidGrid(grid)
		grid[b/7][b%7] = grid[a/7][a%7]
		grid[a/7][a%7] = held
		whole := checkValidGrid(grid)
		add := pass
		if punched {
			add += 2
		}
		if whole {
			add++
		}
		check = (check*7 + add) % 1000000007
	}
	fmt.Printf("2000000 passes over one 7 by 7 tour: checksum %d\n", check)
}
