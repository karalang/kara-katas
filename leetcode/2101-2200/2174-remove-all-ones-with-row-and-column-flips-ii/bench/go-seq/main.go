// LeetCode #2174 bench -- Go: the star arm (breadth-first search
// over bitmask states, a clear mask per cell, distance table of
// 2^(rows * cols) entries) on 100000 random grids from the LCG:
// 1..4 rows and 1..4 columns, trimmed so rows * cols <= 15, each
// cell a one with chance one half.
package main

import "fmt"

func removeOnes(grid [][]int64) int64 {
	rows := int64(len(grid))
	cols := int64(len(grid[0]))
	cells := rows * cols
	var start int64
	var clear []int64
	for r := int64(0); r < rows; r++ {
		for c := int64(0); c < cols; c++ {
			if grid[r][c] == 1 {
				start |= 1 << (r*cols + c)
			}
			var mask int64
			for cc := int64(0); cc < cols; cc++ {
				mask |= 1 << (r*cols + cc)
			}
			for rr := int64(0); rr < rows; rr++ {
				mask |= 1 << (rr*cols + c)
			}
			clear = append(clear, mask)
		}
	}
	dist := make([]int64, 1<<cells)
	for i := range dist {
		dist[i] = -1
	}
	queue := []int64{start}
	dist[start] = 0
	for head := 0; head < len(queue); head++ {
		state := queue[head]
		if state == 0 {
			return dist[state]
		}
		for cell := int64(0); cell < cells; cell++ {
			if state&(1<<cell) != 0 {
				next := state &^ clear[cell]
				if dist[next] < 0 {
					dist[next] = dist[state] + 1
					queue = append(queue, next)
				}
			}
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomGrid(seed *int64) [][]int64 {
	rows := 1 + nextRandom(seed)%4
	cols := 1 + nextRandom(seed)%4
	if rows*cols > 15 {
		cols = 15 / rows
	}
	var grid [][]int64
	for r := int64(0); r < rows; r++ {
		var row []int64
		for c := int64(0); c < cols; c++ {
			row = append(row, nextRandom(seed)%2)
		}
		grid = append(grid, row)
	}
	return grid
}

func main() {
	var seed int64 = 2174
	var check int64
	for i := 0; i < 100000; i++ {
		got := removeOnes(randomGrid(&seed))
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100000 random grids: checksum %d\n", check)
}
