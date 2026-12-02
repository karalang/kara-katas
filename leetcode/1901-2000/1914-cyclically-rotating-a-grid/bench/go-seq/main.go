// LeetCode #1914: Cyclically Rotating a Grid --
// the bench in Go: the ★ arm over 20000 calls, as rotate_grid.kara.
package main

import "fmt"

func rotateGrid(grid [][]int64, k int64) [][]int64 {
	m, n := len(grid), len(grid[0])
	out := make([][]int64, m)
	for i := range grid {
		out[i] = append([]int64(nil), grid[i]...)
	}
	for layer := 0; layer < min(m, n)/2; layer++ {
		top, left, bottom, right := layer, layer, m-1-layer, n-1-layer
		cells := [][2]int{}
		for j := left; j < right; j++ {
			cells = append(cells, [2]int{top, j})
		}
		for i := top; i < bottom; i++ {
			cells = append(cells, [2]int{i, right})
		}
		for j := right; j > left; j-- {
			cells = append(cells, [2]int{bottom, j})
		}
		for i := bottom; i > top; i-- {
			cells = append(cells, [2]int{i, left})
		}
		length := len(cells)
		shift := int(k % int64(length))
		for p := 0; p < length; p++ {
			c, s := cells[p], cells[(p+shift)%length]
			out[c[0]][c[1]] = grid[s[0]][s[1]]
		}
	}
	return out
}

var seed int64 = 1914

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	grids := make([][][]int64, 20)
	for g := range grids {
		grids[g] = make([][]int64, 50)
		for i := range grids[g] {
			grids[g][i] = make([]int64, 50)
			for j := range grids[g][i] {
				grids[g][i][j] = 1 + nextRandom()%5000
			}
		}
	}
	var check int64
	for i := int64(0); i < 20000; i++ {
		k := 1 + (check*7919+i)%1000000000
		turned := rotateGrid(grids[(check+i)%20], k)
		a, b := i%50, (i/50)%50
		check = (check*31 + turned[a][b] + turned[49-a][0]) % 1000000007
	}
	fmt.Printf("20000 calls: checksum %d\n", check)
}
