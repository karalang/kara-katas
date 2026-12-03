// Mirror of submatrices.kara (the ★ arm) and its bench.
package main

import "fmt"

func numberOfSubmatrices(grid [][]rune) int64 {
	n := len(grid[0])
	colX := make([]int64, n)
	colY := make([]int64, n)
	var count int64
	for _, row := range grid {
		var xs, ys int64
		for j := 0; j < n; j++ {
			if row[j] == 'X' {
				colX[j]++
			} else if row[j] == 'Y' {
				colY[j]++
			}
			xs += colX[j]
			ys += colY[j]
			if xs > 0 && xs == ys {
				count++
			}
		}
	}
	return count
}

var seed int64 = 3212

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(m, n int, odds int64) [][]rune {
	grid := make([][]rune, m)
	for i := range grid {
		grid[i] = make([]rune, n)
		for j := range grid[i] {
			r := nextRandom() % odds
			if r == 0 {
				grid[i][j] = 'X'
			} else if r == 1 {
				grid[i][j] = 'Y'
			} else {
				grid[i][j] = '.'
			}
		}
	}
	return grid
}

func main() {
	var grids [][][]rune
	for _, odds := range []int64{2, 3, 5} {
		grids = append(grids, draw(1000, 1000, odds))
	}
	var total, check int64
	for round := 0; round < 8; round++ {
		for _, grid := range grids {
			count := numberOfSubmatrices(grid)
			total += count
			check = (check*31 + count) % 1000000007
		}
	}
	fmt.Printf("3 grids of 1000 x 1000, 8 rounds: count sum %d, checksum %d\n", total, check)
}
