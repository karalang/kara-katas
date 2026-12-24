// LeetCode #2371 bench -- Go: the star arm (sort cells by value,
// rank = max(rowMax, colMax) + 1) on 20000 random cases from the
// LCG: grids 1..12 by 1..12 holding a shuffled 1..m*n.
package main

import (
	"fmt"
	"sort"
)

type cell struct {
	value int64
	r     int
	c     int
}

func minimizeMaximum(grid [][]int64) [][]int64 {
	m := len(grid)
	if m == 0 {
		return nil
	}
	n := len(grid[0])
	var cells []cell
	for r := 0; r < m; r++ {
		for c := 0; c < n; c++ {
			cells = append(cells, cell{grid[r][c], r, c})
		}
	}
	sort.Slice(cells, func(i, j int) bool { return cells[i].value < cells[j].value })
	rowMax := make([]int64, m)
	colMax := make([]int64, n)
	ans := make([][]int64, m)
	for r := range ans {
		ans[r] = make([]int64, n)
	}
	for _, cl := range cells {
		rank := rowMax[cl.r]
		if colMax[cl.c] > rank {
			rank = colMax[cl.c]
		}
		rank++
		ans[cl.r][cl.c] = rank
		rowMax[cl.r] = rank
		colMax[cl.c] = rank
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2371
	var check int64
	for cs := 0; cs < 20000; cs++ {
		m := int(1 + nextRandom(&seed)%12)
		n := int(1 + nextRandom(&seed)%12)
		k := m * n
		vals := make([]int64, k)
		for i := range vals {
			vals[i] = int64(i + 1)
		}
		for i := k - 1; i > 0; i-- {
			j := int(nextRandom(&seed) % int64(i+1))
			vals[i], vals[j] = vals[j], vals[i]
		}
		grid := make([][]int64, m)
		for r := 0; r < m; r++ {
			grid[r] = make([]int64, n)
			for c := 0; c < n; c++ {
				grid[r][c] = vals[r*n+c]
			}
		}
		for _, row := range minimizeMaximum(grid) {
			for _, got := range row {
				check = (check*131 + got) % 1000000007
			}
		}
	}
	fmt.Printf("20000 random cases: checksum %d\n", check)
}
