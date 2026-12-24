// LeetCode #3537 bench -- Go: the star
// arm (recursive quadrant fill with a
// running value) on 8 grids of order
// n = 10, each 1024 by 1024. Every grid
// is built fresh inside the timed
// region -- there is no other input to
// generate, the order is the whole
// input -- and the checksum folds in
// every cell in row-major order, then
// the side length, per grid.
package main

import "fmt"

func fillQuadrant(grid [][]int64, row int,
	col int, size int, value *int64) {
	if size == 1 {
		grid[row][col] = *value
		*value++
	} else {
		half := size / 2
		// Top-right, bottom-right,
		// bottom-left, top-left.
		fillQuadrant(grid, row, col+half,
			half, value)
		fillQuadrant(grid, row+half,
			col+half, half, value)
		fillQuadrant(grid, row+half, col,
			half, value)
		fillQuadrant(grid, row, col, half,
			value)
	}
}

func specialGrid(n int) [][]int64 {
	size := 1 << n
	grid := make([][]int64, size)
	for row := range grid {
		grid[row] = make([]int64, size)
	}
	var value int64
	fillQuadrant(grid, 0, 0, size, &value)
	return grid
}

func foldGrid(check int64,
	grid [][]int64) int64 {
	folded := check
	for _, row := range grid {
		for _, value := range row {
			folded = (folded*131 + value) %
				1000000007
		}
	}
	return (folded*131 + int64(len(grid))) %
		1000000007
}

func main() {
	var check int64
	for rep := 0; rep < 8; rep++ {
		check = foldGrid(check,
			specialGrid(10))
	}
	fmt.Printf("8 grids: checksum %d\n", check)
}
