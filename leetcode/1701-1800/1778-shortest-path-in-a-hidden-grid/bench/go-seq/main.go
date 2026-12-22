// LeetCode #1778 bench -- Go: the star arm (iterative DFS
// exploration through GridMaster, BFS over the discovered map)
// on 20 rounds of a 200x200 random grid (25% blocked, LCG),
// start (0, 0), target (199, 199).
package main

import "fmt"

type GridMaster struct {
	grid [][]int64
	r    int64
	c    int64
}

func (m *GridMaster) canMove(dir byte) bool {
	nr, nc := m.r, m.c
	switch dir {
	case 'U':
		nr--
	case 'D':
		nr++
	case 'L':
		nc--
	case 'R':
		nc++
	}
	return nr >= 0 && nr < int64(len(m.grid)) && nc >= 0 &&
		nc < int64(len(m.grid[nr])) && m.grid[nr][nc] != 0
}

func (m *GridMaster) move(dir byte) bool {
	if !m.canMove(dir) {
		return false
	}
	switch dir {
	case 'U':
		m.r--
	case 'D':
		m.r++
	case 'L':
		m.c--
	case 'R':
		m.c++
	}
	return true
}

func (m *GridMaster) isTarget() bool {
	return m.grid[m.r][m.c] == 2
}

func findShortestPath(grid [][]int64) int64 {
	master := &GridMaster{grid: grid}
	for r, row := range grid {
		for c, cell := range row {
			if cell == -1 {
				master.r = int64(r)
				master.c = int64(c)
			}
		}
	}
	dirs := []byte{'U', 'D', 'L', 'R'}
	dr := []int64{-1, 1, 0, 0}
	dc := []int64{0, 0, -1, 1}
	discovered := map[[2]int64]int64{{0, 0}: 1}
	var target [2]int64
	found := false
	type frame struct{ r, c, k int64 }
	stack := []frame{{0, 0, 0}}
	var cr, cc int64
	for len(stack) > 0 {
		top := &stack[len(stack)-1]
		if top.k < 4 {
			k := top.k
			top.k++
			nr, nc := top.r+dr[k], top.c+dc[k]
			if _, seen := discovered[[2]int64{nr, nc}]; !seen && master.canMove(dirs[k]) {
				master.move(dirs[k])
				cr, cc = nr, nc
				cell := int64(1)
				if master.isTarget() {
					cell = 2
				}
				discovered[[2]int64{nr, nc}] = cell
				if cell == 2 {
					target = [2]int64{nr, nc}
					found = true
				}
				stack = append(stack, frame{nr, nc, 0})
			}
		} else {
			stack = stack[:len(stack)-1]
			if len(stack) > 0 {
				parent := stack[len(stack)-1]
				for k := 0; k < 4; k++ {
					if cr+dr[k] == parent.r && cc+dc[k] == parent.c {
						master.move(dirs[k])
					}
				}
				cr, cc = parent.r, parent.c
			}
		}
	}
	if !found {
		return -1
	}
	dist := map[[2]int64]int64{{0, 0}: 0}
	queue := [][2]int64{{0, 0}}
	for head := 0; head < len(queue); head++ {
		cur := queue[head]
		d := dist[cur]
		for k := 0; k < 4; k++ {
			nxt := [2]int64{cur[0] + dr[k], cur[1] + dc[k]}
			if _, ok := discovered[nxt]; ok {
				if _, seen := dist[nxt]; !seen {
					if nxt == target {
						return d + 1
					}
					dist[nxt] = d + 1
					queue = append(queue, nxt)
				}
			}
		}
	}
	return -1
}

func main() {
	var seed int64 = 1778
	var check int64
	for round := 0; round < 20; round++ {
		grid := make([][]int64, 200)
		for r := range grid {
			row := make([]int64, 200)
			for c := range row {
				seed = (seed*1103515245 + 12345) % 2147483648
				if (seed/65536)%100 < 25 {
					row[c] = 0
				} else {
					row[c] = 1
				}
			}
			grid[r] = row
		}
		grid[0][0] = -1
		grid[199][199] = 2
		ans := findShortestPath(grid)
		check = (check*131 + ans + 2) % 1000000007
	}
	fmt.Printf("20 rounds of 200x200 random grid: checksum %d\n", check)
}
