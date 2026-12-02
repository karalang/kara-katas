// LeetCode #1970 bench: ten orders of the 2 * 10^4 cells of a grid of 100
// rows by 200 columns drawn once; then 500 calls of the ★ arm, each on the
// order the checksum so far picks.

package main

import "fmt"

// the root of `x`'s set, every node on the way pointed at it
func find(parent []int64, x int64) int64 {
	root := x
	for parent[root] != root {
		root = parent[root]
	}
	y := x
	for parent[y] != root {
		next := parent[y]
		parent[y] = root
		y = next
	}
	return root
}

func latestDayToCross(row, col int64, cells [][]int64) int64 {
	// the days run backwards, each cell turned back to land and joined to
	// its land neighbours in a union-find, with two more nodes for the top
	// and the bottom row; the first day, counted back, on which they meet
	// is the last one a walk can cross
	n := row * col
	top, bottom := n, n+1
	parent := make([]int64, n+2)
	for i := range parent {
		parent[i] = int64(i)
	}
	land := make([]bool, n)
	steps := [4][2]int64{{0, 1}, {0, -1}, {1, 0}, {-1, 0}}
	for day := n - 1; day >= 0; day-- {
		r := cells[day][0] - 1
		c := cells[day][1] - 1
		at := r*col + c
		land[at] = true
		if r == 0 {
			a := find(parent, at)
			parent[a] = find(parent, top)
		}
		if r == row-1 {
			a := find(parent, at)
			parent[a] = find(parent, bottom)
		}
		for _, s := range steps {
			nr, nc := r+s[0], c+s[1]
			if nr >= 0 && nr < row && nc >= 0 && nc < col && land[nr*col+nc] {
				a := find(parent, at)
				parent[a] = find(parent, nr*col+nc)
			}
		}
		if find(parent, top) == find(parent, bottom) {
			return day
		}
	}
	return 0
}

var seed int64 = 1970

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	orders := make([][][]int64, 10)
	for k := range orders {
		cells := make([][]int64, 0, 20000)
		for r := int64(1); r <= 100; r++ {
			for c := int64(1); c <= 200; c++ {
				cells = append(cells, []int64{r, c})
			}
		}
		for i := int64(len(cells) - 1); i >= 1; i-- {
			j := nextRandom() % (i + 1)
			cells[i], cells[j] = cells[j], cells[i]
		}
		orders[k] = cells
	}
	var check int64
	for r := 0; r < 500; r++ {
		day := latestDayToCross(100, 200, orders[check%10])
		check = (check*31 + day) % 1000000007
	}
	fmt.Printf("500 calls: checksum %d\n", check)
}
