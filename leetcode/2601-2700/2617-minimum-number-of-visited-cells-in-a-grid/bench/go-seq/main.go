// LeetCode #2617 bench -- Go: the star arm (breadth-first
// search over sorted slices of unvisited columns per row
// and rows per column, sliced by binary search) on 24
// random grids of 128 by 128 from the LCG at seed 2617,
// values 0..24 drawn row by row, each grid's dimensions
// and answer folded into the checksum.

package main

import (
	"fmt"
	"sort"
)

func removeValue(s []int, v int) []int {
	k := sort.SearchInts(s, v)
	return append(s[:k], s[k+1:]...)
}

func minimumVisitedCells(grid [][]int) int {
	m, n := len(grid), len(grid[0])
	rows := make([][]int, m)
	for i := range rows {
		rows[i] = make([]int, n)
		for j := range rows[i] {
			rows[i][j] = j
		}
	}
	cols := make([][]int, n)
	for j := range cols {
		cols[j] = make([]int, m)
		for i := range cols[j] {
			cols[j][i] = i
		}
	}
	dist := make([][]int, m)
	for i := range dist {
		dist[i] = make([]int, n)
		for j := range dist[i] {
			dist[i][j] = -1
		}
	}
	rows[0] = removeValue(rows[0], 0)
	cols[0] = removeValue(cols[0], 0)
	dist[0][0] = 1
	type cell struct{ i, j int }
	queue := []cell{{0, 0}}
	for head := 0; head < len(queue); head++ {
		i, j := queue[head].i, queue[head].j
		if i == m-1 && j == n-1 {
			return dist[i][j]
		}
		reach := grid[i][j]
		row := rows[i]
		lo := sort.SearchInts(row, j+1)
		hi := sort.SearchInts(row, min(j+reach, n-1)+1)
		right := append([]int(nil), row[lo:hi]...)
		rows[i] = append(row[:lo], row[hi:]...)
		for _, c := range right {
			cols[c] = removeValue(cols[c], i)
			dist[i][c] = dist[i][j] + 1
			queue = append(queue, cell{i, c})
		}
		col := cols[j]
		lo = sort.SearchInts(col, i+1)
		hi = sort.SearchInts(col, min(i+reach, m-1)+1)
		down := append([]int(nil), col[lo:hi]...)
		cols[j] = append(col[:lo], col[hi:]...)
		for _, r := range down {
			rows[r] = removeValue(rows[r], j)
			dist[r][j] = dist[i][j] + 1
			queue = append(queue, cell{r, j})
		}
	}
	return -1
}

var seed int64 = 2617

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func fold(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func main() {
	var check int64
	for t := 0; t < 24; t++ {
		grid := make([][]int, 128)
		for i := range grid {
			grid[i] = make([]int, 128)
			for j := range grid[i] {
				grid[i][j] = int(nextRandom() % 25)
			}
		}
		got := minimumVisitedCells(grid)
		check = fold(fold(fold(check, 128), 128), int64(got))
	}
	fmt.Printf("24 random cases: checksum %d\n", check)
}
