// LeetCode #2556 bench, Go: the ★ arm (two greedy walks, the first
// zeroing its cells) over 30 grids of 300 by 300, 40 passes.
package main

import "fmt"

const size = 300

var seed int64 = 2556

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func walk(grid [][]int64, i, j int) bool {
	m, n := len(grid), len(grid[0])
	if i == m-1 && j == n-1 {
		return true
	}
	grid[i][j] = 0
	return (i+1 < m && grid[i+1][j] == 1 && walk(grid, i+1, j)) ||
		(j+1 < n && grid[i][j+1] == 1 && walk(grid, i, j+1))
}

func isPossibleToCutPath(grid [][]int64) bool {
	work := make([][]int64, len(grid))
	for i, row := range grid {
		work[i] = append([]int64(nil), row...)
	}
	return !walk(work, 0, 0) || !walk(work, 0, 0)
}

func main() {
	grids := make([][][]int64, 30)
	for g := range grids {
		grids[g] = make([][]int64, size)
		for i := range grids[g] {
			grids[g][i] = make([]int64, size)
			for j := range grids[g][i] {
				if nextRandom()%100 < 92 {
					grids[g][i][j] = 1
				}
			}
		}
		grids[g][0][0] = 1
		grids[g][size-1][size-1] = 1
	}
	n := int64(len(grids))
	var check int64
	for pass := int64(0); pass < 40; pass++ {
		for g := range grids {
			for k := 0; k < size/4; k++ {
				i := nextRandom() % size
				j := nextRandom() % size
				if 0 < i+j && i+j < 2*size-2 {
					grids[g][i][j] = 0
				}
			}
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			a := isPossibleToCutPath(grids[(start+i)%n])
			v := int64(1)
			if a {
				v = 2
			}
			check = (check*31 + v + pass) % 1000000007
		}
	}
	fmt.Printf("40 passes over 30 grids of 300 by 300: checksum %d\n", check)
}
